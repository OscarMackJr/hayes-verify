---
phase: 15-authority-resolution-discovery
reviewed: 2026-09-10
depth: standard
diff_base: 67dfd782ef
id_prefix: GC2-
files_reviewed: 15
files_reviewed_list:
  - schemas/demo0_authority_record.schema.json
  - src/hayes_verify/demo0_authority_record.py
  - src/hayes_verify/demo0_component_discovery.py
  - src/hayes_verify/demo0_git_reader.py
  - src/hayes_verify/demo0_population_gate.py
  - src/hayes_verify/demo0_source_classifier.py
  - tests/test_demo0_authority_record.py
  - tests/test_demo0_authority_record_schema.py
  - tests/test_demo0_component_discovery.py
  - tests/test_demo0_git_reader.py
  - tests/test_demo0_phase_governance.py
  - tests/test_demo0_population_gate.py
  - tests/test_demo0_population_gate_mutation_kills.py
  - tests/test_demo0_review_dispositions.py
  - tests/test_demo0_source_classifier.py
findings:
  critical: 0
  warning: 4
  info: 7
  total: 11
status: issues_found
---

# Phase 15: Round-2 Gap-Closure Code Review Report (GC2-)

**Reviewed:** 2026-09-10
**Depth:** standard. Every round-2 fix was neutralised in-process, and its cited tests were run against the neutralised code.
**Files Reviewed:** 15 (`git diff 67dfd782ef..HEAD -- src/ tests/ schemas/`, +2947/-290)
**Status:** issues_found

This is a standalone document. `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
Finding IDs use the `GC2-` prefix, so they cannot collide with `CR-`/`WR-`/`IN-`/`GC-`.

Every offending command form quoted below sits inside a fenced block. This file matches
`15-*.md`, so the widened interpreter-binding gate scans it. That gate blanks fenced blocks in
documents that are not plans or summaries.

## Summary

**Round 2 closed the measured shape of every GC finding.** I ran 34 in-process
neutralisations across 49 test runs. In 43 of the runs, the cited test fails once the fix is removed; the 6 that pass are all on GC-WR-05. In all 37 baseline
runs, the unneutralised cited tests pass. The six CRITICAL closures from round 1 still hold at
HEAD. D15-19 option C is implemented exactly.

**The round-1 lesson recurred in four places.** A fix closed the measured input, and a neighbour
of that input stayed open:

- **GC-WR-02's self-naming refusal is a raw string comparison.** A committed file that names
  itself as its own activation record reaches `ACTIVATED` when the record path is spelled with a
  leading `./`. This goes through the reader-backed resolver, which is the layer 15-22 added to
  close exactly this. It is measured in a scratch repository.
- **GC-WR-05's row names two tests that stay green with its central fix removed.** When
  unusable-entry detection is neutralised, both cited tests pass. Only an uncited test catches it.
  The "sixth independent shape" cannot fire alone at all.
- **GC-WR-03 replaced every `rglob` in component discovery.** It left the one in
  `demo0_authority_record.py:366`. An unreadable subdirectory there silently removes a CANDIDATE
  file from the record's structured classification field.
- **GC-WR-08's widened detector still misses ten measured forms.** It also misses one soft-wrap
  guard neighbour. Examples: the runner name in any case other than lowercase, a list-item
  command, and a directory change inside a subshell.

None of these reaches wrong authority through the shipped build path at HEAD:

- `build_authority_record` never calls the activation resolver.
- D15-19 caps activation at relabelling a genuine `PUBLISHED` row.
- The real corroborator carries no unusable entry.
- No component directory is unreadable today.

That is the basis for **0 critical**, consistent with how both earlier reviews rated latent
public-contract holes.

The D2 accepted residual (RED-2, RED-3) is not re-opened. I ran no full suite.

## Method

All work was read-only. I used `./.venv/Scripts/python.exe` only, and confirmed that `hayes_verify`
imported from this repository's `src/`. I ran one Python process at a time, and checked
`tasklist | grep -ic python` = 0 before each.

- **Neutralisation.** I swapped a function's `__code__` for a scratch copy with exactly one guard
  removed, or swapped a module attribute. Both were restored in `finally`. No tracked file was
  edited.
- **Git writes.** Every git write went to throwaway repositories under the session scratchpad.
- **`../ems`.** It was only read. Its `.git/index` was measured before and after the session:
  94516 bytes, sha256 prefix `49f71b301fef23b9`, mtime unchanged.
- **Scripts.** Both live in the session scratchpad and are never committed:
  - `gc2_neutralise.py`: every GC row's cited tests, baseline and neutralised.
  - `gc2_neighbours.py`: neighbour probes, the six CRITICAL probes, and the append-only byte check.

## Question 1: is each GC finding closed as the disposition record claims?

The Neutralisation column names the single guard I removed, and the result of the row's cited
test(s) under that removal.

| GC ID | Claimed | Verdict | Neutralisation (cited test result) |
|---|---|---|---|
| GC-WR-01 | closed | **Holds.** Neighbour gap, Info only (GC2-IN-03). | Arm 1 reduced to `commit is None`: `test_a_malformed_or_absent_commit_is_refused_before_any_read` FAILS (loader reached for `""`). Missing-key check removed: `test_a_loader_result_that_is_not_a_complete_blob_read_is_refused_not_raised` FAILS (`KeyError: 'catalog'`). `read_mode` backstop removed: `test_a_non_blob_population_read_is_never_authority` FAILS (READY), and the loader-result test FAILS. A `sources` parameter restored: the signature pin FAILS, and leg (a) FAILS (`DID NOT RAISE TypeError`). |
| GC-WR-02 | closed | **Holds with a neighbour gap** (GC2-WR-01, GC2-IN-02). | Each of the three pure-layer refusals, removed one at a time: its own test FAILS. The resolver fed a fabricated PUBLISHED record state: the resolver test FAILS (leg c). The resolver reading the record from the working tree: leg (e) FAILS. |
| GC-WR-03 | closed | **Holds with a neighbour gap** (GC2-WR-03). | Fold allowlist removed: FAILS (component 3 `absent`). `_walk_files` with `onerror=None`: FAILS (component 15 `absent`). |
| GC-WR-04 | closed | **Holds.** | Old item pattern: both tests FAIL for `EMS-CTRL-081` and `EMS-CTRL-000`. READY count `const` removed: FAILS. Ledger pairing removed: FAILS. Component pairing removed: FAILS. `_semantic_contradictions` returning `[]`: both writer tests FAIL. |
| GC-WR-05 | closed | **Does not hold as recorded.** The code closes the measured shape; the row's cited tests are vacuous for one shape (GC2-WR-02, GC2-IN-01). | Unusable-entry shape (d) off: **both cited tests PASS**. Only the uncited `test_every_declared_mutant_is_killed_by_its_named_control` fails. Duplicate shape (e) off: the unit test FAILS; the cited killer passes. Entry-count shape (f) off: **every test passes, including the sweep**. |
| GC-WR-06 | closed | **Holds.** | Old regex: FAILS on `registry_v1_8_draft2.json`. |
| GC-WR-07 | closed | **Holds.** | Row 0 removed: FAILS (`exists=None` gives `SOURCE_PATH_ABSENT`). |
| GC-WR-08 | closed | **Holds with a neighbour gap** (GC2-WR-04, GC2-IN-06). | Old interpreter token: FAILS. Runner rule off: FAILS. `cd` rule off: FAILS. Old scan scope: FAILS (12 documents unreached). Pin exemption off: `test_no_phase_fifteen_plan_invokes_a_bare_python` FAILS. |
| GC-WR-09 | closed | **Holds.** | Roots reverted to cwd-relative literals: FAILS under `chdir`. No other `test_demo0_*.py` carries a cwd-relative root (grep). |
| GC-IN-01 | closed | **Holds.** | NUL check removed: FAILS (its `provider_error` is no longer `PATH_NOT_REPOSITORY_RELATIVE`). `ValueError` dropped from `_run_git`: both tests FAIL, the second with `ValueError: embedded null character` from `read_blob_bytes_at`. |
| GC-IN-02 | closed | **Holds with a neighbour gap** (GC2-IN-04). | Old any-one-resolves rule: `test_the_citation_checker_rejects_a_row_with_one_invented_citation` FAILS. |
| GC-IN-03 | closed | **Holds.** | Loader forced to the working tree: all three cited tests FAIL on their `read_mode == 'blob'` assertion. |
| GC-IN-04 | corrected | **Holds with a neighbour gap** (GC2-IN-05). The new prose hard-codes the counts it calls derived. | Measured: 11 mutants, 17 targets. PM-09 has 6 targets and **4** distinct killers, not three. |
| GC-IN-05 | closed | **Holds.** | Temporary path set to the output path: FAILS (`FileNotFoundError`; the previous record is destroyed). |
| GC-IN-06 | closed | **Holds.** | `except` narrowed to a different type: FAILS (uncaught `AuthorityRecordInvalidError`). |

## Question 2: GC-WR-01 specifically

**Holds.**

- `evaluate_authoritative_population` (`demo0_population_gate.py:500-611`) accepts no population
  content. Its signature is pinned keyword-only to `{ems_repository_root, commit}`.
- It validates `commit` with `fullmatch` against `[0-9a-f]{40}`. `None`, `""`, `"deadbeef"`,
  `"not-a-commit"`, 39 zeros, 40 uppercase `A`, and `12345` are each refused before any read.
  The spy's call count is 0.
- It performs its own blob read.
- A loader result missing any of the four keys is refused by name, never with `KeyError`. So is
  one carrying `read_mode: 'working_tree'`.
- The test that formerly enshrined the bypass, `test_a_non_blob_population_read_is_never_authority`,
  now asserts refusal on five legs. Leg (e) proves that even a working-tree read injected through
  the loader seam is BLOCKED.

The residual that remains is the provenance of the caller-supplied root and object name. It is a
different class; see GC2-IN-03.

## Question 4: the six round-1 CRITICAL probes, re-run at HEAD

| ID | Probe | Result at HEAD |
|---|---|---|
| CR-01 | Scratch repository; a tracked file's mtime moved forward; then `resolve_dirty_paths`, `path_git_state`, `resolve_repository_identity`. | `.git/index` bytes **and** mtime unchanged. With `--no-optional-locks` and `GIT_OPTIONAL_LOCKS` stripped: index bytes **changed**. Holds, non-vacuously. |
| CR-02 | `EMS-CTRL-081` / `"ems-ctrl-050 "` substituted for 050 in both sources. | `BLOCKED POPULATION_ID_SET_MISMATCH: missing: ['EMS-CTRL-050']; unexpected: [...]`. With that one arm removed, the sweep reports exactly `PM-10 ... survived`. Holds. |
| CR-03 | 80 IDs plus `{"name":"no id"}`, `{"control_id":81}`, `None`. | `BLOCKED POPULATION_CATALOG_MALFORMED ... indices [80, 81, 82]`. Holds. |
| CR-04 | `POPULATION_BLOCKING_REASONS = ()`, then `_sweep_problems(_MUTANTS)`. | **17 declared targets, 17 problems, all 17 "survived".** Holds. |
| CR-05 | Builder with the EMS identity's `commit: None`; gate called directly with `commit=None`. | Both `BLOCKED POPULATION_AUTHORITY_UNRESOLVED: no resolved EMS commit (observed None)`; `read_mode: None`; 0 validated IDs. Holds. |
| CR-06 | Absent + ignored + draft path, with a record for another path; untracked draft with a bound record. | `UNRESOLVED SOURCE_PATH_ABSENT`; `CANDIDATE SOURCE_DRAFT_NAMED`. Holds. |

## Question 5: D15-19 (option C)

**Implemented exactly.** `classify_source` (`demo0_source_classifier.py:295-350`) checks its rows
in this order:

1. Row 0 (non-bool facts).
2. `read_failed`.
3. `not exists`.
4. `ignored`.
5. `draft_named`.
6. `not tracked`.
7. `modified`.

Only then does it consult activation, and only in the branch that would otherwise return
`PUBLISHED`.

Row 0 sits above every row, so it cannot promote anything. With activation hoisted above rows 1-6,
both named D15-19 tests FAIL:

- `test_activation_precedence_matches_the_recorded_d15_19_ruling`;
- `test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19`.

GC2-WR-01 does not breach D15-19. Its self-activation can only relabel a row that is already
`PUBLISHED`.

## Question 6: the 15-REVIEW-DISPOSITIONS.md amendment

**Append-only, in raw bytes.** The `3be830fedf` blob (25753 bytes) is an exact raw-byte prefix of
the working file (35259 bytes, LF only). `git diff --numstat 67dfd782ef HEAD` reports `65 0`.

The amendment table names exactly the ten rows, and each pairing matches
`_EXPECTED_AMENDMENT_PAIRINGS`:

| Superseded row | Superseding finding |
|---|---|
| CR-03 | GC-WR-05 |
| CR-05 | GC-WR-01 |
| CR-06 | GC-WR-02 |
| WR-01 | GC-WR-07 |
| WR-04 | GC-WR-04 |
| WR-09 | GC-WR-03 |
| WR-10 | GC-WR-06 |
| WR-12 | GC-WR-08 |
| IN-05 | GC-IN-01 |
| IN-07 | GC-IN-03 |

Its prose carries two errors, recorded under GC2-IN-05: a mis-cited plan in the GC-WR-05 row, and
a misattributed checksum disclosure in the GC-WR-06 and GC-WR-07 rows.

## Rulings in force, and how they were implemented

The six-line pin (developer ruling 2026-09-10, second entry) is **implemented exactly**.

- **The pin exempts exactly the ruled lines.** With the exemption switched off, the widened gate's
  hits over the committed tree are exactly the six ruled lines: `15-01:115`, `15-02:175`,
  `15-03:165`, `15-06:248`, `15-06:257`, `15-11:229`.
- **No wider exemption is hidden.** None of the six also carries an unbound-interpreter
  offence, so exempting the whole line hides no second offence.
- **The pin cannot widen later.** A pin is a sha256 of the line's own text, so it cannot drift
  onto other content.

I did not re-rule any of the following, and I recommend no change to them:

- D15-19 option C.
- AUTH-01 remaining unticked.
- The in-place correction of 15-RESEARCH.md's ten commands (`15-RESEARCH.md:1134`).
- The pinned SUMMARY lines.
- The spent round-2 full-suite run.

## Orchestrator leads (round-2 notes)

| Lead | Verdict | Evidence |
|---|---|---|
| 15-19: arm 9's third new shape has no mutant leg | **Confirmed, and stronger.** | Shape (f) cannot fire without another shape firing too. No test fails when it is removed. See GC2-IN-01. |
| 15-20: 23/23 recorded before Task 2 added 3 tests | Confirmed. Process only. | `15-20-SUMMARY.md:66,111` record 23; `:90` records 26. GC-WR-09's test is non-vacuous under `chdir` (measured). |
| 15-21: row-0 docstring labelled "GC-WR-06/07" | Confirmed. | `demo0_source_classifier.py:234`. Row 0 is GC-WR-07 only. See GC2-IN-05. |
| 15-21, 15-22: sha256+size given instead of the literal `git diff --quiet` | Equivalent evidence. No finding. | |
| 15-22: autocrlf scratch-fixture asymmetry | **Confirmed in code, and wider than stated.** | `_git_env` forces `GIT_CONFIG_NOSYSTEM=1` on every reader call, not only `status`. Its docstring says three values are forced; five are. Fail-closed today. See GC2-IN-07. |
| 15-24: fixed-order contradiction list; non-bool drift skipped | **Refuted as reachable.** | `write_authority_record` validates against the schema first. The schema types the drift flag `boolean` and both counts `integer`. Drift `None`, drift `'yes'`, and a `None` count are all refused by the schema (measured). No fixture depends on the list order: both writer tests assert only the raise. |
| 15-25: the soft-wrap guard cannot exempt a line after an unbound module flag | **Refuted for that exact shape; confirmed for a neighbour.** | A previous line ending in an unbound interpreter's `-m` is itself flagged, so the pair is still reported. A previous line ending in *any other* `-m` (for example, a commit command's message flag) exempts a bare runner on the next line, and nothing flags it. See GC2-WR-04. |
| 15-25: `e39b028af8` is bisect-red | Confirmed. Historical. | The sequencing was required by the first ruling. It cannot be changed without rewriting history. Not a finding. |
| 15-26: GC-WR-06/07 rows claim the checksum disclosure | **Confirmed.** | See GC2-IN-05. The GC-WR-02 row's clause "since the tracked files already carried uncommitted edits" faithfully relays `15-21-SUMMARY.md:253-256`. The historical tree state itself cannot be re-measured now. |
| 15-27: section inserted above the footer | Process only. Append-only in substance. | |

## Narrative Findings (AI reviewer)

## Warnings

### GC2-WR-01: A file can still be its own activation record, through an alternate spelling of its path (GC-WR-02 neighbour)

**File:** `src/hayes_verify/demo0_source_classifier.py:200-207`;
`src/hayes_verify/demo0_authority_record.py:282-294`

**Issue:** T-15-333's refusal is `activation_record_path == source_path`, which is exact string
equality. The binding check at `:206` is the same kind of comparison. The resolver's pre-check at
`demo0_authority_record.py:282-284` repeats it. Nothing canonicalises either path.

In the pure layer, with the source `registry/control_catalog.yaml` and a record naming itself,
each of these record-path spellings reached `ACTIVATED`:

- `./registry/control_catalog.yaml`
- `registry//control_catalog.yaml`
- `registry/./control_catalog.yaml`
- `registry\control_catalog.yaml`
- `Registry/Control_Catalog.yaml`

(All measured through `classify_from_git_state`.)

**The reader-backed resolver**, which exists to close this residual, has the same gap. In a
scratch repository, `registry/source.json` was committed carrying
`{"activation_record_path": "./registry/source.json", "activated_source_path": "registry/source.json"}`.
Then
`classify_source_with_activation_record("registry/source.json", activation_record_path="./registry/source.json", ...)`
returned **`ACTIVATED`**:

- `path_git_state("./registry/source.json")` measures the source file itself: tracked, clean.
- `read_blob_bytes_at(head, "./registry/source.json")` resolves `HEAD:./registry/source.json`
  relative to the `-C` root, and returns the file's own bytes.
- The echoed `path` equals the record path, so the binding check passes.

The other four spellings fail closed in the resolver only by accident of git's own parsing: the
blob lookup misses, or `ls-files` is case-sensitive.

D15-19 caps the harm at relabelling a genuinely `PUBLISHED` row, so admission does not change.
But "a file cannot be its own activation authority" (`:157-158`) is false for this input. That is
the round-1 lesson: the measured shape closed, and the neighbour did not.

**Fix:** Refuse any record path that is not already in canonical form, and compare
case-insensitively on this platform. Put this in the pure predicate, so the resolver inherits it:

```python
import posixpath

def _is_canonical_relative(path: str) -> bool:
    return (is_repository_relative_path(path) and "\\" not in path
            and posixpath.normpath(path) == path)

# in published_activation_record, replacing the two raw comparisons:
if not _is_canonical_relative(activation_record_path):
    return False
if activation_record_path.casefold() == source_path.casefold():
    return False
```

Apply the same canonical-form check at `demo0_authority_record.py:282` before any read. Add the
five spellings above as legs of `test_an_activation_record_naming_itself_never_activates`. Add the
leading-`./` spelling as a resolver leg in
`test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path`.

### GC2-WR-02: GC-WR-05's cited tests stay green with unusable-entry detection removed

**File:** `tests/test_demo0_population_gate.py:242-300` (assertions `:270-273`);
`src/hayes_verify/demo0_population_gate.py:355-369`; `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md:69`

**Issue:** The GC-WR-05 row cites two tests:

- `test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused`
- `test_a_corroborator_with_unusable_or_duplicate_entries_is_refused_by_its_own_arm`

I neutralised shape (d), the finding's central fix, with
`corroborator_has_unusable_entries = False` (`:355`). **Both cited tests passed.**

- **The unit test.** Its unusable legs assert only that `BLOCKING_REASON` starts with
  `POPULATION_CORROBORATOR_DISAGREEMENT:` and contains `"80"`. Appending one unusable entry also
  trips shape (f): "corroborator carries 81 entries but declares scope_count 80". That message
  contains `80`, so the leg is satisfied by the wrong shape.
- **The mutation-file killer.** It is the uniform "assert READY on the real sources" body. It
  passes under any gate change that leaves the real corroborator READY, which GC-IN-04's own
  correction states.

The only test that failed was the **uncited**
`test_every_declared_mutant_is_killed_by_its_named_control`. Its sweep steps 2-3 match PM-09e's
substring `corroborator entries without a usable string control_id at indices [80]` against the
gate's own `BLOCKING_REASON`.

By the standard this re-review was asked to apply, a `closed` row whose named tests do not fail
with the fix neutralised is itself a defect. The same applies to the duplicate shape (e): the
cited killer passes with it off, and only the unit test and the sweep fail.

**Fix:**

1. In the unit test, assert each leg's own detail text rather than `"80"`:
   - `f"without a usable string control_id at indices [{len(base_ids)}]"` for the unusable legs;
   - `"duplicate corroborator control IDs: ['EMS-CTRL-050']"` for the duplicate leg.
2. Append a dated correction to `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`. It should cite
   `tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control`
   as the check that enforces the shapes, and it should not edit the existing row.

### GC2-WR-03: `demo0_authority_record` still expands directories with `rglob`, so an unreadable subdirectory silently drops CANDIDATE files (GC-WR-03 neighbour)

**File:** `src/hayes_verify/demo0_authority_record.py:363-372` (`rglob` at `:366`);
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md:67`

**Issue:** 15-23 replaced every `rglob` in `demo0_component_discovery.py` with the raising
`_walk_files`. The disposition row describes this as "replacing every rglob call site".
`_discovered_path_classifications` still calls `full_path.rglob("*")`, and that call swallows
`PermissionError` on this platform. That is the exact behaviour GC-WR-03 leg 2 measured.

Measured in a scratch repository:

- **Readable:** `comp/a.py` (committed) and `comp/locked/b.py` (untracked) gave
  `[('comp/a.py', 'PUBLISHED'), ('comp/locked/b.py', 'CANDIDATE')]`.
- **`comp/locked/` denied:** `[('comp/a.py', 'PUBLISHED')]`, and `_component_git_tracking_note`
  returned `''`.

The untracked CANDIDATE file vanishes, and the component's structured field and its note both read
as fully published. IN-04 made this field the one a Phase 16 consumer reads "instead of parsing
prose". This is a read failure silently narrowing a result, the class WR-09 and GC-WR-03 exist to
refuse. It is in the fail-open direction.

**Fix:** Walk with the raising walker, and record a failure as UNRESOLVED rather than omitting it.
The schema already permits the `UNRESOLVED`/`SOURCE_READ_FAILED` pairing:

```python
try:
    candidates = [p for p in _walk_files(full_path)            # from demo0_component_discovery
                  if "__pycache__" not in p.parts]
except OSError:
    file_paths_unresolved.append(rel_path)   # emitted as UNRESOLVED / SOURCE_READ_FAILED
```

Add a denied-subdirectory test beside `test_every_component_carries_structured_path_classifications`,
and correct the disposition wording forward.

### GC2-WR-04: The widened interpreter-binding detector still misses runner-name case variants, list-item commands, and directory changes in subshells; the soft-wrap guard exempts after any trailing `-m` (GC-WR-08 neighbour)

**File:** `tests/test_demo0_phase_governance.py:147`, `:151-153`, `:165`, `:173`, `:205-213`

**Issue:** GC-WR-08's own rationale for making the interpreter token case-insensitive is that
Windows resolves the name case-insensitively. That rationale applies equally to the runner console
script, but `_RUNNER_INVOCATION` (`:151`) is compiled case-sensitively.

Measured through `_bare_python_invocations`, none of the following is flagged:

```text
PYTEST tests/x.py
Pytest -q tests/
py.test tests/x.py
uvx pytest tests/
poetry run pytest tests/
- pytest tests/x.py
1. pytest tests/x.py
(cd ../hayes-aa4-runtime-promotion && .venv/Scripts/python.exe -m pytest)
pushd ../hayes-aa4-runtime-promotion && .venv/Scripts/python.exe -m pytest
Set-Location ../hayes-aa4-runtime-promotion; .venv/Scripts/python.exe -m pytest
```

Why each is missed:

- **Case variants:** `_RUNNER_INVOCATION` is case-sensitive.
- **The legacy dotted alias and `uvx`:** neither is in the invocation pattern.
- **List-item commands:** `_COMMAND_START` (`:147`) has no list-marker start.
- **`(cd`:** `_DIRECTORY_CHANGE` (`:165`) does not accept `(` before `cd`.
- **`pushd` and `Set-Location`:** they are not `cd`.

**The soft-wrap guard** (`:173`, `:205-213`) exempts a bare runner at the start of a line whenever
the previous line ends in `-m`, whatever preceded that `-m`. Measured with this two-line text, the
runner line is exempt and nothing is reported:

```text
Record the change with git commit -m
pytest tests/x.py
```

The orchestrator's exact shape is still caught: a previous line ending in an unbound interpreter
and its `-m` is itself flagged. The looser shape above is not.

**Fix:**

- Compile `_RUNNER_INVOCATION` with `re.IGNORECASE`, and widen it to
  `(?:(?:uv\s+run|uvx|poetry\s+run|pdm\s+run|hatch\s+run|pipx\s+run)\s+)?(?:py\.test|pytest)`.
  Build the pattern from fragments, per the file's self-scanning discipline.
- Add `\(`, `(?:[-*+]|\d+\.)\s+` and `\|\|` to `_COMMAND_START`.
- Match `(?:^|[`;&|(]|\s)(?:cd|pushd|chdir|Set-Location|sl)\s+\S` in `_DIRECTORY_CHANGE`.
- Honour the soft-wrap guard only when the previous line's trailing `-m` follows an interpreter
  token that `_BOUND_PREFIX` accepts.
- Add each missed form above as a leg of
  `test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes`.
- Before widening, re-measure the tree against the pin. The six pinned lines stay exact by
  construction, and a new hit must be ruled on by the developer, not pinned by an executor.

## Info

### GC2-IN-01: Arm 9's "sixth independent shape" cannot fire alone, and no test enforces it

**File:** `src/hayes_verify/demo0_population_gate.py:33-48`, `:357-361`;
`15-19-SUMMARY.md:36`; `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md:69`

**Issue:** Let `U` be the corroborator's unique usable IDs, `D` its duplicate extras, and `I` its
unusable entries. Then the entry count is `|U| + D + I`.

Suppose none of shapes (a)-(e) fires:

- `U` equals the catalog set, so (a) is silent.
- The declared count is readable and equals the catalog's unique count, which is `|U|`, so (b)
  and (c) are silent.
- `D = I = 0`, so (d) and (e) are silent.

Then the entry count equals the declared count, and (f) cannot fire. Shape (f) is logically
subsumed by the other five. I confirmed this against 40000 randomised corroborators: in 0 cases
did (f) fire alone.

With (f) removed, every test passes, including the sweep. So:

- the gate docstring's "six independent disagreements" is inaccurate;
- the disposition row's "six independently-checked disagreement shapes" is inaccurate;
- 15-19's disclosure that (f) "is covered by the unit test's ... assertions" is false: nothing
  covers it, and nothing can isolate it.

This does no harm to behaviour, which is fail-closed.

**Fix:** Either delete (f) and describe arm 9 as five shapes, or keep its detail line and state in
the docstring that it is redundant by construction, citing the identity above. Correct the
disposition forward.

### GC2-IN-02: The activation-fact AST guard misses facts passed by `**` unpacking, and scans only `demo0_*.py`

**File:** `tests/test_demo0_authority_record.py:882-950` (`:919`, `:943`)

**Issue:** `visit_Call` collects only keywords where `kw.arg is not None`. This call site
therefore produces an empty site set (measured):

```python
kw = {"activation_record": r, "activation_record_git_state": s}
classify_from_git_state(p, s, **kw)
```

The glob also limits the guard to `src/hayes_verify/demo0_*.py`. Phase 16's row builder,
whatever it is named, would be outside it. The guard is what makes
`classify_source_with_activation_record` "the only production producer" of activation facts
(T-15-337).

**Fix:** Treat any `**` keyword (`kw.arg is None`) on a call to `classify_source`,
`classify_from_git_state` or `published_activation_record` as a site. Widen the glob to
`src/hayes_verify/*.py`, and add both shapes to the non-vacuity test.

### GC2-IN-03: The population gate reads from a caller-chosen root at any 40-hex object name, including a tree or a non-HEAD commit

**File:** `src/hayes_verify/demo0_population_gate.py:177`, `:557`, `:566`, `:608-611`

**Issue:** `_FULL_COMMIT_RE` checks shape only. Measured in a scratch repository:

- **An unrelated repository's HEAD:** READY, `read_mode: blob`.
- **The previous commit, while HEAD holds 79 controls:** READY.
- **The previous commit's *tree* object name passed as `commit`:** READY.

The docstring and the GC-WR-01 row say "a validated full-40-hex commit" and "a resolved EMS
commit". The result carries no record of which object was read, so a consumer cannot bind it to
`ems.resolved_commit`. None of this is reachable today, because the builder passes exactly
`ems_identity["commit"]` from `rev-parse HEAD`.

**Fix:** Check `cat-file -t <object>` equals `commit` in the gate; `cat-file` is already
allowlisted. Return `read_commit` in the result, and have `_semantic_contradictions` refuse a
record whose `read_commit` differs from `ems.resolved_commit`.

### GC2-IN-04: The every-citation rule silently drops a bare test name that precedes the first file mention

**File:** `tests/test_demo0_review_dispositions.py:170-182`

**Issue:** Consider this cell:

```text
test_this_name_is_invented, then tests/test_demo0_git_reader.py::test_a_nul_byte_in_a_path_is_a_named_refusal_not_an_exception
```

`_citations` returns only the real citation. `_closed_row_problems` returns `[]` (measured). The
invented name has no preceding file mention, so `_nearest_preceding_file` returns `None` and the
token is discarded rather than reported. This is GC-IN-02's own defect class, one position over.

**Fix:** Report a bare `test_` token or `::name` with no preceding file mention as an unresolvable
citation. Do not skip it.

### GC2-IN-05: Round-2 records and docstrings carry six prose claims the evidence does not support

**File:** `15-REVIEW-DISPOSITIONS.md:285-287`; `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md:69-71`, `:77`;
`tests/test_demo0_population_gate_mutation_kills.py:14`, `:49-50`;
`src/hayes_verify/demo0_source_classifier.py:234`

**Issue:**

1. **The amendment's GC-WR-05 row cites the wrong plan.** It credits the sixth-shape disclosure to
   "plan `15-18`'s SUMMARY". The disclosure is at `15-19-SUMMARY.md:36`.
2. **The checksum disclosure is misattributed.** The GC-WR-06 and GC-WR-07 rows, in both records,
   say the byte-exact checksum disclosure applies to their own REDs. Those REDs were pre-fix
   behavioural pytest failures (`15-GAP-RED-OBSERVATIONS.md:2891-2935`). The checksum proof covers
   only 15-21 Task 2's two GC-WR-02 neutralised controls (`15-21-SUMMARY.md:240-256`).
3. **The GC-IN-04 row overstates what now derives the counts.** It says both docstrings "now
   derive rather than hard-code the figure". The mutation-kills module docstring (`:14`) hard-codes
   "11 mutants and 17 targets", and calls them "derived -- never hand-counted" by a test that
   asserts neither number. That is the GC-IN-04 defect, re-created.
4. **The PM-09 killer count is wrong.** `:49-50` says "three distinct killers". Measured: 4.
5. **The GC-WR-05 row overstates arm 9.** It says "six independently-checked disagreement shapes"
   (see GC2-IN-01).
6. **Row 0 is mislabelled.** `classify_source`'s row-0 docstring says "GC-WR-06/07 residual of
   WR-01". Row 0 is GC-WR-07 only.

**Fix:** For the three records, append dated corrections, never rewriting prior rows. The two
disposition records are append-only by their own tests. For the docstrings:

- replace the hard-coded counts with a pointer to the test that derives them, or add an assertion
  pinning the docstring figure to `_MUTANTS`;
- correct "three" to "four";
- correct the row-0 label.

### GC2-IN-06: The scan exemption is pinned to two review names, while the record directs every further review to a new document the gate scans

**File:** `tests/test_demo0_phase_governance.py:94-96`;
`test_every_phase_fifteen_document_is_reached_by_the_scanner`;
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md:15-19`, `:116-120`

**Issue:** The disposition record requires further reviews to go to "a new, standalone document".
This document is one. It matches `15-*.md`, so it is scanned, and the exemption set is pinned to
exactly `{15-REVIEW.md, 15-REVIEW-GAPCLOSURE.md}`. A review that quotes a measured offender
outside a fence therefore turns `test_no_phase_fifteen_plan_invokes_a_bare_python` red. The pinned
exemption test forbids the obvious remedy of adding a name.

This review stays green only because it fences every quoted form. That works only because this
file is neither a plan nor a summary.

**Fix:** State this constraint in the "Re-review path" section of the disposition record. Do not
widen the exemption by name.

### GC2-IN-07: The reader ignores system and global git configuration on every call, and its docstring undercounts the forced values

**File:** `src/hayes_verify/demo0_git_reader.py:271-286`; `tests/test_demo0_authority_record.py`
(`_init_scratch_repository` docstring)

**Issue:** `_git_env` forces five values: `GIT_CONFIG_NOSYSTEM=1`, `GIT_TERMINAL_PROMPT=0`,
`GIT_OPTIONAL_LOCKS=0`, `GIT_LITERAL_PATHSPECS=1` and `LC_ALL=C`. Its docstring says "Three values
are then forced".

`GIT_CONFIG_NOSYSTEM` applies to every reader call, not only `status`. This is the 15-22
asymmetry. The user's own git applies the system `core.autocrlf=true`, while the reader does not.
So a working tree checked out under that setting can read `modified: True` to the reader when it
reads clean to the user.

Today the direction is fail-closed: modified means CANDIDATE. The orchestrator measured both real
repositories identical. The 15-22 fixture docstring says the override applies "on its `status`
call", which is narrower than the code.

**Fix:** Name all five forced values in the docstring. State that system configuration is
excluded deliberately, and that `modified` is therefore measured under repository-level
configuration only. Correct the fixture docstring.

---

_Reviewed: 2026-09-10_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
