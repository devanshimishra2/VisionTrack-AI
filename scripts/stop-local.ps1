Get-Process -Name 'node','python' -ErrorAction SilentlyContinue | Stop-Process -Force
