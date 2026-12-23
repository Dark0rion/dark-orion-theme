"""Map the Dark Orion palette to Visual Studio theme colors.

Visual Studio colors live in categories (identified by GUID) of named
background/foreground pairs. Only the names listed here are written; every other
color falls back to the built-in Dark theme. Names and GUIDs come from the
theme files that ship with Visual Studio 2022 and 2026.

Pairs are (background_hex, foreground_hex); None means "inherit from Dark".
"""
from palette_utils import load_palette, mix

CATEGORY_GUIDS = {
    "Environment": "{624ed9c3-bdfd-41fa-96c3-7c824ea32e3d}",
    "Shell": "{73708ded-2d56-4aad-b8eb-73b20d3f4bff}",
    "ShellInternal": "{5af241b7-5627-4d12-bfb1-2b67d11127d7}",
    "Text Editor MEF Items": "{75a05685-00a8-4ded-bae5-e7a50bfa929a}",
    "Roslyn Text Editor MEF Items": "{75a05685-00a8-4ded-bae5-e7a50bfa929a}",
    "Text Editor Language Service Items": "{e0187991-b458-4f7e-8ca9-42c9a573b56c}",
    "Text Editor Text Manager Items": "{58e96763-1d3b-4e05-b6ba-ff7115fd0b7b}",
    "Text Editor Text Marker Items": "{ff349800-ea43-46c1-8c98-878e78f46501}",
    "Editor Tooltip": "{a9a5637f-b2a8-422e-8fb5-dfb4625f0111}",
    "WebEditor": "{75a05685-00a8-4ded-bae5-e7a50bfa929a}",
    "CommonControls": "{c01072a1-a915-4abf-89b7-e2f9e8ec4c7f}",
    "TreeView": "{92ecf08e-8b13-4cf4-99e9-ae2692382185}",
}


def _put(target: dict, names: str, background=None, foreground=None) -> None:
    """Assign one (background, foreground) pair to several ';'-separated names."""
    for name in names.split(";"):
        target[name.strip()] = (background, foreground)


def _editor_colors(p: dict) -> dict:
    """Colors for the classification and editor-surface categories."""
    base, accent, sem, ansi = p["base"], p["accent"], p["semantic"], p["ansi"]
    bg, text = base["background"], base["text"]
    # Dark navy blue: every syntax color, including comments, keeps a contrast of 4.5 on it.
    selection = mix(accent["primary_fill"], "#000000", 0.32)
    inactive_selection = mix(base["text_muted"], bg, 0.25)
    highlight = mix(accent["primary_fill"], bg, 0.30)

    syntax = {"Roslyn Text Editor MEF Items": {}, "Text Editor MEF Items": {},
              "Text Editor Language Service Items": {}}
    mef, roslyn, service = (syntax["Text Editor MEF Items"], syntax["Roslyn Text Editor MEF Items"],
                            syntax["Text Editor Language Service Items"])

    for target in (mef, service):
        _put(target, "Keyword", None, sem["keyword"])
        _put(target, "Comment", None, sem["comment"])
        _put(target, "String", None, sem["string"])
        _put(target, "Number", None, sem["number"])
        _put(target, "Operator", None, base["text_secondary"])
        _put(target, "Preprocessor Keyword", None, sem["control_flow"])
        _put(target, "Excluded Code", None, base["text_muted"])
    _put(mef, "C/C++ User Keywords;CSS Keyword", None, sem["keyword"])
    _put(mef, "HTML Comment;CSS Comment", None, sem["comment"])
    _put(mef, "CSS String Value", None, sem["string"])
    _put(mef, "HTML Operator", None, base["text_secondary"])
    _put(service, "XAML Keyword;XML Keyword;XSLT Keyword", None, sem["keyword"])
    _put(service, "XML Comment;XAML Comment", None, sem["comment"])
    _put(mef, "Type;VBUserTypeClassificationFormat", None, sem["type"])
    _put(mef, "Method", None, sem["function"])
    _put(mef, "Markup Node;XmlNameClassificationFormat;HTML Element Name", None, sem["keyword"])
    _put(mef, "Markup Attribute;XmlAttributeNameClassificationFormat;HTML Attribute Name;CSS Property Name",
         None, sem["variable"])
    _put(mef, "Markup Attribute Value;XmlAttributeValueClassificationFormat;HTML Attribute Value;CSS Property Value",
         None, sem["string"])
    _put(mef, "HTML Tag Delimiter;XmlDelimiterClassificationFormat", None, base["text_muted"])
    _put(mef, "CSS Selector", None, sem["function"])
    _put(mef, "Line Number", None, base["text_muted"])
    _put(mef, "Selected Line Number", None, base["text_secondary"])
    _put(mef, "Selected Text", selection, None)
    _put(mef, "Inactive Selected Text", inactive_selection, None)
    _put(mef, "Matched Selected Text", highlight, None)
    _put(mef, "brace matching", highlight, None)
    _put(mef, "CurrentLineActiveFormat", base["surface"], base["border"])
    _put(mef, "MarkerFormatDefinition/HighlightedReference;MarkerFormatDefinition/HighlightedWrittenReference",
         highlight, None)
    _put(mef, "Visible Whitespace", None, base["text_muted"])
    _put(mef, "Peek Background;StickyScroll Background", base["sidebar"], None)
    _put(mef, "Suggestion Margin;OverviewMarginBackground", bg, None)
    _put(mef, "Peek Focused Border", None, accent["primary"])
    _put(mef, "syntax error", None, ansi["red"])
    _put(mef, "compiler error", None, ansi["bright_red"])
    _put(mef, "compiler warning", None, accent["secondary"])
    _put(mef, "information", None, ansi["blue"])
    _put(mef, "Current Statement", mix(accent["secondary"], bg, 0.35), text)
    _put(mef, "hinted suggestion", None, base["text_muted"])
    _put(mef, "Stale Code", None, base["text_muted"])

    _put(service, "User Types;User Types(Value types);User Types(Interfaces);User Types(Delegates);"
                  "User Types(Enums);User Types(Type parameters)", None, sem["type"])
    _put(service, "String(C# @ Verbatim)", None, sem["string"])
    _put(service, "Error", None, ansi["red"])
    _put(service, "Text", None, text)
    _put(service, "XAML Attribute;XML Attribute", None, sem["variable"])
    _put(service, "XAML Attribute Value", None, sem["string"])
    _put(service, "XAML Name;XML Name", None, sem["keyword"])
    _put(service, "XAML Delimiter;XML Delimiter;XAML Attribute Quotes;XML Attribute Quotes", None, base["text_muted"])
    _put(service, "XAML Markup Extension Class", None, sem["type"])
    _put(service, "XAML Markup Extension Parameter Name", None, sem["variable"])
    _put(service, "XAML Markup Extension Parameter Value", None, sem["string"])
    _put(service, "XAML Text;XML Text;XML Attribute Value", None, text)

    _put(roslyn, "class name;delegate name;enum name;interface name;module name;struct name;type parameter name",
         None, sem["type"])
    _put(roslyn, "method name;extension method name", None, sem["function"])
    _put(roslyn, "keyword - control", None, sem["control_flow"])
    _put(roslyn, "local name;parameter name", None, sem["variable"])
    _put(roslyn, "string - verbatim", None, sem["string"])
    _put(roslyn, "operator - overloaded;punctuation;preprocessor text", None, base["text_secondary"])
    _put(roslyn, "regex - comment", None, sem["comment"])
    _put(roslyn, "regex - character class;regex - anchor;regex - quantifier;regex - grouping;"
                 "regex - alternation;regex - text;regex - self escaped character;regex - other escape",
         None, sem["regex"])
    _put(roslyn, "xml doc comment - attribute name;xml doc comment - attribute quotes;"
                 "xml doc comment - attribute value;xml doc comment - cdata section;xml doc comment - comment;"
                 "xml doc comment - delimiter;xml doc comment - entity reference;xml doc comment - name;"
                 "xml doc comment - processing instruction;xml doc comment - text",
         None, base["text_secondary"])

    web = {}
    _put(web, "JSON Property Name", None, sem["variable"])

    manager, marker, tooltip = {}, {}, {}
    _put(manager, "Plain Text", bg, text)
    _put(manager, "Selected Text", selection, None)
    _put(manager, "Inactive Selected Text", inactive_selection, None)
    _put(manager, "Indicator Margin", bg, None)
    _put(manager, "Visible Whitespace", None, base["text_muted"])
    _put(manager, "outlining.chevron.expanded;outlining.chevron.collapsed", bg, base["text_secondary"])
    _put(marker, "syntax error", None, ansi["red"])
    _put(marker, "compiler error", None, ansi["bright_red"])
    _put(marker, "compiler warning", None, accent["secondary"])
    _put(marker, "information", None, ansi["blue"])
    _put(marker, "Brace Matching (Rectangle)", highlight, None)
    _put(marker, "hinted suggestion", None, base["text_muted"])
    _put(tooltip, "Plain Text", base["surface"], text)

    return {**syntax, "Text Editor Text Manager Items": manager,
            "Text Editor Text Marker Items": marker, "Editor Tooltip": tooltip, "WebEditor": web}


def _shell_colors(p: dict) -> dict:
    """Colors for the Visual Studio window chrome (Environment and Shell)."""
    base, accent = p["base"], p["accent"]
    bg, sidebar, surface, border = base["background"], base["sidebar"], base["surface"], base["border"]
    text, secondary, muted = base["text"], base["text_secondary"], base["text_muted"]
    fill, fill_hover, on_fill = accent["primary_fill"], accent["primary_fill_hover"], accent["on_primary_fill"]
    hover = mix(fill, bg, 0.25)
    pressed = mix(fill, bg, 0.45)
    raised = mix(text, bg, 0.12)

    env = {}
    backgrounds = {
        bg: "EnvironmentBackground;EnvironmentBackgroundGradientBegin;EnvironmentBackgroundGradientEnd;"
            "EnvironmentBackgroundGradientMiddle1;EnvironmentBackgroundGradientMiddle2;Window;Background;"
            "CommandBarGradientBegin;CommandBarGradientMiddle;CommandBarGradientEnd;FileTabBackground;"
            "FileTabChannelBackground;FileTabInactiveGradientTop;FileTabInactiveGradientBottom;"
            "FileTabGradientDark;FileTabGradientLight;MainWindowActiveCaption;MainWindowInactiveCaption;"
            "TitleBarActive;TitleBarInactive;TitleBarActiveGradientBegin;TitleBarActiveGradientEnd;"
            "TitleBarActiveGradientMiddle1;TitleBarActiveGradientMiddle2;TitleBarInactiveGradientBegin;"
            "TitleBarInactiveGradientEnd;ScrollBarBackground;ScrollBar;Menu;DocWellOverflowButtonBackground",
        sidebar: "ToolWindowBackground;ToolWindowContentGrid;ToolWindowTabGradientBegin;ToolWindowTabGradientEnd;"
                 "ToolWindowContentTabGradientBegin;ToolWindowContentTabGradientEnd;ToolboxBackground;"
                 "ToolboxGradientDark;ToolboxGradientLight;PanelGradientDark;PanelGradientLight;"
                 "GridHeadingBackground;ToolWindowFloatingFrame;ToolWindowFloatingFrameInactive",
        surface: "FileTabSelectedBackground;FileTabSelectedGradientTop;FileTabSelectedGradientMiddle1;"
                 "FileTabSelectedGradientMiddle2;FileTabSelectedGradientBottom;FileTabLastActiveGradientTop;"
                 "FileTabLastActiveGradientMiddle1;FileTabLastActiveGradientMiddle2;FileTabLastActiveGradientBottom;"
                 "FileTabActiveGroupBackground;FileTabActiveGroupTitleBackground;FileTabGroupTitleBackground;"
                 "ToolWindowTabSelectedTab;CommandBarMenuBackgroundGradientBegin;CommandBarMenuBackgroundGradientEnd;"
                 "CommandBarMenuIconBackground;ComboBoxBackground;ComboBoxFocusedBackground;"
                 "ComboBoxPopupBackgroundBegin;ComboBoxPopupBackgroundEnd;DropDownBackground;"
                 "DropDownPopupBackgroundBegin;DropDownPopupBackgroundEnd;SearchBoxBackground;ToolTip;"
                 "PanelTitleBar;ControlEditRequiredBackground;CommandBarSelected;CommandBarOptionsBackground;"
                 "ToolWindowCodeBlockBackground",
        hover: "CommandBarHover;CommandBarMenuItemMouseOver;CommandBarMouseOverBackgroundBegin;"
               "CommandBarMouseOverBackgroundMiddle1;CommandBarMouseOverBackgroundMiddle2;"
               "CommandBarMouseOverBackgroundEnd;FileTabHotGradientTop;FileTabHotGradientBottom;"
               "ToolWindowTabMouseOverBackgroundBegin;ToolWindowTabMouseOverBackgroundEnd;"
               "ComboBoxItemMouseOverBackground;ComboBoxMouseOverBackgroundBegin;ComboBoxMouseOverBackgroundMiddle1;"
               "ComboBoxMouseOverBackgroundMiddle2;ComboBoxMouseOverBackgroundEnd;ComboBoxButtonMouseOverBackground;"
               "DropDownMouseOverBackgroundBegin;DropDownMouseOverBackgroundMiddle1;DropDownMouseOverBackgroundMiddle2;"
               "DropDownMouseOverBackgroundEnd;DropDownButtonMouseOverBackground;SearchBoxMouseOverBackgroundBegin;"
               "SearchBoxMouseOverBackgroundMiddle1;SearchBoxMouseOverBackgroundMiddle2;SearchBoxMouseOverBackgroundEnd;"
               "ToolWindowButtonHoverActive;ToolWindowButtonHoverInactive;MainWindowButtonHoverActive;"
               "MainWindowButtonHoverInactive;ScrollBarArrowMouseOverBackground;DocWellOverflowButtonMouseOverBackground",
        pressed: "CommandBarMouseDownBackgroundBegin;CommandBarMouseDownBackgroundMiddle;"
                 "CommandBarMouseDownBackgroundEnd;ToolWindowButtonDown;MainWindowButtonDown;"
                 "ComboBoxMouseDownBackground;ComboBoxButtonMouseDownBackground;DropDownMouseDownBackground;"
                 "DropDownButtonMouseDownBackground;ScrollBarArrowPressedBackground;SearchBoxPressedBackground;"
                 "Highlight;ComboBoxSelection",
        border: "ToolWindowBorder;ToolWindowTabBorder;ToolWindowTabSeparator;CommandBarBorder;CommandBarMenuBorder;"
                "CommandBarMenuSeparator;CommandBarToolBarBorder;CommandBarToolBarSeparator;FileTabBorder;"
                "FileTabInactiveBorder;FileTabPrimarySeparator;FileTabSecondarySeparator;ComboBoxBorder;"
                "ComboBoxPopupBorder;DropDownBorder;DropDownPopupBorder;SearchBoxBorder;ControlOutline;"
                "PanelBorder;PanelSeparator;ToolTipBorder;GridLine;ScrollBarBorder;WindowFrame;"
                "MainWindowActiveDefaultBorder;MainWindowInactiveBorder;TitleBarActiveBorder;ActiveBorder;"
                "InactiveBorder;DropShadowBackground",
        mix(muted, bg, 0.45): "ScrollBarThumbBackground;ScrollBarThumbBorder;FileTabScrollBarThumb",
        muted: "ScrollBarThumbMouseOverBackground;ScrollBarThumbMouseOverBorder;FileTabScrollBarThumbHover",
        secondary: "ScrollBarThumbPressedBackground;ScrollBarThumbPressedBorder;FileTabScrollBarThumbPressed",
        fill: "AccentMedium;AccentDark;FileTabSelectedBorder;ToolWindowTabSelectedBorder",
        fill_hover: "AccentBorder;FileTabHotBorder;ComboBoxFocusedBorder;SearchBoxMouseOverBorder;SearchBoxPressedBorder",
        accent["primary"]: "AccentLight",
        raised: "AccentPale",
    }
    for color, names in backgrounds.items():
        _put(env, names, color, None)
    foregrounds = {
        text: "WindowText;ToolWindowText;PanelText;MenuText;ButtonText;CaptionText;InactiveCaptionText;"
              "FileTabSelectedText;FileTabHotText;FileTabLastActiveText;CommandBarTextActive;CommandBarTextHover;"
              "CommandBarTextSelected;CommandBarTextMouseDown;CommandBarTextHoverOverSelected;"
              "CommandBarMenuGlyph;ToolWindowTabSelectedText;ToolWindowTabSelectedActiveText;"
              "ToolWindowTabMouseOverText;ComboBoxText;ComboBoxItemText;ComboBoxItemMouseOverText;"
              "ComboBoxMouseOverText;ComboBoxMouseDownText;ComboBoxFocusedText;DropDownText;"
              "DropDownMouseOverText;DropDownMouseDownText;GridHeadingText;PanelTitleBarText;"
              "TitleBarActiveText;MainWindowSolutionNameActiveText;HighlightText",
        secondary: "FileTabText;FileTabInactiveText;FileTabParentText;ToolWindowTabText;CommandBarTextInactive;"
                   "ComboBoxItemTextInactive;ComboBoxGlyph;DropDownGlyph;ScrollBarArrowGlyph;"
                   "FileTabInactiveGlyph;FileTabHotGlyph;ToolWindowButtonActiveGlyph;ToolWindowButtonInactiveGlyph;"
                   "TitleBarInactiveText;MainWindowInactiveCaption;PanelTitleBarUnselected;"
                   "MainWindowSolutionNameInactiveText",
        muted: "GrayText;ControlEditHintText;ToolTipHintText;ComboBoxDisabledText;DropDownDisabledText;"
               "CommandBarMenuWatermarkText",
        accent["primary"]: "ControlLinkText;PanelHyperlink;PanelHyperlinkHover;CommandBarMenuLinkText",
    }
    # Visual Studio stores Environment text colors in the background slot of the
    # pair (the foreground slot stays empty), so they are written there.
    for color, names in foregrounds.items():
        _put(env, names, color, None)
    env["MainWindowActiveCaption"] = (bg, text)
    env["MainWindowInactiveCaption"] = (bg, secondary)
    env["StatusBarDefault"] = (fill, on_fill)
    env["StatusBarNoSolution"] = (fill, on_fill)
    env["StatusBarHighlight"] = (fill_hover, on_fill)
    env["StatusBarBuilding"] = (mix(accent["secondary"], bg, 0.55), text)
    env["StatusBarDebugging"] = (mix(p["ansi"]["red"], bg, 0.55), text)
    env["StatusBarText"] = (on_fill, None)
    env["ToolTip"] = (surface, text)

    shell = {}
    _put(shell, "SolidBackgroundFillBase;SolidBackgroundFillBaseAlt", bg)
    _put(shell, "SolidBackgroundFillSecondary", sidebar)
    _put(shell, "SolidBackgroundFillTertiary;SurfaceBackgroundFillDefault", surface)
    _put(shell, "SolidBackgroundFillQuaternary", raised)
    _put(shell, "SolidBackgroundFillQuinary;SolidBackgroundFillSenary;ControlSolidFillDefault", border)
    _put(shell, "AccentFillDefault", fill)
    _put(shell, "AccentFillSecondary;AccentFillTertiary", fill_hover)
    _put(shell, "AccentFillSelectedTextBackground", pressed)
    _put(shell, "AccentTextFillPrimary;AccentTextFillSecondary;HyperlinkFillPrimary", accent["primary"])
    _put(shell, "HyperlinkFillSecondary;HyperlinkFillTertiary", p["semantic"]["variable"])
    _put(shell, "TextFillPrimary", text)
    _put(shell, "TextFillSecondary", secondary)
    _put(shell, "TextFillTertiary", muted)
    _put(shell, "CardStrokeDefaultSolid;CardStrokeDefaultSolidAlt;ControlStrokeDefault;DividerStrokeDefault",
         border)
    # Visual Studio 2026 paints the window frame (title, menu and tool bars, document
    # tab strip) and the status bar from this category instead of Environment.
    # The status bar fills are overlays in Dark; here they are opaque colors.
    frame = {}
    _put(frame, "EnvironmentBackground;EnvironmentBody", sidebar)
    _put(frame, "EnvironmentHeader;EnvironmentHeaderInactive;EnvironmentTab;EnvironmentTabInactive", surface)
    _put(frame, "EnvironmentBodyText", text)
    _put(frame, "EnvironmentBorder;EnvironmentLogo", accent["primary"])
    _put(frame, "EnvironmentBorderInactive", border)
    _put(frame, "StatusBarBackgroundFillRest", fill)
    _put(frame, "StatusBarBackgroundFillBuilding", mix(accent["secondary"], bg, 0.55))
    _put(frame, "StatusBarBackgroundFillDebugging", mix(p["ansi"]["red"], bg, 0.55))
    _put(frame, "StatusBarBackgroundFillSolutionLoading", fill_hover)
    _put(frame, "StatusBarTextFillRest;StatusBarTextFillSolutionLoading", on_fill)
    _put(frame, "StatusBarTextFillBuilding;StatusBarTextFillDebugging", text)
    _put(frame, "StatusBarTextFillDisabled", mix(on_fill, fill, 0.45))
    # Controls (buttons, text boxes, check boxes) and tree views such as Solution Explorer.
    hovered = mix(text, bg, 0.18)
    controls = {}
    _put(controls, "Button", raised, text)
    _put(controls, "ButtonBorder;ButtonBorderDisabled", border)
    _put(controls, "ButtonBorderHover", mix(text, bg, 0.30))
    _put(controls, "ButtonBorderPressed;ButtonBorderFocused", accent["primary"])
    _put(controls, "ButtonBorderDefault", fill)
    _put(controls, "ButtonDefault", fill, on_fill)
    _put(controls, "ButtonFocused;ButtonPressed", surface, text)
    _put(controls, "ButtonHover", hovered, text)
    _put(controls, "ButtonDisabled", surface, muted)
    _put(controls, "CheckBoxBorder;CheckBoxBorderHover", muted)
    _put(controls, "CheckBoxBorderFocused;CheckBoxBorderPressed", accent["primary"])
    _put(controls, "CheckBoxBackgroundHover;CheckBoxBackgroundPressed", raised)
    _put(controls, "CheckBoxGlyph;CheckBoxGlyphFocused;CheckBoxGlyphHover;CheckBoxGlyphPressed", secondary)
    _put(controls, "CheckBoxText;CheckBoxTextFocused;CheckBoxTextHover;CheckBoxTextPressed", text)
    _put(controls, "CheckBoxTextDisabled;CheckBoxGlyphDisabled;CheckBoxBorderDisabled", muted)
    _put(controls, "TextBoxBackground", surface)
    _put(controls, "TextBoxBackgroundFocused", bg)
    _put(controls, "TextBoxBorder", border)
    _put(controls, "TextBoxBorderFocused", accent["primary"])
    _put(controls, "TextBoxText;TextBoxTextFocused", text)
    _put(controls, "TextBoxTextDisabled", muted)
    _put(controls, "TextBoxWatermark", muted)
    _put(controls, "ComboBoxBackgroundFocused", bg)
    _put(controls, "ComboBoxBorderFocused", accent["primary"])
    _put(controls, "ComboBoxTextFocused", text)
    _put(controls, "ComboBoxTextInputSelection", pressed)
    _put(controls, "InnerTabActiveBackground;InnerTabInactiveBackground;InnerTabInactiveHoverBackground", bg)
    _put(controls, "InnerTabActiveBorder;InnerTabInactiveHoverBorder", accent["primary"])
    _put(controls, "InnerTabInactiveBorder", border)
    _put(controls, "InnerTabActiveText;InnerTabInactiveHoverText", text)
    _put(controls, "InnerTabInactiveText", secondary)

    tree = {}
    _put(tree, "Background", sidebar, text)
    _put(tree, "SelectedItemActive", mix(text, bg, 0.12), text)
    _put(tree, "SelectedItemInactive", mix(text, bg, 0.07), text)
    _put(tree, "HighlightedSpan", mix(accent["secondary"], bg, 0.35), text)
    _put(tree, "DragOverItem", pressed, text)
    _put(tree, "ItemAdornment", None, secondary)
    _put(tree, "Glyph;GlyphMouseOver;SelectedItemActiveGlyph;SelectedItemActiveGlyphMouseOver;"
               "SelectedItemInactiveGlyph;SelectedItemInactiveGlyphMouseOver", secondary)
    return {"Environment": env, "Shell": shell, "ShellInternal": frame,
            "CommonControls": controls, "TreeView": tree}


def build_categories(palette: dict) -> dict:
    """Build every category the theme defines.

    Args:
        palette: The parsed palette.json.

    Returns:
        Mapping of category name to (category GUID, {color name: (background, foreground)}).
    """
    colors = {**_editor_colors(palette), **_shell_colors(palette)}
    return {name: (CATEGORY_GUIDS[name], values) for name, values in colors.items()}


if __name__ == "__main__":
    for category_name, (guid, values) in build_categories(load_palette()).items():
        print(f"{category_name} {guid}: {len(values)} colors")
