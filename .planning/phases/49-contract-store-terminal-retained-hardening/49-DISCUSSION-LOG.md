# Phase 49: Contract, Store, Terminal & Retained Hardening - Discussion Log

> **Audit trail only.** Not consumed by downstream agents. Decisions are in `49-CONTEXT.md`.

**Date:** 2026-11-04
**Phase:** 49-contract-store-terminal-retained-hardening
**Instruction (verbatim):** "/gsd-discuss-phase 49"
**Relay path:** every question was asked through the orchestrator's own `AskUserQuestion` in the main
session: four questions in each of calls 1-3, then one confirmation question in call 4. No subagent
sat between any question and its answer. The orchestrator re-read the cited code at HEAD bb268b7457
before asking. No free-text note was given on any question.

---

## Call 1

### WR41-02
**Question as asked:** WR41-02 (HCON-01): TARGET_REPOSITORY_PATTERN (run_service_request.py:53-55) accepts any case and a trailing .git, and identity_of hashes the URL byte-exact, so .../RiskMVP, .../riskmvp and .../RiskMVP.git get three different run ids. Authorization scope matching is exact, so a variant fails closed unless an authorization names that same spelling. The single-use ledger then stops a second run under the same authorization. Every fixture uses mixed-case RiskMVP / OtherRepository, and pinned SVC- run ids sit in 7 test files. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| Reject .git, keep case (Recommended) | The pattern and the request, authorization and manifest schemas reject a trailing .git, using the existing stage-1 target refusal. No new code. Case stays byte-exact, recorded as an accept threat row (exact scope match plus the single-use ledger). Fixture run ids are measured before and after and should not move. | ✓ |
| Lowercase owner/name in identity | identity_of and the scope comparison lowercase owner and name, and .git is rejected. Every pinned SVC- run id moves (7 test files). Re-measuring those pins and updating them is authorized; no new code. | |
| Record only, no change | Keep byte-exact identity. Record both variants in an accept threat row with the fail-closed rationale, and add named tests that pin today's distinct ids. | |

**Selection (verbatim):** "Reject .git, keep case (Recommended)"

### T-43-64
**Question as asked:** T-43-64 (HSTO-01): store.publish_package (run_service_store.py:653, via _publish_run_file :639) publishes package.json into a run that already has terminal.json. HSTO-01 requires a refusal. Which code should it use? Note: the race between the check and the exclusive publish is stated in a docstring and an accept threat row whichever you choose.

| Option | Description | Selected |
|---|---|---|
| STORE_RECORD_EXISTS (Recommended) | For package.json only, _publish_run_file refuses with the existing STORE_RECORD_EXISTS when terminal.json is present. No new code. The function is below the store line pins at :167/200/317, so none of them moves. | ✓ |
| New store code | One new code (for example STORE_RUN_ALREADY_TERMINAL). It names the cause precisely, but the store code set and any test that pins it change. | |

**Selection (verbatim):** "STORE_RECORD_EXISTS (Recommended)"

### T-43-63
**Question as asked:** T-43-63 / GC43-IN-06 (HTRM-01): seal_problems (run_service_terminal.py:577) checks only that a package is present. Swapping a SEALED run's package.json bytes gives () today; only replay's REPLAY_PACKAGE_DIFFERS sees it. The terminal record already carries package_sha256. SEAL_FINDING_CODES has 13 codes and is read by tests/test_run_service_terminal.py and tests/v6_closing_packet.py. How should the content be bound?

| Option | Description | Selected |
|---|---|---|
| New finding code (Recommended) | For SEALED, require sha256(package) == record package_sha256, or else raise one new finding, TERMINAL_PACKAGE_CONTENT_MISMATCH, which goes after PRESENCE_MISMATCH. This authorizes exactly that one code, the count change 13 -> 14, and whatever the v6 closing-packet test needs to follow it. | ✓ |
| Reuse PRESENCE_MISMATCH | Same check, reported as the existing TERMINAL_PACKAGE_PRESENCE_MISMATCH. No new code, but the name then misdescribes a content swap. | |
| Keep presence only | Accept, with replay as the binding check. This contradicts HTRM-01's wording, so HTRM-01 would be recorded as satisfied by ruling, not by code. | |

**Selection (verbatim):** "New finding code (Recommended)"

### CR45R3-W1
**Question as asked:** CR45R3-W1 (HRET-02): _source_names_retained (run_service_retained.py:327) flags a segment only when its lower-case form equals 'retained', so look-alikes pass a fixture-only run as SEALED: 'fixture: retained/', 'retained_/', 're-tained/', zero-width, Cyrillic а, '%2F'. Its docstring claims 'any spelling'. The reviewer's allowlist was lowercase-only, but measured fixture sources include README.md, CODEOWNERS and .github/…, which it would refuse. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| ASCII allowlist, case kept (Recommended) | In a fixture-only run, a source outside fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*, or with a segment equal to 'retained' once lowercased and stripped of . _ -, is refused with the existing RETAINED_OUTER_RECORD_ABSENT. No new code. Every measured existing source passes. The docstring is rewritten to match. | ✓ |
| Allowlist with a new code | Same rule, but a non-allowlisted source gets one new code (for example RETAINED_SOURCE_NOT_ALLOWLISTED). The look-alike then has its own name, and the retained code set changes. | |
| Accept, narrow docstring | The reviewer's option (b). The docstring names only the spellings it covers, and the residual goes in an accept threat row. | |

**Selection (verbatim):** "ASCII allowlist, case kept (Recommended)"

## Call 2

### T-45-62
**Question as asked:** T-45-62 (HRET-01): a retained provenance record whose method is "POST", "get" or a non-string still verifies, because only status and error are checked (run_service_retained.py:502). HRET-01 requires a refusal, a named load-bearing leg, and the recorded GET corpus to keep verifying. Which code should the refusal use?

| Option | Description | Selected |
|---|---|---|
| RETAINED_SET_UNREADABLE (Recommended) | The method must be the str "GET" exactly, checked beside the status/error predicate. A failure is the existing RETAINED_SET_UNREADABLE, the same code a status of 500 or 201 gets today. No new code. | ✓ |
| New code | One new code (for example RETAINED_METHOD_NOT_GET) added to the retained code set, with its pins changed to follow. | |

**Selection (verbatim):** "RETAINED_SET_UNREADABLE (Recommended)"

### R2-IN42-02
**Question as asked:** R2-IN42-02 (HSTO-02): a directory planted at manifest.json makes _manifest_bytes (run_service_store.py:451) report STORE_RUN_ABSENT for read_run and append_event, while write_manifest says STORE_RECORD_EXISTS. Both fail closed. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| Non-file is NOT_INTACT (Recommended) | The reviewer's fix: STORE_RUN_ABSENT only when the path does not exist (os.path.lexists is false); an existing non-file is the existing STORE_LOG_NOT_INTACT. No new code. :451 is below the store line pins, so none moves. Named tests plant a directory and assert each reader's code. | ✓ |
| Document only | The docstring states today's split, and a named test pins the three current codes. | |

**Selection (verbatim):** "Non-file is NOT_INTACT (Recommended)"

### W2
**Question as asked:** W2 (HSTO-02): store.read_journal (run_service_store.py:629) has no src caller. The rejected-request journal is write-only from the service's side, and 5 test files read it. How should it be ruled?

| Option | Description | Selected |
|---|---|---|
| Document as read API (Recommended) | The docstring says read_journal is the operator/test read side, with no service consumer by design, and a named test round-trips a journaled refusal through it. No behaviour change. | ✓ |
| Remove it | Delete read_journal and have the 5 test files read the journal directory directly. This changes the store's public surface. | |
| Give it a src consumer | For example, replay or the command reports journal entries. That is new behaviour, so it may be scope creep for a debt milestone. | |

**Selection (verbatim):** "Document as read API (Recommended)"

### IN41 items
**Question as asked:** IN41-01,02,03,04,06,07 (HCON-02; IN41-05 belongs to Phase 50). 01: duplicate-id clause at run_service_request.py:198 is dead. 02: refusal chains late-bind through globals(), undocumented. 03: is_legal (run_service_lifecycle.py) raises TypeError on a list, though its docstring says 'True exactly when'. 04: RECEIVED is implicit and never an entered state, undocumented. 06: the agreement test's JSON-native scope is unstated. 07: run_id_for mints ids for stage-2-refused requests, unstated. How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Fix 03, document rest (Recommended) | 03: is_legal returns False for non-str states, with a named test (the only behaviour change). 01: the clause is kept with a belt-and-braces comment. 02, 04, 06 and 07: docstrings state the existing behaviour. No code or id changes. | ✓ |
| Record all with file:line | No edits. Each item is recorded with its file:line and carried to the Phase 51 gate. | |
| Fix 03 and gate 07 | As the first option, but run_id_for and request_digest also refuse a stage-2-refused request. That is a behaviour change, and the journal entry naming may move. | |

**Selection (verbatim):** "Fix 03, document rest (Recommended)"

## Call 3

### CR43/GC43
**Question as asked:** Terminal items (HTRM-02). CR43-10: _row_value_ok (run_service_terminal.py:384) never checks that an unresolved_condition's control_id equals its row's control_id, so an EMS-CTRL-009 row carrying a condition for -010 passes terminal_record_problems. GC43-IN-05: with an absent store_root, unbound records exit 34 (SVC_APPLICABILITY_NOT_BOUND) but bound records exit 33 (STORE_ROOT_ABSENT), so precedence depends on an unrelated input and is stated nowhere. GC43-IN-07: one bound-file condition has two codes (exit-34 DIGEST_MISMATCH vs BLOCKED NOT_PINNED), and DIGEST_MISMATCH also covers a deleted file. How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Fix CR43-10, document 05/07 (Recommended) | CR43-10: require the condition's control_id to equal the row's, as an existing malformed finding. HAND_STRICTER in test_run_service_terminal.py gains exactly one label, with a labelled mutation. GC43-IN-05/07: the R43-18/R43-19 docstring bullets state the precedence and the two-code split. No exit or code changes. | ✓ |
| Fix CR43-10, reorder 05 | As above, but a read-only store-root check runs before the applicability copy, so an absent root is always exit 33. Behaviour change: unbound records move from exit 34 to 33. 07 is documented. | |
| Record all with file:line | No edits. All three are carried to the Phase 51 gate. | |

**Selection (verbatim):** "Fix CR43-10, document 05/07 (Recommended)"

### GC43B/C/D
**Question as asked:** Nine test self-evidence items (HTRM-02, Phase 49 criterion 3; HTST-04 in Phase 50 overlaps). B-01: the location gate (test_run_service_entry_gates.py) misses ImportFrom aliases and getattr spellings and pins absolute lines. B-02: its disarm leg rebinds its own helper, so it is self-referential. C-01: leg 5 of test_run_service_entry.py leaves 4 guard branches unplanted. C-02: T-43-88 cites an SC1 row that is disarm-driven. C-03: the leg-2 description overclaims isolation. D-01..04 (test_run_service_replay.py): leg 6 does not prove the refusal path; it contrasts 2 of 5 residuals; leg 5 asserts _bound_files_pinned rather than _bound_files_unchanged; a stale name/docstring. How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Additive fixes, B-02 replaced (Recommended) | Each reviewer fix, additive. B-01: alias/getattr scanning plus a 'by name' docstring (a new hit at HEAD is a developer stop). B-02: the setitem leg is removed and replaced by a plant matrix over all eight modules (the only removed assertion). C-01, D-01..03: the added plants/asserts. C-02: corrected in a Phase 49 record, not the historical plan. C-03, D-04: docstrings. | ✓ |
| Additive only, keep B-02 | As above, but nothing is removed: B-02's plant matrix is added beside the self-referential leg, whose docstring then says it is not evidence. | |
| Record all with file:line | No test edits. All nine are carried to the Phase 51 gate (or to Phase 50 under HTST-04). | |

**Selection (verbatim):** "Additive fixes, B-02 replaced (Recommended)"

### CR45 items
**Question as asked:** Retained edge cases (HRET-03). I1: the base64 decoder accepts \n anywhere, padding included (undocumented). I2: schema_version != 1 admits true and 1.0. I3: _stage_two_keywords gives Path(None) a TypeError for a retained manifest with no set. I4 + R3-I1: deeply nested JSON raises RecursionError, which escapes as a traceback, because the retained module's _READ_ERRORS lacks it. I5: required order in run_service_manifest.schema.json:167-168 is cosmetic. R3-I2: the null-binding replay rule applies on SEALED/FAILED only, but the docstring does not say so. How should they be ruled?

| Option | Description | Selected |
|---|---|---|
| Fix with existing codes (Recommended) | I1: a docstring. I2: type(schema_version) is int, else RETAINED_SET_UNREADABLE. I3: raise RetainedSetRefusedError(RETAINED_SET_BINDING_DIFFERS). I4/R3-I1: RecursionError added to the retained _READ_ERRORS, so the result is RETAINED_SET_UNREADABLE. I5: alphabetise required. R3-I2: the docstring says '(SEALED and FAILED only)'. Named test each; no new code. | ✓ |
| Same, plus BLOCKED null-binding | As above, but R3-I2 also applies the null-binding mismatch on BLOCKED replay. This changes replay behaviour on one path. | |
| Record all with file:line | No edits. All seven are carried to the Phase 51 gate. | |

**Selection (verbatim):** "Fix with existing codes (Recommended)"

### Test scope
**Question as asked:** What test run is Phase 49's gate? Phase 48 used one background run of every tests/test_run_service_*.py plus the two v6 closing tests. Phase 49 also touches request/lifecycle/terminal/retained code, and T-43-63 changes SEAL_FINDING_CODES, which tests/v6_closing_packet.py reads.

| Option | Description | Selected |
|---|---|---|
| Run-service + v6 + demo0 (Recommended) | One background run of tests/test_run_service_*.py, test_v6_closing_packet.py, test_v6_closing_gate.py and every tests/test_demo0_*.py (new identifiers can reclassify an AUTH-04 component). The governed six-shard suite waits for Phase 51. | ✓ |
| Same as Phase 48 | Only the run-service files and the two v6 closing tests. | |
| Governed full suite | The six-shard suite (~5.5 h) at Phase 49's close, in addition to the Phase 51 run. | |

**Selection (verbatim):** "Run-service + v6 + demo0 (Recommended)"

## Call 4

### Done
**Question as asked:** All 32 Phase 49 items are ruled across 12 questions: WR41-02, IN41-01/02/03/04/06/07, T-43-64, R2-IN42-02, W2, T-43-63, CR43-10, GC43-IN-05/07, the nine GC43B/C/D items, T-45-62, CR45R3-W1, CR45-I1..I5, CR45R3-I1/I2, and the test scope. Is anything still unclear, or should I write 49-CONTEXT.md?

**Options:** "Write the context" / "Explore more"
**Selection (verbatim):** "Write the context"

---

## Claude's Discretion
- How the plans are split and waved, the test names, where each docstring sentence goes, which
  existing malformed finding CR43-10 reports, and whether helpers are shared.

## Deferred Ideas
- IN41-05 goes to Phase 50 (HTST-03). Two non-chosen alternatives are noted in `49-CONTEXT.md`
  § Deferred.
