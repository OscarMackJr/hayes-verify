---
phase: 27-certification-the-closing-review-gate
reviewed: 2026-09-27T00:31:23Z
depth: deep
diff_base: 1461aa8f03
head: e5c18ed60b
files_reviewed: 4
files_reviewed_list:
  - tests/test_demo1a_certification_gate_record.py
  - tests/test_demo1a_phase27_governance.py
  - docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json
  - .planning/phases/27-certification-the-closing-review-gate/27-RED-OBSERVATIONS.md
findings:
  critical: 1
  warning: 3
  info: 3
  total: 7
status: issues_found
---

# Phase 27: Gap-Closure Confirmation Review, Round 3 (plan 27-18)

**Reviewed:** 2026-09-27T00:31:23Z
**Depth:** deep
**Files Reviewed:** 4 (diff `1461aa8f03..e5c18ed60b`, test surface only changed in `d0976aa056`/`99ea58d20e`)
**Status:** issues_found

This is a new file. `27-REVIEW.md` (CR-/WR-/IN-) and `27-REVIEW-GAPCLOSURE.md` (GC-) are unchanged
and their ids keep their meaning. Every finding here uses the GC2- prefix.

## Summary

This round re-attacks every round-2 finding against HEAD `e5c18ed60b`, without relying on
`27-18-SUMMARY.md`. It also hunts for new fail-opens in the 27-18 additions:
- `_certifying_run_provenance_problems`
- `_ledger_binding_problems`
- `_classification_label_problems`
- `_prediction_section_problems` / `_prediction_text_problems`
- the pinned DEMO-0 fresh-index test

All probing ran in memory from scratch scripts in the session scratchpad (outside the repository):
- `gc3_repro.py` for the new legs;
- `gc3_round2_legs.py`, which re-runs round 2's `gc_repro.py` A/A2/B/B2/D and `gc_repro2.py`
  against the new helpers.

Nothing in the repository was written. `evidence/` is absent. The porcelain count is 265 before and
after. Each file passes when run on its own through
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`:

| File | Result |
|------|--------|
| gate record | 54 passed |
| phase-27 governance | 12 passed |

**Round-2 outcome.** These are closed:
- GC-WR-01
- GC-IN-02
- the suite (`run_head` / `measured_at_head`) half of GC-CR-01

Each round-2 repro leg now produces named problems:

| Leg | Provenance problems |
|-----|---------------------|
| `run_head` = 074858bff6 | 3 |
| `run_head` = f8d913d32d | 3 |
| `gc_repro2` full transplant | 14 |
| label swap | fires |
| `ANYTHING` | fires |
| `gc_repro` [D] | fires |

**New Critical.** The replay half of GC-CR-01 is reopened by GC2-CR-01. The ledger binding checks
that the value is a substring between backticks, so a one-character token such as `0` satisfies
it. With that, the superseded pre-fix f8d913d32d replay record passes every check with the ledger
byte-for-byte unchanged:
- all six measurement-side helpers;
- the inline assertions of the replay test.

The same weakness makes the new prediction binding near-vacuous (GC2-WR-01). The new DEMO-0
negative control is not load-bearing in general: it depends on one stray CRLF working-tree copy
(GC2-WR-03).

**Out of scope.** The disclosed accepted limit T-27-124 is not re-reported: a coordinated rewrite of
the ledger at HEAD, and working-tree state that cannot be proven. GC2-CR-01 needs **no** ledger
edit.

**Rulings respected.** Nothing below recommends reverting anything R27-01..R27-04 or the CERT
checkpoint ruled. No recorded ruling is re-ruled, questioned or edited.

## Round-2 dispositions (27-REVIEW-GAPCLOSURE.md)

| Id | Disposition | Re-attack evidence |
|----|-------------|--------------------|
| GC-CR-01 | PARTIALLY CLOSED | **Suite half: CLOSED.** `_suite_leg` (`gate_record.py:3251-3291`) requires `run_head` and `measured_at_head` to each descend from `certifying_commit`, be reachable from HEAD, and have an empty `git diff` over the 25 digested paths. Each must also appear in backticks in its ledger section. Re-run of `gc_repro.py` [A]/[A2] and `gc_repro2.py`: 3, 3 and 14 provenance problems. **Replay half: OPEN** through GC2-CR-01. The transplant from test leg 10 is caught only because it keeps the old canonical digests. With trivial tokens, the same pre-fix replay passes. |
| GC-WR-01 | CLOSED | `_classification_label_problems` (`:3435-3478`) compares each code with the certification's `failure_id`. It also pins the window id to PENDING and rejects extra keys. [B] swap and [B2] `ANYTHING` both fire, and the certification has no duplicate `node_id`. A skipped `DI-26-06-TIMEOUT` or unknown node remains covered by `_measurement_problems`'s own prefix and non-fixed branches. |
| GC-WR-02 | PARTIALLY CLOSED | The fix as written is applied. The section is read at `prediction_commit` and must be absent at `^`. The [D] leg fires. Two gaps remain. The membership test accepts any code-span token and any subset (GC2-WR-01). Prediction vs outcome is never compared (GC2-WR-02). |
| GC-IN-01 | CARRIED | By design. `tests/test_demo1a_certification_replay.py` is unchanged in this diff. |
| GC-IN-02 | CLOSED | `:3378-3386` asserts `replay.exit_line == "EXIT=0"` and derives `full_suite.exit_line` from `failed`. Both planted legs fire. Residual: `failed=None` raises (GC2-IN-01). |
| GC-IN-03 | OBSERVATION (ruled item) | Still true: an extra `failure_assertion_lines` entry gives `[]` from both `_measurement_problems` and the label check. Left to the developer, as before. |
| GC-IN-04 | CARRIED | By design. Unchanged. |
| GC-IN-05 | CARRIED | By design. Unchanged. |
| GC-IN-06 | CARRIED | By design. Unchanged. |
| GC-IN-07 | OBSERVATION (ruled items) | Unchanged. Point (3), a `next(...)` with no default, is now also repeated in the new `test_the_label_check_fires_on_a_swapped_or_invented_label` (`:3729-3730`). |
| GC-IN-08 | CARRIED | By design. Unchanged. |
| Round-1 WR-08 | PARTIALLY CLOSED / CARRIED | The pinned half is added as `test_the_pinned_demo0_check_holds_under_a_fresh_index_and_is_load_bearing`. Its real-index leg uses `--no-optional-locks` plus a before/after byte compare of the index, and no write to the real index was observed. Its negative control is environment-dependent (GC2-WR-03). The ambient `test_no_demo0_artifact_has_changed_since_v3_0` is CARRIED by design. |
| Round-1 WR-09 (clean-run half) | CARRIED | By design. |
| Round-1 IN-01..05, IN-07 | CARRIED | By design. None of the files involved changed in this diff. |

## Narrative Findings (AI reviewer)

## Critical Issues

### GC2-CR-01: The ledger binding matches any backticked token, so the superseded pre-fix replay passes every check without a ledger edit

**File:** `tests/test_demo1a_certification_gate_record.py:3417-3430` (`_ledger_binding_problems`, the per-scenario loop); `:3353-3376` (run-id window); `:3661-3679` (leg 10, which misses this)

**Issue:** The binding test is `f"`{value}`" in replay_section`, which is a plain substring test. It
has two problems:
- **Short values match.** The 27-16 Task 3 section contains code spans such as `` `0` ``,
  `` `1` ``, `` `3` ``, `` `False` ``, `` `4041` `` and `` `M` ``.
- **Values between code spans match too.** The text between the closing backtick of one span and
  the opening backtick of the next also matches, for example `` ` -> ` `` or `` ` and ` ``.

Nothing else constrains the replay's run-specific fields:
- `replayed_canonical_sha256` is never required to be 64 hex characters.
- `sealed_path_under_run_output_root` is never required to equal `f"{run_id}/package.json"`.
- `replay.sealed_file_sha256` is never compared with the scenarios.
- `run_id` is checked only against a time window, and is not bound to the ledger.

`_replay_output_problems` checks the stripped digests, not the canonical ones. Those are identical
for any run that reproduces.

**Reproduced (`gc3_repro.py` [A]; in memory; the ledger at HEAD is byte-unchanged):**
1. Load `replay` from the superseded measurement at `92176e20b2`: the unfixed f8d913d32d driver,
   with run ids `RUN-20260925T2100..Z`.
2. For each scenario, set:
   - `run_id` to `RUN-20260926T194800Z-00000000`, which falls inside
     [ct(85ffebb1a9), ct(1be633926d));
   - `sealed_path_under_run_output_root` to `"0"`;
   - `replayed_canonical_sha256` to `"0"`.
3. Recompute `output_sha256`, and substitute the result into a deep copy of the committed
   measurement.

Result: `_measurement_problems`, `_recertification_measurement_problems`,
`_certifying_run_provenance_problems`, `_replay_output_problems`, `_classification_label_problems`,
`_prediction_text_problems`, and the inline assertions of
`test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` report **0 problems
in total**. The tokens `"False"`, `"265"` and `"EXIT=0"` each also give `[]` from the provenance
helper.

This is exactly the class GC-CR-01's replay leg describes, and that 27-18 leg 10 claims to close:
a replay record not produced at the re-certified tree is accepted. It needs no ledger rewrite, so it
is outside T-27-124.

**Fix** (additive; reverts nothing ruled):
```python
_CODE_SPAN_RE = re.compile(r"`([^`\n]+)`")

def _code_spans(section: str) -> set[str]:
    return set(_CODE_SPAN_RE.findall(section))

# in _ledger_binding_problems, per scenario:
run_id = scenario.get("run_id", "")
if sealed_path != f"{run_id}/package.json":
    problems.append(f"sealed_path {sealed_path!r} is not '{run_id}/package.json'")
if not re.fullmatch(r"[0-9a-f]{64}", canonical_sha or ""):
    problems.append(f"replayed_canonical_sha256 {canonical_sha!r} is not a sha256")
row = f"| `{sealed_path}` | `{canonical_sha}` |"
if replay_section is None or row not in replay_section.splitlines():
    problems.append(f"{sealed_path!r}/{canonical_sha!r}: no ledger sealed-file table row")
# and: replay["sealed_file_sha256"] == [{golden_path, sealed_path, sha256} per scenario]
```
Use `_code_spans(...)` set membership, not substring, for `run_head` and `measured_at_head` too. Add
a negative-control leg that reproduces `gc3_repro.py` [A] exactly.

## Warnings

### GC2-WR-01: The prediction binding accepts any code-span token, and any subset of the predicted node ids

**File:** `tests/test_demo1a_certification_gate_record.py:3506-3537` (`_prediction_section_problems`)

**Issue:** The same substring-in-backticks test as GC2-CR-01. The `## 27-15 Task 1` section contains
`` `0` ``, `` `265` ``, `` `False` `` and many other short spans. It also contains the text between
spans. As a result:
- `head_at_task1` can be any such token;
- `predicted_summary_line` can be any such token;
- each `expected_failed_node_ids` entry can be any such token;
- the list only has to be non-empty and a subset.

Only `predicted_window_assertion_line` is strict, because it is checked with its
`PREDICTED WINDOW ASSERTION LINE = ` prefix. `di_26_06_timeout_may_appear` is checked only when it
is `true`, and `expected_passed_not_smaller` is never read.

**Reproduced (`gc3_repro.py` [B], [D]):**
- [B] Set `head_at_task1="0"`, `predicted_summary_line="265"`,
  `expected_failed_node_ids=["False"]` and `di_26_06_timeout_may_appear=False`. Every check reports
  0 problems.
- [D] Keep only the first of the three predicted node ids. The result is `[]`.

**Fix:** match against `_code_spans(section)` as a set. Require `head_at_task1` to be 40 hex
characters. Require `predicted_summary_line` to match `_SUMMARY_LINE_RE`. Require the record's
`expected_failed_node_ids` to equal, in order, the numbered node-id list parsed from the section
(`^\s+\d+\. `(tests/[^`]+)`$`). Check `di_26_06_timeout_may_appear` both ways. Add planted legs for
[B] and [D].

### GC2-WR-02: Nothing compares the pre-registered prediction with the measured outcome

**File:** `tests/test_demo1a_certification_gate_record.py:3481-3565`; `_measurement_problems` `:893-1059`

**Issue:** The 27-18 checks prove only that the prediction text was committed before the run. No
test compares the prediction with the result:
- `predicted_summary_line` against `full_suite.summary_line`;
- `expected_failed_node_ids` against the set of `full_suite.failed_node_ids`, allowing
  `DI-26-06-TIMEOUT` extras only when `di_26_06_timeout_may_appear` is true.

The ledger's "matches 27-15 prediction exactly" (27-16 Task 1) is prose only. R27-03 (1)'s ruled
text also says "the repeated certifying run will read 3 failed (DI-26-01, DI-26-02, that window
test)". Enforcing that is an application of the ruling, not a revert.

**Reproduced (`gc3_repro.py` [C]):** set `summary_line` to
`3 failed, 3990 passed, 1 skipped in 4266.66s (1:11:06)` and `passed` to 3990, against a
prediction of 4041. All six helpers report 0 problems. The v3.0 bar (≥ 2481) still holds.

**Fix:** add `_prediction_outcome_problems(measurement)`:
```python
pred = measurement["preconditions"]["prediction"]
fs = measurement["full_suite"]
if not fs["summary_line"].startswith(pred["predicted_summary_line"] + " in "):
    problems.append("summary_line diverges from the pre-registered prediction")
extra = set(fs["failed_node_ids"]) - set(pred["expected_failed_node_ids"])
if any(measurement["failure_classification"].get(n) != "DI-26-06-TIMEOUT" for n in extra) or (
    extra and not pred.get("di_26_06_timeout_may_appear")
):
    problems.append(f"unpredicted failures {sorted(extra)}")
if set(pred["expected_failed_node_ids"]) - set(fs["failed_node_ids"]):
    problems.append("a predicted failure did not occur")
```
The summary-line leg must allow D27-13's timeout variant (4 failed, and so on) when
`di_26_06_timeout_may_appear` is true. Add a planted-divergence leg.

### GC2-WR-03: The "load-bearing" DEMO-0 control depends on one stray CRLF working-tree file

**File:** `tests/test_demo1a_phase27_governance.py:474-480` (the `autocrlf="false"` leg asserting `!= 0`)

**Issue:** The negative control is meant to prove that the pinned `autocrlf=true` read matters. It
is nonzero only because one working-tree file has line endings that differ from its blob.
`git ls-files --eol generated/demo/demo_0_external_target_criteria.json` gives
`i/lf  w/crlf`, and it is the only CRLF file among the 10 files under `generated/demo` and
`docs/demo`. The blobs are identical: `git -c core.autocrlf=false diff --quiet c197a6f3f2 HEAD --
generated/demo docs/demo` exits **0**.

The effective repository config is `core.autocrlf=false`, from `.git/config` overriding the system
`true`. So each of the following yields an LF copy of that file, and the assertion then goes red
even though nothing in DEMO-0 changed:
- a fresh clone;
- CI;
- re-materialising that one file;
- the documented LF normalisation (auto-memory "autocrlf LF-normalise").

This inverts WR-08's fragility rather than removing it. The control also shows only that the config
matters. It does not show that the check detects a real DEMO-0 change.

**Fix:** make the control independent of the checkout. In the scratch-index leg, point
`GIT_WORK_TREE` at a scratch directory into which the test writes (a) an LF copy and (b) a CRLF copy
of that one blob, plus a one-byte content change. Then assert:
- `autocrlf=true` gives 0 for both (a) and (b);
- `autocrlf=false` gives nonzero for (b) only;
- the content change is nonzero under both settings.

Alternatively, compute the pin with `git diff --quiet <V3_0> <tree-of-scratch-index>`. Either way,
the control stays load-bearing on any checkout.

## Info

### GC2-IN-01: `_certifying_run_provenance_problems` raises on malformed records, despite its "never raises" docstring

**File:** `tests/test_demo1a_certification_gate_record.py:3268-3284`, `:3382`
**Issue:** A missing `certifying_commit` puts `None` into the `git diff` argv, which raises
`TypeError: expected str, bytes or os.PathLike object, not NoneType`. `full_suite.failed=None`
raises `TypeError` at `> 0`. Both were reproduced (`gc3_repro.py` [F], [F2]). Both fail closed, but
they break the documented contract that malformed records produce problems.
**Fix:** if `certifying_commit` is falsy, append a problem and skip the diff. Use
`isinstance(full_suite.get("failed"), int)` before comparing.

### GC2-IN-02: The replay time-window bounds are skipped silently, and the helpers are hard-wired to the 27-15/27-16 headings

**File:** `tests/test_demo1a_certification_gate_record.py:3299-3376`, `:3199-3205`
**Issue:** Two gaps:
- **Silent skips.** The upper bound is skipped whenever `rev-list --first-parent --ancestry-path
  measured_at_head..HEAD` is empty or fails: for example, when `measured_at_head` is HEAD, or is
  reachable only off the first-parent line. The lower bound is skipped when `%ct` cannot be read.
  Neither skip is reported. `_suite_leg` still requires `measured_at_head` to resolve, which limits
  the exposure.
- **Hard-wired headings.** The three heading constants are fixed, so a later re-measurement recorded
  under new ledger sections fails closed. The helpers are single-record, not general.

**Fix:** report "no first-parent successor; upper bound unchecked" unless `measured_at_head ==
HEAD`. Consider taking the headings from the measurement, or from a pinned table, with a test that
the pinned table covers the committed record.

### GC2-IN-03: The real-index byte comparison can flake under a concurrent git writer

**File:** `tests/test_demo1a_phase27_governance.py:459-462`, `:481-482`
**Issue:** `before == after` over `.git/index` also fails if any other process refreshes the index
during the test, for example an IDE's git integration (`.vs/` is present in this tree). That would
be a false red with no fault in the check.
**Fix:** compare `git ls-files -s` output plus the index mtime only if a write is truly the concern.
Alternatively, drop the real-index leg, since the scratch-index legs already carry the pin.

---

_Reviewed: 2026-09-27T00:31:23Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
