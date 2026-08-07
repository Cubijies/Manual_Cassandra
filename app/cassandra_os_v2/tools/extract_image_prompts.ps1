param(
  [Parameter(Mandatory=$true)]
  [string]$InputDir,

  [Parameter(Mandatory=$true)]
  [string]$OutputJson
)

$items = @()
$files = Get-ChildItem $InputDir -Filter "*.md" -File -Recurse

foreach ($file in $files) {
    $content = Get-Content $file.FullName -Raw
    $baseName = [System.IO.Path]::GetFileNameWithoutExtension($file.Name)
    $safeBase = $baseName -replace '[^\w\.-]+', '-'
    $idx = 0

    # Bloques ```image-prompt ... ```
    $patternFence = '```(?:image-prompt|prompt-image|imagen|image)\s*([\s\S]*?)```'

    foreach ($m in [regex]::Matches($content, $patternFence)) {
        $idx++
        $prompt = $m.Groups[1].Value.Trim()

        $items += [PSCustomObject]@{
            id = "$safeBase-image-$('{0:D2}' -f $idx)"
            file = $file.FullName
            note = $file.Name
            type = "fenced"
            prompt = $prompt
            suggested_output = "assets/images/$safeBase-image-$('{0:D2}' -f $idx).png"
        }
    }

    # Callouts > [!image-prompt]
    $lines = $content -split "`r?`n"

    for ($i = 0; $i -lt $lines.Count; $i++) {
        if ($lines[$i] -match '^>\s*\[!(image-prompt|prompt-image|imagen|image)\]') {
            $idx++
            $promptLines = @()
            $j = $i + 1

            while ($j -lt $lines.Count -and $lines[$j].Trim().StartsWith(">")) {
                $promptLines += ($lines[$j] -replace '^>\s?', '')
                $j++
            }

            $prompt = ($promptLines -join "`n").Trim()

            if ($prompt) {
                $items += [PSCustomObject]@{
                    id = "$safeBase-image-$('{0:D2}' -f $idx)"
                    file = $file.FullName
                    note = $file.Name
                    type = "callout"
                    prompt = $prompt
                    suggested_output = "assets/images/$safeBase-image-$('{0:D2}' -f $idx).png"
                }
            }
        }
    }
}

$items | ConvertTo-Json -Depth 10 | Set-Content $OutputJson -Encoding UTF8

Write-Host "Prompts extraídos: $($items.Count)"
Write-Host "Salida: $OutputJson"