group = "crimera"

val smaliRevision = libs.versions.smali.get()
configurations.configureEach {
    // Older libraries request the GitHub Packages group, which would bundle a second Patcher in the MPP.
    exclude(group = "app.morphe", module = "morphe-patcher")

    // Gradle orders smali's commit hashes as versions, so older transitive revisions can win.
    resolutionStrategy.eachDependency {
        if (requested.group == "com.github.MorpheApp.smali") useVersion(smaliRevision)
    }
}

patches {
    about {
        name = "Piko for X (Lynx build)"
        description = "Morphe patches focused on Twitter/X"
        source = "https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/x"
        author = "crimera, modified by xhyxfxxc"
        contact = "na"
        website = "https://github.com/xhyxfxxc/lynx-patches/tree/main/packs/x"
        license = "GNU General Public License v3.0"
    }
}

dependencies {
    compileOnly("com.github.REAndroid:ARSCLib:a28c6fb2a7")

    // Used by JsonGenerator.
    implementation(libs.gson)

    implementation(libs.morphe.patches.library)

    // Typed Dalvik emission (https://github.com/crimera/morphe-bytecode).
    implementation("crimera:morphe-bytecode:0.1.5")

    // Settings DSL and registry injection shared with the other piko patch sets.
    implementation(libs.piko.patches.library)

    testImplementation(kotlin("test"))
}

// Lynx: the Morphe plugin copies the runtime classpath jars into the bundle without declaring that the jar tasks
// of the included crimera library builds (see VENDORED.md) must run first. Declare it here.
tasks.named("jar") {
    gradle.includedBuilds.forEach { dependsOn(it.task(":jar")) }
}

tasks {
    processResources {
        dependsOn(":extensions:instagram:generateRecommendedFlags")
        from(rootProject.file("docs/mappings/recommended_flags")) {
            include("*.json")
            into("instagram/recommended_flags")
        }
        from(rootProject.file("NOTICE"))
        from(rootProject.file("extensions/instagram/src/main/java/app/morphe/extension/instagram/theme/mcu/LICENSE")) {
            into("licenses/material-color-utilities")
        }
    }
}

tasks {
    register<JavaExec>("checkStringResources") {
        description = "Checks resource strings for invalid formatting"

        dependsOn(compileKotlin)

        classpath = sourceSets["main"].runtimeClasspath
        mainClass.set("app.morphe.util.resource.CheckStringKt")
    }

    register<JavaExec>("checkExtensionDescriptors") {
        description = "Checks patch-side extension descriptors against the built extension dex files"
        group = "verification"

        dependsOn(classes)

        classpath = sourceSets["main"].runtimeClasspath
        mainClass.set("app.crimera.tools.lint.ExtensionDescriptorLinterKt")
        args(
            "--extensions=${layout.buildDirectory.dir("resources/main/extensions").get().asFile.absolutePath}",
            "--sources=${projectDir.resolve("src/main/kotlin").absolutePath}",
        )
        if (providers.gradleProperty("extensionDescriptorReportOnly").isPresent) {
            args("--report-only")
        }
    }

    register<JavaExec>("generatePatchesList") {
        description = "Build patch with patch list"

        dependsOn(build)

        classpath = sourceSets["main"].runtimeClasspath
        mainClass.set("app.morphe.util.PatchListGeneratorKt")
    }
    // Used by gradle-semantic-release-plugin.
    publish {
        dependsOn("generatePatchesList")
    }
}
