$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Build = Join-Path $Root "build"
New-Item -ItemType Directory -Force -Path $Build | Out-Null

$files = Get-ChildItem -Path $Root -Recurse -Filter *.v | Where-Object { $_.FullName -notlike "*\build\*" }

foreach ($file in $files) {
    $out = Join-Path $Build ($file.BaseName + ".out")
    iverilog -g2012 -o $out $file.FullName
    Write-Host "OK $($file.Name)"
}

Write-Host "Derlenen Verilog dosyasi: $($files.Count)"
