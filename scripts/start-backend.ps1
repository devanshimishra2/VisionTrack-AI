$root = Split-Path -Parent $PSScriptRoot
$apiDir = Join-Path $root 'services/api'
$pythonExe = Join-Path $root '.venv/Scripts/python.exe'

Start-Process powershell -WorkingDirectory $apiDir -ArgumentList @(
    '-NoExit',
    '-Command',
    "& '$pythonExe' -m uvicorn app.main:app --host 0.0.0.0 --port 8000"
)
