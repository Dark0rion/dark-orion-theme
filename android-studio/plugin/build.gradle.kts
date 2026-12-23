plugins {
    id("java")
    id("org.jetbrains.intellij.platform") version "2.20.1"
}

group = "dev.joshue"
version = "0.1.0"

repositories {
    mavenCentral()
    intellijPlatform {
        defaultRepositories()
    }
}

dependencies {
    intellijPlatform {
        // The plugin has no code, so it is built against a stable IntelliJ release
        // and loads in any IDE from `sinceBuild` onward, Android Studio included.
        intellijIdeaCommunity("2024.3")
    }
}

intellijPlatform {
    pluginConfiguration {
        ideaVersion {
            sinceBuild = "243"
            // No upper bound: a theme does not depend on internal APIs.
            untilBuild = provider { null }
        }
    }
    // Nothing to index for settings search in a theme-only plugin.
    buildSearchableOptions = false
}

java {
    sourceCompatibility = JavaVersion.VERSION_17
    targetCompatibility = JavaVersion.VERSION_17
}
