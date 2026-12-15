[CmdletBinding()]
param(
    [string]$PendingFile = 'E:\gestor\docs\solicitudes\pendientes.md',
    [int]$MaxItems = 6
)

Add-Type -AssemblyName System.Windows.Forms

if (-not (Test-Path -LiteralPath $PendingFile -PathType Leaf)) {
    [System.Windows.Forms.MessageBox]::Show(
        "No se encontró la lista de pendientes en:`r`n$PendingFile",
        'Solicitudes pendientes',
        [System.Windows.Forms.MessageBoxButtons]::OK,
        [System.Windows.Forms.MessageBoxIcon]::Warning
    ) | Out-Null
    exit 0
}

$items = Get-Content -LiteralPath $PendingFile | Where-Object {
    $line = $_.Trim()
    $line -and -not $line.StartsWith('#') -and -not $line.StartsWith('Una línea por solicitud')
}

if ($items.Count -eq 0) {
    $message = 'No hay solicitudes pendientes.'
}
else {
    $summary = foreach ($item in ($items | Select-Object -First $MaxItems)) {
        $parts = $item -split '\s*\|\s*', 4
        if ($parts.Count -ge 4) {
            "$($parts[0]) [$($parts[1])]`r`n$($parts[3])"
        }
        else {
            $item
        }
    }

    $message = "Solicitudes pendientes: $($items.Count)`r`n`r`n" + ($summary -join "`r`n`r`n")
    if ($items.Count -gt $MaxItems) {
        $message += "`r`n`r`n… y $($items.Count - $MaxItems) más."
    }
}

[System.Windows.Forms.MessageBox]::Show(
    $message,
    'Solicitudes pendientes',
    [System.Windows.Forms.MessageBoxButtons]::OK,
    [System.Windows.Forms.MessageBoxIcon]::Information
) | Out-Null
