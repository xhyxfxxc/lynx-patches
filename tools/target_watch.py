#!/usr/bin/env python3
# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tells when an upstream patch pack (or Loki Patches, the upstream of Lynx itself) moves to a NEW VERSION OF THE
OFFICIAL APP, and whether the original app file for it is already on this PC.

    python tools/target_watch.py check [--apks DIR]

The registry is tools/target_watch.json, one entry per watched source: the app's package, the file in the source
that declares which app versions it patches (its TARGET) and a regular expression that reads them out of it. A
"pack" entry belongs to a pack in packs/packs.json (upstream URL and the folder packs/<name>/ come from there); an
entry with an "upstream" URL and no "pack" is a file of Lynx itself, read from the repo root.

For every source, check reads the target versions in three places:
  ours     the file at HEAD of this repo (git show; the working tree and the index are never looked at)
  release  the same file at the tag of upstream's newest STABLE release (pre-releases and drafts do not count)
  head     the same file on upstream's default branch
and says, per source:
  OK          release and head name no version that is NEWER than every version ours has
  NEW-TARGET  the newest stable release names a version newer than every version ours has: the upgrade needs a
              new app file
  COMING      only the default branch names such a version: nothing to do yet
  UNKNOWN     a read or a pattern failed (the line says which)
A version upstream names is "newer" by its numbers: split on dots, compare the leading integer of each part as a
number, left to right (4.1.1276 > 4.1.1275, 5.10.0 > 5.9.0, a longer version with an equal start is newer, a
suffix like -release.0 is ignored). An older build that upstream still lists and ours dropped is not a target.
A version that cannot be ordered (no leading number), or ours having nothing to order it against, counts as new
when ours lacks it. The release= and head= columns always list everything upstream names.
For every version that counts as new it also says whether <apks>/<package>/<version>/ holds an app file: a file
directly in that folder whose name ends in .apk, .apkm, .xapk or .apks (default for --apks: ../apks beside the
repo). The folder is named exactly like the version the source declares.

check is read-only: it writes no file, no index entry and no ref, it works in a dirty tree and it never downloads
an app. Upstream files are read over HTTPS without a token, with the gh command as the fallback when GitHub
refuses (rate limit) or the network fails. One failing source never stops the others.

Exit codes: 0 the check ran (whatever the states are), 1 an error of the tool itself (broken registry, ...).
"""

import argparse
import collections
import http.client
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__ files
import pack_sync as ps  # noqa: E402

REGISTRY = "tools/target_watch.json"
FIXTURE_ENV = "TARGET_WATCH_TEST_FIXTURE"      # test seam, see Reader
SOURCE_KEYS = ("pack", "upstream", "package", "file", "versions", "list", "build")
PACKAGE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*(\.[A-Za-z][A-Za-z0-9_]*)+$")
PLAIN_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._+-]{0,79}$")      # a version name or a build number
REF_RE = re.compile(r"^[A-Za-z0-9._+/-]{1,100}$")                 # a tag or a branch name
QUOTED_RE = re.compile(r'"([^"\r\n]*)"')
APP_SUFFIXES = (".apk", ".apkm", ".xapk", ".apks")
TIMEOUT = 20
MAX_BYTES = 2_000_000
STATES = ("NEW-TARGET", "COMING", "UNKNOWN")

Found = collections.namedtuple("Found", "versions build")


class NotFound(ps.PackError):
    """GitHub answered 404."""


def one_line(text):
    return " ".join(str(text).split())


# --- registry ----------------------------------------------------------------------------------------------

def fail(where, problem):
    raise ps.PackError(f"{REGISTRY}: {where} {problem}")


def check_keys(where, value, allowed):
    """The value is an object and holds no key that is not allowed (this catches typos)."""
    if not isinstance(value, dict):
        fail(where, "must be an object")
    for key in value:
        if key not in allowed:
            fail(where, f"has unknown key {key!r} (allowed: {', '.join(allowed)})")


def check_pattern(where, pattern):
    if not isinstance(pattern, str) or not pattern:
        fail(where, "must be a regular expression (text)")
    try:
        compiled = re.compile(pattern, re.MULTILINE)
    except re.error as exc:
        fail(where, f"is not a valid regular expression ({one_line(exc)})")
    if compiled.groups != 1:
        fail(where, "must have exactly one capture group")


def check_source(name, entry):
    if not ps.NAME_RE.fullmatch(name):
        raise ps.PackError(f"{REGISTRY}: source name {name!r} must match [a-z0-9][a-z0-9-]*")
    check_keys(name, entry, SOURCE_KEYS)
    if ("pack" in entry) == ("upstream" in entry):
        fail(name, "needs exactly one of pack and upstream")
    if "pack" in entry:
        if not isinstance(entry["pack"], str) or not ps.NAME_RE.fullmatch(entry["pack"]):
            fail(f"{name}.pack", "must be a pack name like facebook (lowercase letters, digits, dashes)")
    elif not isinstance(entry["upstream"], str) or ps.github_slug(entry["upstream"]) is None:
        fail(f"{name}.upstream", "must be a GitHub repository URL like https://github.com/owner/repo")
    if not isinstance(entry.get("package"), str) or not PACKAGE_RE.fullmatch(entry["package"]):
        fail(f"{name}.package", "must be an Android package name like com.example.app")
    path = entry.get("file")
    if (not isinstance(path, str) or "\\" in path or "\0" in path
            or any(part in ("", ".", "..") for part in path.split("/"))):
        fail(f"{name}.file", "must be a repo path with forward slashes, no leading '/' and no empty, '.' or '..' part")
    if ("versions" in entry) == ("list" in entry):
        fail(name, "needs exactly one of versions and list")
    for key in ("versions", "list", "build"):
        if key in entry:
            check_pattern(f"{name}.{key}", entry[key])


def load_registry(repo):
    """The validated {source name: entry} table of tools/target_watch.json."""
    path = os.path.join(repo.root, *REGISTRY.split("/"))
    if not os.path.isfile(path):
        raise ps.PackError(f"{REGISTRY} not found")
    try:
        with open(path, encoding="utf-8-sig") as handle:
            data = json.load(handle)
    except OSError as exc:
        raise ps.PackError(f"{REGISTRY} cannot be read: {ps.first_line(exc, 80)}")
    except ValueError as exc:
        raise ps.PackError(f"{REGISTRY} is not valid JSON: {ps.first_line(exc, 80)}")
    check_keys("top level", data, ("sources",))
    if not isinstance(data.get("sources"), dict):
        fail("sources", "must be an object")
    for name, entry in data["sources"].items():
        check_source(name, entry)
    return data["sources"]


class Source:
    """A registry entry with its upstream URL and the folder it lives in at HEAD ('' for Lynx itself)."""

    def __init__(self, name, entry, upstream, prefix):
        self.name, self.entry, self.upstream, self.prefix = name, entry, upstream, prefix
        self.package, self.file = entry["package"], entry["file"]


def resolve(repo, registry):
    packs = None
    sources = []
    for name, entry in registry.items():
        if "pack" in entry:
            if packs is None:
                packs = ps.load_packs(repo)["packs"]
            pack = packs.get(entry["pack"])
            if pack is None:
                raise ps.PackError(f"{REGISTRY}: {name}.pack {entry['pack']!r} is not in {ps.PACKS_JSON}")
            upstream = pack.get("upstream") if isinstance(pack, dict) else None
            if not isinstance(upstream, str) or not upstream:
                raise ps.PackError(f"{ps.PACKS_JSON}: {entry['pack']} has no upstream")
            sources.append(Source(name, entry, upstream, f"packs/{entry['pack']}/"))
        else:
            sources.append(Source(name, entry, entry["upstream"], ""))
    return sources


# --- reading upstream --------------------------------------------------------------------------------------

def need_slug(upstream):
    slug = ps.github_slug(upstream)
    if slug is None:
        raise ps.PackError("upstream is not on GitHub")
    return slug


def get_bytes(url, accept):
    """GET with no token. ps.TryGh when gh might do better (rate limit, network), NotFound on 404."""
    request = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "target-watch"})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            data = response.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            raise NotFound("HTTP 404")
        if exc.code in (403, 429):
            raise ps.TryGh("rate limited")
        raise ps.PackError(f"GitHub answered HTTP {exc.code}")
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as exc:
        raise ps.TryGh(f"network error: {ps.first_line(getattr(exc, 'reason', exc), 120)}")
    if len(data) > MAX_BYTES:
        raise ps.PackError(f"the answer is larger than {MAX_BYTES // 1000000} MB")
    return data


def gh_bytes(args, reason):
    """The same call through the gh command line tool, which uses its own stored login (never read here)."""
    try:
        proc = subprocess.run(["gh", "api", *args], capture_output=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ps.PackError(f"{reason}, gh failed: {ps.first_line(exc, 160)}")
    if proc.returncode != 0:
        detail = ps.first_line(proc.stderr.decode("utf-8", "replace") or proc.stdout.decode("utf-8", "replace"), 160)
        if "404" in detail or "Not Found" in detail:
            raise NotFound("HTTP 404")
        raise ps.PackError(f"{reason}, gh failed: {detail or 'no message'}")
    return proc.stdout


def get_with_fallback(url, accept, gh_args):
    try:
        return get_bytes(url, accept)
    except ps.TryGh as exc:
        if not shutil.which("gh"):
            raise ps.PackError(f"{exc.reason}, gh not found")
        return gh_bytes(gh_args, exc.reason)


def fetch_file(slug, ref, path):
    """The text of one file of a GitHub repo at a tag or branch."""
    quoted = urllib.parse.quote(path, safe="/")
    url = f"https://raw.githubusercontent.com/{slug}/{urllib.parse.quote(ref, safe='/')}/{quoted}"
    gh_args = ["-H", "Accept: application/vnd.github.raw+json",
               f"repos/{slug}/contents/{quoted}?ref={urllib.parse.quote(ref, safe='')}"]
    try:
        data = get_with_fallback(url, "text/plain", gh_args)
    except NotFound as exc:
        raise ps.PackError(f"{path} is not in {slug} at {ref}: {exc}")
    return data.decode("utf-8", "replace")


def fetch_default_branch(slug):
    try:
        data = get_with_fallback(f"https://api.github.com/repos/{slug}", "application/vnd.github+json",
                                 [f"repos/{slug}"])
    except NotFound:
        raise ps.PackError(f"repository {slug} not found (HTTP 404)")
    try:
        branch = json.loads(data.decode("utf-8")).get("default_branch")
    except (ValueError, AttributeError):
        raise ps.PackError("GitHub answered something that is not a repository description")
    return branch


def check_ref(value, what):
    if not isinstance(value, str) or not REF_RE.fullmatch(value) or ".." in value.split("/"):
        raise ps.PackError(f"{what} {ps.printable(value)[:40]!r} is not a plain name")
    return value


class Reader:
    """
    What upstream says: newest stable release tag, default branch, file text at a ref. Every answer (also every
    failure) is remembered, so two sources of one repo ask once.

    Test seam: when the environment variable TARGET_WATCH_TEST_FIXTURE names a JSON file, that file is read
    instead of the network. It maps an upstream URL to
      {"release": {"tag_name": ..., "published_at": ...} | {"error": "<message>"}   (missing: no stable release)
       "default_branch": "<name>" | {"error": "<message>"},
       "files": {"<ref>:<path>": "<text>" | {"error": "<message>"}}}                  (missing: HTTP 404)
    """

    def __init__(self):
        self.fixture = None
        self.memo = {}
        path = os.environ.get(FIXTURE_ENV)
        if path:
            try:
                with open(path, encoding="utf-8") as handle:
                    self.fixture = json.load(handle)
            except (OSError, ValueError) as exc:
                raise ps.PackError(f"{FIXTURE_ENV} file {path!r} is unusable: {ps.first_line(exc, 80)}")
            if not isinstance(self.fixture, dict):
                raise ps.PackError(f"{FIXTURE_ENV} file {path!r} is unusable: not an object")

    def remember(self, key, compute):
        if key not in self.memo:
            try:
                self.memo[key] = (True, compute())
            except ps.PackError as exc:
                self.memo[key] = (False, exc)
        ok, value = self.memo[key]
        if not ok:
            raise value
        return value

    def item(self, upstream):
        if upstream not in self.fixture:
            raise ps.PackError(f"no fixture for {upstream}")
        return self.fixture[upstream]

    @staticmethod
    def fixture_value(value):
        if isinstance(value, dict) and "error" in value:
            raise ps.PackError(one_line(value["error"]))
        return value

    def release_tag(self, upstream):
        def compute():
            if self.fixture is None:
                tag = ps.latest_release(upstream)[0]
            else:
                value = self.item(upstream).get("release")
                if value is None:
                    raise ps.PackError("no stable release")
                tag = ps.release_fields(self.fixture_value(value))[0]
            return check_ref(tag, "release tag")
        return self.remember(("release", upstream), compute)

    def default_branch(self, upstream):
        def compute():
            if self.fixture is None:
                branch = fetch_default_branch(need_slug(upstream))
            else:
                branch = self.fixture_value(self.item(upstream).get("default_branch"))
            return check_ref(branch, "default branch")
        return self.remember(("branch", upstream), compute)

    def file_text(self, upstream, ref, path):
        def compute():
            if self.fixture is None:
                return fetch_file(need_slug(upstream), ref, path)
            value = (self.item(upstream).get("files") or {}).get(f"{ref}:{path}")
            if value is None:
                raise ps.PackError(f"{path} is not in {ps.describe_upstream(upstream)} at {ref}: HTTP 404")
            return self.fixture_value(value)
        return self.remember(("file", upstream, ref, path), compute)


# --- reading a file ----------------------------------------------------------------------------------------

def extract(entry, text):
    """
    (versions, build) out of the text of one file: the versions in order of appearance, each once, and the build
    number when the entry has a "build" pattern (else None). PackError when a pattern finds nothing or finds
    something that is no plain version name or build number.
    """
    where = entry["file"]
    if "versions" in entry:
        key, found = "versions", [m.group(1) for m in re.finditer(entry["versions"], text, re.MULTILINE)]
    else:
        key, match = "list", re.search(entry["list"], text, re.MULTILINE)
        found = QUOTED_RE.findall(match.group(1) or "") if match else []
    versions = []
    for value in found:
        if not value:
            continue
        if not PLAIN_RE.fullmatch(value):
            raise ps.PackError(f"pattern {key} found {ps.printable(value)[:40]!r}, which is not a plain version name")
        if value not in versions:
            versions.append(value)
    if not versions:
        raise ps.PackError(f"pattern {key} matches nothing in {where}")
    build = None
    if "build" in entry:
        match = re.search(entry["build"], text, re.MULTILINE)
        build = (match.group(1) or "") if match else ""
        if not build:
            raise ps.PackError(f"pattern build matches nothing in {where}")
        if not PLAIN_RE.fullmatch(build):
            raise ps.PackError(f"pattern build found {ps.printable(build)[:40]!r}, which is not a plain build number")
    return versions, build


def read_ours(repo, source):
    path = source.prefix + source.file
    proc = repo.run("cat-file", "blob", f"HEAD:{path}", check=False)
    if proc.returncode != 0:
        raise ps.PackError(f"{path} is not in HEAD of this repo")
    return Found(*extract(source.entry, proc.stdout.decode("utf-8", "replace")))


def has_app_file(apks, package, version):
    folder = os.path.join(apks, package, version)        # the version is a plain name (PLAIN_RE): no traversal
    try:
        names = os.listdir(folder)
    except OSError:
        return False
    return any(name.lower().endswith(APP_SUFFIXES) and os.path.isfile(os.path.join(folder, name)) for name in names)


# --- check -------------------------------------------------------------------------------------------------

class Row:
    """What `check` knows about one source."""

    def __init__(self, name):
        self.name = name
        self.ours = self.release = self.head = None       # Found, or None when it could not be read
        self.tag = None
        self.state = "UNKNOWN"
        self.problems = []                                # ["<where>: <reason>"]
        self.app = []                                     # [(version we lack, app file present?)]


def version_key(version):
    """
    The numbers of a version, to order versions: the leading integer of each dot-separated part, left to right, up
    to the first part that has none ('12.19.1-release.0' -> (12, 19, 1, 0)). A longer key with an equal start is
    newer (5.27.0 > 5.27). None when the version cannot be ordered (not even its first part starts with a number).
    """
    numbers = []
    for part in version.split("."):
        match = re.match(r"\d+", part)
        if not match:
            break
        numbers.append(int(match.group()))
    return tuple(numbers) or None


def is_new(version, have, newest):
    """
    Does a version that upstream names count as a new target? Only when ours lacks it AND it is newer than every
    version ours has (`newest` is the largest version_key among ours): an older build that upstream still lists
    and Lynx dropped is not one. A version that cannot be ordered, or ours having nothing to order it against,
    keeps the plain rule (a version we lack counts as new), so nothing is hidden silently.
    """
    if version in have:
        return False
    key = version_key(version)
    return key is None or newest is None or key > newest


def judge(row, apks, package):
    have = set(row.ours.versions)
    newest = max((key for key in map(version_key, row.ours.versions) if key is not None), default=None)
    from_release = [v for v in row.release.versions if is_new(v, have, newest)]
    from_head = [v for v in row.head.versions if is_new(v, have, newest) and v not in from_release]
    row.state = "NEW-TARGET" if from_release else "COMING" if from_head else "OK"
    row.app = [(v, has_app_file(apks, package, v)) for v in from_release + from_head]


def check_one(repo, reader, apks, source):
    row = Row(source.name)

    def attempt(where, compute):
        try:
            return compute()
        except ps.PackError as exc:
            row.problems.append(f"{where}: {one_line(exc)}")
        except Exception as exc:                          # one source must never stop the others
            row.problems.append(f"{where}: unexpected {type(exc).__name__}: {one_line(exc)}")
        return None

    def read_upstream(ref):
        text = reader.file_text(source.upstream, ref, source.file)
        return Found(*extract(source.entry, text))

    row.ours = attempt("ours", lambda: read_ours(repo, source))
    row.tag = attempt("release", lambda: reader.release_tag(source.upstream))
    if row.tag:
        row.release = attempt(f"release {row.tag}", lambda: read_upstream(row.tag))
    branch = attempt("head", lambda: reader.default_branch(source.upstream))
    if branch:
        row.head = attempt(f"head {branch}", lambda: read_upstream(branch))
    if not row.problems:
        judge(row, apks, source.package)
    return row


def versions_text(found):
    return ",".join(found.versions) if found else "?"


def cells(row):
    if row.tag is None:
        release = "release -"
    else:
        release = f"release {row.tag}={versions_text(row.release)}"
        if row.release and row.release.build:
            release += f" (build {row.release.build})"
    if not row.app:
        app = ""
    else:
        word = {True: "present", False: "MISSING"}
        if len(row.app) == 1:
            app = f"app file: {word[row.app[0][1]]}"
        else:
            app = "app file: " + ", ".join(f"{version} {word[ok]}" for version, ok in row.app)
    return [row.name, f"ours={versions_text(row.ours)}", release, f"head={versions_text(row.head)}", app]


def print_rows(rows):
    table = [cells(row) for row in rows]
    widths = [max(len(cell[i]) for cell in table) for i in range(5)]
    for row, cell in zip(rows, table):
        line = "  ".join(text.ljust(width) for text, width in zip(cell, widths))
        line += f"  -> {row.state}"
        if row.state == "UNKNOWN":
            line += f" ({'; '.join(row.problems)})"
        print(ps.printable(line))


def print_summary(rows):
    def names(state):
        return ", ".join(r.name for r in rows if r.state == state) or "-"

    print("summary: " + " | ".join(f"{state}: {names(state)}" for state in STATES))


def apks_folder(repo, given):
    if given is None:
        return os.path.normpath(os.path.join(repo.root, "..", "apks"))
    path = os.path.abspath(given)
    if not os.path.isdir(path):
        raise ps.PackError(f"--apks {path} is not a folder")
    return path


def cmd_check(repo, args):
    registry = load_registry(repo)
    if not registry:
        print(f"no sources in {REGISTRY}")
        return 0
    apks = apks_folder(repo, args.apks)
    sources = resolve(repo, registry)
    reader = Reader()
    rows = [check_one(repo, reader, apks, source) for source in sources]
    print_rows(rows)
    print_summary(rows)
    return 0


# --- command line ------------------------------------------------------------------------------------------

def build_parser():
    parser = argparse.ArgumentParser(
        prog="target_watch.py",
        description="Tell when an upstream targets a newer version of the official app (read-only).")
    sub = parser.add_subparsers(dest="command", required=True)
    p_check = sub.add_parser(
        "check", help="compare the target app versions of ours, upstream's newest stable release and its default "
                      "branch, and look for the original app files")
    p_check.add_argument("--apks", metavar="DIR",
                         help="folder of the original app files, <DIR>/<package>/<version>/ (default: ../apks "
                              "beside the repo)")
    p_check.set_defaults(func=cmd_check)
    return parser


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    args = build_parser().parse_args(argv)
    try:
        with ps.Repo() as repo:
            return args.func(repo, args)
    except ps.PackError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return exc.code
    except KeyboardInterrupt:
        print("interrupted", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
