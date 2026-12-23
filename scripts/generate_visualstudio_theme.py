"""Generate the Dark Orion Visual Studio extension (.vsix) from palette/palette.json.

A Visual Studio theme extension is a zip with a manifest and a `.pkgdef` file
that registers the theme and its color categories. This script writes both from
the palette and zips them with the icon, preview image and license, so no
Visual Studio SDK or .NET project is needed.

Usage:
    python3 scripts/generate_visualstudio_theme.py

Output:
    ports/visual-studio/DarkOrion.vsix
"""
import hashlib
import json
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

from palette_utils import ROOT, load_palette
from vs_theme_colors import build_categories
from vs_theme_data import encode_category, to_pkgdef_hex

PORT_DIR = ROOT / "ports/visual-studio"
OUTPUT = PORT_DIR / "DarkOrion.vsix"

# Never change THEME_GUID or VSIX_ID: they identify the theme and extension across updates.
THEME_GUID = "{f2f4a1de-7b0c-4c1e-9a52-3d1c8e7b6a40}"
FALLBACK_GUID = "{1ded0138-47ce-435e-84ef-9ec1f439b749}"  # built-in Dark theme
VSIX_ID = "DarkOrion.VisualStudio.JoshueDev"
PUBLISHER = "JoshueDev"
THEME_NAME = "Dark Orion"
DESCRIPTION = ("A soft dark theme with a blue primary and amber functions: violet control flow, "
               "teal types, light-blue variables. Easy on the eyes, no glare.")
HOMEPAGE = "https://github.com/Dark0rion/dark-orion-theme"
PRODUCTS = ["Microsoft.VisualStudio.Community", "Microsoft.VisualStudio.Pro", "Microsoft.VisualStudio.Enterprise"]
VERSION_RANGE = "[17.0,19.0)"
COMPONENT_ID = "Microsoft.VisualStudio.Component.CoreEditor"
COMPONENT_RANGE = "[17.0,)"
EXTENSION_DIR = r"[installdir]\Common7\IDE\Extensions\DarkOrion"
ZIP_TIMESTAMP = (2020, 1, 1, 0, 0, 0)
PKGDEF_NAME = "DarkOrion.pkgdef"


def read_version(changelog_path: Path = PORT_DIR / "CHANGELOG.md") -> str:
    """Return the first version heading ("## x.y.z") of the changelog, newest first.

    Headings that are not versions, such as "## Unreleased", are skipped.

    Raises:
        ValueError: If the changelog has no version heading.
    """
    match = re.search(r"^## (\d+\.\d+\.\d+)", changelog_path.read_text(encoding="utf-8"), re.M)
    if match is None:
        raise ValueError(f"no version heading (## x.y.z) found in {changelog_path}")
    return match.group(1)


def build_pkgdef(categories: dict) -> str:
    """Write the .pkgdef that registers the theme and its color categories.

    Args:
        categories: Output of build_categories().

    Returns:
        The pkgdef text.
    """
    lines = [
        rf"[$RootKey$\Themes\{THEME_GUID}]",
        f'@="{THEME_NAME}"',
        f'"Name"="{THEME_NAME}"',
        f'"FallbackId"="{FALLBACK_GUID}"',
        "",
    ]
    for name, (guid, colors) in categories.items():
        blob = encode_category(guid, colors)
        lines += [rf"[$RootKey$\Themes\{THEME_GUID}\{name}]", f'"Data"={to_pkgdef_hex(blob)}', ""]
    return "\r\n".join(lines)


def build_manifest(version: str) -> str:
    """Write extension.vsixmanifest for Visual Studio 2022 and 2026 (amd64)."""
    targets = "\n".join(
        f'    <InstallationTarget Id="{product}" Version="{VERSION_RANGE}">\n'
        f"      <ProductArchitecture>amd64</ProductArchitecture>\n"
        f"    </InstallationTarget>"
        for product in PRODUCTS
    )
    return f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Id="{VSIX_ID}" Version="{version}" Language="en-US" Publisher="{PUBLISHER}" />
    <DisplayName>{THEME_NAME}</DisplayName>
    <Description xml:space="preserve">{escape(DESCRIPTION)}</Description>
    <MoreInfo>{HOMEPAGE}</MoreInfo>
    <License>License.txt</License>
    <Icon>images/icon.png</Icon>
    <PreviewImage>images/preview.png</PreviewImage>
    <Tags>theme, dark, color theme</Tags>
  </Metadata>
  <Installation>
{targets}
  </Installation>
  <Dependencies>
    <Dependency Id="Microsoft.Framework.NDP" DisplayName="Microsoft .NET Framework" Version="[4.5,)" />
  </Dependencies>
  <Prerequisites>
    <Prerequisite Id="{COMPONENT_ID}" Version="{COMPONENT_RANGE}" DisplayName="Visual Studio core editor" />
  </Prerequisites>
  <Assets>
    <Asset Type="Microsoft.VisualStudio.VsPackage" Path="{PKGDEF_NAME}" />
  </Assets>
</PackageManifest>
"""


def build_content_types() -> str:
    """Write [Content_Types].xml covering every file type in the package."""
    return """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="vsixmanifest" ContentType="text/xml" />
  <Default Extension="pkgdef" ContentType="text/plain" />
  <Default Extension="json" ContentType="application/json" />
  <Default Extension="txt" ContentType="text/plain" />
  <Default Extension="png" ContentType="application/octet-stream" />
</Types>
"""


def build_manifest_json(parts: dict) -> str:
    """Write manifest.json: the version, install size and SHA-256 of every packaged file.

    Args:
        parts: Mapping of package path to file bytes (everything except the three metadata files).
    """
    files = [{"fileName": "/" + name, "sha256": hashlib.sha256(data).hexdigest().upper()}
             for name, data in sorted(parts.items())]
    manifest = {
        "id": VSIX_ID, "version": read_version(), "type": "Vsix", "vsixId": VSIX_ID,
        "extensionDir": EXTENSION_DIR, "files": files,
        "installSizes": {"targetDrive": sum(len(data) for data in parts.values())},
        "dependencies": {COMPONENT_ID: COMPONENT_RANGE},
    }
    return json.dumps(manifest, indent=2)


def build_catalog_json(version: str, size: int) -> str:
    """Write catalog.json. Visual Studio requires the prerequisite component to be listed here.

    Args:
        version: Extension version.
        size: Total size in bytes of the packaged files.
    """
    catalog = {
        "manifestVersion": "1.1",
        "info": {"id": f"{VSIX_ID},version={version}", "manifestType": "Extension"},
        "packages": [
            {"id": VSIX_ID, "version": version, "type": "Vsix",
             "payloads": [{"fileName": f"{VSIX_ID}.vsix", "size": size}],
             "vsixId": VSIX_ID, "extensionDir": EXTENSION_DIR,
             "installSizes": {"targetDrive": size},
             "dependencies": {COMPONENT_ID: COMPONENT_RANGE}},
            {"id": COMPONENT_ID, "version": "17.0", "type": "Component",
             "localizedResources": [{"language": "en-US", "title": "Visual Studio core editor",
                                     "description": "The Visual Studio core shell and editor."}]},
        ],
    }
    return json.dumps(catalog, indent=2)


def build_vsix(output: Path = OUTPUT) -> Path:
    """Assemble the .vsix. Entries are sorted with a fixed timestamp so builds are identical.

    Args:
        output: Where to write the .vsix.

    Returns:
        The path written.
    """
    version = read_version()
    parts = {
        "extension.vsixmanifest": build_manifest(version).encode("utf-8"),
        PKGDEF_NAME: build_pkgdef(build_categories(load_palette())).encode("utf-8-sig"),
        "License.txt": (PORT_DIR / "LICENSE.txt").read_bytes(),
        "images/icon.png": (PORT_DIR / "images/icon.png").read_bytes(),
        "images/preview.png": (PORT_DIR / "images/preview.png").read_bytes(),
    }
    parts["manifest.json"] = build_manifest_json(parts).encode("utf-8")
    parts["catalog.json"] = build_catalog_json(version, sum(len(d) for d in parts.values())).encode("utf-8")
    parts["[Content_Types].xml"] = build_content_types().encode("utf-8")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in sorted(parts):
            info = zipfile.ZipInfo(name, ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 0  # same value on every OS, so builds match byte for byte
            info.external_attr = 0o644 << 16
            archive.writestr(info, parts[name])
    return output


def main() -> None:
    """Build the extension and report where it was written."""
    print("wrote", build_vsix().relative_to(ROOT))


if __name__ == "__main__":
    main()
