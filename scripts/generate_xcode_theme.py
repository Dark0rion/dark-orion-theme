"""Generate the Dark Orion Xcode theme from palette/palette.json.

Xcode themes are XML property lists (.xccolortheme). Colors are stored as
"red green blue alpha" strings with float components in the 0..1 range, and the
syntax roles are a fixed set of `xcode.syntax.*` keys, which is far smaller than
VS Code's scope system. A few VS Code roles therefore share a color here (for
example, control flow has no separate key and uses the keyword color).

Usage:
    python3 scripts/generate_xcode_theme.py

Output:
    xcode/DarkOrion.xccolortheme
"""
import json
import plistlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PALETTE = ROOT / "palette/palette.json"
OUTPUT = ROOT / "xcode/DarkOrion.xccolortheme"

FONT_SIZE = "12.0"
FONT_REGULAR = f"SFMono-Regular - {FONT_SIZE}"
FONT_BOLD = f"SFMono-Bold - {FONT_SIZE}"
FONT_ITALIC = f"SFMono-RegularItalic - {FONT_SIZE}"
FONT_UI = "SFProText-Regular - 13.0"
FONT_UI_BOLD = "SFProText-Bold - 13.0"


def to_rgba(hex_color: str, alpha: float = 1.0) -> str:
    """Convert "#rrggbb" to Xcode's "r g b a" float string.

    Args:
        hex_color: Color as "#rrggbb".
        alpha: Opacity from 0 to 1.

    Returns:
        The color formatted as "r g b a" with six decimals.
    """
    value = hex_color.lstrip("#")
    red, green, blue = (int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return f"{red:.6f} {green:.6f} {blue:.6f} {alpha:.6f}"


def mix(foreground: str, background: str, amount: float) -> str:
    """Blend two hex colors into an opaque hex color.

    Xcode has no alpha-aware selection overlay in themes, so translucent
    colors from the palette are pre-blended against the editor background.

    Args:
        foreground: The color blended on top, "#rrggbb".
        background: The color underneath, "#rrggbb".
        amount: Share of the foreground, from 0 to 1.

    Returns:
        The blended color as "#rrggbb".
    """
    fg = [int(foreground.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    bg = [int(background.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    blended = [round(f * amount + b * (1 - amount)) for f, b in zip(fg, bg)]
    return "#" + "".join(f"{channel:02x}" for channel in blended)


def build_syntax_colors(palette: dict) -> dict:
    """Map palette roles to Xcode's `xcode.syntax.*` color keys.

    Args:
        palette: The parsed palette.json.

    Returns:
        A mapping of syntax key to "r g b a" color string.
    """
    base, semantic = palette["base"], palette["semantic"]
    roles = {
        "xcode.syntax.plain": base["text"],
        "xcode.syntax.comment": semantic["comment"],
        "xcode.syntax.comment.doc": base["text_secondary"],
        "xcode.syntax.comment.doc.keyword": base["text_secondary"],
        "xcode.syntax.keyword": semantic["keyword"],
        "xcode.syntax.preprocessor": semantic["control_flow"],
        "xcode.syntax.attribute": semantic["function"],
        "xcode.syntax.declaration.other": semantic["variable"],
        "xcode.syntax.declaration.type": semantic["type"],
        "xcode.syntax.string": semantic["string"],
        "xcode.syntax.character": semantic["string"],
        "xcode.syntax.number": semantic["number"],
        "xcode.syntax.url": semantic["constant"],
        "xcode.syntax.identifier.class": semantic["type"],
        "xcode.syntax.identifier.class.system": semantic["type"],
        "xcode.syntax.identifier.type": semantic["type"],
        "xcode.syntax.identifier.type.system": semantic["type"],
        "xcode.syntax.identifier.function": semantic["function"],
        "xcode.syntax.identifier.function.system": semantic["function"],
        "xcode.syntax.identifier.variable": semantic["variable"],
        "xcode.syntax.identifier.variable.system": semantic["variable"],
        "xcode.syntax.identifier.constant": semantic["constant"],
        "xcode.syntax.identifier.constant.system": semantic["constant"],
        "xcode.syntax.identifier.macro": semantic["control_flow"],
        "xcode.syntax.identifier.macro.system": semantic["control_flow"],
        "xcode.syntax.markup.code": semantic["string"],
        "xcode.syntax.mark": base["text_secondary"],
    }
    return {key: to_rgba(color) for key, color in roles.items()}


def build_syntax_fonts() -> dict:
    """Return the font assigned to each syntax role.

    Comments are italic and keywords, declarations and marks are bold, matching
    the emphasis used in the VS Code theme.
    """
    fonts = {
        key: FONT_REGULAR
        for key in [
            "plain", "attribute", "character", "identifier.class", "identifier.class.system",
            "identifier.constant", "identifier.constant.system", "identifier.function",
            "identifier.function.system", "identifier.macro", "identifier.macro.system",
            "identifier.type", "identifier.type.system", "identifier.variable",
            "identifier.variable.system", "markup.code", "number", "preprocessor", "string", "url",
            "declaration.other", "declaration.type",
        ]
    }
    fonts.update({key: FONT_ITALIC for key in ["comment", "comment.doc", "comment.doc.keyword"]})
    fonts.update({key: FONT_BOLD for key in ["keyword", "mark"]})
    return {f"xcode.syntax.{key}": value for key, value in fonts.items()}


def build_theme(palette: dict) -> dict:
    """Assemble the full .xccolortheme dictionary.

    Args:
        palette: The parsed palette.json.

    Returns:
        A dictionary ready to be serialized as an XML plist.
    """
    base, accent, ansi = palette["base"], palette["accent"], palette["ansi"]
    background = base["background"]
    selection = mix(accent["primary_fill"], background, 0.45)
    console_selection = mix(accent["primary_fill"], background, 0.45)
    markup_background = base["surface"]

    theme = {
        "DVTFontAndColorVersion": 1,
        "DVTLineSpacing": 1.1,
        # Source editor
        "DVTSourceTextBackground": to_rgba(background),
        "DVTSourceTextBlockDimBackgroundColor": to_rgba(base["surface"]),
        "DVTSourceTextInsertionPointColor": to_rgba(accent["primary"]),
        "DVTSourceTextInvisiblesColor": to_rgba(base["text_muted"]),
        "DVTSourceTextSelectionColor": to_rgba(selection),
        "DVTSourceTextCurrentLineHighlightColor": to_rgba(base["surface"]),
        "DVTSourceTextSyntaxColors": build_syntax_colors(palette),
        "DVTSourceTextSyntaxFonts": build_syntax_fonts(),
        # Console
        "DVTConsoleTextBackgroundColor": to_rgba(background),
        "DVTConsoleTextInsertionPointColor": to_rgba(accent["primary"]),
        "DVTConsoleTextSelectionColor": to_rgba(console_selection),
        "DVTConsoleDebuggerInputTextColor": to_rgba(base["text"]),
        "DVTConsoleDebuggerInputTextFont": FONT_BOLD,
        "DVTConsoleDebuggerOutputTextColor": to_rgba(base["text_secondary"]),
        "DVTConsoleDebuggerOutputTextFont": FONT_REGULAR,
        "DVTConsoleExectuableInputTextColor": to_rgba(base["text"]),
        "DVTConsoleExectuableInputTextFont": FONT_BOLD,
        "DVTConsoleExectuableOutputTextColor": to_rgba(base["text_secondary"]),
        "DVTConsoleExectuableOutputTextFont": FONT_REGULAR,
        # Debugger and scrollbar markers
        "DVTDebuggerInstructionPointerColor": to_rgba(mix(accent["secondary"], background, 0.35)),
        "DVTScrollbarMarkerAnalyzerColor": to_rgba(ansi["blue"]),
        "DVTScrollbarMarkerBreakpointColor": to_rgba(accent["primary_fill_hover"]),
        "DVTScrollbarMarkerDiffColor": to_rgba(ansi["green"]),
        "DVTScrollbarMarkerErrorColor": to_rgba(ansi["red"]),
        "DVTScrollbarMarkerWarningColor": to_rgba(accent["secondary"]),
        # Rendered markup (documentation comments, playgrounds)
        "DVTMarkupTextBackgroundColor": to_rgba(markup_background),
        "DVTMarkupTextBorderColor": to_rgba(base["border"]),
        "DVTMarkupTextCodeFont": FONT_REGULAR,
        "DVTMarkupTextEmphasisColor": to_rgba(base["text"]),
        "DVTMarkupTextEmphasisFont": FONT_ITALIC,
        "DVTMarkupTextInlineCodeColor": to_rgba(palette["semantic"]["string"]),
        "DVTMarkupTextInlineCodeFont": FONT_REGULAR,
        "DVTMarkupTextLinkColor": to_rgba(accent["primary"]),
        "DVTMarkupTextLinkFont": FONT_UI,
        "DVTMarkupTextNormalColor": to_rgba(base["text"]),
        "DVTMarkupTextNormalFont": FONT_UI,
        "DVTMarkupTextOtherHeadingColor": to_rgba(base["text_secondary"]),
        "DVTMarkupTextOtherHeadingFont": FONT_UI_BOLD,
        "DVTMarkupTextPrimaryHeadingColor": to_rgba(base["text"]),
        "DVTMarkupTextPrimaryHeadingFont": FONT_UI_BOLD,
        "DVTMarkupTextSecondaryHeadingColor": to_rgba(base["text"]),
        "DVTMarkupTextSecondaryHeadingFont": FONT_UI_BOLD,
        "DVTMarkupTextStrongColor": to_rgba(base["text"]),
        "DVTMarkupTextStrongFont": FONT_UI_BOLD,
    }
    return theme


def main() -> None:
    """Read the palette and write the Xcode theme file."""
    palette = json.loads(PALETTE.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("wb") as handle:
        plistlib.dump(build_theme(palette), handle, fmt=plistlib.FMT_XML, sort_keys=True)
    print("wrote", OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
