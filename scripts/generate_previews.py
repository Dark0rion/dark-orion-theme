"""Generate the preview images used in the Marketplace page.

Both images are rendered with the colors of the generated theme and palette, so they
stay in sync with the theme:

    ports/vscode/images/preview-code.png   an editor window with a TypeScript sample
    ports/vscode/images/palette.png        the palette as a grid of swatches

The code preview is a rendering of the theme colors, not a screenshot of VS Code.

Usage:
    pip install pillow
    python3 scripts/generate_previews.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
THEME = json.loads((ROOT / "ports/vscode/themes/dark-orion-color-theme.json").read_text(encoding="utf-8"))
PALETTE = json.loads((ROOT / "palette/palette.json").read_text(encoding="utf-8"))
OUT = ROOT / "ports/vscode/images"
COLORS = THEME["colors"]
SEM = PALETTE["semantic"]
BASE = PALETTE["base"]

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
MONO = FONT_DIR / "DejaVuSansMono.ttf"
MONO_ITALIC = FONT_DIR / "DejaVuSansMono-Oblique.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"

ROLE = {
    "kw": SEM["keyword"], "ctl": SEM["control_flow"], "fn": SEM["function"], "ty": SEM["type"],
    "va": SEM["variable"], "cs": SEM["constant"], "st": SEM["string"], "nu": SEM["number"],
    "rx": SEM["regex"], "cm": SEM["comment"], "p": BASE["text_secondary"], "t": COLORS["editor.foreground"],
}

CODE = [
    [("cm", "// Totals with tax")],
    [("ctl", "import"), ("p", " { "), ("ty", "Order"), ("p", " } "), ("ctl", "from"), ("p", " "), ("st", '"./order"'), ("p", ";")],
    [],
    [("kw", "const"), ("t", " "), ("cs", "TAX_RATE"), ("p", " = "), ("nu", "0.16"), ("p", ";")],
    [("kw", "const"), ("t", " "), ("cs", "EMAIL"), ("p", " = "), ("rx", "/^[\\w.+-]+@\\w+\\.\\w+$/i"), ("p", ";")],
    [],
    [("ctl", "export"), ("t", " "), ("kw", "enum"), ("t", " "), ("ty", "Status"), ("p", " {")],
    [("t", "  "), ("cs", "Pending"), ("p", " = "), ("st", '"pending"'), ("p", ",")],
    [("t", "  "), ("cs", "Shipped"), ("p", " = "), ("st", '"shipped"'), ("p", ",")],
    [("p", "}")],
    [],
    [("ctl", "export"), ("t", " "), ("kw", "class"), ("t", " "), ("ty", "Calculator"), ("p", "<"), ("ty", "T"), ("t", " "), ("kw", "extends"), ("t", " "), ("ty", "Order"), ("p", "> {")],
    [("t", "  "), ("kw", "private"), ("t", " "), ("kw", "readonly"), ("t", " "), ("va", "orders"), ("p", ": "), ("ty", "T"), ("p", "[] = [];")],
    [],
    [("t", "  "), ("fn", "total"), ("p", "("), ("va", "order"), ("p", ": "), ("ty", "T"), ("p", "): "), ("ty", "number"), ("p", " {")],
    [("t", "    "), ("ctl", "if"), ("p", " ("), ("va", "order"), ("p", "."), ("va", "status"), ("p", " === "), ("ty", "Status"), ("p", "."), ("cs", "Shipped"), ("p", ") {")],
    [("t", "      "), ("ctl", "return"), ("t", " "), ("va", "order"), ("p", "."), ("va", "price"), ("p", " * (") , ("nu", "1"), ("p", " + "), ("cs", "TAX_RATE"), ("p", ");")],
    [("t", "    "), ("p", "}")],
    [("t", "    "), ("ctl", "return"), ("t", " "), ("nu", "0"), ("p", ";")],
    [("t", "  "), ("p", "}")],
    [("p", "}")],
]
CURRENT_LINE = 16  # 1-based


def font(path, size, fallback=None):
    try:
        return ImageFont.truetype(str(path), size)
    except OSError:
        return ImageFont.truetype(str(fallback or MONO), size)


def render_code():
    s = 2
    w, h = 1600 * s, 960 * s
    img = Image.new("RGB", (w, h), COLORS["editor.background"])
    d = ImageDraw.Draw(img)
    mono = font(MONO, 26 * s)
    mono_i = font(MONO_ITALIC, 26 * s, MONO)
    sans = font(SANS, 18 * s, MONO)
    sans_b = font(SANS_BOLD, 17 * s, MONO)

    act_w, side_w, tab_h, status_h = 64 * s, 330 * s, 56 * s, 40 * s
    # activity bar and sidebar
    d.rectangle((0, 0, act_w, h - status_h), fill=COLORS["activityBar.background"])
    d.rectangle((0, 0, 4 * s, 90 * s), fill=COLORS["activityBar.activeBorder"])
    for i in range(4):
        y = (26 + i * 70) * s
        color = COLORS["activityBar.foreground"] if i == 0 else COLORS["activityBar.inactiveForeground"]
        d.rounded_rectangle((20 * s, y, 44 * s, y + 24 * s), radius=6 * s, outline=color, width=2 * s)
    d.rectangle((act_w, 0, act_w + side_w, h - status_h), fill=COLORS["sideBar.background"])
    d.line((act_w + side_w, 0, act_w + side_w, h - status_h), fill=COLORS["sideBar.border"], width=s)
    d.text((act_w + 24 * s, 20 * s), "EXPLORER", font=sans_b, fill=COLORS["sideBarTitle.foreground"])
    files = [("v  src", False), ("      order.ts", False), ("      calculator.ts", True), ("      status.ts", False), ("      utils.ts", False)]
    for i, (label, active) in enumerate(files):
        y = (70 + i * 40) * s
        if active:
            d.rectangle((act_w + 1 * s, y - 6 * s, act_w + side_w - s, y + 32 * s), fill=COLORS["list.activeSelectionBackground"])
        d.text((act_w + 24 * s, y), label, font=sans, fill=COLORS["list.activeSelectionForeground"] if active else COLORS["sideBar.foreground"])

    # tabs
    ex = act_w + side_w
    d.rectangle((ex, 0, w, tab_h), fill=COLORS["editorGroupHeader.tabsBackground"])
    d.rectangle((ex, 0, ex + 250 * s, tab_h), fill=COLORS["tab.activeBackground"])
    d.rectangle((ex, 0, ex + 250 * s, 3 * s), fill=COLORS["tab.activeBorderTop"])
    d.text((ex + 24 * s, 16 * s), "calculator.ts", font=sans, fill=COLORS["tab.activeForeground"])
    d.text((ex + 274 * s, 16 * s), "order.ts", font=sans, fill=COLORS["tab.inactiveForeground"])
    d.line((ex, tab_h, w, tab_h), fill=COLORS["tab.border"], width=s)

    # code
    line_h = 40 * s
    top = tab_h + 28 * s
    cw = mono.getlength("M")
    gutter = ex + 70 * s
    for i, tokens in enumerate(CODE, start=1):
        y = top + (i - 1) * line_h
        if i == CURRENT_LINE:
            d.rectangle((ex, y - 4 * s, w, y + line_h - 6 * s), fill=COLORS["editor.lineHighlightBackground"])
        num_color = COLORS["editorLineNumber.activeForeground"] if i == CURRENT_LINE else COLORS["editorLineNumber.foreground"]
        num = str(i)
        d.text((gutter - 24 * s - mono.getlength(num), y), num, font=mono, fill=num_color)
        x = gutter + 12 * s
        for role, text in tokens:
            f = mono_i if role == "cm" else mono
            d.text((x, y), text, font=f, fill=ROLE[role])
            x += cw * len(text)

    # status bar
    d.rectangle((0, h - status_h, w, h), fill=COLORS["statusBar.background"])
    d.line((0, h - status_h, w, h - status_h), fill=COLORS["statusBar.border"], width=s)
    small = font(SANS, 16 * s, MONO)
    d.text((24 * s, h - status_h + 10 * s), "main", font=small, fill=COLORS["statusBar.foreground"])
    right = "Ln 16, Col 5     Spaces: 2     UTF-8     TypeScript"
    d.text((w - 24 * s - small.getlength(right), h - status_h + 10 * s), right, font=small, fill=COLORS["statusBar.foreground"])
    return img.resize((w // s, h // s), Image.LANCZOS)


def render_palette():
    s = 2
    cols, rows = 4, 4
    pad, gap = 40 * s, 24 * s
    card_w, card_h = 340 * s, 190 * s
    w = pad * 2 + cols * card_w + (cols - 1) * gap
    h = pad * 2 + rows * card_h + (rows - 1) * gap
    img = Image.new("RGB", (w, h), COLORS["editor.background"])
    d = ImageDraw.Draw(img)
    label = font(SANS_BOLD, 20 * s, MONO)
    code = font(MONO, 20 * s)
    items = [
        ("Background", BASE["background"]), ("Sidebar", BASE["sidebar"]), ("Surface", BASE["surface"]), ("Border", BASE["border"]),
        ("Keywords", SEM["keyword"]), ("Control flow", SEM["control_flow"]), ("Functions", SEM["function"]), ("Types", SEM["type"]),
        ("Variables", SEM["variable"]), ("Constants", SEM["constant"]), ("Strings", SEM["string"]), ("Numbers", SEM["number"]),
        ("Comments", SEM["comment"]), ("Regex", SEM["regex"]), ("Text", BASE["text"]), ("Primary fill", PALETTE["accent"]["primary_fill"]),
    ]
    for i, (name, hex_value) in enumerate(items):
        x = pad + (i % cols) * (card_w + gap)
        y = pad + (i // cols) * (card_h + gap)
        d.rounded_rectangle((x, y, x + card_w, y + card_h), radius=16 * s, fill=BASE["surface"], outline=BASE["border"], width=s)
        d.rounded_rectangle((x + 16 * s, y + 16 * s, x + card_w - 16 * s, y + 112 * s), radius=10 * s, fill=hex_value, outline=BASE["border"], width=s)
        d.text((x + 20 * s, y + 126 * s), name, font=label, fill=BASE["text"])
        d.text((x + 20 * s, y + 154 * s), hex_value, font=code, fill=BASE["text_secondary"])
    return img.resize((w // s, h // s), Image.LANCZOS)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    render_code().save(OUT / "preview-code.png", optimize=True)
    render_palette().save(OUT / "palette.png", optimize=True)
    print("wrote ports/vscode/images/preview-code.png and ports/vscode/images/palette.png")


if __name__ == "__main__":
    main()
