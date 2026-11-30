# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tests for tools/target_watch.py. Run from the repo root, no network needed:

    python -m unittest tools/test_target_watch.py -v

Every test builds a throwaway fake "lynx" repo in a temp dir (with a copy of the tool and of pack_sync.py, a
packs.json, one pack file and an apks folder beside it) and runs the tool against it. Git is isolated from this
machine's own config. What upstream says (newest release, default branch, file contents) comes from a JSON file
named by TARGET_WATCH_TEST_FIXTURE, so GitHub is never reached. The fetch functions themselves are tested with
mocks. One test reads the real registry of this repo against the real HEAD.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.error
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__ files
import target_watch  # noqa: E402

REPO_ROOT = os.path.dirname(HERE)
FIXTURE_ENV = "TARGET_WATCH_TEST_FIXTURE"
PACK_URL = "https://github.com/acme/demo-pack"
LYNX_UP_URL = "https://github.com/acme/lynx-upstream"
FILE = "src/Target.kt"
VERSIONS_RE = r'TARGET_VERSION\s*=\s*"([^"]+)"'
BUILD_RE = r'TARGET_VERSION_CODE\s*=\s*(\d+)'
LIST_RE = r'VERIFIED_BUILDS\s*=\s*listOf\(([^)]*)\)'
APP_RE = r'AppTarget\(\s*version\s*=\s*"([^"]+)"'


def kt(version, build=None):
    text = f'const val TARGET_VERSION = "{version}"\n'
    if build is not None:
        text += f"const val TARGET_VERSION_CODE = {build}\n"
    return text


def builds(*versions):
    return "private val VERIFIED_BUILDS = listOf(" + ", ".join(f'"{v}"' for v in versions) + ")\n"


def app_targets(*versions):
    return "".join(f'    AppTarget(version = "{v}"),\n' for v in versions)


class Result:
    def __init__(self, proc):
        self.code = proc.returncode
        self.out = proc.stdout.decode("utf-8", "replace")
        self.err = proc.stderr.decode("utf-8", "replace")

    @property
    def text(self):
        return self.out + self.err


class FakeRepo:
    """Just enough of pack_sync.Repo for load_registry."""

    def __init__(self, root):
        self.root = root


class TargetCase(unittest.TestCase):
    """A fake lynx repo at <tmp>/lynx (apks folder at <tmp>/apks) and a fixture that plays upstream."""

    def setUp(self):
        kw = {"ignore_cleanup_errors": True} if sys.version_info >= (3, 10) else {}
        self._tmp = tempfile.TemporaryDirectory(prefix="target-watch-test-", **kw)
        self.addCleanup(self._tmp.cleanup)
        self.base = self._tmp.name
        empty = os.path.join(self.base, "empty.gitconfig")
        open(empty, "w").close()
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=empty, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
        for key in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE"):
            self.env.pop(key, None)
        self.lynx = os.path.join(self.base, "lynx")
        self.apks = os.path.join(self.base, "apks")
        os.makedirs(self.apks)
        os.makedirs(os.path.join(self.lynx, "tools"))
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "core.autocrlf", "false")
        self.git("config", "commit.gpgsign", "false")
        for name in ("target_watch.py", "pack_sync.py"):
            shutil.copy(os.path.join(HERE, name), os.path.join(self.lynx, "tools", name))
        self.write("packs/packs.json", json.dumps({"packs": {"demo": {"upstream": PACK_URL, "ref": "v1.0.0"}}}))
        self.fixture = {}
        self.fixture_path = os.path.join(self.base, "fixture.json")
        self.env[FIXTURE_ENV] = self.fixture_path
        self.write_fixture()
        self.set_ours(kt("1.0", 100))
        self.set_registry({"demo": self.entry()})

    # --- helpers

    def git(self, *args):
        proc = subprocess.run(["git", *args], cwd=self.lynx, env=self.env, capture_output=True)
        if proc.returncode != 0:
            raise AssertionError(f"git {' '.join(args)} failed: {proc.stderr.decode('utf-8', 'replace')}")
        return proc.stdout.decode("utf-8", "replace").rstrip("\r\n")

    def write(self, rel, data, root=None):
        path = os.path.join(root or self.lynx, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as handle:
            handle.write(data if isinstance(data, bytes) else data.encode("utf-8"))

    def read(self, rel):
        with open(os.path.join(self.lynx, *rel.split("/")), "rb") as handle:
            return handle.read()

    def set_ours(self, text, path="packs/demo/" + FILE):
        """Our file at HEAD (committed: the tool reads HEAD, never the working tree)."""
        self.write(path, text)
        self.git("add", path)
        self.git("commit", "-q", "-m", "test: ours", "--allow-empty")

    def entry(self, **over):
        entry = {"pack": "demo", "package": "com.demo.app", "file": FILE, "versions": VERSIONS_RE, "build": BUILD_RE}
        entry.update(over)
        return {key: value for key, value in entry.items() if value is not None}

    def set_registry(self, sources):
        self.write("tools/target_watch.json", json.dumps({"sources": sources}, indent=2) + "\n")

    def write_fixture(self):
        with open(self.fixture_path, "w", encoding="utf-8") as handle:
            json.dump(self.fixture, handle)

    def upstream(self, url=PACK_URL, tag="v1.1.0", branch="trunk", release=None, head=None, path=FILE, error=None):
        """What GitHub says about `url`: newest stable release `tag` (None: there is none), default branch `branch`,
        and the text of `path` at the tag and on the branch (None: no such file; a dict {"error": ...}: a failure)."""
        files = {}
        if release is not None:
            files[f"{tag}:{path}"] = release
        if head is not None:
            files[f"{branch}:{path}"] = head
        item = {"default_branch": branch, "files": files}
        if error:
            item["release"] = {"error": error}
        elif tag:
            item["release"] = {"tag_name": tag, "published_at": "2026-11-20T00:00:00Z"}
        self.fixture[url] = item
        self.write_fixture()

    def tool(self, *args, cwd=None):
        proc = subprocess.run([sys.executable, os.path.join(self.lynx, "tools", "target_watch.py"), *args],
                              cwd=cwd or self.lynx, env=self.env, capture_output=True)
        return Result(proc)

    def check(self, *args):
        result = self.tool("check", *args)
        self.assertEqual(result.code, 0, result.text)
        return result

    def app_file(self, package, version, name="app.apkm"):
        self.write(f"{package}/{version}/{name}", b"x", root=self.apks)

    @staticmethod
    def line(result, name="demo"):
        lines = [line for line in result.out.splitlines() if line.startswith(name + " ")]
        assert len(lines) == 1, result.out
        return lines[0]

    @staticmethod
    def summary(new_target="-", coming="-", unknown="-"):
        return f"summary: NEW-TARGET: {new_target} | COMING: {coming} | UNKNOWN: {unknown}"


class StateTests(TargetCase):
    def test_ok_when_release_and_head_name_no_version_we_lack(self):
        self.upstream(release=kt("1.0", 100), head=kt("1.0", 100))
        result = self.check()
        line = self.line(result)
        self.assertTrue(line.endswith("-> OK"), line)
        self.assertIn("ours=1.0", line)
        self.assertIn("release v1.1.0=1.0 (build 100)", line)
        self.assertIn("head=1.0", line)
        self.assertNotIn("app file", line)
        self.assertEqual(result.out.splitlines()[-1], self.summary())
        self.assertEqual(len(result.out.splitlines()), 2, result.out)

    def test_new_target_when_the_newest_release_names_a_version_we_lack(self):
        self.upstream(release=kt("2.0", 200), head=kt("2.0", 200))
        result = self.check()
        self.assertEqual(self.line(result), "demo  ours=1.0  release v1.1.0=2.0 (build 200)  head=2.0  "
                                            "app file: MISSING  -> NEW-TARGET")
        self.assertEqual(result.out.splitlines()[-1], self.summary(new_target="demo"))
        self.app_file("com.demo.app", "2.0")
        self.assertIn("app file: present  -> NEW-TARGET", self.line(self.check()))

    def test_an_app_file_is_a_file_with_an_app_extension_directly_in_the_version_folder(self):
        self.upstream(release=kt("2.0", 200), head=kt("2.0", 200))
        for name in ("a.apk", "a.apkm", "a.xapk", "a.apks"):
            with self.subTest(present=name):
                self.app_file("com.demo.app", "2.0", name)
                self.assertIn("app file: present", self.line(self.check()))
                os.remove(os.path.join(self.apks, "com.demo.app", "2.0", name))
        os.makedirs(os.path.join(self.apks, "com.demo.app", "2.0"), exist_ok=True)
        for rel in ("", "notes.txt", "unpacked/base.apk", "a.apk/inner.txt", "a.APKM.part"):
            with self.subTest(missing=rel or "empty folder"):
                if rel:
                    self.write(f"com.demo.app/2.0/{rel}", b"x", root=self.apks)
                self.assertIn("app file: MISSING", self.line(self.check()))
        self.app_file("com.demo.app", "1.0")                       # the version we already have does not count
        self.assertIn("app file: MISSING", self.line(self.check()))

    def test_coming_when_only_the_default_branch_names_a_new_version(self):
        self.upstream(release=kt("1.0", 100), head=kt("3.0", 300), branch="trunk")
        result = self.check()
        line = self.line(result)
        self.assertEqual(line, "demo  ours=1.0  release v1.1.0=1.0 (build 100)  head=3.0  "
                               "app file: MISSING  -> COMING")
        self.assertEqual(result.out.splitlines()[-1], self.summary(coming="demo"))

    def linkedin(self, ours, release, head):
        """A list source like the real linkedin entry: our builds, and the builds upstream's release and branch name."""
        self.set_ours(builds(*ours), path="patches/Constants.kt")
        self.set_registry({"linkedin": {"upstream": LYNX_UP_URL, "package": "com.linkedin.android",
                                        "file": "patches/Constants.kt", "list": LIST_RE}})
        self.upstream(url=LYNX_UP_URL, tag="v3.6.1", path="patches/Constants.kt",
                      release=builds(*release), head=builds(*head))

    def test_a_list_source_reads_every_quoted_version_and_ignores_the_one_only_we_have(self):
        self.linkedin(("4.1.1272", "4.1.1275"), ("4.1.1272", "4.1.1276"), ("4.1.1272", "4.1.1276"))
        self.app_file("com.linkedin.android", "4.1.1276", "li.apk")
        result = self.check()
        self.assertEqual(self.line(result, "linkedin"),
                         "linkedin  ours=4.1.1272,4.1.1275  release v3.6.1=4.1.1272,4.1.1276  "
                         "head=4.1.1272,4.1.1276  app file: present  -> NEW-TARGET")
        self.assertEqual(result.out.splitlines()[-1], self.summary(new_target="linkedin"))

    def test_several_versions_in_one_file_and_the_app_file_state_of_each_one_we_lack(self):
        self.set_ours(app_targets("5.27.5.0", "5.27.0.1"), path="packs/demo/" + FILE)
        self.set_registry({"waze": self.entry(versions=APP_RE, build=None)})
        self.upstream(release=app_targets("5.29.0.0", "5.28.0.0", "5.27.5.0"), head=app_targets("5.29.0.0"))
        self.app_file("com.demo.app", "5.28.0.0")
        line = self.line(self.check(), "waze")
        self.assertIn("ours=5.27.5.0,5.27.0.1", line)
        self.assertIn("release v1.1.0=5.29.0.0,5.28.0.0,5.27.5.0", line)
        self.assertIn("app file: 5.29.0.0 MISSING, 5.28.0.0 present", line)
        self.assertTrue(line.endswith("-> NEW-TARGET"), line)

    def test_a_release_that_only_drops_versions_is_ok(self):
        self.set_ours(app_targets("5.27.5.0", "5.27.0.1"), path="packs/demo/" + FILE)
        self.set_registry({"waze": self.entry(versions=APP_RE, build=None)})
        self.upstream(release=app_targets("5.27.5.0"), head=app_targets("5.27.5.0"))
        self.assertTrue(self.line(self.check(), "waze").endswith("-> OK"))

    def test_an_older_build_that_upstream_still_lists_and_we_dropped_is_not_a_new_target(self):
        # the real case of 2026-11-30: Lynx supports 4.1.1275 and 4.1.1276, Loki still lists the older 4.1.1272
        self.linkedin(("4.1.1275", "4.1.1276"), ("4.1.1272", "4.1.1276"), ("4.1.1272", "4.1.1276"))
        result = self.check()
        line = self.line(result, "linkedin")
        self.assertIn("ours=4.1.1275,4.1.1276", line)
        self.assertIn("release v3.6.1=4.1.1272,4.1.1276", line)        # the columns still show what upstream lists
        self.assertIn("head=4.1.1272,4.1.1276", line)
        self.assertTrue(line.endswith("-> OK"), line)
        self.assertNotIn("app file", line)
        self.assertEqual(result.out.splitlines()[-1], self.summary())

    def test_only_a_version_newer_than_all_of_ours_is_new_older_and_in_between_ones_are_not(self):
        self.linkedin(("4.1.1272", "4.1.1275"), ("4.1.1270", "4.1.1274", "4.1.1276"), ("4.1.1270", "4.1.1274", "4.1.1276"))
        self.app_file("com.linkedin.android", "4.1.1270", "old.apk")      # an app file of an older version is no help
        # a note for one version has no version name in it: "app file: MISSING", not "app file: 4.1.1270 ..., ..."
        line = self.line(self.check(), "linkedin")
        self.assertTrue(line.endswith("app file: MISSING  -> NEW-TARGET"), line)
        self.app_file("com.linkedin.android", "4.1.1276", "li.apk")
        result = self.check()
        line = self.line(result, "linkedin")
        self.assertTrue(line.endswith("app file: present  -> NEW-TARGET"), line)
        self.assertEqual(result.out.splitlines()[-1], self.summary(new_target="linkedin"))

    def test_an_older_version_only_on_the_default_branch_is_not_coming(self):
        self.set_ours(kt("2.0", 200))
        self.upstream(release=kt("2.0", 200), head=kt("1.5", 150))
        line = self.line(self.check())
        self.assertTrue(line.endswith("-> OK"), line)
        self.assertNotIn("app file", line)
        self.upstream(release=kt("2.0", 200), head=kt("2.1", 210))                 # a newer one still is
        self.assertTrue(self.line(self.check()).endswith("-> COMING"))

    def state_of(self, ours, release, head=None):
        """The state `check` gives when we have the version `ours` and upstream's release (and branch) names the others."""
        self.set_ours(kt(ours, 1))
        self.upstream(release=kt(release, 2), head=kt(head or release, 2))
        return self.line(self.check()).rsplit("-> ", 1)[1]

    def test_versions_are_compared_by_their_numbers_not_as_text(self):
        for ours, theirs, state in (("5.9.0", "5.10.0", "NEW-TARGET"), ("5.10.0", "5.9.0", "OK"),
                                    ("456.1.0.56.78", "457.0.0.55.73", "NEW-TARGET"),
                                    ("457.0.0.55.73", "456.1.0.56.78", "OK"),
                                    ("5.27.0.1", "5.27.5.0", "NEW-TARGET"), ("5.27.5.0", "5.27.0.1", "OK"),
                                    ("5.27", "5.27.0", "NEW-TARGET"), ("5.27.0", "5.27", "OK")):    # longer is newer
            with self.subTest(ours=ours, theirs=theirs):
                self.assertEqual(self.state_of(ours, theirs), state)

    def test_a_suffix_after_the_numbers_does_not_change_the_order(self):
        for ours, theirs, state in (("12.19.1-release.0", "12.20.0-release.0", "NEW-TARGET"),
                                    ("12.20.0-release.0", "12.19.1-release.0", "OK"),
                                    ("18.5.4.993608717-release-arm64-v8a", "18.5.5.1-release-arm64-v8a", "NEW-TARGET"),
                                    ("18.5.5.1-release-arm64-v8a", "18.5.4.993608717-release-arm64-v8a", "OK")):
            with self.subTest(ours=ours, theirs=theirs):
                self.assertEqual(self.state_of(ours, theirs), state)

    def test_a_version_without_a_leading_number_cannot_be_compared_so_one_we_lack_is_new(self):
        self.assertEqual(self.state_of("2.0", "nightly"), "NEW-TARGET")
        self.assertEqual(self.state_of("2.0", "2.0", head="nightly"), "COMING")
        self.assertEqual(self.state_of("nightly", "nightly"), "OK")                  # one we have is not new
        self.assertEqual(self.state_of("nightly", "1.0"), "NEW-TARGET")              # ours has nothing to compare with
        self.linkedin(("nightly", "2.0"), ("1.0",), ("1.0",))                        # our own odd name is skipped
        self.assertTrue(self.line(self.check(), "linkedin").endswith("-> OK"))

    def test_unknown_names_what_failed_and_the_other_sources_are_still_reported(self):
        self.write("packs/packs.json", json.dumps({"packs": {
            name: {"upstream": f"https://github.com/acme/{name}-pack", "ref": "v1"}
            for name in ("one", "two", "three", "four", "five", "fine")}}))
        for name in ("one", "two", "three", "four", "five", "fine"):
            self.set_ours(kt("1.0", 100), path=f"packs/{name}/{FILE}")
        self.set_registry({name: self.entry(pack=name) for name in ("one", "two", "three", "four", "five", "fine")})
        url = "https://github.com/acme/%s-pack"
        # one: the pattern finds nothing in the release file; two: the head file cannot be fetched
        self.upstream(url=url % "one", release="nothing to see\n", head=kt("1.0", 100))
        self.upstream(url=url % "two", release=kt("1.0", 100), head={"error": "network error: no route"})
        # three: upstream has no stable release; four: the version is no plain name; five: the build is missing
        self.upstream(url=url % "three", tag=None, head=kt("1.0", 100))
        self.upstream(url=url % "four", release=kt("../../x", 1), head=kt("1.0", 100))
        self.upstream(url=url % "five", release=kt("1.0"), head=kt("1.0", 100))
        self.upstream(url=url % "fine", release=kt("2.0", 200), head=kt("2.0", 200))
        result = self.check()
        for name, reason in (("one", "release v1.1.0: pattern versions matches nothing in src/Target.kt"),
                             ("two", "head trunk: network error: no route"),
                             ("three", "release: no stable release"),
                             ("four", "release v1.1.0: pattern versions found '../../x', which is not a plain version name"),
                             ("five", "release v1.1.0: pattern build matches nothing in src/Target.kt")):
            with self.subTest(name):
                self.assertTrue(self.line(result, name).endswith(f"-> UNKNOWN ({reason})"), self.line(result, name))
                self.assertEqual(len(self.line(result, name).splitlines()), 1)
        self.assertTrue(self.line(result, "fine").endswith("-> NEW-TARGET"), result.out)
        self.assertEqual(result.out.splitlines()[-1],
                         self.summary(new_target="fine", unknown="one, two, three, four, five"))

    def test_columns_line_up(self):
        self.write("packs/packs.json", json.dumps({"packs": {
            "demo": {"upstream": PACK_URL, "ref": "v1"}, "much-longer": {"upstream": LYNX_UP_URL, "ref": "v1"}}}))
        self.set_ours(kt("1.0", 100), path="packs/much-longer/" + FILE)
        self.set_registry({"demo": self.entry(), "a-much-longer-name": self.entry(pack="much-longer")})
        self.upstream(release=kt("2.0", 200), head=kt("2.0", 200))
        self.upstream(url=LYNX_UP_URL, tag="v10.2.3", release=kt("1.0", 100), head=kt("1.0", 100))
        result = self.check()
        first, second = self.line(result), self.line(result, "a-much-longer-name")
        for marker in ("ours=", "release ", "head=", "app file", "-> "):
            if marker in first and marker in second:
                self.assertEqual(first.index(marker), second.index(marker), marker)
        self.assertIn("-> NEW-TARGET", first)
        self.assertTrue(second.endswith("-> OK"), second)


class RegistryTests(TargetCase):
    def good(self):
        return {"sources": {
            "demo": self.entry(),
            "li": {"upstream": LYNX_UP_URL, "package": "com.linkedin.android", "file": "a/b.kt", "list": LIST_RE}}}

    def problem(self, data, root=None):
        """The error text load_registry gives for a registry (a dict or raw text), or None when it loads."""
        root = root or self._tmp.name
        os.makedirs(os.path.join(root, "tools"), exist_ok=True)
        with open(os.path.join(root, "tools", "target_watch.json"), "w", encoding="utf-8") as handle:
            handle.write(data if isinstance(data, str) else json.dumps(data))
        try:
            target_watch.load_registry(FakeRepo(root))
        except target_watch.ps.PackError as exc:
            return str(exc)
        return None

    def test_the_shipped_registry_matches_the_repo_at_head(self):
        sources = target_watch.load_registry(FakeRepo(REPO_ROOT))
        self.assertTrue(sources)
        packs = json.loads(subprocess.run(["git", "show", "HEAD:packs/packs.json"], cwd=REPO_ROOT, capture_output=True,
                                          check=True).stdout.decode("utf-8"))["packs"]
        for name, source in sources.items():
            with self.subTest(name):
                if "pack" in source:
                    self.assertIn(source["pack"], packs)
                    path = f"packs/{source['pack']}/{source['file']}"
                else:
                    path = source["file"]
                proc = subprocess.run(["git", "show", f"HEAD:{path}"], cwd=REPO_ROOT, capture_output=True)
                self.assertEqual(proc.returncode, 0, f"{path} is not in HEAD")
                versions, build = target_watch.extract(source, proc.stdout.decode("utf-8", "replace"))
                self.assertTrue(versions, f"no version read from {path}")
                self.assertEqual("build" in source, build is not None)

    def test_a_good_registry_loads_and_an_empty_one_too(self):
        self.assertIsNone(self.problem(self.good()))
        self.assertIsNone(self.problem({"sources": {}}))

    def test_every_mistake_is_one_line_naming_the_registry_and_the_problem(self):
        def demo(data):
            return data["sources"]["demo"]

        cases = [
            ("unknown top-level key", lambda d: d.update(extra=1), "unknown key 'extra'"),
            ("top level is a list", None, "top level must be an object"),
            ("sources is a list", lambda d: d.update(sources=[]), "sources must be an object"),
            ("bad name", lambda d: d["sources"].update({"Bad_Name": d["sources"].pop("demo")}), "name 'Bad_Name'"),
            ("entry is not an object", lambda d: d["sources"].update(demo=[]), "demo must be an object"),
            ("unknown key", lambda d: demo(d).update(path="x"), "demo has unknown key 'path'"),
            ("pack and upstream", lambda d: demo(d).update(upstream=PACK_URL), "exactly one of pack and upstream"),
            ("neither pack nor upstream", lambda d: demo(d).pop("pack"), "exactly one of pack and upstream"),
            ("bad pack name", lambda d: demo(d).update(pack="Bad Pack"), "demo.pack must be a pack name"),
            ("upstream not on github", lambda d: d["sources"]["li"].update(upstream="https://example.org/a/b"),
             "li.upstream must be a GitHub"),
            ("no package", lambda d: demo(d).pop("package"), "demo.package must be an Android package"),
            ("bad package", lambda d: demo(d).update(package="../x"), "demo.package must be an Android package"),
            ("no file", lambda d: demo(d).pop("file"), "demo.file must be a repo path"),
            ("file with ..", lambda d: demo(d).update(file="a/../b"), "demo.file must be a repo path"),
            ("file with a leading slash", lambda d: demo(d).update(file="/a"), "demo.file must be a repo path"),
            ("file with a backslash", lambda d: demo(d).update(file="a\\b"), "demo.file must be a repo path"),
            ("versions and list", lambda d: demo(d).update(list=LIST_RE), "exactly one of versions and list"),
            ("neither versions nor list", lambda d: demo(d).pop("versions"), "exactly one of versions and list"),
            ("pattern is not text", lambda d: demo(d).update(versions=5), "demo.versions must be a regular"),
            ("pattern does not compile", lambda d: demo(d).update(versions="(["), "demo.versions is not a valid"),
            ("pattern without a group", lambda d: demo(d).update(versions="TARGET_VERSION"),
             "demo.versions must have exactly one capture group"),
            ("pattern with two groups", lambda d: demo(d).update(build=r"(\d)(\d)"),
             "demo.build must have exactly one capture group"),
        ]
        for label, edit, expected in cases:
            with self.subTest(label):
                data = self.good()
                if edit is None:
                    data = []
                else:
                    edit(data)
                message = self.problem(data)
                self.assertIsNotNone(message, "the registry was accepted")
                self.assertTrue(message.startswith("tools/target_watch.json"), message)
                self.assertIn(expected, message)
                self.assertEqual(len(message.splitlines()), 1, message)

    def test_missing_and_unreadable_registries(self):
        self.assertIn("not valid JSON", self.problem("{not json"))
        self.assertIn("not valid JSON", self.problem(""))
        os.remove(os.path.join(self._tmp.name, "tools", "target_watch.json"))
        with self.assertRaisesRegex(target_watch.ps.PackError, "tools/target_watch.json not found"):
            target_watch.load_registry(FakeRepo(self._tmp.name))

    def test_a_broken_registry_or_packs_file_is_exit_code_one_with_one_error_line(self):
        cases = [
            ("registry missing", lambda: os.remove(os.path.join(self.lynx, "tools", "target_watch.json")), "not found"),
            ("registry not json", lambda: self.write("tools/target_watch.json", "{not json"), "not valid JSON"),
            ("pack not in packs.json", lambda: self.set_registry({"demo": self.entry(pack="gone")}),
             "pack 'gone' is not in packs/packs.json"),
            ("packs.json broken", lambda: self.write("packs/packs.json", "{"), "packs/packs.json is not valid JSON"),
        ]
        for label, damage, expected in cases:
            with self.subTest(label):
                self.set_registry({"demo": self.entry()})
                self.write("packs/packs.json", json.dumps({"packs": {"demo": {"upstream": PACK_URL, "ref": "v1"}}}))
                damage()
                result = self.tool("check")
                self.assertEqual(result.code, 1, result.text)
                self.assertEqual(result.out, "")
                self.assertTrue(result.err.startswith("error: "), result.err)
                self.assertIn(expected, result.err)
                self.assertEqual(len(result.err.splitlines()), 1, result.err)


class SafetyAndOptionTests(TargetCase):
    def state(self):
        return {"status": self.git("status", "--porcelain"), "index": self.read(".git/index"),
                "staged": self.git("diff", "--cached"), "head": self.git("rev-parse", "HEAD"),
                "refs": self.git("for-each-ref"), "files": sorted(
                    os.path.join(dirpath, name) for dirpath, _, names in os.walk(self.base)
                    for name in names if ".git" + os.sep not in os.path.join(dirpath, name))}

    def test_check_changes_nothing_in_a_dirty_tree(self):
        self.upstream(release=kt("2.0", 200), head=kt("2.0", 200))
        self.write("packs/demo/" + FILE, kt("9.9", 999))               # a staged edit and then an unstaged one:
        self.git("add", "packs/demo/" + FILE)                          # HEAD is what counts
        self.write("packs/demo/" + FILE, kt("8.8", 888))
        self.write("junk.txt", "outside\n")
        self.git("add", "junk.txt")
        before = self.state()           # the git calls in here may refresh the index file; check itself must not
        result = self.check()
        self.assertIn("ours=1.0", self.line(result))
        self.assertEqual(self.state(), before)
        self.assertFalse(os.path.exists(os.path.join(self.lynx, ".git", "shallow")))

    def test_apks_defaults_to_the_folder_beside_the_repo_and_can_be_given(self):
        self.upstream(release=kt("2.0", 200), head=kt("2.0", 200))
        self.app_file("com.demo.app", "2.0")                           # <tmp>/apks, beside <tmp>/lynx
        self.assertIn("app file: present", self.line(self.check()))
        self.assertIn("app file: present", self.line(self.tool("check", cwd=os.path.join(self.lynx, "tools"))))
        elsewhere = os.path.join(self.base, "elsewhere")
        os.makedirs(elsewhere)
        self.assertIn("app file: MISSING", self.line(self.check("--apks", elsewhere)))
        self.write("com.demo.app/2.0/x.apk", b"x", root=elsewhere)
        self.assertIn("app file: present", self.line(self.check("--apks", elsewhere)))
        shutil.rmtree(self.apks)                                       # no folder at all: every file is missing
        self.assertIn("app file: MISSING", self.line(self.check()))
        result = self.tool("check", "--apks", os.path.join(self.base, "no-such-folder"))
        self.assertEqual(result.code, 1, result.text)
        self.assertIn("--apks", result.err)


class FetchTests(unittest.TestCase):
    """The network functions, with urlopen and gh replaced."""

    @staticmethod
    def http_error(code):
        return urllib.error.HTTPError("https://example.invalid", code, "x", {}, None)

    def test_a_missing_file_is_final_and_named(self):
        with mock.patch("urllib.request.urlopen", side_effect=self.http_error(404)), \
                mock.patch.object(target_watch.subprocess, "run") as gh:
            with self.assertRaisesRegex(target_watch.ps.PackError, "src/A.kt is not in acme/demo at v1: HTTP 404"):
                target_watch.fetch_file("acme/demo", "v1", "src/A.kt")
        gh.assert_not_called()

    def test_a_refusal_or_network_error_falls_back_to_gh_and_without_gh_says_so(self):
        reply = mock.Mock(returncode=0, stdout=b'TARGET_VERSION = "9"\n', stderr=b"")
        for failure in (self.http_error(429), self.http_error(403), urllib.error.URLError("no route")):
            with self.subTest(type(failure).__name__):
                with mock.patch("urllib.request.urlopen", side_effect=failure), \
                        mock.patch.object(target_watch.shutil, "which", return_value="gh"), \
                        mock.patch.object(target_watch.subprocess, "run", return_value=reply) as gh:
                    self.assertEqual(target_watch.fetch_file("acme/demo", "v1", "src/A.kt"), 'TARGET_VERSION = "9"\n')
                args = gh.call_args[0][0]
                self.assertEqual(args[:2], ["gh", "api"])
                self.assertTrue(any("repos/acme/demo/contents/src/A.kt?ref=v1" in a for a in args), args)
        with mock.patch("urllib.request.urlopen", side_effect=self.http_error(429)), \
                mock.patch.object(target_watch.shutil, "which", return_value=None):
            with self.assertRaisesRegex(target_watch.ps.PackError, "rate limited, gh not found"):
                target_watch.fetch_file("acme/demo", "v1", "src/A.kt")


if __name__ == "__main__":
    unittest.main()
