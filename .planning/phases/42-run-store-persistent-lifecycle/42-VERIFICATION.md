---
phase: 42-run-store-persistent-lifecycle
verified: 2026-10-19T07:06:40Z
status: human_needed
score: 3/4 roadmap success criteria verified (SC3 UNCERTAIN pending the developer's disposition of R2-WR42-02)
overrides_applied: 0
human_verification:
  - test: "Rule on R2-WR42-02 (42-REVIEW-2.md): the SC3 no-delete/no-overwrite AST gate is evaded by plain forms"
    expected: "Developer selects fix (test-only, additive: add `renames` to BANNED_CALLS, flag ImportFrom aliases of banned names, non-literal getattr, __dict__ subscripts, string-table rows; add the eight plants to MUTATION_PLANTS) or accept with a recorded rationale. If fix is selected, SC3 is FAILED until a gap plan lands."
    why_human: "SC3 says 'an AST test fails if the store module offers a delete or overwrite of a written record'. Verifier reproduced two counterexamples independently: `record_mutation_problems` returns [] for _CLEAN_STORE + `def _x(p, q): os.renames(p, q)` and for _CLEAN_STORE + `from os import unlink as kill` / `kill(p)`, while `os.remove(p)` is red. The developer's WR42-03 ruling named four forms, all covered; whether SC3 requires more is a scope decision no test can settle."
  - test: "Rule on R2-WR42-01: below-root link check is check-then-use (TOCTOU)"
    expected: "Fix (post-publish identity check, or a handle-based open that needs new design) or record an `accept` threat row with rationale (Phase 44 owns concurrency)"
    why_human: "Reviewer's failing input: open a run in a plain store, wrap `tempfile.mkstemp` so that just before the real call it renames `events` away and makes `events` a junction to `<fake repo>/evidence/swapped`, then `append_event(CONSUMED)` returns ('OK', '0004-CONSUMED.json') and `evidence/swapped/0004-CONSUMED.json` exists. Requires a concurrent local writer; T-42-07 accepts concurrent forks but no row accepts link races, so under CLAUDE.md it needs a named check or an explicit accept."
  - test: "Rule on R2-WR42-03: public `write_manifest` validates shape only, so a shape-valid inconsistent manifest squats the real run id"
    expected: "Correct the docstring and either accept the residual or make the function private / build through manifest_for (public-API change)"
    why_human: "Reviewer's failing input: take `_manifest()` for the valid request, set `commit_sha = '0'*40` and `target_repository = 'https://github.com/someone/else'`, `write_manifest` returns the real run id SVC-fce1b7ea..., then `submit_request(VALID_REQUEST, ...)` raises STORE_RECORD_EXISTS permanently. The docstring at run_service_store.py:531-532 overstates the check. Not an SC1 break (submit_request binds correctly), but WR42-01's stated consequence remains reachable."
  - test: "Rule on R2-WR42-04: manifest schema accepts what the hand check refuses"
    expected: "Add `const` to `ems_authority_pin.authority_blob` and a declared MANIFEST_HAND_STRICTER_THAN_SCHEMA set with an agreement test, or accept"
    why_human: "Reviewer's failing input: `Draft202012Validator(MANIFEST_SCHEMA)` accepts `authority_blob = '1'*40` and `run_id = 'SVC-' + 'e'*64` (not its request_digest) while `manifest_is_well_formed` refuses both. Verifier confirmed schemas/run_service_manifest.schema.json:63-68 pins authority_blob by pattern only. Going beyond the WR42-04 ruling text needs the developer."
  - test: "Decide whether to run the governed six-serial-shard full suite before closing Phase 42"
    expected: "A recorded full-suite result or a recorded decision not to run it"
    why_human: "42-VALIDATION.md:33 places 'the orchestrator's governed six-shard run before /gsd-verify-work' in the phase gate; no 42 full-suite record exists. Only the affected sweep (4 failed, 1726 passed) was run."
---

# Phase 42: Run Store & Persistent Lifecycle Verification Report

**Phase Goal:** An accepted request becomes a persisted run whose history cannot be silently rewritten: an
immutable manifest binding every input digest, an append-only hash-chained event log, an explicit
store root that refuses protected trees, and a rejected-request journal for requests refused before a
run exists. The terminal record's schema is fixed before the event-log layout is frozen, because the
last event cites its digest. The run-store location, the on-disk layout, the event vocabulary and the
module names are ruled by the developer in this phase's discussion or at a checkpoint.
**Verified:** 2026-10-19
**Status:** human_needed
**Re-verification:** No (initial verification; no prior 42-VERIFICATION.md existed)

## Goal Achievement

### Observable Truths (ROADMAP success criteria, verbatim contract)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | The manifest is written once when a request is accepted and binds the digest of every input the run reads; a named test shows a second write is refused and leaves the first byte-identical | VERIFIED | `run_service_chain.manifest_for` (`run_service_chain.py:173-201`) binds request_digest, request_record_sha256, authorization_record_sha256, profile digest, the EMS pin triple, the 21 control ids, target, commit and an injected hayes_code_commit. `run_service_store._publish_exclusive` (`:374-400`) publishes via `mkstemp` + `os.link`; `FileExistsError` -> `STORE_RECORD_EXISTS`, no rename/replace fallback. `submit_request` writes the manifest only when `evaluate_request` returns None (`:643-655`). Named test `tests/test_run_service_store_records.py::test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` PASSED (same manifest and a differing one with the same run id; bytes, `st_nlink == 1`, no temp name). `::test_the_manifest_binds_every_ruled_input`, `::test_the_request_record_digest_is_not_the_identity_digest` PASSED. Independent probe (scratchpad store): first write OK, second same and second differing both `STORE_RECORD_EXISTS`, bytes unchanged; missing field, int-typed field, wrong value, `None` and a list each raise `ValueError` before any path is created (listing `[]`). |
| 2 | A named verification function reports a removed, a reordered and an altered event in a chained log (three planted negative controls), and reports a clean log as intact | VERIFIED | `run_service_chain.verify_chain` (`:438-498`). `tests/test_run_service_chain.py::test_verify_chain_reports_each_planted_defect_with_its_own_code` PASSED with exact tuples `(('CHAIN_EVENT_MISSING', 2),)`, `(('CHAIN_EVENT_REORDERED', 2),)`, `(('CHAIN_EVENT_ALTERED', 2),)` and `()` for the clean log; plus manifest swap, fork, four illegal transitions and two malformed cases. `::test_verify_chain_binds_the_log_to_its_manifest` PASSED (CR42-02). Independent probe over a store-written 4-event log: clean `()`; removed 2 -> MISSING 2; removed 1 -> MISSING 1; reordered -> REORDERED 2; altered 2 -> ALTERED 2; altered 1 -> ALTERED 1; raw byte flip -> MALFORMED 2 + MISSING 2. Wrong types (list, None, str manifest, short pair, bare bytes) are reported as findings, never raised. Ruled limit: removing or altering the LAST event gives `()` (R42-04, "Accept now, anchor in 43", T-42-04 accept row, pinned by `::test_the_tail_limit_of_the_chain_is_pinned` PASSED, stated in the module docstring). |
| 3 | The store root is a required argument; a root inside a protected tree is refused; a named test using temporary directories proves a test run leaves no new file in the repository; an AST test fails if the store module offers a delete or overwrite of a written record | UNCERTAIN | Three of four clauses VERIFIED. (a) Required: every public function takes `store_root`/`repository_root` keyword-only (`:528-624`); probe: no kw -> `TypeError ... missing 2 required keyword-only arguments`, positional -> `TypeError`; `::test_the_roots_are_required_keyword_arguments`, `test_run_service_store_gates.py::test_the_store_discovers_no_root_from_file_cwd_or_environment` PASSED. (b) Protected trees: first-match chain `_ROOT_CHECKS` (`:79-85`); probe: evidence, generated, absent evidence/x/y, EVIDENCE casefold, docs/../evidence -> `STORE_ROOT_UNDER_PROTECTED_TREE`; .planning/x -> `STORE_ROOT_UNDER_PLANNING`; repo root -> `STORE_ROOT_IS_REPOSITORY_ROOT`; store root None/int/bytes and repository root None/int/no-.git all refuse (fail closed); nothing created under evidence/generated/.planning. `::test_store_root_refusals_on_every_spelling`, `::test_store_root_refusals_against_the_real_repository_root`, `::test_junction_relative_and_share_spellings_are_refused_against_the_real_root`, `::test_a_link_below_the_store_root_is_refused_on_every_path`, `::test_every_root_refusal_fires_before_anything_is_created` PASSED. (c) No new file: `::test_a_store_test_run_leaves_no_new_file_in_the_repository` PASSED, with negative control `::test_the_repository_listing_reports_a_planted_file` PASSED (see disclosure on `.pytest-temp`). (d) AST gate: `test_run_service_store_gates.py::test_the_store_offers_no_delete_and_no_overwrite`, `::test_the_no_delete_gate_passes_a_clean_synthetic_store` and every `::test_the_no_delete_gate_fires_on_planted_modules[...]` case PASSED; verifier re-ran `record_mutation_problems` on the real store -> `[]`, on a planted `os.remove` -> red. **But** verifier reproduced R2-WR42-02: `os.renames(p, q)` and `from os import unlink as kill; kill(p)` appended to `_CLEAN_STORE` both give `[]`. The gate covers every form the developer's R42-01 and WR42-03 rulings named; whether SC3's generic wording requires these two plain forms is an unruled developer decision (human item 1). |
| 4 | A request refused before a run exists appends one journal entry with its reason code, the entry is not a run and consumes no authorization, and the journal rejects a rewrite of a past entry | VERIFIED | `submit_request` refusal leg (`:656-678`) writes one `journal/NNNNNN-<CODE>.json`, never `runs/`; `journal_entry_for` stores reason code, stage, sha256 of the submitted value, authorization id, instant, never the body. `tests/test_run_service_store_journal.py::test_each_refusal_stage_appends_one_journal_entry_and_no_run`, `::test_a_refusal_consumes_no_authorization`, `::test_a_past_journal_entry_cannot_be_rewritten`, `::test_journal_entries_chain_from_the_genesis_constant`, `::test_verify_journal_reports_each_planted_defect`, `::test_a_journal_entry_holds_the_refusal_and_never_the_body` PASSED. Independent probe: stage-1 (unknown field), stage-2 (control set), stage-3 (consumed), authorization None and request None each journaled with the right code and stage; no `runs/`; `verify_journal == ()`; no entry contains the request body; the same authorization is then accepted (`RUN_OPENED`); a rewrite of entry 000001 via the only write primitive -> `STORE_RECORD_EXISTS`, bytes unchanged. Caller errors (consumed list/None, now None/bad/missing, Hayes commit None/short) raise before any write and are never journaled (R42-02). |

**Score:** 3/4 success criteria verified; SC3 UNCERTAIN (escalated, not failed)

**Goal clauses beyond the SCs.**
- "The terminal record's schema is fixed before the event-log layout is frozen": the developer ruled D42-14 "Fix the citation field now (Recommended)" over "Pull the terminal schema into 42" (`42-DISCUSSION-LOG.md:170-180`). Final events require `terminal_record_sha256` and others forbid it (`run_service_chain.py:229-233`; `::test_final_events_cite_the_terminal_record_and_only_they_do` PASSED); the terminal record's own schema is Phase 43's. This is a ruled reading of the clause, not a gap.
- Developer-ruled items (location, layout, vocabulary, module names, tripwire): D42-01..D42-20 in `42-DISCUSSION-LOG.md`, R42-01..06 in `42-RULINGS-RESEARCH.md`, CR42-01/02 and WR42-01..05 in `42-RULINGS-REVIEW.md` (fcb7d3961f). Tripwire stands at 56 / 21 names / 35 (`tests/test_demo1a_profile_boundaries.py:1135-1143`); all 23 tests in that file PASSED.

### Plan must-haves (merged)

All PLAN frontmatter truths of 42-01, 42-02 and 42-03 are backed by a named test that PASSED in the -rA output (all 82 test functions in the six phase files plus `test_run_service_pins.py` 6/6 and `test_demo1a_profile_boundaries.py` 23/23; none missing, none non-PASSED). Spot-checked in source: closure/first-party gates, single `os.unlink` inside `_remove_temporary` (`:366-371`), D42-17 write order, R42-03 authorization id, 20-code journal set (`run_service_chain.py:91-100`). The 42-02 and 42-03 "link counts equal" acceptance criteria were NOT met (see Disclosures); they were recorded-evidence criteria, not truths, and the enforcing check for T-42-20 (`::test_the_link_teardown_removes_every_registered_link_and_only_the_link`) PASSED.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/run_service_chain.py` | pure builders, digests, verify_chain, verify_journal, current_state | VERIFIED | 560 lines; added at 069d195d72; imported by the store and six test files |
| `src/hayes_verify/run_service_store.py` | root refusal, exclusive publish, submit/append/read | VERIFIED | 678 lines; added at 7ea422521b; fixes CR42-01/02, WR42-01..05 |
| `schemas/run_service_manifest.schema.json` | closed manifest contract | VERIFIED (warning) | closed, control set and ems_commit `const`; authority_blob pattern-only (R2-WR42-04) |
| `schemas/run_service_event.schema.json` | closed event contract, oneOf of three variants | VERIFIED | agreement test PASSED |
| `schemas/run_service_journal_entry.schema.json` | closed journal contract | VERIFIED | stage tied to reason code (WR42-04); agreement test PASSED |
| `tests/test_run_service_chain.py`, `tests/test_run_service_chain_gates.py` | SC2, schemas, purity gates | VERIFIED | 14 + 7 tests PASSED |
| `tests/test_run_service_store.py`, `tests/test_run_service_store_gates.py` | root refusals, no-new-file, AST gate | VERIFIED | 17 + 11 tests PASSED (parametrised cases included) |
| `tests/test_run_service_store_records.py`, `tests/test_run_service_store_journal.py` | SC1, appends, SC4 | VERIFIED | 17 + 16 tests PASSED |

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `run_service_chain` | `run_service_request` | `request_contract.canonical_text`, identity, digests, refusal-code tuples | WIRED | `run_service_chain.py:141, 178-200, 91-100` |
| `run_service_chain` | `run_service_lifecycle` | `lifecycle.is_legal`, `derive_state`, STATES | WIRED | `:52, 496, 560` |
| `run_service_store` | `run_service_chain` | manifest_for, event_for, journal_entry_for, record_bytes, verify_chain, verify_journal | WIRED | `:480, 509, 577, 645, 663` |
| `run_service_store` | `run_service_request` | `evaluate_request` decides before any run directory exists | WIRED | `:643` |
| `test_run_service_store_gates.py` | `run_service_store.py` | `record_mutation_problems` | WIRED | verifier re-ran it: real store `[]` |
| journal / event tests | schemas | `Draft202012Validator` over the builders' planted cases | WIRED | agreement tests PASSED |

### Data-Flow Trace (Level 4)

Not a rendering phase. Bytes traced end to end instead: `submit_request` -> `manifest_for` -> `record_bytes` -> `os.link` -> `read_run` -> `verify_chain` returns `()` on the store's own bytes and `current_state` reads `CONSUMED` after one append (probe).

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| SC1-SC4 paths incl. missing-field and wrong-type probes | `./.venv/Scripts/python.exe -B <scratchpad>/v42-probe.py <scratchpad>` (stores under the scratchpad; modules confirmed loaded from `C:\temp\standars\hayes-verify\src\hayes_verify\`) | as in the truths table | PASS |
| AST gate residual (R2-WR42-02) | same script, planted `os.renames` and `from os import unlink as kill` | `[]` for both; `os.remove` red | reproduces the warning |
| Every phase test PASSED | `<scratchpad>/v42-passcheck.py` over `orch-phase-gate.txt` | 0 missing, 0 non-PASSED across 8 files | PASS |
| Phase surface | `git diff --name-status 1ee5716727 HEAD -- src schemas contracts tests` and `--stat ... pyproject.toml .gitignore conftest.py` | only the 5 new src/schema files, 6 new test files, shards/estimates and the tripwire file; config files unchanged | PASS |
| Working tree untouched by probes | `git status --porcelain \| wc -l` before and after | 268 / 268 | PASS |

Pytest was not run by this verifier. Test outcomes come from the orchestrator's -rA run at HEAD 9335ec9598: `4 failed, 1726 passed in 5567.46s`; the four failures are the `EXPECTED_FAILED_IDS` (2 `test_demo0_summary.py` live-EMS-HEAD provenance, 2 `test_demo0_terminal_determinism.py` timeouts); check script UNEXPECTED [], ERRORS [].

### Probe Execution

Not applicable: the phase declares no `probe-*.sh`.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| LIFE-02 | 42-01, 42-03 | Immutable manifest written once on acceptance, binds every input digest; second write refused | SATISFIED | Truth 1 (R2-WR42-03 residual open for ruling) |
| LIFE-03 | 42-01, 42-03 | Append-only hash-chained log; verifier reports removed, reordered, altered | SATISFIED | Truth 2; tail limit ruled R42-04 |
| LIFE-04 | 42-02 | Explicit root, protected trees refused, tests use temporary dirs, named no-file test | SATISFIED | Truth 3 clauses (a)-(c); LIFE-04 does not include the AST clause, so the SC3 uncertainty does not touch it |
| LIFE-05 | 42-01, 42-03 | Rejected-request journal with reason code; never a run; consumes no authorization | SATISFIED | Truth 4 |

All four IDs in the plans match exactly the four REQUIREMENTS.md maps to Phase 42 (`REQUIREMENTS.md:178-181`). No orphaned requirement. No REQUIREMENTS.md, ROADMAP.md or STATE.md box was touched by this verifier.

### CLAUDE.md threat-model rule audit

Parsed the LAST `<threat_model>` block of each plan (memory: plans embed the tag elsewhere), names resolved against the test files, not the block. **58 rows (18 + 20 + 20), 49 `mitigate`, 9 `accept`, 0 other.** Every `accept` row carries a rationale (T-42-04 and T-42-41 cite R42-04; T-42-43 cites R42-06; T-42-07 cites Phase 44 ownership; T-42-05; three T-42-SC). Every `mitigate` row names at least one test; every named test has a `def` in its file and PASSED in the -rA output, with one wording defect:

- **T-42-12 (42-03):** the `::test_the_journal_builder_agrees_with_its_schema` continuation follows a `tests/test_run_service_chain.py::...` reference, so it reads as a chain-file test that does not exist. The test exists at `tests/test_run_service_store_journal.py:320` and PASSED; the row's other two checks also exist and PASSED. Info only: the named check exists, but the row text points at the wrong file.

Command-based rows (T-42-18 numstat and name-status, T-42-25 `git diff --quiet`) were checked through the phase-surface diff above. No unaccepted threat row lacks an enforcing check. R2-WR42-01 (link race) has no row, neither mitigate nor accept: that is human item 2.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| phase src/schemas/tests | - | TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER | none found | - |
| `tests/test_run_service_store_gates.py` | 64-78, 188-247 | gate misses `os.renames`, ImportFrom alias, non-literal getattr, `__dict__`, table dispatch (R2-WR42-02) | Warning (unruled) | bears on SC3, see human item 1 |
| `src/hayes_verify/run_service_store.py` | 374-398, 544-550, 587-588, 676-677 | check-then-use link check (R2-WR42-01) | Warning (unruled) | records can land in `evidence/` under a concurrent swap |
| `src/hayes_verify/run_service_store.py` | 528-551 | docstring overstates the check; run-id squat (R2-WR42-03) | Warning (unruled) | permanent denial for one request |
| `schemas/run_service_manifest.schema.json` | 63-68 | authority_blob pattern-only; no declared hand-stricter set (R2-WR42-04) | Warning (unruled) | schema-only consumer may accept an impossible manifest |
| `tests/test_run_service_store_gates.py` | 199-217 | bound-namespace and vars/locals legs have no planted control (R2-IN42-01) | Info | deleting either leg leaves tests green |
| `src/hayes_verify/run_service_store.py` | 442-449 | directory at `manifest.json` reads RUN_ABSENT, writes RECORD_EXISTS (R2-IN42-02) | Info | fails closed |

Round-1 CR42-01/02 and WR42-01..05 are closed per `42-REVIEW-2.md`, and each was fixed under a developer ruling (`42-RULINGS-REVIEW.md`). The verifier re-checked CR42-02 (`verify_chain(None, ())` -> MISMATCH, through `::test_verify_chain_binds_the_log_to_its_manifest` PASSED) and WR42-02 (repository root with no .git refuses, probe).

### Disclosures

- **Link-count acceptance criteria not met (42-02 Task 3, 42-03 Task 3).** Both plans required the `.pytest-temp` link count after a run to equal the count before. Neither did: 15 -> 68 (42-02 SUMMARY), 47 -> 192 (42-03 SUMMARY), and 96 -> 203 at the orchestrator's final gate. Verifier recount: 203 links in total; 197 are pytest's own `*current` symlinks, which pytest recreates every session. The other 6 come from two pre-Phase-42 files: `test_out_dir_confinement_refus0\case27\link` (from `tests/test_demo3_fixture_run_seal.py`) and five under `test_the_real_evidence_check_r2\` (from `tests/test_aa4_run_record_sink.py`), including `dangling_root`, whose target currently exists. None is under a `test_run_service_*` directory. The criterion was a plan-design defect: an equality pytest itself breaks. T-42-20's enforcing test PASSED.
- **"No new file in the repository" excludes `.pytest-temp`.** `pyproject.toml:28` sets `--basetemp=.pytest-temp`, which is gitignored (`.gitignore:9`), so `tmp_path` stores physically live inside the working directory. `_repository_listing` prunes `.git`, `.venv`, `.pytest-temp`, `.pytest_cache` and `__pycache__`. This follows the project convention, and the negative control proves that a planted visible file is reported. It does mean "repository" here means the non-ignored tree.
- **Full governed suite not run** for Phase 42 (human item 5).
- **What this verifier ran.** The behaviour probe, the PASSED-line check, the threat audit and the link recount. All of them are read-only against the repository, and all scratch output went under the session scratchpad: `v42-probe.py`, `v42-passcheck.py`, `v42-threat-audit.py`, `v42-links.py`. One venv Python process (not this verifier's) was running when the link recount started.
- **Working tree.** About 268 porcelain entries of unrelated Wave 2D and pending work. Nothing is pending on the Phase 42 surface (`git status --porcelain` over the phase paths is empty at 9335ec9598).

### Human Verification Required

#### 1. R2-WR42-02: AST gate completeness (decides SC3)

**Test:** Read `42-REVIEW-2.md` R2-WR42-02 and choose to fix or accept.
**Expected:** A recorded ruling. Fix means a test-only additive gap plan, with SC3 FAILED until it lands. Accept means SC3 is VERIFIED under the ruling.
**Why human:** Reproduced failing inputs: `_CLEAN_STORE` plus `os.renames(path, other)`, and `_CLEAN_STORE` plus `from os import unlink as kill` / `kill(path)`, both give `record_mutation_problems == []`. The reviewer lists six more forms: `getattr` with a variable name, an aliased `getattr`, `os.__dict__['unlink']`, `''.join`, an f-string, and a `globals()` table dispatch in the shape of `_first_refusal`.

#### 2. R2-WR42-01: link race between the check and the publish

**Test:** Choose a fix or an `accept` threat row.
**Expected:** A recorded ruling. Under CLAUDE.md the threat must have a named check or an accept row.
**Why human:** Reviewer's failing input: `mkstemp` is wrapped to swap `events` for a junction to `<fake repo>/evidence/swapped`, then `append_event(CONSUMED)` is called. Result: `('OK', '0004-CONSUMED.json')`, with the file inside `evidence/swapped`.

#### 3. R2-WR42-03: run-id squat through the public `write_manifest`

**Test:** Choose among a docstring correction plus accept, `_write_manifest`, or a signature that builds through `manifest_for`.
**Expected:** A recorded ruling.
**Why human:** Reviewer's failing input: a manifest with `commit_sha = '0'*40` and a foreign target, written first. Every later `submit_request(VALID_REQUEST)` then raises `STORE_RECORD_EXISTS`.

#### 4. R2-WR42-04: manifest schema and hand check disagree

**Test:** Choose whether to add `const` to `authority_blob` and a declared hand-stricter set.
**Expected:** A recorded ruling.
**Why human:** The schema accepts `authority_blob = '1'*40` and `run_id = 'SVC-' + 'e'*64`, both of which the hand check refuses. This goes beyond the literal text of the WR42-04 ruling.

#### 5. Governed full suite

**Test:** Decide whether to run the six-shard suite (`42-VALIDATION.md:33`).
**Expected:** A recorded result, or a recorded decision not to run it.
**Why human:** This is the developer's decision. It has not been run.

### Gaps Summary

SC1, SC2 and SC4 are fully met: each is backed by code, by a named test that passed in the orchestrator's final -rA run, and by an independent probe that included missing-field and wrong-type inputs. All four requirement IDs are accounted for, with no orphans. Every `mitigate` threat row names a check that exists and passed. One row (T-42-12) names it under the wrong file.

SC3 has four clauses. The first three are met: the root arguments are required, protected trees are refused (fail-closed on every non-path and absent-repository input), and the no-new-file test exists with its negative control. The fourth clause, the AST gate, holds for every form the developer ruled, but the verifier reproduced two plain-statement evasions from the unruled round-2 review. That clause is escalated, not failed. The developer's disposition of R2-WR42-02 decides it.

The other three round-2 warnings, and the full-suite decision, are also developer items. None of them defeats SC1, SC2 or SC4. The link-count acceptance criteria of 42-02 and 42-03 were not met. That is disclosed as a plan-design defect: the enforcing teardown test passed, and none of the extra links is Phase 42's.

---

_Verified: 2026-10-19T07:06:40Z_
_Verifier: Claude (gsd-verifier)_
