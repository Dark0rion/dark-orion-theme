# Dark Orion

A neutral dark theme inspired by the Orion constellation: a blue primary (Rigel) with amber functions and warnings (Betelgeuse). Built for long coding sessions: soft dark surfaces, calm grays for secondary text, and colors that never feel harsh.

The VS Code extension ships one theme, **Dark Orion**: a soft dark neutral background with a rich, readable color structure: blue keywords, violet control flow, amber functions, teal types and light-blue variables.

## Available ports

| Tool | Status | Folder |
|---|---|---|
| Visual Studio Code | Available | [`vscode/`](vscode) |
| Ghostty | Planned | |
| Windows Terminal | Planned | |
| iTerm2 / macOS Terminal | Planned | |
| Xcode | Planned | |
| Visual Studio | Planned | |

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

## Installation

**Visual Studio Code:** search for **Dark Orion** (publisher: JoshueDev) in the Extensions view, then run **Preferences: Color Theme** and select it. See [`vscode/README.md`](vscode/README.md) for the Marketplace page.

## Development (VS Code)

Try the theme without installing it:

1. Open the `vscode/` folder in VS Code.
2. Press `F5` to launch an Extension Development Host.
3. In the new window, run **Preferences: Color Theme** and select **Dark Orion**. Open the files in `vscode/samples/` to check every token color.

The theme file is generated from the palette profile in [`scripts/generate_main_theme.py`](scripts/generate_main_theme.py). To regenerate it:

```bash
python3 scripts/generate_main_theme.py             # default profile
python3 scripts/generate_main_theme.py --profile b # lighter background, green comments
```

Requirements: Python 3.

## Packaging the VS Code extension

Requirements: [Node.js](https://nodejs.org). Install [`vsce`](https://github.com/microsoft/vscode-vsce), the VS Code extension packaging tool, globally (one time):

```bash
npm install -g @vscode/vsce
```

Then, from the repository root, generate the `.vsix` package and install it:

```bash
cd vscode
vsce package
code --install-extension dark-orion-theme-0.1.1.vsix
```

`vsce package` creates `dark-orion-theme-<version>.vsix` inside `vscode/`. If you update the version in `vscode/package.json`, use the new file name in the last command.

If the terminal says `code: command not found`, open VS Code, press `Cmd+Shift+P` (`Ctrl+Shift+P` on Windows and Linux), run **Shell Command: Install 'code' command in PATH**, and reopen the terminal. Alternatively, install without the terminal: open the Extensions view, click the `···` menu, choose **Install from VSIX…**, and select the file.

The `.vsix` files are ignored by Git.

## Publishing to the Marketplace

1. Bump `version` in `vscode/package.json` and add an entry to `vscode/CHANGELOG.md`.
2. Generate the package: `cd vscode && vsce package`.
3. Upload it at [marketplace.visualstudio.com/manage](https://marketplace.visualstudio.com/manage): select the publisher, choose **New extension → Visual Studio Code**, and select the `.vsix` file. Updates use the same menu with a higher version number.

Alternatively, publish from the terminal with `vsce login JoshueDev` and `vsce publish`. This requires an Azure DevOps Personal Access Token with the **Marketplace → Manage** scope and **All accessible organizations**.

## Icon

The icon is Orion's belt: three stars in a diagonal line, with the top one in the accent color glowing like a sun. The SVG is the vector master, and the PNG sizes are generated from the same design by [`scripts/generate_icon.py`](scripts/generate_icon.py).

Requirements: Python 3 and [Pillow](https://pypi.org/project/pillow/) (`pip install pillow`).

Regenerate the default blue icon:

```bash
python3 scripts/generate_icon.py
```

Generate a variant with another accent color, for example the original amber:

```bash
python3 scripts/generate_icon.py --name amber --accent "#fbbf24"
```

Files are written to `assets/branding/`. The default variant also updates `vscode/images/icon.png` (128 px, required by the VS Code Marketplace, which does not accept SVG). A named variant only writes `dark-orion-<name>-icon-*` files.

## Project structure

```
dark-orion-theme/
├── assets/branding/   # Icon masters (SVG, PNG)
├── palette/           # Shared color definitions
├── scripts/           # Icon generator
├── vscode/            # VS Code extension
├── LICENSE
└── README.md
```

## Contributing

Issues and pull requests are welcome. Keep hex values lowercase and write documentation in English.

## License

MIT
