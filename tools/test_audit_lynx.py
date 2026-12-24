# Copyright (C) 2026 xhyxfxxc
# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tests for Lynx's own checks in tools/audit.py: the own-ads guard (the apps Lynx added to Loki's list of apps with
their own ad removal) and the checks that LinkedIn and Gboard stay out of the bundle. Run from the repo root:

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

    def test_every_piano_game_is_listed(self):
        games = re.findall(r'packageName = "([^"]+)"', read("app", "pianogames", "patches", "shared", "Constants.kt"))
        games.append(re.search(r'const val PACKAGE = "([^"]+)"',
                               read("app", "pianotiles2", "patches", "shared", "Constants.kt")).group(1))
        self.assertEqual(len(games), 4)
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


class NoLinkedInInTheRealTree(unittest.TestCase):
    """LinkedIn was removed from Lynx on 2026-12-07; nothing of it may be in the bundle, the extension or apps.json."""

    def test_the_real_tree_has_no_linkedin_patches(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        audit.check_no_linkedin()
        self.assertEqual(audit.failures, [])


class NoLinkedInOnAFakeTree(unittest.TestCase):
    def setUp(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for name, value in (("ROOT", self.tmp.name),
                            ("PATCHES", os.path.join(self.tmp.name, "kotlin")),
                            ("EXTENSION", os.path.join(self.tmp.name, "java"))):
            patcher = mock.patch.object(audit, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def write(self, relative, text=""):
        path = os.path.join(self.tmp.name, *relative.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def found(self):
        audit.check_no_linkedin()
        return [(failure[0], failure[1].replace(os.sep, "/")) for failure in audit.failures]

    def test_a_clean_tree_passes_and_the_extension_package_name_is_allowed(self):
        self.write("kotlin/app/amazon/Patch.kt", 'const val PACKAGE = "com.amazon.mShop.android.shopping"')
        self.write("java/app/linkedin/extension/SettingsActivity.java", "package app.linkedin.extension;")
        self.write("apps.json", '{"apps": {"com.truecaller": {}}}')
        self.assertEqual(self.found(), [])

    def test_the_patch_folder_is_reported(self):
        self.write("kotlin/app/linkedin/patches/shared/Constants.kt", "")
        self.assertEqual(self.found(), [("linkedin", "kotlin/app/linkedin")])

    def test_the_app_named_in_a_patch_or_the_extension_or_apps_json_is_reported(self):
        self.write("kotlin/app/other/Patch.kt", 'packageName = "com.linkedin.android"')
        self.write("java/app/loki/extension/Row.java", 'String pkg = "com.linkedin.android";')
        self.write("apps.json", '{"apps": {"com.linkedin.android": {}}}')
        self.assertEqual(sorted(self.found()), [("linkedin", "apps.json"),
                                                 ("linkedin", "java/app/loki/extension/Row.java"),
                                                 ("linkedin", "kotlin/app/other/Patch.kt")])


class NoGboardInTheRealTree(unittest.TestCase):
    """Gboard was left out of Lynx on 2026-12-01; nothing of it may be in the bundle, the extension or apps.json."""

    def test_the_real_tree_has_no_gboard(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        audit.check_no_gboard()
        self.assertEqual(audit.failures, [])


class NoGboardOnAFakeTree(unittest.TestCase):
    def setUp(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for name, value in (("ROOT", self.tmp.name),
                            ("PATCHES", os.path.join(self.tmp.name, "kotlin")),
                            ("EXTENSION", os.path.join(self.tmp.name, "java"))):
            patcher = mock.patch.object(audit, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def write(self, relative, text=""):
        path = os.path.join(self.tmp.name, *relative.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def found(self):
        audit.check_no_gboard()
        return sorted((failure[0], failure[1].replace(os.sep, "/")) for failure in audit.failures)

    def test_a_clean_tree_passes(self):
        self.write("kotlin/app/gphotos/Patch.kt", 'packageName = "com.google.android.apps.photos"')
        self.write("apps.json", '{"apps": {"com.truecaller": {}}}')
        self.assertEqual(self.found(), [])

    def test_the_patch_and_resource_folders_are_reported(self):
        self.write("kotlin/app/gboard/patches/shared/Constants.kt", "")
        self.write("patches/src/main/resources/gboard/clearurls.json", "{}")
        self.assertEqual(self.found(), [("gboard", "kotlin/app/gboard"),
                                        ("gboard", "patches/src/main/resources/gboard")])

    def test_an_extension_class_and_the_named_app_are_reported(self):
        self.write("java/app/loki/extension/GboardFlags.java", "")
        self.write("kotlin/app/other/Patch.kt", 'packageName = "com.google.android.inputmethod.latin"')
        self.write("apps.json", '{"apps": {"com.google.android.inputmethod.latin": {}}}')
        self.assertEqual(self.found(), [("gboard", "apps.json"),
                                        ("gboard", "java/app/loki/extension/GboardFlags.java"),
                                        ("gboard", "kotlin/app/other/Patch.kt")])


class ResourceListingOnAFakeTree(unittest.TestCase):
    def setUp(self):
        audit.failures.clear()
        self.addCleanup(audit.failures.clear)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        for name in ("ROOT", "PATCHES"):
            patcher = mock.patch.object(audit, name, self.tmp.name)
            patcher.start()
            self.addCleanup(patcher.stop)

    def found(self, **files):
        for name, text in files.items():
            with open(os.path.join(self.tmp.name, name + ".kt"), "w", encoding="utf-8") as handle:
                handle.write(text)
        audit.check_resource_listing()
        return sorted(failure[1] for failure in audit.failures)

    def test_listing_without_decode_is_reported(self):
        self.assertEqual(self.found(
            Direct='get("res/values").listFiles { it.isFile }',
            Held='val res = get("res")\n// decode("res/values*") is missing\nres.listFiles()',
        ), ["Direct.kt", "Held.kt"])

    def test_listing_after_decode_and_reading_one_file_pass(self):
        self.assertEqual(self.found(
            Decoded='decode("res/values*/strings.xml")\nget("res").listFiles()',
            One='if (get(path).exists()) document(path)\nBase64.getDecoder().decode(text)',
        ), [])


if __name__ == "__main__":
    unittest.main()
