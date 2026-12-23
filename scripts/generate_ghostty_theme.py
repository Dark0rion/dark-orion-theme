"""Generate the Dark Orion theme for Ghostty from palette/palette.json.

A Ghostty theme is a plain-text config fragment: the 16 ANSI colors plus
background, foreground, cursor and selection colors.

Usage:
    python3 scripts/generate_ghostty_theme.py

Output:
    ports/ghostty/DarkOrion
"""
from palette_utils import ROOT, load_palette, mix

OUTPUT = ROOT / "ports/ghostty/DarkOrion"

# ANSI color order expected by Ghostty's `palette = N=#rrggbb` entries.
ANSI_ORDER = [
    "black", "red", "green", "yellow", "blue", "magenta", "cyan", "white",
    "bright_black", "bright_red", "bright_green", "bright_yellow",
    "bright_blue", "bright_magenta", "bright_cyan", "bright_white",
]


def build_theme(palette: dict) -> str:
    """Render the Ghostty theme file contents.

    Args:
        palette: The parsed palette.json.

    Returns:
        The theme as text, ending with a newline.
    """
    base, accent, ansi = palette["base"], palette["accent"], palette["ansi"]
    selection = mix(accent["primary_fill"], base["background"], 0.45)

    lines = [f"palette = {index}={ansi[name]}" for index, name in enumerate(ANSI_ORDER)]
    lines += [
        f"background = {base['background']}",
        f"foreground = {base['text']}",
        f"cursor-color = {accent['primary']}",
        f"cursor-text = {base['background']}",
        f"selection-background = {selection}",
        f"selection-foreground = {base['text']}",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    """Read the palette and write the Ghostty theme file."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(build_theme(load_palette()), encoding="utf-8")
    print("wrote", OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
