"""Generate the Dark Orion editor color scheme for Android Studio and JetBrains IDEs.

The scheme is an XML `.icls` file. It inherits from Darcula (`parent_scheme`), so
anything not defined here keeps Darcula's value, and it overrides the editor
colors and the language-independent `DEFAULT_*` text attributes. Language
specific attributes (Kotlin, Java, Groovy, XML...) fall back to those defaults,
which keeps the file small and consistent across languages.

JetBrains has no separate attribute for control flow keywords, so `return`,
`if` and `for` share the keyword color, like in the Xcode port.

Usage:
    python3 scripts/generate_jetbrains_scheme.py

Output:
    ports/android-studio/DarkOrion.icls
"""
import xml.etree.ElementTree as ET

from palette_utils import ROOT, load_palette, mix

OUTPUT = ROOT / "ports/android-studio/DarkOrion.icls"
SCHEME_NAME = "DarkOrion"

# FONT_TYPE values used by the platform.
NORMAL, BOLD, ITALIC = 0, 1, 2


def hexless(color: str) -> str:
    """Return "#rrggbb" as "rrggbb", the format .icls files use."""
    return color.lstrip("#")


def attribute(parent: ET.Element, name: str, foreground=None, background=None,
              font_type=None, effect=None, effect_color=None) -> None:
    """Append a text attribute entry to the `<attributes>` element.

    Args:
        parent: The `<attributes>` element.
        name: The attribute key, such as DEFAULT_KEYWORD.
        foreground: Text color as "#rrggbb", or None to inherit.
        background: Background color as "#rrggbb", or None.
        font_type: NORMAL, BOLD or ITALIC, or None to inherit.
        effect: Effect type: 1 underline, 2 wavy, 3 strikeout, or None.
        effect_color: Color of the effect as "#rrggbb".
    """
    option = ET.SubElement(parent, "option", name=name)
    value = ET.SubElement(option, "value")
    if foreground:
        ET.SubElement(value, "option", name="FOREGROUND", value=hexless(foreground))
    if background:
        ET.SubElement(value, "option", name="BACKGROUND", value=hexless(background))
    if font_type is not None:
        ET.SubElement(value, "option", name="FONT_TYPE", value=str(font_type))
    if effect_color:
        ET.SubElement(value, "option", name="EFFECT_COLOR", value=hexless(effect_color))
    if effect is not None:
        ET.SubElement(value, "option", name="EFFECT_TYPE", value=str(effect))


def build_colors(palette: dict) -> dict:
    """Editor chrome colors (caret, gutter, selection, guides)."""
    base, accent = palette["base"], palette["accent"]
    background = base["background"]
    return {
        "CARET_COLOR": accent["primary"],
        "CARET_ROW_COLOR": base["surface"],
        "GUTTER_BACKGROUND": background,
        "LINE_NUMBERS_COLOR": mix(base["text_muted"], background, 0.75),
        "LINE_NUMBER_ON_CARET_ROW_COLOR": base["text_secondary"],
        "INDENT_GUIDE": base["border"],
        "SELECTED_INDENT_GUIDE": mix(base["text_muted"], background, 0.5),
        "SELECTION_BACKGROUND": mix(accent["primary_fill"], background, 0.45),
        "WHITESPACES": base["border"],
        "RIGHT_MARGIN_COLOR": base["border"],
        "METHOD_SEPARATORS_COLOR": base["border"],
        "CONSOLE_BACKGROUND_KEY": background,
    }


def build_attributes(attributes: ET.Element, palette: dict) -> None:
    """Fill the `<attributes>` element with the Dark Orion syntax colors."""
    base, accent, semantic, ansi = (palette[k] for k in ("base", "accent", "semantic", "ansi"))
    background = base["background"]

    # Editor text.
    attribute(attributes, "TEXT", foreground=base["text"], background=background)

    # Language-independent syntax roles. Kotlin, Java, Groovy and others inherit these.
    syntax = [
        ("DEFAULT_KEYWORD", semantic["keyword"], BOLD),
        ("DEFAULT_STRING", semantic["string"], None),
        ("DEFAULT_NUMBER", semantic["number"], None),
        ("DEFAULT_LINE_COMMENT", semantic["comment"], ITALIC),
        ("DEFAULT_BLOCK_COMMENT", semantic["comment"], ITALIC),
        ("DEFAULT_DOC_COMMENT", base["text_secondary"], ITALIC),
        ("DEFAULT_DOC_COMMENT_TAG", base["text_secondary"], BOLD),
        ("DEFAULT_DOC_MARKUP", semantic["constant"], None),
        ("DEFAULT_VALID_STRING_ESCAPE", accent["secondary"], None),
        ("DEFAULT_FUNCTION_DECLARATION", semantic["function"], None),
        ("DEFAULT_FUNCTION_CALL", semantic["function"], None),
        ("DEFAULT_STATIC_METHOD", semantic["function"], None),
        ("DEFAULT_CLASS_NAME", semantic["type"], None),
        ("DEFAULT_CLASS_REFERENCE", semantic["type"], None),
        ("DEFAULT_INTERFACE_NAME", semantic["type"], None),
        ("DEFAULT_CONSTANT", semantic["constant"], None),
        ("DEFAULT_STATIC_FIELD", semantic["constant"], None),
        ("DEFAULT_INSTANCE_FIELD", semantic["variable"], None),
        ("DEFAULT_LOCAL_VARIABLE", semantic["variable"], None),
        ("DEFAULT_PARAMETER", semantic["variable"], None),
        ("DEFAULT_IDENTIFIER", base["text"], None),
        ("DEFAULT_METADATA", semantic["function"], None),
        ("DEFAULT_OPERATION_SIGN", base["text_secondary"], None),
        ("DEFAULT_BRACES", base["text_secondary"], None),
        ("DEFAULT_BRACKETS", base["text_secondary"], None),
        ("DEFAULT_PARENTHS", base["text_secondary"], None),
        ("DEFAULT_COMMA", base["text_secondary"], None),
        ("DEFAULT_DOT", base["text_secondary"], None),
        ("DEFAULT_SEMICOLON", base["text_secondary"], None),
        ("DEFAULT_LABEL", semantic["control_flow"], None),
        # XML and Android layouts.
        ("XML_TAG_NAME", semantic["keyword"], None),
        ("XML_ATTRIBUTE_NAME", semantic["variable"], None),
        ("XML_ATTRIBUTE_VALUE", semantic["string"], None),
        ("XML_TAG_DATA", base["text"], None),
        ("XML_NS_PREFIX", semantic["type"], None),
    ]
    for name, color, font in syntax:
        attribute(attributes, name, foreground=color, font_type=font)

    # Errors, warnings and search.
    attribute(attributes, "ERRORS_ATTRIBUTES", effect=2, effect_color=ansi["red"])
    attribute(attributes, "WARNING_ATTRIBUTES", effect=2, effect_color=accent["secondary"])
    attribute(attributes, "DEPRECATED_ATTRIBUTES", effect=3, effect_color=base["text_muted"])
    attribute(attributes, "TEXT_SEARCH_RESULT_ATTRIBUTES",
              background=mix(accent["secondary"], background, 0.30))
    attribute(attributes, "MATCHED_BRACE_ATTRIBUTES",
              background=mix(accent["primary_fill"], background, 0.35))
    attribute(attributes, "UNMATCHED_BRACE_ATTRIBUTES",
              background=mix(ansi["red"], background, 0.35))
    attribute(attributes, "HYPERLINK_ATTRIBUTES", foreground=accent["primary"],
              effect=1, effect_color=accent["primary"])
    attribute(attributes, "TODO_DEFAULT_ATTRIBUTES", foreground=accent["secondary"], font_type=BOLD)

    # Diff backgrounds.
    attribute(attributes, "DIFF_INSERTED", background=mix(ansi["green"], background, 0.14))
    attribute(attributes, "DIFF_DELETED", background=mix(ansi["red"], background, 0.14))
    attribute(attributes, "DIFF_MODIFIED", background=mix(ansi["blue"], background, 0.14))
    attribute(attributes, "DIFF_CONFLICT", background=mix(accent["secondary"], background, 0.14))

    # Console and Logcat (Android Studio).
    console = [
        ("CONSOLE_NORMAL_OUTPUT", base["text"]),
        ("CONSOLE_USER_INPUT", ansi["green"]),
        ("CONSOLE_SYSTEM_OUTPUT", base["text_secondary"]),
        ("CONSOLE_ERROR_OUTPUT", ansi["red"]),
        ("CONSOLE_BLACK_OUTPUT", ansi["black"]),
        ("CONSOLE_RED_OUTPUT", ansi["red"]),
        ("CONSOLE_GREEN_OUTPUT", ansi["green"]),
        ("CONSOLE_YELLOW_OUTPUT", ansi["yellow"]),
        ("CONSOLE_BLUE_OUTPUT", ansi["blue"]),
        ("CONSOLE_MAGENTA_OUTPUT", ansi["magenta"]),
        ("CONSOLE_CYAN_OUTPUT", ansi["cyan"]),
        ("CONSOLE_GRAY_OUTPUT", ansi["white"]),
        ("CONSOLE_DARKGRAY_OUTPUT", ansi["bright_black"]),
        ("CONSOLE_RED_BRIGHT_OUTPUT", ansi["bright_red"]),
        ("CONSOLE_GREEN_BRIGHT_OUTPUT", ansi["bright_green"]),
        ("CONSOLE_YELLOW_BRIGHT_OUTPUT", ansi["bright_yellow"]),
        ("CONSOLE_BLUE_BRIGHT_OUTPUT", ansi["bright_blue"]),
        ("CONSOLE_MAGENTA_BRIGHT_OUTPUT", ansi["bright_magenta"]),
        ("CONSOLE_CYAN_BRIGHT_OUTPUT", ansi["bright_cyan"]),
        ("CONSOLE_WHITE_OUTPUT", ansi["bright_white"]),
        ("LOGCAT_VERBOSE_OUTPUT", base["text_secondary"]),
        ("LOGCAT_DEBUG_OUTPUT", ansi["blue"]),
        ("LOGCAT_INFO_OUTPUT", ansi["green"]),
        ("LOGCAT_WARNING_OUTPUT", ansi["yellow"]),
        ("LOGCAT_ERROR_OUTPUT", ansi["red"]),
        ("LOGCAT_ASSERT_OUTPUT", ansi["magenta"]),
    ]
    for name, color in console:
        attribute(attributes, name, foreground=color)


def build_scheme(palette: dict) -> ET.Element:
    """Assemble the `<scheme>` XML tree."""
    scheme = ET.Element("scheme", name=SCHEME_NAME, version="142", parent_scheme="Darcula")
    colors = ET.SubElement(scheme, "colors")
    for name, color in build_colors(palette).items():
        ET.SubElement(colors, "option", name=name, value=hexless(color))
    build_attributes(ET.SubElement(scheme, "attributes"), palette)
    return scheme


def main() -> None:
    """Read the palette and write the .icls file."""
    scheme = build_scheme(load_palette())
    ET.indent(scheme, space="  ")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ET.tostring(scheme, encoding="unicode") + "\n", encoding="utf-8")
    print("wrote", OUTPUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
