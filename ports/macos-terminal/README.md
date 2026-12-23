# Dark Orion for macOS Terminal

The Dark Orion color profile for the built-in macOS Terminal app: background, text, cursor, selection and the 16 ANSI colors.

## Install

1. Download [`DarkOrion.terminal`](DarkOrion.terminal) (use the download button on the file page, or clone the repository).
2. Double-click the file. Terminal opens a new window using the profile and adds it to your profiles.
3. To make it the default, open **Terminal → Settings → Profiles**, select **DarkOrion** and click **Default** at the bottom of the list.

If double-clicking does nothing, open **Terminal → Settings → Profiles**, click the **…** button under the list and choose **Import…**.

## What it sets

Colors only: background, text, bold text, cursor, selection and the ANSI palette. It does not change your font, size or window size, so the profile uses Terminal's defaults for those. Set your font in **Settings → Profiles → Text**.

## Regenerate

The file is generated from [`palette/palette.json`](../../palette/palette.json):

```bash
python3 scripts/generate_macos_terminal_theme.py
```

Do not edit `DarkOrion.terminal` by hand.
