---
phase: 86-end-suite-disposition-closure
reviewed: 2026-12-14T18:09:45Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - .planning/v7.2-END-DISPOSITION-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt
  - .planning/phases/86-end-suite-disposition-closure/86-SITTING-CHECK.py.txt
findings:
  critical: 0
  warning: 2
  info: 5
  total: 7
status: issues_found
---

# Phase 86: Code Review Report, round 3 (gap plans 86-10, 86-11, 86-12)

**Reviewed:** 2026-12-14T18:09:45Z
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The scope was given explicitly. No git-diff or commit-message fallback was used.
- END72 (`.planning/v7.2-END-DISPOSITION-CHECK.py.txt`) was changed by 86-10 at C86-G4 265f541c7c.
- CHECK86 (`86-PREREG-CHECK.py.txt`) was changed by 86-11 at C86-G5 d6c068d5be and by 86-12 at C86-G6 c40b3a2800.
- SIT86 (`86-SITTING-CHECK.py.txt`) is unchanged. It was included only to confirm its gates.

The diff base is `8d30bd08a0..HEAD`, with HEAD at adf7931412. Finding ids use the `R3-` prefix. No file other than this
report was written, and 86-REVIEW.md, 86-REVIEW-R2.md and 86-REVIEW-SIT.md were not touched.

**Bytes.** For all three files, the working tree equals HEAD (`git diff --quiet HEAD --` exits 0). The sha256 values
match what was expected:
- END72: `31032086...e37e8f`
- CHECK86: `35db81a0...0d70c74`
- SIT86: `147d6a5a...c3c857`

**Gates.** Each gate was run one at a time with `./.venv/Scripts/python.exe -B`. Outputs are under
`C:/temp/v72-p86/review86r3/gate-*.txt`.

| Gate | Exit | Result |
|------|------|--------|
| END72 `--self-test` | 0 | `SELF-TEST 98/98`, 0 FAIL |
| END72 `--rehearse` | 0 | `REHEARSE_OK` |
| CHECK86 `--self-test` | 0 | `SELF-TEST 120/120`, 0 FAIL |
| CHECK86 `--check-record PH/86-PREREG.json` | 2 | `REFUSED ... is added by 0 commits, needs exactly 1` (fail-closed; no record is committed) |
| SIT86 `--self-test` | 0 | `SELF-TEST 80/80` |
| SIT86 `--check-record PH/86-SITTING-RULINGS.md --packet PH/86-SITTING-PACKET.md --rev 25d5251c83ef3b8f4fce0fdaf38b250fc1d8a36b` (the command in 86-12-PLAN.md) | 0 | `UNRULED 0`, `PROBLEMS 0` |

**Re-runs of the gap plans' evidence.** All probes ran in memory. Outputs are next to the scripts in `review86r3/`.
- `86-10-r2probe.py` is byte-equal to `86-10-post-r2.txt` (`R2PROBE_SAME`).
- `review86r2/r2_check86.py` (`rerun-r2_check86.out`) differs from `86-11-post-r2.txt` in one line only:
  `REAL SELF-TEST 122/136` against `117/131`. The difference is the five 86-12 cases. Every Q line is unchanged.
- `86-12-real.py` is byte-equal to `86-12-real.txt` (`REAL12_SAME`).

**New probes:**
- `r3_end72.py` / `.out`
- `r3_check86.py` / `.out`
- `r3_threats.py` / `.out`: an every-row audit of T-86-112..143.
- `r3_unicode_digit.out`

**Overall.** The three gap plans close what they were routed to close. No new Critical defect was found:
- An all-six pass now floors the decision.
- The header grammar is strict for ASCII input.
- A pass-1 record can no longer self-declare a red through its scope.
- `--classify` no longer reads a caller-chosen baseline file.

Two Warnings remain:
- **R3-WR-01:** the R2-WR-03 binding ties the baseline to whatever `83-WREG-END.txt` bytes are committed at the
  record's add commit. Those bytes have no content pin, so a committed edit before the add commit still suppresses
  `P86.gone_unregistered` without any report.
- **R3-WR-02:** the 86-10 header comment says the live seams are "pinned by self-test", and the SUMMARY says the
  LIVE_SEAMS are pinned. Only `input_equal` is pinned. Each of the other six live seams can be replaced by a
  constant, and the self-test stays at 98/98.

### Closure table

| Finding | Status | Probe that shows it |
|---------|--------|---------------------|
| R2-CR-01 (END72, a partial pass 3 revives a pass-1 PASSED) | **CLOSED** | `rerun-86-10-r2probe.out`: `E1 ... ['END.test_not_passed'] []` and `E1b ... ['END.test_not_passed'] []`. E1c (pass-2 FAILED kept) and E1d (partial pass 3 PASSED decides) are correct. New legs in `r3_end72.out`: F1 (two all-six passes, the node only in the lower one) and F2 (a partial pass 2 PASSED under an all-six pass 3) both give `['END.test_not_passed'] []`. F5 (a partial pass 3 interleaved between pass-2 headers) decides from pass 3. Self-test case N1 `latest pass: a partial pass 3 does not revive a pass-1 PASSED over an all-six pass 2` is present and `ok`. |
| R2-CR-02 (CHECK86, a pass-1 record self-declares a red through a non-`pass-1` scope) | **CLOSED** | `rerun-r2_check86.out`: Q1 gives `['P86.record']`. Q1b gives `PROBLEMS 2` with `rc 1`, so the RR comparison now fires. Q1c gives `['P86.red_unregistered']`. Q2 gives `['P86.record']`. In `r3_check86.out`, S2a/S2b (explicit `scope: null` in a pass-1 record) give `P86.record` and `P86.red_unregistered`. There is a residual default-scope inconsistency for *pass-2* records, but it is caught by `--check-record` (R3-IN-03). |
| R2-WR-01 (END72 header grammar) | **CLOSED** (ASCII) | In `rerun-86-10-r2probe.out` E3, `pass-0`, `shard-0`, `shard-7`, `pass-02 shard-01` and `uncounted` each give problems 2. `pass-10 shard-6` gives problems 0. Self-test cases H1-H5 are `ok`. One residual is that `\d` accepts non-ASCII digits (R3-IN-01). |
| R2-WR-02 (END72 `input_equal` wiring unpinned) | **CLOSED** for `input_equal` | 86-10 disarms D7/D8 are KILLED, and `E5 ... KILLED 1 SELF-TEST 96/98` and `E5c ... KILLED` are reproduced in `rerun-86-10-r2probe.out`. Self-test cases W4/W5 are present and `ok`. The claim that *all* live seams are pinned is false (R3-WR-02). |
| R2-WR-03 (CHECK86 `--classify --baseline` caller-chosen) | **PARTIAL** | The caller-chosen file is closed. `rerun-86-12-real.out` gives `REAL_BOUND None` over the real file and `REAL_MISSING_ONE REFUSED`, and self-test cases B1/B4 are `ok`. However, the bound bytes are unpinned commit-relative content. In `r3_check86.out` S3b, `83-WREG-END.txt` is edited before the add commit to drop one gone node and the same bytes are passed. There is no REFUSED, the `test_gone_in_79 ... not registered gone` finding of control S3a disappears, and `INFO GONE79` goes from 2 to 1. S3c, `baseline_refusal` over the edited blob, returns `None`. `SHA_PIN_83_IN_SOURCE 0`. See R3-WR-01. |
| R2-IN-02 (two copies of the pass-2 path rule) | **CLOSED** | `split("\t")[1:]` occurs once, in `pass2_touched` (`:504`), with call sites `:597` and `:1003`. Self-test case `pass-2: the touched-path helper reads both sides of a rename` is `ok`. 86-11 disarm D6 is KILLED by three cases. The T-86-96 annotation is in 86-11-SUMMARY.md. |

### Ruled limits (noted, not re-reported)

None of these was made worse by the round-2 fixes:
- **R86-G01:** a node absent from a *partial* later pass keeps its earlier outcome. Since 86-10, that earlier outcome
  is floored at the highest all-six pass K >= 2. This includes a partial pass 3 that re-ran the node's own shard and
  did not collect it.
- **R86-G02:** `predictions.new79` is not re-derived, and the entry `shard` field is not judged.
- **R86-R2-G01:** `--classify` reads `83-WREG-END.txt`, and `expected_gone79` reads `79-WREG-BASELINE.txt`. This is
  the disclosed two-file difference, accepted as T-86-139.
- **Carried:** R2-IN-01 and R2-IN-03. Their probe lines Q4 and Q5 are unchanged.

### D3 disclosure in 86-10-SUMMARY.md: accurate

The disclosure states that D3 (removing `k >= 2 and `) survives the self-test and is observable only on an all-six
pass 1 over a pass-0 outcome. That is accurate:
- `r3_end72.out` shows `D3 self-test SURVIVED ['SELF-TEST 98/98']`.
- An exhaustive sweep of 259 records, built from up to three of seven blocks (pre-header outcome, malformed header,
  all-six/partial pass 1, all-six/partial pass 2), differs between the real code and D3 in 7 records. In all 7,
  **both** sides already carry `END.node_record`. D3 therefore changes NODEPASS text only on inputs that `--check`
  already fails.
- Since 86-10, a pass-0 outcome can arise only from an outcome line before any header or after a malformed header.
- The summary's sentence that no self-test case pins `k >= 2` against an all-six pass 1 over a pass-0 outcome is
  correct.
- The in-file D3 role comment ("nothing indexes ran, so no header, no KeyError") is also correct, because the new
  rule never indexes `ran`.

### Threat register T-86-112..143 (every row, `r3_threats.out`, ROWS 32)

The audit covered 31 `mitigate` rows and 1 `accept` row (T-86-139, accepted by the developer's R86-R2-G01
selection). Every self-test case name cited in a mitigate row exists verbatim in the committed END72 or CHECK86. The
credential test `test_no_real_credential_or_key_material_in_the_repository` exists at
`tests/test_aa4_suite_credential_sweep.py:351`.

The process rows name runnable commands with assertions, which the CLAUDE.md rule allows:
- T-86-118..122
- T-86-130..133
- T-86-140..143

The disarm evidence ("KILLED") lives in scratch files under `C:/temp/v72-p86/`. In every row, the committed self-test
case that the disarm kills is also named.

Two rows rest only on scratch probes outside the tree, with no committed regression check (R3-IN-05):
- T-86-117 names only `review86r2/r2_wr04_seam.py ... SEAM_SAME`.
- T-86-129 names only `$SP/86-09-real.py ... REAL_SAME`.

Two rows overstate what their named check enforces:
- **T-86-116** pins `input_equal` only (R3-WR-02).
- **T-86-134** names the byte comparison against the committed blob. That holds against a caller-chosen file, but not
  against a committed edit made before the add commit (R3-WR-01).

## Warnings

### R3-WR-01: CHECK86 `--classify` baseline is bound to unpinned commit-relative bytes; a committed edit of `83-WREG-END.txt` before the add commit still suppresses `P86.gone_unregistered`

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:156` (`BASELINE_REL`), `:894-902`
(`baseline_refusal`), `:919-921` (`run_classify`)

**Issue:** `baseline_refusal` compares the `--baseline` bytes with `gitf["show"](adds[0], BASELINE_REL)`. Nothing pins
what that blob is:
- No sha256 for `83-WREG-END.txt` appears anywhere in CHECK86 (`SHA_PIN_83_IN_SOURCE 0`) or in any `*.py`, `*.txt` or
  `*.json` file in the repository.
- `record_problems` never reads the file (S3d).
- The record's `sources` list does not have to name it.

The file was committed once, at 49616e7869 (83-08), and its sha256 is `b60cf40b...2f15`. 86-12 measured exactly that
value (Step 0 `BASE83 ... EQUAL`, `REAL_BASELINE ... b60cf40b...`) but did not encode it.

`run_freeze` limits only the *add* commit to the two record files. An earlier commit that removes a gone node from
`83-WREG-END.txt` therefore moves the bound baseline with it. Probe S3b in `r3_check86.out` shows the result:
- The binding passes, with no REFUSED.
- The `test_gone_in_79 ... not registered gone` finding of control S3a is gone.
- `INFO GONE79` goes from 2 to 1.

With `predictions.gone79` set to match, `--classify` gives no gone finding. This is the T-86-134 threat ("omits a
removed node, suppresses `P86.gone_unregistered`"), now reached through a commit instead of a CLI path. R86-R2-G01
selected the file and the commit. It did not rule out a content pin.

**Fix:** pin the blob, in the same style as `CLASS72_SHA256`:
```python
BASELINE_REL = PH83 + "/83-WREG-END.txt"
BASELINE_SHA256 = "b60cf40bfd01a334ba7d57295b19edda047501e130cd0605eaef99391fb22f15"
...
    if sha_bytes(blob) != BASELINE_SHA256:
        return f"REFUSED {BASELINE_REL} at {at} does not hash to its pin"
```
Add the plant `classify: an edited committed v7.1 end-suite record is refused`, which wants `REFUSED`. Use the S3b
input.

**Question for the developer (not ruled):** should the 83 baseline carry a content pin? Note R3-IN-04: the existing
`SOURCE_PINS` constants have not been enforced since 86-09.

### R3-WR-02: END72 says the live seams are "pinned by self-test"; only `input_equal` is, and each of the other six live seams can be stubbed fail-open with `SELF-TEST 98/98`

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:30` (header: "The live seams of --check are the module
constant LIVE_SEAMS (input_equal is head_equal), applied by load_env and pinned by self-test"), `:382-384`
(`LIVE_SEAMS`), self-test `:1073-1080`. Also 86-10-SUMMARY.md line 34: "two executable self-test cases pin them".

**Issue:** W4 checks only `LIVE_SEAMS["input_equal"] is head_equal`. W5 checks only that `load_env` applies
`input_equal`. In `r3_end72.out`, each of the following edits to `LIVE_SEAMS` leaves the self-test at
`SELF-TEST 98/98` (SURVIVED):
- `gov=lambda: False`
- `resolves=lambda: True`
- `touches=lambda: True`
- `def_count=lambda: 1`
- `head_equal=lambda: True`
- `selftest=lambda: ''`

Several of these are fail-open: governance changes are hidden, and the evidence checks for resolve, touch, def and
HEAD-equal pass. This is the same class of gap R2-WR-02 found for `input_equal`, and the 86-10 text now claims it is
closed for all seams. The gap itself predates 86-10. What is new is the claim of coverage.

**Fix:** pin the whole map in one case:
```python
want = dict(gov=gov_changed, resolves=git_resolves, touches=commit_touches,
            def_count=def_count, head_equal=head_equal, selftest=run_selftest,
            input_equal=head_equal)
flag("inputs: every live seam is the real function",
     " ".join(k for k in sorted(want) if LIVE_SEAMS.get(k) is not want[k]) or "all", "all")
```
Also extend W5 to compare every key of `load_env(read=...)` against `LIVE_SEAMS`. Alternatively, narrow the comment
and the SUMMARY sentence to "input_equal is pinned by self-test".

## Info

### R3-IN-01: END72 `RUN_RE` `\d` matches non-ASCII digits

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:246`
**Issue:** With a `str` pattern, `\d` is Unicode. `# run: pass-1\u0663 shard-2` matches as pass 13, and
`pass-2\uff10` matches as pass 20 (`r3_unicode_digit.out`). 86-10 wanted "no other form" to be accepted. Exposure is
low, because the node record is produced by tooling.
**Fix:** `re.compile(r"^# run: pass-([1-9][0-9]*) shard-([1-6])$")`, or pass `re.ASCII`.

### R3-IN-02: END72 accepts duplicate `(pass, shard)` headers and arbitrary pass numbers without report

**File:** `.planning/v7.2-END-DISPOSITION-CHECK.py.txt:262-269`
**Issue:**
- Two `# run: pass-2 shard-1` blocks give `problems 0` (F4).
- Pass numbers need not be contiguous. A lone partial `pass-5` after an all-six pass 1 decides the node: F3 gives
  `[] [... PASS 5 PASSED]`.
- Nothing ties a pass K >= 2 in the node record to a registered re-run, such as CHECK86's
  `86-RERUN-PASS{k}.json` or `COUNTED pass-k`.

Each of these needs a node record that tooling would not write, and `END.input_stale` covers uncommitted edits.
**Fix:** report a repeated `(pass, shard)` header as `END.node_record`. Optionally, report a pass K >= 2 whose
predecessor K-1 has no header.

### R3-IN-03: CHECK86 `classify83` defaults a missing scope to `pass-1` in a pass-2 record, which `record_problems` rejects

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:752-756` against `:545-549`
**Issue:** `r3_check86.out` shows two cases where `--classify` disagrees with the record gate:
- **S1a/S1b:** a pass-2 record with an unscoped self-declared red gets `P86.record` from `record_problems`, but
  `--classify` counts the red as PRE.
- **S1c:** a self-declared `pass-1`-scoped red in a pass-2 record is also PRE in `--classify`.

Both are caught by `--check-record`, because `check_record` puts the red into the RR + R71-E1 comparison. So the
paired gates are sound. However, `--classify` alone still trusts the record. 86-11-SUMMARY says "`--classify` stops
treating it as an exemption", which is true for pass-1 records only.
**Fix:** in `classify83`, use `e.get("scope")` with no default for pass-2 records. Or state in the header comment that
`--classify` presumes a record that `--check-record` has passed.

### R3-IN-04: CHECK86 `SOURCE_PINS` is a dead constant since 86-09 (outside this round's diff)

**File:** `.planning/phases/86-end-suite-disposition-closure/86-PREREG-CHECK.py.txt:131-154`
**Issue:** `SOURCE_PINS` is used twice: once at its definition and once in the self-test builder (`:1325`). The
enforcing line `if sha_file(rel) != SOURCE_PINS[rel]` was removed with `rederive` by 86-09 (C86-G3 080bc2f136,
`git log -S`).

As a result, `derive_red` and `derive_lists` read RR, `72-WREG-EXPECTED.txt`, S76, `79-WREG-BASELINE.txt` and
`79-PREREG.json` at AT with no content pin. Each derivation is only as strong as the commit history before AT, which
is the same gap as R3-WR-01. The 86-09 header discloses that `rederive` was deleted, but it does not say that the
pins became unenforced. The change is outside the round-3 diff, so it is reported as Info.
**Fix:** either enforce `SOURCE_PINS` at AT inside `derive_lists`/`derive_red`, or delete the constant and disclose.
**Question (not ruled):** route or carry?

### R3-IN-05: T-86-117 and T-86-129 name only scratch probes outside the tree

**File:** `86-10-PLAN.md` T-86-117, `86-11-PLAN.md` T-86-129
**Issue:**
- T-86-117's named check is `review86r2/r2_wr04_seam.py` with `cmp` giving `SEAM_SAME`.
- T-86-129's named check is `$SP/86-09-real.py` with `REAL_SAME`.

Both files live under `C:/temp/v72-p86/`, not in the repository. They are runnable commands, so they meet the letter
of CLAUDE.md § Threat models as plan-time evidence. They are not regression gates: deleting the scratch directory
removes the only check, and no committed self-test exercises the real-git `head_equal` wiring or the real-source
derivation. This is the same observation R2-WR-02 made about `86-07-inputs.py`.
**Fix:** none required now. Note in the next record that cites these threats that their evidence is one-off.

---

_Reviewed: 2026-12-14T18:09:45Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
