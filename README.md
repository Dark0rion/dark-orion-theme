# Dark Orion

A neutral dark theme inspired by the Orion constellation: a blue primary (Rigel) with amber functions and warnings (Betelgeuse). Built for long coding sessions: soft dark surfaces, calm grays for secondary text, and colors that never feel harsh.

The theme uses a soft dark neutral background with a clear, role-based color structure: blue keywords, violet control flow, amber functions, teal types and light-blue variables.

## Available ports

| Tool | Status | Folder |
|---|---|---|
| Visual Studio Code | Available | [`ports/vscode/`](ports/vscode) |
| Visual Studio (Windows) | Available | [`ports/visual-studio/`](ports/visual-studio) |
| Xcode | Available (manual install) | [`ports/xcode/`](ports/xcode) |
| Android Studio / JetBrains IDEs | Available ([JetBrains Marketplace](https://plugins.jetbrains.com/plugin/37633-dark-orion)) | [`ports/android-studio/`](ports/android-studio) |
| Ghostty | Available (manual install) | [`ports/ghostty/`](ports/ghostty) |
| macOS Terminal | Available (manual install) | [`ports/macos-terminal/`](ports/macos-terminal) |
| iTerm2 | Planned | |
| Windows Terminal (Microsoft Store) | Available (manual install) | [`ports/windows-terminal/`](ports/windows-terminal) |

## Installation

**Visual Studio Code:** search for **Dark Orion** (publisher: JoshueDev) in the Extensions view, then run **Preferences: Color Theme** and select it. You can also install it from the [Marketplace page](https://marketplace.visualstudio.com/items?itemName=JoshueDev.dark-orion-theme).

**Visual Studio (Windows, 2022 and 2026):** in Visual Studio open **Extensions → Manage Extensions**, search for **Dark Orion** (publisher: JoshueDev), install it, restart, then choose **Tools → Theme → Dark Orion**. You can also install it from the [Marketplace page](https://marketplace.visualstudio.com/items?itemName=JoshueDev.DarkOrion). Details in [`ports/visual-studio/README.md`](ports/visual-studio/README.md).

**Windows Terminal** (the one [installed from the Microsoft Store](https://apps.microsoft.com/detail/9N0DX20HK701)): run [`ports/windows-terminal/install.ps1`](ports/windows-terminal/install.ps1), or copy [`DarkOrion.json`](ports/windows-terminal/DarkOrion.json) to `%LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments\DarkOrion\` yourself. Then restart Windows Terminal and pick **Dark Orion** under Settings → Profiles → Appearance → Color scheme. Details in [`ports/windows-terminal/README.md`](ports/windows-terminal/README.md).

**Xcode:** download [`ports/xcode/DarkOrion.xccolortheme`](ports/xcode/DarkOrion.xccolortheme), then in Xcode go to Settings → Appearance → Theme → Choose… → Import… and select the file. Details in [`ports/xcode/README.md`](ports/xcode/README.md).

**Ghostty:** download [`ports/ghostty/DarkOrion`](ports/ghostty/DarkOrion), copy it to `~/.config/ghostty/themes/` and add `theme = DarkOrion` to your Ghostty config. Details in [`ports/ghostty/README.md`](ports/ghostty/README.md).

**macOS Terminal:** download [`ports/macos-terminal/DarkOrion.terminal`](ports/macos-terminal/DarkOrion.terminal) and double-click it. Details in [`ports/macos-terminal/README.md`](ports/macos-terminal/README.md).

**Android Studio / JetBrains IDEs:** open **Settings → Plugins → Marketplace**, search for **Dark Orion** and install it, or use the [Marketplace page](https://plugins.jetbrains.com/plugin/37633-dark-orion). The plugin adds the full UI theme (Islands UI) and the editor scheme. To install only the editor scheme, download [`ports/android-studio/DarkOrion.icls`](ports/android-studio/DarkOrion.icls), then go to Settings → Editor → Color Scheme → gear icon → Import Scheme…. Details in [`ports/android-studio/README.md`](ports/android-studio/README.md).

## Palette

The source of truth is [`palette/palette.json`](palette/palette.json).

| Role | Hex |
|---|---|
| Background | `#151517` |
| Sidebar / panels | `#18181b` |
| Surface (widgets) | `#1f1f23` |
| Border | `#323237` |
| Text | `#e0e0e4` |
| Keywords, UI accent | `#7aa2ff` |
| Control flow (`import`, `return`) | `#c8a8f0` |
| Functions, warnings | `#e3b556` |
| Types, namespaces | `#5fd0be` |
| Variables, properties | `#a8c8ff` |
| Constants, enum members | `#6cc3f5` |
| Strings | `#e0a98a` |
| Numbers | `#b5d3a0` |
| Comments | `#8a8a92` |
| Regex | `#d98b8b` |
| Primary fill (buttons, badges) | `#235de1` |

## Feedback and contributions

Dark Orion is shared as open source, but it keeps a personal visual style. Bug reports are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md) for what to expect. If you want to fork and adapt the theme, [DEVELOPMENT.md](DEVELOPMENT.md) explains how to run, build and regenerate it.

## Project structure

```
dark-orion-theme/
├── assets/branding/         # Icon masters (SVG, PNG)
├── palette/                 # Shared color definitions (source of truth)
├── ports/                   # One folder per tool
│   ├── android-studio/      # Android Studio / JetBrains scheme and theme plugin
│   ├── ghostty/             # Ghostty theme
│   ├── macos-terminal/      # macOS Terminal profile
│   ├── visual-studio/       # Visual Studio extension (.vsix generated)
│   ├── vscode/              # VS Code extension
│   ├── windows-terminal/    # Windows Terminal color scheme
│   └── xcode/               # Xcode color theme
├── scripts/                 # Port generators and shared helpers
├── CONTRIBUTING.md
├── DEVELOPMENT.md
├── LICENSE
└── README.md
```

## License

MIT
