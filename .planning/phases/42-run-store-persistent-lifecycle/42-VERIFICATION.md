---
phase: 42-run-store-persistent-lifecycle
verified: 2026-10-20T00:24:14Z
status: passed
score: 4/4 roadmap success criteria verified (SC3 (d) gap closed by 42-08/42-09 and accepted residuals per ruling; see Gap resolved)
overrides_applied: 0
re_verification:
  previous_status: human_needed
  previous_score: 3/4 (SC3 UNCERTAIN pending R2-WR42-02)
  previous_report: "git show 84c050d22f:.planning/phases/42-run-store-persistent-lifecycle/42-VERIFICATION.md"
  gaps_closed:
    - "Human item 1 (R2-WR42-02): ruled Q1 'Fix now, test-only'; applied in 42-04 and extended by rulings R3 Q1-Q4, R4 Q1-Q2 and R5 Q1 (42-05..42-07). Verifier planted 51 ruled forms on two bases; every one is red under record_mutation_problems, and all 63 committed MUTATION_PLANTS give their expected problem"
    - "Human item 2 (R2-WR42-01): ruled Q2 'Accept, like T-42-07'; T-42-44 accept row (42-04) and the two docstrings at run_service_store.py:355-360 and :577-582"
    - "Human item 3 (R2-WR42-03): ruled Q3 'Make write_manifest private'; `_write_manifest` at run_service_store.py:533, no public write_manifest; R3 Q3 reach test with three plants PASSED"
    - "Human item 4 (R2-WR42-04): ruled Q4 'Pin blob; declare run_id code-only'; schema const at run_service_manifest.schema.json:64; the run_id case is a declared hand-stricter test that PASSED"
    - "Human item 5 (full suite): ruled Q5 'Run it after the fixes'; 42-FULL-SUITE.md at 6aba3568b4: 7508 passed, 13 failed (exactly EXPECTED_FAILED_IDS), 1 known skip, union check PROBLEMS 0. Only docs changed between 6aba3568b4 and HEAD dd92fdd7d8"
  gaps_remaining:
    - "SC3 clause (d): a new residual class outside every ruling and outside T-42-52 (see gaps)"
  regressions: []
gaps:
  - truth: "SC3 (d): an AST test fails if the store module offers a delete or overwrite of a written record"
    status: closed
    reason: "Stdlib modules re-exported through the store's own allowed imports, other than os, reach delete and overwrite functions that neither record_mutation_problems nor closure_problems sees. The verifier appended each form to the real store's text, and each gave record [] and closure []: tempfile._shutil.copyfile(other, path), tempfile._shutil.move(other, path), `from tempfile import _shutil as s; s.copy2(other, path)`, getattr(tempfile, '_shutil').move(other, path), tempfile.TemporaryDirectory._rmtree(path), pathlib.io.FileIO(path, 'w') and tempfile._io.FileIO(path, 'w'). In a scratch directory, copyfile replaced a record's bytes, _rmtree removed a run directory, and FileIO 'w' truncated a record to b''. No ruling names this class: R4 Q1 (b) and R5 Q1 name only `os`/`_os`. T-42-52 does not list it either; its accept is limited to the deliberate-obfuscation forms it enumerates. 42-REVIEW-5.md 'Noted, not filed' calls `tempfile._shutil` 'a plain overwrite route that neither gate sees'. The R5 question did not put it to the developer, and R5-IN items carry no ruling. `_rmtree` and the `io` FileIO routes appear in no review."
    artifacts:
      - path: "tests/test_run_service_store_gates.py"
        issue: "os_reexport_problems (:568-582) and os_lookup_key_problems (:667-689) cover only the names `os`/`_os`. BANNED_CALLS (:80-95) matches exact names, so it has no copyfile, move, copy, copy2 or `_rmtree`. No rule sees FileIO. No MUTATION_PLANTS entry covers this class"
    missing:
      - "A developer disposition of this class, which the verifier may not supply. Either (1) close it test-only, the same shape as R4 Q1 (b): for example, fail an attribute, from-import or literal lookup key naming shutil/_shutil/io/_io, and fail `_rmtree` and FileIO, with a plant and a disarm leg for each; or (2) record an `accept` threat row with a rationale, under CLAUDE.md"
      - "If closed: re-run the phase files, and decide whether the governed full suite is re-run. The rulings need not reopen it: the change would be test-only"
---

# Phase 42: Run Store & Persistent Lifecycle Verification Report

**Phase Goal:** An accepted request becomes a persisted run whose history cannot be silently rewritten: an
immutable manifest binding every input digest, an append-only hash-chained event log, an explicit
store root that refuses protected trees, and a rejected-request journal for requests refused before a
run exists. The terminal record's schema is fixed before the event-log layout is frozen, because the
last event cites its digest. The run-store location, the on-disk layout, the event vocabulary and the
module names are ruled by the developer in this phase's discussion or at a checkpoint.
**Verified:** 2026-10-20T00:24:14Z (HEAD dd92fdd7d8)
**Status:** passed (was gaps_found; gap closed 2026-10-19, see Gap resolved at the end)
**Re-verification:** Yes. The previous report was at 84c050d22f: human_needed, 3/4, SC3 UNCERTAIN. All
five of its human items have been ruled and applied. One new residual class keeps SC3 open, and it
needs a developer disposition.

## Goal Achievement

### Observable Truths (ROADMAP success criteria, verbatim contract)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | The manifest is written once when a request is accepted and binds the digest of every input the run reads; a named test shows a second write is refused and leaves the first byte-identical | VERIFIED (regression) | Store logic is unchanged since the initial report, apart from the R2-WR42-03 rename and docstrings: `git diff 9335ec9598 HEAD -- src` is the rename plus two docstrings. `manifest_for` is at `run_service_chain.py:173`. `_publish_exclusive` (`run_service_store.py:379`) publishes via `mkstemp` + `os.link`, and `FileExistsError` maps to `STORE_RECORD_EXISTS`. `submit_request` (`:633`) is now the only public route to `_write_manifest` (`:533`). Named test `test_run_service_store_records.py::test_a_second_manifest_write_is_refused_and_the_first_is_unchanged` PASSED at HEAD (verifier's run). New since the initial report, and PASSED: `::test_write_manifest_refuses_a_manifest_the_builder_could_not_emit`, `test_run_service_store.py::test_write_manifest_is_not_public`, `::test_only_submit_request_reaches_the_manifest_writer`, and `::test_the_public_reach_check_fires_on_planted_modules` ×3 (alias, lambda, private relay; R3 Q3). *Carried forward, not re-run:* the initial verifier's independent store probe. In it, a second same or differing write gave `STORE_RECORD_EXISTS` with bytes unchanged, and missing-field, int, wrong-value, `None` and list inputs raised `ValueError` before any path was created. |
| 2 | A named verification function reports a removed, a reordered and an altered event in a chained log (three planted negative controls), and reports a clean log as intact | VERIFIED (regression) | `run_service_chain.py` is unchanged since 9335ec9598. `verify_chain` is at `:438`. `test_run_service_chain.py::test_verify_chain_reports_each_planted_defect_with_its_own_code` PASSED at HEAD, with exact tuples MISSING 2 / REORDERED 2 / ALTERED 2 and `()` for the clean log. `::test_verify_chain_binds_the_log_to_its_manifest` and `::test_the_tail_limit_of_the_chain_is_pinned` also PASSED. Ruled limit: removing or altering the LAST event gives `()` (R42-04, "Accept now, anchor in 43", T-42-04 accept). *Carried forward, not re-run:* the initial verifier's 4-event store-log probe (clean `()`; removed, reordered, altered and byte-flipped cases each reported; wrong types reported, never raised). |
| 3 | The store root is a required argument; a root inside a protected tree is refused; a named test using temporary directories proves a test run leaves no new file in the repository; an AST test fails if the store module offers a delete or overwrite of a written record | FAILED (clause d) | (a)-(c) VERIFIED (regression): `::test_the_roots_are_required_keyword_arguments`, `::test_store_root_refusals_on_every_spelling`, `::test_a_store_test_run_leaves_no_new_file_in_the_repository` and its negative control `::test_the_repository_listing_reports_a_planted_file` all PASSED at HEAD. The initial verifier's root-refusal probe is carried forward, not re-run. (d) **Every ruled form is closed.** The verifier planted 51 forms in memory, covering every form named by R2 Q1, R3 Q1-Q4, R4 Q1-Q2 and R5 Q1, independently of the committed plants. Each was appended to both the real store and `_CLEAN_STORE`, and every one is non-empty under `record_mutation_problems` (`RULED MISSES: []`). All 43 ruling-named plant ids are present in `MUTATION_PLANTS` (63 entries), all 63 give their expected problem, the real store gives `[]` and the clean synthetic store gives `[]`. **But** a residual class is neither ruled closed nor accepted. Non-os stdlib modules reached through the store's own imports (`tempfile._shutil.copyfile/move/copy2`, `tempfile.TemporaryDirectory._rmtree`, `pathlib.io.FileIO(p,'w')`, `tempfile._io.FileIO(p,'w')`) give record `[]` and closure `[]`, and each really mutates a file (scratch demo). See the Gaps Summary. |
| 4 | A request refused before a run exists appends one journal entry with its reason code, the entry is not a run and consumes no authorization, and the journal rejects a rewrite of a past entry | VERIFIED (regression) | Journal code is unchanged since the initial report. `test_run_service_store_journal.py` 17/17 PASSED at HEAD, including `::test_each_refusal_stage_appends_one_journal_entry_and_no_run`, `::test_a_refusal_consumes_no_authorization` and `::test_a_past_journal_entry_cannot_be_rewritten`. *Carried forward, not re-run:* the initial verifier's journal probe (stage-1/2/3, authorization None and request None each journaled; no `runs/`; `verify_journal == ()`; no body stored; the same authorization then accepted; rewrite of 000001 gives `STORE_RECORD_EXISTS`, bytes unchanged). Caller errors raise before any write and are never journaled (R42-02). |

**Score:** 3/4 success criteria verified. SC3 FAILED on clause (d) only.

**Goal clauses beyond the SCs** (carried forward; the files they cite are unchanged since the initial report).
- "The terminal record's schema is fixed before the event-log layout is frozen": the developer ruled D42-14 "Fix the citation field now (Recommended)" over "Pull the terminal schema into 42" (`42-DISCUSSION-LOG.md:170-180`). Final events require `terminal_record_sha256`, and other events forbid it (`run_service_chain.py:229-233`; `::test_final_events_cite_the_terminal_record_and_only_they_do` PASSED at HEAD). The terminal record's own schema belongs to Phase 43. This is a ruled reading of the clause, not a gap.
- Developer-ruled items (location, layout, vocabulary, module names, tripwire):
  - D42-01..D42-20 in `42-DISCUSSION-LOG.md`;
  - R42-01..06 in `42-RULINGS-RESEARCH.md`;
  - CR42-01/02 and WR42-01..05 in `42-RULINGS-REVIEW.md` (fcb7d3961f);
  - R2-WR42-01..04 and Q5 (f743bd1fe5);
  - R3 Q1-Q4, R4 Q1-Q2 and R5 Q1 in `42-RULINGS-REVIEW-3/4/5.md`.

  The tripwire stands at 56 / 21 names / 35 (`tests/test_demo1a_profile_boundaries.py:1139-1143`), and all 23 tests in that file PASSED at HEAD.

### SC3 ruled-scope check (obligation 1)

Script: `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b4fefe68-3295-4cb0-9cc3-63e0160e61e8\scratchpad\verifier\v42r_probe.py`.
- It imports the committed gates module and asserts that it, and `hayes_verify`, resolve inside this repository (T-1-28).
- It writes plants only under the scratchpad.
- Each form is judged by `record_mutation_problems` and by `closure_problems(..., STORE_TOPS)`.

| Ruling (verbatim scope) | Forms planted by the verifier | record_mutation_problems | Committed plants present |
|---|---|---|---|
| R2 Q1 "imported or renamed os functions and the os.renames form" | `from os import unlink as kill`, `os.renames`, `from os import remove` | all red | `from_os_import_unlink_as_kill`, `os_renames` |
| R3 Q1 "Allowlist os attributes": renaming, map, `__call__`, system, popen, spawn, `from os import *`, banned name as attribute called or not | `k = os.remove`, `w = Path.write_text`, `map(os.remove)`, `map(os.unlink)`, `os.remove.__call__`, `os.system`, `os.popen`, `os.spawnv`, `os.startfile`, `os.execv`, star import, uncalled `Path(p).replace`, `import os as o`, `m = os` | all red | 10 R3 Q1 plants plus `os_open_write_flags` |
| R3 Q2 "Literal lookups only": computed name, `''.join`, f-string, getattr rebound, `__dict__`, globals loop | variable key, join, f-string, `look = getattr`, `os.__dict__[...]`, local-list globals loop, literal `getattr(...,'unlink')`, literal `globals()['_remove_temporary']` | all red | 9 R3 Q2 plants |
| R3 Q4 "Exact names" (`_root_unlinked` must pass) | module-level dispatch tuple naming `rename`; the real store (with `_root_unlinked` in `_ROOT_CHECKS`) | red; real store `[]` | `module_checks_tuple_naming_remove_temporary` |
| R4 Q1 "Close plain forms": `from os import` only the 7 names; any attribute named `os`/`_os`; namespaces only as `globals()[...]` (no .get/.copy/.update) | `from os import system as s`, `from os import popen`, `tempfile._os.system`, `pathlib.os.remove`, `os.path.os`, `from tempfile import _os`, `.get`, `.copy`, `.update`, `.values` | all red | 14 R4 plants |
| R4 Q2 "One direct binding OK"; fail re-alias, bound twice, any method, other use | `h = g`, bound twice, `n.get`, `dict(globals())`, `return globals()` | all red | `namespace_name_re_aliased`, `namespace_bound_twice`, `namespace_annotated_binding` |
| R5 Q1 "Close them": literal `getattr`/namespace key `os`/`_os`; `import os.path` binds `os` | `getattr(tempfile,'_os')`, `getattr(os.path,'os')`, `globals()['os']`, `globals()['_'+'os']`, `n['os']`, `vars()['os']`, and with `import os.path`: `os.system`, `x = os`, `os.remove` | all red | 6 R5 plants plus 2 R5-WR42-03 rule (c) plants |

Result:
- 51 forms × 2 bases: `RULED MISSES: []`.
- `missing expected plants: []`, and `committed plants not producing expected: []` over all 63.
- The disarm legs `test_the_mutating_import_rule_is_load_bearing`, `test_the_os_allowlist_rule_is_load_bearing`, `test_the_literal_lookup_rule_is_load_bearing`, `test_the_round_four_rules_are_load_bearing` and `test_the_round_five_rules_are_load_bearing` all PASSED at HEAD.

**Accepted residuals: not gaps.** T-42-44 covers the link race. T-42-52 covers runtime rebinding of dispatch tuples, match/default shadowing, module `__getattr__`, block-bound public aliases, starred `getattr`, and a renamed `open`/`Path.open`. Under T-42-52, 42-REVIEW-5 also files nested subscripts and `globals()['_ROOT_CHECKS'] = ()`.

**Residuals outside the ruled classes and outside every accept row: the gap.** Each form below was appended to the real store and judged by both gates.

| Form | record | closure | Demonstrated effect (scratch dir) |
|---|---|---|---|
| `tempfile._shutil.copyfile(other, path)` | `[]` | `[]` | record bytes became `b'FORGED'` |
| `tempfile._shutil.move(other, path)` | `[]` | `[]` | (overwrite by shutil.move semantics) |
| `from tempfile import _shutil as s; s.copy2(other, path)` | `[]` | `[]` | - |
| `getattr(tempfile, '_shutil').move(other, path)` | `[]` | `[]` | - |
| `tempfile.TemporaryDirectory._rmtree(path)` | `[]` | `[]` | run directory removed |
| `pathlib.io.FileIO(path, 'w')` | `[]` | `[]` | record truncated to `b''` |
| `tempfile._io.FileIO(path, 'w')` | `[]` | `[]` | - |

For contrast, `tempfile._io.open(path,'w')`, `json.codecs.open(path,'w')` and a variable-mode `Path(path).open(m)` are each caught, by `write-mode open` and/or the closure gate's forbidden `open` call.

Whether this class is "plain" (like `tempfile._os`, which R4 Q1 (b) closed) or "deliberate obfuscation" (like T-42-52) is the developer's call. The verifier records only that no ruling or accept row covers it.

### Plan must-haves (merged)

**42-01..42-03.** Carried forward from the initial report. Every PLAN frontmatter truth is backed by a named test, and those tests all PASSED again at HEAD. The 42-02 and 42-03 "link counts equal" acceptance criteria were NOT met (see Disclosures). They were recorded-evidence criteria, not truths. The enforcing check for T-42-20, `::test_the_link_teardown_removes_every_registered_link_and_only_the_link`, PASSED.

**42-04..42-07** (gap plans). Each must-have maps to a committed change and a named test that PASSED at HEAD:
- 42-04 (R2 Q1-Q4): rename to `_write_manifest`, TOCTOU docstrings, schema `const`, hand-stricter run_id test, two plants.
- 42-05 (R3 Q1-Q4): os allowlist, literal lookups with exact names, public-reach test with three plants.
- 42-06 (R4 Q1-Q2): rules (a)(b)(c), 14 plants, the T-42-52 docstring paragraph at `test_run_service_store_gates.py:21-25`.
- 42-07 (R5 Q1): lookup-key and dotted-import rules, 6 plants plus 2 rule (c) plants, and the R5 disarm leg.

The diff from 9335ec9598 to HEAD on src/schemas/tests touches exactly the 6 files these plans name. `pyproject.toml`, `.gitignore` and `conftest.py` are unchanged.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/run_service_chain.py` | pure builders, digests, verify_chain, verify_journal, current_state | VERIFIED | 560 lines, unchanged since 9335ec9598 |
| `src/hayes_verify/run_service_store.py` | root refusal, exclusive publish, submit/append/read | VERIFIED | 696 lines; `_write_manifest` private (R2 Q3); TOCTOU accept stated in docstrings (R2 Q2) |
| `schemas/run_service_manifest.schema.json` | closed manifest contract | VERIFIED | `authority_blob` now `const` (R2 Q4), closing the earlier warning |
| `schemas/run_service_event.schema.json` | closed event contract, oneOf of three variants | VERIFIED | unchanged; agreement test PASSED |
| `schemas/run_service_journal_entry.schema.json` | closed journal contract | VERIFIED | unchanged; agreement test PASSED |
| `tests/test_run_service_chain.py`, `tests/test_run_service_chain_gates.py` | SC2, schemas, purity gates | VERIFIED | 18 + 7 PASSED |
| `tests/test_run_service_store.py`, `tests/test_run_service_store_gates.py` | root refusals, no-new-file, AST gate | VERIFIED with a gap in coverage | 33 + 78 PASSED (63 plants); clause (d) coverage gap above |
| `tests/test_run_service_store_records.py`, `tests/test_run_service_store_journal.py` | SC1, appends, SC4 | VERIFIED | 19 + 17 PASSED |

### Key Link Verification

The links below are carried forward from the initial report. Their source modules are unchanged, apart from the store's rename of `write_manifest` (`:664` now calls `_write_manifest`).

| From | To | Via | Status | Details |
|------|----|-----|--------|---------|
| `run_service_chain` | `run_service_request` | `request_contract.canonical_text`, identity, digests, refusal-code tuples | WIRED | unchanged |
| `run_service_chain` | `run_service_lifecycle` | `lifecycle.is_legal`, `derive_state`, STATES | WIRED | unchanged |
| `run_service_store` | `run_service_chain` | manifest_for, event_for, journal_entry_for, record_bytes, verify_chain, verify_journal | WIRED | the store tests PASSED at HEAD |
| `run_service_store` | `run_service_request` | `evaluate_request` decides before any run directory exists | WIRED | `submit_request` at `:633`; `evaluate_request` precedes `_write_manifest` (`:661-664`) |
| `submit_request` | `_write_manifest` | the only public route | WIRED | `public_names_reaching(...) == {"submit_request"}` (test PASSED) |
| `test_run_service_store_gates.py` | `run_service_store.py` | `record_mutation_problems` | WIRED | verifier re-ran it: real store `[]` |
| journal / event / manifest tests | schemas | `Draft202012Validator` agreement tests | WIRED | PASSED, including `test_the_manifest_schema_pins_the_authority_blob` |

### Data-Flow Trace (Level 4)

Not a rendering phase. Carried forward, not re-run: `submit_request` -> `manifest_for` -> `record_bytes` -> `os.link` -> `read_run` -> `verify_chain` returns `()` on the store's own bytes, and `current_state` reads `CONSUMED` after one append (initial verifier's probe). The byte path is unchanged since then.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase test files at HEAD, batch 1 | `./.venv/Scripts/python.exe -m pytest tests/test_run_service_store.py tests/test_run_service_store_gates.py tests/test_run_service_store_journal.py tests/test_run_service_store_records.py tests/test_run_service_chain.py tests/test_run_service_chain_gates.py -q -rA -p no:cacheprovider` | `172 passed in 11.96s`, EXIT=0 | PASS |
| Phase test files at HEAD, batch 2 | the same, over `test_run_service_{authorization,gates,lifecycle,pins,request,request_gates}.py` and `tests/test_demo1a_profile_boundaries.py` | `127 passed in 8.04s`, EXIT=0 | PASS |
| Every named threat-row and SC test PASSED | grep over both -rA outputs (exit code read directly, not piped) | 299 PASSED, 0 FAILED/ERROR/SKIPPED; all 24 named tests present | PASS |
| Ruled-form coverage (obligation 1) | `v42r_probe.py` | RULED MISSES `[]`, missing plants `[]`, bad plants `[]` | PASS |
| Residual class | `v42r_probe.py`, `v42r_probe2.py`, `v42r_residual_demo.py` | 7 forms `[]`/`[]`; three real mutations demonstrated in scratch | FAIL (gap) |
| One-hop re-export enumeration of STORE_TOPS | `v42r_enum.py` (with `-I`) | `tempfile` re-exports `_shutil`, `_io`; `pathlib` re-exports `io`; `TemporaryDirectory._rmtree` exists | informs the gap |
| Working tree untouched | `git status --porcelain \| wc -l` before and after | 268 / 268; nothing on the phase surface | PASS |

The verifier did not re-run the full suite or any multi-shard sweep, by instruction. The governed result is cited from `42-FULL-SUITE.md`: frozen commit 6aba3568b4, 7508 passed, 13 failed (exactly the thirteen `EXPECTED_FAILED_IDS`), 1 known Phase 39 skip, collection and union checks PROBLEMS 0, `git diff --quiet -- src` exit 0 after shard 6. Between 6aba3568b4 and HEAD, `git diff --numstat` shows only REQUIREMENTS.md, 42-FULL-SUITE.md and 42-HUMAN-UAT.md, so that record applies to the code at HEAD. The initial report's affected sweep is superseded, and is kept here for history (carried forward, not re-run). It was the orchestrator's -rA run at HEAD 9335ec9598: `4 failed, 1726 passed in 5567.46s`. The four failures were the `EXPECTED_FAILED_IDS`: 2 `test_demo0_summary.py` live-EMS-HEAD provenance and 2 `test_demo0_terminal_determinism.py` timeouts. The check script read UNEXPECTED [], ERRORS [].

### Probe Execution

Not applicable: the phase declares no `probe-*.sh`.

### Requirements Coverage

| Requirement | Source Plan | Description | Status | Evidence |
|-------------|-------------|-------------|--------|----------|
| LIFE-02 | 42-01, 42-03, 42-04 | Immutable manifest written once on acceptance, binds every input digest; second write refused | SATISFIED. The hand tick in dd92fdd7d8 is confirmed | Truth 1; R2-WR42-03 closed by `_write_manifest` |
| LIFE-03 | 42-01, 42-03 | Append-only hash-chained log; verifier reports removed, reordered, altered | SATISFIED. Tick confirmed | Truth 2; tail limit ruled R42-04 |
| LIFE-04 | 42-02 | Explicit root, protected trees refused, tests use temporary dirs, named no-file test | SATISFIED. Tick confirmed | Truth 3 clauses (a)-(c). LIFE-04's text has no AST clause, so the SC3 (d) gap does not contradict this tick |
| LIFE-05 | 42-01, 42-03 | Rejected-request journal with reason code; never a run; consumes no authorization | SATISFIED. Tick confirmed | Truth 4 |

All four IDs match exactly the four that REQUIREMENTS.md maps to Phase 42 (`REQUIREMENTS.md:178-181`), with no orphans. The SC3 (d) gap is a roadmap-contract gap, not a requirement gap. Phase 42 should therefore not be marked Complete in ROADMAP.md until it is dispositioned. This verifier touched no box in REQUIREMENTS.md, ROADMAP.md or STATE.md.

### CLAUDE.md threat-model rule audit

**42-04..42-07 (this re-verification).** Script: `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b4fefe68-3295-4cb0-9cc3-63e0160e61e8\scratchpad\verifier\v42r_threat_audit.py`.
- It parses the LAST `<threat_model>` block of each plan, and asserts that each block has more than 0 rows.
- It resolves named tests by `def` in `tests/test_*.py`, never from the plan text.
- Rows: 42-04 5, 42-05 3, 42-06 5, 42-07 2. That is **15 rows: 13 `mitigate`, 2 `accept`** (T-42-44 and T-42-52, each with a ruling-cited rationale). **PROBLEMS 0.**
- Every `mitigate` row names at least one test. Every named test exists, and every one PASSED at HEAD:
  - in `test_run_service_store_gates.py`, `test_run_service_store.py` and `test_run_service_chain.py`;
  - `test_write_manifest_refuses_a_manifest_the_builder_could_not_emit` in `test_run_service_store_records.py`.
- Named plant ids (`from_os_import_unlink_as_kill`, `os_renames`) exist in `MUTATION_PLANTS`.
- Info: 42-07 T-42-49 also cites "the 42-07 leg (Task 1)" without naming it. That check is `test_the_round_five_rules_are_load_bearing`; it exists and PASSED. The row's other named checks satisfy the rule on their own.
- Info: the new residual class has no row, neither mitigate nor accept. That absence is the gap above.

**42-01..42-03.** Carried forward, not re-run:
- 58 rows (18 + 20 + 20): 49 `mitigate`, 9 `accept`.
- Every named test exists and PASSED.
- One wording defect, T-42-12 (42-03). Its `::test_the_journal_builder_agrees_with_its_schema` continuation follows a `tests/test_run_service_chain.py::...` reference. The test actually lives in `tests/test_run_service_store_journal.py` and PASSED. Info only.
- Command-based rows T-42-18 and T-42-25 were checked through the phase-surface diff.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| phase src/schemas/tests | - | TBD/FIXME/XXX/TODO/HACK/PLACEHOLDER | none found (re-scanned at HEAD) | - |
| `tests/test_run_service_store_gates.py` | 80-95, 568-582, 667-689 | non-os stdlib re-exports (`_shutil`, `_io`, `io`, `_rmtree`) unseen | Blocker for SC3 (d), pending a developer disposition | a store edit could overwrite or delete a record with every test green |
| `tests/test_run_service_store_gates.py` | 617-664 | namespace-bound set is module-wide (R5-IN42-02) | Info (no ruling) | stricter direction |
| `tests/test_run_service_store_gates.py` | 645-650 | "bound more than once" reported per binding (R5-IN42-03) | Info (no ruling) | noisy, correct |
| `42-06-PLAN.md` T-42-50 | - | `vars(x)` refusal not stated in the row (R5-IN42-01); 42-07 T-42-50 now states it | Info | resolved in the 42-07 restatement |
| `src/hayes_verify/run_service_store.py` | 447-455 | directory at `manifest.json` reads RUN_ABSENT, writes RECORD_EXISTS (R2-IN42-02) | Info (carried forward; no ruling) | fails closed |
| `tests/test_run_service_store_gates.py` | - | bound-namespace and vars/locals legs had no planted control (R2-IN42-01) | Info, now closed | rule (c) plants (`vars_of_tempfile_os`, `namespace_name_re_aliased`, `namespace_bound_twice`, ...) and their disarm legs exist and PASSED |

All four round-2 warnings have been dispositioned by ruling:
- R2-WR42-01 by the T-42-44 accept;
- R2-WR42-02 by the fix and rounds R3-R5;
- R2-WR42-03 by the rename;
- R2-WR42-04 by the `const` and the hand-stricter declaration.

Round-1 CR42-01/02 and WR42-01..05 stay closed per `42-REVIEW-2.md` (carried forward).

### Disclosures

- **Link-count acceptance criteria not met (42-02 Task 3, 42-03 Task 3).** *Carried forward, not re-run.*
  - Both plans required the `.pytest-temp` link count after a run to equal the count before. Neither did: 15 -> 68 (42-02 SUMMARY), 47 -> 192 (42-03 SUMMARY), and 96 -> 203 at the orchestrator's final gate.
  - The initial verifier recounted 203 links in total. 197 are pytest's own `*current` symlinks, which pytest recreates every session.
  - The other 6 come from two pre-Phase-42 files: `test_out_dir_confinement_refus0\case27\link` (from `tests/test_demo3_fixture_run_seal.py`), and five under `test_the_real_evidence_check_r2\` (from `tests/test_aa4_run_record_sink.py`), including `dangling_root`, whose target existed at the time. None is under a `test_run_service_*` directory.
  - The criterion was a plan-design defect: it demanded an equality that pytest itself breaks. T-42-20's enforcing test PASSED, and PASSED again at HEAD.
  - This verifier did not recount the links.
- **"No new file in the repository" excludes `.pytest-temp`.** *Carried forward; re-checked only in that the test PASSED.*
  - `pyproject.toml:28` sets `--basetemp=.pytest-temp`, which is gitignored (`.gitignore:9`), so `tmp_path` stores physically live inside the working directory.
  - `_repository_listing` prunes `.git`, `.venv`, `.pytest-temp`, `.pytest_cache` and `__pycache__`.
  - This follows the project convention, and the negative control proves that a planted visible file is reported. It does mean that "repository" here means the non-ignored tree.
  - This verifier's two pytest runs used that same configured basetemp. No `--basetemp` was passed.
- **Full governed suite.** It was not run for Phase 42 at the time of the initial report. It has now been run, per R2 Q5, at 6aba3568b4 (`42-FULL-SUITE.md`). This verifier cites that record and did not re-run it.
  - Per the record, three `test_demo1a_readonly_proof.py` failures are the known reflog failures, and two `test_demo0_summary.py` failures are the live-EMS-HEAD provenance failures. All thirteen are in `EXPECTED_FAILED_IDS`.
  - `measure-record` was not run, per that record.
- **What this verifier ran.** All of it is read-only against the repository; every scratch file and plant went under `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\b4fefe68-3295-4cb0-9cc3-63e0160e61e8\scratchpad\verifier\`.
  - The phase test files: two pytest invocations, one at a time, 299 passed.
  - `v42r_probe.py`, `v42r_probe2.py`, `v42r_residual_demo.py`, `v42r_enum.py` and `v42r_threat_audit.py`. Every script was run with `-B`, so no bytecode was written into `tests/`.
  - Before the first pytest run, one venv Python process was running. Its command line was `scripts/claude_hooks/guard.py` (the hook), not pytest.
- **What this verifier did not re-run.** These results are carried forward from the initial report (`git show 84c050d22f:...`):
  - the SC1, SC2 and SC4 behaviour probes (`v42-probe.py`);
  - the root-refusal probe;
  - the 42-01..42-03 threat audit (`v42-threat-audit.py`);
  - the PASSED-line check over `orch-phase-gate.txt` (`v42-passcheck.py`);
  - the link recount (`v42-links.py`).
- **Initial verifier's other checks, carried forward, not re-run.**
  - It re-checked CR42-02 (`verify_chain(None, ())` -> MISMATCH, through `::test_verify_chain_binds_the_log_to_its_manifest` PASSED, which PASSED again at HEAD) and WR42-02 (a repository root with no .git refuses; probe).
  - Its root-refusal probe covered these spellings: evidence, generated, absent evidence/x/y, EVIDENCE casefold, docs/../evidence -> `STORE_ROOT_UNDER_PROTECTED_TREE`; .planning/x -> `STORE_ROOT_UNDER_PLANNING`; the repo root -> `STORE_ROOT_IS_REPOSITORY_ROOT`. Store root None/int/bytes and repository root None/int/no-.git all refused (fail closed), and nothing was created under evidence/generated/.planning.
  - Its SC1 test detail: same and differing manifest with the same run id; bytes, `st_nlink == 1`, no temp name.
  - One venv Python process (not that verifier's) was running when its link recount started.
- **Working tree.** About 268 porcelain entries of unrelated Wave 2D and pending work, unchanged by this verifier (268 before and after). The only porcelain entries under `src/`, `tests/` and `schemas/` are pre-existing unrelated paths. None is a Phase 42 file.
- **42-HUMAN-UAT.md.** All 5 items are marked pass. The verifier checked each cited ruling verbatim in `42-RULINGS-REVIEW-2.md`, and each cited commit is an ancestor of HEAD (`git rev-list HEAD | grep -c`: 1 each). The UAT does not cover the new residual class, which postdates it.

### Developer decision required (escalation)

**SC3 (d): non-os stdlib re-export routes**

**Decision:** Close this class test-only, or record an `accept` threat row. The verifier may not choose.

**Evidence:**
- `tempfile._shutil.copyfile(other, path)` overwrote a record.
- `tempfile.TemporaryDirectory._rmtree(path)` removed a run directory.
- `pathlib.io.FileIO(path, 'w')` truncated a record.

Each, appended to the real store, gives `record_mutation_problems == []` and `closure_problems == []`. 42-REVIEW-5 saw the `_shutil` form and left it unfiled. The `_rmtree` and FileIO forms are new in this report.

**Why human:** A ruling covers only what its question named. R4 Q1 (b) and R5 Q1 name `os`/`_os` only. T-42-52 enumerates specific obfuscation forms, and this class is not among them. Classifying it as "plain" or as "deliberate" is a scope ruling.

### Gaps Summary

SC1, SC2 and SC4 remain met. Each is backed by unchanged or rename-only code and by named tests that PASSED at HEAD. The governed full suite at 6aba3568b4 is green apart from the thirteen expected failures, and that commit differs from HEAD only in docs. The four LIFE requirements are satisfied, and the hand ticks in dd92fdd7d8 are confirmed. All five human items from the initial report are dispositioned by verbatim developer rulings and applied by 42-04..42-07. In those plans, every `mitigate` threat row names an existing check that passed (15 rows, PROBLEMS 0).

SC3 clauses (a)-(c) hold. For clause (d), the verifier planted every form named by the seven rulings (R2 Q1, R3 Q1-Q4, R4 Q1-Q2, R5 Q1). All are refused, and the committed plants cover them. Seven further forms still pass every store gate: delete and overwrite routes through `tempfile._shutil`, `tempfile.TemporaryDirectory._rmtree`, and `io.FileIO`, the last reached via `pathlib.io` or `tempfile._io`. These are non-os stdlib modules re-exported by modules the store already imports, and three of them mutate real files in a scratch demo. No ruling closes this class and no accept row covers it, so under the stated criterion it is a gap and SC3 is FAILED. The single root cause is that rule (b) is keyed to the os module only. Closing it needs a developer disposition first: either a small test-only plan in the shape of R4 Q1 (b), or an accept row. No later milestone phase's roadmap text covers it, so nothing is deferred.

---

_Verified: 2026-10-20T00:24:14Z_

## Gap resolved (2026-10-19, appended by the orchestrator)

Everything earlier in this report is unchanged except the status fields. The SC3 (d) gap above is
closed by the developer's rulings and two test-only gap plans:

1. **Re-verification ruling Q1** "Allowlist, test-only (Recommended)" and **Q2** "Plan + rule f;
   accept O-2 (Recommended)" (`42-RULINGS-VERIFICATION.md`, 92b8338aa8, 385fcbe3b5). Plan 42-08
   (222a867a2a) adds the tempfile/pathlib attribute allowlists and rule (f). The five O-2 forms and
   their kind are accepted under the restated T-42-52; the gate does not catch them and no plant
   claims it does.
2. **Round-6 review** `42-REVIEW-6.md` (082c0c566e; 0 critical, 3 warnings, 3 info) and its ruling
   "Close all 3 test-only, then close (Recommended)" (`42-RULINGS-REVIEW-6.md`, fb4650e40b). Plan
   42-09 (ea5e11cf93) adds rule (g), imports only at module level, enforced by
   `test_the_store_imports_only_at_module_level`, and adds `'open'` to `EXACT_MUTATING_NAMES`.
   Per that ruling, there is no seventh review round.

**Orchestrator's own reproduction at 3c8046e9bb** (scratch scripts, outside the repository):
- the seven forms of this report's gap now each give 1 problem from `record_mutation_problems`
  (they gave 0 before 42-08);
- the round-6 forms `class H: import tempfile` / `import tempfile as t` / `import os as o` each give 1
  problem from `module_level_import_problems`, and `getattr(Path(p), 'open')('w')` gives 1 from
  `record_mutation_problems`;
- the `os.remove` control gives 3, `_CLEAN_STORE` gives 0 and 0, and the real
  `src/hayes_verify/run_service_store.py` gives `[]` and `[]`.

`tests/test_run_service_store_gates.py`: `105 passed`. Phase files (`tests/test_run_service_*.py`,
`tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_consumption_record.py`), run by the
orchestrator: `351 passed in 47.14s, EXIT=0 (the executor's 359 also counted the 8 line-length tests)`.

**Full suite.** The governed six-shard suite (`42-FULL-SUITE.md`) ran at 6aba3568b4, before 42-08 and
42-09. Both plans are test-only and edit one test file; the ruling Q1 option text says the full
suite is not re-run. This report does not count the full suite as having run over 42-08/42-09.

SC1, SC2 and SC4 remain VERIFIED. SC3 is VERIFIED: clauses (a)-(c) as above, and clause (d) with
every ruled form closed and the remainder accepted by ruling. Status: passed, 4/4.
_Verifier: Claude (gsd-verifier)_
