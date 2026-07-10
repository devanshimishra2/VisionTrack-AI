param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$Arguments
)

function Resolve-DockerExe {
    $dockerCommand = Get-Command docker -ErrorAction SilentlyContinue
    if ($dockerCommand) {
        return $dockerCommand.Source
    }

    $candidate = Get-ChildItem "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Docker.DockerCLI_*" -Recurse -Filter docker.exe -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty FullName
    if ($candidate) {
        return $candidate
    }

    throw 'Docker CLI not found. Reopen PowerShell after the winget install or install Docker CLI manually.'
}

$dockerExe = Resolve-DockerExe
& $dockerExe @Arguments
