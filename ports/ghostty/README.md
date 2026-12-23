# Dark Orion for Ghostty

The Dark Orion color theme for the [Ghostty](https://ghostty.org) terminal: dark background, 16 ANSI colors, cursor and selection.

## Install

1. Download [`DarkOrion`](DarkOrion) (the file has no extension).
2. Put it in Ghostty's themes folder:

   ```bash
   mkdir -p ~/.config/ghostty/themes
   cp DarkOrion ~/.config/ghostty/themes/
   ```

3. Select it in your Ghostty config (`~/.config/ghostty/config`):

   ```
   theme = DarkOrion
   ```

4. Reload the config (**Ghostty → Reload Configuration**) or restart Ghostty.

To preview themes without editing the config, run `ghostty +list-themes`.

## Regenerate

The file is generated from [`palette/palette.json`](../../palette/palette.json):

```bash
python3 scripts/generate_ghostty_theme.py
```

Do not edit `DarkOrion` by hand.
