"""Tests for the palette to Visual Studio color mapping."""
import functools
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from palette_utils import contrast_ratio, load_palette  # noqa: E402
from vs_install import find_ide_dir  # noqa: E402
from vs_theme_colors import build_categories  # noqa: E402
from vs_theme_data import decode_category  # noqa: E402

DARK_GUID = "1ded0138-47ce-435e-84ef-9ec1f439b749"
HEX = re.compile(r"^#[0-9a-f]{6}([0-9a-f]{2})?$")

PALETTE = load_palette()
CATEGORIES = build_categories(PALETTE)
EDITOR = "Text Editor MEF Items"
ROSLYN = "Roslyn Text Editor MEF Items"
MANAGER = "Text Editor Text Manager Items"
ENV = "Environment"


def color(category: str, name: str) -> tuple:
    return CATEGORIES[category][1][name]


@functools.lru_cache(maxsize=1)
def installed_dark_names() -> dict:
    """Return {category: {color name: (background, foreground)}} from every Dark theme
    .pkgdef of the installed Visual Studio, or {} when it is not installed."""
    pattern = re.compile(r'^\[[^\]]*\{' + DARK_GUID + r'\}\\([^\]\\]+)\]\s*\n"Data"=hex:((?:[0-9a-f,\s]|\\\s)*)', re.M)
    root = find_ide_dir()
    if root is not None:
        names = {}
        for pkgdef in root.rglob("*.pkgdef"):
            text = pkgdef.read_text(encoding="utf-8-sig", errors="ignore")
            if DARK_GUID not in text:
                continue
            for category, raw in pattern.findall(text):
                try:
                    _, colors = decode_category(bytes.fromhex(re.sub(r"[,\s\\]", "", raw)))
                except ValueError:
                    continue
                names.setdefault(category, {}).update(colors)
        return names
    return {}


class ColorMappingTests(unittest.TestCase):
    def test_all_values_are_lowercase_hex(self):
        for category, (_, colors) in CATEGORIES.items():
            for name, pair in colors.items():
                for value in pair:
                    self.assertTrue(value is None or HEX.match(value), f"{category}/{name}: {value}")

    def test_selection_is_readable(self):
        text = PALETTE["base"]["text"]
        background = color(MANAGER, "Selected Text")[0]
        self.assertGreaterEqual(contrast_ratio(text, background), 4.5)
        self.assertGreaterEqual(contrast_ratio(text, color(ENV, "Highlight")[0]), 4.5)

    def test_syntax_colors_are_readable_on_selection(self):
        selection = color(MANAGER, "Selected Text")[0]
        roles = {**PALETTE["semantic"], "text": PALETTE["base"]["text"],
                 "text_secondary": PALETTE["base"]["text_secondary"]}
        for role, hex_color in roles.items():
            self.assertGreaterEqual(contrast_ratio(hex_color, selection), 4.5, role)

    def test_syntax_roles(self):
        semantic = PALETTE["semantic"]
        expected = {
            (EDITOR, "Keyword"): semantic["keyword"],
            (EDITOR, "Comment"): semantic["comment"],
            (EDITOR, "String"): semantic["string"],
            (EDITOR, "Number"): semantic["number"],
            (EDITOR, "Type"): semantic["type"],
            (ROSLYN, "class name"): semantic["type"],
            (ROSLYN, "interface name"): semantic["type"],
            (ROSLYN, "method name"): semantic["function"],
            (ROSLYN, "keyword - control"): semantic["control_flow"],
            (ROSLYN, "local name"): semantic["variable"],
        }
        for (category, name), hex_color in expected.items():
            self.assertEqual(color(category, name)[1], hex_color, f"{category}/{name}")

    def test_shell_roles(self):
        base, accent = PALETTE["base"], PALETTE["accent"]
        self.assertEqual(color(ENV, "EnvironmentBackground")[0], base["background"])
        self.assertEqual(color(ENV, "ToolWindowBackground")[0], base["sidebar"])
        self.assertEqual(color(ENV, "StatusBarDefault"), (accent["primary_fill"], accent["on_primary_fill"]))
        self.assertEqual(color(ENV, "WindowText"), (base["text"], None))

    def test_window_frame_roles(self):
        """Visual Studio 2026 paints the window frame and status bar from ShellInternal."""
        base, accent = PALETTE["base"], PALETTE["accent"]
        frame = "ShellInternal"
        self.assertEqual(color(frame, "EnvironmentBackground")[0], base["sidebar"])
        self.assertEqual(color(frame, "EnvironmentBody")[0], base["sidebar"])
        self.assertEqual(color(frame, "EnvironmentHeader")[0], base["surface"])
        self.assertEqual(color(frame, "EnvironmentTab")[0], base["surface"])
        self.assertEqual(color(frame, "StatusBarBackgroundFillRest")[0], accent["primary_fill"])
        self.assertEqual(color(frame, "StatusBarTextFillRest")[0], accent["on_primary_fill"])
        self.assertGreaterEqual(contrast_ratio(accent["on_primary_fill"], accent["primary_fill"]), 4.5)

    def test_controls_tree_and_json_roles(self):
        base, accent, sem = PALETTE["base"], PALETTE["accent"], PALETTE["semantic"]
        self.assertEqual(color("WebEditor", "JSON Property Name")[1], sem["variable"])
        self.assertEqual(color("CommonControls", "ButtonDefault"), (accent["primary_fill"], accent["on_primary_fill"]))
        self.assertEqual(color("CommonControls", "TextBoxBorderFocused")[0], accent["primary"])
        self.assertEqual(color("TreeView", "Background")[0], base["sidebar"])
        for name in ("SelectedItemActive", "SelectedItemInactive"):
            background, foreground = color("TreeView", name)
            self.assertGreaterEqual(contrast_ratio(foreground, background), 4.5, name)

    def test_names_exist_in_installed_dark_theme(self):
        installed = installed_dark_names()
        if not installed:
            self.skipTest("Visual Studio is not installed")
        for category, (_, colors) in CATEGORIES.items():
            self.assertIn(category, installed, category)
            unknown = set(colors) - set(installed[category])
            self.assertFalse(unknown, f"{category}: unknown names {sorted(unknown)}")

    def test_slots_match_installed_dark_theme(self):
        """A color must sit in a slot (background or foreground) that Dark also uses for that name."""
        installed = installed_dark_names()
        if not installed:
            self.skipTest("Visual Studio is not installed")
        for category, (_, colors) in CATEGORIES.items():
            for name, pair in colors.items():
                dark = installed[category][name]
                for slot, label in ((0, "background"), (1, "foreground")):
                    if pair[slot] is not None:
                        self.assertIsNotNone(dark[slot], f"{category}/{name}: Dark has no {label} slot")


if __name__ == "__main__":
    unittest.main()
