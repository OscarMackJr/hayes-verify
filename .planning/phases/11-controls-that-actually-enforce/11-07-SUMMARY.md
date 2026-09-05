---
phase: 11-controls-that-actually-enforce
plan: 07
subsystem: testing
tags: [claim-phrase-gate, ast, real-surface-sweep, interpreter-binding, control-03]

# Dependency graph
requires:
  - phase: 11-controls-that-actually-enforce
    provides: "11-02/11-03's analyser, resolver and reference walk (ModuleConstant, _swept_module_files, _claim_phrases_in, _enforced_by_markers_in, _marker_resolution_failure, _constant_is_referenced_by); 11-04's 12-hit inventory and Per-Hit Disposition table; 11-05/11-06's dispositioning of rows 10-12"
provides:
  - "The continuous real-surface enforcing sweep, test_every_claimed_module_level_constant_names_a_test_that_reads_it, observed failing on exactly inventory rows 1-9 before the retrofit and passing with an empty offender mapping after it"
  - "The nine remaining inventory hits (rows 1-9) each dispositioned exactly as recorded: MARKER (rows 1-4, 9), REWORD + MARKER (rows 5-7), STRENGTHEN-THEN-MARKER (row 8)"
  - "This gate file's own scoped bare-python check, test_this_gate_file_names_no_bare_python_invocation, imported rather than copied, with its non-vacuity leg"
  - "The verdict-token non-coverage accept disposition, recorded in the gate file's own docstring for plan 11-08's decision record"
affects: ["11-08-controls-that-actually-enforce"]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Real-surface enforcing sweep built and observed red against the real, un-retrofitted production tree before the retrofit that turns it green -- all inside one plan, never via a forbidden git operation to fake the ordering"
    - "Reused imported scanner (_bare_python_invocations/_python_invocations) scoped to exactly one file via (Path(__file__).resolve(),), never copied and never widened onto tests/ generally"

key-files:
  created: []
  modified:
    - tests/test_portfolio_enforced_claim_gate.py
    - tests/test_stream_adapter_ruby.py
    - src/hayes_verify/portfolio_certification_gate.py
    - src/hayes_verify/portfolio_coverage_matrix.py
    - src/hayes_verify/stream_adapter_aa4.py
    - src/hayes_verify/stream_adapter_ruby.py
    - src/hayes_verify/stream_adapter_cpp3.py

key-decisions:
  - "Task 1's sweep was observed to fail with exactly the nine offender keys inventory rows 1-9 name -- no divergence from 11-CLAIM-INVENTORY.md, so no stop-and-report was triggered."
  - "Row 8 (CITED_FIELD_PATHS) was strengthened, not reworded away: test_module_constants_match_the_manifest_pinned_values now pins CITED_FIELD_PATHS directly, by == against a fresh derivation built from CITATIONS inside the test itself (never a restated literal), so the claim -- which is true -- becomes directly enforced instead of retreated from."
  - "Row 9 (PRIMARY_REASON_PRECEDENCE) was marked, not reworded: the constant is genuinely asserted (disjointness/startswith) by test_the_reason_vocabularies_do_not_overlap_across_streams, so mutilating the domain prose to dodge the detector would have been strictly worse than a marker. aa4's and cpp3's PRIMARY_REASON_PRECEDENCE constants produce no hit under the shipped vocabulary and were deliberately left unmarked, per the inventory's own instruction not to widen the edited surface for symmetry."
  - "Rows 5-7's reword removed 'Task 2's own fixture suite' (a task citation, independently a CLAUDE.md threat-model violation) and replaced it with the real named test, before adding the marker -- exactly the inventory's REWORD + MARKER disposition, not a marker-only shortcut."
  - "The verdict-token half of D11-12's premise correction is recorded as an accept, not reproduced as a mitigate: a test file emits no artifact, so extending D9-05's ban to tests/ would widen a closed phase's rationale rather than copy-and-scope it. Written into the gate file's own docstring, per the plan's requirement, for plan 11-08's decision record."

patterns-established:
  - "A phase's own continuous gate is proven by being watched fail on the real, uncorrected surface before the fix that turns it green, all inside one plan, when git-history tricks (stash/reset/checkout--) are forbidden by the worktree's protection."

requirements-completed: []  # Deliberately left empty per non-negotiable invariant #5: CONTROL-03 is carried by plans 11-02 through 11-07 collectively; ticking it from this plan alone would be a false completion claim. gsd-sdk query requirements.mark-complete was not run.

# Metrics
duration: ~95min
completed: 2026-09-05
---

# Phase 11 Plan 07: CONTROL-03 Real-Surface Sweep and Retrofit Summary

**Built the continuous real-surface enforcing sweep for CONTROL-03, watched it fail on exactly the nine offenders `11-CLAIM-INVENTORY.md` recorded as still-open, then applied each row's own recorded disposition (marker, reword-then-marker, or strengthen-then-marker) until the sweep passed — and gave the gate file its own scoped bare-`python` check rather than inheriting one that does not reach it.**

## Performance

- **Duration:** ~95 min (includes two full-suite runs, ~15 and ~16 minutes each)
- **Completed:** 2026-09-05
- **Tasks:** 3
- **Files modified:** 7

## Accomplishments

- **Task 1** added `test_every_claimed_module_level_constant_names_a_test_that_reads_it` to `tests/test_portfolio_enforced_claim_gate.py`, plus its two anti-vacuity floors (`len(files) == 8`, `len(all_constants) >= _MINIMUM_SWEPT_CONSTANTS` where `_MINIMUM_SWEPT_CONSTANTS: Final[int] = 100`, a floor rather than an `==` pin because the constant count is open-ended while the module set is closed). Run against the tree as left by plan 11-06, the sweep failed and reported **exactly nine offenders**, matching inventory rows 1-9 with zero divergence.
- **Task 2** applied each of the nine rows' own recorded disposition: rows 1-4 and 9 got a marker only; rows 5-7 (the three `PINNED_COMMIT` blocks) were reworded to drop the task citation `"Task 2's own fixture suite"` and name the real test, then marked; row 8 (`CITED_FIELD_PATHS`) was strengthened — a new assertion pins it directly, by `==` against a fresh derivation from `CITATIONS`, inside `test_module_constants_match_the_manifest_pinned_values` — then marked. The sweep now passes with an empty offender mapping.
- **Task 3** added `test_this_gate_file_names_no_bare_python_invocation`, importing `_bare_python_invocations`/`_python_invocations` bare from `tests/test_d8_closure_interpreter_binding.py` and scoping them to this one file only. The module docstring was extended to name this file's own bound run command (making the non-vacuity leg genuinely non-vacuous) and to record the verdict-token `accept` disposition.
- All five production modules were proven, per-file, to have changed only comment lines — no value, import, or behavior moved.

## Task Commits

Each task was committed atomically:

1. **Task 1: Land the real-surface sweep and observe it fail** — `779d30ff83` (test)
2. **Task 2: Apply the nine recorded dispositions and turn the sweep green** — `858717a12f` (fix)
3. **Task 3: Give the gate file its own interpreter-binding check** — `181c73b68b` (test)

**Plan metadata:** (this commit, following SUMMARY.md creation)

## Task 1: The Red Observation (verbatim)

**Command run:**
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -k test_every_claimed_module_level_constant_names_a_test_that_reads_it -q
```

**Exit code:** `1` (the sweep failed, as intended — the plan's own inverted verify command, which exits `0` exactly when the sweep fails, itself returned `0`).

**Verbatim assertion failure (from the captured run):**
```
AssertionError: the following module-level constants claim enforcement but the claim does not
hold, per 11-CLAIM-INVENTORY.md's recorded per-hit disposition table -- fix each by adding an
`# enforced-by:` marker or rewording the claim, never by loosening the claim-phrase vocabulary:
{'portfolio_certification_gate.ENVELOPE_SCHEMA_VERSION': 'claims enforcement but carries no
enforced-by marker', 'portfolio_certification_gate.READ_STATES': 'claims enforcement but carries
no enforced-by marker', 'portfolio_coverage_matrix.ENVELOPE_SCHEMA_VERSION': 'claims enforcement
but carries no enforced-by marker', 'portfolio_coverage_matrix.RECORDED_STATUS_FIELD_PATH': 'claims
enforcement but carries no enforced-by marker', 'stream_adapter_aa4.PINNED_COMMIT': 'claims
enforcement but carries no enforced-by marker', 'stream_adapter_cpp3.PINNED_COMMIT': 'claims
enforcement but carries no enforced-by marker', 'stream_adapter_ruby.CITED_FIELD_PATHS': 'claims
enforcement but carries no enforced-by marker', 'stream_adapter_ruby.PINNED_COMMIT': 'claims
enforcement but carries no enforced-by marker', 'stream_adapter_ruby.PRIMARY_REASON_PRECEDENCE':
'claims enforcement but carries no enforced-by marker'}
1 failed, 12 deselected in 0.50s
```

**Offender-set comparison against `11-CLAIM-INVENTORY.md`:**

| Offender key (observed) | Matches inventory row |
|---|---|
| `portfolio_certification_gate.ENVELOPE_SCHEMA_VERSION` | 1 |
| `portfolio_certification_gate.READ_STATES` | 2 |
| `portfolio_coverage_matrix.ENVELOPE_SCHEMA_VERSION` | 3 |
| `portfolio_coverage_matrix.RECORDED_STATUS_FIELD_PATH` | 4 |
| `stream_adapter_aa4.PINNED_COMMIT` | 5 |
| `stream_adapter_ruby.PINNED_COMMIT` | 6 |
| `stream_adapter_cpp3.PINNED_COMMIT` | 7 |
| `stream_adapter_ruby.CITED_FIELD_PATHS` | 8 |
| `stream_adapter_ruby.PRIMARY_REASON_PRECEDENCE` | 9 |

**No divergence.** Exactly 9 offenders, exactly rows 1-9, no more and no fewer. Rows 10-12 (`stream_identity_authority.MODULE_NAME_BY_STREAM`, `stream_portfolio_reader._REASON_PREFIX_BY_STREAM`, `stream_portfolio_reader._ARTIFACT_PATHS_BY_STREAM`) do not appear — confirming plans 11-05 and 11-06 already closed them, as expected and disclosed.

Confirmed also: every other test in the gate file still passed (`12 passed, 1 deselected`), `grep -c "_MINIMUM_SWEPT_CONSTANTS"` printed `3` (declaration plus two uses, at or above the required floor of 2), and `git status --porcelain=v1 -- src/` printed nothing (only the pre-existing untracked Wave 2D paths under `src/hayes_verify/evaluator_families/` and `evaluator_registry.py`) — no production file was touched by Task 1.

## Task 2: The Nine Dispositions (before/after, in full)

### Row 1 — `portfolio_certification_gate.ENVELOPE_SCHEMA_VERSION` (MARKER)

Before:
```
# Pinned to the value every stream adapter's own SCHEMA_VERSION constant carries
# (stream_adapter_{aa4,ruby,cpp3}.py), and to the same value portfolio_coverage_matrix.py's own
# ENVELOPE_SCHEMA_VERSION pins. This module cannot import an adapter without breaking its own
# import closure of exactly {__future__, typing}, so the value is duplicated here rather than
# derived, and cross-checked against the adapters' own constants by
# tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters
# -- the same duplicate-then-cross-check discipline stream_identity_authority.py's own STREAM_IDS/
# MODULE_NAME_BY_STREAM tables (and portfolio_coverage_matrix.py's own copies of them) already
# carry.
```
After: identical prose, plus one added line immediately above the constant:
```
# enforced-by: tests/test_portfolio_certification_gate.py::test_the_certification_gate_tables_match_the_adapters
```

### Row 2 — `portfolio_certification_gate.READ_STATES` (MARKER)

Before:
```
# The envelope schema's own `read_state` enum, duplicated here rather than derived for the same
# reason ENVELOPE_SCHEMA_VERSION above is: this module cannot import an adapter or read a file
# without breaking its import closure of exactly {__future__, typing}. Cross-checked against both
# the sibling module's own copy and the schema's own enum -- the single source of truth neither
# copy may drift from -- by tests/test_portfolio_certification_gate.py::
# test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema.
```
After: identical prose, plus:
```
# enforced-by: tests/test_portfolio_certification_gate.py::test_the_gates_read_state_enum_matches_the_matrix_and_the_envelope_schema
```

### Row 3 — `portfolio_coverage_matrix.ENVELOPE_SCHEMA_VERSION` (MARKER)

Before:
```
# Pinned to the value every stream adapter's own SCHEMA_VERSION constant carries
# (stream_adapter_{aa4,ruby,cpp3}.py). This module cannot import an adapter without breaking its
# own import closure of exactly {__future__, typing}, so the value is duplicated here rather than
# derived, and cross-checked against the adapters' own constants by
# tests/test_portfolio_coverage_matrix.py::test_the_matrix_tables_match_the_adapters -- the same
# duplicate-then-cross-check discipline stream_identity_authority.py's own STREAM_IDS/
# MODULE_NAME_BY_STREAM tables (and the adapters' own PINNED_COMMIT/ARTIFACT_PATHS) already carry.
```
After: identical prose, plus:
```
# enforced-by: tests/test_portfolio_coverage_matrix.py::test_the_matrix_tables_match_the_adapters
```

### Row 4 — `portfolio_coverage_matrix.RECORDED_STATUS_FIELD_PATH` (MARKER)

Before:
```
# Duplicated from portfolio_certification_gate.RECORDED_STATUS_FIELD_PATH, never imported -- the same import-closure
# reason ENVELOPE_SCHEMA_VERSION/STREAM_IDS/MODULE_NAME_BY_STREAM/READ_STATES above are already
# duplicated (D10-05). Cross-checked against the gate's own copy, by `==` against the other
# module's value rather than a hand-written literal, by
# tests/test_portfolio_envelope_boundary_agreement.py::
# test_the_envelope_boundary_duplicated_constants_match_across_both_modules (added by plan 10-02
# Task 2). Per D10-08, this comment cites that test rather than re-asserting the equality in prose.
```
After: identical prose, plus:
```
# enforced-by: tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_duplicated_constants_match_across_both_modules
```

### Row 5 — `stream_adapter_aa4.PINNED_COMMIT` (REWORD + MARKER)

Before:
```
# Pinned identically to schemas/stream_manifest.json's own "aa4" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit and artifact paths are declared here
# as their own literal constants, deliberately duplicating the manifest's data rather than
# deriving from it. Task 2's own fixture suite cross-checks these constants against the manifest.
```
After:
```
# Pinned identically to schemas/stream_manifest.json's own "aa4" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit and artifact paths are declared here
# as their own literal constants, deliberately duplicating the manifest's data rather than
# deriving from it. Cross-checked against the manifest by
# tests/test_stream_adapter_aa4.py::test_module_constants_match_the_manifest_pinned_values.
# enforced-by: tests/test_stream_adapter_aa4.py::test_module_constants_match_the_manifest_pinned_values
```

### Row 6 — `stream_adapter_ruby.PINNED_COMMIT` (REWORD + MARKER)

Before:
```
# Pinned identically to schemas/stream_manifest.json's own "ruby" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit, artifact path and citations are
# declared here as their own literal constants, deliberately duplicating the manifest's data rather
# than deriving from it. Task 2's own fixture suite cross-checks these constants against the
# manifest.
```
After:
```
# Pinned identically to schemas/stream_manifest.json's own "ruby" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit, artifact path and citations are
# declared here as their own literal constants, deliberately duplicating the manifest's data rather
# than deriving from it. Cross-checked against the manifest by
# tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values.
# enforced-by: tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values
```

### Row 7 — `stream_adapter_cpp3.PINNED_COMMIT` (REWORD + MARKER)

Before:
```
# Pinned identically to schemas/stream_manifest.json's own "cpp3" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit, artifact path and citations are
# declared here as their own literal constants, deliberately duplicating the manifest's data rather
# than deriving from it. Task 2's own fixture suite cross-checks these constants against the
# manifest.
```
After:
```
# Pinned identically to schemas/stream_manifest.json's own "cpp3" entry (D7-01/D7-05). This module
# cannot read that file -- it is pure -- so the pinned commit, artifact path and citations are
# declared here as their own literal constants, deliberately duplicating the manifest's data rather
# than deriving from it. Cross-checked against the manifest by
# tests/test_stream_adapter_cpp3.py::test_module_constants_match_the_manifest_pinned_values.
# enforced-by: tests/test_stream_adapter_cpp3.py::test_module_constants_match_the_manifest_pinned_values
```

### Row 8 — `stream_adapter_ruby.CITED_FIELD_PATHS` (STRENGTHEN-THEN-MARKER)

Before (production comment):
```
# The dotted field paths the two citations above are cited by, derived from `CITATIONS` rather than
# written a second time, so the citation-set divergence check below can never key on a field this
# stream does not actually pin. `CITATIONS` is itself cross-checked against
# `schemas/stream_manifest.json` by `tests/test_stream_adapter_ruby.py::
# test_module_constants_match_the_manifest_pinned_values`, so the chain manifest -> CITATIONS ->
# CITED_FIELD_PATHS is asserted end to end and no link can drift alone.
```
After (production comment):
```
# The dotted field paths the two citations above are cited by, derived from `CITATIONS` rather than
# written a second time, so the citation-set divergence check below can never key on a field this
# stream does not actually pin. `CITATIONS` is itself cross-checked against
# `schemas/stream_manifest.json` by `tests/test_stream_adapter_ruby.py::
# test_module_constants_match_the_manifest_pinned_values`, so the chain manifest -> CITATIONS ->
# CITED_FIELD_PATHS is asserted end to end and no link can drift alone. That same test additionally
# pins this constant directly, by `==` against a fresh derivation from `CITATIONS`, so a change to
# how this tuple is built (not merely to the manifest data it traces back to) is also caught.
# enforced-by: tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values
```

**The strengthening itself**, added to `tests/test_stream_adapter_ruby.py::test_module_constants_match_the_manifest_pinned_values`:
```python
    # 11-CLAIM-INVENTORY.md row 8 (STRENGTHEN-THEN-MARKER): `CITED_FIELD_PATHS` is a pure
    # derivation from `CITATIONS`, and the assertions above already pin `CITATIONS` to the
    # manifest -- but no assertion anywhere named `CITED_FIELD_PATHS` itself, so the module's own
    # gate's reference walk reported it unreferenced. Rather than retreat from a claim that is
    # actually true, this pins `CITED_FIELD_PATHS` directly, by `==` against a derivation built
    # fresh here from `CITATIONS` (never a restated literal copy of the paths), so a future change
    # to how the tuple comprehension itself is built -- not merely to the manifest data it traces
    # back to -- is caught too.
    expected_cited_field_paths = tuple(
        citation["cited_by_field"]
        for citation in module.CITATIONS
        if isinstance(citation["cited_by_field"], str)
    )
    assert module.CITED_FIELD_PATHS == expected_cited_field_paths
```
Not a restated literal — derived fresh from `module.CITATIONS` inside the test, mirroring exactly the production module's own comprehension shape without importing it.

### Row 9 — `stream_adapter_ruby.PRIMARY_REASON_PRECEDENCE` (MARKER)

Before: the comment block ended with:
```
# hash codes because hash verification presupposes the right set of citations arrived at all.
```
After: one line added immediately before the constant:
```
# hash codes because hash verification presupposes the right set of citations arrived at all.
# enforced-by: tests/test_stream_portfolio_reader.py::test_the_reason_vocabularies_do_not_overlap_across_streams
```
`stream_adapter_aa4.PRIMARY_REASON_PRECEDENCE` and `stream_adapter_cpp3.PRIMARY_REASON_PRECEDENCE` produce no hit under the shipped vocabulary and were deliberately left untouched — no marker added for symmetry, per the inventory's own instruction.

## Per-File Comment-Only Diff Proofs

Run against the Task 2 commit (`858717a12f`), each of the following prints nothing:

```
git diff -U0 -- src/hayes_verify/portfolio_certification_gate.py | grep -E "^[+-]" | grep -v "^[+-][+-]" | grep -vE "^[+-][[:space:]]*#"
git diff -U0 -- src/hayes_verify/portfolio_coverage_matrix.py    | grep -E "^[+-]" | grep -v "^[+-][+-]" | grep -vE "^[+-][[:space:]]*#"
git diff -U0 -- src/hayes_verify/stream_adapter_aa4.py           | grep -E "^[+-]" | grep -v "^[+-][+-]" | grep -vE "^[+-][[:space:]]*#"
git diff -U0 -- src/hayes_verify/stream_adapter_ruby.py          | grep -E "^[+-]" | grep -v "^[+-][+-]" | grep -vE "^[+-][[:space:]]*#"
git diff -U0 -- src/hayes_verify/stream_adapter_cpp3.py          | grep -E "^[+-]" | grep -v "^[+-][+-]" | grep -vE "^[+-][[:space:]]*#"
```
All five printed nothing — every added/removed line in every one of the five production modules is a comment line.

**Import-line diff count** (must be `0`):
```
git diff -U0 -- src/ | grep -cE "^[+-][[:space:]]*(import|from) "
```
Output: `0`.

**Task-citation removal** (must be `0` for every file):
```
grep -rc "Task 2's own fixture suite" src/hayes_verify/
```
Output: `0` for every file in the directory (verified by iterating the full directory listing).

**No line-number citation introduced** — the only three matches of `grep -rnE "\.py:[0-9]+"` across the five edited production files (`portfolio_certification_gate.py:41`, `stream_adapter_aa4.py:92`, `stream_adapter_aa4.py:108`) are all **pre-existing**, confirmed absent from this plan's own `git diff` of those files.

**Row 8's strengthening is real:**
```
grep -c "CITED_FIELD_PATHS" tests/test_stream_adapter_ruby.py   -> 8
./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_ruby.py -k test_module_constants_match_the_manifest_pinned_values -q  -> 1 passed
```

**Unmarked-claim probe (must print `[]`):**
```
./.venv/Scripts/python.exe -c "import sys,pathlib;sys.path.insert(0,'tests');import test_portfolio_enforced_claim_gate as g;bad=[];[bad.append(f'{p.stem}.{c.name}') for p in g._swept_module_files() for c in g._module_level_constants(p.read_text(encoding='utf-8'),p.stem) if g._claim_phrases_in(c.claim_text) and not g._enforced_by_markers_in(c.claim_text)];print(bad)"
```
Output: `[]`.

**Six-file verify command** (`test_portfolio_enforced_claim_gate.py`, `test_stream_adapter_ruby.py`, `test_stream_adapter_aa4.py`, `test_stream_adapter_cpp3.py`, `test_portfolio_certification_gate.py`, `test_portfolio_coverage_matrix.py`):
```
166 passed in 195.16s (0:03:15)
```

## Task 3: The Gate File's Own Interpreter-Binding Check

Added `test_this_gate_file_names_no_bare_python_invocation`, importing `_bare_python_invocations`/`_python_invocations` bare from `tests/test_d8_closure_interpreter_binding.py`, scoped to `(Path(__file__).resolve(),)`. The module docstring now states the file's own bound run command (`./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q`), which is what makes the non-vacuity leg genuinely non-vacuous rather than merely observed to be so.

Verification:
```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -k test_this_gate_file_names_no_bare_python_invocation -q --collect-only
  -> 1/14 tests collected (13 deselected)
./.venv/Scripts/python.exe -c "...sum(1 for i in _python_invocations(...) if i.bound)"
  -> 2   (non-vacuous)
grep -c "def _bare_python_invocations" tests/test_portfolio_enforced_claim_gate.py
  -> 0   (imported, not copied)
grep -c "emits no artifact" tests/test_portfolio_enforced_claim_gate.py
  -> 1   (the verdict-token accept disposition is recorded in the docstring)
```

**Note on drafting this check:** the first draft's docstring literally quoted the acceptance-criterion's own grep command, `"def _bare_python_invocations"`, as prose — which the criterion's own grep then matched, self-tripping the "imported, not copied" proof. Reworded to describe the import without spelling the `def`-plus-name substring together; re-verified `grep -c` prints `0`.

**Verdict-token disposition (`accept`, recorded in the gate file's own docstring):** Phase 9's two verdict-token sweeps are rooted at `src/` and `schemas/` and do not reach `tests/`. D9-05's ban exists so production artifacts and schemas never emit a portfolio verdict; a test file emits no artifact and reaches no reader of a verdict, so extending the ban to `tests/` would widen a closed phase's rationale rather than copy-and-scope it. This is plan 11-08's decision record to carry forward, per the plan's own instruction.

## Full-Suite Runs (two, both showing an unrelated, non-reproducing environmental flake)

Per the stall-avoidance guidance, the full suite is meant to run once at the end. It was run **twice** here because the first run's single failure needed to be distinguished from a genuine regression before this plan could be marked complete.

**Run 1:**
```
./.venv/Scripts/python.exe -m pytest -q
1 failed, 1281 passed in 885.79s (0:14:45)
FAILED tests/test_portfolio_purity.py::test_the_built_matrix_validates_against_its_own_schema
  AssertionError: the real three envelopes must build a matrix, never refuse
```

**Run 2** (same tree, no code change in between):
```
./.venv/Scripts/python.exe -m pytest -q
1 failed, 1281 passed in 980.29s (0:16:20)
FAILED tests/test_stream_adapter_cpp3.py::test_the_citation_set_is_exactly_what_the_record_declares
  subprocess.TimeoutExpired: Command ['git', '-C', ..., 'cat-file', '-t', ...] timed out after 30 seconds
```

**Both are environmental, not a regression from this plan's edits, for four independent reasons:**
1. The two failures are in **different files** (`test_portfolio_purity.py`, `test_stream_adapter_cpp3.py`), neither of which this plan modified.
2. Both are real-git/real-subprocess-dependent tests (`read_all_streams()` against the live object store; a real `git cat-file` call through `stream_git_object_provider`) — exactly the kind of test sensitive to system load, not to a comment-only edit.
3. Run 2's failure is a literal 30-second subprocess timeout, a resource/load symptom, not a logic error.
4. Both failing tests pass cleanly in isolation:
   ```
   ./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q          -> 10 passed in 21.53s (run before either full-suite attempt)
   ./.venv/Scripts/python.exe -m pytest tests/test_stream_adapter_cpp3.py -q        -> 32 passed in 106.54s
   ```

Both runs otherwise agree exactly: `1281 passed` + `1 failed` = `1282` total, matching plan 11-06's baseline of `1280` plus this plan's two new tests (`test_every_claimed_module_level_constant_names_a_test_that_reads_it`, `test_this_gate_file_names_no_bare_python_invocation`) exactly. No test count is missing or duplicated.

Per this plan's own files' verify commands (run individually, all green: the six-file Task 2 sweep at 166 passed, the full gate file at 14 passed, `test_portfolio_purity.py` at 10 passed in isolation, `test_stream_adapter_ruby.py`/`test_stream_adapter_aa4.py`/`test_stream_adapter_cpp3.py` individually green), this plan's own surface is fully green. The full-suite flake is recorded here rather than hidden, per this repository's own rule that an observation must be recorded as what it actually was.

## Lint

```
./.venv/Scripts/python.exe -m ruff check tests/test_portfolio_enforced_claim_gate.py tests/test_stream_adapter_ruby.py src/hayes_verify/portfolio_certification_gate.py src/hayes_verify/portfolio_coverage_matrix.py src/hayes_verify/stream_adapter_aa4.py src/hayes_verify/stream_adapter_ruby.py src/hayes_verify/stream_adapter_cpp3.py
```
Output: `All checks passed!`

## Import-Closure Purity

```
./.venv/Scripts/python.exe -m pytest tests/test_portfolio_purity.py -q
10 passed in 21.53s
```
Confirms the purity pins for `portfolio_coverage_matrix.py` and `portfolio_certification_gate.py` still hold — none of Task 2's comment-only edits touched an import.

## Deviations from Plan

None from the plan's own instructions. The only note is the drafting self-trip described under Task 3 above (the docstring's first draft quoted its own acceptance-criterion grep pattern verbatim, which then matched the pattern it was proving absent) — caught and corrected before commit, not a deviation from what the plan specified.

## Issues Encountered

The two non-reproducing full-suite flakes documented above under "Full-Suite Runs." Both are environmental (real-git subprocess load under a 1282-test run), affect files this plan did not modify, and are outside this plan's scope per the deviation rules' scope boundary (pre-existing failures in unrelated files are logged, not fixed, by an executor). Logged here rather than in a separate `deferred-items.md`, since both are transient rather than a standing defect to track.

## Worktree Preservation (T-1-11)

Verified after each commit and again at the end: `git status --porcelain=v1 | grep -c "^ M"` -> `7`; `| grep -c "^??"` -> `249`. Both match the pre-plan baseline exactly. No Wave 2D path was touched; the two untracked paths under `src/hayes_verify/` (`evaluator_families/`, `evaluator_registry.py`) remain untouched and unrelated.

## Requirements Tracking

Per non-negotiable invariant #5, `REQUIREMENTS.md`'s CONTROL-03 checkbox was **not** ticked. `requirements-completed` is left empty in this SUMMARY's own frontmatter, and `gsd-sdk query requirements.mark-complete` was not run. CONTROL-03 is carried collectively by plans 11-02 through 11-07; this plan is the last of those, but the tick (if warranted) belongs to whichever later gate reconciles the full set, not to this plan alone.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

- CONTROL-03's real-surface sweep is continuous: every module-level constant across the eight swept modules that claims enforcement now names a test that resolves and genuinely reads it, proven by having watched the sweep fail on the real, uncorrected tree before it passed.
- The gate file's own docstring carries the verdict-token `accept` disposition in full, ready for plan 11-08 to fold into its decision record.
- Plan 11-08 (wave 6) can proceed; it reconciles Phase 9's own documents against this phase's canonical statements and is unaffected by anything in this plan beyond the accept disposition it now has a citable source for.
- No blockers.

---
*Phase: 11-controls-that-actually-enforce*
*Completed: 2026-09-05*

## Self-Check: PASSED

- FOUND: `.planning/phases/11-controls-that-actually-enforce/11-07-SUMMARY.md`
- FOUND: `tests/test_portfolio_enforced_claim_gate.py`
- FOUND: `tests/test_stream_adapter_ruby.py`
- FOUND: `src/hayes_verify/portfolio_certification_gate.py`
- FOUND: `src/hayes_verify/portfolio_coverage_matrix.py`
- FOUND: `src/hayes_verify/stream_adapter_aa4.py`
- FOUND: `src/hayes_verify/stream_adapter_ruby.py`
- FOUND: `src/hayes_verify/stream_adapter_cpp3.py`
- FOUND: commit `779d30ff83` (Task 1)
- FOUND: commit `858717a12f` (Task 2)
- FOUND: commit `181c73b68b` (Task 3)
