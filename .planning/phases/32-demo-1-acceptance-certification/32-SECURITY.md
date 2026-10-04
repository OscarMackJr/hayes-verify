---
phase: 32
slug: demo-1-acceptance-certification
status: verified
threats_open: 0
asvs_level: 1
created: 2026-10-03
---

# Phase 32 - Security

> Audit of 84 declared threats (76 mitigate, 8 accept). Result: 63 closed, 8 accepted-closed, 13 PARTIAL (carried review debt), 0 wholly absent.
> `threats_open` counts the 13 PARTIAL rows: the named check exists and passes, but a reviewed bypass remains unfixed.

## Trust Boundaries

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| Sealed live package to tests | gitignored package replayed/rebuilt, never written back | retained response bytes (must not reach records) |
| Tests to committed records | packet, view, replay record, acceptance record | digests, counts, ids only |
| Agent to developer ruling | blocking checkpoint at 32-08 | verbatim developer selections |
| Test process to network/evidence tree | run entry must not be invoked | none permitted |

## Method

Every backticked test name in every row was resolved by AST/regex across tests/ (all 84 rows: no missing function; bare module names in a few rows are file names, not tests). Bodies were checked for vacuity (assertion counts, skip calls). One pytest process (162 passed, 134.54s) ran tests/test_demo1b_live_package_replay.py, test_demo1b_acceptance_packet.py, test_demo1b_acceptance_gate_record.py, test_demo1b_consumption_record.py, test_demo1b_phase30_governance.py and test_aa4_run_record_sink.py. Out-of-phase existing tests (DEMO-0, credential sweep, demo1a certification, line-length) were not re-run by the auditor; 32-VERIFICATION.md records the full suite at 9 failed (the known nine, none among them) and 4974 passed. Review fix commits 92455e09f9, 245f46a7c7, 86f03cc693, 4896e07a4d, b9db81a7b3, 87f26f39a1, 111ab5fd69 and 49bc281e08 exist in history. `git diff --quiet fc2ac0c888 HEAD` over the checkpoint, packet, view and replay record printed EXIT=0. The 32-08 ruling itself was not re-verified (CLAUDE.md).

## Threat Register

| Threat ID | Category | Component | Disposition | Status | Evidence |
|-----------|----------|-----------|-------------|--------|----------|
| T-32-01 | Spoofing | A skip, or a present-but-wrong directory, read as a pass | mitigate | closed (accepted residual AR-32-09) | named tests exist and pass (162 passed 2026-10-03); carried debt R2-WR-01, R2-WR-02 weakens the control; hardened by WR-01 fix 87f26f39a1 |
| T-32-02 | Tampering | A write under `evidence/` or into the source directory during a replay | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-03 | Information Disclosure | Replayed output left in the tree or in OS temp | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-04 | Elevation of Privilege | A second run, or the run entry's `main`, reached from the replay driver | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-05 | Tampering | A tampered or truncated retained set replayed as identical | mitigate | closed (accepted residual AR-32-17) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-08 weakens the control |
| T-32-06 | Spoofing | Injected clock or HEAD overstating what the replay reproduces | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-07 | Information Disclosure | Retained content reaching the report, or reaching a printout from the helper and driver co | mitigate | closed (accepted residual AR-32-12) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-03 weakens the control |
| T-32-08 | Tampering | A network-capable import in a new test-surface file | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-09 | Tampering | A new test-surface file slips past the helper-import, line-length or DEMO-0 pins | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-10 | Denial of Service | A long pytest run killed by the executor watchdog mid-plan | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-76 | Information Disclosure | Retained content escaping by a route `leak_scope_problems` does not cover: a body value ca | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-11 | Spoofing | A record hand-typed or drifted from what the replay printed | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-12 | Information Disclosure | Evidence bytes or free text entering the committed record | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-13 | Spoofing | The record read as independent reproduction, with the injection unnamed | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-14 | Repudiation | A byte difference recorded as identity, or explained away | mitigate | closed (accepted residual AR-32-16) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-04 weakens the control |
| T-32-15 | Tampering | The measurement taken on a tree whose source differs from the run's | mitigate | closed (accepted residual AR-32-18) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-09 weakens the control |
| T-32-16 | Denial of Service | The one sealed copy is lost and the proof cannot be re-performed | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-82 | Spoofing | The real-package tests skipping on a tree where the package is present, or a skip slipped  | mitigate | closed (accepted residual AR-32-11) | named tests exist and pass (162 passed 2026-10-03); carried debt R2-WR-01, R2-WR-02 weakens the control; hardened by WR-01 fix 87f26f39a1 |
| T-32-83 | Elevation of Privilege | The run entry's `main`, or one of its real paths, reached once the replay file imports the | mitigate | closed (accepted residual AR-32-15) | named tests exist and pass (162 passed 2026-10-03); carried debt R2-WR-03 weakens the control; hardened by WR-02 fix 111ab5fd69 |
| T-32-17 | Tampering | A write under `evidence/` during the real replay, or a token or key shape in a new tracked | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-18 | Repudiation | A divergence dropped, softened or summarised into a verdict | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-19 | Spoofing | A field the package does not carry shown as a match, or compared with something outside th | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-20 | Tampering | Condition codes read from `unresolved_conditions`, giving 21 false rows | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-21 | Repudiation | A registered prediction field silently left out of the comparison | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-22 | Information Disclosure | Tree-listing or body content leaking through an observation, or through an assertion or ex | mitigate | closed (accepted residual AR-32-13) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-03 weakens the control |
| T-32-23 | Tampering | The stage ledger mis-derived, or a failed read counted as a clean one | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-25 | Tampering | The new helper or test file trips the helper-import, network-import or reach pins | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-77 | Tampering | The builder's ruled paths drifting from the paths the run acquired | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-78 | Spoofing | A membership or composition match presented as an identical-field match (D32-21) | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-24 | Spoofing | A not-predicted fact presented as agreeing with the prediction | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-26 | Spoofing | A score-, grade-, percentage- or compliance-shaped field in the schema | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-27 | Information Disclosure | Free text, and with it retained content, entering the packet through an unconstrained or l | mitigate | closed (accepted residual AR-32-19) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-05 weakens the control |
| T-32-28 | Repudiation | A required disclosure omitted, uncited or misquoted, including the D32-18, D32-20 and D32- | mitigate | closed (accepted residual AR-32-20) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-06 weakens the control |
| T-32-31 | Tampering | A new schema id or record kind reclassifying a DEMO-0 component, or a schema landing under | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-32 | Repudiation | The developer's 2026-10-01 wording ruling presented as wider than it was | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-84 | Tampering | A code, source or path the run did not produce passing into the packet, or a real long val | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-33 | Information Disclosure | Retained body bytes, file content or an excerpt in the packet or its view | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-34 | Spoofing | A score, grade, percentage or compliance wording in the packet's text, or a stray number | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-35 | Tampering | A committed packet hand-edited or drifted from what the package yields | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-36 | Repudiation | A DIFFERENT row committed, softened or explained away before the developer rules (D32-11), | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-37 | Tampering | The observations' figures drifting from the orchestrator's measurement | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-38 | Tampering | The packet bound to another package, prediction, consumption record or replay record | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-39 | Spoofing | The rebuild or sweep test skipping on a tree where the package is present | mitigate | closed (accepted residual AR-32-10) | named tests exist and pass (162 passed 2026-10-03); carried debt R2-WR-01, R2-WR-02 weakens the control; hardened by WR-01 fix 87f26f39a1 |
| T-32-40 | Information Disclosure | A test holding retained bytes, or reaching the sealed directory outside a governed reader | mitigate | closed (accepted residual AR-32-14) | named tests exist and pass (162 passed 2026-10-03); carried debt WR-03 weakens the control |
| T-32-41 | Spoofing | A ruling pre-filled or inferred in the skeleton | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-42 | Tampering | A question, label or description reworded at ask time, or a preference slipped in | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-43 | Denial of Service | Record-shape tests that fail by construction once the developer has ruled | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-46 | Elevation of Privilege | The gate presented as auto-approvable | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-47 | Spoofing | An Other recorded without its text, or a selection that was never offered | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-48 | Tampering | The gate test file reaching the run entry module or a real path, or slipping the helper-im | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-49 | Repudiation | A package recorded as accepted without the developer's verbatim ruling | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by CR-01 fix 92455e09f9 |
| T-32-50 | Spoofing | Acceptance inferred from the two limb rulings, a green replay or the comparison | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by CR-01 92455e09f9 |
| T-32-51 | Repudiation | `Does not meet`, `Not ruling now` or an Other recorded less faithfully than `Meets` | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by R3-WR-02 b9db81a7b3 |
| T-32-52 | Tampering | A label, note or provenance normalised or paraphrased on its way into the record | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by R2-WR-04 86f03cc693 |
| T-32-53 | Spoofing | An acceptance record committed under another name, or one that does not validate | mitigate | closed (accepted residual AR-32-21) | named tests exist and pass (162 passed 2026-10-03); carried debt R2-WR-05, R4-WR-01 weakens the control; hardened by CR-01 92455e09f9, R2-CR-01 245f46a7c7, R3-CR-01/R3-WR-01 4896e07a4d |
| T-32-54 | Tampering | The close condition mis-derived from the acceptance state, so that `NOT_RULED` or `OTHER_U | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-55 | Tampering | A Phase 32 file reclassifies a DEMO-0 component, moves a certified DEMO-1A digest, or trip | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-56 | Information Disclosure | A token shape, or a write under `evidence/`, introduced by the phase | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-57 | Denial of Service | A long background run lost when the executor's turn ends | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-58 | Spoofing | An agent-authored or relayed ruling recorded as the developer's (T-1-07) | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-59 | Elevation of Privilege | The checkpoint skipped or auto-approved by a workflow mode, by D32-17 or by the unattended | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-60 | Repudiation | A partial ruling read as full, or ACCEPTANCE inferred from the limb answers | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by R3-WR-02 b9db81a7b3; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-61 | Tampering | A question or label reworded at ask time, or an Other recorded without its text | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-62 | Tampering | A tracking write, or the acceptance record, made before the ruling record is committed | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-63 | Tampering | The code, tests, packets or records change between what the developer reviewed and the rul | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-64 | Repudiation | A genuinely performed ruling later re-ruled, rewritten or discarded as suspect | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-65 | Spoofing | The sealed package swapped or altered between the replay and the ruling | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-66 | Spoofing | The verbatim wording of a ruling altered in transcription | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-67 | Denial of Service | Two pytest processes started at once during the pre-gate runs | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-68 | Spoofing | The record stating something the developer did not rule, or an agent choosing its state | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by R2-WR-04 86f03cc693 |
| T-32-69 | Tampering | The record written before the ruling commit, or bound to a commit that changed more than t | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-70 | Tampering | The checkpoint record, the packet or the replay record edited after the ruling | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by R2-WR-04 86f03cc693; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-71 | Spoofing | Acceptance derived from the limb items while transcribing | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; hardened by CR-01 92455e09f9 |
| T-32-72 | Tampering | The close condition reported to the orchestrator differing from what the committed record  | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-81 | Elevation of Privilege | The phase closed by hand while the record states `NOT_RULED` or `OTHER_UNRESOLVED` (D32-16 | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-73 | Repudiation | A genuine ruling rewritten or re-ruled while building the record | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; procedure outputs recorded in 32-08/32-09 SUMMARY; git diff fc2ac0c888 HEAD over checkpoint/packet/view/replay record re-run: EXIT=0 |
| T-32-74 | Tampering | The new record trips a DEMO-0 token, the credential sweep or a certified digest | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run; existing out-of-phase test, not re-run by auditor; 32-VERIFICATION full suite 9 failed (known nine, none of these) |
| T-32-75 | Spoofing | The verbatim wording of the ruling altered between AskUserQuestion and the checkpoint reco | accept | closed (accepted) | rationale present in plan row; see Accepted Risks Log |
| T-32-44 | Spoofing | The review packet carrying an agent conclusion on a limb or on acceptance, in plain text o | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-45 | Repudiation | The packet omitting the not-acceptance statement, a disclosure id, a cited ruling or a bou | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-79 | Tampering | A status count, a control's status line, a request count, a record id or a digest in the r | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-80 | Tampering | The packet's questions, labels or descriptions differing from the pinned gate constants th | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-29 | Spoofing | Exit 0, a green replay or a sealed package read as acceptance | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |
| T-32-30 | Tampering | The view saying something the JSON does not, or the renderer adding a tally or verdict wor | mitigate | closed | every named test/command exists in tree; named phase tests pass in the 162-test run |

## PARTIAL rows (carried debt, not fixed; accepted as residual AR-32-09..21 by the developer)

| Threat | Finding | Gap |
|--------|---------|-----|
| T-32-01, T-32-82, T-32-39 | R2-WR-01, R2-WR-02 | early-return rule closes only the literal shape; some skip routes unbanned |
| T-32-07, T-32-22, T-32-40 | WR-03 | leak-scope rules miss logging/sys.stdout/warnings routes, json.load, `.get` reads, folded `+` constants, local-reader exemption (T-32-76 accepts structural-only, but these are ordinary-code gaps) |
| T-32-83 | R2-WR-03 | run-entry reference check bypassable via sys.modules, globals(), __globals__, package getattr |
| T-32-14 | WR-04 | schema does not tie a digest pair to its equality flag; no always-on test asserts pair equality |
| T-32-05 | WR-08 | retained-set identity anchored only to itself; window between run and recording uncovered |
| T-32-15 | WR-09 | "no source changed" check misses working tree and paths outside three prefixes |
| T-32-27 | WR-05 | tight-string guard accepts `^.*$` / unanchored patterns |
| T-32-28 | WR-06 | disclosure source may cite any file on disk (including gitignored package) or a `..` path |
| T-32-53 | R2-WR-05, R4-WR-01 | acceptance-like heuristic misses wrapped/nested/case-variant records; HEAD-bytes judgement silently skips an undecodable or `.JSON` committed record (round 4: no route reaches phase_may_close=True) |

## Unregistered flags (WARNING, not blocking)

- WR-10: review packet carries per-status row tallies although D32-10 rules out a summary. T-32-79's test derives and enforces those lines, so it pins the drift; no threat row covers it. Left to the developer.
- R4-IN-02 / R4-IN-03: two discovery rules coexist; a future fixture with an `acceptance_state` key fails the real-tree test.

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-32-01 | T-32-10 | executor process lifetime unobservable by tests; P32-H6 procedure | plan 32-01 | plan time |
| AR-32-02 | T-32-76 | leak-scope rules structural, not taint tracking; bounded by report/packet content tests, P32-H4, orchestrator diff reads | plan 32-01 | plan time |
| AR-32-03 | T-32-16 | one sealed copy; developer ruling D32-04, disclosed, digest record survives | developer (D32-04) | plan time |
| AR-32-04 | T-32-57 | as T-32-10 | plan 32-07 | plan time |
| AR-32-05 | T-32-66 | recorded wording vs developer selection unverifiable by test; pinned labels fail closed | plan 32-08 | plan time |
| AR-32-06 | T-32-67 | concurrent pytest unobservable in-repo; guard hook denies | plan 32-08 | plan time |
| AR-32-07 | T-32-81 | phase close by hand; no test gates a hand edit; procedure only | plan 32-09 | plan time |
| AR-32-08 | T-32-75 | wording fidelity outside any test's reach (T-32-66) | plan 32-09 | plan time |
| AR-32-09 | T-32-01 | residual of carried review debt R2-WR-01, R2-WR-02: early-return rule closes only the literal shape; some skip routes unbanned; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-10 | T-32-39 | residual of carried review debt R2-WR-01, R2-WR-02: as T-32-01; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-11 | T-32-82 | residual of carried review debt R2-WR-01, R2-WR-02: as T-32-01; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-12 | T-32-07 | residual of carried review debt WR-03: leak-scope rules miss logging/stdout/warnings routes and some reads; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-13 | T-32-22 | residual of carried review debt WR-03: as T-32-07; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-14 | T-32-40 | residual of carried review debt WR-03: as T-32-07; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-15 | T-32-83 | residual of carried review debt R2-WR-03: run-entry reference check bypassable via sys.modules/globals()/getattr; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-16 | T-32-14 | residual of carried review debt WR-04: schema does not tie a digest pair to its equality flag; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-17 | T-32-05 | residual of carried review debt WR-08: retained-set identity anchored only to itself; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-18 | T-32-15 | residual of carried review debt WR-09: 'no source changed' check misses working tree and other paths; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-19 | T-32-27 | residual of carried review debt WR-05: tight-string guard accepts ^.*$ / unanchored patterns; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-20 | T-32-28 | residual of carried review debt WR-06: disclosure source may cite any file on disk or a .. path; the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |
| AR-32-21 | T-32-53 | residual of carried review debt R2-WR-05, R4-WR-01: acceptance-like heuristic misses wrapped/nested/case-variant and undecodable/.JSON records; no route reaches phase_may_close=True (round 4); the named check exists and passes, the gap is a known bypass not fixed in Phase 32 | developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)) | 2026-10-03 |

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open (PARTIAL) | Run By |
|------------|---------------|--------|----------------|--------|
| 2026-10-03 | 84 | 71 | 13 | gsd-security-auditor |
| 2026-10-03 | 84 | 84 (13 as accepted residual AR-32-09..21) | 0 | orchestrator, on developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03) |

## Sign-Off

- [x] All threats have a disposition
- [x] Accepted risks documented
- [x] `threats_open: 0` confirmed (13 PARTIAL rows accepted as residual, AR-32-09..21)
- [x] `status: verified`

**Approval:** verified 2026-10-03; the 13 residual rows accepted by the developer (developer ruling "Accept all 13 as residual" (orchestrator's own AskUserQuestion, 2026-10-03)).
