"""Tests for the Visual Studio theme-data encoder."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from vs_install import find_ide_dir  # noqa: E402
from vs_theme_data import decode_category, encode_category, to_pkgdef_hex  # noqa: E402

GUID = "{c6788ac6-3c60-4209-9d69-8f4c12a60044}"


class EncoderTests(unittest.TestCase):
    def test_roundtrip(self):
        colors = {
            "Both": ("#1f1f1f", "#fafafa"),
            "OnlyForeground": (None, "#7aa2ff"),
            "OnlyBackground": ("#151517", None),
        }
        self.assertEqual(decode_category(encode_category(GUID, colors)), (GUID, colors))

    def test_known_bytes(self):
        blob = encode_category(GUID, {"Body": ("#1f1f1f", "#fafafa")})
        self.assertTrue(blob.endswith(b"Body" + bytes.fromhex("011f1f1fff01fafafaff")))
        self.assertEqual(int.from_bytes(blob[:4], "little"), len(blob))

    def test_rejects_malformed_colors(self):
        for bad in ("#abcd", "#12345g", "123456", "#1234567"):
            with self.assertRaises(ValueError, msg=bad):
                encode_category(GUID, {"Body": (bad, None)})

    def test_hex_format(self):
        self.assertEqual(to_pkgdef_hex(b"\x01\xab"), "hex:01,ab")

    def test_installed_vs_roundtrip(self):
        ide = find_ide_dir()
        if ide is None:
            self.skipTest("Visual Studio is not installed")
        text = (ide / "CommonExtensions/Platform/Theme.Dark.pkgdef").read_text(encoding="utf-8-sig")
        matches = re.findall(r'^"Data"=hex:((?:[0-9a-f,\s]|\\\s)*)', text, re.M)
        self.assertGreater(len(matches), 0)
        for raw in matches:
            blob = bytes.fromhex(re.sub(r"[,\s\\]", "", raw))
            self.assertEqual(encode_category(*decode_category(blob)), blob)


if __name__ == "__main__":
    unittest.main()
