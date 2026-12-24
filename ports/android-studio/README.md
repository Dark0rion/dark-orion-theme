# Dark Orion for Android Studio and JetBrains IDEs

The Dark Orion editor color scheme for Android Studio. It also works in IntelliJ IDEA, WebStorm, PyCharm and other IDEs built on the IntelliJ platform.

## Install from the JetBrains Marketplace (recommended)

In your IDE open **Settings → Plugins → Marketplace**, search for **Dark Orion** and install it, then restart. You can also use the [Marketplace page](https://plugins.jetbrains.com/plugin/37633-dark-orion). Select **Dark Orion** in **Settings → Appearance & Behavior → Appearance → Theme**. The plugin includes the IDE theme and the editor color scheme.

## Install the editor scheme only

1. Download [`DarkOrion.icls`](DarkOrion.icls) (use the download button on the file page, or clone the repository).
2. In Android Studio, open **Settings** (`⌘,`) → **Editor → Color Scheme**.
3. Click the gear icon next to the scheme selector and choose **Import Scheme…**.
4. Select `DarkOrion.icls`, confirm the name and click **OK**.
5. Select **DarkOrion** in the scheme list.

Pair it with the built-in **Dark** (or Darcula) IDE theme in **Settings → Appearance & Behavior → Appearance**. This is an editor color scheme: it recolors the code, the console and Logcat, not the IDE chrome (panels, tabs, menus).

## Build the plugin from source

The `.icls` file only adds an editor color scheme. The plugin in [`plugin/`](plugin) adds the IDE theme too. Build it and install it from disk if you do not want to use the Marketplace:

1. Install a JDK 17 or newer (Android Studio's bundled JDK works) and [Gradle](https://gradle.org/install/) (`brew install gradle`).
2. Build the plugin:

   ```bash
   cd ports/android-studio/plugin
   gradle buildPlugin
   ```

   The first run downloads the IntelliJ platform and takes a few minutes. The result is `build/distributions/dark-orion-0.1.0.zip`.
3. In Android Studio: **Settings → Plugins → gear icon → Install Plugin from Disk…**, select the zip and restart.
4. Select **Dark Orion** in **Settings → Appearance & Behavior → Appearance → Theme**.

The plugin theme inherits from the platform's **Islands Dark** theme and redefines its gray and blue color scales with the Dark Orion palette, which recolors panels, tool windows, popups, selection, buttons and the editor together. It is registered for the **Islands** UI, the default in current Android Studio releases, and was tested on Android Studio 2026.2. IDEs still on the classic or New UI will not list it; use the `.icls` editor scheme there.

## What the scheme styles

- Code in every language: keywords, strings, numbers, comments, documentation comments, functions, classes and interfaces, constants, fields, variables and parameters, annotations, operators and punctuation.
- Android XML layouts: tags, attributes, values and namespaces.
- Editor chrome: caret, current line, line numbers, selection, indent guides, matching braces and search results.
- Warnings, errors, deprecations and hyperlinks, and diff backgrounds.
- Console and Logcat: the 16 ANSI colors and the log levels.

Anything not defined here is inherited from Darcula.

## Differences from the VS Code theme

JetBrains IDEs have no separate attribute for control flow, so `return`, `if` and `for` share the keyword blue. Keywords are bold, like in the Xcode port.

## Regenerate

The files are generated from [`palette/palette.json`](../../palette/palette.json):

```bash
python3 scripts/generate_jetbrains_scheme.py        # DarkOrion.icls
python3 scripts/generate_jetbrains_theme_plugin.py  # theme resources inside plugin/
```

Do not edit the generated files by hand: `DarkOrion.icls`, `plugin/src/main/resources/theme/DarkOrion.theme.json` and `plugin/src/main/resources/theme/DarkOrion.xml`.
