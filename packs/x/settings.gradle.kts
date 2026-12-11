rootProject.name = "piko-twitter-patches"

buildCache {
    local {
        isEnabled = !System.getenv().containsKey("CI")
    }
}

pluginManagement {
    repositories {
        gradlePluginPortal()
        google()
        maven {
            name = "GitHubPackages"
            url = uri("https://maven.pkg.github.com/MorpheApp/registry")
            credentials {
                username = providers.gradleProperty("gpr.user").getOrElse(System.getenv("GITHUB_ACTOR"))
                password = providers.gradleProperty("gpr.key").getOrElse(System.getenv("GITHUB_TOKEN"))
            }
        }
    }
}

plugins {
    id("app.morphe.patches") version "1.3.4"
}

settings {
    extensions {
        defaultNamespace = "app.morphe.extension"

        // Must resolve to an absolute path (not relative),
        // otherwise the extensions in subfolders will fail to find the proguard config.
        proguardFiles(rootProject.projectDir.resolve("extensions/proguard-rules.pro").toString())
    }
}

// Lynx: the crimera libraries are never downloaded as prebuilt binaries. Their reviewed source is vendored in
// this folder (see VENDORED.md) and built as included builds; the build stops if a folder is missing.
// Typed bytecode emission (crimera:morphe-bytecode, https://github.com/crimera/morphe-bytecode).
val bytecodeBuild = listOf("../morphe-bytecode", "morphe-bytecode-lib")
    .map { rootDir.resolve(it) }
    .firstOrNull { it.resolve("settings.gradle.kts").exists() }
    ?: throw GradleException(
        "The crimera libraries must be built from the vendored source: morphe-bytecode-lib (or ../morphe-bytecode) " +
            "with a settings.gradle.kts was not found. See packs/x/VENDORED.md.",
    )
includeBuild(bytecodeBuild)

// Shared in-app code (piko-patches-library): app.crimera:piko-patches-library (patch-side infrastructure and the
// settings DSL) and app.crimera:piko-extension-library (in-app logging and themeable settings UI). Lynx builds
// both from the vendored source and fails if it is missing (see VENDORED.md).
val pikoLibraryBuild = listOf("../piko-patches-library", "piko-patches-library-lib")
    .map { rootDir.resolve(it) }
    .firstOrNull { it.resolve("settings.gradle.kts").exists() }
    ?: throw GradleException(
        "The crimera libraries must be built from the vendored source: piko-patches-library-lib (or ../piko-patches-library) " +
            "with a settings.gradle.kts was not found. See packs/x/VENDORED.md.",
    )
includeBuild(pikoLibraryBuild) {
    dependencySubstitution {
        substitute(module("app.crimera:piko-patches-library")).using(project(":"))
        substitute(module("app.crimera:piko-extension-library")).using(project(":extension"))
    }
}
