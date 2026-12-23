# Dark Orion for Windows Terminal

The Dark Orion color scheme for [Windows Terminal](https://aka.ms/terminal): dark background, 16 ANSI colors, cursor and selection.

> **Made for [Windows Terminal installed from the Microsoft Store](https://apps.microsoft.com/detail/9N0DX20HK701)** (publisher: Microsoft Corporation). The color scheme does not change the window, tabs or title bar, and it does not apply to the classic Windows console (`cmd.exe` or PowerShell opened in the old console window).

## Install

Pick one of three ways. All of them end the same way: **Dark Orion** appears in **Settings → Color schemes**, and you select it in your profile.

### Option 1: install script (automatic)

The script copies the color scheme to the right folder for you. It does not edit `settings.json`.

From the repository folder `ports/windows-terminal`:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

Or without downloading anything, straight from GitHub:

```powershell
irm https://raw.githubusercontent.com/Dark0rion/dark-orion-theme/main/ports/windows-terminal/install.ps1 | iex
```

Read [`install.ps1`](install.ps1) first if you want to know what it does: it only writes one file inside `%LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments\DarkOrion\`.

To remove it:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 -Uninstall
```

### Option 2: copy the file yourself (manual)

1. Download [`DarkOrion.json`](DarkOrion.json).
2. Copy it to this folder, creating the folders if they do not exist:

   ```
   %LOCALAPPDATA%\Microsoft\Windows Terminal\Fragments\DarkOrion\DarkOrion.json
   ```

   Tip: paste `%LOCALAPPDATA%\Microsoft\Windows Terminal` in the File Explorer address bar to get there.
3. To remove it, delete the `DarkOrion` folder.

### Option 3: paste into settings.json (manual)

1. Open **Settings → Open JSON file**. For the Store version the file is `%LOCALAPPDATA%\Packages\Microsoft.WindowsTerminal_8wekyb3d8bbwe\LocalState\settings.json`.
2. Copy the object inside `"schemes"` from [`DarkOrion.json`](DarkOrion.json) into the `"schemes"` list of your `settings.json`.
3. Set it in a profile (or in `profiles.defaults`):

   ```json
   "colorScheme": "Dark Orion"
   ```

### Select the scheme

After options 1 or 2, close Windows Terminal completely and open it again. The file is listed under **Settings → Extensions**. Then go to **Settings → Profiles → Defaults** (or a single profile) **→ Appearance → Color scheme → Dark Orion**.

## Regenerate

The file is generated from [`palette/palette.json`](../../palette/palette.json):

```bash
python3 scripts/generate_windows_terminal_theme.py
```

Do not edit `DarkOrion.json` by hand.
