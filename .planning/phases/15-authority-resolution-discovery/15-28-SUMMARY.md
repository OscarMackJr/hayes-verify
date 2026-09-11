---
phase: 15-authority-resolution-discovery
plan: 28
subsystem: testing
tags: [gap-closure, source-classifier, authority-record, path-canonicalisation, refuse-not-normalise]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "plan 15-11's D15-19 placement ruling and plan 15-22's reader-backed resolver
      (classify_source_with_activation_record), both re-verified untouched by this plan"
provides:
  - "demo0_source_classifier.is_canonical_repository_path -- pure, refuse-not-normalise predicate
    over a repository-relative path"
  - "demo0_source_classifier.activation_record_path_is_admissible -- the single shared
    canonical-and-not-self-naming (casefold) gate both published_activation_record and the
    reader-backed resolver call"
affects: ["15-29", "15-30", "15-31", "15-32"]

tech-stack:
  added: []
  patterns:
    - "One shared admissibility predicate imported by both the pure layer and its impure caller,
      so the two cannot silently drift apart from each other (T-15-403) -- the same class of
      single-source-of-truth discipline ADMISSIBLE_AUTHORITY_CLASSIFICATIONS already uses in this
      module"
    - "Refuse, not normalise, for path canonical form -- a non-canonical spelling is an outright
      refusal, never rewritten to its canonical form first, so git's own relative-path resolution
      never becomes an input to a security-relevant decision (the developer's own stated reason
      for the ruling)"
    - "Layer-independence proof by neutralising one layer at a time, in-process, never on disk --
      restoring the old pre-check to prove the new one is load-bearing, then weakening the shared
      predicate as the classifier alone sees it to prove the pure layer holds without the
      resolver's help"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_source_classifier.py
    - src/hayes_verify/demo0_authority_record.py
    - tests/test_demo0_source_classifier.py
    - tests/test_demo0_authority_record.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "All 8 of Task 1's new self-naming spellings reach ACTIVATED on HEAD, not only the first 5 the
    plan's own objective text named (measurement beats the plan, binding overrides rule 10) --
    disclosed; the RED is stronger than anticipated, and the '2 failed' selector outcome the
    acceptance criteria require is unaffected"
  - "Task 2's RED is a spy-call RED, not a classification RED, because Task 1 was committed first
    (per the binding overrides' own atomic-commit rule): Task 1's pure-layer fix already lands
    every leg at PUBLISHED before Task 2 starts, so the resolver's own remaining defect --
    reading the record before refusing it -- shows up only in the path_git_state/read_blob_
    bytes_at spy assertions, not the classification assertion the plan's objective text
    anticipated failing. Disclosed in full in 15-GAP-RED-OBSERVATIONS.md; the review's own
    original ACTIVATED measurement (against the fully unfixed tree) is cited as the historical
    record it is, not re-measured"
  - "The Task 1 neutralised-control paragraph was corrected in a small follow-up commit after the
    harness's actual output (9 of 21 table rows fail, not only the first reached) was measured --
    an honesty correction to already-committed prose, not a reconstruction of the commit itself"

requirements-completed: []

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
actuals:
  tokens: 14832
  tasks: 2
  commits: 4
---

# Phase 15 Plan 28: GC2-WR-01, canonical-or-refuse activation-record and source paths Summary

**Two new pure helpers, `is_canonical_repository_path` and `activation_record_path_is_admissible`, close GC2-WR-01 at both the pure classifier layer and the reader-backed resolver: a file can no longer activate itself through a leading dot-slash, a doubled separator, an interior dot segment, a backslash, a trailing separator, a trailing dot or space, a colon stream suffix, a short-name segment, or another letter case -- and the resolver now refuses a non-canonical or self-naming record path before ever measuring or reading it.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 5 (2 `src/` modules, 2 test files, 1 planning record)
- **Commits:** 4 (`ab7c697099`, `c461b0f530`, `dc951abebb`, `9c90ddb8dc`)

## Accomplishments

- **`is_canonical_repository_path(path)` added.** Pure, no new import. `True` only when
  `is_repository_relative_path(path)` holds AND there is no backslash, no colon, no empty/`.`/`..`
  segment (`path.split("/")`), no segment ending in `.` or a space, and no segment matching the
  short-name shape (a tilde followed by a digit, `_SHORT_NAME_SEGMENT_RE`). Refuse, not
  normalise: it never rewrites a path, only answers whether the one given is already the one true
  spelling.
- **`activation_record_path_is_admissible(activation_record_path, *, source_path)` added.** `True`
  only when both paths are canonical AND, compared with `str.casefold()` (this platform resolves
  paths case-insensitively), the two do not name the same file. Both `published_activation_record`
  (pure layer, `demo0_source_classifier.py`) and `classify_source_with_activation_record` (reader-
  backed resolver, `demo0_authority_record.py`) call this single function, so the two layers
  cannot drift apart (T-15-403).
- **`published_activation_record`'s two raw checks (`:200-203` at HEAD) replaced with one call.**
  `:195` (`activated_source_path` exact match) and `:206` (git-state path binding) stay exactly as
  they were -- neither this plan's `<threat_model>` nor D15-19 gives either any reason to change.
- **The resolver's pre-check replaced.** `classify_source_with_activation_record` now refuses via
  `activation_record_path_is_admissible` before calling `path_git_state` or `read_blob_bytes_at`
  for the record's own path at all. The now-unused `is_repository_relative_path` import was
  dropped (grepped first: no other use in the file).
- **The row-0 docstring label corrected (GC2-IN-05 item 6).** `:234`'s "GC-WR-06/07 residual of
  WR-01" now reads "GC-WR-07 residual of WR-01" -- the only change inside `classify_source`,
  confirmed by a full diff-hunk listing against HEAD `9e99e761fd` (see below).
- **Four new/extended pure-layer tests, one new predicate table, two new resolver tests.**
  `test_an_activation_record_naming_itself_never_activates` now covers 9 spellings (the original
  exact match plus 8 alternates); `test_a_non_canonical_activation_record_path_never_activates`
  covers 9 non-self-naming non-canonical spellings plus a source-side leg; `test_a_canonical_
  record_path_in_another_case_still_activates` is the false-positive control (3 legs, all still
  `ACTIVATED`); `test_the_canonical_repository_path_predicate_is_pinned` is a 21-row table.
  `test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path` gained a
  leading-dot-slash self-naming leg with both a `path_git_state` and a `read_blob_bytes_at` spy;
  `test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling` is new, 5 legs,
  same two spies.
- **D15-19 and D15-09 re-verified.** `-k "d15_19"` across both test files:
  `2 passed, 55 deselected`, matching the plan's own acceptance criterion exactly. The broader
  `-k "d15_19 or activated_partition_is_empty or activation_fact"` selector: `5 passed, 52
  deselected`.
- **Both layers proven independently (Task 2 Step C).** Restoring the resolver's old pre-check
  in-process (Task 1's fix untouched) still lands `PUBLISHED`, but the record path is now measured
  -- proving the resolver's own fix is load-bearing for refuse-before-read specifically. Weakening
  the classifier's own shared attribute in-process makes Task 1's own leg reach `ACTIVATED` when
  called directly, while the resolver -- holding its own name binding captured at import time --
  stays green and refuses before read regardless, proving the pure layer holds on its own.
- **Post-code-change and post-commit gates.** Combined `tests/test_demo0_*.py` + line-length +
  enforced-claim gate: `216 passed`. `ruff` clean on all four edited `.py` files. No line over 100
  characters in any edited `.py` file. Governance gate (bare-interpreter scan, which does scan
  `15-GAP-RED-OBSERVATIONS.md`): `11 passed`.

## Task Commits

1. **Task 1: GC2-WR-01 pure layer** - `ab7c697099` (test+fix) -- the two new helpers, the routed
   `published_activation_record` call site, the row-0 label correction, the four new/extended
   tests, RED and neighbour-probe evidence appended to `15-GAP-RED-OBSERVATIONS.md`
2. **Correction (content only): Task 1's neutralised-control paragraph** - `c461b0f530` (docs) --
   corrected the RED-observations prose to the measured 9-of-21 table failure set, per rule 10
3. **Task 2: GC2-WR-01 reader-backed layer** - `dc951abebb` (test+fix) -- the import swap, the
   resolver's single-line pre-check replacement, the extended and new resolver tests, Step A RED
   evidence and the measured deviation from the plan's anticipated RED shape
4. **Task 2 Step B/C/D/E evidence** - `9c90ddb8dc` (docs) -- layer-independence harness output,
   the D15-19 selector results, the full diff-hunk listing proving `classify_source`'s code body
   untouched, and the post-code-change gate results

## Files Created/Modified

- `src/hayes_verify/demo0_source_classifier.py` -- `is_canonical_repository_path` and
  `activation_record_path_is_admissible` added (after `is_repository_relative_path`, no new
  import); `published_activation_record`'s two raw checks replaced with one call, its docstring
  updated; the row-0 docstring label corrected. Still exactly three imports
  (`__future__`, `re`, `typing`).
- `src/hayes_verify/demo0_authority_record.py` -- `activation_record_path_is_admissible` imported
  in place of `is_repository_relative_path`; the resolver's pre-check replaced with the single
  admissibility call; its docstring's step 2 updated to name the new helper and the ruling.
- `tests/test_demo0_source_classifier.py` -- one test extended to 9 self-naming spellings, three
  new tests (non-canonical-record refusal with a source-side leg, the case-differing positive
  control, the 21-row predicate table).
- `tests/test_demo0_authority_record.py` -- one test extended with a leading-dot-slash self-naming
  leg (two spies); one new test, 5 non-canonical-spelling legs (two spies each).
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-28` (both tasks' RED captures, the neighbour-probe table, the predicate-table
  neutralised control, the per-spelling HEAD outcome table, both Step C layer-independence
  harnesses, the diff-hunk listing, and the post-code-change gate block). The pre-existing
  273102-byte prefix stayed byte-identical up to the append point.

## Decisions Made

- **Measurement over the plan's own five-spelling claim (Task 1).** See key-decisions above; all
  8 new self-naming legs reach `ACTIVATED` on HEAD, not only the first 5.
- **The Task-1-before-Task-2 commit ordering changed what Task 2's own RED could observe.** See
  key-decisions above -- a spy-call RED, not a classification RED.
- **Task 1's neutralised-control paragraph corrected after measurement**, in its own small,
  content-only commit.

## Deviations from Plan

### Auto-fixed issues

**1. [Rule 3 - blocking] Two `ruff` findings in `is_canonical_repository_path` fixed inline before
Task 1's commit.** `PIE810` (merge the two `.endswith(...)` calls into one tuple call) and
`SIM103` (return the negated `any(...)` directly instead of an `if`/`return False`/`return True`
ladder). Both fixed by hand (never `ruff check --fix`, per the standing rules); re-verified
`ruff clean` and the full classifier test file still `30 passed` afterward. Commit `ab7c697099`.

### Measurement/process disclosures (Rule 10)

**1. All 8 of Task 1's new self-naming spellings reach `ACTIVATED` on HEAD, not only the first
5.** The plan's own objective text named five spellings the reviewer measured (leading dot-slash,
doubled separator, interior dot segment, backslash, another letter case) and the action text said
"the first five legs give `ACTIVATED`." A throwaway probe measured all 8 new legs directly against
HEAD before the test bodies were written: **every one** -- including full upper case, trailing
separator, and trailing dot on the last segment -- reaches `ACTIVATED`, because nothing on HEAD
canonicalises the record path at all; only the raw exact-equality check (self-naming, exact
spelling only) and `is_repository_relative_path` (confinement, not canonicalisation) gate it. This
is a stronger RED than the plan described, not a weaker one -- the `2 failed` selector result the
acceptance criteria require is unaffected. Recorded in `15-GAP-RED-OBSERVATIONS.md` under
`## Plan 15-28` > `### Task 1 -- GC2-WR-01 pure-layer RED`.

**2. Task 2's RED is a spy-call RED, not the classification RED the plan anticipated.** The plan's
action text expected the self-naming leading-dot-slash leg's *classification* assertion to fail
with `AssertionError` ("On HEAD this leg gives `ACTIVATED`, as the reviewer measured"). That
measurement is the reviewer's own, made against the fully unfixed tree at plan dispatch
(`b14e590644`). Because Task 1 was committed before Task 2 began (per the binding overrides' own
atomic-commit-per-task rule), Task 1's pure-layer fix already routes every classification the
resolver reaches through `activation_record_path_is_admissible` -- so, measured directly on the
current tree, **every Task 2 leg's classification already reads `PUBLISHED`, not `ACTIVATED`**,
even before the resolver's own pre-check is touched. What remained broken, and what both Task 2
tests' spy assertions actually caught, is refuse-*before*-read: `path_git_state` (and, where
reached, `read_blob_bytes_at`) was still being called for the record's own non-canonical spelling.
This is still a genuinely behavioural RED (an observed extra entry in a spy's own call list, never
a missing-symbol error) -- the `2 failed` selector outcome the plan's acceptance criteria require
is unaffected, only the specific assertion each test fails on differs from the plan's prediction.
The reviewer's own original `ACTIVATED` measurement (against the fully unfixed tree) is cited in
`15-GAP-RED-OBSERVATIONS.md` as the historical record it is, and is not claimed to be
re-reproduced from this point forward. Full per-spelling HEAD outcome table recorded under
`### Task 2 -- GC2-WR-01 resolver RED`.

**3. Task 1's neutralised-control paragraph corrected after measurement.** The paragraph as first
written said the neutralised predicate-table control "failed on the first non-canonical row it
reached." The actual measured harness output showed **9 of the 21 table rows** failing under the
neutralised predicate, not only the first one. Corrected in a small, content-only follow-up commit
(`c461b0f530`) rather than left inaccurate or folded into a rewritten Task 1 commit.

None of these deviations changes GC2-WR-01's scope, weakens any assertion, alters D15-19 or D15-09,
or touches any STOP-AND-RETURN condition. No checkpoint was needed; this plan has none.

## Threat Flags

None. This plan's surface is exactly the two files its own `<threat_model>` names
(`demo0_source_classifier.py`, `demo0_authority_record.py`), both already carrying activation-path
trust boundaries the plan's own STRIDE register (T-15-401..T-15-409) documents. No new network
endpoint, auth path, schema, or trust boundary was introduced.

## Known Stubs

None. Both new helpers are fully implemented, pure, and exercised by the tests listed above; no
hardcoded empty value, placeholder text, or unwired data source was introduced.

## Neighbour-Probe Table (Task 1 Step C)

Five shapes, run through `classify_from_git_state` after Task 1's fix, with the record bound and
its own git state `PUBLISHED`-shaped:

| # | Shape | Outcome | Why |
|---|---|---|---|
| 1 | Unicode case pair beyond ASCII: a German sharp-s spelling of the source vs. an all-upper-case double-S spelling as the record path | `PUBLISHED` | Refused: `"STRASSE".casefold() == "straße".casefold() == "strasse"`, so the casefold self-naming comparison catches it even though neither string contains the other |
| 2 | NFC vs NFD spelling of an accented segment (precomposed vs. combining-accent form) | `ACTIVATED` | Disclosed, not refused -- accepted residual T-15-407 (developer ruling 2026-09-10). NTFS and git both treat NFC and NFD as different names, so this is not a same-file alias; `str.casefold()` does not itself normalise Unicode |
| 3 | A canonical record path whose `activated_source_path` differs only in case from the classified `source_path` | `PUBLISHED` | Required: `:195`'s exact match stays untouched by this plan and fires first, case-sensitively, before the new helper is ever reached |
| 4 | A non-NUL control character embedded in a record-path segment, naming a genuinely distinct path | `ACTIVATED` | Correctly admitted -- not a same-file alias on this platform, and not self-naming (a distinct string, case-insensitively too) |
| 5 | A segment of three dots (`...`) | `PUBLISHED` | Required: the segment ends in `.`, caught by the trailing-dot-or-space refusal |

No outcome reached `ACTIVATED` for a spelling this platform resolves to the source's own file that
the predicate did not already refuse. No STOP-AND-RETURN condition fired.

## Per-Spelling HEAD Outcome Table (Task 2)

Measured on the current tree (Task 1 committed, Task 2's own fix not yet applied), via a
scratchpad probe (spy on both `path_git_state` and `read_blob_bytes_at`):

| Leg | Spelling | Classification | Record path measured by `path_git_state`? | Record blob read? |
|---|---|---|---|---|
| self-naming, leading dot-slash | dot-slash prefix on the source's own path | `PUBLISHED` | yes | not separately measured at RED time (execution halted at the `path_git_state` assertion first) |
| non-canonical, leading dot-slash | dot-slash prefix on the record's own canonical path | `PUBLISHED` | yes | yes |
| non-canonical, doubled separator | a doubled path separator in the record path | `PUBLISHED` | yes | yes |
| non-canonical, interior dot segment | an interior single-dot segment | `PUBLISHED` | yes | yes |
| non-canonical, backslash | a backslash in place of a forward slash | `PUBLISHED` | yes | yes |
| non-canonical, trailing separator | a trailing path separator | `PUBLISHED` | yes | yes |

Every leg's classification already reads `PUBLISHED` (Task 1's pure layer, defense in depth), and
every leg still leaks a record-path-specific read before Task 2's fix -- exactly what Task 2's fix
closes. The reviewer's own historical measurement (against the fully unfixed tree) recorded the
leading-dot-slash self-naming leg reaching `ACTIVATED` through the resolver "because git resolves
the blob and the `ls-files` path relative to the `-C` root, and returns the file's own bytes" --
cited as the historical record it is, not re-measured from this point forward.

## Both Step C Layer-Independence Runs (Task 2)

Both harnesses ran in one scratchpad script (never committed), against the tree immediately after
Task 2's own fix was committed.

- **C.1 -- old resolver pre-check restored in-process, Task 1's pure layer intact.** Classification
  stays `PUBLISHED` (Task 1 refuses it downstream regardless), but `path_git_state` IS called for
  the record's own path (`['registry/source.json', './registry/source.json']`) -- proving the
  resolver's own pre-check fix, not just Task 1's, is what delivers refuse-before-any-read.
  `git diff --quiet -- src/hayes_verify/demo0_authority_record.py src/hayes_verify/demo0_source_classifier.py`
  exit `0`.
- **C.2 -- the classifier's own shared attribute weakened in-process.** (a) Task 1's own leg,
  re-run directly against the classifier, now reaches `ACTIVATED` -- proving Task 1's refusal is
  genuinely load-bearing, not vacuous. (b) The identical weakening, run through the resolver,
  stays green (`path_git_state` calls: `['registry/source.json']` only) -- the resolver holds its
  own name binding, captured at module-import time, unaffected by the classifier's own attribute
  being weakened -- proving the pure layer is load-bearing on its own, independent of the
  resolver. `git diff --quiet -- src/hayes_verify/demo0_authority_record.py src/hayes_verify/demo0_source_classifier.py`
  exit `0` after this harness too.

## D15-19 / D15-09 Restated

Both hold. `-k "d15_19"` across `tests/test_demo0_source_classifier.py` and
`tests/test_demo0_authority_record.py`: `2 passed, 55 deselected`, matching the plan's own
acceptance criterion exactly. `git diff -U0 9e99e761fd -- src/hayes_verify/demo0_source_classifier.py`
lists exactly four hunks; the only one attributed to `classify_source` is the `:234` docstring
label correction. `classify_source`'s executable code body at HEAD `9e99e761fd` runs from line
281 to line 355; no hunk falls in that range. Activation is still consulted only inside
`published_activation_record`, called only from `classify_source`'s row 7.

## Interpreter Invocations

Every command in this plan ran through the venv-pinned Python interpreter's module invocation of
pytest, and lint ran through the venv-pinned ruff executable, as the repository's environment-
invariant rule requires. The scratchpad probe scripts used the same venv-pinned interpreter.

## Gate Results (post-code-change, pre-SUMMARY-commit)

- Classifier file alone (Task 1): `30 passed`
- Authority-record file alone (Task 2): `27 passed`
- D15-19-only selector: `2 passed, 55 deselected`
- Broader D15-19/D15-09/drift-guard selector: `5 passed, 52 deselected`
- Governance gate: `11 passed`
- Line-length regression gate: `8 passed`
- Portfolio enforced-claim gate: `14 passed`
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim): `216 passed`
- Ruff on all four edited `.py` files: clean
- Long-line sweep (lines over 100 characters) on all four edited `.py` files: none found
- `git diff --quiet -- generated/demo/demo_0_authority_record.json`: exit `0`
- Wave 2D fingerprint: `e3f9c8934335cc865d929552b411ff96fc5b343e` at plan start and end (equal)
- `../ems/.git/index`: sha256 prefix `49f71b301fef23b9`, 94516 bytes, mtime
  `2026-08-17 11:25:14.260298` at plan start and end (unchanged)
- CR bytes in every edited file (all four `.py` files and the RED-observations `.md`): `0`
- Classifier imports: exactly `__future__`, `re`, `typing` (unchanged)
- Worktree counts at plan end: 7 modified tracked / 255 untracked (baseline; all this plan's own
  changes are already committed)

## Next Phase Readiness

- GC2-WR-01 is closed at both the pure layer and the reader-backed resolver, each with named,
  behavioural, enforcing tests, per this repository's `CLAUDE.md` rule.
- The row-0 docstring label is corrected (GC2-IN-05 item 6).
- D15-19 and D15-09 hold, re-verified through both layers.
- The classifier stays pure: exactly three imports, no reader dependency, no filesystem access.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- Round-3 plans 15-29..15-32 are unaffected by this plan's surface and remain to be executed.

## Self-Check

- `src/hayes_verify/demo0_source_classifier.py` -- FOUND, modified
- `src/hayes_verify/demo0_authority_record.py` -- FOUND, modified
- `tests/test_demo0_source_classifier.py` -- FOUND, modified
- `tests/test_demo0_authority_record.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND,
  modified
- Commit `ab7c697099` -- FOUND in `git log --oneline`
- Commit `c461b0f530` -- FOUND in `git log --oneline`
- Commit `dc951abebb` -- FOUND in `git log --oneline`
- Commit `9c90ddb8dc` -- FOUND in `git log --oneline`

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
