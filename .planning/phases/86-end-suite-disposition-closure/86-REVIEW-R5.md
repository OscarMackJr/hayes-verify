---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-15T02:10:11Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 86: Code Review Report, round 5 (gap plan 86-14)

**Reviewed:** 2026-12-15T02:10:11Z
**Depth:** standard
**Files Reviewed:** 1
**Status:** issues_found

## Summary

The scope was given explicitly, and no git-diff or commit-message fallback was used. CHECK86 was reviewed through
`git diff 40db7559d0 018d384901 -- PH/86-PREREG-CHECK.py.txt` (C86-G9, +113/-10). The rest of the file was read for
context. Finding ids use the `R5-` prefix. No file other than this report was written. 86-REVIEW.md, -R2, -R3, -R4 and
-SIT were not touched.

**Bytes.** CHECK86 is `5f29661be29f25018d8182b2d90bd48b669ea56bb09c976e3d8a8708b28903e3` at HEAD 245cda0770 and
after every probe. C86-G9 name-status is exactly `M PH/86-PREREG-CHECK.py.txt`. Porcelain was 266 before the review
and 267 after it; the one new path is this report.

**Overall.** The routed fixes do what they say:
- `--freeze --pass 2` and `--classify` now refuse an off-pin or absent derivation source, with exit 2.
- `main` passes no `pins` or `pin83` seam.
- The default path is pinned against the M1/M2 fail-open edits.
- The six pin values are pinned.
- The header is now true, with one exception (R5-IN-01).

No Critical defect was found. Two Warnings remain, and both are the R4-WR-01 class again (the seam is tested, the
production binding is not):
- **R5-WR-01:** nothing pins *which commit* the two new consumers judge. Reading the pins at `HEAD` instead of the add
  commit or FROZEN_R is a one-line fail-open edit that keeps `SELF-TEST 141/141`.
- **R5-WR-02:** nothing pins that the default table *is* `SOURCE_PINS`. Swapping it for an empty table makes
  production `--freeze --pass 2` and `--classify` refuse every genuine record (fail-closed). That edit also keeps
  `141/141`, and the T-86-162 row claims it is mitigated.

## Gates

Each gate was run alone and unpiped with `./.venv/Scripts/python.exe -B`. Outputs are in
`C:/temp/v72-p86/review86r5/gate-*.txt` and `.exit`.

| Gate | Exit | Result |
|------|------|--------|
| CHECK86 `--self-test` | 0 | `SELF-TEST 141/141`, 0 `^FAIL` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1` |
| END72 `--self-test` | 0 | `SELF-TEST 106/106` |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |

## Probes

All probes are in `C:/temp/v72-p86/review86r5/`. Each one execs an in-memory copy of CHECK86 (`__name__` is
`check86_mem`) and never writes the file. Each ends with `CHECK86_SHA_UNCHANGED True 5f29661b...03e3`.

**`r5_legs.py` / `.out`.** This is an independent re-run of the closure legs. Every leg is KILLED, with the SELF-TEST
line and FAIL names equal to 86-14-SUMMARY's after-matrix:
- M1 `137/141`
- M2 `140/141`
- M3 `139/141`
- M4 `139/141`
- M5 `140/141`
- M6 `140/141`
- M9 `138/141`
- V1..V5 `140/141`, each naming N3

**`r5_check86.py` / `.out`.** This probe has four parts:
- **New-code mutants R1..R10.** R1, R2, R4, R5, R6, R7 and R9 SURVIVED at `141/141`. R3, R8 and R10 were KILLED.
- **B3 masking check.** Eight post-pin freeze-logic mutants (F1..F8) were run on both the 90d595909f blob and the
  C86-G9 blob.
- **N10 against P1** under K4.
- **Read-only real values.** Two calls returned clean results: `REAL_DERIVE_PINS_HEAD []` and `REAL_PIN83_HEAD None`.
  The unmutated `run_freeze_pass2("HEAD", GITF)` gives `rc 1`, with 0 REFUSED lines and no `FREEZE_OK` (no pass-2
  record exists). So the production default path does not refuse genuine sources today.

**`r5_threats.py` / `.out`.** This is the every-row audit described below.

**Agent pick B3 (`freeze2` helper).** The helper does not mask a regression in the old freeze cases. All eight F
mutants give identical FAIL sets on the old and the new blob (`SAME_FAILS True` ×8):
- F4 and F5 are killed by the same two old cases in both blobs (`129/131` and `139/141`).
- F1, F2, F3, F6, F7 and F8 survive in both. This is a pre-existing redundancy, not new (see R5-IN-04).

The helper's pin table is computed from the seam's own sources, so the old cases now test only the code after the pin
check. The new cases N4..N6 cover the pin check itself.

**Agent pick B4 (N10 against P1).** Under K4 (skip the 83 pin) the result is `SELF-TEST 140/141`. The only FAIL is N10,
`classify: an edited committed v7.1 end-suite record is refused with on-pin sources`, and P1 stays `ok`. This confirms
the SUMMARY disclosure: P1 alone no longer discriminates the 83 pin, and N10 does. N10 extracts `x.split()[1]`. That
token is the path `83-WREG-END.txt` only for the absent-blob and pin messages of `baseline_pin_refusal`. The
`baseline_refusal` mismatch message yields `baseline`. So N10 cannot pass on the wrong refusal.

**Seams.**
- `main` (`:2356-2391`) calls `run_freeze_pass2(argv[1])` and `run_classify(o["--prereg"], o["--pass-dir"],
  o["--baseline"], o["--run-rulings"])` with no seam.
- `check_effective` (`:1269`) calls `check_record(..., None)`.
- `pin83=` occurs 3 times, at `:2293`, `:2295` and `:2298`, all inside `self_test`.
- No CLI option, environment read or global reaches `pins` or `pin83`.

A production default is not bypassed by any seam. What is not pinned is the default table itself (R5-WR-02).

**Header.** The 86-14 lines are true:
- `:94-98`: the freeze check is the first statement (`:1066`); the classify check comes directly after the 83 pin
  (`:995-1003`); neither presumes an earlier `--check-record`; `main` passes no seam.
- `:126-129`: the exit-code line.
- R4-IN-02 wording `:88-92`: of the ten table entries not in `DERIVE_SOURCES`, only CLASS72 (`load72`, `:265-269`) and
  `tests/suite_shards.json` (`:596-611`) are read by any path, each by the stated other means. REQ, R80, SIT_R, SIT_P,
  SIT_C, 72-COMPARE.md, 83-FIX-RULINGS.md and 79-RUN-RECORD.md occur nowhere outside the table. The `R80` hits at
  `:486/:1397/:2025` are the ruling id string `R80-13`.

The one statement that is not true is `:106-107` (R5-IN-01).

## Closure table

| Finding | Status | Evidence |
|---------|--------|----------|
| R4-WR-01 (default `pins=None` path pinned by no case) | **CLOSED** | N1 and N2 take the default path. M1 KILLED at `137/141` (N1, N2, N4, N7) and M2 KILLED at `140/141` (N2), reproduced in `r5_legs.out`. The fail-open edits the round-4 finding named are killed. The default table's *identity* is not pinned; that is fail-closed and is reported separately as R5-WR-02. |
| R4-WR-02 (`--classify`/freeze pass 2 skip the derivation pins; T-86-153 mitigate for a chosen limit) | **CLOSED** (code), with a residual in the evidence | `run_freeze_pass2` calls `derive_pin_problems(frozen, gitf, pins)` as its first statement (`:1066-1070`). `run_classify` calls it at `adds[0]` directly after `baseline_pin_refusal` (`:999-1003`). Both print `REFUSED <problem>` and return 2, and `main` passes no seam. M3, M4, M5 and M6 are KILLED. The behaviour the ruling asked for exists on the production path. The residual: the commit each consumer judges is unpinned (R1/R2 SURVIVED), so T-86-153 and T-86-161 rest on cases that cannot tell the add commit from `HEAD` (R5-WR-01). |
| R4-IN-01 (five derivation pin values unpinned) | **CLOSED** | N3 lists all six. V1..V5 are KILLED at `140/141` (`r5_legs.out`), and K9 is KILLED in the 86-14 after-matrix. The default 83 pin is still a real-value control only: R7 (moved default 83 pin) SURVIVED at `141/141`, as disclosed in the header `:101-102` and in T-86-166. |
| R4-IN-02 (header says ten entries are read by no path) | **CLOSED** | The header `:88-92` now reads "not read through this table (CLASS72 by CLASS72_SHA256, suite_shards.json by the record's sources)". This is verified true by the grep above. |
| R86-R4-V04 lock-in disclosure | **CLOSED** | The header `Lock-in` lines are at `:103-105` (`must re-pin this checker in` count 1). The SUMMARY lock-in sentence is present. Precision note, not a finding: the lock-in bites only on edits at or before the commit being judged (the record's add commit, or FROZEN_R). An edit committed after the add commit does not fail `--classify`, which reads at `adds[0]`. "Any later edit" is therefore broader than the behaviour, but in the fail-safe direction. |

## Threat audit

The register was parsed from the last `<threat_model>` block of 86-14-PLAN.md. There is 1 block, at offset 53582. The
threat block was excluded from the plan text used as task evidence. Output is in `r5_threats.out`.

**Coverage.** ROWS 16: T-86-153 and T-86-159..T-86-173. 15 rows are `mitigate`; T-86-173 is `accept`, with ruling
R86-R4-V04.

**What every row has.**
- Every backticked case name cited in a row occurs verbatim among the 141 `case("...")` names in CHECK86 (`MISSING []`
  on every row).
- Every disarm leg cited is `KILLED` in `86-14-c86-disarm-after.txt` (`AFTER_LEGS_SURVIVED []`). M1..M6, M9 and V1..V5
  were reproduced independently.
- The scratch evidence files cited exist.
- The T-86-163 greps re-run to `1`, `1` and `3`.
- The T-86-167 greps re-run to `0`, `1`, `1` and `1`.
- `86-14-keysweep.exit` is `EXIT=0`.
- C86-G9 name-status is CHECK86 alone.
- The script's heuristic flagged T-86-168 and T-86-169 as having no named check. On reading, both name the Task 1/2
  verify one-liners and the disarm script's `ANCHOR_COUNT` assertion. Those are named commands, so both pass.

**Rows whose named check does not cover the threat as written.**
- **T-86-153 and T-86-161** ("moved before FROZEN_R" / "before the add commit"). The named cases cannot tell the add
  commit or FROZEN_R from `HEAD`: R1 and R2 SURVIVED (R5-WR-01).
- **T-86-162** ("the new enforcement refuses genuine, on-pin sources"). Every cited case passes an explicit `pins`
  table. The real-value one-liner calls `derive_pin_problems` directly, not `run_freeze_pass2` or `run_classify`. R5
  and R6 (empty default table in the two consumers) SURVIVED both the self-test and that one-liner (R5-WR-02).
- **T-86-159** cites `derive: the default pins are the source pin table`. That case cannot tell `SOURCE_PINS` from `{}`
  (R4 SURVIVED), so its name overstates what it pins (R5-WR-02).

**T-86-166** is a named command (the real-value one-liner), so it satisfies CLAUDE.md. R7 confirms that the self-test
cannot pin the default 83 pin, as the row says.

## Warnings

### R5-WR-01: the commit at which `--freeze --pass 2` and `--classify` judge the derivation pins is pinned by no case; reading at `HEAD` keeps `SELF-TEST 141/141`

**File:** `86-PREREG-CHECK.py.txt:999` (`dpp = derive_pin_problems(adds[0], gitf, pins)`) and `:1066`
(`dpp = derive_pin_problems(frozen, gitf, pins)`). The cases are at `:2237-2300`. The seam is at `:1847-1854`.

**Issue:** The `seam()` helper's `show` returns the same blobs for every rev unless `elsewhere` is given:
`(blobs if rev == at else (elsewhere or blobs))`.
- `sbq` passes no `elsewhere`.
- `gz_ = with_rr(seam2(rec2))` passes an `elsewhere` that differs only in `tests/suite_shards.json`, which is not a
  derivation source. `with_rr` returns `rr2` for every rev.

The new cases N4..N10 then keep only `x.split()[1]` (the path) of each `REFUSED` line, which drops the `at <rev>` text.
No case can therefore tell the add commit or FROZEN_R from any other commit. The 86-13 case Q5 kills the same edit in
`check_record` (R3 KILLED), but only because it compares the full line, including `at <SYN_FROZEN>`.

**Failure scenario** (`r5_check86.out`):

| Mutant | Self-test |
|--------|-----------|
| R1: `run_classify` reads `derive_pin_problems("HEAD", gitf, pins)` | `141/141`, SURVIVED |
| R2: `run_freeze_pass2` reads `derive_pin_problems("HEAD", gitf, pins)` | `141/141`, SURVIVED |
| R9: `run_classify` reads at a constant rev | `141/141`, SURVIVED |

Under R1, take a source that was moved before the pass-1 add commit and restored by HEAD. The derived exemption lists
were derived from the moved bytes and agree with them, the pin check reads the restored bytes, and `--classify`
classifies. T-86-153 and T-86-161 name exactly this threat ("moved before FROZEN_R", "moved before the add commit"),
and their cited cases cannot detect it.

**Fix:** have the default-path and negative cases assert the full refusal text, as Q5 does, or give the seam an
`elsewhere` with on-pin sources so that a read at the wrong rev changes the outcome. For example, in `fzl` and `cll`:
```python
return ([" ".join(x.split()[1:4]) for x in out_ if x.startswith("REFUSED ")] ...)
# want e.g. sorted(f"{p} at {fr}" for p in ds_) + ["rc 2"] for N4, and the same with SYN_FROZEN for N7/N8
```
Add R1 and R2 as disarm legs.

### R5-WR-02: the default table's identity is pinned by no case; an empty default table makes production `--freeze --pass 2` and `--classify` refuse every genuine record and keeps `141/141` (T-86-162 overstated)

**File:** `86-PREREG-CHECK.py.txt:670` (`want = SOURCE_PINS if pins is None else pins`), `:999` and `:1066`. The
cases are N1 (`:2237-2239`), N2, N4 and N7.

**Issue:** Every default-path case (N1, N2, N4 and N7) feeds synthetic sources that cannot hash to the real pins, and
wants all six reported. An empty or wrong default table gives the same six lines. Every positive case (N6, N9, and the
old freeze cases through `freeze2`) passes an explicit `pins` table. No case therefore shows that the default path
*accepts* on-pin sources, and N1's name, "the default pins are the source pin table", claims more than it checks.

**Failure scenario** (`r5_check86.out`):

| Mutant | Self-test | Also slips past the real-value one-liner? |
|--------|-----------|-------------------------------------------|
| R4: `want = {} if pins is None else pins` | `141/141`, SURVIVED | No. Real `derive_pin_problems("HEAD")` gives 6 problems (`R4_REAL_DERIVE_PINS_HEAD_COUNT 6`), so the scratch one-liner would catch it. |
| R5: freeze passes `{}` when `pins is None` | `141/141`, SURVIVED | Yes. The one-liner calls only `derive_pin_problems`. Real `run_freeze_pass2("HEAD")` gives `rc 2` with 6 REFUSED lines (`R5_REAL_FREEZE_HEAD`). |
| R6: classify passes `{}` when `pins is None` | `141/141`, SURVIVED | Yes, for the same reason. |

R5 and R6 are exactly T-86-162 ("the new enforcement refuses genuine, on-pin sources, so `--freeze --pass 2` or
`--classify` can never succeed"). The row cites only explicit-`pins` cases plus a one-liner that never enters either
consumer. This is fail-closed, so it is a Warning, not a Blocker. It would surface only at the real freeze or classify,
which is the one moment it must not.

**Fix:** pin the default by identity, without a git call. Inside `self_test`, rebind the module table temporarily and
run the default path over on-pin synthetic sources:
```python
saved_ = globals()["SOURCE_PINS"]
try:
    globals()["SOURCE_PINS"] = dict(saved_, **pins_at(gz_, fr))
    case("freeze --pass 2: the default pins accept sources on the pin table", fzl(), ["FREEZE_OK", "rc 0"])
    globals()["SOURCE_PINS"] = dict(saved_, **pq)
    case("classify: the default pins accept sources on the pin table", cll(pin83=p83), ["classified"])
    case("derive: the default path is clean over sources on the pin table",
         dp(SYN_FROZEN, seam(bq)), [])
finally:
    globals()["SOURCE_PINS"] = saved_
```
Add R4, R5 and R6 as disarm legs. The project memory notes that a consumption-record sweep refuses monkeypatch
rebinding. If this rebinding trips a sweep, an equivalent is a module-level `_default_pins()` accessor that the
self-test asserts `is SOURCE_PINS`.

## Info

### R5-IN-01: the header says the self-test "reads no v7.2 record from disk"; N9 now drives `run_classify` to completion, which reads the real `86-RUN-RULINGS.md` path once it exists

**File:** `86-PREREG-CHECK.py.txt:106-107` and `:1013-1014`. N9 is at `:2297-2298`.

**Issue:** N9 (`classify: derivation sources on their pins are classified`) is the first case to get past every
refusal in `run_classify`. Past that point, `run_classify` evaluates `Path(run_rulings).exists()` on
`ROOT / RUN_RULINGS` and parses that file from disk. It also probes `Path(pass_dir)/<name>.txt`. Today
`86-RUN-RULINGS.md` is absent, so nothing is read. Once the run rulings are committed, the self-test will read a v7.2
record from disk. N9's want (`["classified"]`) stays stable, but the header statement becomes false.

**Fix:** have N9 pass a run-rulings path under a synthetic absent directory. `binding_refusal` compares it to the
record's `run_rulings_path`, so a seam-level override would be needed. Alternatively, narrow the header to "makes no git
call; N9 reads the run-rulings path if present".

### R5-IN-02: `--freeze --pass 2` now judges the pins before it resolves FROZEN_R; a mistyped revision gives six "absent ... cannot check its pin" lines at exit 2 instead of the CPR/ANC diagnostics

**File:** `86-PREREG-CHECK.py.txt:1066-1070`.

**Issue:** A non-commit argument makes `show` return None for all six sources. The operator then sees six pin
refusals and none of the `DIFF_EXIT`/`CPR`/`ANC` lines that would say the revision is wrong. The result is fail-closed
and correct; only the diagnosis is misleading. The exit code for this case moves from 1 to 2 (disclosed as agent pick
B2).

**Fix:** optional. Print `CPR`/`ANC` first, or prefix the refusal block with `REFUSED derivation pins at <frozen>`.

### R5-IN-03: the seam-presence gates test `co_varnames`, which includes locals, not only parameters

**File:** `86-PREREG-CHECK.py.txt:1955`, `:2262` (`fzl`) and `:2281` (`cll`).

**Issue:** `"pins" in fz.__code__.co_varnames` is also true if `pins` is only a local variable. `run_freeze_pass2`
has no such local today (`FZ_ARGS ('frozen', 'gitf', 'pins')`). A future refactor that drops the parameter but keeps a
local of that name would call `fz(..., pins=...)` and raise TypeError instead of producing the intended
`absent pins seam` marker. The 86-12 and 86-13 gates for `rd` and `pins` (`:2154`, `:2224`) have the same form.

**Fix:** test `co_varnames[:co_argcount + co_kwonlyargcount]` or `inspect.signature(fz).parameters`.

### R5-IN-04: pre-existing, outside the C86-G9 diff, surfaced by the B3 probe: `run_freeze_pass2`'s `blob_eq` (HEAD's pass-2 record equals FROZEN_R's) is pinned by no case

**File:** `86-PREREG-CHECK.py.txt:1090-1091`.

**Issue:** F2 (`blob_eq = True`) SURVIVED on both the 90d595909f blob (`131/131`) and C86-G9 (`141/141`). F1, F3, F6,
F7 and F8 also survive in both, but each of those is redundant with a check in `record_problems`. `blob_eq` is not:
nothing else compares the HEAD blob of the pass-2 record with the FROZEN_R blob. This is not caused by 86-14, and B3
does not change it.

**Fix:** a freeze case whose seam `read` returns different bytes for `P2_REL` at HEAD and wants `NOT_OK`.

## Agent picks the developer may wish to contest (not ruled)

- **B1** (`pin83` seam). Reviewed. It is reachable only from `self_test` (three call sites), and M9 shows the classify
  cases depend on it. No question raised.
- **B2** (refusal shape; exit 2 at freeze pass 2). Reviewed; see R5-IN-02 for the diagnostic cost. No question raised.
- **B3** (`freeze2` helper). Reviewed. It does not mask a regression in the old freeze cases (eight F mutants, identical
  FAIL sets old against new).
- **B4** (N10). Reviewed. It is correct and needed: K4 is killed only by N10.
- **B5** and **B6**. Reviewed; they raise no question.

**Question for the developer (not ruled):** R5-WR-01 and R5-WR-02 are the R4-WR-01 class a third time, now in the two
consumers 86-14 added. Should they be closed by a further gap plan, or carried? The behaviour is correct at HEAD
(`REAL_DERIVE_PINS_HEAD []`; the unmutated real freeze is not refused); what is missing is a committed case that would
catch a regression.

---

_Reviewed: 2026-12-15T02:10:11Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
