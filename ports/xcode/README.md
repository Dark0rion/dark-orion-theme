# Dark Orion for Xcode

The Dark Orion color theme for Xcode's source editor and console.

## Install

1. Download [`DarkOrion.xccolortheme`](DarkOrion.xccolortheme) (use the download button on the file page, or clone the repository).
2. In Xcode, open **Xcode → Settings → Appearance**.
3. In the **Theme** tab, click **Choose…** and then **Import…** at the bottom of the panel.
4. Select `DarkOrion.xccolortheme`. The theme appears under **Custom**; select it.

Tested on Xcode 26.

### Manual install (alternative)

Older Xcode versions read themes from a folder. Copy the file there and restart Xcode:

```bash
mkdir -p ~/Library/Developer/Xcode/UserData/FontAndColorThemes
cp DarkOrion.xccolortheme ~/Library/Developer/Xcode/UserData/FontAndColorThemes/
```

## What it styles

- Source editor: background, selection, current line, insertion point, invisibles.
- Syntax: keywords, types, functions, variables, constants, strings, numbers, comments and documentation comments, attributes and preprocessor directives.
- Debug console and rendered documentation markup.

## Differences from the VS Code theme

Xcode exposes a fixed, much smaller set of syntax roles than VS Code, so a few colors are shared:

- Control flow (`return`, `if`, `guard`) uses the keyword blue. The violet is used for preprocessor directives and macros.
- System and project types, functions, variables and constants share the same color.
- Selection is a pre-blended blue, because Xcode themes have no translucent overlays.

## Regenerate

The file is generated from [`palette/palette.json`](../../palette/palette.json):

```bash
python3 scripts/generate_xcode_theme.py
```

Do not edit `DarkOrion.xccolortheme` by hand.

## Font

The theme uses SF Mono at 12 pt. Change it in **Settings → Appearance → Fonts** if you prefer another size or family.
