#!/usr/bin/env python3
# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tells when Google Play has a NEWER VERSION of an app our patches support than every version they list.

    python tools/app_watch.py check

The registry is tools/app_watch.json, {"apps": [{"name": ..., "package": ..., "file": ...}, ...]}: the name the
output shows, the app's package and the Constants.kt that declares which of its versions our patches support.

For every app, check reads
  ours   the AppTarget versions of that package's Compatibility in that file at HEAD of this repo (git; the working
         tree and the index are never looked at). "version = null" (any other version) is left out.
  store  the current version on the app's public Google Play page,
         https://play.google.com/store/apps/details?id=<package>&hl=en&gl=us
and says, per app:
  NEW-VERSION  the store has a version newer than every version ours lists (compared as target_watch compares them)
  OK           it does not
  UNKNOWN      it cannot tell, and the line says why: the fetch failed, the page does not show exactly one version
               (or shows "Varies with device"), or our versions cannot be read

check is read-only: it writes no file and no ref and it never downloads an app. The request is a plain GET of a
public store page, with no cookie, no login and nothing about this PC or its owner. One failing app never stops the
others.

Exit codes: 0 the check ran (whatever the states are), 1 an error of the tool itself (broken registry, ...).
"""

import argparse
import http.client
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__ files
import pack_sync as ps  # noqa: E402
import target_watch as tw  # noqa: E402

REGISTRY = "tools/app_watch.json"
FIXTURE_ENV = "APP_WATCH_TEST_FIXTURE"      # test seam, see load_fixture
APP_KEYS = ("name", "package", "file")
STORE_URL = "https://play.google.com/store/apps/details"
USER_AGENT = "Mozilla/5.0"
TIMEOUT = 20
MAX_BYTES = 5_000_000                       # a store page is about 1.5 MB

# The version in the page's own data, as in [[["13.122.005"]]. When it differs between devices the data holds
# [[null,[]],[[[33]... in that place; the words "Varies with device" are not in the page as fetched.
STORE_VERSION_RE = re.compile(r'\[\[\["([0-9]+(?:\.[0-9]+)+)"\]\]')
VARIES_RE = re.compile(r'Varies with device|\[\[null,\[\]\],\[\[\[[0-9]')

# Kotlin source: a string, a character, or a comment (the first three are kept, comments go).
TOKEN_RE = re.compile(r'"""[\s\S]*?"""|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|//[^\n]*|/\*[\s\S]*?\*/')
CONST_RE = re.compile(r'\bconst\s+val\s+(\w+)\s*(?::\s*String\s*)?=\s*"([^"\\]*)"')
BRACKET_RE = re.compile(r'"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'|[()]')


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


def check_app(where, entry):
    check_keys(where, entry, APP_KEYS)
    name = entry.get("name")
    if not isinstance(name, str) or not name or name != name.strip() or ps.printable(name) != name:
        fail(f"{where}.name", "must be the app's name in plain characters")
    if not isinstance(entry.get("package"), str) or not tw.PACKAGE_RE.fullmatch(entry["package"]):
        fail(f"{where}.package", "must be an Android package name like com.example.app")
    path = entry.get("file")
    if (not isinstance(path, str) or "\\" in path or "\0" in path
            or any(part in ("", ".", "..") for part in path.split("/"))):
        fail(f"{where}.file", "must be a repo path with forward slashes, no leading '/' and no empty, '.' or '..' part")


def load_registry(repo):
    """The validated list of apps of tools/app_watch.json."""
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
    check_keys("top level", data, ("apps",))
    apps = data.get("apps")
    if not isinstance(apps, list):
        fail("apps", "must be a list")
    seen = set()
    for number, entry in enumerate(apps, 1):
        check_app(f"apps entry {number}", entry)
        for key in ("name", "package"):
            if (key, entry[key]) in seen:
                fail(f"apps entry {number}.{key}", f"{entry[key]!r} is listed twice")
            seen.add((key, entry[key]))
    return apps


# --- our versions ------------------------------------------------------------------------------------------

def strip_comments(text):
    """Kotlin source without its comments; strings stay as they are."""
    return TOKEN_RE.sub(lambda match: match.group() if match.group()[0] in "\"'" else " ", text)


def call_bodies(text, function):
    """What stands between the parentheses of every call function(...); brackets inside strings do not count."""
    bodies = []
    for match in re.finditer(r"(?<!\w)" + function + r"\s*\(", text):
        depth = 1
        for token in BRACKET_RE.finditer(text, match.end()):
            if token.group() == "(":
                depth += 1
            elif token.group() == ")":
                depth -= 1
                if depth == 0:
                    bodies.append(text[match.end():token.start()])
                    break
        else:
            raise ps.PackError(f"a {function}( has no closing bracket")
    return bodies


def argument(body, key, constants):
    """
    The value of the named argument `key = ...` of a call: the text of a string literal or of a const val of the
    file, None for null. PackError when the argument is missing or is anything else.
    """
    match = re.search(r'\b' + key + r'\s*=\s*(?:"([^"\\]*)"|([\w.]+))', body)
    if match is None:
        raise ps.PackError(f"a call has no readable {key} = ...")
    if match.group(1) is not None:
        return match.group(1)
    word = match.group(2)
    if word == "null":
        return None
    name = word.rsplit(".", 1)[-1]
    if name not in constants:
        raise ps.PackError(f"{key} = {word} is not a string or a const val of the file")
    return constants[name]


def our_versions(text, package):
    """The versions the Compatibility of `package` in this Kotlin file lists, each once, without version = null."""
    code = strip_comments(text)
    constants = dict(CONST_RE.findall(code))
    blocks = [body for body in call_bodies(code, "Compatibility")
              if argument(body, "packageName", constants) == package]
    if not blocks:
        raise ps.PackError(f"no Compatibility for {package}")
    versions = []
    for body in blocks:
        for target in call_bodies(body, "AppTarget"):
            value = argument(target, "version", constants)
            if value is None:
                continue
            if not tw.PLAIN_RE.fullmatch(value):
                raise ps.PackError(f"{ps.printable(value)[:40]!r} is not a plain version name")
            if value not in versions:
                versions.append(value)
    if not versions:
        raise ps.PackError(f"the Compatibility of {package} lists no version")
    return versions


def read_ours(repo, entry):
    proc = repo.run("cat-file", "blob", f"HEAD:{entry['file']}", check=False)
    if proc.returncode != 0:
        raise ps.PackError(f"{entry['file']} is not in HEAD of this repo")
    return our_versions(proc.stdout.decode("utf-8", "replace"), entry["package"])


# --- the store page ----------------------------------------------------------------------------------------

def load_fixture():
    """
    Test seam: when the environment variable APP_WATCH_TEST_FIXTURE names a JSON file, that file is read instead
    of the network. It maps a package to the text of its page, or to {"error": "<message>"} for a failed fetch.
    None when the variable is not set.
    """
    path = os.environ.get(FIXTURE_ENV)
    if not path:
        return None
    try:
        with open(path, encoding="utf-8") as handle:
            table = json.load(handle)
    except (OSError, ValueError) as exc:
        raise ps.PackError(f"{FIXTURE_ENV} file {path!r} is unusable: {ps.first_line(exc, 80)}")
    if not isinstance(table, dict):
        raise ps.PackError(f"{FIXTURE_ENV} file {path!r} is unusable: not an object")
    return table


def fetch_page(package):
    """GET the public Google Play page of an app: no cookie, no login, nothing but the package and the language."""
    url = STORE_URL + "?" + urllib.parse.urlencode({"id": package, "hl": "en", "gl": "us"})
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html",
                                                   "Accept-Language": "en-US"})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            data = response.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as exc:
        raise ps.PackError(f"fetch failed: HTTP {exc.code}")
    except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as exc:
        raise ps.PackError(f"fetch failed: {ps.first_line(getattr(exc, 'reason', exc), 120)}")
    if len(data) > MAX_BYTES:
        raise ps.PackError(f"fetch failed: the page is larger than {MAX_BYTES // 1000000} MB")
    return data.decode("utf-8", "replace")


def get_page(fixture, package):
    if fixture is None:
        return fetch_page(package)
    value = fixture.get(package)
    if value is None:
        raise ps.PackError(f"fetch failed: no fixture for {package}")
    if isinstance(value, dict):
        raise ps.PackError(f"fetch failed: {tw.one_line(value.get('error'))}")
    return value


def store_version(page):
    """The one version the page shows. PackError when it shows none, several, or "Varies with device"."""
    versions = []
    for value in STORE_VERSION_RE.findall(page):
        if value not in versions:
            versions.append(value)
    if len(versions) == 1:
        return versions[0]
    if versions:
        raise ps.PackError(f"{len(versions)} different versions on the page: {', '.join(versions[:5])}")
    if VARIES_RE.search(page):
        raise ps.PackError("Varies with device")
    raise ps.PackError("no version on the page")


# --- check -------------------------------------------------------------------------------------------------

class Row:
    """What `check` knows about one app."""

    def __init__(self, name):
        self.name = name
        self.ours = None        # the versions our patches list, or None when unreadable
        self.store = None       # the version on the store page, or None when unknown
        self.state = "UNKNOWN"
        self.problems = []


def judge(ours, store):
    """NEW-VERSION when the store's version is newer than every version ours lists, else OK."""
    newest = max((key for key in map(tw.version_key, ours) if key is not None), default=None)
    return "NEW-VERSION" if tw.is_new(store, set(ours), newest) else "OK"


def check_one(repo, fixture, entry):
    row = Row(entry["name"])

    def attempt(prefix, compute):
        try:
            return compute()
        except ps.PackError as exc:
            row.problems.append(f"{prefix}{tw.one_line(exc)}")
        except Exception as exc:                          # one app must never stop the others
            row.problems.append(f"{prefix}unexpected {type(exc).__name__}: {tw.one_line(exc)}")
        return None

    row.ours = attempt("our versions unreadable: ", lambda: read_ours(repo, entry))
    row.store = attempt("", lambda: store_version(get_page(fixture, entry["package"])))
    if not row.problems:
        row.state = judge(row.ours, row.store)
    return row


def print_rows(rows):
    table = [[row.name, f"ours={','.join(row.ours) if row.ours else '?'}", f"store={row.store or '?'}"]
             for row in rows]
    widths = [max(len(cell[i]) for cell in table) for i in range(3)]
    for row, cell in zip(rows, table):
        line = "  ".join(text.ljust(width) for text, width in zip(cell, widths))
        line += f"  -> {row.state}"
        if row.state == "UNKNOWN":
            line += f" ({'; '.join(row.problems)})"
        print(ps.printable(line))


def print_summary(rows):
    def names(state):
        return ", ".join(r.name for r in rows if r.state == state) or "-"

    print(f"summary: NEW-VERSION: {names('NEW-VERSION')} | UNKNOWN: {names('UNKNOWN')}")


def cmd_check(repo, args):
    apps = load_registry(repo)
    if not apps:
        print(f"no apps in {REGISTRY}")
        return 0
    fixture = load_fixture()
    rows = [check_one(repo, fixture, entry) for entry in apps]
    print_rows(rows)
    print_summary(rows)
    return 0


# --- command line ------------------------------------------------------------------------------------------

def build_parser():
    parser = argparse.ArgumentParser(
        prog="app_watch.py",
        description="Tell when Google Play has a newer version of an app our patches support (read-only).")
    sub = parser.add_subparsers(dest="command", required=True)
    p_check = sub.add_parser("check", help="compare the versions our patches list with the version on Google Play")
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
