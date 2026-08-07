param(
  [Parameter(Mandatory=$true)]
  [string]$InputDir,

  [Parameter(Mandatory=$true)]
  [string]$OutputDir,

  [string]$AssetsDir = "assets/diagrams"
)

New-Item -ItemType Directory -Force -Path $OutputDir | Out-Null
New-Item -ItemType Directory -Force -Path (Join-Path $OutputDir $AssetsDir) | Out-Null

$files = Get-ChildItem $InputDir -Filter "*.md" -File

foreach ($file in $files) {
    Write-Host "Procesando $($file.Name)"

    $content = Get-Content $file.FullName -Raw
    $baseName = [System.IO.Path]::GetFileNameWithoutExtension($file.Name)
    $safeBase = $baseName -replace '[^\w\.-]+', '-'

    $diagramIndex = 0

    $pattern = '```(?:mermaid|mmd)\s*([\s\S]*?)```'

    $newContent = [regex]::Replace($content, $pattern, {
        param($match)

        $script:diagramIndex++
        $mmd = $match.Groups[1].Value.Trim()

        if (-not $mmd) {
            return $match.Value
        }

        $name = "$safeBase-diagram-$('{0:D2}' -f $script:diagramIndex)"
        $mmdPath = Join-Path $OutputDir "$AssetsDir/$name.mmd"
        $svgPath = Join-Path $OutputDir "$AssetsDir/$name.svg"

        Set-Content -Path $mmdPath -Value $mmd -Encoding UTF8

        Write-Host "  Mermaid -> $name.svg"

        try {
            & mmdc -i $mmdPath -o $svgPath -b transparent
        } catch {
            Write-Host "  ERROR Mermaid en $name" -ForegroundColor Red
            return @"
```mermaid
$mmd
"@
}

text

    $relativeSvg = "$AssetsDir/$name.svg" -replace '\\', '/'

    return "![Diagrama Mermaid]($relativeSvg)"
})

$outPath = Join-Path $OutputDir $file.Name
Set-Content -Path $outPath -Value $newContent -Encoding UTF8
}

Write-Host "Conversión completada."