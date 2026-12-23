"""Encode and decode Visual Studio theme color blobs.

A Visual Studio theme `.pkgdef` stores each color category as a
`"Data"=hex:...` value. The binary layout, observed in the Theme.Dark.pkgdef
files shipped with Visual Studio 2022 and 2026, is little-endian:

    int32  total blob length, including this field
    int32  format version (11)
    int32  category count (always 1 in practice)
    16 B   category GUID, in .NET Guid.ToByteArray order
    int32  color count
    per color:
        int32  name length, then the ASCII name
        background: flag byte (1 present, 0 absent), then R G B A when present
        (alpha is kept: "#rrggbbaa" when not ff)
        foreground: flag byte, then R G B A when present

Only single-category blobs are supported, which is what Visual Studio ships.
"""
import re
import struct
import uuid

FORMAT_VERSION = 11


def _encode_color(hex_color) -> bytes:
    """Encode one optional "#rrggbb" or "#rrggbbaa" color as a flag byte plus RGBA."""
    if hex_color is None:
        return b"\x00"
    if not re.fullmatch(r"#[0-9a-fA-F]{6}([0-9a-fA-F]{2})?", hex_color):
        raise ValueError(f"expected #rrggbb or #rrggbbaa, got {hex_color!r}")
    value = hex_color[1:]
    if len(value) == 6:
        value += "ff"
    return b"\x01" + bytes.fromhex(value)


def encode_category(category_guid: str, colors: dict) -> bytes:
    """Build the binary blob for one color category.

    Args:
        category_guid: Category GUID as "{xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}".
        colors: Mapping of color name to (background_hex, foreground_hex);
            either side may be None.

    Returns:
        The blob, ready for to_pkgdef_hex().
    """
    body = struct.pack("<ii", FORMAT_VERSION, 1)
    body += uuid.UUID(category_guid).bytes_le
    body += struct.pack("<i", len(colors))
    for name, (background, foreground) in colors.items():
        encoded_name = name.encode("ascii")
        body += struct.pack("<i", len(encoded_name)) + encoded_name
        body += _encode_color(background) + _encode_color(foreground)
    return struct.pack("<i", len(body) + 4) + body


def _decode_color(blob: bytes, offset: int):
    """Read one optional color at `offset`; return (hex_or_None, new_offset)."""
    if blob[offset] == 0:
        return None, offset + 1
    red, green, blue, alpha = blob[offset + 1:offset + 5]
    suffix = "" if alpha == 0xFF else f"{alpha:02x}"
    return f"#{red:02x}{green:02x}{blue:02x}{suffix}", offset + 5


def decode_category(blob: bytes):
    """Inverse of encode_category: return (category_guid, colors)."""
    total, version, count = struct.unpack_from("<iii", blob, 0)
    if total != len(blob) or version != FORMAT_VERSION or count != 1:
        raise ValueError("unsupported theme data blob")
    guid = "{" + str(uuid.UUID(bytes_le=bytes(blob[12:28]))) + "}"
    (color_count,) = struct.unpack_from("<i", blob, 28)
    offset = 32
    colors = {}
    for _ in range(color_count):
        (length,) = struct.unpack_from("<i", blob, offset)
        offset += 4
        name = blob[offset:offset + length].decode("ascii")
        offset += length
        background, offset = _decode_color(blob, offset)
        foreground, offset = _decode_color(blob, offset)
        colors[name] = (background, foreground)
    return guid, colors


def to_pkgdef_hex(blob: bytes) -> str:
    """Format a blob as the `hex:aa,bb,...` value used in .pkgdef files."""
    return "hex:" + ",".join(f"{byte:02x}" for byte in blob)
