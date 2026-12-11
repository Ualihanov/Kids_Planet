param([ValidateRange(1, 65535)][int]$Port = 8767)

$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$kidsPython = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
$kidsBundle = Join-Path $PSScriptRoot '.deps'
if (Test-Path -LiteralPath $kidsPython) {
    & $kidsPython -m uvicorn app.main:app --host 127.0.0.1 --port $Port
    exit $LASTEXITCODE
}
$kidsNode = Get-Command node -ErrorAction SilentlyContinue
if ($kidsNode -and (Test-Path -LiteralPath $kidsBundle)) {
    $kidsPython = Join-Path $kidsNode.Source '../../../python/python.exe'
    if (Test-Path -LiteralPath $kidsPython) {
        $env:PYTHONPATH = $kidsBundle
        & $kidsPython -m uvicorn app.main:app --host 127.0.0.1 --port $Port
        exit $LASTEXITCODE
    }
}
throw 'Create .venv and install requirements.txt using the instructions in README.md.'
