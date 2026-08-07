param(
  [Parameter(Mandatory=$true)]
  [string]$InputFile,

  [Parameter(Mandatory=$false)]
  [string]$OutputFile = ""
)

if (-not (Test-Path $InputFile)) {
  Write-Host "No existe InputFile: $InputFile" -ForegroundColor Red
  exit 1
}

if (-not $OutputFile) {
  $OutputFile = $InputFile
}

$content = Get-Content $InputFile -Raw

# Convierte:
# > ![[archivo.svg]]
# ![[archivo.svg]]
# a:
# ![archivo](assets/diagrams/archivo.svg)
$pattern = '(?m)^\s*>?\s*!\[\[([^\]]+\.(?:svg|png|jpg|jpeg|webp))\]\]\s*$'

$newContent = [regex]::Replace($content, $pattern, {
    param($m)

    $file = $m.Groups[1].Value.Trim()

    $alt = $file `
      -replace '\.(svg|png|jpg|jpeg|webp)$', '' `
      -replace '[_\-]+', ' '

    return "![${alt}](assets/diagrams/${file})"
})

Set-Content $OutputFile $newContent -Encoding UTF8

Write-Host "Procesado: $InputFile"
Write-Host "Salida: $OutputFile"