# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tests for Lynx's part of the own-ads guard in tools/audit.py (the apps Lynx added to Loki's list of apps with their
own ad removal). Run from the repo root:

    python -m unittest tools/test_audit_lynx.py -v
"""

import os
import re
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True      # keep tools/ free of __pycache__ files
import audit  # noqa: E402

KOTLIN = os.path.join(os.path.dirname(HERE), "patches", "src", "main", "kotlin")


def read(*parts):
    with open(os.path.join(KOTLIN, *parts), encoding="utf-8") as handle:
        return handle.read()


class OwnAdsListOfTheRealTree(unittest.TestCase):
    """The bundle itself: every Lynx app with its own ad removal is skipped by 'Remove ads and trackers'."""

    def test_every_pinkfong_game_is_listed(self):
        games = re.findall(r'packageName = "([^"]+)"', read("app", "pinkfong", "patches", "shared", "Constants.kt"))
        self.assertGreaterEqual(len(games), 17)
        self.assertEqual(sorted(set(games) - audit.own_ads_listed()), [])

    def test_amazon_and_video_converter_are_listed(self):
        for app in ("amazon", "videoconverter"):
            with self.subTest(app):
                package = re.search(r'const val PACKAGE = "([^"]+)"',
                                    read("app", app, "patches", "shared", "Constants.kt")).group(1)
                self.assertIn(package, audit.own_ads_listed())

    def test_the_guard_finds_nothing_in_the_bundle(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        audit.check_own_ads_guard()
        self.assertEqual(audit.failures, [])


class OwnAdsGuardOnAFakeTree(unittest.TestCase):
    GENERIC = ("private val APPS_WITH_OWN_AD_REMOVAL = setOf(\n"
               '    "com.listed.app",\n'
               ")%s\n")

    def setUp(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        patcher = mock.patch.object(audit, "PATCHES", self.tmp.name)
        patcher.start()
        self.addCleanup(patcher.stop)

    def write(self, relative, text):
        path = os.path.join(self.tmp.name, *relative.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def generic(self, tail=""):
        self.write("app/loki/patches/universal/RemoveAdsAndTrackersPatch.kt", self.GENERIC % tail)

    def app(self, name, folder, package):
        self.write(f"app/{name}/patches/{folder}/Hide.kt", "")
        self.write(f"app/{name}/patches/shared/Constants.kt", f'const val PACKAGE = "{package}"\n')

    def test_an_app_missing_from_the_list_is_reported(self):
        self.generic()
        self.app("other", "ads", "com.other.app")
        audit.check_own_ads_guard()
        self.assertEqual([failure[0] for failure in audit.failures], ["own ads guard"])

    def test_a_listed_app_passes(self):
        self.generic()
        self.app("listed", "ads", "com.listed.app")
        audit.check_own_ads_guard()
        self.assertEqual(audit.failures, [])

    def test_removeads_folder_is_audited_too(self):
        self.generic()
        self.app("shop", "removeads", "com.shop.app")
        audit.check_own_ads_guard()
        self.assertEqual(len(audit.failures), 1)

    def test_pinkfong_games_come_from_their_own_list(self):
        self.generic("\n    + PinkfongConstants.ALL_GAMES.map { it.packageName }")
        self.write("app/pinkfong/patches/shared/Constants.kt",
                   'val ONE = Compatibility(packageName = "kr.example.one")\n'
                   'val TWO = Compatibility(packageName = "kr.example.two")\n')
        self.write("app/pinkfong/patches/ads/Hide.kt", "")
        self.assertEqual(audit.own_ads_listed(), {"com.listed.app"})   # not read: ALL_GAMES is not on the closing line
        self.generic(" + PinkfongConstants.ALL_GAMES.map { it.packageName }")
        self.assertEqual(audit.own_ads_listed(), {"com.listed.app", "kr.example.one", "kr.example.two"})
        audit.check_own_ads_guard()
        self.assertEqual(audit.failures, [])


if __name__ == "__main__":
    unittest.main()
