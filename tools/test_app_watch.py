# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tests for tools/app_watch.py. Run from the repo root, no network needed:

    python -m unittest tools/test_app_watch.py -v

The command tests build a throwaway fake "lynx" repo in a temp dir (with a copy of the tool and of the two modules
it imports, a registry and a Constants file) and run the tool against it. Git is isolated from this machine's own
config. The Google Play pages come from a JSON file named by APP_WATCH_TEST_FIXTURE, so nothing is fetched. The
fetch function is tested with a mock, and one test reads the real registry of this repo against the real HEAD.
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
import app_watch  # noqa: E402

REPO_ROOT = os.path.dirname(HERE)
FIXTURE_ENV = "APP_WATCH_TEST_FIXTURE"
FILE = "patches/Constants.kt"
DEMO = "com.demo.app"
GAMES = {"com.kooapps.pianotiles2gp", "com.ningningstudio.kpopmagictiles", "com.bunbunstudio.magicblocktiles",
         "com.youmusic.magictiles"}


def compatibility(package, *versions):
    """One Compatibility block as the real files write it, with the "any other version" entry at the end."""
    targets = "".join(f'            AppTarget(version = "{v}"),\n' for v in versions)
    return (f'    val COMPATIBILITY_{package.replace(".", "_").upper()} = Compatibility(\n'
            f'        name = "Demo (beta)",\n        packageName = "{package}",\n'
            '        apkFileType = ApkFileType.XAPK,\n        appIconColor = 0x123456,\n'
            f'        targets = listOf(\n{targets}            AppTarget(version = null, isExperimental = true),\n'
            '        ),\n    )\n\n')


def constants(*blocks, head=""):
    return ("package app.demo\n\nimport app.morphe.patcher.patch.*\n\n"
            "/** Each Compatibility is spelled out. */\n"
            "object Constants {\n" + head + "".join(blocks) + "}\n")


def page(*versions):
    """A store page whose data holds these versions, as Google Play writes it."""
    data = ",".join(f'[[["{v}"]],[[[36]],[[[24,"7.0"]]]]]' for v in versions)
    return f"<html><script>AF_initDataCallback({{data:[null,null,{data},null]}});</script></html>"


# what a page holds for an app whose version differs between devices (seen 2026-12-24, YouTube, Facebook, Waze)
VARYING_PAGE = "<html><script>[null,null,null,[[null,[]],[[[37]],[[[29,\"10\"]]]]],null]</script></html>"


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


class AppCase(unittest.TestCase):
    """A fake lynx repo at <tmp>/lynx and a fixture that plays Google Play."""

    def setUp(self):
        kw = {"ignore_cleanup_errors": True} if sys.version_info >= (3, 10) else {}
        self._tmp = tempfile.TemporaryDirectory(prefix="app-watch-test-", **kw)
        self.addCleanup(self._tmp.cleanup)
        self.base = self._tmp.name
        empty = os.path.join(self.base, "empty.gitconfig")
        open(empty, "w").close()
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=empty, GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0")
        for key in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE"):
            self.env.pop(key, None)
        self.lynx = os.path.join(self.base, "lynx")
        os.makedirs(os.path.join(self.lynx, "tools"))
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "core.autocrlf", "false")
        self.git("config", "commit.gpgsign", "false")
        for name in ("app_watch.py", "target_watch.py", "pack_sync.py"):
            shutil.copy(os.path.join(HERE, name), os.path.join(self.lynx, "tools", name))
        self.fixture = {}
        self.fixture_path = os.path.join(self.base, "fixture.json")
        self.env[FIXTURE_ENV] = self.fixture_path
        self.write_fixture()
        self.set_ours(constants(compatibility(DEMO, "1.0")))
        self.set_registry([self.entry()])

    # --- helpers

    def git(self, *args):
        proc = subprocess.run(["git", *args], cwd=self.lynx, env=self.env, capture_output=True)
        if proc.returncode != 0:
            raise AssertionError(f"git {' '.join(args)} failed: {proc.stderr.decode('utf-8', 'replace')}")
        return proc.stdout.decode("utf-8", "replace").rstrip("\r\n")

    def write(self, rel, data):
        path = os.path.join(self.lynx, *rel.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as handle:
            handle.write(data.encode("utf-8"))

    def set_ours(self, text, path=FILE):
        """Our file at HEAD (committed: the tool reads HEAD, never the working tree)."""
        self.write(path, text)
        self.git("add", path)
        self.git("commit", "-q", "-m", "test: ours", "--allow-empty")

    @staticmethod
    def entry(name="Demo", package=DEMO, file=FILE):
        return {"name": name, "package": package, "file": file}

    def set_registry(self, apps):
        self.write("tools/app_watch.json", json.dumps({"apps": apps}, indent=2) + "\n")

    def write_fixture(self):
        with open(self.fixture_path, "w", encoding="utf-8") as handle:
            json.dump(self.fixture, handle)

    def store(self, value, package=DEMO):
        """What Google Play answers for a package: a page's text, or {"error": ...}."""
        self.fixture[package] = value
        self.write_fixture()

    def tool(self, *args, cwd=None):
        proc = subprocess.run([sys.executable, os.path.join(self.lynx, "tools", "app_watch.py"), *args],
                              cwd=cwd or self.lynx, env=self.env, capture_output=True)
        return Result(proc)

    def check(self):
        result = self.tool("check")
        self.assertEqual(result.code, 0, result.text)
        return result

    @staticmethod
    def line(result, name="Demo"):
        lines = [line for line in result.out.splitlines() if line.startswith(name + " ")]
        assert len(lines) == 1, result.out
        return lines[0]

    @staticmethod
    def summary(new="-", unknown="-"):
        return f"summary: NEW-VERSION: {new} | UNKNOWN: {unknown}"

    def state_of(self, ours, theirs):
        """The state `check` gives when our patches list the versions `ours` and the store shows `theirs`."""
        self.set_ours(constants(compatibility(DEMO, *ours)))
        self.store(page(theirs))
        return self.line(self.check()).rsplit("-> ", 1)[1]


class CheckTests(AppCase):
    def test_ok_when_the_store_shows_a_version_we_list(self):
        self.store(page("1.0"))
        result = self.check()
        self.assertEqual(self.line(result), "Demo  ours=1.0  store=1.0  -> OK")
        self.assertEqual(result.out.splitlines()[-1], self.summary())
        self.assertEqual(len(result.out.splitlines()), 2, result.out)

    def test_new_version_when_the_store_is_newer_than_every_version_we_list(self):
        self.set_ours(constants(compatibility(DEMO, "1.13.4", "1.13.5")))
        self.store(page("1.13.8"))
        result = self.check()
        self.assertEqual(self.line(result), "Demo  ours=1.13.4,1.13.5  store=1.13.8  -> NEW-VERSION")
        self.assertEqual(result.out.splitlines()[-1], self.summary(new="Demo"))

    def test_versions_are_compared_by_their_numbers_and_only_a_newer_one_counts(self):
        for ours, theirs, state in ((("5.9.0",), "5.10.0", "NEW-VERSION"), (("5.10.0",), "5.9.0", "OK"),
                                    (("13.106.102",), "13.122.005", "NEW-VERSION"),
                                    (("13.122.005",), "13.106.102", "OK"),
                                    (("13.122.005",), "13.122.5", "OK"),              # the same numbers
                                    (("1.0", "3.0"), "2.0", "OK"),                    # older than our newest
                                    (("1.0", "3.0"), "3.0.1", "NEW-VERSION")):
            with self.subTest(ours=ours, theirs=theirs):
                self.assertEqual(self.state_of(ours, theirs), state)

    def test_each_app_reads_the_compatibility_of_its_own_package_and_the_columns_line_up(self):
        self.set_ours(constants(compatibility("com.demo.one", "5.10.0"), compatibility("com.demo.two", "3.10.0")))
        self.set_registry([self.entry("Game One", "com.demo.one"), self.entry("The Second Game", "com.demo.two")])
        self.store(page("5.10.0"), "com.demo.one")
        self.store(page("3.11.0"), "com.demo.two")
        result = self.check()
        first, second = self.line(result, "Game One"), self.line(result, "The Second Game")
        self.assertIn("ours=5.10.0 ", first)
        self.assertTrue(first.endswith("-> OK"), first)
        self.assertIn("ours=3.10.0 ", second)
        self.assertTrue(second.endswith("-> NEW-VERSION"), second)
        for marker in ("ours=", "store=", "-> "):
            self.assertEqual(first.index(marker), second.index(marker), marker)
        self.assertEqual(result.out.splitlines()[-1], self.summary(new="The Second Game"))

    def test_unknown_says_why_and_one_failing_app_never_stops_the_others(self):
        names = ["Fetch", "Blank", "Two", "Varies", "Words", "Absent", "Nothing", "Nofile", "Fine"]
        packages = {name: f"com.demo.{name.lower()}" for name in names}
        self.set_ours(constants(*[compatibility(packages[name], "1.0") for name in names
                                  if name not in ("Absent", "Nothing", "Nofile")],
                                compatibility(packages["Nothing"])))
        self.set_registry([self.entry(name, packages[name], "patches/Gone.kt" if name == "Nofile" else FILE)
                           for name in names])
        pages = {"Fetch": {"error": "HTTP 429"}, "Blank": "<html>nothing</html>", "Two": page("1.1", "1.2"),
                 "Varies": VARYING_PAGE, "Words": '<html>[[["Varies with device"]]</html>', "Fine": page("2.0")}
        for name in names:
            self.store(pages.get(name, page("1.0")), packages[name])
        result = self.check()
        for name, ours, store, reason in (
                ("Fetch", "1.0", "?", "fetch failed: HTTP 429"),
                ("Blank", "1.0", "?", "no version on the page"),
                ("Two", "1.0", "?", "2 different versions on the page: 1.1, 1.2"),
                ("Varies", "1.0", "?", "Varies with device"),
                ("Words", "1.0", "?", "Varies with device"),
                ("Absent", "?", "1.0", "our versions unreadable: no Compatibility for com.demo.absent"),
                ("Nothing", "?", "1.0",
                 "our versions unreadable: the Compatibility of com.demo.nothing lists no version"),
                ("Nofile", "?", "1.0", "our versions unreadable: patches/Gone.kt is not in HEAD of this repo")):
            with self.subTest(name):
                line = self.line(result, name)
                self.assertIn(f"ours={ours} ", line)
                self.assertIn(f"store={store} ", line)
                self.assertTrue(line.endswith(f"-> UNKNOWN ({reason})"), line)
        self.assertTrue(self.line(result, "Fine").endswith("-> NEW-VERSION"), result.out)
        self.assertEqual(result.out.splitlines()[-1],
                         self.summary(new="Fine", unknown="Fetch, Blank, Two, Varies, Words, Absent, Nothing, Nofile"))
        self.assertEqual(len(result.out.splitlines()), len(names) + 1, result.out)

    def test_a_page_that_repeats_one_version_has_one_version(self):
        self.store(page("1.0", "1.0"))
        self.assertTrue(self.line(self.check()).endswith("-> OK"))

    def test_check_reads_head_and_changes_nothing_in_a_dirty_tree(self):
        self.store(page("9.9"))
        self.write(FILE, constants(compatibility(DEMO, "9.9")))           # a staged edit, then an unstaged one:
        self.git("add", FILE)                                             # HEAD is what counts
        self.write(FILE, constants(compatibility(DEMO, "8.8")))
        self.write("junk.txt", "outside\n")

        def state():
            status = self.git("status", "--porcelain")       # first: it may refresh the index file
            with open(os.path.join(self.lynx, ".git", "index"), "rb") as handle:
                index = handle.read()
            files = sorted(os.path.join(folder, name) for folder, _, names in os.walk(self.base)
                           for name in names if ".git" + os.sep not in os.path.join(folder, name))
            return (status, index, self.git("diff", "--cached"), self.git("rev-parse", "HEAD"),
                    self.git("for-each-ref"), files)

        before = state()                # the git calls in here may refresh the index file; check itself must not
        result = self.check()
        self.assertEqual(self.line(result), "Demo  ours=1.0  store=9.9  -> NEW-VERSION")
        self.assertEqual(state(), before)


class OurVersionsTests(unittest.TestCase):
    """What our_versions reads out of a Constants file, in the two shapes the real files have."""

    def test_a_package_given_as_a_const_val_and_brackets_and_comments_around_it(self):
        text = constants(
            '    // AppTarget(version = "7.7") and a Compatibility( in a comment are not ours\n'
            '    /* AppTarget(version = "8.8"), */\n'
            '    val COMPATIBILITY_GAME = Compatibility(\n'
            '        name = "Game (the ) one)",\n'
            '        packageName = PACKAGE,\n'
            '        targets = listOf(\n'
            '            AppTarget(version = "1.13.5"),  // AppTarget(version = "9.9")\n'
            '            AppTarget(version = null, isExperimental = true),\n'
            '        ),\n'
            '    )\n',
            head='    const val PACKAGE = "com.demo.app"\n    const val OTHER = "Lapp/demo/Thing;"\n')
        self.assertEqual(app_watch.our_versions(text, DEMO), ["1.13.5"])

    def test_every_version_of_the_right_block_in_order_each_once_const_vals_included(self):
        text = constants(
            compatibility("com.demo.other", "9.0"),
            '    val A = Compatibility(\n        packageName = "com.demo.app",\n        targets = listOf(AppTarget('
            'version = "2.0"), AppTarget(version = NEXT), AppTarget(version = "2.0")),\n    )\n',
            head='    const val NEXT: String = "2.1"\n')
        self.assertEqual(app_watch.our_versions(text, DEMO), ["2.0", "2.1"])

    def test_what_cannot_be_read_is_an_error_and_never_an_empty_list(self):
        block = 'val A = Compatibility(packageName = "com.demo.app", targets = listOf({}))'
        for text, problem in (
                ('val A = Compatibility(packageName = "com.other.app")', "no Compatibility for com.demo.app"),
                ('val A = Compatibility(packageName = "com.demo.app", targets = SHARED)', "lists no version"),
                (block.format("AppTarget(version = null)"), "lists no version"),
                (block.format("AppTarget(version = VERSION)"), "not a string or a const val"),
                (block.format('AppTarget("1.0")'), "no readable version"),
                (block.format('AppTarget(version = "1 0")'), "not a plain version name"),
                ('val A = Compatibility(packageName = "com.demo.app",', "no closing bracket")):
            with self.subTest(problem):
                with self.assertRaisesRegex(app_watch.ps.PackError, problem):
                    app_watch.our_versions(text, DEMO)


class RegistryTests(AppCase):
    def problem(self, data):
        """The error text load_registry gives for a registry (a dict or raw text), or None when it loads."""
        os.makedirs(os.path.join(self.base, "tools"), exist_ok=True)
        with open(os.path.join(self.base, "tools", "app_watch.json"), "w", encoding="utf-8") as handle:
            handle.write(data if isinstance(data, str) else json.dumps(data))
        try:
            app_watch.load_registry(FakeRepo(self.base))
        except app_watch.ps.PackError as exc:
            return str(exc)
        return None

    def test_the_shipped_registry_reads_a_version_for_every_game_from_the_real_constants_files(self):
        apps = app_watch.load_registry(FakeRepo(REPO_ROOT))
        self.assertLessEqual(GAMES, {app["package"] for app in apps})
        for app in apps:
            with self.subTest(app["name"]):
                proc = subprocess.run(["git", "show", f"HEAD:{app['file']}"], cwd=REPO_ROOT, capture_output=True)
                self.assertEqual(proc.returncode, 0, f"{app['file']} is not in HEAD")
                self.assertTrue(app_watch.our_versions(proc.stdout.decode("utf-8"), app["package"]))

    def test_every_mistake_is_one_line_naming_the_registry_and_the_problem(self):
        def good():
            return {"apps": [self.entry(), self.entry("Other", "com.other.app", "a/b.kt")]}

        self.assertIsNone(self.problem(good()))
        self.assertIsNone(self.problem({"apps": []}))
        cases = [
            ("unknown top-level key", lambda d: d.update(extra=1), "unknown key 'extra'"),
            ("apps is an object", lambda d: d.update(apps={}), "apps must be a list"),
            ("entry is not an object", lambda d: d["apps"].append([]), "apps entry 3 must be an object"),
            ("unknown key", lambda d: d["apps"][0].update(path="x"), "apps entry 1 has unknown key 'path'"),
            ("no name", lambda d: d["apps"][0].pop("name"), "apps entry 1.name must be"),
            ("odd name", lambda d: d["apps"][0].update(name=" x "), "apps entry 1.name must be"),
            ("bad package", lambda d: d["apps"][0].update(package="x"), "apps entry 1.package must be"),
            ("no file", lambda d: d["apps"][1].pop("file"), "apps entry 2.file must be a repo path"),
            ("file with ..", lambda d: d["apps"][0].update(file="a/../b"), "apps entry 1.file must be a repo path"),
            ("name twice", lambda d: d["apps"][1].update(name="Demo"), "apps entry 2.name 'Demo' is listed twice"),
            ("package twice", lambda d: d["apps"][1].update(package=DEMO), "is listed twice"),
        ]
        for label, edit, expected in cases:
            with self.subTest(label):
                data = good()
                edit(data)
                message = self.problem(data)
                self.assertIsNotNone(message, "the registry was accepted")
                self.assertTrue(message.startswith("tools/app_watch.json"), message)
                self.assertIn(expected, message)
                self.assertEqual(len(message.splitlines()), 1, message)

    def test_a_missing_or_broken_registry_is_exit_code_one_with_one_error_line(self):
        for label, damage, expected in (
                ("broken", lambda: self.write("tools/app_watch.json", "{not json"), "not valid JSON"),
                ("missing", lambda: os.remove(os.path.join(self.lynx, "tools", "app_watch.json")), "not found")):
            with self.subTest(label):
                damage()
                result = self.tool("check")
                self.assertEqual(result.code, 1, result.text)
                self.assertEqual(result.out, "")
                self.assertTrue(result.err.startswith("error: tools/app_watch.json"), result.err)
                self.assertIn(expected, result.err)
                self.assertEqual(len(result.err.splitlines()), 1, result.err)


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def read(self, amount=None):
        return self.data[:amount]


class FetchTests(unittest.TestCase):
    """The network function, with urlopen replaced."""

    def test_the_request_is_the_public_page_with_a_plain_user_agent_and_nothing_else(self):
        with mock.patch("urllib.request.urlopen", return_value=FakeResponse(b"<html>x</html>")) as urlopen:
            self.assertEqual(app_watch.fetch_page(DEMO), "<html>x</html>")
        request = urlopen.call_args[0][0]
        self.assertEqual(request.full_url,
                         "https://play.google.com/store/apps/details?id=com.demo.app&hl=en&gl=us")
        self.assertIsNone(request.data)
        self.assertEqual(dict(request.header_items()),
                         {"User-agent": "Mozilla/5.0", "Accept": "text/html", "Accept-language": "en-US"})
        self.assertEqual(urlopen.call_args[1], {"timeout": app_watch.TIMEOUT})

    def test_a_page_over_the_size_limit_is_refused(self):
        with mock.patch.object(app_watch, "MAX_BYTES", 10), \
                mock.patch("urllib.request.urlopen", return_value=FakeResponse(b"x" * 10)):
            self.assertEqual(app_watch.fetch_page(DEMO), "x" * 10)
        with mock.patch.object(app_watch, "MAX_BYTES", 10), \
                mock.patch("urllib.request.urlopen", return_value=FakeResponse(b"x" * 11)):
            with self.assertRaisesRegex(app_watch.ps.PackError, "fetch failed: the page is larger than"):
                app_watch.fetch_page(DEMO)

    def test_a_failed_fetch_is_named(self):
        for failure, expected in ((urllib.error.HTTPError("u", 404, "x", {}, None), "fetch failed: HTTP 404"),
                                  (urllib.error.URLError("no route"), "fetch failed: no route"),
                                  (TimeoutError("timed out"), "fetch failed: timed out")):
            with self.subTest(expected):
                with mock.patch("urllib.request.urlopen", side_effect=failure):
                    with self.assertRaisesRegex(app_watch.ps.PackError, expected):
                        app_watch.fetch_page(DEMO)


if __name__ == "__main__":
    unittest.main()
