"""Tests for the Visual Studio extension generator."""
import hashlib
import json
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import generate_visualstudio_theme as gen  # noqa: E402
from palette_utils import ROOT, load_palette  # noqa: E402
from vs_theme_colors import build_categories  # noqa: E402

NS = {"m": "http://schemas.microsoft.com/developer/vsx-schema/2011"}
CATEGORIES = build_categories(load_palette())


def build(directory: str) -> Path:
    return gen.build_vsix(Path(directory) / "DarkOrion.vsix")


class GeneratorTests(unittest.TestCase):
    def test_pkgdef_registers_theme(self):
        text = gen.build_pkgdef(CATEGORIES)
        self.assertIn(rf"[$RootKey$\Themes\{gen.THEME_GUID}]", text)
        self.assertIn('@="Dark Orion"', text)
        self.assertIn(f'"FallbackId"="{gen.FALLBACK_GUID}"', text)
        self.assertEqual(len(re.findall(r'^"Data"=hex:', text, re.M)), len(CATEGORIES))
        for name in CATEGORIES:
            self.assertIn(rf"[$RootKey$\Themes\{gen.THEME_GUID}\{name}]", text)

    def test_manifest_is_valid(self):
        root = ET.fromstring(gen.build_manifest("0.1.0"))
        identity = root.find("m:Metadata/m:Identity", NS)
        self.assertEqual(identity.get("Id"), gen.VSIX_ID)
        self.assertEqual(identity.get("Publisher"), "JoshueDev")
        self.assertEqual(identity.get("Version"), "0.1.0")
        targets = root.findall("m:Installation/m:InstallationTarget", NS)
        self.assertEqual({t.get("Id") for t in targets}, {
            "Microsoft.VisualStudio.Community", "Microsoft.VisualStudio.Pro",
            "Microsoft.VisualStudio.Enterprise"})
        for target in targets:
            self.assertEqual(target.get("Version"), "[17.0,19.0)")
            self.assertEqual(target.find("m:ProductArchitecture", NS).text, "amd64")
        asset = root.find("m:Assets/m:Asset", NS)
        self.assertEqual((asset.get("Type"), asset.get("Path")),
                         ("Microsoft.VisualStudio.VsPackage", "DarkOrion.pkgdef"))

    def test_manifest_declares_prerequisites(self):
        # The Visual Studio Marketplace rejects extensions without a Prerequisites block.
        root = ET.fromstring(gen.build_manifest("0.1.0"))
        prerequisite = root.find("m:Prerequisites/m:Prerequisite", NS)
        self.assertEqual(prerequisite.get("Id"), "Microsoft.VisualStudio.Component.CoreEditor")
        self.assertEqual(prerequisite.get("Version"), "[17.0,)")

    def test_catalog_declares_the_required_component(self):
        # VSIXInstaller rejects Prerequisites unless catalog.json lists the component
        # with localized resources (verified against Visual Studio 2026).
        catalog = json.loads(gen.build_catalog_json("0.1.0", 1234))
        packages = {package["id"]: package for package in catalog["packages"]}
        extension = packages[gen.VSIX_ID]
        self.assertEqual(extension["dependencies"], {"Microsoft.VisualStudio.Component.CoreEditor": "[17.0,)"})
        component = packages["Microsoft.VisualStudio.Component.CoreEditor"]
        self.assertEqual(component["type"], "Component")
        self.assertEqual(component["localizedResources"][0]["language"], "en-US")

    def test_manifest_json_lists_every_file_with_its_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            with zipfile.ZipFile(build(directory)) as archive:
                listed = json.loads(archive.read("manifest.json"))["files"]
                for entry in listed:
                    name = entry["fileName"].lstrip("/")
                    self.assertEqual(entry["sha256"], hashlib.sha256(archive.read(name)).hexdigest().upper(), name)
                self.assertEqual({e["fileName"].lstrip("/") for e in listed},
                                 set(archive.namelist()) - {"manifest.json", "catalog.json", "[Content_Types].xml"})

    def test_content_types_namespace(self):
        root = ET.fromstring(gen.build_content_types())
        self.assertEqual(root.tag, "{http://schemas.openxmlformats.org/package/2006/content-types}Types")

    def test_vsix_contents(self):
        with tempfile.TemporaryDirectory() as directory:
            with zipfile.ZipFile(build(directory)) as archive:
                names = set(archive.namelist())
        self.assertEqual(names, {"extension.vsixmanifest", "[Content_Types].xml", "DarkOrion.pkgdef",
                                 "License.txt", "images/icon.png", "images/preview.png",
                                 "manifest.json", "catalog.json"})

    def test_build_is_deterministic(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            self.assertEqual(build(first).read_bytes(), build(second).read_bytes())

    def test_version_is_the_highest_changelog_version(self):
        changelog = (ROOT / "ports/visual-studio/CHANGELOG.md").read_text(encoding="utf-8")
        versions = [tuple(map(int, v.split("."))) for v in re.findall(r"^## (\d+\.\d+\.\d+)", changelog, re.M)]
        self.assertEqual(versions, sorted(versions, reverse=True), "changelog must list newest first")
        self.assertEqual(tuple(map(int, gen.read_version().split("."))), max(versions))
        self.assertIn(f'Version="{gen.read_version()}"', gen.build_manifest(gen.read_version()))

    def test_read_version_skips_unreleased_heading(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "CHANGELOG.md"
            path.write_text("# Changelog\n\n## Unreleased\n\n## 1.2.3\n\n## 1.0.0\n", encoding="utf-8")
            self.assertEqual(gen.read_version(path), "1.2.3")

    def test_read_version_without_a_release_heading_is_a_clear_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "CHANGELOG.md"
            path.write_text("# Changelog\n\n## Unreleased\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "no version heading"):
                gen.read_version(path)

    def test_zip_entries_do_not_depend_on_the_host_os(self):
        with tempfile.TemporaryDirectory() as directory:
            with zipfile.ZipFile(build(directory)) as archive:
                self.assertEqual({info.create_system for info in archive.infolist()}, {0})


if __name__ == "__main__":
    unittest.main()
