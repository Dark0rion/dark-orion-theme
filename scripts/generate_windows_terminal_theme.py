"""Generate the Dark Orion color scheme for Windows Terminal from palette/palette.json.

Windows Terminal reads color schemes as JSON objects: a name, the 16 ANSI colors
(magenta is called "purple") plus background, foreground, cursor and selection.
The output is a *fragment* file, which Windows Terminal picks up from a folder
without editing settings.json; the scheme object inside can also be pasted into
the "schemes" list of settings.json.

Usage:
    python3 scripts/generate_windows_terminal_theme.py

Output:
    ports/windows-terminal/DarkOrion.json
"""
import json

from palette_utils import ROOT, load_palette, mix

OUTPUT = ROOT / "ports/windows-terminal/DarkOrion.json"

# Windows Terminal key for each palette ANSI color.
ANSI_KEYS = {
    "black": "black", "red": "red", "green": "green", "yellow": "yellow",
    "blue": "blue", "magenta": "purple", "cyan": "cyan", "white": "white",
    "bright_black": "brightBlack", "bright_red": "brightRed", "bright_green": "brightGreen",
    "bright_yellow": "brightYellow", "bright_blue": "brightBlue", "bright_magenta": "brightPurple",
    "bright_cyan": "brightCyan", "bright_white": "brightWhite",
}


def build_scheme(palette: dict) -> dict:
    """Build the Windows Terminal color scheme object.

    Args:
        palette: The parsed palette.json.

    Returns:
        A dict with the keys Windows Terminal reads for a color scheme.
    """
    base, accent, ansi = palette["base"], palette["accent"], palette["ansi"]
    scheme = {
        "name": "Dark Orion",
        "background": base["background"],
        "foreground": base["text"],
        "cursorColor": accent["primary"],
        "selectionBackground": mix(accent["primary_fill"], base["background"], 0.45),
    }
    scheme.update({key: ansi[name] for name, key in ANSI_KEYS.items()})
    return scheme


def build_fragment(palette: dict) -> str:
    """Render the fragment file: a JSON document holding the scheme, ending with a newline."""
    return json.dumps({"schemes": [build_scheme(palette)]}, indent=2) + "\n"


def main() -> None:
    """Read the palette and write the fragment file."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    palette = load_palette()
    OUTPUT.write_text(build_fragment(palette), encoding="utf-8")
    print("wrote", OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
