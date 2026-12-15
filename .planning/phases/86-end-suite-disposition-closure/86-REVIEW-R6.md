---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-15T03:12:34Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
findings:
  critical: 0
  warning: 1
  info: 2
  total: 3
status: issues_found
---

# Phase 86: Code Review Report, round 6 (gap plan 86-15)

**Reviewed:** 2026-12-15T03:12:34Z
**Depth:** standard
**Files Reviewed:** 1
**Status:** issues_found

## Summary

The scope was given explicitly, and no git-diff or commit-message fallback was used. CHECK86 was reviewed through
`git diff 7df52119e7 599d5b5880 -- PH/86-PREREG-CHECK.py.txt` (C86-G10, +93/-5). The rest of the file was read for
context. Finding ids use the `R6-` prefix. No file other than this report was written. 86-REVIEW.md, -R2, -R3, -R4,
-R5 and -SIT were not touched.

**Bytes.** CHECK86 is `be7cd22765d3baac04fd69e296d660cf66f73b3ca119c89d95362258f8754c82` at HEAD bbb346972e and
after every probe (`CHECK86_SHA_UNCHANGED True`). C86-G10 name-status is exactly `M PH/86-PREREG-CHECK.py.txt`.
Porcelain was 266 before the review and 267 after it; the one new path is this report.

**Overall.** The three routed findings are closed:
- R5-WR-01: R1, R2 and R9 are KILLED.
- R5-WR-02: R4, R5 and R6 are KILLED.
- R5-IN-01: the self-test no longer reaches the real `86-RUN-RULINGS.md` path.

The `SOURCE_PINS` rebinding is restored on the normal path and on both exception paths. `main` passes no seam. The
header lines 106-118 are true. Every case name in the SUMMARY and in threat rows T-86-175..190 exists.

No Critical defect was found. One Warning is new, and it is the R4-WR-01 class a fourth time, now in the seam 86-15
added:
- **R6-WR-01:** nothing pins that `run_classify`'s *default* run-rulings reader is `run_rulings_text`. Every
  `--classify` call that gets past the refusals passes an `rr`, so production's `rr=None` branch is never run.
  Replacing the default with a reader that ignores the file keeps `SELF-TEST 151/151`. T-86-182 names exactly this
  threat ("the default reader returns None, so rulings are ignored"), and its committed case does not cover it.

## Gates

Each gate was run alone and unpiped with `./.venv/Scripts/python.exe -B`. Outputs are in
`C:/temp/v72-p86/review86r6/gate-*.txt` and `.exit`.

| Gate | Exit | Result |
|------|------|--------|
| CHECK86 `--self-test` | 0 | `SELF-TEST 151/151`, 0 `^FAIL`, 151 `^ok` |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED .planning/phases/86-end-suite-disposition-closure/86-PREREG.json is added by 0 commits, needs exactly 1` |
| END72 `.planning/v7.2-END-DISPOSITION-CHECK.py.txt --self-test` | 0 | `SELF-TEST 106/106`, 0 `^FAIL` |
| SIT86 `PH/86-SITTING-CHECK.py.txt --self-test` | 0 | `SELF-TEST 80/80`, 0 `^FAIL` |

## Probes

All probes are in `C:/temp/v72-p86/review86r6/`. `r6_check86.py` execs an in-memory copy of CHECK86 (`__name__` is
`check86_mem`) and never writes the file. Its output (`r6_check86.out`, `EXIT=0`) begins
`START_SHA be7cd227...4c82 True` and ends `CHECK86_SHA_UNCHANGED True be7cd227...4c82`.

The R legs use the round-5 probe's `old`/`new` anchors byte for byte, taken from
`C:/temp/v72-p86/review86r5/r5_check86.py`. That probe was read and not edited. It was not run as-is, because its
`EXPECT` constant is the pre-86-15 sha.

**Mutant matrix** (self-test line and FAIL names, verbatim):

| Mutant | Verdict | SELF-TEST | FAIL names |
|--------|---------|-----------|------------|
| R1 classify judges the pins at `"HEAD"` | KILLED | `149/151` | `classify: derivation sources are judged at the add commit, not HEAD`; `classify: a source moved at the add commit is refused with its revision` |
| R2 freeze pass 2 judges the pins at `"HEAD"` | KILLED | `149/151` | `freeze --pass 2: derivation sources are judged at FROZEN_R, not HEAD`; `freeze --pass 2: a source moved at FROZEN_R is refused with its revision` |
| R4 `want = {} if pins is None else pins` | KILLED | `148/151` | `derive: the default pins accept sources on the pin table`; `classify: the default pins accept sources on the pin table`; `freeze --pass 2: the default pins accept sources on the pin table` |
| R5 freeze passes `{}` when `pins is None` | KILLED | `150/151` | `freeze --pass 2: the default pins accept sources on the pin table` |
| R6 classify passes `{}` when `pins is None` | KILLED | `150/151` | `classify: the default pins accept sources on the pin table` |
| R9 classify judges the pins at `str(SYN_FROZEN)` | KILLED | `149/151` | the same two as R1 |
| R7 default 83 pin moved (carried, reference only) | SURVIVED | `151/151` | none; unchanged from round 5, as disclosed |
| X1 `rtext = (rr or (lambda p: None))(run_rulings)` | **SURVIVED** | `151/151` | none (R6-WR-01) |
| X3 `rulings, rprobs = parse_run_rulings(rtext) if rr else ([], [])` | **SURVIVED** | `151/151` | none (R6-WR-01) |
| X2 `rtext = (rr or run_rulings_text)(run_rulings) or run_rulings_text(run_rulings)` | **SURVIVED** | `151/151` | none (R6-IN-01) |
| X4 production-equivalent `_PINS0 = SOURCE_PINS` alias used as the default | KILLED | `148/151` | U5, U6, U7 (R6-IN-02) |
| S1 seam ignored | KILLED | `150/151` | `classify: the run rulings are read through the rr seam, not from disk` |
| S2 default reader returns None | KILLED | `150/151` | `classify: the default run-rulings reader gives a file's text, or None if absent` |
| S3 `finally` restore removed | KILLED | `150/151` | `derive: the pin table is restored after the default-path cases` |

The six R legs reproduce the 86-15 SUMMARY after-matrix exactly (same SELF-TEST line and the same FAIL names).

**Rebinding on exception paths.** Two in-memory legs insert `raise RuntimeError(...)` directly after each
`globals()["SOURCE_PINS"] = ...` line in the `try`:
- `EXCPATH E1 raised=probe-E1 restored_identity=True restored_equal=True`
- `EXCPATH E2 raised=probe-E2 restored_identity=True restored_equal=True`

`saved_` is taken before the `try`, and `finally` restores it. The table is restored on every path.

**Disk access to the run-rulings path** (`pathlib.Path.exists`/`read_text` wrapped in the probe process only):
- `DISK BASE ... real_path=0`. The only touch is `exists` on `PH86/synthetic-absent-pass-dir/86-RUN-RULINGS.md`,
  made by case U9.
- Under X2, `real_path=4`: `exists` on the real `PH86/86-RUN-RULINGS.md`.

**Default-reader spy** (unmutated module): `run_rulings_text` is called twice, both times by U9:
- once on `72-WREG-CLASSIFY.py.txt`, which is a phase-72 file and not a v7.2 record;
- once on the synthetic absent path.

It is never called from `run_classify`.

**Seams on the production path.**
- `main` (`:2444-2474`) calls `run_freeze_pass2(argv[1])` and `run_classify(o["--prereg"], o["--pass-dir"],
  o["--baseline"], o["--run-rulings"])`.
- Counts: `WHOLE` lines 1 and 1; `rr=` 2 (`:993` signature default and `:2378` U8); `pin83=` 6, every one a
  self-test call.
- `ARGS run_classify (..., 'pins', 'pin83', 'rr')`.
- The two direct `run_classify` calls (`:2178`, `:2207`) pass no `rr` and stop at the baseline and 83-pin refusals,
  before the read. Their cases still print ok.

Production behaviour of the reader is unchanged. The old code was `if Path(p).exists(): parse(read_text)`. The new
code is `run_rulings_text` followed by `if rtext is not None`. An empty file still parses `""`.

**Header.** The lines at `:106-118` are true as written:
- R5-WR-01: the judged revision holds bytes that differ from every other revision's, and U2/U4 keep `at <rev>`.
- R5-WR-02: there are three default-path cases over a rebound table.
- R5-IN-01: confirmed by the spy above.
- `makes no git call and reads no v7.2 record from disk`: true. The only file read U9 adds is CLASS72, which `load72`
  already reads.

**Agent pick C2.** The consumption-record sweep scans `tests/**/*.py` only (`_test_sources_by_glob`,
`tests/test_demo1b_consumption_record.py:1176-1181`). The `.py.txt` under `.planning/` is outside it, as the SUMMARY
says.

## Closure table

| Finding | Status | Evidence |
|---------|--------|----------|
| R5-WR-01 (the judged revision is pinned by no case) | **CLOSED** | U1..U4 use seams whose derivation bytes at FROZEN_R or at `"a" * 40` differ from every other revision (`elsewhere`). U2 and U4 compare the full refusal text `"{S76} at {rev} does not hash to its pin"`. R1, R2 and R9 are KILLED at `149/151`, each naming two of the new cases. The add commit `"a" * 40` differs from `SYN_FROZEN`, so R9 sees the other bytes. |
| R5-WR-02 (the default table's identity is pinned by no case) | **CLOSED** | U5..U7 rebind `SOURCE_PINS` to on-pin synthetic values and run the default path of all three consumers. R4 is KILLED at `148/151`, R5 and R6 each at `150/151`. U10 pins the restore (S3 KILLED), and E1/E2 show that `finally` restores identity on exceptions. Residual strictness: R6-IN-02 (Info). |
| R5-IN-01 (the self-test reaches the real `86-RUN-RULINGS.md`) | **CLOSED** (current code) | The spy and disk logs show 0 touches of the real path, and the header line is true. The new seam's own production default is unpinned (R6-WR-01), and U8 does not pin "not from disk" against a fallback edit (X2, R6-IN-01). Neither reopens R5-IN-01 at these bytes. |

## Threat audit (86-15-PLAN.md, last `<threat_model>` block)

**Coverage.** ROWS 17: T-86-175..T-86-191. 16 rows are `mitigate`; T-86-191 is `accept`, with ruling R86-R5-V03.

**What every row has** (`r6_names.out`).
- Every backticked case name cited in a row exists among the 151 `ok` names (`MISSING []` on every row).
- The SUMMARY cites 37 case names; `MISSING []`.
- The T-86-183 counts re-run to `rr=` 2, `pin83=` 6 and `WHOLE` 1 1.
- The T-86-181/182 counts re-run as follows: `kw.setdefault("rr", lambda p: None)` 1;
  `    rtext = (rr or run_rulings_text)(run_rulings)` 1; `if Path(run_rulings).exists():` 0;
  `reads no v7.2 record from disk` 1.
- `86-15-c86-disarm-after.txt` has 32 `KILLED`, 0 `SURVIVED|ANCHOR_COUNT`, and ends `CHECK86_SHA_UNCHANGED True`.
- `86-15-c86-disarm-before.txt` has 6 `SURVIVED`.
- `86-15-real.txt` matches the SUMMARY.
- The scratch evidence files cited by T-86-184..189 exist.
- T-86-175..180 do what they say (mutant matrix above).

**Rows whose named check does not cover the threat as written.**
- **T-86-182** ("the default reader returns None, so rulings are ignored"). The committed case U9 calls
  `run_rulings_text` directly. Nothing runs `run_classify` with `rr=None`, so a None-returning default *in
  `run_classify`* (X1) survives. The row's grep is a one-shot plan-time verify, not a regression gate (R6-WR-01).
- **T-86-181** ("the self-test reads the real `86-RUN-RULINGS.md` once it exists"). U8 shows that the seam is
  *called*, not that disk is *not read*. X2 falls back to the disk reader whenever the seam returns None. It survives,
  and it touches the real path 4 times (R6-IN-01).

**T-86-190** is a named command plus K1, so it satisfies CLAUDE.md. R7 still SURVIVES, as the row says.

**SUMMARY sentences.** Each quoted sentence was checked against the case names and the matrix:
- line 205: the 86-14 rows are now true;
- line 207: N1 name;
- line 209: the header line holds once the file exists;
- line 211: R7 still survives.

All four are accurate for the current bytes. Line 14 ("the pre-86-15 behaviour, byte for byte") is accurate in
behaviour. "Byte for byte" is loose wording, since the code is not the same bytes; this is not raised as a finding.

## Warnings

### R6-WR-01: `run_classify`'s default run-rulings reader is pinned by no case; a default that ignores the file keeps `SELF-TEST 151/151` (T-86-182 overstated)

**File:** `86-PREREG-CHECK.py.txt:1029` (`rtext = (rr or run_rulings_text)(run_rulings)`). The cases are U8 (`:2371-2379`)
and U9 (`:2380-2388`), and the `cll` default is at `:2300-2301`.

**Issue:** Every `--classify` call that gets past the refusals passes an `rr`:
- `cll` does `kw.setdefault("rr", lambda p: None)`;
- U8 passes `rr_seen`;
- the two direct calls stop before the read.

So the `rr=None` branch is never run by the self-test, which is the only branch production uses. U9 pins the function
`run_rulings_text`, not that `run_classify` uses it. This is the R4-WR-01 / R5-WR-02 class again: the seam is
tested, the production binding is not.

**Failure scenario** (`r6_check86.out`):

| Mutant | Self-test |
|--------|-----------|
| X1 `rtext = (rr or (lambda p: None))(run_rulings)` | `151/151`, SURVIVED |
| X3 `rulings, rprobs = parse_run_rulings(rtext) if rr else ([], [])` | `151/151`, SURVIVED |

Under X1 or X3, production `--classify` ignores the committed `86-RUN-RULINGS.md`. Most of the effect is fail-closed:
Accept rulings are lost, so ruled reds become findings. Part of it is fail-open. `classify83` turns each `rprobs` entry
into a `P86.ruling_malformed` finding (`:780-781`). With the file ignored, a malformed section that rules no red
(an unknown `## R86-...` heading, a section with two selection lines, a wrong relay line) no longer produces a finding,
and `FINDINGS` can read lower than it should. T-86-182 names this threat; its committed check does not exercise it.

**Fix:** pin the default by the same rebinding pattern 86-15 already uses for `SOURCE_PINS`, with no disk read. `cll`'s
`setdefault` does not override an explicit `rr=None`, and `run_classify` looks `run_rulings_text` up as a global at
call time:
```python
dflt_ = []
saved_rt_ = run_rulings_text
try:
    globals()["run_rulings_text"] = lambda p: dflt_.append(repo_rel(p))  # returns None
    t_ = cll(pins=pq, pin83=p83, rr=None) + ["default " + s for s in dflt_]
finally:
    globals()["run_rulings_text"] = saved_rt_
case("classify: with no rr the default reader is run_rulings_text", t_,
     sorted(["classified", "default " + RUN_RULINGS]))
```
Add X1 and X3 as disarm legs, and add a restore case like U10.

## Info

### R6-IN-01: U8 shows that the `rr` seam is called, not that the run rulings are "not from disk"; a fallback to the disk reader survives

**File:** `86-PREREG-CHECK.py.txt:2371-2379` (U8) and `:1029`.

**Issue:** X2 (`... or run_rulings_text(run_rulings)`) keeps `151/151`. In the probe process it touches the real
`PH86/86-RUN-RULINGS.md` path 4 times (`DISK X2 ... real_path=4`; the base is `real_path=0`). Today the file is absent,
so nothing is read. Once the run rulings are committed, the self-test would read them, and R5-IN-01 would be back with
U8 still ok. Removing `cll`'s `kw.setdefault("rr", ...)` (test-side) has the same effect. That line is guarded only by
the one-shot plan-time count. The case name claims more than it checks.

**Fix:** in the R6-WR-01 rebinding, also run U8's call (`rr=rr_seen`) with the spy installed and want no `default ...`
entries. That kills X2 and the `setdefault` removal without any disk read.

### R6-IN-02: U5..U7 pin that the default table is looked up at call time, not only that it is `SOURCE_PINS`

**File:** `86-PREREG-CHECK.py.txt:2357-2368` and `:681`.

**Issue:** X4 binds `_PINS0 = SOURCE_PINS` at import and uses `_PINS0` as the default. That is the same object, so
production behaviour is identical. It is nevertheless KILLED at `148/151` (U5, U6, U7). The header (`:110-112`) says
"a default other than that table fails a case". A behaviour-preserving refactor to a module-level alias or snapshot
would also fail, so the cases are stricter than the property they name. This is fail-safe, but a future plan could
read it as a regression.

**Fix:** optional. Note in the header that the default must be read from the module global at call time, or accept
the strictness as disclosed.

## Carried items (not worsened by 86-15)

- **R5-IN-02** (pins judged before FROZEN_R resolves). `run_freeze_pass2` is unchanged by C86-G10.
- **R5-IN-04** (`blob_eq` unpinned). `run_freeze_pass2` is unchanged by C86-G10.
- **R5-IN-03** (`co_varnames` guards). 86-15 adds three more of the same form: `fzr`, the `cll` `rr` guard, and U8.
  This is disclosed as agent pick C6. A parameter that became a local only would still fail loudly (TypeError), so
  the class is not worse.
- **Mutant R7** still SURVIVES at `151/151`, as disclosed (T-86-190).

## Agent picks the developer may wish to contest (not ruled)

- **C1** (`rr` seam rather than rewording the header). Reviewed. It closes R5-IN-01, but it adds a production default
  that no case pins (R6-WR-01).
- **C2** (rebinding `SOURCE_PINS` in `try`/`finally`). Reviewed. It is restored on every path, including on
  exceptions, and the sweep claim is true. See R6-IN-02 for the strictness it adds.
- **C3** through **C7**. Reviewed; they raise no question.

**Question for the developer (not ruled):** R6-WR-01 is the R4-WR-01 class a fourth time, now in the seam 86-15 added
to close R5-IN-01. Should it be closed by a further gap plan or carried? The behaviour at these bytes is correct: the
default is `run_rulings_text`, and that function's behaviour is unchanged. What is missing is a committed case that
would catch a regression of the production binding. R6-IN-01 shares the same fix.

---

_Reviewed: 2026-12-15T03:12:34Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
