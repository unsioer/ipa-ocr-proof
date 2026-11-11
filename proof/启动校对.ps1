$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
$pythonExe = 'D:\Users\unsio\miniconda3\python.exe'
Push-Location -LiteralPath $projectRoot
try {
    & $pythonExe -X utf8 (Join-Path $projectRoot 'scripts\build_proof_corpus.py')
    if ($LASTEXITCODE -ne 0) { throw '最新人工 CSV 导入失败，校对服务器未启动。' }
    & $pythonExe -X utf8 (Join-Path $projectRoot 'scripts\serve_proof.py') --open-browser
} finally {
    Pop-Location
}
