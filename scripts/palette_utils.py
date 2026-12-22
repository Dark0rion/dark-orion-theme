"""Shared helpers for the Dark Orion port generators.

Every port reads the same palette (palette/palette.json) and needs a couple of
small color operations. Keeping them here avoids copy-pasting them into each
generator.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette/palette.json"


def load_palette() -> dict:
    """Read and return palette/palette.json."""
    return json.loads(PALETTE_PATH.read_text(encoding="utf-8"))


def hex_to_channels(hex_color: str) -> list:
    """Split "#rrggbb" into three 0..255 integer channels."""
    value = hex_color.lstrip("#")
    return [int(value[i:i + 2], 16) for i in (0, 2, 4)]


def mix(foreground: str, background: str, amount: float) -> str:
    """Blend two hex colors into an opaque hex color.

    Several targets (Xcode, terminals) have no translucent overlays, so
    palette colors meant to be translucent are pre-blended against the background.

    Args:
        foreground: The color blended on top, "#rrggbb".
        background: The color underneath, "#rrggbb".
        amount: Share of the foreground, from 0 to 1.

    Returns:
        The blended color as "#rrggbb".
    """
    fg, bg = hex_to_channels(foreground), hex_to_channels(background)
    blended = [round(f * amount + b * (1 - amount)) for f, b in zip(fg, bg)]
    return "#" + "".join(f"{channel:02x}" for channel in blended)


def contrast_ratio(color_a: str, color_b: str) -> float:
    """WCAG contrast ratio between two hex colors (1 to 21)."""
    def luminance(hex_color: str) -> float:
        linear = []
        for channel in hex_to_channels(hex_color):
            c = channel / 255
            linear.append(c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

    lighter, darker = sorted((luminance(color_a), luminance(color_b)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)
