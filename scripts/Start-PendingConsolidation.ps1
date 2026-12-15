[CmdletBinding()]
param(
    [string]$PendingFile = 'E:\gestor\docs\solicitudes\pendientes.md',
    [string]$Workspace = 'E:\gestor'
)

Add-Type -AssemblyName System.Windows.Forms

if (-not (Test-Path -LiteralPath $PendingFile -PathType Leaf)) {
    exit 0
}

$items = Get-Content -LiteralPath $PendingFile | Where-Object {
    $_ -match '^\s*[^|]+\s*\|\s*[^|]+\s*\|\s*[^|]+\s*\|\s*.+$'
}

if ($items.Count -eq 0) {
    exit 0
}

$answer = [System.Windows.Forms.MessageBox]::Show(
    "Tienes $($items.Count) solicitudes pendientes.`r`n`r`nEs hora de consolidarlas. ¿Deseas abrir Kiro para revisarlas?",
    'Consolidación de pendientes',
    [System.Windows.Forms.MessageBoxButtons]::YesNo,
    [System.Windows.Forms.MessageBoxIcon]::Information
)

if ($answer -ne [System.Windows.Forms.DialogResult]::Yes) {
    exit 0
}

$kiro = Get-Command kiro -ErrorAction SilentlyContinue
if ($null -eq $kiro) {
    [System.Windows.Forms.MessageBox]::Show(
        'No encontré el comando de Kiro. Abre Kiro manualmente y selecciona la carpeta E:\gestor.',
        'Consolidación de pendientes',
        [System.Windows.Forms.MessageBoxButtons]::OK,
        [System.Windows.Forms.MessageBoxIcon]::Warning
    ) | Out-Null
    exit 0
}

Start-Process -FilePath $kiro.Source -ArgumentList '.' -WorkingDirectory $Workspace
