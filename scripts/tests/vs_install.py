"""Locate an installed Visual Studio for the tests that compare against Microsoft's own theme files."""
from pathlib import Path

_ROOTS = [Path(r"C:\Program Files\Microsoft Visual Studio"), Path(r"C:\Program Files (x86)\Microsoft Visual Studio")]


def find_ide_dir():
    """Return the newest installed Visual Studio `Common7/IDE` folder (any edition), or None."""
    candidates = []
    for root in _ROOTS:
        if root.exists():
            candidates += [p for p in root.glob("*/*/Common7/IDE") if (p / "CommonExtensions/Platform").exists()]
    return max(candidates, key=lambda p: (p.parts[-4], p.parts[-3]), default=None)
