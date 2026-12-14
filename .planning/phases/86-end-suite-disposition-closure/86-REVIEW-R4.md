---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-14T19:19:58Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 86: Code Review Report, round 4 (gap plan 86-13)

**Reviewed:** 2026-12-14T19:19:58Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The scope was given explicitly, and no git-diff or commit-message fallback was used:
- END72 was reviewed through `git diff 17bc86da6c eccdda2f96` (C86-G7, +18 lines).
- CHECK86 was reviewed through `git diff 17bc86da6c 90d595909f` (C86-G8, +129/-1). The one removed line is the
  `check_record` signature.
- SIT86 is unchanged and was read for context only.

Finding ids use the `R4-` prefix. No file other than this report was written. 86-REVIEW.md, -R2, -R3 and -SIT were not
touched.

**Bytes.** For all three files, the working tree equals HEAD (e54cfe23b4; `git diff --quiet HEAD --` exits 0). The
sha256 values match the 86-13-SUMMARY values:
- END72: `ce4cfd06...a8e0e`
- CHECK86: `24246159...415be`
- SIT86: `147d6a5a...c3c857`

Porcelain was 266 before and after the review.

**Gates.** Each gate was run alone with `./.venv/Scripts/python.exe -B`. Outputs are in
`C:/temp/v72-p86/review86r4/gate-*.txt`.

| Gate | Exit | Result |
|------|------|--------|
| END72 `--self-test` | 0 | `SELF-TEST 106/106` |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 131/131`, 0 FAIL |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED ... is added by 0 commits, needs exactly 1` (fail-closed; no record) |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |

**Probes.** All probes are in `C:/temp/v72-p86/review86r4/`. Each one execs an in-memory copy, and each confirms that
the checker's sha256 is unchanged afterwards.
- `rerun-r3_end72.out` and `rerun-r3_check86.out`: the round-3 probes, run unchanged.
- `r4_check86.py` / `.out`: S3 over the real committed 83 bytes, the `--classify`/freeze pin coverage, and seven mutants.
- `r4_end72.py` / `.out`: old-case preservation for both checkers, built from the 17bc86da6c blobs, and END72
  seam-body mutants.
- `r4_real.py` / `.out`: real values at HEAD.
- `r4_threats.py` / `.out`: an every-row audit of T-86-144..158, parsed from the last `<threat_model>` block.

**Overall.** Each routed fix does what it says on the inputs the plan tested:
- The 83 pin discriminates real bytes: the honest blob passes and the edited blob is REFUSED.
- Every END72 seam identity is pinned.
- `derive_pin_problems` reads the right six files and is clean at HEAD.

No Critical defect was found. Two Warnings remain:
- **R4-WR-01:** the R3-IN-04 enforcement on the production path (`pins=None` reaches `SOURCE_PINS`) is not pinned by
  any committed case. A one-line fail-open edit keeps `SELF-TEST 131/131`. This is the same class as R3-WR-02, moved to
  the new code.
- **R4-WR-02:** T-86-153 is recorded as `mitigate`, but the plan itself calls the freeze-pass-2 gap a chosen limit, and
  nothing orders `--check-record` before `--classify` consumes the record.

### Closure table

| Finding | Status | Probe that shows it |
|---------|--------|---------------------|
| R3-WR-01 (CHECK86 83 baseline has no content pin) | **CLOSED** | The round-3 S3b input now gives `REFUSED ... does not hash to its pin`, `rc 2` (`rerun-r3_check86.out`). That probe's synthetic control S3a is now REFUSED too, so it no longer separates honest from edited input. `r4_check86.out` therefore repeats S3 over the **real** blob (`REAL83_SHA b60cf40b...f22f15`). **T1a** (honest real bytes committed and given) passes both bindings and reaches classification: `INFO GONE79 10050`, `FINDINGS 10071`, `rc 1`. The findings come from the synthetic record, not the binding. **T1b** (one `PASSED` line dropped from the real blob, committed and given) gives `REFUSED ... 83-WREG-END.`, `rc 2`. **T1c** `baseline_pin_refusal` over the real blob gives `None`. `baseline_pin_refusal` is called at `:979`, after `baseline_refusal` (`:975`) and before `texts` (`:983-986`), `frozen_pins` (`:987`) or `final79(base_raw)` (`:989`), so it runs before any pass output is read. Mutant M6 (skip the pin on the default path) is KILLED by three classify cases at `128/137`. |
| R3-WR-02 (END72 only `input_equal` pinned) | **CLOSED** (as routed: identity and `load_env`) | `rerun-r3_end72.out`: the six `SEAM <k> KILLED ['SELF-TEST 105/106']` lines (gov, resolves, touches, def_count, head_equal, selftest) and lines 1-6 (F1..F5, the D3 sweep) are unchanged. The residual is that seam bodies and `run_check`'s env are not pinned (R4-IN-03). |
| R3-IN-04 (`SOURCE_PINS` unenforced) | **PARTIAL** | `REAL_DERIVE_PINS []` at HEAD (`r4_real.out`). On the default path, `check_record` over six tampered sources prints 8 `PROBLEM P86.pin` lines: 6 derivation and 2 `sources`. However, mutants M1 and M2 make that default path fail open and keep every real case at `ok` (R4-WR-01). The pin check also does not run at `--freeze --pass 2` (disclosed) or at `--classify` (not disclosed; R4-WR-02). |

### Other checks

- **`derive_pin_problems` covers all six inputs of `derive_lists`/`derive_red`.** `derive_lists` (`:418-457`) reads
  S76, `72-WREG-EXPECTED.txt`, `scripts/suite_shard_tools.py`, `79-PREREG.json` and `79-WREG-BASELINE.txt`.
  `derive_red` (`:641-650`) reads RR and `72-WREG-EXPECTED.txt`. `DERIVE_SOURCES` (`:182-183`) is exactly those six,
  and every one is in `SOURCE_PINS` (`DERIVE_SOURCES_IN_PINS True`). Two notes:
  - `derive_red` reads through `Src(AT)`, a direct `git show`, not through `gitf`. On the production path both read the
    same commit, so this does not matter.
  - `derived_problems` also reads two input classes that are not pinned: the `expected_gone79` test files at AT
    (`:491`) and `RUN_RULINGS` at AT (`:506`). Neither can sensibly be pinned, and the plan's claim names only
    `derive_lists`/`derive_red`, so the claim is true.
- **Old cases.** `r4_end72.out` runs the 17bc86da6c blob of each checker and the current file in memory:
  - END72: `OLD 98 ... NEW 106`, `MISSING []`.
  - CHECK86: `OLD 120 ... NEW 131`, `MISSING []`.

  The prefix comparison prints False only because the new cases are placed before the trailing interpreter-guard
  cases, as the plan specifies. Both diffs remove no self-test line, so no old case's want or construction changed.
  Old 86-11 `cr_lines` cases now call `check_record` with `pins=None` over synthetic sources and so print extra
  `P86.pin` lines. `cr_lines` filters on `RR + R71-E1 derivation`, so their wants are unaffected.
- **Real values.**
  - `REAL_PIN83_HEAD None`.
  - Every `SOURCE_PINS` entry equals its HEAD blob except `.planning/REQUIREMENTS.md` and `tests/suite_shards.json`.
    This matches A1's "two no longer equal HEAD".
- **A1 freeze-pass-2 disclosure.** `r4_check86.out` T3: `freeze --pass 2` over six off-pin derivation sources prints
  `FREEZE_OK` while `pinprobs 6`. The header and SUMMARY sentence "`--freeze --pass 2` does not run the pin check" is
  accurate. What it omits is in R4-WR-02.
- **Threat register (`r4_threats.out`, ROWS 15, all `mitigate`).** Every cited case name exists verbatim, except the
  six T-86-147 names. Those are built by an f-string loop (`:1087-1090`), so a verbatim search of the source cannot
  find them. They do print `ok` at runtime. T-86-150 and T-86-153 overstate their checks (R4-WR-01, R4-WR-02).
  T-86-146 and T-86-151 rest partly on scratch-only evidence (R4-IN-01).

## Warnings

### R4-WR-01: the R3-IN-04 production path (`pins=None` reaches `SOURCE_PINS`) is pinned by no committed case; a fail-open edit keeps `SELF-TEST 131/131`

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:655`
(`want = SOURCE_PINS if pins is None else pins`) and `:686` (the `check_record` wiring). The self-test cases are at
`:2140-2197`.

**Issue:** Every new derivation case passes an explicit pin map:
- Q2, Q3 and Q4 call `dp(..., pins=pq_bad|pq)`.
- Q5 calls `check_record(..., pins=pq_bad)`.

No committed case exercises `pins=None`, which is the only value the CLI (`main` `:2261/:2263`) and `check_effective`
(`:1243`) ever pass. K6 and K8 in 86-13-SUMMARY disarm the comparison and the append themselves, so they are killed
through the seam. Neither touches the default branch. This is the same class R3-WR-02 found in END72: the seam is
tested, the production binding is not.

**Failure scenario** (`r4_check86.out`; the injected T cases account for the 6 FAILs in each line). In the tampered
leg, all six derivation sources are `b"tampered"` and the default path is taken.

| Mutant | Self-test | FAIL among real cases | Default `derive_pin_problems` (tampered) | `check_record` `P86.pin` lines |
|--------|-----------|------------------------|------------------------------------------|--------------------------------|
| M0 (none) | `131/137` | `[]` | 6 | 8 |
| M1: `if pins is None: return out` in `derive_pin_problems` | `131/137` | `[]` | **0** | **2** |
| M2: `probs += [...] if pins is not None else []` in `check_record` | `131/137` | `[]` | 6 | **2** |

Under M1 or M2, `--check-record` over a record whose RR, S76, `72-WREG-EXPECTED.txt`, `suite_shard_tools.py` or
`79-*` sources were edited before AT reports nothing for them. Every CHECK86 case stays `ok`. T-86-150 ("a derivation
source edited in a commit before AT silently moves an exemption list") names only seam-path cases.

**Fix:** add two cases that take the default. The synthetic sources never hash to the real pins, so the expected
output is fixed:
```python
case("derive: the default pins are the source pin table",
     ["absent derive_pin_problems"] if dp is None
     else sorted(t.split()[0] for t in dp(SYN_FROZEN, seam(bq))), sorted(ds_))
buf_ = io.StringIO()
with contextlib.redirect_stdout(buf_):
    check_record(str(ROOT / RECORD_FILES[0]), SYN_FROZEN, seam(bq),
                 derive=lambda S: sorted((e["id"], e["node"]) for e in rec1["expected_red"]))
case("check-record: the default path reports every off-pin derivation source",
     sorted(x.split()[2] for x in buf_.getvalue().split("\n")
            if x.startswith("PROBLEM P86.pin ") and x.split()[2] in ds_), sorted(ds_))
```
Add disarm legs M1 and M2 to the K matrix. The filter on `ds_` is needed because the 86-04 `sources` check also
emits `P86.pin`, so the sub-id alone cannot tell the two checks apart.

### R4-WR-02: T-86-153 is recorded as `mitigate`, but it is a chosen limit, and the claimed downstream compensation does not gate `--classify`

**File:** `86-13-PLAN.md` T-86-153. CHECK86 header `:87-89`. `run_classify` `:960-1005`; `run_freeze_pass2`
`:1042-1073`.

**Issue:** The plan's A1 and the CHECK86 header both call the freeze-pass-2 gap "a chosen limit (agent pick)". T-86-153
nevertheless carries `mitigate`, with this Mitigation Plan: "Downstream gate only; freeze itself is not checked". The
named checks are Q5, which proves `check_record` runs the pins, and a grep count of `check_effective`'s call. Neither
check enforces that the downstream gate runs before the record is used:
- `run_classify` accepts either record kind as `--prereg` (`binding_refusal` `:914`).
- It runs `baseline_refusal` and `baseline_pin_refusal`.
- It then classifies. It never calls `check_record` or `derive_pin_problems`.

`check_effective` calls `check_record` only for a pass k >= 2 registration in a windows file (`:1268`, `:1242-1243`),
not before `--classify`.

**Failure scenario** (`r4_check86.out`). The honest real 83 blob is committed, and all six derivation sources are off
their pins:
- T2a (pass-1 record): `derive_pin_problems` gives `6`, yet `--classify` proceeds to `FINDINGS 10071`, `rc 1`, with no
  REFUSED and no pin line.
- T2b (pass-2 record): the same, `6` and then `rc 1`.
- T3: `freeze --pass 2` gives `FREEZE_OK` with `pinprobs 6`.

A source edit committed between the pass-1 add commit and FROZEN_R is not limited by FROZEN_R's own path rule, which
judges only that one commit. Such an edit therefore passes the pass-2 freeze, because `derived_problems` re-derives
from the moved sources and agrees with them. `--classify` then accepts the record. Only an `--check-record` run, which
no gate makes mandatory, reports it. This presumption predates 86-13 for `derived_problems` (compare the carried
R3-IN-03). What is new is a `mitigate` row asserting compensation for it. Under CLAUDE.md § Threat models, that row
reads as a control that does not exist.

**Fix:** either of these.
- (a) Change T-86-153 to `accept`, with the rationale already written in A1, and say in the header that `--classify`
  presumes a record `--check-record` has passed.
- (b) Make it a real mitigation. Call `derive_pin_problems(adds[0], gitf)` in `run_classify` directly after
  `baseline_pin_refusal`, refusing with exit 2 on any line. Optionally, also pass `pins` from `main` into
  `run_freeze_pass2` (the opt-in A1 rejected), with plants for both. The `--classify` call would turn the 86-12/86-13
  `run_classify` cases red over synthetic sources unless it gets a `pins` seam like `check_record`'s.

**Question for the developer (not ruled):** is the freeze-pass-2 / `--classify` gap accepted as a limit, or should
`--classify` refuse off-pin derivation sources?

## Info

### R4-IN-01: two pin properties rest only on scratch evidence: the default 83 pin path refusing the real blob, and the values of the five reused derivation pins

**File:** `86-PREREG-CHECK.py.txt:955` and `:146-178`.
**Issue:** `r4_check86.out` shows three mutants that keep `SELF-TEST 131/137` with no real case failing:
- **M3** reverses the default pin (`BASELINE_SHA256[::-1] if pin is None`). This is fail-closed: `pin83(HEAD)` becomes
  REFUSED, so the real `--classify` can never run.
- **M4** moves the RR value in `SOURCE_PINS`.
- **M5** moves the S76 value in `SOURCE_PINS`.

P0 pins the 83 constant and Q1 pins only the new `79-PREREG.json` value. The other five derivation-pin values (RR,
`72-WREG-EXPECTED`, S76, `suite_shard_tools.py`, `79-WREG-BASELINE`) have no value case. T-86-146 (the genuine record
must not be refused) and T-86-151 cite `REAL_PIN83_*` and `PINS6 EQUAL`, which are scratch lines in `$SP/86-13-*`, the
same class as the carried R3-IN-05. The self-test makes no git call by design, so M3 cannot be pinned from inside it.
The five values could be.
**Fix:** add one Q1-style value case listing all six derivation pins. Note in the threat rows that the default-pin
positive control is the real-value run, not a committed case.

### R4-IN-02: CHECK86 header and SUMMARY say the other ten `SOURCE_PINS` entries "pin files no CHECK86 path reads"; two are read

**File:** `86-PREREG-CHECK.py.txt:89-91`; 86-13-SUMMARY.md § Agent picks A1, second consequence.
**Issue:** Two of the ten files are read:
- CLASS72 is read by `load72` (`:251-254`).
- `tests/suite_shards.json` is read at AT by `record_problems` (`:589`), by `check_rerun` (`:1159`) and through
  `sources` / `frozen_pins`.

Both are pinned by other means (`CLASS72_SHA256`, and the record's `sources` list). The plan's A1 says this, but the
committed header line drops the qualification. No behaviour is affected.
**Fix:** at the next edit, word it as "pin files that are not read through this table (CLASS72 by CLASS72_SHA256,
suite_shards.json by the record's sources)".

### R4-IN-03: END72 "pinned by self-test" covers seam identity and `load_env` only; seam bodies and `run_check`'s env are not exercised

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:30-34`, `:168-182` and `:643-648`.
**Issue:** In `r4_end72.out`, each of these mutants keeps `SELF-TEST 106/106`:
- `gov_changed` body made `return False` (B1).
- `head_equal` made `return True` (B2).
- `commit_touches` made `return True` (B3).
- `run_check` setting `env["gov"] = lambda: False` after `load_env()` (B4).

The 86-13 header says "checks it is the real function", which is literally true, so this is not an untrue claim.
However, "the live seams of --check ... pinned" stops at `load_env`. The real-git bodies are the carried R3-IN-05 class.
Separately, the T-86-147 case names exist only at runtime (an f-string loop), so a verbatim grep audit of the source
cannot find them.
**Fix:** none required now. Narrow the wording, or add a `run_check` seam that the self-test can drive. Optionally
spell the six names literally.

### R4-IN-04: `P86.pin` is shared by two different checks

**File:** `86-PREREG-CHECK.py.txt:588` (`sources` pins, 86-04) and `:686` (derivation pins, 86-13).
**Issue:** Agent pick A1 reuses the sub-id. A `PROBLEM P86.pin` line does not say whether a record-declared source or
a checker-pinned derivation source moved. That is why R4-WR-01's fix has to filter on the path. The messages differ
only in the path.
**Fix:** none required. If a new sub-id is acceptable, `P86.derive_pin` would make the two separable.

## Agent picks the developer may wish to contest (not ruled)

- **A1, freeze pass 2.** Leaving `--freeze --pass 2` without the pin check was chosen because a default-on check would
  turn the synthetic freeze cases red. The cheap opt-in alternative (`pins` passed only by `main`) was rejected without
  a stated cost. Should freeze pass 2, and `--classify`, run the check? See R4-WR-02. (not ruled)
- **A1, enforce rather than delete.** Enforcing makes any later legitimate edit to RR, S76, `72-WREG-EXPECTED.txt`,
  `suite_shard_tools.py` or the 79 files fail closed until a plan re-pins CHECK86. `suite_shard_tools.py` is a script a
  fix plan could plausibly touch before the v7.2 freeze. Is that the intended cost? (not ruled)
- **A1, sub-id.** Reusing `P86.pin` for the derivation pins (R4-IN-04). (not ruled)
- **A1, new pin.** Pinning `79-PREREG.json`, a file the developer's ruling did not name. (not ruled)
- **A2, separate helper.** `baseline_refusal` alone is no longer a complete binding, and any future caller must call
  both functions. Today `run_classify` is the only caller. (not ruled)
- **A4.** Adding CDEND-03 to `requirements-contributed`, which the orchestrator did not name. (not ruled)

A3 (S8 as a new case, W5 left unchanged) and A5 (one checker per commit) were reviewed and raise no question.

---

_Reviewed: 2026-12-14T19:19:58Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
