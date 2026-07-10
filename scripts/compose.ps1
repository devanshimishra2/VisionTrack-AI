param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$Arguments
)

function Resolve-ComposeExe {
    $composeCommand = Get-Command docker-compose -ErrorAction SilentlyContinue
    if ($composeCommand) {
        return $composeCommand.Source
    }

    $candidate = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Docker.DockerCompose_*" -Recurse -Filter docker-compose.exe -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty FullName
    if ($candidate) {
        return $candidate
    }

    throw 'Docker Compose not found. Reopen PowerShell after the winget install or install Docker Compose manually.'
}

$composeExe = Resolve-ComposeExe
& $composeExe @Arguments
