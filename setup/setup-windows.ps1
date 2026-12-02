$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host 'Installing uv with the official astral.sh installer...'
    irm https://astral.sh/uv/install.ps1 | iex
    $env:Path = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:Path"
}
uv python install 3.12
uv tool install --python 3.12 basic-memory
if ($LASTEXITCODE -ne 0) { uv tool upgrade basic-memory }
uvx basic-memory project add vilnius-quest (Join-Path $root 'memory')
if ($LASTEXITCODE -ne 0) { throw 'Could not register Basic Memory project.' }
Push-Location $root
try { uv run --no-project --python 3.12 python setup/configure_clients.py }
finally { Pop-Location }
Write-Host 'Done. Run: .\setup\run-windows.ps1'
Write-Host 'Then open http://127.0.0.1:8765'
