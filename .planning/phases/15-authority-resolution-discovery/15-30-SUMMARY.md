---
phase: 15-authority-resolution-discovery
plan: 30
subsystem: demo0-authority-record
tags: [gap-closure, round-3, GC2-WR-03, GC2-IN-02, GC2-IN-07, walker, ast-gate, git-reader]
status: complete
dependency-graph:
  requires: ["15-29"]
  provides:
    - "_discovered_path_classifications walks with the raising _walk_files, never rglob"
    - "a failed walk under a discovered directory records one UNRESOLVED / SOURCE_READ_FAILED entry"
    - "an AST gate refuses any demo0_*.py rglob/recursive-glob directory expansion"
    - "the activation-fact guard catches ** unpacking and aliased imports, across all 29 src/hayes_verify/*.py modules"
    - "_git_env's docstring names all five forced values and their reasons"
  affects:
    - "src/hayes_verify/demo0_authority_record.py"
    - "schemas/demo0_authority_record.schema.json"
    - "tests/test_demo0_authority_record.py"
    - "src/hayes_verify/demo0_git_reader.py"
tech-stack:
  added: []
  patterns:
    - "os.walk(onerror=_reraise_walk_error) via demo0_component_discovery._walk_files, reused unmodified, never rglob"
    - "AST visitor widened for ** unpacking (kw.arg is None) gated on callee name, plus visit_ImportFrom for aliased imports"
key-files:
  created: []
  modified:
    - "src/hayes_verify/demo0_authority_record.py"
    - "schemas/demo0_authority_record.schema.json"
    - "tests/test_demo0_authority_record.py"
    - "src/hayes_verify/demo0_git_reader.py"
    - ".planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md"
decisions:
  - "No D15 decision touched. D15-09's resolver allowlist unchanged -- the widened 29-module
    activation-fact scan still finds exactly the three pinned sites."
  - "Task 1 Step B's non-vacuity floor re-derived from the plan's guessed 'at least 6' modules to
    the tree's real count, 'at least 5' -- exactly 5 demo0_*.py modules exist today (override
    rule 10, measurement over the plan's guess)."
metrics:
  duration: "~2.5 hours"
  completed: "2026-09-11"
actuals:
  tokens: 68000
  tasks: 2
  commits: 2
  plan_head_before: "dfda35fb752f6747274f511643bbaf8cbcabcb01"
---

# Phase 15 Plan 30: GC2-WR-03 raising-walker substitution, GC2-IN-02 activation-fact guard widening, GC2-IN-07 docstring correction Summary

Replaced `demo0_authority_record.py`'s last `rglob` with the raising `_walk_files`, so an
unreadable subdirectory under a discovered path now surfaces as one `UNRESOLVED` /
`SOURCE_READ_FAILED` entry instead of silently vanishing; widened the activation-fact AST guard to
catch `**` unpacking and aliased imports across all 29 `src/hayes_verify/*.py` modules; corrected
two `_git_env`/fixture docstrings that undercounted or narrowed the forced git environment.

## What Was Built

**Task 1 (GC2-WR-03).** `_discovered_path_classifications` (`src/hayes_verify/demo0_authority_record.py`)
no longer calls `full_path.rglob("*")` -- it imports `_walk_files` from `demo0_component_discovery`
(unmodified reuse of the plan-15-23 raising walker: `os.walk` with a re-raising `onerror`) and
wraps each directory's walk in `try: ... except OSError`. On success, files are classified exactly
as before (`path_git_state` + `classify_from_git_state`, `__pycache__` filtered). On failure, the
directory contributes exactly one entry for itself: `{"path": rel_path, "classification":
"UNRESOLVED", "reason": "SOURCE_READ_FAILED"}` -- no file entries from that directory. The final
entry list is sorted by path (previously guaranteed by insertion order alone; now sorted
explicitly since an unresolved-directory entry can insert out of order relative to file entries).
`_component_git_tracking_note` required no code change: it already emits a fragment for any
non-`PUBLISHED` entry, so the new `UNRESOLVED` entry is named in the note automatically.

`schemas/demo0_authority_record.schema.json`'s `discovered_path_classifications` description gains
one sentence naming the GC2-WR-03 exception. Exactly one line changed against the fixed base
`9e99e761fd` (`git diff -U0 9e99e761fd -- schemas/...` shows `+1`/`-1`).

Two new tests in `tests/test_demo0_authority_record.py`:
- `test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed` -- 5 legs
  ((a) denied subdirectory -> one UNRESOLVED entry with a non-empty, path/reason-naming note; (b)
  non-vacuity with the monkeypatch removed; (c) the discovered path itself is the denied directory;
  (d) the walker raising `FileNotFoundError` after `is_dir()` passes; (e) the denied entry
  validates against the schema's own item subschema with zero errors). Maps to GC2-WR-03.
- `test_no_demo0_module_expands_a_directory_with_rglob` -- an AST pass over every
  `src/hayes_verify/demo0_*.py` module, reporting any `.rglob(...)` call or a `.glob("...**...")`
  call. Maps to GC2-WR-03's structural half (T-15-422).

**Task 2 (GC2-IN-02, GC2-IN-07).** `_ActivationFactCallVisitor.visit_Call`
(`tests/test_demo0_authority_record.py`) now also counts a call as a site when it carries a `**kw`
unpacking keyword (`kw.arg is None`) *and* its callee name (`Name.id` or `Attribute.attr`) is one
of `classify_source`, `classify_from_git_state`, `published_activation_record`. A new
`visit_ImportFrom` records `(module_name, "<alias:NAME>")` whenever one of those three names is
imported under a different local name. `_activation_fact_scanned_modules()` was extracted
(behaviour-preserving, Step A) then widened (Step C) from `demo0_*.py` to every
`src/hayes_verify/*.py` (29 modules, including `__init__.py`). The real-tree guard
(`test_only_the_reader_backed_resolver_supplies_activation_facts`) still finds exactly the three
pinned allowlist sites -- the widened scan found nothing new, so the allowlist itself is
unchanged.

New test `test_the_activation_fact_guard_reaches_every_production_module` (asserts the scanned
module-name set equals an independently-globbed `src/hayes_verify/*.py` set, >= 29 modules).
`test_the_activation_fact_guard_flags_a_call_outside_the_allowlist` extended in place (not
renamed) with the `**kw`-unpacking leg and the aliased-import leg.

The `getattr`-reached call shape (a callee name built at runtime, e.g. string concatenation into
`getattr(module, name)`) remains invisible to any AST pass by construction. It is recorded as the
accepted residual `T-15-425` in this plan's `<threat_model>`, not fixed and not added to the
allowlist.

`src/hayes_verify/demo0_git_reader.py`'s `_git_env` docstring now names all five forced values
(`GIT_CONFIG_NOSYSTEM`, `GIT_TERMINAL_PROMPT`, `GIT_OPTIONAL_LOCKS`, `GIT_LITERAL_PATHSPECS`,
`LC_ALL`), each with its own reason, states that `GIT_CONFIG_NOSYSTEM=1` applies to every reader
call (not only `status`), that system configuration is excluded deliberately so `modified` is
measured under repository-level configuration only, and that the direction is fail-closed. The
`_init_scratch_repository` fixture docstring in the test file is corrected from "on its `status`
call" to "on every reader call". No code line changed in either file -- both edits are
docstring-only.

## Tests -> Gap Mapping

| Test | Gap |
|------|-----|
| `test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed` | GC2-WR-03 |
| `test_no_demo0_module_expands_a_directory_with_rglob` | GC2-WR-03 (structural) |
| `test_the_activation_fact_guard_flags_a_call_outside_the_allowlist` (extended: `**kw` leg, aliased-import leg) | GC2-IN-02 |
| `test_the_activation_fact_guard_reaches_every_production_module` | GC2-IN-02 |
| `_git_env` / `_init_scratch_repository` docstring corrections (no test; prose corrections graded by grep acceptance criteria) | GC2-IN-07 |

## Neighbour Probes (Task 1 Step E)

1. **Parent-directory stat denied.** `os.stat` monkeypatched to raise `PermissionError` for any
   path under a directory named `denied_parent`. `_discovered_path_classifications(
   ("denied_parent/child",), ...)` raised (uncaught `PermissionError`) rather than returning a
   `PUBLISHED` entry -- fail-loud, not the fail-open the plan's stop condition names, so no stop
   triggered. **Disclosed as an out-of-scope residual**: `_discovered_path_classifications`'s
   `is_dir()` pre-check has no `OSError` handling of its own, on both HEAD and after this plan.
   Not fixed here (a different code path than the walk this plan scopes).
2. **Symlinked directory beneath a discovered directory.** `_walk_files`'s own `followlinks=False`
   means no files beneath a symlinked subdirectory are classified -- unchanged behaviour on both
   sides of this plan's fix, not a regression.
3. **Nested `__pycache__`.** Confirmed still excluded after the walker substitution.

Full detail, verbatim probe output, and the real-tree `cmp` proof (both dumps `4493` bytes,
`sha256` identical, `cmp` exit `0`) are in
`.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` § Plan 15-30.

## Deviations from Plan

### Auto-fixed / test-design adjustments

**1. [Override rule 10 -- measurement over the plan's guess] Non-vacuity floor corrected from "at
least 6" to "at least 5" `demo0_*.py` modules.**
- **Found during:** Task 1 Step B (RED).
- **Issue:** The plan's `<behavior>` text asked for `test_no_demo0_module_expands_a_directory_with_rglob`
  to assert "at least 6 modules" scanned as its non-vacuity floor. The real tree carries exactly 5
  `demo0_*.py` modules (`demo0_authority_record.py`, `demo0_component_discovery.py`,
  `demo0_git_reader.py`, `demo0_population_gate.py`, `demo0_source_classifier.py`).
- **Fix:** Wrote the assertion as `>= 5`, the measured true count, disclosed here and in
  `15-GAP-RED-OBSERVATIONS.md`.
- **Files modified:** `tests/test_demo0_authority_record.py`.
- **Commit:** `38beee339f`.

**2. [Rule 3 -- blocking lint] `visit_Call`'s widened conditional tripped `SIM114` (combine `if`
branches).**
- **Found during:** Task 2 lint pass.
- **Issue:** Writing the widened callee check as `if ...: ... elif ...: ...` (both branches
  performing the identical `self.sites.add(...)`) triggered ruff's `SIM114`.
- **Fix:** Combined into a single `if (keyword_names & _ACTIVATION_FACT_KEYWORDS) or
  is_unpacked_callee:` with `is_unpacked_callee` precomputed as a named boolean (kept under the
  100-character line limit). No `ruff check --fix` used -- edited by hand.
- **Files modified:** `tests/test_demo0_authority_record.py`.
- **Commit:** `60064142fa`.

No other deviations. Every task's `<action>` steps were followed as written; no D15 decision was
touched; no architectural change was needed.

## Threat Flags

| Flag | File | Description |
|------|------|--------------|
| threat_flag: unhandled-error-path | `src/hayes_verify/demo0_authority_record.py` (`_discovered_path_classifications`'s `full_path.is_dir()` pre-check) | Neighbour probe 1 found that a parent-directory stat denial anywhere in a discovered path propagates an uncaught `PermissionError` out of `_discovered_path_classifications` (and therefore out of `build_authority_record`), rather than reading `UNRESOLVED`. This is pre-existing on HEAD (the `is_dir()` check is unchanged by this plan) and fails loud rather than fail-open, so it is not the GC2-WR-03 shape this plan closes, but it is new surface this plan's own probing discovered and is not covered by this plan's `<threat_model>`. Not fixed here -- out of this plan's scope (a different code path than the walk). Left for a future gap-closure round to decide disposition. |

## Self-Check: PASSED

- `src/hayes_verify/demo0_authority_record.py` -- FOUND
- `schemas/demo0_authority_record.schema.json` -- FOUND
- `tests/test_demo0_authority_record.py` -- FOUND
- `src/hayes_verify/demo0_git_reader.py` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND
- commit `38beee339f` -- FOUND (`git log --oneline --all | grep 38beee339f`)
- commit `60064142fa` -- FOUND (`git log --oneline --all | grep 60064142fa`)
