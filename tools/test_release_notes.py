# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tests for the skip list of .github/scripts/release_notes.py (commits that are left out of the release notes). Run from
the repo root, no network needed:

    python -m unittest tools/test_release_notes.py -v

Every test builds a throwaway git repo in a temp dir, with git isolated from this machine's own config, and runs the
script in it.
"""

import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / ".github" / "scripts" / "release_notes.py"
SKIP_FILE = REPO_ROOT / ".github" / "release-notes-skip.txt"
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__ files

spec = importlib.util.spec_from_file_location("release_notes", SCRIPT)
release_notes = importlib.util.module_from_spec(spec)
spec.loader.exec_module(release_notes)

APPS = {"apps": {"com.amazon.mShop.android.shopping": {"name": "Amazon Shopping", "slug": "amazon"},
                 "idm.internet.download.manager": {"name": "1DM", "slug": "1dm"}}}
PATCHES = {"patches": [{"name": "Hide ads", "compatiblePackages": [{"packageName": "com.amazon.mShop.android.shopping"}]}]}
HASH_A = "a" * 40
HASH_B = "b" * 40


class NotesCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        empty = self.dir / "empty.gitconfig"
        empty.write_text("", encoding="utf-8")
        self.env = dict(os.environ, GIT_CONFIG_GLOBAL=str(empty), GIT_CONFIG_NOSYSTEM="1", GIT_TERMINAL_PROMPT="0",
                        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
                        GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
        self.git("init", "-q", "-b", "main")
        self.git("config", "commit.gpgsign", "false")
        (self.dir / "apps.json").write_text(json.dumps(APPS), encoding="utf-8")
        (self.dir / "patches-list.json").write_text(json.dumps(PATCHES), encoding="utf-8")
        self.commit("chore: start")
        self.git("tag", "v1.0.0")

    def git(self, *args):
        done = subprocess.run(["git", *args], cwd=self.dir, env=self.env, capture_output=True, text=True, check=True)
        return done.stdout.strip()

    def commit(self, subject):
        self.git("commit", "-q", "--allow-empty", "-m", subject)
        return self.git("rev-parse", "HEAD")

    def skip_file(self, text):
        path = self.dir / "skip.txt"
        path.write_text(text, encoding="utf-8")
        return str(path)

    def notes(self, skip=None):
        args = [sys.executable, str(SCRIPT), "xhyxfxxc/lynx-patches", "2.0.0", "v1.0.0", "patches-list.json",
                "apps.json"]
        if skip is not None:
            args.append(skip)
        done = subprocess.run(args, cwd=self.dir, env=self.env, capture_output=True, text=True, check=True)
        return done.stdout, done.stderr


class SkipListTests(NotesCase):
    def test_a_skipped_commit_is_left_out_and_the_others_stay(self):
        self.commit("fix(amazon): the price card works again")
        drop = self.commit("feat(tasker): Tasker joins the bundle")
        also = self.commit("bump(amazon): Amazon Shopping 4.1.1276 is supported, next to 4.1.1272")
        notes, _ = self.notes(self.skip_file(f"{drop}\n{also}\n"))
        self.assertIn("**Amazon Shopping:** The price card works again.", notes)
        self.assertNotIn("Tasker", notes)
        self.assertNotIn("4.1.1272", notes)
        self.assertNotIn("### New Features", notes)       # its only line was skipped, so the section is gone
        self.assertNotIn("### Updated App Support", notes)

    def test_only_the_listed_hash_is_skipped_not_the_same_subject(self):
        first = self.commit("feat(1dm): 1DM joins the bundle")
        second = self.commit("feat(1dm): 1DM joins the bundle")     # another commit, same words, another hash
        notes, _ = self.notes(self.skip_file(first + "\n"))
        self.assertEqual(notes.count("1DM joins the bundle"), 1)    # the second one still counts
        notes, _ = self.notes(self.skip_file(f"{first}\n{second}\n"))
        self.assertEqual(notes.count("1DM joins the bundle"), 0)

    def test_without_a_skip_file_nothing_changes(self):
        self.commit("feat(tasker): Tasker joins the bundle")
        self.commit("fix(amazon): the price card works again")
        with_missing, _ = self.notes(str(self.dir / "no-such-file.txt"))
        self.assertIn("Tasker joins the bundle", with_missing)
        self.assertIn("The price card works again", with_missing)
        # No argument: the script reads the skip file of the repo it lives in. Its hashes are upstream commits that
        # are not in this throwaway repo, so it changes nothing here.
        with_default, _ = self.notes()
        self.assertEqual(with_missing.splitlines()[1:], with_default.splitlines()[1:])

    def test_an_empty_file_or_one_with_only_comments_changes_nothing(self):
        self.commit("feat(tasker): Tasker joins the bundle")
        for text in ("", "\n\n", "# only a comment\n", "   \n# another\n   # indented comment\n"):
            with self.subTest(text=text):
                notes, stderr = self.notes(self.skip_file(text))
                self.assertIn("Tasker joins the bundle", notes)
                self.assertEqual(stderr, "")

    def test_comments_and_blank_lines_are_ignored_around_a_hash(self):
        drop = self.commit("feat(tasker): Tasker joins the bundle")
        text = f"# why\n\n   \n{drop}   # inline reason\n# {HASH_A}\n"
        notes, stderr = self.notes(self.skip_file(text))
        self.assertNotIn("Tasker", notes)
        self.assertEqual(stderr, "")

    def test_a_hash_in_a_comment_does_not_skip(self):
        drop = self.commit("feat(tasker): Tasker joins the bundle")
        notes, _ = self.notes(self.skip_file(f"# {drop}\n"))
        self.assertIn("Tasker joins the bundle", notes)

    def test_upper_case_hashes_work(self):
        drop = self.commit("feat(tasker): Tasker joins the bundle")
        notes, _ = self.notes(self.skip_file(drop.upper() + "\n"))
        self.assertNotIn("Tasker", notes)

    def test_a_short_or_broken_entry_is_ignored_with_a_warning_and_never_stops_the_notes(self):
        drop = self.commit("feat(tasker): Tasker joins the bundle")
        notes, stderr = self.notes(self.skip_file(f"{drop[:12]}\nnot a hash\n"))
        self.assertIn("Tasker joins the bundle", notes)       # a short hash does not skip, however it matches
        self.assertIn("line 1", stderr)
        self.assertIn("line 2", stderr)

    def test_a_hash_that_is_not_in_the_range_is_harmless(self):
        self.commit("fix(amazon): the price card works again")
        notes, _ = self.notes(self.skip_file(HASH_B + "\n"))
        self.assertIn("The price card works again", notes)


class ProductNameTests(NotesCase):
    def test_an_upstream_line_that_names_the_product_says_lynx(self):
        self.commit("feat(amazon): the Loki Patches menu is reorganised with its own Price page")
        notes, _ = self.notes(self.skip_file(""))
        self.assertIn("The Lynx Patches menu is reorganised with its own Price page.", notes)
        self.assertNotIn("Loki", notes)


class ReadSkipTests(unittest.TestCase):
    def test_missing_file_gives_an_empty_set(self):
        self.assertEqual(release_notes.read_skip(Path(tempfile.gettempdir()) / "no-such-skip-file.txt"), set())

    def test_hashes_are_read_in_lower_case(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "skip.txt"
            path.write_text(f"# c\n{HASH_A.upper()}\n\n{HASH_B} # x\n", encoding="utf-8")
            self.assertEqual(release_notes.read_skip(path), {HASH_A, HASH_B})


class TheRepoSkipFileTests(unittest.TestCase):
    """The file this repo ships: the two upstream lines that are wrong in a Lynx release."""

    def test_it_lists_the_tasker_and_the_upstream_linkedin_bump_commits(self):
        self.assertEqual(release_notes.read_skip(SKIP_FILE), {
            "66de3c38d90c78c7f69d977cfc1ce385a5f37078",       # feat(tasker): Tasker joins the bundle
            "7cf372729b274820f4824989f25ed2ab2f899a13",       # bump(linkedin): ... next to 4.1.1272
        })


if __name__ == "__main__":
    unittest.main()
