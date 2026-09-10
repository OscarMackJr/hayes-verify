---
phase: 15-authority-resolution-discovery
plan: 22
subsystem: authority-resolution
tags: [gap-closure, source-classifier, authority-record, activation-record, git-reader, ast-guard]

# Dependency graph
requires:
  - phase: 15-authority-resolution-discovery
    provides: "src/hayes_verify/demo0_source_classifier.py's published_activation_record (pure
      layer, self-naming / path-confinement / git-state-path-binding refusals) as left by plan
      15-21, and demo0_git_reader.py's path_git_state \"path\" echo / read_blob_bytes_at /
      resolve_head_commit"
provides:
  - "src/hayes_verify/demo0_authority_record.py's classify_source_with_activation_record -- the
    only impure producer of activation facts"
  - "an AST guard (tests/test_demo0_authority_record.py) pinning the resolver, and the
    classifier's own internal forwarding, as the only production call sites that may ever supply
    activation_record / activation_record_git_state / record_git_state"
affects: [15-authority-resolution-discovery/15-23-and-later-round-2-gap-closure-plans]

tech-stack:
  added: []
  patterns:
    - "A new API with no pre-fix behaviour to observe fails RED/GREEN closed: implementation and
      its behavioural tests are built together (Step A then Step B, run green), and the actual
      RED evidence is a post-hoc neutralised-control harness against the already-implemented
      function -- override rule 7's own named exception"
    - "An AST call-site allowlist pinned in both directions (found == declared), proved
      non-vacuous by a synthetic-leg detection (committed) and a neutralised-allowlist run
      (scratchpad) -- mirrors tests/test_portfolio_enforced_claim_gate.py's own discipline"
    - "A scratch git repository's core.autocrlf must be set explicitly at the repository level
      when the reader under test forces GIT_CONFIG_NOSYSTEM=1 on its own git calls but the
      fixture's own add/commit calls do not -- otherwise a freshly committed file can read
      modified: True from the asymmetry between what each call site sees"

key-files:
  created: []
  modified:
    - src/hayes_verify/demo0_authority_record.py
    - src/hayes_verify/demo0_source_classifier.py
    - tests/test_demo0_authority_record.py
    - .planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md

key-decisions:
  - "Task 1 delivered as a single feat commit (resolver + tests together), not a RED-then-GREEN
     pair: the resolver is a brand-new API, so no pre-fix run of any of its three tests could
     produce a genuine behavioural failure (only AttributeError, explicitly excluded from RED by
     override rule 7). The plan's own Step order (A: contract, B: tests run green, C: neutralised
     REDs) already reflects this; the neutralised-control harness (Step C) is this task's real RED
     evidence, run and recorded after the fix exists, matching plan 15-21's own precedent for its
     one function with the same shape (is_repository_relative_path's drift guard)."
  - "The module docstring paragraph naming classify_source_with_activation_record as this
     module's fifth composed function (Task 2 Step C's own instruction) was written during Task 1
     because it was authored alongside the function it describes. It is present from Task 1's
     commit onward rather than arriving in Task 2's commit; functionally identical either way,
     disclosed here as an ordering deviation, not a scope change."

requirements-completed: [AUTH-02]

# Metrics
duration: "single continuous session (wall-clock not separately timestamped)"
completed: 2026-09-10
---

# Phase 15 Plan 22: GC-WR-02 reader-backed resolver and its AST guard Summary

**`demo0_authority_record.classify_source_with_activation_record` reads an activation record's git state via `path_git_state` and its content from the committed blob at the resolved HEAD commit via `read_blob_bytes_at` -- never from a caller-supplied dict -- closing 15-REVIEW.md's CR-06 residual at the reader-backed layer, with an AST guard pinning it (and the classifier's own internal forwarding) as the only production call sites that may ever supply activation facts, and D15-19/D15-09 re-verified unchanged.**

## Performance

- **Duration:** single continuous session
- **Completed:** 2026-09-10
- **Tasks:** 2/2 completed
- **Files modified:** 4 (2 source, 1 test, 1 planning record)

## Accomplishments

- **GC-WR-02 (reader-backed layer) closed.** `classify_source_with_activation_record(source_path,
  *, activation_record_path, repository_root)` added to `demo0_authority_record.py`. In order: (1)
  measures `source_path`'s own git state; (2) if `activation_record_path` is not
  repository-relative (`is_repository_relative_path`, imported from the classifier) or names
  `source_path` itself, the record is never read at all -- returns `classify_from_git_state` with
  no activation arguments; (3) otherwise measures the record's own git state via `path_git_state`;
  (4) resolves HEAD and reads the record's content from the committed blob via
  `read_blob_bytes_at`, parsing it with `json.loads` and catching `ValueError`/`UnicodeDecodeError`
  into `None` (never raising); (5) forwards both to `classify_from_git_state`. `build_authority_
  record` never calls it (D15-09): confirmed by `grep -n "classify_source_with_activation_record"
  src/hayes_verify/demo0_authority_record.py` showing only the module docstring mention and the
  definition itself, no call site in `_source_ledger`, `_discovered_path_classifications`, or
  `build_authority_record`.
- **Three scratch-repository tests, all green**
  (`tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_activates_only_a_
  committed_record_bound_to_the_source`, `::test_the_reader_backed_resolver_refuses_a_self_naming_
  absent_or_escaping_record_path`, `::test_the_reader_backed_resolver_never_raises_a_candidate_
  row_d15_19`). Each builds a scratch git repository under `tmp_path`
  (`-c user.name=s -c user.email=s@invalid -c core.hooksPath= -c commit.gpgsign=false`,
  copy-and-scoped from `tests/test_demo0_git_reader.py::_scratch_repository`, never imported). Leg
  (e) of the first test spies on the module's own `read_blob_bytes_at` (exactly one call, at the
  resolved HEAD commit, for the record path) and on `Path.open`/`Path.read_text` (the record path
  is never opened from the working tree) -- both spies wrap the real functions rather than
  stubbing them, so the test still exercises genuine git reads throughout.
- **D15-19 (option C) re-verified through the resolver.** A draft-named, an untracked, and a
  tracked-but-modified source each stay `CANDIDATE` even with a valid, committed activation record
  bound to them -- the resolver changes nothing about where `classify_source`'s own row 7
  consults `published_activation_record`.
- **D15-09 re-verified untouched.** `./.venv/Scripts/python.exe -m pytest -q
  tests/test_demo0_source_classifier.py --basetemp=.pytest-temp -k "activated_partition_is_empty
  or d15_19"` selects and passes exactly 2 tests
  (`test_the_activated_partition_is_empty_over_the_real_source_ledger`,
  `test_activation_precedence_matches_the_recorded_d15_19_ruling`), both defined in
  `tests/test_demo0_source_classifier.py` as the plan's own acceptance criterion states -- no
  correction needed for this particular claim.
- **AST guard closes the tampering surface (T-15-343).**
  `test_only_the_reader_backed_resolver_supplies_activation_facts` parses every
  `src/hayes_verify/demo0_*.py` module with `ast`, collects one `(module, enclosing_function)`
  tuple per `ast.Call` node carrying a keyword named `activation_record`,
  `activation_record_git_state`, or `record_git_state`, and asserts the derived set equals a
  declared three-member allowlist: the resolver
  (`demo0_authority_record.classify_source_with_activation_record`) and the classifier's own
  internal forwarding (`demo0_source_classifier.classify_from_git_state` ->
  `demo0_source_classifier.classify_source`, confirmed by grep against the real call sites before
  pinning). Fails in both directions -- a new call site anywhere, or a pinned site that no longer
  exists.
- **Non-vacuity proved two ways.** `test_the_activation_fact_guard_flags_a_call_outside_the_
  allowlist` (committed): a synthetic source string whose `_source_ledger` function hand-builds
  activation facts is reported. A scratchpad, never-committed run
  (`task2_neutralised_allowlist.py`) drives the real, committed `_activation_fact_call_sites`
  helper against the real tree, but compares it to a scratch copy of the allowlist missing the
  resolver's own pair -- the guard fails, proving the real assertion can fail, not merely that it
  always passes.
- **`published_activation_record`'s docstring corrected.** 15-21's forward reference ("plan
  `15-22` adds ... with its own named test") replaced with the resolver's actual name and the
  guard test's actual name, both grep-verifiable: `grep -c "classify_source_with_activation_
  record" src/hayes_verify/demo0_source_classifier.py` prints `1`.
- **Rule 10 measurement correction: scratch-repository `core.autocrlf`.** The first draft of the
  scratch-repository helper left `core.autocrlf` at its ambient value, and every leg of the first
  behavioural test failed -- a freshly committed, byte-identical file read `modified: True`
  immediately after commit. Measured cause: this machine's `--system` gitconfig carries
  `core.autocrlf=true`; `path_git_state` forces `GIT_CONFIG_NOSYSTEM=1` on its own `status` call
  (closing off that system config), while the fixture's `add`/`commit` calls ran with no such
  override and therefore saw the ambient `true` -- an asymmetry between how the file was staged
  and how its status was later read. Fixed by setting repository-level `core.autocrlf=false`
  immediately after `git init`, read identically by both call sites regardless of
  `GIT_CONFIG_NOSYSTEM`. Reproduced directly, outside pytest, before and after the fix (recorded
  verbatim in `15-GAP-RED-OBSERVATIONS.md`).
- Every RED for this plan is a neutralised control (the resolver is a brand-new API, so no pre-fix
  behavioural RED is possible -- override rule 7's own named exception), captured against a
  scratchpad harness with the tracked module untouched (proven by byte-exact size/sha256 before
  and after, strictly stronger than `git diff --quiet` since the tracked files already carried
  this plan's own uncommitted edits at harness time). All captured verbatim in
  `15-GAP-RED-OBSERVATIONS.md` under `## Plan 15-22`.
- Combined phase gate (`tests/test_demo0_*.py` + line-length + enforced-claim, post-code-change):
  188 passed, up from 183 in plan 15-21 by exactly this plan's 5 new tests (3 Task 1 + 2 Task 2).

## Task Commits

Task 1 delivered as a single `feat` commit rather than a RED/GREEN pair -- see "Deviations" below
for why. Task 2 is a structural guard with no forbidden call site to have failed against; its own
non-vacuity is proved by the synthetic leg (committed) and the neutralised-allowlist run
(scratchpad), documented in `15-GAP-RED-OBSERVATIONS.md`.

1. **Task 1: GC-WR-02 reader-backed resolver** - `36f1c33bce` (feat) -- resolver function, three
   scratch-repository tests, `15-GAP-RED-OBSERVATIONS.md` Task 1 section (including the
   neutralised-control REDs and the `core.autocrlf` measurement correction)
2. **Task 2: AST guard** - `97926e9a3e` (feat) -- the guard test, its non-vacuity leg, the
   `published_activation_record` docstring correction, `15-GAP-RED-OBSERVATIONS.md` Task 2 section

**Plan metadata:** this commit (docs: complete plan) -- see below.

## Files Created/Modified

- `src/hayes_verify/demo0_authority_record.py` -- `classify_source_with_activation_record` added;
  imports `read_blob_bytes_at`/`resolve_head_commit` from the reader and
  `is_repository_relative_path` from the classifier; module docstring names the resolver as this
  module's fifth composed function and D15-09's reason `build_authority_record` never calls it
- `src/hayes_verify/demo0_source_classifier.py` -- `published_activation_record`'s docstring
  corrected to name the actual resolver and the actual guard test, replacing 15-21's forward
  reference
- `tests/test_demo0_authority_record.py` -- scratch-repository helpers
  (`_init_scratch_repository`, `_scratch_commit`, `_baseline_scratch_repository`,
  `_baseline_record_content`); three behavioural tests for the resolver; the AST guard's
  `_ActivationFactCallVisitor`, `_activation_fact_call_sites`, `_ACTIVATION_FACT_ALLOWLIST`, and
  its two tests
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- appended
  `## Plan 15-22` with both tasks' neutralised-control REDs, the `core.autocrlf` measurement
  correction, the escaping-path defence-in-depth disclosure, and Task 2's non-vacuity evidence
  (append-only; no other plan's section touched; the pre-existing 180673-byte prefix stayed
  byte-identical up to the append point)

## Resolver contract (as implemented)

```
classify_source_with_activation_record(source_path: str, *, activation_record_path: str,
                                        repository_root: Path) -> dict
```

1. `source_state = path_git_state(source_path, repository_root=repository_root)`.
2. If `activation_record_path` is not repository-relative
   (`is_repository_relative_path` -- refuses empty, non-`str`, absolute, drive-anchored,
   UNC-rooted, `..`-escaping, or NUL-carrying), or equals `source_path` (self-naming), the record
   is never read: returns `classify_from_git_state(source_path, source_state)` with no activation
   arguments.
3. Otherwise `record_state = path_git_state(activation_record_path, repository_root=repository_root)`.
4. `head = resolve_head_commit(repository_root=repository_root)`. The record's content stays
   `None` unless `head["commit"]` resolved and `read_blob_bytes_at(head["commit"],
   activation_record_path, repository_root=repository_root)` returns bytes that `json.loads`
   parses into a `dict` (`ValueError`/`UnicodeDecodeError` caught into `None`, never raised).
5. Returns `classify_from_git_state(source_path, source_state, activation_record=<dict or None>,
   activation_record_git_state=record_state)`.

## Neutralised-control REDs (summary; verbatim in `15-GAP-RED-OBSERVATIONS.md`)

**Task 1, Step C (three neutralisations, run via `step_c_neutralised.py`, never committed):**

1. **Caller-supplied facts restored (the CR-06 residual shape itself).** `path_git_state` and
   `read_blob_bytes_at` faked, for `"no/such/record.json"` only, to report a fabricated
   PUBLISHED-shaped record bound to the source. That leg (real assertion: `PUBLISHED`) reads
   `ACTIVATED` -- `AssertionError`. `git diff --quiet` proof:
   `src/hayes_verify/demo0_authority_record.py` (29873 bytes, sha256 prefix `8a030108c159845e`),
   `tests/test_demo0_authority_record.py` (43411 bytes, sha256 prefix `c1d5a4c2a175048e`), and
   `src/hayes_verify/demo0_source_classifier.py` (30855 bytes, sha256 prefix `2fd31be21a50675d`)
   measured identical immediately before and immediately after (byte-exact, strictly stronger than
   `git diff --quiet` since all three already carried this plan's own uncommitted edits at harness
   time).
2. **Self-naming, defence in depth (both refusals removed together).** A scratch copy of the
   resolver's step 2 lacking the self-naming half, together with a scratch copy of
   `published_activation_record` lacking `activation_record_path == source_path`. The self-naming
   leg (real assertion: `PUBLISHED`) reads `ACTIVATED` -- `AssertionError`.
3. **D15-19 placement (activation-first wrapper on `classify_source`, `gc_probe_a.py:229-236`).**
   All three CANDIDATE legs (draft-named, untracked, tracked-but-modified) read `ACTIVATED`
   instead -- three `AssertionError`s.

**Escaping-path defence-in-depth (neutralisations 1 and 2, three legs each: `"../outside.json"`,
`"/abs.json"`, `"a\x00b.json"`).** No single neutralisation flips any escaping leg -- all six runs
stayed `PUBLISHED` (`PASSED under neutralisation (VACUOUS)`, correctly disclosed as such rather
than claimed as a RED). The resolver's own `is_repository_relative_path` check refuses these paths
before `path_git_state`/`read_blob_bytes_at` are ever consulted for them (neutralisation 1), and
is untouched by the self-naming-only removal in neutralisation 2 -- confirming WR-08's confinement
check is a genuine third, independent layer, inherited via plan 15-21's drift-guarded copy.

**Task 2 (structural, not RED/GREEN; run via `task2_neutralised_allowlist.py`, never committed):**
the guard passes on the pre-fix tree too, because no forbidden call site ever existed. Non-vacuity
proved by (a) `test_the_activation_fact_guard_flags_a_call_outside_the_allowlist` (committed,
synthetic source), and (b) a scratchpad run comparing the real derived call-site set against a
scratch allowlist missing the resolver's own pair -- `AssertionError`, proving the real assertion
can fail.

## Escaping-path defence-in-depth result

No single one of this plan's three named neutralisations (caller-supplied facts, self-naming
removal, D15-19-placement hoisting) flips any of the three escaping-path legs
(`"../outside.json"`, `"/abs.json"`, `"a\x00b.json"`). `is_repository_relative_path` -- the
reader's own `WR-08` confinement, inherited via plan 15-21's drift-guarded copy -- is a genuine
third, independent layer this plan neither adds nor needs to re-prove; disclosed as
defence-in-depth per the plan's own instruction, not claimed as a RED for these three legs.

## AST guard: pinned allowlist and non-vacuity observations

```python
_ACTIVATION_FACT_ALLOWLIST: Final[frozenset[tuple[str, str]]] = frozenset(
    {
        ("demo0_authority_record", "classify_source_with_activation_record"),
        ("demo0_source_classifier", "classify_from_git_state"),
        ("demo0_source_classifier", "classify_source"),
    }
)
```

Pinned exactly against the real forwarding call sites (confirmed by grep before pinning, per the
plan's own `<read_first>` instruction):
`demo0_source_classifier.classify_from_git_state` forwards `activation_record=` and
`activation_record_git_state=` in one call to `classify_source`;
`classify_source` forwards `record_git_state=activation_record_git_state` in one call to
`published_activation_record`.

- **Synthetic-leg detection (committed):** `{("demo0_authority_record", "_source_ledger")}` --
  the visitor reports the synthetic source's hand-built activation-fact call, matching the
  test's own assertion.
- **Neutralised-allowlist observation (scratchpad):** with the resolver's own pair removed from a
  scratch copy of the allowlist, `found == neutralised_allowlist` fails
  (`AssertionError: activation facts crossed a production call site outside the pinned allowlist
  -- found: [('demo0_authority_record', 'classify_source_with_activation_record'),
  ('demo0_source_classifier', 'classify_from_git_state'), ('demo0_source_classifier',
  'classify_source')], allowlist: [('demo0_source_classifier', 'classify_from_git_state'),
  ('demo0_source_classifier', 'classify_source')]`), proving the real assertion can fail.

## Activated-partition test location and selector results

`test_the_activated_partition_is_empty_over_the_real_source_ledger` is defined in
`tests/test_demo0_source_classifier.py` (confirmed by grep), exactly as the plan's own acceptance
criterion names it -- no correction needed for this claim. Running the plan's own selector against
that file:
`./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_source_classifier.py --basetemp=.pytest-temp -k "activated_partition_is_empty or d15_19"`
selects and passes exactly 2 tests (`2 passed, 25 deselected`).

**A separate, disclosed selector correction (Rule 10):** the plan's Task 1 acceptance criterion
`-k "reader_backed_resolver"` against `tests/test_demo0_authority_record.py` reports `3 passed`
only *before* Task 2's `test_only_the_reader_backed_resolver_supplies_activation_facts` exists --
that test's own name also contains the substring `reader_backed_resolver`, so the identical
selector reports `4 passed, 17 deselected` once both tasks are complete (confirmed: this repository
now, at plan end). Both counts were directly measured at their respective points in this plan's
execution; neither test is spurious, and the selector still picks exactly what its substring
implies -- the criterion's own written count (`3 passed`) describes an intermediate state, not a
defect.

## Post-commit gate results

Re-run after the Task 2 commit, one process, per the plan's own `<verification>` block:

- Line-length regression gate: 8 passed
- Demo0 phase governance gate: 6 passed
- Portfolio enforced-claim gate: 14 passed
- Combined phase-gate command (`tests/test_demo0_*.py` + line-length + enforced-claim): 188 passed
  (183 in plan 15-21, plus this plan's 5 new tests)
- `tests/test_demo0_authority_record.py` alone: 21 passed
- `tests/test_demo0_source_classifier.py` alone: 27 passed
- Ruff on all three edited `.py` files: clean
- Long-line sweep (lines over 100 characters) on all three edited `.py` files: none found

(Verbatim post-commit re-run counts appended below, after the SUMMARY/metadata commit -- see this
plan's return to the orchestrator.)

## Ruff + long-line sweep on edited files

`./.venv/Scripts/ruff.exe check tests/test_demo0_authority_record.py
src/hayes_verify/demo0_authority_record.py src/hayes_verify/demo0_source_classifier.py` -> "All
checks passed!" A Python sweep of all three files for any physical line over 100 characters found
none (an intermediate `# noqa: N802` on three visitor methods was removed after ruff reported
`RUF100 Unused noqa directive` -- `N802` is not an enabled rule in this repository's ruff
configuration; the methods intentionally match `ast.NodeVisitor`'s own `visit_<NodeType>` naming
convention).

## Worktree counts

`git status --porcelain | grep -c '^ M'` -> `7`; `git status --porcelain | grep -c '^??'` -> `255`
(both measured immediately after the Task 2 commit). Matches the dispatch-time baseline exactly.
Only this plan's four named files were staged and committed, across the two task commits, by
explicit path -- no `git add -A`/`git add .`/`git commit -a`, `git clean`, `git reset`, `git
stash`, or `git checkout --` was used.

## `../ems` index measurement

- **Start:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **End:** 94516 bytes, sha256 prefix `49f71b301fef23b9`
- **Unchanged throughout** -- `../ems` was never written; this plan's own git writes all live
  under pytest's `tmp_path` or a scratchpad harness's `tempfile.mkdtemp()`, never `../ems`.

## Wave 2D fingerprint

- **Start:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **End:** `e3f9c8934335cc865d929552b411ff96fc5b343e`
- **Equal to the recorded baseline.**

## Authority record

`git diff --quiet -- generated/demo/demo_0_authority_record.json` exits `0` (measured at plan
start and immediately after both task commits). sha256 prefix `d0bc0c4a9ac736ab`, unchanged
throughout -- never regenerated.

## Decisions Made

- **`core.autocrlf=false` at the scratch repository level (Rule 10 measurement correction), not
  `=true`** (this sibling helper `tests/test_demo0_git_reader.py::_scratch_repository` uses
  `=true` to deliberately *reproduce* a different racy-index symptom for its own test). This
  plan's own scratch repositories need a *clean* status read after every commit, so the value that
  makes both the fixture's `add`/`commit` calls and the reader's own `GIT_CONFIG_NOSYSTEM=1`-gated
  `status` call agree is `false`, not `true` -- confirmed by direct reproduction before and after,
  recorded in `15-GAP-RED-OBSERVATIONS.md`.

## Deviations from Plan

**1. [Rule 10 -- measurement/structural] Task 1 delivered as a single `feat` commit, not a
RED-then-GREEN pair.** The plan marks Task 1 `tdd="true"`, and prior plans in this phase (15-20,
15-21) each split their TDD tasks into a `test` commit followed by a `feat` commit. This task's
own resolver is a brand-new API with no pre-existing behaviour to observe failing: any pre-fix run
of any of its three tests would raise `AttributeError` on the missing function, which override
rule 7 explicitly excludes from being recorded as a RED ("A `TypeError`/`AttributeError`/
`ImportError` on the new name is never a RED"). The plan's own action block already reflects this
by ordering Step A (the contract) before Step B (the tests, run green) before Step C (the
neutralised-control REDs) -- there is no point in this task's own instructions where a test-only
commit against not-yet-existing production code would produce a meaningful, observable failure
state. Splitting the commit anyway would have required either (a) committing a test file that
references a symbol that does not yet exist (an artificial, never-executed intermediate state), or
(b) reverting and re-applying the already-verified resolver, both of which add risk without adding
verification value. The task's genuine RED evidence -- the three neutralised-control harnesses of
Step C -- was captured and recorded exactly as the plan specifies, after the single commit, and is
the record this deviation does not weaken. No scope or D15 change; disclosed per Rule 9 ("Deviations:
None" would itself be a finding here).

**2. [Rule 10 -- measurement] The module docstring paragraph naming the resolver as
`demo0_authority_record.py`'s fifth composed function landed in Task 1's commit, not Task 2's.**
Task 2 Step C's own instruction is "In the module docstring of `demo0_authority_record.py`, add
the resolver to the list of composed functions, with D15-09's reason it is not called by the
builder." Because this paragraph was written alongside the function it describes (both edited in
the same pass, before either task's tests were split out), it is present in Task 1's commit
(`36f1c33bce`) rather than Task 2's (`97926e9a3e`). The content and wording are unaffected;
Task 2's own commit still carries its own docstring correction (`published_activation_record`'s
forward reference to this plan, replaced with the resolver's real name and the guard test's real
name) exactly as specified. No scope or D15 change.

**3. [Rule 1 -- bug, caught before any commit] Initial docstring wording made
`classify_source_with_activation_record` ungreppable as one token.** The first draft of
`published_activation_record`'s corrected docstring split the resolver's fully-qualified name
mid-token across two physical lines (mirroring `tests/test_portfolio_enforced_claim_gate.py`'s own
line-wrapping precedent for a *different*, longer test name in the same paragraph). This made
`grep -c "classify_source_with_activation_record" src/hayes_verify/demo0_source_classifier.py`
print `0`, failing Task 2's own acceptance criterion (which requires at least `1`). The resolver's
fully-qualified name (63 characters with backticks) comfortably fits on one physical line at this
file's indentation, unlike the guard test's own longer fully-qualified name in the same paragraph
(102 characters with backticks, which does still need to wrap); reworded so the resolver's name
stays intact on one line and the guard test is instead named by its bare test name plus the file
it lives in, split across the sentence rather than mid-token. Verified: the grep now prints `1`,
and the guard test is still identifiable (`test_only_the_reader_backed_resolver_supplies_
activation_facts` in `tests/test_demo0_authority_record.py`). Caught and fixed before either
Task 2 commit; no incorrect grep count was ever committed.

**4. [Rule 1 -- bug, caught before any commit] `RUF100 Unused noqa` on three `# noqa: N802`
comments.** The AST visitor's three `visit_<NodeType>` methods were first written with
`# noqa: N802` (a common convention for methods whose names ruff's `N802` rule would otherwise
flag as non-`snake_case`), copying a defensive habit from other codebases. `N802` is not enabled
in this repository's own ruff configuration, so ruff reported the directives as unused
(`RUF100`). Removed; the methods' names are unaffected (they still match `ast.NodeVisitor`'s own
required `visit_<NodeType>` convention, which is not itself a naming-convention violation this
repository's ruff configuration cares about). Caught and fixed before either Task 2 commit.

Total: 2 structural/ordering disclosures (Rule 10, no functional effect), 2 auto-fixed bugs caught
during Step D verification before any commit (Rule 1, no functional effect on shipped behaviour --
both were caught and corrected before the affected code was ever committed).

## Issues Encountered

None beyond the four items above, all resolved before their respective commits. No lint failures,
no line-length overflows, no package installs, no authentication gates, no
`checkpoint:human-verify`/`checkpoint:decision` in this plan (it has none), and neither
STOP-AND-RETURN condition fired: nothing in this plan makes `build_authority_record`,
`_source_ledger`, or `_discovered_path_classifications` call the resolver or pass activation
facts (confirmed by grep, D15-09 intact); nothing moves where the classifier consults the
activation predicate (D15-19's row-7-only placement is unchanged, re-verified); no new `demo0_*.py`
module was created, and the classifier remains pure (imports nothing from the reader, unchanged
from plan 15-21).

## User Setup Required

None -- no external service configuration required.

## Next Phase Readiness

- GC-WR-02 is closed at both layers: plan 15-21 closed the pure layer (`published_activation_
  record`'s own refusals), and this plan closes the reader-backed layer (the resolver, plus the
  AST guard pinning it as the only production source of activation facts).
- Every threat this plan's threat model assigns `mitigate` names an enforcing test, per this
  repository's CLAUDE.md rule: T-15-341/T-15-342 (Task 1's three behavioural tests),
  T-15-343 (Task 2's guard + non-vacuity leg), T-15-344 (Task 1 leg e's spies), T-15-345 (D15-09's
  own re-run test, re-verified), T-15-346 (scratch-repository confinement, `../ems` index
  unchanged), T-15-347 (the phase governance gate, re-run post-commit).
- T-15-337 (the accepted residual plan 15-21 named) is now closed: the reader-backed resolver is
  the impure caller `published_activation_record`'s own docstring said this residual required.
- No live run, evidence acquisition, or GitHub App / push / merge activity occurred, consistent
  with this milestone's scope restriction.
- `15-REVIEW.md` and `15-REVIEW-GAPCLOSURE.md` were not modified.
- `generated/demo/demo_0_authority_record.json` was never touched (confirmed `git diff --quiet`,
  sha256 prefix `d0bc0c4a9ac736ab` unchanged).
- Remaining round-2 gap-closure plans (15-23..15-27) are unaffected by this plan's surface beyond
  any plan that itself depends on `published_activation_record`'s or `classify_source_with_
  activation_record`'s shape -- neither changed in a way that would move a downstream plan's own
  interfaces.

## Self-Check

- `src/hayes_verify/demo0_authority_record.py` -- FOUND, modified
- `src/hayes_verify/demo0_source_classifier.py` -- FOUND, modified
- `tests/test_demo0_authority_record.py` -- FOUND, modified
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND, modified
- Commit `36f1c33bce` -- FOUND in `git log --oneline`
- Commit `97926e9a3e` -- FOUND in `git log --oneline`
- `tests/test_demo0_authority_record.py` (21), `tests/test_demo0_source_classifier.py` (27),
  `tests/test_demo0_*.py` + `tests/test_lint_line_length_regression.py` +
  `tests/test_portfolio_enforced_claim_gate.py` (188 combined) -- all exit 0 as run in this
  session

## Self-Check: PASSED

---
*Phase: 15-authority-resolution-discovery*
*Completed: 2026-09-10*
