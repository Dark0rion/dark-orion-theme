"""Tests for the Windows Terminal color scheme generator."""
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import generate_windows_terminal_theme as gen  # noqa: E402
from palette_utils import load_palette, mix  # noqa: E402

PALETTE = load_palette()
SCHEME = gen.build_scheme(PALETTE)
HEX = re.compile(r"^#[0-9a-f]{6}$")
SCHEME_KEYS = {
    "name", "background", "foreground", "cursorColor", "selectionBackground",
    "black", "red", "green", "yellow", "blue", "purple", "cyan", "white",
    "brightBlack", "brightRed", "brightGreen", "brightYellow",
    "brightBlue", "brightPurple", "brightCyan", "brightWhite",
}


class SchemeTests(unittest.TestCase):
    def test_has_exactly_the_keys_windows_terminal_reads(self):
        self.assertEqual(set(SCHEME), SCHEME_KEYS)

    def test_name(self):
        self.assertEqual(SCHEME["name"], "Dark Orion")

    def test_every_color_is_lowercase_hex(self):
        for key, value in SCHEME.items():
            if key != "name":
                self.assertRegex(value, HEX, key)

    def test_ansi_colors_come_from_the_palette(self):
        ansi = PALETTE["ansi"]
        for key, name in {"black": "black", "red": "red", "purple": "magenta", "brightPurple": "bright_magenta",
                          "brightBlack": "bright_black", "brightWhite": "bright_white"}.items():
            self.assertEqual(SCHEME[key], ansi[name], key)

    def test_base_colors_match_the_other_terminal_ports(self):
        base, accent = PALETTE["base"], PALETTE["accent"]
        self.assertEqual(SCHEME["background"], base["background"])
        self.assertEqual(SCHEME["foreground"], base["text"])
        self.assertEqual(SCHEME["cursorColor"], accent["primary"])
        self.assertEqual(SCHEME["selectionBackground"], mix(accent["primary_fill"], base["background"], 0.45))


class FragmentTests(unittest.TestCase):
    def test_fragment_wraps_the_scheme(self):
        fragment = json.loads(gen.build_fragment(PALETTE))
        self.assertEqual(fragment, {"schemes": [SCHEME]})

    def test_fragment_ends_with_newline_and_is_valid_json(self):
        text = gen.build_fragment(PALETTE)
        self.assertTrue(text.endswith("\n"))
        json.loads(text)


if __name__ == "__main__":
    unittest.main()

