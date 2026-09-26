# scripts/bgtest.ps1 -- usage: ./scripts/bgtest.ps1 <label> <pytest args...>
# Plain (non-advanced) script on purpose: with [Parameter()] attributes PowerShell claims -p
# as its own -PipelineVariable/-ProgressAction and refuses to pass it to pytest.
param([string]$Label)
if (-not $Label) { Write-Error "usage: ./scripts/bgtest.ps1 <label> <pytest args...>"; exit 2 }
$Scratch = if ($env:HAYES_SCRATCH) { $env:HAYES_SCRATCH } else { 'C:/temp/standars/.hayes-scratch' }
# PowerShell does not expand globs and pytest does not expand them on Windows; do it here.
$pytestArgs = foreach ($a in $args) {
    if ($a -match '[*?]') { (Resolve-Path $a -ErrorAction Stop).Path -replace '\\', '/' } else { $a }
}
$busy = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'pytest' }
if ($busy) { Write-Error "REFUSED: a pytest is already running (pid $($busy.ProcessId -join ',')). One pytest at a time."; exit 2 }
New-Item -ItemType Directory -Force $Scratch | Out-Null
$log = "$Scratch/$Label.log"
$p = Start-Process -NoNewWindow -PassThru -FilePath ./.venv/Scripts/python.exe `
     -ArgumentList (@('-m','pytest','-q') + $pytestArgs) -RedirectStandardOutput $log -RedirectStandardError "$Scratch/$Label.err"
$p.WaitForExit()
$summary = Get-Content $log | Select-String -Pattern '\d+ (passed|failed|error)' | Select-Object -Last 1
Write-Output "pytest exit=$($p.ExitCode)  summary: $summary"
Write-Output "full log: $log"