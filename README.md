# Dark Orion

A neutral dark theme inspired by the Orion constellation: a blue primary (Rigel) with amber functions and warnings (Betelgeuse). Built for long coding sessions: soft dark surfaces, calm grays for secondary text, and colors that never feel harsh.

The theme uses a soft dark neutral background with a clear, role-based color structure: blue keywords, violet control flow, amber functions, teal types and light-blue variables.

## Available ports

| Tool | Status | Folder |
|---|---|---|
| Visual Studio Code | Available | [`vscode/`](vscode) |
| Ghostty | Available (manual install) | [`ghostty/`](ghostty) |
| Windows Terminal | Planned | |
| macOS Terminal | Available (manual install) | [`macos-terminal/`](macos-terminal) |
| iTerm2 | Planned | |
| Xcode | Available (manual install) | [`xcode/`](xcode) |
| Android Studio / JetBrains IDEs | Available (manual install) | [`android-studio/`](android-studio) |
| Visual Studio | Planned | |

## Installation

**Visual Studio Code:** search for **Dark Orion** (publisher: JoshueDev) in the Extensions view, then run **Preferences: Color Theme** and select it. You can also install it from the [Marketplace page](https://marketplace.visualstudio.com/items?itemName=JoshueDev.dark-orion-theme).

**Xcode:** download [`xcode/DarkOrion.xccolortheme`](xcode/DarkOrion.xccolortheme), then in Xcode go to Settings → Appearance → Theme → Choose… → Import… and select the file. Details in [`xcode/README.md`](xcode/README.md).

**Ghostty:** download [`ghostty/DarkOrion`](ghostty/DarkOrion), copy it to `~/.config/ghostty/themes/` and add `theme = DarkOrion` to your Ghostty config. Details in [`ghostty/README.md`](ghostty/README.md).

**macOS Terminal:** download [`macos-terminal/DarkOrion.terminal`](macos-terminal/DarkOrion.terminal) and double-click it. Details in [`macos-terminal/README.md`](macos-terminal/README.md).

**Android Studio / JetBrains IDEs:** download [`android-studio/DarkOrion.icls`](android-studio/DarkOrion.icls), then go to Settings → Editor → Color Scheme → gear icon → Import Scheme…. Details in [`android-studio/README.md`](android-studio/README.md).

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
├── android-studio/    # Android Studio / JetBrains color scheme
├── assets/branding/   # Icon masters (SVG, PNG)
├── ghostty/           # Ghostty theme
├── macos-terminal/    # macOS Terminal profile
├── palette/           # Shared color definitions
├── scripts/           # Theme and icon generators
├── vscode/            # VS Code extension
├── xcode/             # Xcode color theme
├── CONTRIBUTING.md
├── DEVELOPMENT.md
├── LICENSE
└── README.md
```

## License

MIT
