/*
 * Copyright (C) 2026 Lokesh Sparrow
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

// The extension is a plain Java library that is compiled into the patched app. Its only
// module-specific configuration is the namespace and the lint baseline below; everything else
// (compile options) comes from the Morphe extension plugin.

extension {
    name = "extensions/extension.mpe"
}

android {
    // Historical name, kept so that no file and no future Loki merge has to change: the package now holds the
    // settings screen that every patched app shares.
    namespace = "app.linkedin.extension"

    // The Doc Scanner menu (app.loki.extension) was written against newer APIs than this
    // extension's minimum. Its 45 findings are recorded here instead of being fixed twice:
    // that menu is temporary, Loki's own settings screen replaces it during the 3.0 merge.
    // Regenerate with `:extensions:extension:updateLintBaseline` and delete the file once
    // app/loki/extension is gone.
    lint {
        baseline = file("lint-baseline.xml")
    }
}

// Plain JVM unit tests (AmazonUrlsTest and the others): they have no Android dependency.
dependencies {
    testImplementation(libs.junit)
}
