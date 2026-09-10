---
phase: 15-authority-resolution-discovery
reviewed: 2026-09-10
depth: standard
diff_base: 16d310095c
files_reviewed: 15
files_reviewed_list:
  - src/hayes_verify/demo0_git_reader.py
  - src/hayes_verify/demo0_source_classifier.py
  - src/hayes_verify/demo0_population_gate.py
  - src/hayes_verify/demo0_component_discovery.py
  - src/hayes_verify/demo0_authority_record.py
  - schemas/demo0_authority_record.schema.json
  - tests/test_demo0_git_reader.py
  - tests/test_demo0_source_classifier.py
  - tests/test_demo0_population_gate.py
  - tests/test_demo0_population_gate_mutation_kills.py
  - tests/test_demo0_component_discovery.py
  - tests/test_demo0_authority_record_schema.py
  - tests/test_demo0_authority_record.py
  - tests/test_demo0_phase_governance.py
  - tests/test_portfolio_enforced_claim_gate.py
findings:
  critical: 6
  warning: 15
  info: 7
  total: 28
status: issues_found
---

# Phase 15: Code Review Report

**Reviewed:** 2026-09-10
**Depth:** standard (with targeted cross-module tracing of the refusal paths)
**Files Reviewed:** 15
**Status:** issues_found

## Summary

I reviewed the Phase 15 surface (`git diff 16d310095c` over the 15 listed files, +5409/-20). Every
defect below was checked against the code. Where a claim could be executed, I ran it in-process with
`./.venv/Scripts/python.exe`. Those runs were read-only against both repositories. The one git probe
that could write ran against a throwaway repository in the session scratchpad.

This phase repeats the defect class the project keeps meeting: controls that look enforced but cannot
fail.

- **The mutation harness does not observe the gate.** With `evaluate_population`'s refusal loop fully
  disabled (`POPULATION_BLOCKING_REASONS = ()`, so every input reads READY), **7 of the 9 mutants
  still report "killed."** Only PM-05 and PM-06 survive (CR-04). D15-08's guarantee rests on this
  harness, and the population-gate module docstring says the harness proves each refusal arm fires.
  Neither holds.
- **The population gate emits `READY_FOR_SPECIFICATION` with `MISSING_CONTROL_IDS` non-empty.** This
  happens whenever an ID is substituted: a non-canonical or out-of-range ID takes the place of a real
  one while the unique count stays at 80 (CR-02). It also returns READY when catalog entries carry no
  usable `control_id` (CR-03).
- **The "read-only" reader writes to the repository.** `git status` refreshes and rewrites
  `.git/index`. I measured this: the index mtime moved from 1789051818 to 1789051821 across one
  `resolve_dirty_paths` call (CR-01). Every record build runs `status` against `../ems`.
- **Blob-is-authority (D15-01) fails open when the EMS commit is absent.** The population gate
  silently falls back to a working-tree (CANDIDATE) read, and the record drops `read_mode`, so the
  fallback is invisible (CR-05).
- **The `ACTIVATED` predicate trusts a self-attested record and never binds it to the path being
  classified.** A record for any other path turns a non-existent, gitignored, draft-named, untracked
  file into `ACTIVATED`, which is then admitted (CR-06).

The schema and the record tests do not backstop any of these. The schema does not encode the gate's
invariants (READY implies no blocking reason and 80 validated IDs; admitted implies PUBLISHED or
ACTIVATED; `provider_error` null), so an internally contradictory record validates (WR-04).

## Orchestrator leads (OF-1..OF-8): disposition

| Lead | Disposition | Evidence |
|---|---|---|
| OF-1 | **Confirmed, and worse than stated.** | `test_the_mutation_harness_is_not_vacuous_and_restores_every_module` (`tests/test_demo0_population_gate_mutation_kills.py:632-667`) never runs `run_module_tests` unmutated or under an identity mutant. The lead's proposed compensating guard, the per-target `message_substring`, is weak. Every substring is hard-coded into the killer test's own assertion message (e.g. `:380`, `:392`, `:402`), so it matches whenever the killer's assert fires, whatever the gate did. The deeper defect is CR-04: the killers mostly check derived fields, not refusal. See WR-11 and CR-04. |
| OF-2 | **Confirmed consistent, with one fail-open caveat.** | The widened arm 8 (`demo0_population_gate.py:244-248`) is a strict fail-closed extension under one reason code, consistent with D15-05/D15-17. Caveat: the declared-count leg is skipped silently when `scope_count` is absent or not an `int`. I measured `{"scope_count": "79"}`: READY, with `CORROBORATOR_DECLARED_COUNT: None` (WR-03). |
| OF-3 | **Confirmed for the code surface; PROJECT.md not settled (out of scope).** | `CITED_SOURCE_PATHS` (`demo0_authority_record.py:73-85`) cites `v1_5` and `v1_8_draft` but not `wave2d_evaluator_registry_v1_8.json`. In the committed record, components 4 and 5 are `status: found`, and their untracked state (`CANDIDATE (SOURCE_UNTRACKED ...)`) appears only in free-text `notes`. Component 15 is also `found` while its notes say `UNRESOLVED (SOURCE_PATH_GITIGNORED)`. The record does not present them as published, but only a prose parse can tell (IN-04). |
| OF-4 | **Fix confirmed for code; scope wording partly stated; detector has real gaps.** | `_scanned_files` (`tests/test_demo0_phase_governance.py:66-74`) states in its docstring that it scans SUMMARY files. However, `test_no_phase_fifteen_plan_invokes_a_bare_python` is named for plans, and `test_every_phase_fifteen_plan_is_reached_by_the_scanner` (`:122-145`) never checks that summaries are reached. The detector also misses `py -m`, `python -u -m`, `python -X` and `py -3`, and accepts any `Scripts/`-prefixed interpreter, including the sibling worktree's venv (WR-12). |
| OF-5 | **Disclosure confirmed; numbers not re-measured.** | `15-AUTHORITY-DECISIONS.md:224-241` records that the `1362 passed / 1 failed` baseline predates RED-2 and RED-3, and gives the corrected derivation. I ran no full suite, so the arithmetic is not independently re-measured here. |
| OF-6 | **Confirmed, with a slight widening.** | `tests/test_demo0_authority_record.py:110-118` exempts `normalized == "" and path.endswith(".notes")`. Because `normalized = value.strip().upper()`, whitespace-only notes are exempt too, and the exemption covers all 17 components' `notes`, not only component 6. The schema's `additionalProperties: false` confines `.notes` to `component_inventory[]`, so it cannot mask a placeholder elsewhere (IN-06). |
| OF-7 | **Refuted as a defect.** | I ran the gate's own analyser over the five `demo0_*` modules. `ADMISSIBLE_AUTHORITY_CLASSIFICATIONS`, `_DRAFT_NAME_RE` and `SOURCE_DRAFT_NAMED` carry **zero** claim-phrase matches and no marker. The wrapped `tests/...py::` / test-name text is plain prose the gate does not need to resolve. It is not an `# enforced-by:` marker, and would not parse as one. The fifth locus is disclosed at `15-AUTHORITY-DECISIONS.md:170` and `15-09-SUMMARY.md:38`. The gate itself has a scope gap: it sweeps only module-level constants' attached comments and docstrings, never module docstrings. So `demo0_population_gate.py:46-48`'s claim that the mutation harness proves each arm (false, CR-04) is outside what the widened gate can see. |
| OF-8 | **Partially confirmed.** | At HEAD, no line in any of the 15 files exceeds 100 columns (measured), so the reflow landed. `tests/test_lint_line_length_regression.py` was not re-run in this review. |

## Critical Issues

### CR-01: The "read-only" reader rewrites the target repository's index on every `status` call

**File:** `src/hayes_verify/demo0_git_reader.py:304`, `:355` (issued via `_run_git`, `:202-219`)
**Issue:** By default, `git status` refreshes the index and writes the refreshed stat data back to
`.git/index`, taking `index.lock` to do so. Git documents this as an optional lock, disabled by
`--no-optional-locks` or `GIT_OPTIONAL_LOCKS=0`. `_git_env` (`:192-199`) rebuilds the environment
without `GIT_OPTIONAL_LOCKS`, and `_run_git` never passes `--no-optional-locks`.

I measured this against a scratch repository: after `touch f.txt`, one `resolve_dirty_paths` call
moved `.git/index` mtime from `1789051818` to `1789051821`. `build_authority_record` runs `status`
against `../ems` once for the identity and once per cited path (`path_git_state`, `:355`). Each call
is a write into the sibling repository, and each can race the user's own git commands (`index.lock
exists`) in a worktree CLAUDE.md marks protected.

The module docstring's claim that the allowlist contains "none of them a write verb" (`:82`) is
therefore false in effect. The allowlist test (`tests/test_demo0_git_reader.py:93-100`) checks verb
names only, so it cannot catch this.
**Fix:**
```python
cp = subprocess.run(
    ["git", "--no-optional-locks", "-C", str(repository_root), *config_args, verb, *args],
    ...
)
# and in _git_env():
env["GIT_OPTIONAL_LOCKS"] = "0"
```
Add a named test that builds a scratch repository under `tmp_path`, dirties a tracked file's mtime,
runs `resolve_dirty_paths` and `path_git_state`, and asserts that `.git/index` bytes and mtime are
unchanged. Add an argv test asserting `--no-optional-locks` precedes the verb.

### CR-02: The population gate reports READY while `MISSING_CONTROL_IDS` is non-empty (ID substitution)

**File:** `src/hayes_verify/demo0_population_gate.py:282-298`
**Issue:** AUTH-03 requires exactly the 80 IDs `EMS-CTRL-001`..`EMS-CTRL-080`, with
`MISSING_CONTROL_IDS` empty. No arm tests membership against `EXPECTED_CONTROL_IDS`:
- The endpoint arm checks only 001 and 080.
- The short and long arms check only the count.
- Arm 8 compares the catalog against the corroborator, not against the expected set.

Measured results:
- Replace `EMS-CTRL-050` with `EMS-CTRL-081` in both sources: `READY_FOR_SPECIFICATION`,
  `MISSING_CONTROL_IDS: ['EMS-CTRL-050']`, `BLOCKING_REASON: None`.
- A non-canonical `"ems-ctrl-050 "` in place of 050 gives the same result.

`VALIDATED_CONTROL_IDS` then carries `EMS-CTRL-081`, which Phase 16 reads as authority. The gate
computes the very field AUTH-03 says must be empty and never refuses on it.
**Fix:** Add a membership refusal, either as its own arm or as a fold into an existing arm with a
disclosed name. Place it after DUPLICATE and before SHORT/LONG:
```python
unexpected_ids = sorted(unique_id_set - frozenset(EXPECTED_CONTROL_IDS))
POPULATION_ID_SET_MISMATCH: (
    bool(missing_control_ids) or bool(unexpected_ids),
    f"missing: {missing_control_ids}; unexpected: {unexpected_ids}",
),
```
Add a PM mutant (substitute one ID in both sources) whose killer asserts on `BLOCKING_REASON`.

### CR-03: Catalog entries with an absent or non-string `control_id` are silently dropped and the gate passes

**File:** `src/hayes_verify/demo0_population_gate.py:143-152`, `:218`
**Issue:** `extract_control_ids` collects unusable entries into `invalid_entry_indices`. Its docstring
says this is "so a caller can name exactly which entries were unusable". The only caller then
discards the result (`ids, structural_reason, _invalid_entry_indices = ...`, `:218`).

Measured: the real 80 IDs plus `{"name": "no id"}`, `{"control_id": 81}` and `None` gives
`READY_FOR_SPECIFICATION`, `DISCOVERED_CONTROL_COUNT: 80`. This is the field-absence fail-open SC3
names ("absence and emptiness of the fields it reads"), at entry level. It is not covered by any arm,
test or mutant.
**Fix:** Fire `POPULATION_CATALOG_MALFORMED` (detail naming the indices) when
`invalid_entry_indices` is non-empty, and add a PM mutant that deletes one entry's `control_id` key.

### CR-04: The mutation-kill harness cannot tell a working gate from a disabled one (7 of 9 mutants "killed" with the gate off)

**File:** `tests/test_demo0_population_gate_mutation_kills.py:342-438` (killers), `:598-629` (sweep);
claim at `src/hayes_verify/demo0_population_gate.py:46-48`
**Issue:** Most killer tests assert on derived data fields, or on the mutated input itself, rather than
on the gate's refusal:
- PM-01: `MISSING_CONTROL_IDS`.
- PM-02: `DUPLICATE_CONTROL_IDS`.
- PM-03 and PM-04: the `*_PRESENT` booleans.
- PM-07: `UNIQUE_CONTROL_IDS <= 80`.
- PM-09a: a set comparison the test recomputes itself.
- PM-09b: field equality.
- PM-08's killer (`:396-404`) asserts `isinstance(sources["catalog"], dict)` and never consults the
  gate result at all.

Only PM-05 and PM-06 inspect `BLOCKING_REASON`. Measured: with
`g.POPULATION_BLOCKING_REASONS = ()` (the gate can never refuse, and every input is READY), running
`test_every_declared_mutant_is_killed_by_its_named_control` in-process reports **only PM-05 and PM-06
as survivors**. PM-01..04, 07, 08 and 09 (both targets) still count as killed.

The declared `message_substring`s cannot compensate, because each is hard-coded into the killer's own
assertion message (e.g. `"EMS-CTRL-042"` at `:347`, `"observed unique count ..."` at `:392`,
`"observed type: list"` at `:402`). D15-08 requires that each mutant "kills the gate with its own
exact reason". The mechanism proves field computation, not refusal. This is the "leg that passes with
the feature fully disabled" shape recorded in plan 14-14.
**Fix:** Every killer must fail on the **gate's** output, and the substring must be matched against
the gate's `BLOCKING_REASON`, not the test's own message:
```python
def test_a_dropped_id_is_refused_as_a_short_population() -> None:
    sources = g.load_population_sources(ems_repository_root=_EMS_ROOT)
    result = g.evaluate_population(sources["catalog"], sources["corroborator"])
    assert result["DEMO_0_STATUS"] == g.DEMO_0_STATUS_READY, result["BLOCKING_REASON"]
```
Then set each target's `message_substring` to the arm's reason code plus detail (e.g.
`"POPULATION_SHORT: observed unique count 79"`). Add a meta-mutant over `POPULATION_BLOCKING_REASONS = ()`
that every arm's killer must kill, and correct the module docstring at `:46-48` until it is true.

### CR-05: Blob-is-authority fails open to a working-tree read when the EMS commit is absent, and the record hides it

**File:** `src/hayes_verify/demo0_authority_record.py:262-267`; `src/hayes_verify/demo0_population_gate.py:356`, `:387`
**Issue:** `load_population_sources(..., commit=ems_identity["commit"])` passes `None` whenever
commit resolution fails. That includes a `REPOSITORY_CONFINEMENT_FAILED`, which returns before any
resolver runs. On `commit is None`, the loader reads the **working tree** and labels it
`read_mode: "CANDIDATE"`. `evaluate_population` then runs on candidate content and can return READY.

`build_authority_record` copies neither `read_mode` nor `load_error` into the record, so the record's
`population_gate_result` cannot say whether it came from a blob or from candidate content. D15-01:
"Authority *always* comes from the blob. Tree content is recorded as `CANDIDATE` and never trusted as
authority." The absent-commit path trusts it. (The schema's `resolved_commit` pattern would reject
such a record, but nothing validates at build or write time; see IN-01.)
**Fix:**
```python
if ems_identity["commit"] is None:
    population_gate_result = _blocked("POPULATION_AUTHORITY_UNRESOLVED: no resolved EMS commit")
else:
    sources = load_population_sources(ems_repository_root=..., commit=ems_identity["commit"])
    ...
```
Also carry `read_mode` and `load_error` into `population_gate_result` (schema: `read_mode` const
`"BLOB"`).

### CR-06: The `ACTIVATED` predicate accepts a self-attested record for any path, ahead of the absent, ignored, draft and untracked rows

**File:** `src/hayes_verify/demo0_source_classifier.py:93-108`, `:174-179`, `:220-228`
**Issue:** `published_activation_record` checks only that `activation_record_path` and
`activated_source_path` are truthy and that `record_classification == "PUBLISHED"`. It never compares
`activated_source_path` with the path being classified, and `classify_from_git_state` does not either.
`record_classification` is also the record's own claim about itself; nothing classifies the
activation record's file.

The branch sits above rows 3-7, so it overrides absence, gitignore, draft-naming and untracked state.
Measured:
- `classify_source(exists=False, ignored=True, draft_named=True, ...)` with a record for
  `registry/other.json` gives `ACTIVATED`.
- `classify_from_git_state("config/foo.draft.yaml", {tracked: False, modified: True, ...})` gives
  `ACTIVATED`.

`eligibility_authority_admission` then admits both. The inline comment (`:172-173`) says "a spoofed
... record can never masquerade", which is false. The docstring states that Phase 16's row builder
"consumes this function; it does not reimplement it", so this latent bypass ships as the contract.
**Fix:**
```python
def published_activation_record(record, *, source_path: str) -> bool:
    return (isinstance(record, dict)
            and record.get("activated_source_path") == source_path
            and bool(record.get("activation_record_path"))
            and record.get("record_classification") == PUBLISHED)
```
Also derive `record_classification` by classifying the activation record's own path through the
reader, rather than reading it from the record. Move the activation branch below `not exists` and
`ignored`. Add a negative leg with a mismatched `activated_source_path`.

## Warnings

### WR-01: `classify_from_git_state` coerces unknown (`None`) facts to False, so a missing `modified` reads PUBLISHED

**File:** `src/hayes_verify/demo0_source_classifier.py:220-228`
**Issue:** `bool(git_state["modified"])` and `bool(git_state["ignored"])` turn `None` ("not measured")
into "clean" and "not ignored". Measured:
`{"exists": True, "tracked": True, "modified": None, "ignored": None, "provider_error": None}` gives
`PUBLISHED`. `path_git_state` never emits this shape today, but the adapter accepts any dict, and
absence reading as authority is the exact fail-open this phase forbids.
**Fix:** `read_failed = git_state.get("provider_error") is not None or any(git_state.get(k) is None
for k in ("exists", "tracked", "modified", "ignored"))`.

### WR-02: The admission gate admits an empty `source_path` and crashes on an unhashable classification

**File:** `src/hayes_verify/demo0_source_classifier.py:249-315`
**Issue:** Measured results:
- `eligibility_authority_admission("PUBLISHED", source_path="")` returns `admitted: True`. The
  source cannot be named, which contradicts the rule that a blocking reason names its path.
- `eligibility_authority_admission(["PUBLISHED"], source_path="x")` raises `TypeError` (unhashable
  `in frozenset`) instead of refusing under arm 1.
**Fix:** Refuse with `AUTHORITY_REFUSED_UNKNOWN_CLASSIFICATION` when `not isinstance(classification,
str)`. Refuse with a new named reason when `not source_path` or it is not a `str`.

### WR-03: The declared-count leg of arm 8 is skipped silently when `scope_count` is absent or not an int

**File:** `src/hayes_verify/demo0_population_gate.py:175-187`, `:245-247`
**Issue:** `declared_count_disagrees` requires `corroborator_declared_count is not None`. A corroborator
missing `scope_count`, or carrying `"80"`, `80.0` or `"79"`, turns the D15-05 comparison off
entirely. Measured: `scope_count: "79"` gives READY with `CORROBORATOR_DECLARED_COUNT: None`. PM-09b
covers only an int mismatch.
**Fix:** Treat an absent or non-int `scope_count` as a disagreement ("corroborator declares no
readable scope_count"), and add a PM-09c mutant that deletes the key.

### WR-04: The schema does not encode the invariants the record exists to carry

**File:** `schemas/demo0_authority_record.schema.json:65-143`, `:20-64`
**Issue:** All of the following validate:
- `DEMO_0_STATUS: READY_FOR_SPECIFICATION` with a non-null `BLOCKING_REASON`, with
  `VALIDATED_CONTROL_IDS: []`, or with non-empty `MISSING_CONTROL_IDS`.
- `DISCOVERED_CONTROL_COUNT: 0`.
- `source_ledger: []`, since the array has no `minItems`.
- A ledger row `classification: CANDIDATE, authority_admitted: true`.
- `provider_error: "STATUS_RESOLUTION_FAILED"` alongside `dirty_path_count_raw: 0`.
- `VALIDATED_CONTROL_IDS` items of any non-empty string, since there is no `^EMS-CTRL-\d{3}$`
  pattern.
- 17 component rows that all carry `spec_item: 1`.

`tests/test_demo0_authority_record.py::test_no_required_field_is_a_placeholder` never checks that
either `provider_error` is null. So a record whose identity resolution failed, with every field
populated by fallback defaults, passes both the schema and the placeholder sweep.
**Fix:** Add `if/then` blocks:
- READY implies `BLOCKING_REASON` const null, `VALIDATED_CONTROL_IDS` `minItems/maxItems: 80` with
  `uniqueItems`, and `MISSING_CONTROL_IDS` and `DUPLICATE_CONTROL_IDS` `maxItems: 0`.
- `authority_admitted: true` implies `classification` in `["PUBLISHED","ACTIVATED"]`.

Also:
- Make both `provider_error` fields `const: null`, or assert them null in a named test.
- Add `source_ledger.minItems: 11` and the ID pattern.
- Give each new rejection its own negative control in `tests/test_demo0_authority_record_schema.py`.

### WR-05: Failed resolutions emit defaults that read as measured values

**File:** `src/hayes_verify/demo0_git_reader.py:296-306`, `:412-425`, `:448-453`
**Issue:** On `STATUS_RESOLUTION_FAILED`, `dirty_path_count_raw` and `dirty_path_count_filtered` stay
`0`, which reads as a clean repository. With `commit: None`, `commit_drift_from_pin` is `False`,
which reads as "no drift". `resolve_repository_identity` also records only the *first* sub-resolver's
`provider_error` (`:455-458`), masking later failures.
**Fix:** Use `None` for unmeasured counts and drift, record every sub-resolver error, and make the
schema reject a non-null `provider_error` (WR-04).

### WR-06: The dirty count honours repository configuration and collapses untracked directories

**File:** `src/hayes_verify/demo0_git_reader.py:304`
**Issue:** `status --porcelain` uses `status.showUntrackedFiles` from `../ems/.git/config` or user
config, and `GIT_CONFIG_OVERRIDES` does not pin it. A `no` setting hides all 114 untracked entries,
yet the raw count is declared authoritative. Under the default `normal` mode, an untracked directory
is one line, so the count is of porcelain entries, not paths. CONTEXT's "116 dirty paths" is a count
of entries.
**Fix:** Pass `--untracked-files=all` and `--ignore-submodules=none` explicitly, or add
`status.showUntrackedFiles=all` to the overrides, and name the counted unit in the record.

### WR-07: The `--` fence does not stop pathspec interpretation, and directory paths read as tracked

**File:** `src/hayes_verify/demo0_git_reader.py:347-361`, `:324`
**Issue:** After `--`, `ls-files`, `status` and `check-ignore` still interpret globs and `:(magic)`.
Measured in the scratch repository:
- `path_git_state("*.txt")` gives `tracked: True` for a path that does not exist.
- `":(glob)**/f.txt"` gives `tracked: True` together with `PATH_STATE_READ_FAILED`.

For a directory (component 5's `src/hayes_verify/evaluator_families`), `ls-files --error-unmatch`
succeeds if *any* file beneath it is tracked, so a partially-tracked package classifies as a single
tracked unit.
**Fix:** Add `env["GIT_LITERAL_PATHSPECS"] = "1"` to `_git_env`. Refuse directory paths in
`path_git_state`, or classify each file under them.

### WR-08: `path_git_state` has no confinement check and accepts absolute or `..` paths

**File:** `src/hayes_verify/demo0_git_reader.py:332-345`
**Issue:** The docstring's control 3 is applied only in `resolve_repository_identity` and
`read_blob_bytes_at`. `path_git_state` runs three git calls with no `repository_root_confirmed`
check. A root that is a non-repository directory inside another repository silently reads the
enclosing repository. `(Path(repository_root) / path).exists()` with an absolute `path` ignores the
root entirely.
**Fix:** Call `repository_root_confirmed` first, returning `REPOSITORY_CONFINEMENT_FAILED`. Refuse a
`path` that is absolute or whose normalized form starts with `..`.

### WR-09: Component discovery collapses read failures into `absent`, or crashes

**File:** `src/hayes_verify/demo0_component_discovery.py:439-445`, `:794-798`, `:506`, `:602`, `:635`, `:664`, `:682`, `:706`, `:724`, `:759-766`
**Issue:**
- `_defines_symbol` returns `False` on `OSError`, and the folded-sibling check does
  `except OSError: continue`. An unreadable file therefore becomes `absent`, which is exactly what
  the module docstring's `unresolved` status exists to prevent.
- No resolver catches `UnicodeDecodeError`, and `discover_component` catches only `OSError` and
  `JSONDecodeError`. A non-UTF-8 file under `generated/` crashes the whole inventory build.
- The "non-empty search space" controls are bare `assert`s. They are stripped under `-O`, and when
  they fire, `discover_component` does not catch the `AssertionError`, so the build crashes rather
  than reporting `unresolved`.
**Fix:** Propagate `OSError` and `UnicodeDecodeError` out of `_defines_symbol` and the sibling check.
Catch `(OSError, ValueError)` in `discover_component`. Replace the `assert files` guards with an
explicit `return (), "SEARCH_SPACE_EMPTY: ...", commands`.

### WR-10: The draft matcher misses hyphenated `_draft` forms and fails open to PUBLISHED

**File:** `src/hayes_verify/demo0_source_classifier.py:77`
**Issue:** `(?:^|[_./])draft(?:[_.]|$)` does not match `policy_draft-v2.json`, even though that name
*is* AUTH-02's literal `_draft` form, nor `policy-draft.yaml`. Both return `False` (measured). A
tracked, clean file so named classifies `PUBLISHED` and is admitted. The negative-leg test
(`tests/test_demo0_source_classifier.py:221-230`) has no hyphen case.
**Fix:** `r"(?:^|[_.\-/])draft(?:[_.\-]|$)"`, with the positive cases `policy_draft-v2.json` and
`policy-draft.yaml` added to the test.

### WR-11: The non-vacuity test's docstring credits a guard its body does not contain (OF-1)

**File:** `tests/test_demo0_population_gate_mutation_kills.py:632-667`
**Issue:** The docstring says the test stops "a harness that reported failure unconditionally". The
body never calls `run_module_tests` in an unmutated state or under an identity mutant. The
`message_substring` backstop is self-fulfilling, because each substring is hard-coded in the killer's
own assertion message.
**Fix:** Add an identity-mutant leg: `apply_mutant(g, "load_population_sources",
g.load_population_sources)`, then assert `run_module_tests(...)` returns `{}` for every killer. Once
CR-04 is fixed, match substrings against the gate's `BLOCKING_REASON`.

### WR-12: The interpreter-binding gate misses common unbound forms and accepts the sibling worktree's interpreter

**File:** `tests/test_demo0_phase_governance.py:51-63`, `:122-145`
**Issue:** None of the following is flagged (measured): `python -u -m pytest tests/`, `py -m pytest
tests/`, `py -3 scripts/x.py`, `python -X utf8 scripts/x.py`,
`../hayes-aa4-runtime-promotion/.venv/Scripts/python.exe -m pytest tests/`, and
`C:/Python312/Scripts/python -m pytest`. The last two are "bound" only because they are
`Scripts/`-prefixed, and the sibling-worktree venv is precisely the T-1-28 hazard. In addition,
`test_every_phase_fifteen_plan_is_reached_by_the_scanner` does not check that `15-*-SUMMARY.md` files
are reached, although the gate relies on scanning them (OF-4).
**Fix:**
- Allow leading option flags before `-m`/`-c`/path: `^(?:-[A-Za-z]\S*\s+)*(?:-m\b|-c\b|...)`.
- Add a `py` launcher token.
- Bind only `(?:^|[\s"'`])\.?/?\.venv[/\\]Scripts[/\\]$`, relative to the repository.
- Assert that the summaries glob is reached.

### WR-13: The argument-fence test never exercises `read_blob_bytes_at`'s `cat-file` calls

**File:** `tests/test_demo0_git_reader.py:168-194` (recorder at `:77-85`)
**Issue:** `_argv_recorder` returns empty stdout, so `repository_root_confirmed` returns `False`, and
`read_blob_bytes_at` returns `None` before either `cat-file` call. Measured: under the recorder, the
only verb recorded is `rev-parse`. The test and the module docstring (`demo0_git_reader.py:64`) name
this test as the fence gate for the blob read, but it checks only `path_git_state`'s argv.
**Fix:** Make the recorder answer `rev-parse --show-toplevel` with the resolved root, then assert that
both `cat-file -e` and `cat-file blob` argvs were captured and fenced.

### WR-14: A tagless EMS repository produces a schema-invalid record; tag detection depends on locale

**File:** `src/hayes_verify/demo0_git_reader.py:148`, `:278-287`; `schemas/demo0_authority_record.schema.json:51`
**Issue:** `resolve_latest_tag` deliberately returns `latest_tag: None` for "no reachable tag", but
the schema requires `latest_tag` to be a non-empty string. The two halves disagree about a state the
code calls legitimate. Separately, `LANG` and `LC_ALL` pass through `_git_env`, so localized git
stderr defeats `_NO_TAG_STDERR_MARKERS` and turns a tagless repository into `TAG_RESOLUTION_FAILED`.
**Fix:** Make `latest_tag` `["string","null"]` with `minLength: 1` on the string branch, and set
`LC_ALL=C` in `_git_env`.

### WR-15: A load failure is recorded as `POPULATION_CATALOG_MALFORMED`, losing the named load error

**File:** `src/hayes_verify/demo0_authority_record.py:262-267`; `src/hayes_verify/demo0_population_gate.py:364-366`
**Issue:** On `LOAD_CATALOG_UNREADABLE` or `LOAD_*_PARSE_FAILED`, `catalog` is `None`, and
`evaluate_population(None, ...)` reports "the parsed catalog is not a dict". The loader's docstring
insists that a load failure is a *named* `load_error` (D15-11 UNRESOLVED-class), but the record
carries the wrong reason and drops the real one.
**Fix:** Short-circuit when `load_error` is set to `BLOCKED` with `BLOCKING_REASON = load_error`, and
carry `load_error` into the record.

## Info

### IN-01: `write_authority_record` does not validate, and nothing in the tree calls it

**File:** `src/hayes_verify/demo0_authority_record.py:313-324`
**Issue:** No `.py` file in the tree calls `build_authority_record` or `write_authority_record`, apart
from one key-structure test. The committed record was produced by an invocation that cannot be
reproduced from code, and the writer performs no schema validation before writing.
**Fix:** Validate against the schema inside `write_authority_record`, and add a small entry point that
names the output path.

### IN-02: Three incompatible `read_mode` vocabularies

**File:** `src/hayes_verify/demo0_population_gate.py:359`, `:387`; `src/hayes_verify/demo0_authority_record.py:184`; `schemas/demo0_authority_record.schema.json:99`
**Issue:** The loader uses `"BLOB"` / `"CANDIDATE"`, the schema uses `"blob"` / `"working_tree"`, and
the ledger hard-codes `"working_tree"`.
**Fix:** Pick one vocabulary and declare it once.

### IN-03: The scratch filter matches `.pytest` anywhere in the porcelain line

**File:** `src/hayes_verify/demo0_git_reader.py:152`, `:311-313`
**Issue:** The filter matches, for example, `src/foo.pytest.py`, or either side of a rename line.
**Fix:** Match on the parsed path's leading segment (`.pytest-*`), and emit the pattern as a glob.

### IN-04: Git-tracking status of components is available only as free text (OF-3, OF-6)

**File:** `src/hayes_verify/demo0_authority_record.py:197-220`, `:237`
**Issue:** Components 4, 5 and 15 read `status: found`. Their CANDIDATE/UNRESOLVED git state exists
only inside `notes`, so a Phase 16 consumer has to parse prose.
**Fix:** Add a structured `discovered_path_classifications` field in the schema.

### IN-05: `_run_git` lets `TimeoutExpired` and `FileNotFoundError` escape

**File:** `src/hayes_verify/demo0_git_reader.py:210-218`
**Issue:** These exceptions escape instead of becoming a named `provider_error`, contrary to every
resolver's contract.
**Fix:** Catch both and return `(128, b"", str(exc))`.

### IN-06: The empty-`notes` exemption is slightly wider than disclosed (OF-6)

**File:** `tests/test_demo0_authority_record.py:110-118`
**Issue:** `value.strip()` also exempts whitespace-only notes, and the rule applies to all 17 rows.
**Fix:** Test `value == ""`, and restrict the rule to spec items whose declaration's `notes == ""`.

### IN-07: The positive-path population test runs on a working-tree (CANDIDATE) read

**File:** `tests/test_demo0_population_gate.py:39`
**Issue:** `test_the_real_catalog_passes_the_population_gate` calls `load_population_sources` without
`commit`, so AUTH-03's positive path is proven on candidate content rather than on the blob D15-01
names as authority. The mutation harness's `_REAL_SOURCES` does the same
(`tests/test_demo0_population_gate_mutation_kills.py:191`).
**Fix:** Load at `RECORDED_EMS_PIN`, or at the resolved commit.

---

_Reviewed: 2026-09-10_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
