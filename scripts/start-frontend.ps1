$root = Split-Path -Parent $PSScriptRoot
$webDir = Join-Path $root 'apps/web'

Start-Process powershell -WorkingDirectory $webDir -ArgumentList @(
    '-NoExit',
    '-Command',
    'npm run dev'
)
