plugins {
    alias(libs.plugins.android.library)
}

android {
    namespace = "app.morphe.extension.newx.stub"
    // Lynx: 36 like the other extension modules (platform 34 is not installed here and the build would download it).
    compileSdk = 36

    defaultConfig {
        minSdk = 26
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}
