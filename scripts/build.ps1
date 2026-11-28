param([string]$Python = 'python')
$ErrorActionPreference = 'Stop'
$patcherRoot = Split-Path -Parent $PSScriptRoot
Push-Location -LiteralPath $patcherRoot
try {
    & $Python -m PyInstaller --noconfirm --clean patcher.spec
    if ($LASTEXITCODE -ne 0) { throw 'EXE build failed.' }
} finally {
    Pop-Location
}
