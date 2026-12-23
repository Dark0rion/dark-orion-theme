"""Generate the Dark Orion icon family from a single design.

Design: Orion's belt (three stars in a diagonal line). The top star uses the
accent color and glows like a sun; the other two are soft white.

The SVG is the vector master. PNGs are rendered with Pillow at 2x and
downsampled for smooth edges, and match the SVG geometry.

Usage:
    python3 scripts/generate_icon.py                       # default blue variant
    python3 scripts/generate_icon.py --name amber --accent "#fbbf24"

Outputs (default variant):
    assets/branding/dark-orion-icon.svg              vector master
    assets/branding/dark-orion-icon-1024.png         rounded, transparent corners
    assets/branding/dark-orion-icon-1024-square.png  full-bleed square, opaque
    assets/branding/dark-orion-icon-256.png          README / docs size
    ports/vscode/images/icon.png                           128 px, required by the Marketplace

A named variant writes dark-orion-<name>-icon-* files and skips the VS Code icon.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
MASTER = 1024
SUPERSAMPLE = 2

BACKGROUND = "#0a0a0a"
BORDER = "#262626"
STAR_WHITE = "#e5e5e5"
LINE_GRAY = "#404040"
DEFAULT_ACCENT = "#6b93f8"

# Belt stars as fractions of the canvas, ordered bottom-left to top-right.
BELT = [(0.27, 0.66), (0.50, 0.50), (0.73, 0.34)]
SMALL_STAR = 44
ACCENT_STAR = 70
LINE_WIDTH = 9
CORNER = 0.22


def hex_to_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def build_svg(accent):
    """Return the vector master as a string, 1024x1024 viewBox."""
    pts = [(fx * MASTER, fy * MASTER) for fx, fy in BELT]
    corner = round(CORNER * MASTER, 2)
    glow_r = round(ACCENT_STAR * 2.6, 1)
    x0, y0 = pts[0]
    x1, y1 = pts[1]
    x2, y2 = pts[2]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MASTER} {MASTER}" width="{MASTER}" height="{MASTER}" role="img" aria-label="Dark Orion">
  <title>Dark Orion</title>
  <defs>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="{MASTER}" height="{MASTER}" rx="{corner}" fill="{BACKGROUND}"/>
  <rect x="8" y="8" width="{MASTER - 16}" height="{MASTER - 16}" rx="{round(corner - 8, 2)}" fill="none" stroke="{BORDER}" stroke-width="6"/>
  <polyline points="{x0:.1f},{y0:.1f} {x1:.1f},{y1:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{LINE_GRAY}" stroke-width="{LINE_WIDTH}"/>
  <circle cx="{x0:.1f}" cy="{y0:.1f}" r="{SMALL_STAR}" fill="{STAR_WHITE}"/>
  <circle cx="{x1:.1f}" cy="{y1:.1f}" r="{SMALL_STAR}" fill="{STAR_WHITE}"/>
  <circle cx="{x2:.1f}" cy="{y2:.1f}" r="{glow_r}" fill="url(#glow)"/>
  <circle cx="{x2:.1f}" cy="{y2:.1f}" r="{ACCENT_STAR}" fill="{accent}"/>
</svg>
"""


def _glow(image, x, y, radius, color, alpha=110):
    """Composite a soft halo behind a star."""
    size = image.size[0]
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(
        (x - radius * 2.6, y - radius * 2.6, x + radius * 2.6, y + radius * 2.6),
        fill=color + (alpha,),
    )
    layer = layer.filter(ImageFilter.GaussianBlur(radius * 1.4))
    image.alpha_composite(layer)


def _star(image, x, y, radius, color):
    ImageDraw.Draw(image).ellipse(
        (x - radius, y - radius, x + radius, y + radius), fill=color + (255,)
    )


def render(accent, rounded):
    """Render the PNG master. `rounded` adds rounded corners and a hairline border."""
    size = MASTER * SUPERSAMPLE
    unit = SUPERSAMPLE
    accent_rgb = hex_to_rgb(accent)
    image = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)

    if rounded:
        radius = int(size * CORNER)
        draw.rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=hex_to_rgb(BACKGROUND) + (255,))
        draw.rounded_rectangle(
            (8 * unit, 8 * unit, size - 9 * unit, size - 9 * unit),
            radius=radius - 8 * unit, outline=hex_to_rgb(BORDER) + (255,), width=6 * unit,
        )
    else:
        draw.rectangle((0, 0, size, size), fill=hex_to_rgb(BACKGROUND) + (255,))

    points = [(fx * size, fy * size) for fx, fy in BELT]
    draw.line(points, fill=hex_to_rgb(LINE_GRAY) + (255,), width=LINE_WIDTH * unit)

    for index, (x, y) in enumerate(points):
        if index == len(points) - 1:
            _glow(image, x, y, ACCENT_STAR * unit, accent_rgb)
            _star(image, x, y, ACCENT_STAR * unit, accent_rgb)
        else:
            _star(image, x, y, SMALL_STAR * unit, hex_to_rgb(STAR_WHITE))

    return image.resize((MASTER, MASTER), Image.LANCZOS)


def main():
    parser = argparse.ArgumentParser(description="Generate Dark Orion icons.")
    parser.add_argument("--accent", default=DEFAULT_ACCENT, help="Accent hex color, e.g. #fbbf24")
    parser.add_argument("--name", default="", help="Variant name, e.g. cyan. Empty = default variant.")
    args = parser.parse_args()

    prefix = f"dark-orion-{args.name}-icon" if args.name else "dark-orion-icon"
    branding = ROOT / "assets/branding"
    rounded = render(args.accent, rounded=True)
    square = render(args.accent, rounded=False)

    outputs = {
        branding / f"{prefix}-1024.png": rounded,
        branding / f"{prefix}-1024-square.png": square.convert("RGB"),
        branding / f"{prefix}-256.png": rounded.resize((256, 256), Image.LANCZOS),
    }
    if not args.name:
        outputs[ROOT / "ports/vscode/images/icon.png"] = rounded.resize((128, 128), Image.LANCZOS)

    branding.mkdir(parents=True, exist_ok=True)
    (branding / f"{prefix}.svg").write_text(build_svg(args.accent), encoding="utf-8")
    print(f"wrote assets/branding/{prefix}.svg")
    for path, image in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        image.save(path)
        print(f"wrote {path.relative_to(ROOT)} {image.size}")


if __name__ == "__main__":
    main()
