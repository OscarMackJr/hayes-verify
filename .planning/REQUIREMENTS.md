# Requirements: Hayes Verify — DEMO-4 Debt Closure

**Defined:** 2026-11-17
**Milestone:** v6.2 DEMO-4 Debt Closure
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.1 requirements are archived at `.planning/milestones/v6.1-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.2 start rulings Q1-Q20, `.planning/v6.2-MILESTONE-START-RULINGS.md` (8e8c6c0773, 0a30aa7bbe, 0f44a69211) | **Binding.** "carried debt only, v6.2" (Q1) plus the three Q19 extras; fixture-only, no run request, CLAUDE.md not edited (Q2); end at a blocking gate (Q4); each plan names its permitted edit paths (Q6); a ruled fork pre-authorizes only the codes, counts and assertions its option names (Q7); item forks ruled now, only sub-forks at each phase (Q8); the item forks Q9-Q17 and Q19; four phases 52-55 in the scoped shape (Q18); the summary confirmed (Q20) |
| The v6.1 gate record (R `6eb598361a`), close rulings C1-C5 (`.planning/v6.1-CLOSE-RULINGS.md`) and audit (`.planning/v6.1-MILESTONE-AUDIT.md`, 3522386965) | **Binding, not re-opened.** What is carried: the archive's Known Gaps at Close under C5 "Close, carry them" |
| The debt scoping table (read-only agent, at 8e8c6c0773) | Design input only. The forks it found were ruled at Q6-Q19; its sub-forks are asked at each phase's discuss step (Q8) |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, run request, push, merge, dispatch, activation or promotion in any phase |

**Each requirement implements a named start ruling.** The ruling is cited in brackets at the end of
each requirement. Where a ruled option left a sub-fork to the phase, the requirement says so and picks
nothing further. A new code, count or assertion change not named by a ruled option is a developer stop
(Q7).

**Ids.** v6.2 ids carry a `K` prefix (KGOV, KMETA, KWR, KREC, KXF, KNYQ, KGATE, KCARRY, KROUTE) so
that none collides with an earlier milestone's GOV, GATE or H* ids. KWR numbers follow the carried
warnings WR1-WR5; WR3 is delivered by KGATE-01, so there is no KWR-03.

## v6.2 Requirements

### KGOV / KMETA / KWR / KREC — Records (no code)

- [x] **KGOV-01**: `.planning/v6.2-DISPATCH-RULE.md` records the v6.2 dispatch rule: every v6.2 plan
  names its permitted `src/`, `schemas/`, `tests/` and `scripts/` paths and the dispatch prompt carries
  that list; a ruled fork pre-authorizes only the codes, counts and assertions its option names, and
  anything else is a developer stop. [Q6, Q7]
- [x] **KMETA-01**: Each of the 27 v6.1 requirement ids missing from SUMMARY `requirements-completed`
  is back-filled by hand into the SUMMARY that completed it, without the `requirements.mark-complete`
  helper and without touching any SUMMARY body; which SUMMARY gets which id, and whether the key sits
  beside or replaces `requirements:`, are sub-forks at the phase. [Q15]
- [x] **KWR-05**: A round-3 goal-backward re-verification of Phase 50 is written to a new file and
  covers 418bf1eaee; `50-VERIFICATION.md` (round 2, 8bedd97216) is byte-unchanged. [Q13]
- [x] **KREC-01**: The stale ROADMAP Phase 48 "3 plans" line (noted at `48-VERIFICATION.md:118`) is
  corrected by a line-neutral edit, with the ROADMAP line count unchanged. [Q19]

### KWR / KXF — Code debt

- [x] **KWR-01**: `compare` in `scripts/suite_shard_tools.py` defaults `expected_failed` to
  `V61_EXPECTED_FAILED_IDS`, and
  `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` (D40-07) is kept, adjusted
  only as the ruled option names. [Q9]
- [x] **KWR-02**: Both seal checks are kept (TERMINAL_PACKAGE_CONTENT_MISMATCH and the Phase 44 digest
  check in `_sealed_consistent`), and two in-memory tests each disarm one check and show the other
  still refuses; whether a small helper is lifted in `src/` is a sub-fork at the phase. [Q10]
- [x] **KWR-04**: The comment at `tests/v61_closing_packet.py:690` ("HTST-04 and HGATE-* are open") is
  rewritten in place, with the file's line count unchanged and no code or assertion change. [Q12]
- [x] **KXF-01**: Each of the 13 `V61_EXPECTED_FAILED_IDS` is diagnosed or re-ruled; the approach is a
  sub-fork at the phase, and the resulting expected failed set is ruled by the developer. [Q19]

### KNYQ — Nyquist validation

- [x] **KNYQ-01**: Nyquist validation is run on phases 48-51 and Phase 47 is recorded N/A as
  records-only; each remaining gap is filled or put to the developer as a residual at a developer
  checkpoint. [Q14]

### KGATE / KCARRY / KROUTE — Closing gate

- [x] **KGATE-01**: An agent-prepared v6.2 review packet, built by new `tests/v62_*` modules that import
  the v6.1 primitives (no v6.1 module edited except under KWR-04), quotes every carried item with its
  source record and outcome; every figure names its command, including FIG lines for the seal-code
  count (14, with TERMINAL_PACKAGE_CONTENT_MISMATCH) and the exit-code set including 36, each computed
  from code at F. [Q11, Q18]
- [x] **KCARRY-01**: Every ruling id on a `**Carried to the packet:**` line in a v6.2 ruling record
  appears in the packet, enforced by a packet test whose positive and negative controls are both
  proven in memory. [Q17]
- [x] **KROUTE-01**: The 41 CR5129* findings (as one group) and T-50-98 (singly) are put to the closing
  gate as items; whether T-50-98 also gets a fail-closed committed test case is a sub-fork at the
  phase. [Q16]
- [x] **KGATE-02**: The governed six-shard full suite runs at a frozen commit F, and its failed ids
  equal the expected failed set as ruled under KXF-01. [Q4, Q19]
- [x] **KGATE-03**: A blocking developer checkpoint rules on each carried item's outcome, with
  NEXT/NEXT_NONE from the v6.0 gate put to the developer again. It is never auto-approved, its answers
  are recorded verbatim, and the record is committed alone. [Q4, Q19]

## Out of Scope

| Item | Why |
|---|---|
| Any new capability, DEMO-5..9 | Q1: carried debt only |
| Any live run, live acquisition or run request; any CLAUDE.md edit or Scope amendment | Q2; CLAUDE.md § Scope |
| Push, merge, workflow dispatch, binding activation, evidence promotion or target mutation | CLAUDE.md § Scope |
| Editing the v6.1 gate and packet modules (`tests/v61_closing_gate.py`, `tests/v61_closing_packet.py`) beyond WR4 | Q18: the committed v6.1 packet cites them; v6.2 builds new `tests/v62_*` modules |
| Re-opening the v6.1 gate record (R 6eb598361a), close rulings or audit | Start rulings, "Relation to earlier records" |
| The developer's uncommitted CLAUDE.md swap and the `tests/demo3_run_request_draft.py` re-pin | The developer's own; not agent work, left uncommitted |
| Any change in the `../ems` sibling tree | CLAUDE.md; the dispatch rule (Q6) |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| KGOV-01 | Phase 52 | Complete (2026-11-17, by hand: .planning/v6.2-DISPATCH-RULE.md at aa945a34b4; 52-RECORDS-CHECK PROBLEMS 0, SELF-TEST 4/4 at aa945a34b4 and 8eddc654d6; at HEAD its whole-file ROADMAP leg reads the Phase 52 tracking commit, W52-01 / R52-03 carried to Phase 55) |
| KMETA-01 | Phase 52 | Complete (2026-11-17, by hand: 27 ids in 17 SUMMARYs, insert-only, 6f573646a6; 52-METADATA-CHECK covered=31 PROBLEMS 0; 13 drifted citations disclosed under R52-02) |
| KWR-05 | Phase 52 | Complete (2026-11-17, by hand: 50-VERIFICATION-R3.md at 24afe7b0fe, human_needed 5/5; 52-R3-CHECK PROBLEMS 0; round 2 unchanged since 8bedd97216; V50R3-01 carried to Phase 55 under D52-03) |
| KREC-01 | Phase 52 | Complete (2026-11-17, by record: 52-PHASE48-PLANS-LINE-RECORD.md at aa945a34b4 cites ROADMAP.md:2191 and bb268b7457; no ROADMAP edit, Q23) |
| KWR-01 | Phase 53 | Complete (2026-11-17, by hand: compare default bound to V61_EXPECTED_FAILED_IDS at 87aa78539b; test_the_compare_default_is_the_v61_expected_ids RED 1 failed / GREEN 1 passed) |
| KWR-02 | Phase 53 | Complete (2026-11-17, by hand: both seal checks kept, no src edit; two in-memory disarm tests at 170c28c333, 2 passed, tests/test_run_service_resume.py 53 passed) |
| KWR-04 | Phase 53 | Complete (2026-11-17, by hand: tests/v61_closing_packet.py :690 and :725 comments rewritten line-neutral at a25cadc197; v6.1 packet tests 49 passed) |
| KXF-01 | Phase 53 | Complete (2026-11-17, by hand: 53-XF-RECORD.md at 1dd1738e57/fdf4bad70d, 53-XF-CHECK PROBLEMS 0 and SELF-TEST 7/7; #8/#9 fixed 2b8eca1f0d, #10/#11 fixed 7a5671a976 with shard-3 run 3 at 82e7521548; nine kept = V62_EXPECTED_FAILED_IDS; EMS records differ, developer ruled "Disclose and continue" 37d86385cf) |
| KNYQ-01 | Phase 54 | Complete (2026-11-18, by hand: 48..51-VALIDATION.md nyquist_compliant/wave_0_complete true at 2b0eeff5aa, seven gaps developer-ruled "Accept as ruled residual" at fe62f369bf; 47-VALIDATION.md N/A records-only at 1c29567700; 54-NYQUIST-CHECK and 54-CHECKPOINT-NYQ-CHECK PROBLEMS 0 at --end 2196f98b9d) |
| KGATE-01 | Phase 55 | Complete (packet 0c1d11be43, re-rendered at REC 658444f155; 55-05 SUMMARY) |
| KCARRY-01 | Phase 55 | Complete (KCARRY guard 36bb33eac6; carried ids all in the packet; 55-05 SUMMARY) |
| KROUTE-01 | Phase 55 | Complete (CR5129* group, T-50-98, NEXT/NEXT_NONE ruled at R 1ec1ad6674) |
| KGATE-02 | Phase 55 | Complete (six shards at F 1d72f59bc3; union-check --expected v62 PROBLEMS 0; REC 658444f155; shard-6 over ceiling and EMS records differ, both ruled at R) |
| KGATE-03 | Phase 55 | Complete (R 1ec1ad6674: 40 items answered by the developer, gate check PROBLEMS 0 at R) |

---
*Requirements defined: 2026-11-17 under the v6.2 start rulings Q1-Q20; wording is the orchestrator's,
presented to the developer for approval.*
