$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Push-Location $root
try {
    uv run --no-project --python 3.12 python -m app.server @args
} finally {
    Pop-Location
}
