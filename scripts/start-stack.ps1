$root = Split-Path -Parent $PSScriptRoot
& "$PSScriptRoot\compose.ps1" -f "$root\docker-compose.yml" up --build
