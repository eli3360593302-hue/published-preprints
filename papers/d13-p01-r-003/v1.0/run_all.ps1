$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
foreach($width in @(4,8)){
    foreach($phase in 1..($width-2)){
        & "$PSScriptRoot\upcount.exe" $width $phase 15000000 0
        if($LASTEXITCODE -ne 0){throw "enum failed for $width $phase"}
    }
}
Write-Output 'ALL PHASE COMMANDS FINISHED'
