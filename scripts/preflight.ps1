<#
.SYNOPSIS
  Hayes Verify -- Step 0 session pre-flight.

.DESCRIPTION
  Verifies refs, running processes, tree baselines, the approved profile, and the
  fast test suites, one pytest at a time, and writes every measured figure to
  .scratch/preregistered-<date>.md. Exits 1 on the first group with a failure.

  Save as scripts/preflight.ps1 and run from the repository root:

      ./scripts/preflight.ps1            # fast checks (~5 min)
      ./scripts/preflight.ps1 -RunGlob   # also runs the DEMO-1A glob in the background (8-30 min)
      ./scripts/preflight.ps1 -SkipTests # refs, processes and baselines only

  It never modifies the repository, never runs a banned git verb, and never
  starts a pytest while another python process is running.
#>
[CmdletBinding()]
param(
    [switch]$RunGlob,
    [switch]$SkipTests
)

$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest

# ---------------------------------------------------------------------------
# Expected values. Re-measure these against the handoff whenever it changes.
# ---------------------------------------------------------------------------
$Expected = @{
    RepoRoot        = 'C:/temp/standars/hayes-verify'
    EmsRoot         = 'C:/temp/standars/ems'
    MainRef         = 'c10105fd7f86c09882089fe1b98e28a910d6f544'
    HeadBranch      = 'refs/heads/planning/aa4-d8-milestone'
    EmsPin          = '62a8955dc28d9458cd1167fad314926e057c31fc'
    HayesPorcelain  = 265
    EmsPorcelain    = 116
    ProfilePath     = 'docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json'
    ProfileSha256   = '347364b827a0f602e21da5c73691f7904d27c5ff82416c8fcc8e655f7a679d74'
    ProfileBytes    = 8107
    ModuleCount     = 15
    Demo1aGlob      = 1286
}

$Python  = './.venv/Scripts/python.exe'
$Results = New-Object System.Collections.Generic.List[object]
$Failed  = $false

function Add-Result {
    param([string]$Group, [string]$Check, [string]$Command, $Expected, $Actual, [bool]$Pass)
    $Results.Add([pscustomobject]@{
        Group = $Group; Check = $Check; Command = $Command
        Expected = "$Expected"; Actual = "$Actual"; Status = $(if ($Pass) { 'PASS' } else { 'FAIL' })
    })
    if (-not $Pass) { $script:Failed = $true }
    $colour = if ($Pass) { 'Green' } else { 'Red' }
    Write-Host ("  [{0}] {1}: expected {2}, got {3}" -f $(if ($Pass) { 'ok ' } else { 'FAIL' }), $Check, $Expected, $Actual) -ForegroundColor $colour
}

function Stop-IfFailed {
    param([string]$Group)
    if ($script:Failed) {
        Write-Host "`nSTOP: a check in '$Group' failed. Do not fix it. Report it to the developer." -ForegroundColor Red
        Write-Report
        exit 1
    }
}

function Get-PythonProcessCount {
    (Get-Process -Name python, python3, pytest -ErrorAction SilentlyContinue | Measure-Object).Count
}

function Invoke-Pytest {
    # Runs ONE pytest in the foreground and returns pytest's own summary line.
    param([string[]]$PytestArgs)
    if ((Get-PythonProcessCount) -gt 0) {
        throw "Refusing to start pytest: a python process is already running. One pytest at a time."
    }
    $out = & $Python -m pytest -q @PytestArgs 2>&1 | Out-String
    $summary = ($out -split "`r?`n" | Where-Object { $_ -match '\d+ (passed|failed|error)' } | Select-Object -Last 1)
    if (-not $summary) { $summary = '(no summary line found)' }
    return $summary.Trim()
}

function Get-Count {
    param([string]$Summary, [string]$Word)
    if ($Summary -match "(\d+) $Word") { [int]$Matches[1] } else { 0 }
}

function Write-Report {
    $date = Get-Date -Format 'yyyy-MM-dd'
    $dir  = '.scratch'
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
    $path = Join-Path $dir "preregistered-$date.md"
    $lines = @(
        "# Pre-registered figures -- $(Get-Date -Format 'yyyy-MM-dd HH:mm')",
        "",
        "Measured by: preflight.ps1, run by the developer/junior before any agent dispatch.",
        "HEAD at measurement: $(git rev-parse HEAD)",
        "",
        "| Group | Check | Command | Expected | Measured | Status |",
        "| --- | --- | --- | --- | --- | --- |"
    )
    foreach ($r in $Results) {
        $cmd = $r.Command -replace '\|', '\|'
        $lines += "| $($r.Group) | $($r.Check) | ``$cmd`` | $($r.Expected) | $($r.Actual) | $($r.Status) |"
    }
    $lines -join "`n" | Set-Content -Path $path -Encoding UTF8
    Write-Host "`nFigures written to $path" -ForegroundColor Cyan
    if (-not (Select-String -Path .gitignore -Pattern '^\.scratch/?$' -Quiet -ErrorAction SilentlyContinue)) {
        Write-Host "WARNING: .scratch/ is not in .gitignore. Ask the developer to add it; an untracked scratch dir raises the porcelain count." -ForegroundColor Yellow
    }
}

# ---------------------------------------------------------------------------
# 0.0  Location and interpreter
# ---------------------------------------------------------------------------
Write-Host "`n== 0.0 Location and interpreter ==" -ForegroundColor Cyan
$here = (Get-Location).Path -replace '\\', '/'
Add-Result '0.0' 'repository root' 'Get-Location' $Expected.RepoRoot $here ($here -ieq $Expected.RepoRoot)
Add-Result '0.0' 'bound interpreter exists' "Test-Path $Python" 'True' (Test-Path $Python) (Test-Path $Python)
Stop-IfFailed '0.0'

# ---------------------------------------------------------------------------
# 0.1  Refs
# ---------------------------------------------------------------------------
Write-Host "`n== 0.1 Refs ==" -ForegroundColor Cyan
$mainRef = (git rev-parse refs/heads/main).Trim()
$headSym = (git symbolic-ref HEAD).Trim()
$headSha = (git rev-parse HEAD).Trim()
Add-Result '0.1' 'refs/heads/main' 'git rev-parse refs/heads/main' $Expected.MainRef $mainRef ($mainRef -eq $Expected.MainRef)
Add-Result '0.1' 'HEAD branch'     'git symbolic-ref HEAD'         $Expected.HeadBranch $headSym ($headSym -eq $Expected.HeadBranch)
Add-Result '0.1' 'HEAD sha (record only)' 'git rev-parse HEAD' 'n/a' $headSha $true
Stop-IfFailed '0.1'

# ---------------------------------------------------------------------------
# 0.2  Processes
# ---------------------------------------------------------------------------
Write-Host "`n== 0.2 Processes ==" -ForegroundColor Cyan
$procs = Get-PythonProcessCount
Add-Result '0.2' 'python processes' 'Get-Process python*' 0 $procs ($procs -eq 0)
Stop-IfFailed '0.2'

# ---------------------------------------------------------------------------
# 0.3  Tree baselines
# ---------------------------------------------------------------------------
Write-Host "`n== 0.3 Tree baselines ==" -ForegroundColor Cyan
$hayesPorc = (git status --porcelain | Measure-Object -Line).Lines
$emsPorc   = (git -C $Expected.EmsRoot status --porcelain | Measure-Object -Line).Lines
$emsHead   = (git -C $Expected.EmsRoot rev-parse HEAD).Trim()
Add-Result '0.3' 'hayes porcelain lines' 'git status --porcelain | Measure-Object -Line' $Expected.HayesPorcelain $hayesPorc ($hayesPorc -eq $Expected.HayesPorcelain)
Add-Result '0.3' 'ems porcelain lines'   "git -C $($Expected.EmsRoot) status --porcelain | Measure-Object -Line" $Expected.EmsPorcelain $emsPorc ($emsPorc -eq $Expected.EmsPorcelain)
Add-Result '0.3' 'ems pin'               "git -C $($Expected.EmsRoot) rev-parse HEAD" $Expected.EmsPin $emsHead ($emsHead -eq $Expected.EmsPin)
Stop-IfFailed '0.3'

# ---------------------------------------------------------------------------
# 0.4  Approved profile and module count
# ---------------------------------------------------------------------------
Write-Host "`n== 0.4 Approved profile and module count ==" -ForegroundColor Cyan
$profHash  = (Get-FileHash $Expected.ProfilePath -Algorithm SHA256).Hash.ToLower()
$profBytes = (Get-Item $Expected.ProfilePath).Length
$modCount  = (Get-ChildItem src/hayes_verify/demo1a_*.py).Count
Add-Result '0.4' 'profile sha256' "Get-FileHash $($Expected.ProfilePath)" $Expected.ProfileSha256 $profHash ($profHash -eq $Expected.ProfileSha256)
Add-Result '0.4' 'profile bytes'  "(Get-Item $($Expected.ProfilePath)).Length" $Expected.ProfileBytes $profBytes ($profBytes -eq $Expected.ProfileBytes)
Add-Result '0.4' 'shipped demo1a modules' '(Get-ChildItem src/hayes_verify/demo1a_*.py).Count' $Expected.ModuleCount $modCount ($modCount -eq $Expected.ModuleCount)
Stop-IfFailed '0.4'

# ---------------------------------------------------------------------------
# 0.5  Fast suites, one at a time, foreground
# ---------------------------------------------------------------------------
if (-not $SkipTests) {
    Write-Host "`n== 0.5 Fast suites (one pytest at a time) ==" -ForegroundColor Cyan

    $s = Invoke-Pytest @('tests/test_demo1a_phase24_governance.py', '-p', 'tests.aa4_suite_netblock')
    Add-Result '0.5' 'phase24 governance' 'pytest tests/test_demo1a_phase24_governance.py -p tests.aa4_suite_netblock' '14 passed, 0 failed' $s ((Get-Count $s 'passed') -eq 14 -and (Get-Count $s 'failed') -eq 0)

    $s = Invoke-Pytest @('tests/test_aa4_suite_credential_sweep.py', '-p', 'tests.aa4_suite_netblock')
    Add-Result '0.5' 'credential sweep' 'pytest tests/test_aa4_suite_credential_sweep.py -p tests.aa4_suite_netblock' '29 passed, 0 failed' $s ((Get-Count $s 'passed') -eq 29 -and (Get-Count $s 'failed') -eq 0)

    $s = Invoke-Pytest @('tests/test_demo1a_applicability_resolution.py', '-k', 'test_the_confirmed_pin_equals_the_developer_ruling_record', '-p', 'no:cacheprovider')
    Add-Result '0.5' 'pin equals ruling' 'pytest tests/test_demo1a_applicability_resolution.py -k test_the_confirmed_pin_equals_the_developer_ruling_record' '1 passed, 0 failed' $s ((Get-Count $s 'passed') -eq 1 -and (Get-Count $s 'failed') -eq 0)

    $s = Invoke-Pytest @('tests/test_lint_line_length_regression.py', '-p', 'no:cacheprovider')
    # Developer-ruled carried debt: expected red. The count is not the signal; read the arrivals list by hand.
    Add-Result '0.5' 'line-length gate (expected red)' 'pytest tests/test_lint_line_length_regression.py' '1 failed, 7 passed' $s ((Get-Count $s 'failed') -eq 1 -and (Get-Count $s 'passed') -eq 7)

    Stop-IfFailed '0.5'
}

# ---------------------------------------------------------------------------
# 0.6  DEMO-1A glob, background, only if everything above passed
# ---------------------------------------------------------------------------
if ($RunGlob -and -not $SkipTests) {
    Write-Host "`n== 0.6 DEMO-1A glob (background, 8-30 min) ==" -ForegroundColor Cyan
    if ((Get-PythonProcessCount) -gt 0) { throw "Refusing to start the glob: a python process is running." }
    if (-not (Test-Path .scratch)) { New-Item -ItemType Directory -Path .scratch | Out-Null }
    $log = '.scratch/demo1a-glob.log'
    $p = Start-Process -NoNewWindow -PassThru -FilePath $Python `
        -ArgumentList (@('-m','pytest','-q','-p','tests.aa4_suite_netblock') + ((Resolve-Path 'tests/test_demo1a_*.py').Path -replace '\\','/')) `' `
        -RedirectStandardOutput $log -RedirectStandardError '.scratch/demo1a-glob.err'
    Write-Host "  started pid $($p.Id); waiting. Do not start any other pytest." -ForegroundColor Yellow
    $p.WaitForExit()
    $s = (Get-Content $log | Where-Object { $_ -match '\d+ (passed|failed|error)' } | Select-Object -Last 1)
    if (-not $s) { $s = '(no summary line found)' }
    Add-Result '0.6' 'demo1a glob' 'pytest -p tests.aa4_suite_netblock tests/test_demo1a_*.py' "$($Expected.Demo1aGlob) passed, 0 failed" $s.Trim() ((Get-Count $s 'passed') -eq $Expected.Demo1aGlob -and (Get-Count $s 'failed') -eq 0)
    Stop-IfFailed '0.6'
}
elseif (-not $SkipTests) {
    Write-Host "`n== 0.6 DEMO-1A glob skipped (pass -RunGlob to include it) ==" -ForegroundColor Yellow
}

# ---------------------------------------------------------------------------
# 0.7  Report
# ---------------------------------------------------------------------------
Write-Report
Write-Host "`nPRE-FLIGHT PASSED. You may open Claude Code." -ForegroundColor Green
exit 0
