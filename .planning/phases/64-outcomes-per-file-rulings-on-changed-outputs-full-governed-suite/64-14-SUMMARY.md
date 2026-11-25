---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 14
subsystem: wreg-01-classification
tags: [gap-closure, WR64-06, WR64-07, classifier, kernel-power, offline-recheck]
requires:
  - 64-WREG-CLASSIFY.py.txt (F 2fa5dfca9d, unedited)
  - the 64-09 run outputs in RUN64 (17 files, sha256 pre-registered)
provides:
  - 64-WREG-CLASSIFY-R2.py.txt (CLASS.kp_unread, CLASS.rerun_unjustified, CLASS.collected)
  - 64-WREG-RECHECK.md (the 64-09 run re-classified offline under R2: unchanged)
affects:
  - any later WREG-01 run classification (R2 is the classifier of record for it)
tech-stack:
  added: []
  patterns: [strict in-memory mutants with armed/disarmed/restored readings, positive read marker for an event-log read]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY-R2.py.txt
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-RECHECK.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-14-SUMMARY.md
  modified: []
decisions:
  - "Agent pick: an UNREAD re-run KP text makes the re-run unclean only while CLASS.kp_unread is armed, so disarming that sub-rule restores the WR64-06-vulnerable behaviour exactly; an extra mutant (mutant-kp-rerun-silent) shows it"
  - "Agent pick: CLASS.collected compares the effective source's distinct node count before any CLASS.rerun_unclean pop, and is not evaluated for a CUT shard (CLASS.cut already reports every node)"
  - "Agent pick: the strict KP script sets $ErrorActionPreference = 'Stop' for the oldest-event read so that the literal `-ErrorAction Stop` appears once, on the Kernel-Power read (Task 2 verify counts it as 1)"
metrics:
  completed: 2026-11-25
  tasks: 2
  commits: 3
---

# Phase 64 Plan 14: classifier R2 (WR64-06, WR64-07) and the offline re-check of the 64-09 run -- Summary

Classifier R2 treats a Kernel-Power text as read only with exactly one `read ok events <n>` line matching its event
lines, takes every shard's own KP text, reports an unjustified re-run, and requires each shard's effective node count
to equal its collected count. Over the 64-09 run's saved outputs, with strict event-log re-reads, it reproduces the
committed 64-09 classification exactly: FINDINGS 11, the same FINDING lines, the same COUNTS, and no finding under the
three new sub-rules.

Dispatch: governed by `.planning/v6.5-DISPATCH-RULE.md`; permitted paths (verbatim from the plan): src/ none, schemas/
none, tests/ none, docs/ none, scripts/ none, .planning/ only `64-WREG-CLASSIFY-R2.py.txt`, `64-WREG-RECHECK.md`,
`64-14-SUMMARY.md`. G0 `6868b854b451f22c33bfa418f67d033703b72200`; PLAN_BASE
`b609172848e0d3a874fdd49b9ecf176ab061951f` (measured at the start of Task 1, equal to the orchestrator's measure);
SCRATCH = RUN64 = `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`
(the Windows form was used inside every Python string and Python path argument, the `/c/...` form in shell commands).
The check of record is CHECK64R2. No pytest, no shard and no full-suite run happened.

## Commits

| Id | Hash | Paths (name-status) |
|---|---|---|
| C64-G3 | `e36b1ccf7ac748ee455def8958c3865c6a5bf5de` | `A 64-WREG-CLASSIFY-R2.py.txt` |
| C64-G4 | `2d03a1f3c092b9e5272d6f2cbb23315977a09162` | `A 64-WREG-RECHECK.md` |
| SUMMARY | this commit | `A 64-14-SUMMARY.md` |

CHECK64R2 `--end HEAD` after C64-G3: `PROBLEMS 0`; after C64-G4: `PROBLEMS 0`.

## Task 1 -- C64-G3, classifier R2

Copied byte for byte from `64-WREG-CLASSIFY.py.txt` (35377 bytes, sha256
`385fd18e5067c8bedcf9908b8855056c89527c07042e788b6cbab0c56ffdad5e`, 0 CR) by `64-14-copy.py`, then changed only:

1. the header paragraph "Plan 64-14 (64-REVIEW.md WR64-06, WR64-07): copied from ... It rules on nothing.", the usage
   and the three new sub-rule descriptions;
2. `READ_RE` and `kp_state` (READ only with exactly one `^read ok events (\d+)$` line, after CR stripping, and n equal
   to the `EVENT_RE` match count) and `summary_body`;
3. `classify(..., *, shard_kp: dict[int, str], collected: list[int])`: `CLASS.kp_unread` (one finding per UNREAD shard
   or re-run KP text; an UNREAD re-run KP is a re-run unclean reason), `CLASS.rerun_unjustified` (shard KP READ with 0
   events, no TimeoutExpired, summary present; the re-run is still classified as before), `CLASS.collected` (the
   effective node count must equal `collected[i]`; a summary body holding `deselected` or `no tests ran` is a finding;
   a figure count other than the shard count is a finding), plus `INFO KP` and `INFO COLLECTED` lines;
4. `main`: required `--shard-kp <n>=<file>` (exactly one per shard 1..6) and `--collected a,b,c,d,e,f` (six
   non-negative integers); anything missing or malformed exits 2;
5. the self-test: `kp_clean` is `read ok events 0`, the shard-2 KP defaults to `read ok events 1` plus the `kp_507`
   block (`kp_ev1`), the other shard KPs to `kp_clean`, `collected` defaults to each case's own counts after any
   node-dropping change (the counted re-run's for shard 2); `control-unclean-same` and m18 use `kp_ev1` for the re-run
   KP; seven new mutants.

R2 sha256 `fb71ea878f068c032388c0c6d4d1779f82473fbcfc20e5aa3693136051d8df47`, 0 CR, maximum line length 120,
`ast.parse` OK.

Task 1 automated verify, as written (output verbatim):

```
CSELF_EXIT=0
COVERAGE OK sub-rules=20 mutated=20
SELF-TEST 31/31
1
1
1
1
1
1
11
USAGE_EXIT=2
CLASSIFY_UNCHANGED
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WREG-CLASSIFY-R2.py.txt
```

Supplementary readings (same session): `RESULT_LINE_FAIL=0` (`grep -c '^FAIL'`), `USAGE_NO_COLLECTED_EXIT=2`,
`USAGE_ONE_SHARDKP_EXIT=2`, `USAGE_FIVE_COLLECTED_EXIT=2`; the committed classifier's own `--self-test` reads
`SELF-TEST 24/24` with the same `grep -c 'FAIL'` count 11.

The new mutants' readings, verbatim from `$SCRATCH/64-14-cself.txt` (sha256
`c9ccb1a8d3786f5514687816db9b9fdfef0073ebdf68feebba42026ee2723a61`); the accepting `control` reads
`control OK FINDINGS 0`:

```
mutant-kp-silent CLASS.kp_unread armed=['CLASS.kp_unread'] disarmed=[] restored=['CLASS.kp_unread'] OK
    FINDING shard-1 Kernel-Power text is not READ (no single `read ok events <n>` line equal to its Id 506/507 line count) [CLASS.kp_unread]
mutant-kp-table CLASS.kp_unread armed=['CLASS.kp_unread'] disarmed=[] restored=['CLASS.kp_unread'] OK
    FINDING shard-3 Kernel-Power text is not READ (no single `read ok events <n>` line equal to its Id 506/507 line count) [CLASS.kp_unread]
mutant-kp-rerun-silent CLASS.kp_unread armed=['CLASS.kp_unread', 'CLASS.rerun_unclean'] disarmed=[] restored=['CLASS.kp_unread', 'CLASS.rerun_unclean'] OK
    FINDING shard-2 re-run Kernel-Power text is not READ (no single `read ok events <n>` line equal to its Id 506/507 line count) [CLASS.kp_unread]
mutant-rerun-unjustified CLASS.rerun_unjustified armed=['CLASS.rerun_unjustified'] disarmed=[] restored=['CLASS.rerun_unjustified'] OK
    FINDING shard-2 was re-run although its own Kernel-Power read holds 0 events, its output holds no TimeoutExpired and ends with the summary line (D64-13) [CLASS.rerun_unjustified]
mutant-collected-drop CLASS.collected armed=['CLASS.collected'] disarmed=[] restored=['CLASS.collected'] OK
    FINDING shard-1 effective nodes 8 differ from its collected count 9 [CLASS.collected]
mutant-no-tests-ran CLASS.collected armed=['CLASS.collected'] disarmed=[] restored=['CLASS.collected'] OK
    FINDING shard-3 summary "no tests ran in 0.01s" deselects or runs no test [CLASS.collected]
mutant-deselected CLASS.collected armed=['CLASS.collected'] disarmed=[] restored=['CLASS.collected'] OK
    FINDING shard-3 summary "5 passed, 1 deselected in 1.00s" deselects or runs no test [CLASS.collected]
```

All 19 inherited mutants (m01..m19) and the four controls read OK with their 64-09 sids unchanged (B1).

## Task 2 -- C64-G4, the offline re-check (`64-WREG-RECHECK.md`)

1. `64-14-inputs.py`: 17 x `OK`, last line `INPUTS_OK`.
2. CLASSIFY (committed, unedited) exactly as pre-registered into `64-14-orig.txt`: exit 1, `cmp` with
   `RUN64/64-09-class.txt` exit 0: `ORIG_IDENTICAL`.
3. `64-14-kp-strict.ps1` run with `pwsh -NoProfile -File` (the 64-09 invocation) for the eight windows from the first
   lines of `RUN64/64-09-kp-{1,1-rerun,2,3,3-rerun,4,5,6}.txt`: `read ok events` 1, 0, 0, 5, 0, 0, 0, 0, equal to the
   pre-registered counts and to 64-RUN-RECORD.md. Oldest System event now `2026-11-10T16:43:18.3687243-05:00` (the
   planner measured 16:14:45 earlier the same day: the log is rolling but still covers every window).
4. R2 into `64-14-r2.txt` (sha256 `d06f02115428a499c1f8e6608f02af17cde8fb99bbb9887d1deed6adeb0604da`), exit 1, last
   line `FINDINGS 11`; `64-14-compare.py`: `SAME_FINDINGS (11 lines)`, `SAME_COUNTS`, `NEW_SIDS 0`.
5. `64-WREG-RECHECK.md` (UTF-8, LF, 0 CR, sha256 `88a422d37b521aab8611bf4775a35af3dd769a15ed4f3d29af991c55d08d07fb`)
   written by `64-14-recheck-gen.py` from the scratch outputs; the KP texts are embedded CR-stripped (the raw files
   carry CRLF inside the Format-List body; raw sha256 and CR counts are listed there).

Task 2 automated verify readings available before this commit (the full one-liner, whose HEAD / HEAD~1, SUMMARY-sha and
after-snapshot legs need this commit, is run after it and reported to the orchestrator):

```
INPUTS_OK
SilentlyContinue count 0 in 64-14-kp-strict.ps1; '-ErrorAction Stop' count 1
1 read ok events 1
1-rerun read ok events 0
2 read ok events 0
3 read ok events 5
3-rerun read ok events 0
4 read ok events 0
5 read ok events 0
6 read ok events 0
FINDINGS 11
SAME_FINDINGS (11 lines)
SAME_COUNTS
NEW_SIDS 0
64-WREG-RECHECK.md: 'FINDINGS 11' present, 'ORIG_IDENTICAL' present
C64-G4 name-status: A 64-WREG-RECHECK.md; CHECK64R2 --end HEAD: PROBLEMS 0
```

## Deviations from Plan

1. **[Plan-check literal] `grep -c 'FAIL'` reads 11, not 0.** The self-test prints each mutant's hit lines, and nine
   of them carry the outcome word `FAILED` (e.g. `ACCEPTED tests/t_a.py::a1 is FAILED`), one is the m17 `CLASS RERUN
   ... FAILED re-run PASSED` line, and one is `REAL-EXPECTED ... P55_FAILED=9`. All 11 are inherited unchanged from the
   committed classifier, whose own self-test gives the same count 11 at `SELF-TEST 24/24`. The self-test's failure
   marker is a line starting `FAIL `: `grep -c '^FAIL'` reads 0, and `SELF-TEST 31/31` with exit 0. The printed
   finding text was not altered to satisfy the grep, because that would change the evidence. The orchestrator should
   confirm that it reads the criterion this way.
2. **Order.** Task 2 steps 1-3 (inputs check, ORIG reproduction, strict KP re-read) were run read-only before Task 1's
   commit: the dispatch requires the inputs to be verified first, and the event-log windows are rolling off. A
   pre-check of R2 over the real inputs (`64-14-precheck-r2.txt`, byte-identical to `64-14-r2.txt`) also ran before
   C64-G3, so that a reproduction difference would have stopped the plan before any commit. Commit order and content
   are as the plan names them.
3. **Extra mutant.** `mutant-kp-rerun-silent` (a re-run KP text holding only its window line) was added beside the six
   named mutants. It shows that an UNREAD re-run KP is never clean, so n = 31 = 24 + 7.

No STOP condition occurred: inputs OK, ORIG identical, all eight windows still covered with the expected counts, and
R2 reproduced the 64-09 findings and counts exactly.

## Known Stubs

None.

## Enforcing scratch scripts (64-01 § Common)

`$SCRATCH/64-14-inputs.py`, sha256 `3d6fc238ee057943b6ed65bfc61607b75db1f5f3f66ed6b24c0f081292ad4dcb`:

```python
# Scratch (plan 64-14 Task 2 step 1, T-64-144): assert the sha256 of the 17 RUN64 files (the 11 run inputs and the
# six shard KP texts) against the values pre-registered in 64-14-PLAN.md. Read-only. Prints one line per file, then
# INPUTS_OK or INPUTS_BAD <file> as the last line.
import hashlib
import sys
from pathlib import Path

RUN64 = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
WANT = {
    "64-09-class.txt": "4ff5caf7e45f60b6f73217e9e86e6e6f5c4b2c0496820276074e4f09210b1022",
    "64-09-shard-1.txt": "7def5746f632110ebb58c2f4093ddefecf2f0f1198672c82ef58a2593728b726",
    "64-09-shard-1-rerun.txt": "13e2d463951110b3ad98b00755fcf94ce5db3676dee471829cd014717515882d",
    "64-09-shard-2.txt": "aec0b1262b5ac311605298d0ad9246efbdd32926a1834a3043162a59f2bab62a",
    "64-09-shard-3.txt": "4c309c817c2bc64320310255e1d7415ad65c252a4b7ceaa91b32e961a100fc5a",
    "64-09-shard-3-rerun.txt": "ba1a9caafacffda22744015e608ba50ae33663baf2f1707c91e3303c1427b0ba",
    "64-09-shard-4.txt": "d72f7f47b43c0339f9834f7346ce91a4484735020f3de029f51dc0ad68dc70c6",
    "64-09-shard-5.txt": "c6f40d955790bfae5cb042a8fdeb9a64a55372204194dd9cfd3ddee0ab0abee6",
    "64-09-shard-6.txt": "55c17b8de0cce69839290d0b0cf3efb6d0cf0de5af10b75204b7c1cb12aef5d1",
    "64-09-kp-1-rerun.txt": "42b6a00fe24ccd33cfad76ff10a99e57e05120c9f7b2e32812830bce64a26915",
    "64-09-kp-3-rerun.txt": "45b8483738ff49e587c4bb1b74d71bf84e5caf421d3de096adb6a9416a388db1",
    "64-09-kp-1.txt": "9091b69494f152482c495df4c496db609d003cc5904bc3d8f1637631e800b4f9",
    "64-09-kp-2.txt": "6a00d14683f6dff6b01260e72bad9557f91c7e4eabe85638df3f6b03347d51a6",
    "64-09-kp-3.txt": "2c3e057ea360de4e4cf62f1e5243921ada23e22ce4c75cac8754cd066df98a4d",
    "64-09-kp-4.txt": "5c88239e5d7d7bc2b84dc867a37e7fb8b9f3b5f63d3db9b94c021cdef56c1f35",
    "64-09-kp-5.txt": "212bca47fa6d49d415dd8542e59489b525410c60e49003cc69b641edd0435100",
    "64-09-kp-6.txt": "7c71424baae8a85b124299285ebde4b28134c6b02a059fa774d6980414e6d0b2",
}
assert len(WANT) == 17
bad = None
for name, want in WANT.items():
    p = RUN64 / name
    if not p.is_file():
        print(f"MISSING {name}")
        bad = bad or name
        continue
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    print(f"{'OK ' if got == want else 'DIFF'} {got} {name}")
    if got != want:
        bad = bad or name
print(f"INPUTS_BAD {bad}" if bad else "INPUTS_OK")
sys.exit(1 if bad else 0)
```

`$SCRATCH/64-14-kp-strict.ps1`, sha256 `44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5`:

```powershell
# Scratch (plan 64-14 Task 2 step 3, WR64-06, T-64-140): a STRICT Kernel-Power 506/507 read for one window.
# Usage: pwsh -NoProfile -File 64-14-kp-strict.ps1 <startLocal> <endLocal> <outfile>
#   <startLocal>/<endLocal> are the invariant-culture local times of a 64-09 KP text's first line,
#   e.g. "11/24/2026 22:23:30".
# Writes: `window local <s> .. <e>`, `oldest <ISO of the oldest System event>`, then exactly one of
#   `read ok events <n>` (followed by the events as Format-List TimeCreated,Id,Message),
#   `read ok events 0` (NoMatchingEventsFound),
#   `read failed log-does-not-cover-window` (the oldest retained System event is later than the start),
#   `read failed <FullyQualifiedErrorId>` (any other error).
# Every error is terminating; nothing is silently continued.
param([string]$StartLocal, [string]$EndLocal, [string]$Out)
$ErrorActionPreference = 'Stop'
$inv = [System.Globalization.CultureInfo]::InvariantCulture
$s = [datetime]::ParseExact($StartLocal, 'MM/dd/yyyy HH:mm:ss', $inv, [System.Globalization.DateTimeStyles]::AssumeLocal)
$e = [datetime]::ParseExact($EndLocal, 'MM/dd/yyyy HH:mm:ss', $inv, [System.Globalization.DateTimeStyles]::AssumeLocal)
$lines = @("window local $StartLocal .. $EndLocal")
$body = ''
try {
    $oldest = (Get-WinEvent -LogName System -MaxEvents 1 -Oldest).TimeCreated
    $lines += "oldest $($oldest.ToString('o'))"
    if ($oldest -gt $s) {
        $lines += 'read failed log-does-not-cover-window'
    } else {
        try {
            $ev = @(Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Kernel-Power'; Id=506,507; StartTime=$s; EndTime=$e} -ErrorAction Stop)
            $lines += "read ok events $($ev.Count)"
            $body = ($ev | Format-List TimeCreated,Id,Message | Out-String)
        } catch {
            if ($_.FullyQualifiedErrorId -like 'NoMatchingEventsFound*') {
                $lines += 'read ok events 0'
            } else {
                $lines += "read failed $($_.FullyQualifiedErrorId)"
            }
        }
    }
} catch {
    $lines += "read failed $($_.FullyQualifiedErrorId)"
}
$text = ($lines -join "`n") + "`n" + $body
[System.IO.File]::WriteAllText($Out, $text)
$lines[-1]
```

`$SCRATCH/64-14-compare.py`, sha256 `1e72de9b43dae5af7d54ac9a212f50ecea5ada81ced32a9df749e6b6cf2c6e80`:

```python
# Scratch (plan 64-14 Task 2 step 4, T-64-145): compare the R2 classification of the 64-09 run (64-14-r2.txt) with
# the committed 64-09 classification (64-09-class.txt). CR stripped. Prints SAME_FINDINGS or DIFF_FINDINGS (with the
# differing lines), SAME_COUNTS or DIFF_COUNTS, NEW_SIDS <n> (lines ending in one of the three R2 sub-rule tags), and
# the last line of each file. Exit 0 only for SAME_FINDINGS, SAME_COUNTS and NEW_SIDS 0.
import sys
from pathlib import Path

P = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")


def lines(name: str) -> list[str]:
    return (P / name).read_bytes().decode("utf-8").replace("\r", "").split("\n")


r2 = lines("64-14-r2.txt")
orig = lines("64-09-class.txt")
f_r2 = {x for x in r2 if x.startswith("FINDING ")}
f_orig = {x for x in orig if x.startswith("FINDING ")}
c_r2 = [x for x in r2 if x.startswith("COUNTS ")]
c_orig = [x for x in orig if x.startswith("COUNTS ")]
new_tags = ("[CLASS.kp_unread]", "[CLASS.rerun_unjustified]", "[CLASS.collected]")
new = [x for x in r2 if x.endswith(new_tags)]
ok = True
if f_r2 == f_orig:
    print(f"SAME_FINDINGS ({len(f_r2)} lines)")
else:
    ok = False
    print("DIFF_FINDINGS")
    for x in sorted(f_r2 - f_orig):
        print(f"  only R2: {x}")
    for x in sorted(f_orig - f_r2):
        print(f"  only 64-09: {x}")
if c_r2 == c_orig and len(c_r2) == 1:
    print("SAME_COUNTS")
else:
    ok = False
    print(f"DIFF_COUNTS R2={c_r2} 64-09={c_orig}")
print(f"NEW_SIDS {len(new)}")
for x in new:
    print(f"  {x}")
ok = ok and not new
last_r2 = [x for x in r2 if x.strip()][-1]
last_orig = [x for x in orig if x.strip()][-1]
print(f"LAST R2 {last_r2!r} 64-09 {last_orig!r}")
sys.exit(0 if ok else 1)
```

Helper scripts, not cited as enforcing checks: `$SCRATCH/64-14-copy.py` sha256
`85666a1dcbff786fe801ba42038ebce78451a96d5653eca47d49a49dd77977ec` (copies CLASSIFY's bytes to the new R2 path,
refusing an existing target) and `$SCRATCH/64-14-recheck-gen.py` sha256
`df8e59f409395257df1ea058366f2ebceee10e7be758f80f5dc2d09796f4633a` (writes 64-WREG-RECHECK.md from the scratch files
after re-asserting `INPUTS_OK`, `ORIG_IDENTICAL` and compare exit 0; refuses to overwrite).

## Threat surface

No new surface: no network endpoint, no auth path, no file outside `.planning/`. T-64-140..145 are enforced as their
rows name: `CLASS.kp_unread` / `CLASS.rerun_unjustified` / `CLASS.collected` with their strict mutants, `SilentlyContinue`
0 and `-ErrorAction Stop` 1 in the KP script, `CLASSIFY_UNCHANGED`, `INPUTS_OK` + `ORIG_IDENTICAL`, and
`SAME_FINDINGS` / `SAME_COUNTS` / `NEW_SIDS 0`.

## Self-Check: PASSED

- FOUND: 64-WREG-CLASSIFY-R2.py.txt, 64-WREG-RECHECK.md; FOUND commits e36b1ccf7a, 2d03a1f3c0.
- 64-WREG-CLASSIFY.py.txt unchanged since PLAN_BASE; STATE.md, ROADMAP.md and REQUIREMENTS.md not touched; no
  gsd-sdk tracking helper called.
