"""Generate the Dark Orion profile for macOS Terminal from palette/palette.json.

Terminal profiles are binary-or-XML property lists (.terminal). Every color is
stored as an NSKeyedArchiver-encoded NSColor stored in a data field, so this
script builds those archives by hand instead of depending on macOS APIs. That
keeps the generator runnable on any OS.

Usage:
    python3 scripts/generate_macos_terminal_theme.py

Output:
    ports/macos-terminal/DarkOrion.terminal

Install: double-click the file; Terminal imports it as a new profile.
"""
import plistlib

from palette_utils import ROOT, hex_to_channels, load_palette, mix

OUTPUT = ROOT / "ports/macos-terminal/DarkOrion.terminal"
PROFILE_NAME = "DarkOrion"

# Terminal's profile key for each palette ANSI color, in palette order.
ANSI_KEYS = {
    "black": "ANSIBlackColor",
    "red": "ANSIRedColor",
    "green": "ANSIGreenColor",
    "yellow": "ANSIYellowColor",
    "blue": "ANSIBlueColor",
    "magenta": "ANSIMagentaColor",
    "cyan": "ANSICyanColor",
    "white": "ANSIWhiteColor",
    "bright_black": "ANSIBrightBlackColor",
    "bright_red": "ANSIBrightRedColor",
    "bright_green": "ANSIBrightGreenColor",
    "bright_yellow": "ANSIBrightYellowColor",
    "bright_blue": "ANSIBrightBlueColor",
    "bright_magenta": "ANSIBrightMagentaColor",
    "bright_cyan": "ANSIBrightCyanColor",
    "bright_white": "ANSIBrightWhiteColor",
}


def archive_color(hex_color: str) -> bytes:
    """Encode a hex color as an NSKeyedArchiver NSColor archive.

    Args:
        hex_color: Color as "#rrggbb".

    Returns:
        A binary plist, the format Terminal expects inside each color key.
    """
    red, green, blue = (channel / 255 for channel in hex_to_channels(hex_color))
    archive = {
        "$archiver": "NSKeyedArchiver",
        "$objects": [
            "$null",
            {
                "$class": plistlib.UID(2),
                "NSColorSpace": 1,
                "NSRGB": f"{red:.6f} {green:.6f} {blue:.6f}".encode("ascii") + b"\x00",
            },
            {"$classes": ["NSColor", "NSObject"], "$classname": "NSColor"},
        ],
        "$top": {"root": plistlib.UID(1)},
        "$version": 100000,
    }
    return plistlib.dumps(archive, fmt=plistlib.FMT_BINARY)


def build_profile(palette: dict) -> dict:
    """Assemble the Terminal profile dictionary.

    Args:
        palette: The parsed palette.json.

    Returns:
        A dictionary ready to be written as a .terminal plist.
    """
    base, accent, ansi = palette["base"], palette["accent"], palette["ansi"]
    selection = mix(accent["primary_fill"], base["background"], 0.45)

    profile = {
        "name": PROFILE_NAME,
        "type": "Window Settings",
        "ProfileCurrentVersion": 2.07,
        "BackgroundColor": archive_color(base["background"]),
        "TextColor": archive_color(base["text"]),
        "TextBoldColor": archive_color(base["text"]),
        "CursorColor": archive_color(accent["primary"]),
        "SelectionColor": archive_color(selection),
    }
    profile.update({key: archive_color(ansi[name]) for name, key in ANSI_KEYS.items()})
    return profile


def main() -> None:
    """Read the palette and write the Terminal profile."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("wb") as handle:
        plistlib.dump(build_profile(load_palette()), handle, fmt=plistlib.FMT_XML, sort_keys=True)
    print("wrote", OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
