# Requirements: Hayes Verify — DEMO-4 Record Closure

**Defined:** 2026-11-19
**Milestone:** v6.3 DEMO-4 Record Closure
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.2 requirements are archived at `.planning/milestones/v6.2-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.3 start rulings Q1-Q14, `.planning/v6.3-MILESTONE-START-RULINGS.md` (ab0070c640, 17ece36e2e, c34a3aba2d) | **Binding.** "carried debt only, v6.3" (Q1); fixture-only, no run request, CLAUDE.md not edited (Q2); verification and audit only, no gate packet and no governed-suite freeze (Q4); records-only, no edit under `src/`, `schemas/`, `tests/` or `scripts/` (Q6); item forks ruled now, only sub-forks at each phase (Q7); the item forks Q8-Q11 and the Q13 finding; three phases 56-58 in the scoped shape (Q12); the summary confirmed (Q14) |
| The Phase 55 gate record (R `1ec1ad6674`), the v6.2 close rulings C1-C10 (`.planning/v6.2-CLOSE-RULINGS.md`) and audit (`.planning/v6.2-MILESTONE-AUDIT.md`, 33eb2182dc) | **Binding, not edited, re-opened or re-ruled.** What is carried: C5 (META-55), C7 (VER-STATUS), C8 (NYQ-V62) and C9 (the ROADMAP text), each "Close, carry it" |
| The debt scoping table (read-only agent, at ab0070c640) | Design input only. The forks it found were ruled at Q6-Q13; its sub-forks are asked at each phase's discuss step (Q7) |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, run request, push, merge, dispatch, activation or promotion in any phase |

**Each requirement implements a named start ruling.** The ruling is cited in brackets at the end of
each requirement. Where a ruled option left a sub-fork to the phase, the requirement says so and picks
nothing further. Any need for an edit under `src/`, `schemas/`, `tests/` or `scripts/` is a developer
stop (Q6).

**Ids.** v6.3 ids carry an `L` prefix (LGOV, LMETA, LREC, LNYQ, LVER) so that none collides with an
earlier milestone's GOV, GATE, H* or K* ids; `L` follows v6.2's `K`.

**Paths.** v6.3 records live outside `.planning/phases/52-*`..`55-*` and outside `.planning/v6.2-*.md`,
which the v6.2 carry scan reads (`tests/v62_closing_gate.py` `CARRY_TEXT_PATH_RE`); the only exception
is the three C5 SUMMARYs under `.planning/phases/55-*` (Q8, Q12).

## v6.3 Requirements

### LGOV / LMETA / LREC — Records (Phase 56)

- [x] **LGOV-01**: `.planning/v6.3-DISPATCH-RULE.md` records the v6.3 dispatch rule, stating Q6
  "Records-only v6.3" (no edit under `src/`, `schemas/`, `tests/` or `scripts/`; each plan lists its
  `.planning/` paths; any need for code is a developer stop) and Q7 (item forks ruled at the start,
  only sub-forks at each phase), and every v6.3 executor dispatch prompt cites it. [Q6, Q7]
- [x] **LMETA-01**: `55-07-SUMMARY.md`, `55-08-SUMMARY.md` and `55-09-SUMMARY.md` are hand-written by
  the orchestrator from the committed records, with `requirements-completed` reading 55-07 `[]`, 55-08
  `[KGATE-02]` and 55-09 `[KGATE-03]`, and KROUTE-01 in the one of these three SUMMARYs the phase
  sub-fork names (ruled at R in 55-09, built in 55-01/02); no existing file is edited, and no line of
  the three files starts with the carry phrase `**Carried to the packet:**`. [Q8]
- [x] **LREC-01**: ROADMAP.md :2448 (Phase 54 "7 plans (54-01..54-07), 7 strictly sequential waves",
  corrected to 8 plans and 8 waves) and :301 ("(Q1-Q21)", corrected to Q23) are rewritten by a
  raw-byte, CRLF-preserving, line-neutral edit located by content: the line count, the CRLF count and
  the 2 bare CRs are unchanged, :2445 is untouched, and the edit is disclosed in the phase record.
  [Q11]
- [x] **LREC-02**: The Phase 56 record discloses the Phase 54 check commands with the full base sha
  `16d6df9c5de7176231a848b639c36ba9ccc0facc` (PROBLEMS 0) beside the short-sha form `16d6df9c5d` the
  v6.2 audit prints (PROBLEMS 2), with the reproduction; `.planning/v6.2-MILESTONE-AUDIT.md` is
  byte-unchanged. [Q13]

### LNYQ — Nyquist validation (Phase 57)

- [x] **LNYQ-01**: Nyquist for v6.2's phases: Phase 52 gets an N/A record (records only); each Phase
  53 and Phase 55 VALIDATION row is mapped to an existing passing test node or a committed record
  check, with no new test written; each row no existing check settles is put to the developer at a
  blocking residual checkpoint, one question per row, never auto-approved and recorded verbatim; Phase
  54 rests on P54_W4 and is not re-mapped. [Q10]

### LVER — Re-verification (Phase 58)

- [x] **LVER-01**: Phases 52, 53 and 55 are re-verified, after LMETA-01, LREC-01/02 and LNYQ-01, to new
  `-R2` VERIFICATION files outside `.planning/phases/52-*`..`55-*`; the originals
  (`52-VERIFICATION.md`, `53-VERIFICATION.md`, `55-VERIFICATION.md`) are byte-unchanged; 52's item 2 is
  settled by re-running `tests/test_v61_closing_packet.py` and `tests/test_v61_closing_gate.py` at
  HEAD with the result recorded; and each already-ruled HEAD-red check (52-RECORDS 2 by R52-03, 53-XF
  7 by C4, 55-GATE 1 by the post-REC ruling) is named with the ruling that settled it. [Q9, Q12]

## Out of Scope

| Item | Why |
|---|---|
| Any new capability, DEMO-5..9 | Q1: carried debt only |
| Shard-6 over the 3600 s ceiling; the 9 expected failing tests; the v6.2 gate check judged with `--end`; NEXT/NEXT_NONE (both kept, contradictory) | Q1: standing facts, not carried items; NEXT/NEXT_NONE stand as kept at R |
| Any live run, live acquisition or run request; any CLAUDE.md edit or Scope amendment | Q2; CLAUDE.md § Scope |
| Any edit under `src/`, `schemas/`, `tests/` or `scripts/`, including any new gap test | Q6: records-only v6.3 |
| A gate packet, the governed six-shard suite or a frozen-commit gate | Q4: verification and audit only |
| Editing the v6.2 audit, close rulings, the Phase 55 gate record (R 1ec1ad6674), or the original 52/53/55 VERIFICATION files | Q9, Q13; start rulings, "Relation to earlier records" |
| Push, merge, workflow dispatch, binding activation, evidence promotion or target mutation | CLAUDE.md § Scope |
| The developer's uncommitted CLAUDE.md swap and the `tests/demo3_run_request_draft.py` re-pin | The developer's own; not agent work, left uncommitted |
| Any change in the `../ems` sibling tree | CLAUDE.md; Q6 |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| LGOV-01 | Phase 56 | Complete (d2763732f4: v6.3-DISPATCH-RULE.md; 56-DISPATCH-CHECK PROBLEMS 0, SELF-TEST 5/5) |
| LMETA-01 | Phase 56 | Complete (b949c42de4: 55-07/08/09 SUMMARYs by the orchestrator; D56-01 lists) |
| LREC-01 | Phase 56 | Complete (61132a540a: ROADMAP :302 Q1-Q23, :2476 8 plans/8 waves; raw-byte, line-neutral) |
| LREC-02 | Phase 56 | Complete (399c2fe93a: 56-RECORD.md LREC-02, R1-R8 as measured, R56-01; audit unchanged) |
| LNYQ-01 | Phase 57 | Complete (57-PHASE52-NA-RECORD/57-PHASE54-W4-RECORD dba588f65e; 57-NYQUIST-MAP 040a136beb, 37 rows 17/4/3/13; checkpoint 8bcdc1a6bc, 16 of 16 ruled; 57-VERIFICATION passed 4/4 8a4444da39) |
| LVER-01 | Phase 58 | Complete (58-52/53/55-VERIFICATION-R2 96ddc7e758/47396cc360/70a15af18c, all passed; 52 item 2 run 3cad65bcb5, 79 passed exit 0; HEAD-red 2/7/1 named with R52-03+R58-01/C4/post-REC+R58-02; SC4 R58E-01; check gap-closed 17af230a82 SELF-TEST 43/43; gate 41b87d0cf1 STATUS 52/53/55 passed) |

---
*Requirements defined: 2026-11-19 under the v6.3 start rulings Q1-Q14; wording is the orchestrator's,
presented to the developer for approval.*
