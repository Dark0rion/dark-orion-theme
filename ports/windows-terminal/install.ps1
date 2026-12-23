<#
.SYNOPSIS
    Installs or removes the Dark Orion color scheme for Windows Terminal.

.DESCRIPTION
    Copies DarkOrion.json to the Windows Terminal fragments folder, which makes
    "Dark Orion" appear under Settings > Color schemes. It does not edit
    settings.json. When DarkOrion.json is not next to this script (for example
    when the script is run from the web), it is downloaded from the repository.

.PARAMETER Uninstall
    Removes the Dark Orion fragment folder instead of installing it.

.EXAMPLE
    .\install.ps1

.EXAMPLE
    .\install.ps1 -Uninstall
#>
[CmdletBinding()]
param(
    [switch]$Uninstall
)

$ErrorActionPreference = 'Stop'

$fragmentDir = Join-Path $env:LOCALAPPDATA 'Microsoft\Windows Terminal\Fragments\DarkOrion'
$target = Join-Path $fragmentDir 'DarkOrion.json'
$sourceUrl = 'https://raw.githubusercontent.com/Dark0rion/dark-orion-theme/main/ports/windows-terminal/DarkOrion.json'

if ($Uninstall) {
    if (Test-Path -LiteralPath $fragmentDir) {
        Remove-Item -LiteralPath $fragmentDir -Recurse -Force
        Write-Host 'Dark Orion removed. Restart Windows Terminal.'
    } else {
        Write-Host 'Dark Orion is not installed. Nothing to remove.'
    }
    return
}

# Get the file into a temporary location and validate it first, so a failed
# download never leaves a broken or empty installation behind.
$temp = Join-Path ([IO.Path]::GetTempPath()) ('DarkOrion-' + [guid]::NewGuid().ToString('N') + '.json')
try {
    $localFile = if ($PSScriptRoot) { Join-Path $PSScriptRoot 'DarkOrion.json' } else { $null }
    if ($localFile -and (Test-Path -LiteralPath $localFile)) {
        Copy-Item -LiteralPath $localFile -Destination $temp -Force
    } else {
        Write-Host "Downloading $sourceUrl"
        Invoke-WebRequest -UseBasicParsing -Uri $sourceUrl -OutFile $temp
    }

    try {
        $fragment = Get-Content -LiteralPath $temp -Raw | ConvertFrom-Json
        if ($fragment.schemes[0].name -ne 'Dark Orion') { throw 'unexpected scheme name' }
    } catch {
        throw "The file is not a valid Dark Orion color scheme: $_"
    }

    New-Item -ItemType Directory -Path $fragmentDir -Force | Out-Null
    Copy-Item -LiteralPath $temp -Destination $target -Force
} finally {
    Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue
}

Write-Host "Installed: $target"
Write-Host ''
Write-Host 'Next steps:'
Write-Host '  1. Close Windows Terminal completely and open it again.'
Write-Host '  2. Settings > Profiles > Defaults > Appearance > Color scheme > Dark Orion.'
