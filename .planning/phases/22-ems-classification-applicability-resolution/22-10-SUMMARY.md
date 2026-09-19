---
phase: 22-ems-classification-applicability-resolution
plan: 10
subsystem: applicability-resolution
tags: [gap-closure, round-2, gc-cr-01, gc-in-01, gc-wr-02, gc-wr-03, in-02, d22-06, d22-07, d22-08, tdd, strict-json]
status: complete

# Dependency graph
requires:
  - phase: 22-ems-classification-applicability-resolution
    provides: "22-09's module and test file: _parse_document, _document_readable, _DOCUMENT_PARSE_FAILURES, uncited_resolutions, SOURCE_UNREAD_CODES, the stage chain, the stand-in guard; 22-REVIEW-GAPCLOSURE.md GC-CR-01, GC-IN-01, GC-WR-02, GC-WR-03"
provides:
  - "A strict registry reader: _parse_document passes object_pairs_hook=_refuse_duplicate_members and parse_constant=_refuse_non_standard_constant, both looked up at call time, raising the private _NonInteroperableJsonError(ValueError)"
  - "_UNREADABLE_DOCUMENT, a private parse-failure sentinel; _document_readable is identity with it, so the bytes null are a read document"
  - "_code_is_source_unread and _is_unresolved_applicability; uncited_resolutions exempts a record only when both hold"
  - "Six new tests (43 items) and five new load-bearing legs; test_the_document_unreadable_check_is_load_bearing re-pointed to the sentinel"
affects: [23-supported-control-profile]

# Actuals (#2632)
actuals:
  tokens: 10600    # chars/4 over the added lines of the two task commits; excludes this SUMMARY
  tasks: 2
  commits: 2
  plan_head_before: ed95c411aa1b981328d7a6ebb0ed1b68a6a424c5

tech-stack:
  added: []
  patterns:
    - "A document whose reading depends on which duplicate member a parser keeps has no single reading, so it is refused at the bytes-to-document step under the existing unreadable code"
    - "A parse-failure sentinel is a private object(), never a value the parser itself can return"
    - "An exemption predicate tests the type before set membership, so an unhashable value is reported rather than raising"

key-files:
  created:
    - .planning/phases/22-ems-classification-applicability-resolution/22-10-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_applicability_resolution.py
    - tests/test_demo1a_applicability_resolution.py
    - .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md

key-decisions:
  - "Repeated member names and non-standard constants refuse EMS_SOURCE_DOCUMENT_UNREADABLE. No code was added, so RESOLUTION_CODES stays sixteen, in the same order (planner's design decision 1, applied as written)."
  - "The hook names are referenced inside _parse_document's body, never bound as defaults, so a leg can rebind either on the module."
  - "test_the_document_unreadable_check_is_load_bearing now passes document=r._UNREADABLE_DOCUMENT, with one added docstring sentence. That change is the GC-IN-01 fix, not collateral. Its name, neutralisation and both assertions are unchanged."

patterns-established:
  - "_Members / _RawToken / _json_text / _repeat build JSON text that a Python dict cannot represent, so a test can plant a repeated member or a bare NaN at any depth"

requirements-completed: [APPLIC-01, APPLIC-02, APPLIC-03]  # the plan's own list; REQUIREMENTS.md not ticked (override 10)

duration: about 60 min
completed: 2026-09-19
---

# Phase 22 Plan 10: GC-CR-01 Strict Reader, GC-IN-01 Sentinel, GC-WR-02/03 Unread Exemption Summary

**What changed.** The registry reader is now strict. Any JSON object that repeats a member name,
at any depth, makes the bytes `EMS_SOURCE_DOCUMENT_UNREADABLE`, and so does a `NaN`, `Infinity`
or `-Infinity` token. Both entry points give one citation. Before this plan, all 32 planted
documents resolved `RESOLVED_NOT_APPLICABLE` by last-wins parsing. A `null` registry blob is now
read, and refuses `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED` exactly as `{}` does. The D22-06
audit gate reports a record whose `code` is a list or a mapping instead of raising `TypeError`. It
also exempts an unread-code record only when that record's applicability is exactly
`APPLICABILITY_UNRESOLVED`. The real pinned blob parses to the identical document, so D22-07's
eighty unresolved controls are unchanged.

## Performance

- **Duration:** about 60 min, including a 24.2-min DEMO-0 regression and a 13.0-min glob
- **Started:** 2026-09-19T06:00:01Z (UTC)
- **Completed:** 2026-09-19T06:58Z (UTC)
- **Tasks:** 2
- **Files modified:** 3 (plus this SUMMARY)

## Task Commits

| Task | Commit | Files (exactly, from `git show --name-status --format= HEAD`) |
|------|--------|------|
| 1 -- strict reader, sentinel, unread exemption; 43 reproductions | `0940af6538` | `M src/hayes_verify/demo1a_applicability_resolution.py`, `M tests/test_demo1a_applicability_resolution.py` |
| 2 -- five load-bearing legs; RED sections 22-10 Task 1 and Task 2 | `0c3c3c1e6f` | `M .planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md`, `M tests/test_demo1a_applicability_resolution.py` |

## Preconditions (Task 1), as measured

- `git merge-base --is-ancestor 2bfe40992f HEAD`: `EXIT=0`.
- Both files clean at plan start: `EXIT=0`.
- `22-10-PLAN.md` and `22-11-PLAN.md` are tracked: `EXIT=0`.
- Porcelain: 265 lines. `../ems` porcelain: 116 lines, `EXIT=0`.
- Collect-only of the applicability file: `225 tests collected in 0.18s`.

## RED evidence (Task 1, against the committed module at `ed95c411aa`)

The 43 new items were written first. They were run with `-k` against the unedited module, and
`git diff --quiet` on the module printed `MODULE_UNCHANGED_EXIT=0`. The file collected
`268 tests collected in 0.30s`.

- Summary line, verbatim: **`41 failed, 2 passed, 225 deselected in 29.78s`**.
- Pre-registered: `41 failed, 2 passed`. It matched.
- The two passing items are exactly the pre-registered two:
  - `test_an_unhashable_record_code_is_reported_rather_than_raising[set_of_unread_code]`. It passes
    because `frozenset.__contains__` converts a `set` argument to a temporary `frozenset`, so the
    committed module never raised on it and already reported the record.
  - `test_the_real_pinned_blob_has_no_repeated_member_or_non_standard_constant`. It passes because
    it measures unaffected data.
- The 41 failures by finding, each at its first assertion and each the committed module's wrong
  answer:
  - **GC-CR-01 (32 items: 29 repetitions and 3 constants):** 32 of 32 read
    `At index 0 diff: 'RESOLVED_NOT_APPLICABLE' != 'EMS_SOURCE_DOCUMENT_UNREADABLE'`.
  - **GC-IN-01 (1 item):**
    `At index 0 diff: 'EMS_SOURCE_DOCUMENT_UNREADABLE' != 'EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED'`.
  - **GC-WR-02 (3 items):** `TypeError: unhashable type: 'list'` twice and
    `TypeError: unhashable type: 'dict'` once. Each was raised at the committed module's line 1034,
    `if record.get("code") in SOURCE_UNREAD_CODES:`.
  - **GC-WR-03 (5 items):** `AssertionError: assert () == ({'applicabil...d': 'SYN-1'},)`.

The verbatim quotes are in `22-RED-OBSERVATIONS.md` § `22-10 Task 1`.

## GREEN and verify (Task 1)

- Applicability file (backgrounded): **`268 passed in 188.96s (0:03:08)`**, as pre-registered
  (225 + 43).
- Every existing test named in the plan's second acceptance criterion passed unchanged in that
  run:
  - `test_an_unreadable_registry_document_refuses_with_one_citation` (2 items);
  - `test_a_deeply_nested_registry_document_refuses_as_unreadable` (2);
  - `test_the_document_parse_catch_is_load_bearing`;
  - `test_a_sweep_with_no_enumerable_population_returns_one_cited_refusal` (20);
  - `test_every_adjacent_precedence_stage_is_observed_in_order` (19);
  - `test_the_precedence_stage_table_matches_the_declared_code_tuple`;
  - `test_every_declared_resolution_code_is_observed_by_a_named_leg`;
  - `test_every_refusal_member_carries_a_terminal_unresolved_applicability`;
  - `test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`;
  - `test_the_eighty_resolutions_carry_the_measured_authority_distribution`.

  So did D22-08's `test_a_synthetic_rule_reaches_not_applicable`,
  `test_a_synthetic_rule_reaches_applicable` and
  `test_the_phase_closes_with_both_resolving_branches_still_reachable`.
- The second verify one-liner printed `(16, True, True, True, True, 1, 1)` and `EXIT=0`.
- ruff: `All checks passed!` for both files.
- `tests/test_lint_line_length_regression.py`: `1 failed, 7 passed in 2.98s`. `arrived:` names only
  `src/hayes_verify/demo1a_reconciliation.py`, and `left: []`. That is the baseline exactly.
- DEMO-0 regression (`tests/test_demo0_*.py`, 31 files, plus
  `tests/test_portfolio_enforced_claim_gate.py`), backgrounded after the Task 1 commit:
  **`1133 passed in 1449.80s (0:24:09)`**.
- Post-commit checks:
  - porcelain 265, with no new `??` path;
  - `../ems` porcelain `EXIT=0`, 116 lines;
  - `git diff --quiet -- pyproject.toml schemas/ src/hayes_verify/demo1a_git_reader.py src/hayes_verify/demo0_source_classifier.py` printed `EXIT=0`.

### The orchestrator's reproduction, after the fix

`./.venv/Scripts/python.exe <scratchpad>/repro_gccr01.py`. The script first prints the earlier
reproductions of the modules it imports (`repro_post06`, `repro_post07`). Its own three lines,
verbatim:

```
dup authority: EMS_SOURCE_DOCUMENT_UNREADABLE
control, no duplicate: RESOLVED_NOT_APPLICABLE
dup semantics flag: EMS_SOURCE_DOCUMENT_UNREADABLE
```

## Task 2 -- the five legs

| Leg | Neutralised form | Real answer | Neutralised answer |
|-----|------------------|-------------|--------------------|
| `test_the_repeated_member_refusal_is_load_bearing` | `_refuse_duplicate_members` -> `dict` | `EMS_SOURCE_DOCUMENT_UNREADABLE` | `RESOLVED_NOT_APPLICABLE` |
| `test_the_non_standard_constant_refusal_is_load_bearing` | `_refuse_non_standard_constant` -> `float` | `EMS_SOURCE_DOCUMENT_UNREADABLE` | `RESOLVED_NOT_APPLICABLE` |
| `test_the_parse_failure_sentinel_is_load_bearing` | `_document_readable` -> `document is not None` | `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED` | `EMS_SOURCE_DOCUMENT_UNREADABLE` |
| `test_the_unread_code_type_check_is_load_bearing` | `_code_is_source_unread` -> bare membership | `(record,)` | `TypeError` |
| `test_the_unread_record_applicability_check_is_load_bearing` | `_is_unresolved_applicability` -> `_always_passes` | `(record,)` | `()` |

- **Real module, no plugin:** the five legs read `5 passed, 268 deselected in 4.51s`.
- **Ten scratch-plugin runs** (a stub and a neutralise plugin for each leg, all in the session
  scratchpad): every run read `1 failed, 272 deselected`. Each failed at the assertion the plan
  names:
  - the stub runs at the neutralised assertion, and for the code-type leg at `DID NOT RAISE`;
  - the neutralise runs at the real assertion.

  Pre-registered: ten failures. It matched. The table is in `22-RED-OBSERVATIONS.md` § `22-10
  Task 2`.
- **Stand-in guard verify:** printed `(34, True, [])` and `EXIT=0`. That is 34 legs, up from 29.
  The file has 112 top-level `test_` functions.
- **Verify, backgrounded** (applicability file plus `tests/test_demo1a_phase22_governance.py`):
  **`279 passed in 189.04s (0:03:09)`**, as pre-registered (273 + 6).
- **ruff:** `All checks passed!`.
- **Line-length gate:** `1 failed, 7 passed in 2.45s`, with the same `arrived:` and `left: []`.
- **RED file:**
  - numstat after the commit: `153	0`, so 0 deleted lines;
  - 22 `## 22-` sections, up from 20;
  - `CR 0`.
- **Protected files:** the override 10/11 `git diff --quiet` over STATE, ROADMAP, REQUIREMENTS,
  22-CONTEXT, 22-REVIEW, 22-REVIEW-GAPCLOSURE, 22-05-PLAN, 22-08-PLAN, 21-DECISION-RECORD and
  02-06-SUMMARY printed `EXIT=0`.
- **Porcelain and `../ems`:** porcelain 265, with no new `??` path. `../ems` 116, `EXIT=0`.

## Plan-end glob

`tests/test_demo1a_*.py`, 22 files, backgrounded after the Task 2 commit:
**`946 passed in 782.43s (0:13:02)`**, as pre-registered (898 + 48).

## Figures against the pre-registration

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| Applicability file at start / after Task 1 / after Task 2 | 225 / 268 / 273 | 225 / 268 / 273 (279 with governance 6) |
| Task 1 RED | `41 failed, 2 passed` | `41 failed, 2 passed` |
| Legs | 29 -> 34 | 34 |
| Top-level `test_` functions | 101 -> 112 | 112 |
| RED sections | 20 -> 22 | 22 |
| `RESOLUTION_CODES` | 16 | 16 |
| Glob | 946 across 22 files | 946 across 22 files |
| DEMO-0 | 1133 | 1133 |
| Porcelain / `../ems` | 265 / 116 | 265 / 116 |

## Findings closed by this plan

- **GC-CR-01 (Critical): closed.** So are its residues of round-1 CR-02 (a repeated `when` or
  `rule_kind`), CR-03 (a repeated `control_id` escaping ambiguity) and WR-07 (a repeated flag).
- **Round-1 IN-02: closed in full, both halves.** Duplicate keys are no longer read last-wins, and
  `NaN`/`Infinity`/`-Infinity` are refused.
- **GC-IN-01: closed.** This supersedes 22-05-PLAN.md's "fail-closed, not changed" note by T-22-93,
  without editing that plan.
- **GC-WR-02: closed.**
- **GC-WR-03: closed.**

## Not closed by this plan

- **Left to 22-11:** GC-WR-01, GC-WR-04 and GC-WR-05. The review assigns WR-06's residue to GC-WR-01,
  so it closes there too.
- **Still open, as information:**
  - **GC-IN-02:** the citation gate proves shape, not provenance.
  - **Round-1 IN-03:** passthrough under a semantics refusal is unvalidated.
  - **IN-04:** `_with` shadows `copy`.
  - **IN-05:** blank lines before the 22-04 RED section.
  - **IN-06:** the governance reach check declares only four plans.
  - **The cited-unread-record observation (22-08).** A record with the unread code,
    `APPLICABILITY_UNRESOLVED` and citations is still not reported. `uncited_resolutions`'s
    docstring now says so explicitly.

## Deviations from Plan

None changes behaviour or a pre-registered figure. Every one is disclosed:

1. **Order of the Task 1 DEMO-0 run.** The plan's step D lists the DEMO-0 regression before the
   commit. The dispatch's hard rule 3 requires committing a finished, green task before any long
   regression. Task 1 was committed at `0940af6538` after its green verify, and the DEMO-0 run
   followed, on the committed tree. No repository file was edited while it ran.
2. **Extra test-local helpers.** Beyond the plan's four (`_Members`, `_RawToken`, `_json_text`,
   `_repeat`), the test file adds:
   - builders: `_gc_control`, `_gc_rule`, `_gc_document`, `_gc_bytes`;
   - case data: `_NON_STANDARD_CONSTANT_CASES`;
   - the real-blob test's independent reader, `_strict_parse_measurement`;
   - Task 2's `_gc_case_bytes`, which looks a case's bytes up by id.

   None is a test function or a leg. `_repeat` also asserts that the repeated name is present in
   the mapping.
3. **Real-blob test.** It additionally asserts that the resolved blob id equals the file's existing
   `_REAL_ENTRY_BLOB` (`26197f68...`). It still passed on the committed module, as pre-registered.
4. **Sweep target.** The repetition and constant tests pass `target_classification=dict(_SYN_WHEN)`
   to the sweep as well as the single call.
5. **Annotation.** `_parse_document`'s return annotation changed from `object | None` to `object`,
   because `None` no longer means failure.
6. **Case order.** `control_id_shared_first` sits after the other eight control-entry cases in
   `_REPEATED_MEMBER_CASES`, not between `control_id_null_first` and
   `control_default_applicability_result`. The ids and bytes are as the plan lists them.

## Known Stubs

None.

## Threat Flags

None. No new network endpoint, auth path, file access or schema change. The reader is stricter; it
reads nothing new.

## Self-Check: PASSED

- Files: `src/hayes_verify/demo1a_applicability_resolution.py`,
  `tests/test_demo1a_applicability_resolution.py` and
  `.planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md` exist
  and are modified at HEAD.
- Commits: `0940af6538` and `0c3c3c1e6f` are both in `git log`.
- `git rev-list --count ed95c411aa..HEAD` read `2` before this SUMMARY's commit.
