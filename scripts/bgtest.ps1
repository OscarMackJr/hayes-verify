# scripts/bgtest.ps1 -- usage: ./scripts/bgtest.ps1 <label> <pytest args...>
param([string]$Label)
if (-not $Label) { Write-Error "usage: ./scripts/bgtest.ps1 <label> <pytest args...>"; exit 2 }
$pytestArgs = foreach ($a in $args) {
    if ($a -match '[*?]') { (Resolve-Path $a -ErrorAction Stop).Path -replace '\\', '/' } else { $a }
}$busy = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'pytest' }
if ($busy) { Write-Error "REFUSED: a pytest is already running (pid $($busy.ProcessId -join ',')). One pytest at a time."; exit 2 }
New-Item -ItemType Directory -Force .scratch | Out-Null
$log = ".scratch/$Label.log"
$p = Start-Process -NoNewWindow -PassThru -FilePath ./.venv/Scripts/python.exe `
     -ArgumentList (@('-m','pytest','-q') + $pytestArgs) -RedirectStandardOutput $log -RedirectStandardError ".scratch/$Label.err"
$p.WaitForExit()
$summary = Get-Content $log | Select-String -Pattern '\d+ (passed|failed|error)' | Select-Object -Last 1
Write-Output "pytest exit=$($p.ExitCode)  summary: $summary"
Write-Output "full log: $log"