"""Generate the resource files of the Dark Orion JetBrains theme plugin.

The plugin (ports/android-studio/plugin) is a Gradle project with no code. It ships:
  - a UI theme (`.theme.json`) that appears in Settings -> Appearance -> Theme, and
  - the editor color scheme, which the theme selects automatically.

This script writes both resources from palette/palette.json. The static plugin
files (build.gradle.kts, plugin.xml, icon) are committed as they are.

Usage:
    python3 scripts/generate_jetbrains_theme_plugin.py

Output:
    ports/android-studio/plugin/src/main/resources/theme/DarkOrion.theme.json
    ports/android-studio/plugin/src/main/resources/theme/DarkOrion.xml
"""
import json
import xml.etree.ElementTree as ET

from generate_jetbrains_scheme import build_scheme
from palette_utils import ROOT, load_palette, mix

RESOURCES = ROOT / "ports/android-studio/plugin/src/main/resources/theme"

# Id of the platform theme this one inherits from (see themeProvider ids in the IDE:
# "Islands Dark" for the Islands UI, "ExperimentalDark" for the New UI, "Darcula" for classic).
PARENT_THEME = "Islands Dark"


def build_palette_overrides(palette: dict) -> dict:
    """Redefine the parent theme's gray and blue scales with Dark Orion's colors.

    Islands Dark paints its surfaces from named scales (`gray-10` to `gray-160`,
    `blue-10` to `blue-160`) and semantic aliases built on them (`editor-bg`,
    `tool-window-bg`, `text-default`, `selection-bg-active`...). Redefining the
    scales recolors the whole IDE chrome consistently, instead of overriding
    hundreds of individual UI keys.

    Args:
        palette: The parsed palette.json.

    Returns:
        A mapping of named color to "#rrggbb".
    """
    base, accent, ansi = palette["base"], palette["accent"], palette["ansi"]
    background, border = base["background"], base["border"]
    text, secondary, muted = base["text"], base["text_secondary"], base["text_muted"]
    fill, primary = accent["primary_fill"], accent["primary"]

    grays = {
        10: background,                       # editor, tool windows, dialogs
        20: base["sidebar"],
        30: base["surface"],                  # window background between islands, popups
        40: mix(border, base["surface"], 0.5),
        50: border,
        60: mix(muted, border, 0.3),
        70: mix(muted, border, 0.65),
        80: muted,                            # secondary text
        90: mix(secondary, muted, 0.5),
        100: secondary,                       # muted text
        110: mix(text, secondary, 0.4),
        120: mix(text, secondary, 0.75),
        130: text,                            # default text
        140: mix("#ffffff", text, 0.3),
        150: mix("#ffffff", text, 0.6),
        160: "#fafafa",
    }
    blues = {
        110: ansi["bright_blue"],
        100: primary,                         # links
        90: mix(primary, accent["primary_fill_hover"], 0.5),
        80: fill,                             # filled controls
        70: mix(fill, background, 0.8),
        60: mix(fill, background, 0.55),
        50: mix(fill, background, 0.45),      # active selection, same as the editor
        40: mix(fill, background, 0.30),
        30: mix(fill, background, 0.20),
        20: mix(fill, background, 0.15),
        10: mix(fill, background, 0.10),
    }
    colors = {f"gray-{step}": color for step, color in grays.items()}
    colors.update({f"blue-{step}": color for step, color in blues.items()})
    return colors


def build_theme(palette: dict) -> dict:
    """Build the UI theme definition.

    The theme inherits from the platform's "Islands Dark" theme and only
    redefines its color scales; the structure of the UI stays the parent's.

    Args:
        palette: The parsed palette.json.

    Returns:
        A dictionary ready to be written as `.theme.json`.
    """
    return {
        "name": "Dark Orion",
        "dark": True,
        "author": "JoshueDev",
        "parentTheme": PARENT_THEME,
        "editorScheme": "/theme/DarkOrion.xml",
        "colors": build_palette_overrides(palette),
        "ui": {},
    }


def main() -> None:
    """Write the theme definition and the editor scheme into the plugin resources."""
    palette = load_palette()
    RESOURCES.mkdir(parents=True, exist_ok=True)

    theme_path = RESOURCES / "DarkOrion.theme.json"
    theme_path.write_text(json.dumps(build_theme(palette), indent=2) + "\n", encoding="utf-8")
    print("wrote", theme_path.relative_to(ROOT))

    scheme = build_scheme(palette)
    ET.indent(scheme, space="  ")
    scheme_path = RESOURCES / "DarkOrion.xml"
    scheme_path.write_text(ET.tostring(scheme, encoding="unicode") + "\n", encoding="utf-8")
    print("wrote", scheme_path.relative_to(ROOT))


if __name__ == "__main__":
    main()
