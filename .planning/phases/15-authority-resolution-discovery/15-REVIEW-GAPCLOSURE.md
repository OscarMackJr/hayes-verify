---
phase: 15-authority-resolution-discovery
reviewed: 2026-09-10
depth: standard
diff_base: 1de8a1252e
id_prefix: GC-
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
  - tests/test_demo0_source_classifier.py
  - tests/test_demo0_review_dispositions.py
findings:
  critical: 0
  warning: 9
  info: 6
  total: 15
status: issues_found
---

# Phase 15: Gap-Closure Code Review Report (GC-)

**Reviewed:** 2026-09-10
**Depth:** standard, plus in-process reproduction of every CRITICAL's original failure shape
**Files Reviewed:** 15 (`git diff 1de8a1252e..HEAD`, +3444/-449)
**Status:** issues_found

This report is a separate document from `15-REVIEW.md`, which was not modified. Its finding IDs use
the `GC-` prefix so they cannot collide with `CR-`/`WR-`/`IN-`.

## Summary

**The six CRITICAL closures hold.** I re-ran each of `15-REVIEW.md`'s own probes against HEAD and
got the fixed outcome every time. Where a probe could be neutralised, I also neutralised the control
and confirmed that the named test then fails. So none of the six closures is vacuous.

**Several `closed` rows close only the exact shape the review measured.** The gap-closure diffs left
eight siblings of the same defect class open:

- **The population authority gate trusts a self-declared label (CR-05 residual).**
  `evaluate_authoritative_population` checks a `read_mode` label the caller supplies. It checks the
  commit only for `None`. Working-tree content relabelled `"blob"` with `commit="not-a-commit"`
  returns `READY_FOR_SPECIFICATION`. A committed test asserts that this relabelled shape passes.
- **The ACTIVATED predicate trusts caller-supplied facts (CR-06 residual).** It no longer trusts the
  record's self-declared classification. It still takes the record's content and the record's git
  state from the caller, and binds neither to the record's path. A file naming itself as its own
  activation record reaches `ACTIVATED`. So does a record at a nonexistent path, or at a `..` path.
- **Read failures still become `absent` (WR-09 residual), measured on two paths:**
  - If a folded-into sibling's own search is `unresolved`, the folded component is recorded `absent`.
  - `pathlib.rglob` silently skips an unreadable directory, so a component inside one reads `absent`.
- **The schema still validates contradictory READY records (WR-04 residual).** It accepts a READY
  record whose validated IDs contain `EMS-CTRL-081` in place of `EMS-CTRL-050`. It also accepts
  `CORROBORATOR_DECLARED_COUNT: null`. Its own description says the ID set must be "exactly the 80
  canonical validated IDs".
- **The corroborator still drops unusable entries silently (CR-03 sibling).** The gate drops the
  corroborator's unusable `control_id` entries and returns READY over an 84-entry corroborator.
- **Four smaller siblings:**
  - The draft matcher misses `_draft2`, `_drafts` and `_draftv2` (WR-10 residual).
  - `classify_source` still reads `None` as `False` when called directly (WR-01 residual).
  - The interpreter-binding detector misses case variants, `pythonw`, bare `pytest`, and
    `cd <sibling> && .venv/...` (WR-12 residual).

None of these reaches wrong authority through the shipped build path today:

- `build_authority_record` passes only a blob read to the population gate.
- The builder never passes activation arguments.
- D15-19 limits `ACTIVATED` to replacing `PUBLISHED`.
- No cited path hits the draft or folding holes.

That is the basis for **0 critical**. I kept the severities in line with how `15-REVIEW.md` rated
each finding's parent: CR-05 and CR-06 residuals are rated WARNING because their harm is latent in
a public contract, not reachable at HEAD.

The D2 accepted residual (RED-2 and RED-3) is not re-opened here. I ran no full suite.

## Disposition verification — the 28 findings, checked against HEAD

"Measured" means I executed the claim in-process with `./.venv/Scripts/python.exe` (probe scripts in
the session scratchpad). All `../ems` access was read-only (`rev-parse`, `cat-file`, working-tree
file reads). Every git write went to throwaway repositories under the scratchpad.

| ID | Claimed | Verdict at HEAD | Evidence |
|---|---|---|---|
| CR-01 | closed | **Closed. Measured.** | Scratch repository, tracked file's mtime moved forward, then `resolve_dirty_paths` + `path_git_state` + `resolve_repository_identity`: `.git/index` bytes and mtime **unchanged**. With `--no-optional-locks` stripped from argv and `GIT_OPTIONAL_LOCKS` removed from the environment: index bytes **changed**. The named test observes a real effect. |
| CR-02 | closed | **Closed. Measured.** | `EMS-CTRL-081` and `"ems-ctrl-050 "` substituted for 050 in both sources: `BLOCKED POPULATION_ID_SET_MISMATCH: missing: ['EMS-CTRL-050']; unexpected: [...]`. With only that arm removed from `POPULATION_BLOCKING_REASONS`, `_sweep_problems` reports exactly `PM-10 ... survived`. The schema half of this shape is still open (GC-WR-04). |
| CR-03 | closed | **Closed for the catalog. Measured.** A sibling is open. | 80 IDs + `{"name":"no id"}`, `{"control_id":81}`, `None`: `BLOCKED POPULATION_CATALOG_MALFORMED ... indices [80, 81, 82]`. The same shapes on the **corroborator** give READY (GC-WR-05). |
| CR-04 | closed | **Closed. Measured.** | `g.POPULATION_BLOCKING_REASONS = ()`, then `_sweep_problems(_MUTANTS)`: **15 declared targets, 15 problems, all 15 "survived"** (the review measured 2 of 9). The single-arm neutralisation above shows the sweep also detects the loss of one arm, not only a total disable. |
| CR-05 | closed | **Closed at the record builder. Measured.** The gate contract is open. | `evaluate_authoritative_population(wt_sources, commit=None)`: `BLOCKED ... no resolved EMS commit`. With the resolved commit and working-tree label: `BLOCKED ... observed read_mode 'working_tree'`. The builder never loads without a commit. The gate function itself accepts relabelled working-tree content with any non-`None` commit (GC-WR-01). |
| CR-06 | closed | **Closed for the reviewed shapes. Measured.** A residual is open. | Absent + ignored + draft-named path with a record for another path: `UNRESOLVED SOURCE_PATH_ABSENT`. Untracked draft with a bound record: `CANDIDATE SOURCE_DRAFT_NAMED`. I neutralised each of the four cited tests' controls: path binding removed, self-attestation restored, activation hoisted above rows 1-6 (twice). **All four tests then fail with `AssertionError`.** Residual: the record's content and git state are unbound (GC-WR-02). |
| WR-01 | closed | Closed for `classify_from_git_state`. Residual in `classify_source` itself (GC-WR-07). | `classify_source(modified=None, ignored=None)` gives `PUBLISHED`. `read_failed=None` gives `PUBLISHED`. |
| WR-02 | closed | Closed (inspection). | `:384-398` type-checks `source_path` and then `classification` before the `frozenset` membership test. |
| WR-03 | closed | Closed (inspection plus PM-09c/d in the sweep). | The READY-side schema backstop is missing (GC-WR-04). |
| WR-04 | closed | **Partially closed.** | 8 contradictory shapes still validate (GC-WR-04). |
| WR-05 | closed | Closed (inspection). | `None` counts and drift; every sub-resolver error joined at `demo0_git_reader.py:592-599`. |
| WR-06 | closed | Closed (inspection). | Both flags pinned at `:415-421`; unit named. |
| WR-07 | closed | Closed (inspection). | `GIT_LITERAL_PATHSPECS=1`; directory refusal at `:479-481`; directories expanded per file in the record. |
| WR-08 | closed | Closed (inspection). | `_path_is_repository_relative`, then confinement, both ahead of any path call. |
| WR-09 | closed | **Partially closed. Measured.** | Two read-failure paths still produce `absent` (GC-WR-03). |
| WR-10 | closed | **Partially closed. Measured.** | `_draft2`, `_drafts`, `_draftv2` are not matched (GC-WR-06). |
| WR-11 | closed | Closed (inspection). | The identity-mutant leg runs `run_module_tests` under a no-op swap and requires `{}`. |
| WR-12 | closed | **Partially closed. Measured.** | The seven reviewed forms are caught. Seven new forms are not (GC-WR-08). |
| WR-13 | closed | Closed (inspection). | The recorder answers `--show-toplevel`; both `cat-file` argvs are asserted captured and fenced. |
| WR-14 | closed | Closed (inspection). | `LC_ALL=C` forced; `latest_tag` nullable with `minLength: 1`. |
| WR-15 | closed | Closed (inspection). | `evaluate_authoritative_population` arm 3 records `load_error` verbatim. |
| IN-01 | closed | **Closed. Measured on the real module.** | I swapped `demo0_authority_record.Draft202012Validator` for a validator reporting no errors. `test_the_writer_refuses_a_schema_invalid_record` then **fails** (`Failed: DID NOT RAISE`). This is stronger than 15-17's probe, which re-implemented the writer rather than neutralising the real one. |
| IN-02 | closed | Closed (inspection). | One vocabulary, declared at `demo0_population_gate.py:141-142`. |
| IN-03 | closed | Closed (inspection). | |
| IN-04 | closed | Closed (inspection). | Without directory expansion, component 5's classification set would be `{"src/hayes_verify/evaluator_families"}`, and `test_every_component_carries_structured_path_classifications:492` would fail. Reasoned from the code, not run. |
| IN-05 | closed | **Partially closed. Measured.** | A NUL in a path raises `ValueError: embedded null character` out of `path_git_state` (GC-IN-01). |
| IN-06 | closed | Closed (inspection). | |
| IN-07 | closed | **Partially closed.** | Four positive-path legs still read the working tree (GC-IN-03). |

**Disposition-record accuracy.** No `closed` row cites a test that is absent from the tree. I
AST-resolved every test name each row cites, including the bare-name citations the gate does not
parse. The rows for CR-03, CR-05, CR-06, WR-01, WR-04, WR-09, WR-10, WR-12, IN-05 and IN-07
describe as closed a finding whose sibling shape is still open. The residuals are recorded below
rather than by re-opening those rows.

## Orchestrator leads OF-9, OF-10, OF-11

| Lead | Verdict | Evidence |
|---|---|---|
| OF-9 | **Confirmed remediated.** | `15-GAP-RED-OBSERVATIONS.md` § Plan 15-11 › "Task 2 — behavioural RED" (`:699-1041`) records three `AssertionError` failures on the classification, one per neutralised control. None is a `TypeError`. I reproduced them independently and added a fourth: the self-attestation leg, which the plan had sanctioned as a TypeError RED. All four cited CR-06 tests fail on behaviour when their control is neutralised. |
| OF-10 | **No code consequence found. Process only; not re-litigated.** | Nothing in the reviewed code depends on how the schema was restored. At HEAD, the schema behaves as the WR-04/WR-14 disposition rows state, apart from the gaps in GC-WR-04. `test_the_committed_record_still_validates_under_the_tightened_schema` pins the committed record against it. |
| OF-11 | **IN-01 half: confirmed closed, and stronger than recorded. IN-04 half: behavioural by construction.** | IN-01: see the IN-01 row above; neutralising the real module's validator fails the committed test. IN-04: the structured-field test fails on a missing key and on an unexpanded directory. That is a behavioural failure, not an API-shape one, so no neutralised RED is owed. |

## D15-19 (option C): verified

`classify_source` (`demo0_source_classifier.py:208-259`) checks the rows in this order: `read_failed`,
`not exists`, `ignored`, `draft_named`, `not tracked`, `modified`. Only then does it consult the
activation record, and only on the row that would otherwise be `PUBLISHED`.

All three CANDIDATE rows the ruling names are covered:

| CANDIDATE row | Returns before activation is consulted, at |
|---|---|
| Draft-named | `:223` |
| Untracked | `:229` |
| Tracked-but-modified | `:234` |

`test_activation_precedence_matches_the_recorded_d15_19_ruling` covers all three. It fails when
activation is hoisted above rows 1-6 (measured).

GC-WR-02's residual does not breach D15-19. Even a fabricated record can only turn `PUBLISHED` into
`ACTIVATED`.

## Narrative Findings (AI reviewer)

## Warnings

### GC-WR-01: `evaluate_authoritative_population` trusts a self-declared `read_mode`, never binds `commit` to the sources, and crashes on absent keys

**File:** `src/hayes_verify/demo0_population_gate.py:415-471`; `tests/test_demo0_population_gate.py:350-353`

**Issue:** This is CR-05's gate. Its authority check has the same self-attestation shape CR-06 had:

- **Arm 1 (`:443`) tests only `commit is None`.** The commit is never validated against
  `OBJECT_NAME_PATTERN`, and never compared with the commit the sources were actually read at. The
  sources do not carry that commit.
- **Arm 2 (`:450-451`) trusts `sources["read_mode"]`,** a label inside a caller-supplied dict.

Measured: working-tree content, relabelled `read_mode: "blob"`, returned `READY_FOR_SPECIFICATION`
with each of `commit="deadbeef"`, `commit=""` and `commit="not-a-commit"`. The committed test
asserts this bypass as the passing leg: `blob_sources = dict(working_tree_sources);
blob_sources["read_mode"] = g.READ_MODE_BLOB` then `READY` with `commit="0"*40`.

Absent keys crash instead of refusing:

- A sources dict without `load_error` raises `KeyError: 'load_error'` (`:461`).
- A dict without `catalog` raises `KeyError: 'catalog'` (`:468`).

These are the ABSENT-field refusal-path class.

The docstring (`:416-419`) and `15-REVIEW-DISPOSITIONS.md`'s CR-05 row both say "only when it was
computed from sources genuinely read from the committed blob at a resolved EMS commit". The code
checks a label, not a provenance. Not reachable today: `build_authority_record:361-367` feeds it only
`load_population_sources(commit=...)` output.

**Fix:** Record the commit in the loader and bind it in the gate. Refuse, never raise, on missing
keys.

```python
# load_population_sources, blob branch:
result["read_commit"] = commit
# evaluate_authoritative_population:
if commit is None or not isinstance(commit, str) or not _OBJECT_NAME_RE.fullmatch(commit):
    -> BLOCKED POPULATION_AUTHORITY_UNRESOLVED: no resolved EMS commit
if not isinstance(sources, dict) or sources.get("read_mode") != READ_MODE_BLOB \
        or sources.get("read_commit") != commit:
    -> BLOCKED POPULATION_AUTHORITY_UNRESOLVED: sources not read from the blob at {commit}
missing = [k for k in ("catalog", "corroborator", "load_error") if k not in sources]
if missing: -> BLOCKED POPULATION_AUTHORITY_UNRESOLVED: sources missing {missing}
```

Invert `test_a_non_blob_population_read_is_never_authority:350-353`: relabelled content with a
mismatched or absent `read_commit` must be BLOCKED. Add `commit=""` and a missing-key leg.

### GC-WR-02: `published_activation_record` binds the record to the classified path but not to its own content or its own git state

**File:** `src/hayes_verify/demo0_source_classifier.py:103-137` (claim at `:119-124`)

**Issue:** The docstring says "whether the record is published is a git fact about the record's own
path". The module is pure by design, so `record_git_state` is whatever dict the caller passes. The
record's content is also a caller dict, never read from `activation_record_path`. Nothing ties the
three together. Measured, each with a caller-supplied PUBLISHED-shaped state, each giving
**`ACTIVATED`**:

- `activation_record_path == activated_source_path` (a file activates itself).
- `activation_record_path: "no/such/record.json"`.
- `activation_record_path: "../../outside.json"` (never checked for repository-relativity, unlike
  WR-08's reader).

D15-19 caps the harm at relabelling a genuinely `PUBLISHED` row, so admission does not change.
D15-09's "provably unoccupied" `ACTIVATED` partition, and the CR-06 disposition's "git-derived"
wording, both rest on a caller discipline no test enforces. No caller exists yet to test:
`build_authority_record` never passes activation arguments.

**Fix:** In the pure predicate:

- refuse `activation_record_path == source_path`;
- refuse a path failing `demo0_git_reader._path_is_repository_relative` (or a pure copy of it);
- refuse when `record_git_state` does not carry `"path": activation_record_path`.

Then have `path_git_state` echo the `path` it measured, so the binding is checkable. When Phase 16
adds the impure caller, it must obtain the git state from `path_git_state(activation_record_path)`
and the record content from `read_blob_bytes_at`, with a named test. Until then, correct `:119-124`
to say the git state is caller-supplied.

### GC-WR-03: Two read-failure paths still record a component `absent` (WR-09 partially closed)

**File:** `src/hayes_verify/demo0_component_discovery.py:824-854`; `:506-512`, `:626`, `:663`,
`:714`, `:739`, `:747` (rglob sites); claim at `:15-21`

**Issue:** Two paths, both measured:

1. **A folded sibling's failure collapses the folded component to `absent`.** `discover_component`
   recurses into the sibling. If the sibling comes back `unresolved` (or `signature_ambiguous`),
   the `if sibling_result["status"] in (FOUND, MOVED)` test is false, and control falls to
   `result["status"] = ABSENT` at `:853`. With `orchestration.py` unreadable on every read:
   component 2 is `unresolved OSError: ...`, and **component 3 is `absent`, `search_error: None`**.
   `test_an_unreadable_folded_sibling_is_unresolved_not_absent` fails only the *second* read, so the
   sibling resolves and this path is never exercised.
2. **`pathlib.rglob` swallows `PermissionError`.** On Python 3.12.10, `Path.walk` has no `on_error`,
   so an unreadable subdirectory is skipped silently. With `os.scandir` denying
   `generated/locked/`, component 15, whose only candidate sits there, is **`absent`, `search_error:
   None`**. The same tree with the directory readable gives `moved`. The module docstring
   (`:15-16`) promises "an `OSError` walking a directory" is `unresolved`.

Both are the Claude's-Discretion rule this module exists to enforce: a read failure must never be an
`absent` finding.

**Fix:**

```python
# fold branch, before the FOUND/MOVED check:
if sibling_result["status"] in (UNRESOLVED, SIGNATURE_AMBIGUOUS):
    result["status"] = UNRESOLVED
    result["search_error"] = (f"folded-into sibling {sibling.spec_item} is "
                              f"{sibling_result['status']}: {sibling_result['search_error']}")
    return result
```

Replace every `rglob` with a walker that raises. For example, `os.walk(base, onerror=_raise)`,
where `_raise(exc)` re-raises so `discover_component`'s `except (OSError, ValueError)` reports
`unresolved`. Add tests for both legs: a sibling unreadable on its first read, and a denied
subdirectory.

### GC-WR-04: The schema still validates the contradictions its description says it rejects

**File:** `schemas/demo0_authority_record.schema.json:5`, `:187-194`, `:186`, `:204-231`, `:119-145`,
`:53`, `:61-62`

**Issue:** The description (`:5`, "Fourth") says an internally contradictory record "no longer
validates". The READY block (`:206`) says "exactly the 80 canonical validated IDs". All of the
following validate (measured against `_minimal_valid_record()` variants):

| # | Contradictory shape that validates | Why |
|---|---|---|
| 1 | READY, `VALIDATED_CONTROL_IDS` holding `EMS-CTRL-081` in place of 050, `MISSING_CONTROL_IDS: []` | CR-02's exact substitution. `^EMS-CTRL-[0-9]{3}$` admits 000 and 081-999. |
| 2 | READY with `EMS-CTRL-000` | Same pattern. |
| 3 | READY with `CORROBORATOR_DECLARED_COUNT: null` | WR-03's unreadable count, which the gate refuses. |
| 4 | READY with `CORROBORATOR_DECLARED_COUNT: 79` | No READY constraint on the count. |
| 5 | Admitted `PUBLISHED` row with `classification_reason: SOURCE_UNTRACKED` | No classification-to-reason binding. |
| 6 | Refused `CANDIDATE` row with `classification_reason: SOURCE_COMMITTED_AND_CLEAN` | Same. |
| 7 | `commit_drift_from_pin: true` while `resolved_commit == recorded_pin` | No binding. |
| 8 | `dirty_path_count_filtered` greater than `dirty_path_count_raw` | No binding. |

IN-01 makes this schema the last guard before disk. WR-04's cited negative control
(`test_a_non_canonical_validated_control_id_is_rejected`) tests only the lowercase and two-digit
forms, both of which the pattern already rejects. The canonical-shaped substitute is the input form
it misses.

**Fix:**

- In the VALIDATED items, use `"pattern": "^EMS-CTRL-(00[1-9]|0[1-7][0-9]|080)$"`. Combined with
  `minItems/maxItems: 80` and `uniqueItems`, that pins the set exactly.
- Add `"CORROBORATOR_DECLARED_COUNT": {"const": 80}` to the READY `then`.
- Add a ledger `allOf` pairing each classification with its reasons: PUBLISHED with
  COMMITTED_AND_CLEAN; CANDIDATE with DRAFT_NAMED/UNTRACKED/TRACKED_BUT_MODIFIED; UNRESOLVED with
  READ_FAILED/PATH_ABSENT/PATH_GITIGNORED; ACTIVATED with ACTIVATED_BY_PUBLISHED_RECORD. Do the
  same for `discovered_path_classifications`.
- Items 7 and 8 cannot be expressed in JSON Schema. Cite the record tests that cover them
  (`test_the_drift_field_agrees_with_the_records_own_two_commits`, and the dirty-count test)
  instead of claiming them structurally.
- Add one negative control per new rule, using `EMS-CTRL-081` as the substitute.

### GC-WR-05: The corroborator's unusable, duplicate and extra entries are silently dropped (CR-03's sibling)

**File:** `src/hayes_verify/demo0_population_gate.py:199-216`, `:282`, `:293-300`

**Issue:** CR-03's fix folds the catalog's `invalid_entry_indices` into `POPULATION_CATALOG_MALFORMED`.
`_corroborator_control_ids` still skips any entry that is not a dict, or whose `control_id` is
absent or non-string. It also collapses duplicates through `frozenset` at `:282`.

Measured: the real 80 IDs plus `{"name":"no id"}`, `{"control_id":81}`, `None` and a second
`EMS-CTRL-050`, with `scope_count: 80` (84 entries), gave **`READY_FOR_SPECIFICATION`**. D15-05 makes
the corroborator a population check in its own right, and SC3 names "absence and emptiness of the
fields it reads". The gate reads the corroborator's `control_id`, and an absent one reads as
agreement. The docstring's "caught structurally by row 8" (`:202-203`) is also stale: the arm is
row 9, and it does not catch this.

**Fix:** Return `(ids, invalid_indices)` from `_corroborator_control_ids`. Extend arm 9's detail to fire
on non-empty `invalid_indices`, on duplicates, or on `len(ids) != scope_count`, and name each shape.
Add a PM-09e mutant (delete one corroborator entry's `control_id`) with its reason substring.

### GC-WR-06: The draft matcher still misses `_draft` forms followed by a digit, a plural or a version letter (WR-10 partially closed)

**File:** `src/hayes_verify/demo0_source_classifier.py:85-87`

**Issue:** `(?:^|[_.\-/])draft(?:[_.\-]|$)` requires `draft` to be followed by `_`, `.`, `-` or the
end. Measured `draft_named=False` for `registry_v1_8_draft2.json`, `policy_draft2.yaml`,
`policy_drafts.json` and `policy_draftv2.json`. Each contains AUTH-02's literal `_draft` token. A
tracked, clean file so named classifies `PUBLISHED` and is admitted. This is the fail-open WR-10
described, one input form over.
`test_the_draft_matcher_catches_hyphenated_draft_forms` covers only hyphen forms.

**Fix:** `r"(?:^|[_.\-/])drafts?(?![a-z])"` with `re.IGNORECASE`:

| Name | Result |
|---|---|
| `draft2`, `drafts.json`, `draft_`, `draft.`, `draft-`, `draft` at end | match |
| `drafting`, `draftsman`, `overdraft`, `redraft` | no match |

Decide `draftv2` explicitly and pin it. Add the four names above as positive legs.

### GC-WR-07: `classify_source` still coerces unmeasured facts (WR-01 closed only in the adapter)

**File:** `src/hayes_verify/demo0_source_classifier.py:140-264` (branches `:208-243`)

**Issue:** WR-01's fix lives in `classify_from_git_state` (`:289-307`). `classify_source` is public, and
its docstring invites direct synthetic callers. It still branches on truthiness. Measured:

- `classify_source(exists=True, tracked=True, modified=None, ignored=None, draft_named=False,
  read_failed=False)` gives `PUBLISHED SOURCE_COMMITTED_AND_CLEAN`.
- `read_failed=None` gives `PUBLISHED`.

An unmeasured fact reading as authority is the exact shape WR-01 named.

**Fix:** Add a first row: `if not all(isinstance(v, bool) for v in facts.values()): return
UNRESOLVED/SOURCE_READ_FAILED`. Add a `None`/non-bool leg per fact to
`test_an_unmeasured_git_fact_is_a_read_failure_not_published`, driving `classify_source` directly.

### GC-WR-08: The interpreter-binding gate still misses common unbound forms, and its scope skips 12 of the phase's own documents (WR-12 partially closed)

**File:** `tests/test_demo0_phase_governance.py:69-71`, `:93-95`, `:98-106`

**Issue:** None of the following is flagged (measured through `_bare_python_invocations`):

| Missed form | Why it is missed |
|---|---|
| `Python -m pytest tests/` | Case-sensitive token; Windows resolves case-insensitively. |
| `PYTHON.EXE -m pytest tests/` | Same. |
| `pythonw -m pytest tests/`, `pythonw.exe scripts/x.py` | `\b` fails between `n` and `w`. |
| `pytest tests/test_demo0_git_reader.py` | A bare console script resolves through `PATH`, which is the T-1-28 hazard itself. |
| `uv run pytest tests/` | Same. |
| `cd ../hayes-aa4-runtime-promotion && .venv/Scripts/python.exe -m pytest` | "Bound" by the relative-prefix rule, but runs the sibling worktree's venv. This is the Bash-cwd anti-pattern `CLAUDE.md` lists. |

`_scanned_files` reaches only `15-*-PLAN.md`, `15-*-SUMMARY.md` and `test_demo0_*.py`. Twelve phase
documents are outside it, including `15-GAP-RED-OBSERVATIONS.md` and `15-VALIDATION.md`, where
executors record the commands they ran. Running the detector over them finds hits only in quoted
test output and the review's own quotations (`15-GAP-RED-OBSERVATIONS.md:1565-1584`,
`15-REVIEW.md:78,396-399`), not live instructions. Nothing guards those files going forward.

**Fix:**

- Compile `_INTERPRETER_TOKEN` with `re.IGNORECASE`, and widen it to `python(?:w|3(?:\.\d+)?)?|py`.
- Add a rule flagging `pytest` or `uv` as the first word of a command (not preceded by `-m\s+`).
- Flag a relative `.venv/Scripts/` form when the same line carries an earlier `cd`.
- Widen the glob to `15-*.md`, with an explicit exemption for fenced transcript blocks and the two
  review documents that quote offenders by design.
- Add each missed form above as a positive leg.

### GC-WR-09: The git-reader tests resolve both repository roots from the process cwd

**File:** `tests/test_demo0_git_reader.py:51-52`

**Issue:** `_HAYES_ROOT = Path(".")` and `_EMS_ROOT = Path("../ems")`. The line predates `diff_base`
(`a7d7cd9f013`). Gap closure added seven more dependents, including
`test_every_path_argument_is_fenced_behind_a_bare_double_dash` (`toplevel=_EMS_ROOT`),
`test_path_git_state_refuses_an_unconfirmed_root_or_a_non_relative_path`,
`test_a_failed_resolution_emits_none_not_a_measured_default` and
`test_every_sub_resolver_error_is_recorded`.

Run pytest from any other directory, for example the sibling worktree, and
`test_the_reader_resolves_both_repository_identities_live` resolves and asserts on whatever
repository the cwd is. That is a false pass, not a failure. Every other `test_demo0_*.py` resolves
from `__file__`, and `test_demo0_source_classifier.py:15-19`'s own docstring names this exact
anti-pattern.

**Fix:** `_HAYES_ROOT: Final[Path] = Path(__file__).resolve().parents[1]` and `_EMS_ROOT: Final[Path] =
(_HAYES_ROOT / "../ems").resolve()`.

## Info

### GC-IN-01: A NUL byte in a path escapes `_run_git` as `ValueError` (IN-05 partially closed)

**File:** `src/hayes_verify/demo0_git_reader.py:232-246`, `:321`
**Issue:** `path_git_state("a\x00b", ...)` raised `ValueError: embedded null character` (measured).
`_run_git` catches only `(TimeoutExpired, OSError)`, and `_path_is_repository_relative` does not
reject control characters. This breaks the "never an exception escaping this function's contract"
comment at `:322-323`.
**Fix:** Reject `"\x00"` in `_path_is_repository_relative`. Add `ValueError` to `_run_git`'s except
tuple.

### GC-IN-02: The disposition gate resolves one citation per row, not every citation

**File:** `tests/test_demo0_review_dispositions.py:150-153`; `15-REVIEW-DISPOSITIONS.md:62-65`
**Issue:** `assert resolved` passes if any single citation resolves. `_CITATION_RE` only parses the
`tests/<file>.py::<name>` form, so the WR-04 row (7 names, 1 parsed) and the WR-09 row (4 names, 1
parsed) are mostly unchecked. The disposition record says every `closed` row "was confirmed ... to
resolve". Every name does exist today (measured, by AST over `tests/test_*.py`), so this is a latent
gap, not a false row.
**Fix:** Parse bare `::name` continuations against the preceding file, and assert that every citation
resolves: `assert resolved == citations`.

### GC-IN-03: Four positive-path legs still read the working tree (IN-07 partially closed)

**File:** `tests/test_demo0_population_gate.py:68`, `:91`;
`tests/test_demo0_population_gate_mutation_kills.py:922`, `:945`
**Issue:** These legs call `load_population_sources` without `commit`, so they evaluate CANDIDATE
content:

- `test_the_derived_count_agrees_with_an_independent_corroborator_declaration`
- `test_the_two_population_sources_agree_on_the_exact_id_set`
- both baselines of `test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

The IN-07 row says the harness and "every killer" moved to the blob. That is true of the killers,
but not of the harness's own baseline.
**Fix:** Pass the resolved commit (`_EMS_COMMIT`, or `resolve_head_commit`) in all four places.

### GC-IN-04: Killer identity carries no information, and the harness prose is stale

**File:** `tests/test_demo0_population_gate_mutation_kills.py:3-10`, `:445-550`, `:867`;
`tests/test_demo0_population_gate.py:18`; `src/hayes_verify/demo0_population_gate.py:202-203`
**Issue:** All eleven killers have identical bodies, so any killer "kills" any mutant, and sweep
steps 4-5 cannot tell killers apart. The per-arm guarantee rests entirely on steps 2-3, which call
the gate independently. That is sound, but the module docstring says "a named per-arm test proves it
refuses for the right reason". The counts are stale in four places:

| Location | Says | Now |
|---|---|---|
| mutation-kills module docstring | "Nine named mutants, PM-01..PM-09" | 11 mutants, 15 targets |
| `:867` | "ten today" | 15 |
| `test_demo0_population_gate.py:18` | "eight distinct reason codes" | 9 |
| `demo0_population_gate.py:202-203` | "row 8" | row 9 |

**Fix:** State that the reason proof is `_sweep_problems` steps 2-3, and that the killers are a
uniform "gate refused" observer. Then correct the counts.

### GC-IN-05: `write_authority_record` truncates the committed record before writing it

**File:** `src/hayes_verify/demo0_authority_record.py:435-439`
**Issue:** `open("w")` truncates `generated/demo/demo_0_authority_record.json` before `json.dump` runs.
An I/O error or interrupt mid-dump leaves a truncated committed artifact. IN-01's "can never reach
disk" covers invalid records, not partial ones.
**Fix:** Write to `output_path.with_suffix(".json.tmp")`, then `os.replace` it onto `output_path`.

### GC-IN-06: `main()` has no named outcome for a legitimately BLOCKED build

**File:** `src/hayes_verify/demo0_authority_record.py:442-466`; `schemas/demo0_authority_record.schema.json:195-198`
**Issue:** Any identity resolution failure, or an unresolved EMS commit, makes the record unwritable,
because both `provider_error` fields are `const: null` and `read_mode` is `const: "blob"`. `main`
then dies with an uncaught `AuthorityRecordInvalidError` traceback. Failing closed is correct. But
a BLOCKED `POPULATION_AUTHORITY_UNRESOLVED` terminal state can never be recorded, and the operator
gets a stack trace instead of a named exit.
**Fix:** Catch `AuthorityRecordInvalidError` in `main`, print the named first error, and return a
distinct non-zero code. Record in the module docstring that an unresolved-authority build produces
no record by design.

---

_Reviewed: 2026-09-10_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
