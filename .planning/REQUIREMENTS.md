# Requirements: Hayes Verify — DEMO-4 Hardening

**Defined:** 2026-11-04
**Milestone:** v6.1 DEMO-4 Hardening
**Core Value:** A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a governed stop — never an inferred PASS or FAIL.

The v6.0 requirements are archived at `.planning/milestones/v6.0-REQUIREMENTS.md`.

## Where these come from

| Source | What is drawn from it |
|---|---|
| v6.1 start rulings Q1-Q11, `.planning/v6.1-MILESTONE-START-RULINGS.md` (ce9c845473, 1fa1b9a3b5) | **Binding.** Carried v6.0 debt only (Q1) plus the three Q11 items; fixture-only, no run request, CLAUDE.md not edited (Q2); end at a blocking gate (Q4); each plan names its permitted edit paths (Q7); a ruled fork pre-authorizes only the codes, counts and assertions its option names (Q8); every design fork ruled at its phase (Q9); five phases 47-51 in the scoped shape (Q10) |
| The v6.0 gate record (R `c89791251b`), close rulings C4/C5 (`.planning/v6.0-CLOSE-RULINGS.md`) and audit (`.planning/v6.0-MILESTONE-AUDIT.md`, 0a821c60ea) | **Binding, not re-opened.** What is carried: the nine gate items and DEBT_ALL ("Fix in the next milestone"), the C4 items, Nyquist |
| The debt scoping table (read-only agent, 2026-11-04) | Design input only. Its forks are not decided here; each is put to the developer in its phase (Q9) |
| CLAUDE.md § Scope (unamended) | **Binding.** No live run, live acquisition, run request, push, merge, dispatch, activation or promotion in any phase |

**Written to state outcomes, not fork choices (Q9).** Where an item has a design fork, its requirement
says the item is resolved "per the developer's ruling", which may be a fix or a developer-ruled
acceptance. No requirement below picks an option. A new code, count or assertion change not named by a
ruled option is a developer stop (Q8).

**Ids.** v6.1 ids carry an `H` prefix (HGOV, HSEAL, HCON, HSTO, HTRM, HRET, HTST, HXF, HNYQ, HGATE)
so that none collides with an earlier milestone's GOV, CONTRACT, TERM or GATE ids.

## v6.1 Requirements

### HGOV — Governance records (no code)

- [x] **HGOV-01**: Every v6.1 executor dispatch carries the plan's named list of permitted `src/`,
  `schemas/` and `tests/` paths, and the Phase 40 rule-4 exception (CR40R4-16) is recorded as lapsed
  for v6.1 (Q7); `pyproject.toml`, `.gitignore`, `conftest.py`, `generated/` and `../ems` stay forbidden.
- [x] **HGOV-02**: Each DEBT_ALL id that is already fixed or stale at HEAD is closed by a written record
  citing current file:line, and no id is closed by record that still needs code.
- [x] **HGOV-03**: The stale test name in `43-VALIDATION.md` (W3 / GC43-IN-08) and the missing
  `requirements-completed` SUMMARY metadata for the 27 v6.0 requirement ids are corrected by hand,
  without the `requirements.mark-complete` helper.

### HSEAL — The entry seal path

- [x] **HSEAL-01**: A retained-binding refusal leaves no `package.json` beside its terminal record
  (CR45-W2), per the developer's ruling.
- [x] **HSEAL-02**: A fresh run checks the package corpus binding against the manifest before publish
  (CR43-08), per the developer's ruling.
- [x] **HSEAL-03**: A coded FAILED cause is never re-coded `SVC_RUN_RAISED_UNEXPECTEDLY`, and `main`
  prints exactly one envelope for every outcome (CR43-07), per the developer's ruling.
- [x] **HSEAL-04**: VERIFY_PACKAGE_THEN_SEAL's behaviour beside a possibly valid package and D44-14's
  text agree (WR44-03), per the developer's design ruling.
- [x] **HSEAL-05**: The RAISED-after-publish residue (T-44-136) is unreachable, exercised by a real fault
  source, or accepted by the developer, per ruling.
- [x] **HSEAL-06**: The library `run()` contract for the consumed-authorization set (W1) is enforced or
  stated, per the developer's ruling, and a test pins it.
- [x] **HSEAL-07**: The crash-matrix seal call-site pin is changed once for the phase, and every changed
  seal site has a load-bearing leg that fails when the site is disarmed.

### HCON / HSTO / HTRM / HRET — Contract, store, terminal and retained hardening

- [x] **HCON-01**: Equivalent GitHub target spellings (case, `.git` suffix) are handled per the
  developer's WR41-02 ruling, with the run ids of every existing fixture measured before and after.
- [x] **HCON-02**: The Phase 41 contract items in DEBT_ALL (IN41-01..07) are each fixed or recorded,
  per item.
- [x] **HSTO-01**: `publish_package` refuses a run that already has a terminal record (T-43-64), with the
  residual race between check and publish stated in a docstring and a threat row.
- [x] **HSTO-02**: A non-file at `manifest.json` (R2-IN42-02) and the journal's read side
  (`read_journal`, W2) behave or are documented per the developer's rulings.
- [x] **HTRM-01**: The seal cross-check of a SEALED run binds the package's content, not only its
  presence (T-43-63), per the developer's ruling.
- [x] **HTRM-02**: The remaining Phase 43 terminal items in DEBT_ALL (CR43-10 and the GC43 items) are
  each fixed or recorded, per item.
- [x] **HRET-01**: A retained provenance record whose `method` is not exactly `"GET"` is refused
  (T-45-62).
- [x] **HRET-02**: Fixture-source look-alike spellings are handled per the developer's CR45R3-W1
  ruling, and the alias normaliser's docstring matches its behaviour.
- [x] **HRET-03**: The retained-module edge cases CR45-I1..I5 and CR45R3-I1/I2 are each fixed or
  recorded, per item.

### HTST — Test governance

- [x] **HTST-01**: The crash-matrix enumeration label-set check no longer passes by silently skipping
  off CPython 3.12 (T-44-118), per the developer's ruling.
- [x] **HTST-02**: The frame and traceback introspection class (T-44-119) is closed, widened or accepted
  by the developer, per ruling.
- [x] **HTST-03**: A CRLF-only working-tree change to a file whose committed blob is LF is detected or
  explicitly allow-listed (T-44-120, with IN41-05's HEAD leg), per ruling, without converting any
  protected working-tree file the ruling does not name.
- [x] **HTST-04**: The remaining test-governance items in DEBT_ALL (the shard-tool exits, the
  self-evidence gaps, UR44-07's threat rows naming no check) are each fixed or recorded, per item.
- [x] **HTST-05**: The two estimate rows in `tests/suite_estimates.json` lose pytest's `(h:mm:ss)`
  suffix through the shard procedure, and the shard partition test still passes (Q11).

### HXF — The thirteen expected failures (Q11)

- [x] **HXF-01**: Each of the 13 `EXPECTED_FAILED_IDS` has a written diagnosis naming its cause, read
  from code and measured where measurable, before any fix is planned.
- [x] **HXF-02**: Each of the 13 is fixed, or kept by developer ruling; the expected-failure baseline
  changes only by ruling, and nothing in the `../ems` sibling tree is changed.

### HNYQ — Nyquist validation

- [x] **HNYQ-01**: Each of the seven v6.0 VALIDATION.md files (phases 40-46) reaches
  `nyquist_compliant: true` and `wave_0_complete: true`, or records each remaining gap as a
  developer-ruled residual, after the code phases 48-50 have landed.

### HGATE — Closing gate

- [x] **HGATE-01**: A v6.1 review packet quotes every carried item with its source record and its
  outcome (fixed, recorded, or developer-accepted), and every figure in it names its command.
- [x] **HGATE-02**: The governed six-shard full suite runs at a frozen commit, and its failed ids equal
  the expected-failure list as ruled under HXF-02.
- [x] **HGATE-03**: The acceptances that were only orchestrator selections under R44-95 (QR44-01..04 and
  the R44-98, R44-101, R44-102 and R44-118 picks) are put to the developer to ratify or reopen (Q11).
- [x] **HGATE-04**: A blocking developer checkpoint rules on each carried item's outcome. It is never
  auto-approved, its answers are recorded verbatim, and the record is committed alone.

## Out of Scope

| Item | Why |
|---|---|
| Any new capability, DEMO-5..9 | Q1: carried debt only |
| Any live run, live acquisition or run request; any CLAUDE.md edit or Scope amendment | Q2; CLAUDE.md § Scope |
| W4 (working-tree CLAUDE.md differs from HEAD) | The developer's own uncommitted swap (start ruling Q1); not agent work |
| NEXT / NEXT_NONE from the v6.0 gate | Not re-opened; both stay NOT YET RULED |
| IN46R9-01..03 | Ruled "Leave as disclosed" (R46-22); certified closing-packet tests |
| Any change in the `../ems` sibling tree | CLAUDE.md; rule 4 (Q7) |

## Traceability

| Requirement | Phase | Status |
|---|---|---|
| HGOV-01 | Phase 47 | Complete (2026-11-04, by hand: `.planning/v6.1-DISPATCH-RULE.md` (209ef83c27) records the rule-4 lapse under Q7 and the per-plan path rule; template blob 6de48d7211 unchanged; 47-VERIFICATION.md criterion 1) |
| HGOV-02 | Phase 47 | Complete (2026-11-04, by hand: `47-DEBT-DISPOSITION.md` 107/107 ids, `47-DEBT-ALL-CHECK.py.txt` PROBLEMS 0, SELF-TEST 5/5; B11 4 of 5 closed by record, CR43-09 OPEN owner 48; B6/B12 to the 51 gate; 47-VERIFICATION.md criterion 2) |
| HGOV-03 | Phase 47 | Complete (2026-11-04, by hand: 27 ids in 12 SUMMARY files, `47-METADATA-CHECK.py.txt` covered=31 PROBLEMS 0; 43-VALIDATION.md:65 renamed test; 47-VERIFICATION.md criteria 3-4) |
| HSEAL-01 | Phase 48 | Complete (2026-11-04, by hand: pre-publish refusal (3df70246c3), no package beside a binding refusal; R48-03 race residue accepted; 48-VERIFICATION.md passed 5/5) |
| HSEAL-02 | Phase 48 | Complete (2026-11-04, by hand: fresh-run corpus check before publish with the existing code (3df70246c3); 48-VERIFICATION.md passed 5/5) |
| HSEAL-03 | Phase 48 | Complete (2026-11-04, by hand: Design B handler + main guard SVC_COMMAND_RAISED_UNEXPECTEDLY / exit 36 (3df70246c3); handler pins 2->3->4 (D48-03, R48-10); 48-VERIFICATION.md passed 5/5) |
| HSEAL-04 | Phase 48 | Complete (2026-11-04, by hand: unbound VERIFY inputs refuse 35/34 and leave the run open (7e9c323622, R48-01); fall-through (182b767b33, R48-09/10); CR48-01 closed (d37bf54570); 48-VERIFICATION.md passed 5/5) |
| HSEAL-05 | Phase 48 | Complete (2026-11-04, by hand: T-44-136 residue unreachable; T5 is the regression guard (aea8725498); 48-VERIFICATION.md passed 5/5) |
| HSEAL-06 | Phase 48 | Complete (2026-11-04, by hand: run() unions consumed_ids with a fresh ledger read (3df70246c3); stand-ins F5 and R48-07; 48-VERIFICATION.md passed 5/5) |
| HSEAL-07 | Phase 48 | Complete (2026-11-04, by hand: crash-matrix seal pin changed in exactly one commit, aea8725498 (48-PIN-DELTA-CHECK PIN COMMITS 1); 48-VERIFICATION.md passed 5/5) |
| HCON-01 | Phase 49 | Complete (2026-11-05, by hand: `.git` refused on every target surface (e4f54e6ec2, 735b3848e0); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HCON-02 | Phase 49 | Complete (2026-11-05, by hand: IN41 items fixed or recorded: total `is_legal`, sorted `required` (e4f54e6ec2, bc59b038ee); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HSTO-01 | Phase 49 | Complete (2026-11-05, by hand: package into a terminal run refused STORE_RECORD_EXISTS (efe8c02366, 31470e36ff); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HSTO-02 | Phase 49 | Complete (2026-11-05, by hand: non-file manifest STORE_LOG_NOT_INTACT, journal read side documented (efe8c02366, 4c0af0dcce); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HTRM-01 | Phase 49 | Complete (2026-11-05, by hand: TERMINAL_PACKAGE_CONTENT_MISMATCH binds package content (d657f8d44f, e02453ac76); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HTRM-02 | Phase 49 | Complete (2026-11-05, by hand: CR43-10/GC43 items (1892a827bb, 26977ec75d, 0557b196a8, 094eed0d83; GC43-IN-05 closed by R49-04); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HRET-01 | Phase 49 | Complete (2026-11-05, by hand: method exactly GET (a1dd8bc25d, 094eed0d83); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HRET-02 | Phase 49 | Complete (2026-11-05, by hand: fixture-source allowlist, alias rule via re.sub (a1dd8bc25d, 1f44d4219a per R49-05); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HRET-03 | Phase 49 | Complete (2026-11-05, by hand: CR45-I1..I5 and CR45R3-I1/I2 fixed or recorded (bc59b038ee, a1dd8bc25d, 094eed0d83, 4e364f44a7); `49-HARDENING-RECORD.md` f8662d2902, check PROBLEMS 0) |
| HTST-01 | Phase 50 | Complete (2026-11-07, by hand: the label-set test fails closed off win32 3.12 (crash matrix :8498); 50-VERIFICATION.md round 2 (8bedd97216) SC1) |
| HTST-02 | Phase 50 | Complete (2026-11-07, by hand: the widened frame rules and their load-bearing tests, T-50-20 accept, R50-18/R50-20 carries; 50-VERIFICATION.md round 2 (8bedd97216) SC1) |
| HTST-03 | Phase 50 | Complete (2026-11-07, by hand: the two CRLF tests, the HEAD-leg test and the allowlist pin (3ee98944ca); 50-VERIFICATION.md round 2 (8bedd97216) SC2) |
| HTST-04 | Phase 50 | Complete (2026-11-10, by hand, D51-03): the self-key rule-(c) escape that R50-29 left not fully closed and R50-27 carried open to the Phase 51 gate is closed by the 51-01 commit 3e187430b5ef230ca0c6f200f2c168e829721bc5 (rule-(c) namespace allowlist); test_the_store_uses_exactly_the_pinned_namespace_shapes, test_every_namespace_escape_family_is_refused_by_the_allowlist, test_the_namespace_allowlist_is_load_bearing and test_the_namespace_attribute_rule_is_load_bearing green (4 passed), tests/test_run_service_store_gates.py 125 passed; newest review round 51-REVIEW-R8.md at critical: 0, the review loop closed by R51-87 and the unfixed review ids listed under R51-81 and R51-87 |
| HTST-05 | Phase 50 | Complete (2026-11-07, by hand: no `(h:mm:ss)` suffix in tests/suite_estimates.json (2c479d6588); 50-VERIFICATION.md round 2 (8bedd97216) SC3) |
| HXF-01 | Phase 50 | Complete (2026-11-07, by hand: diagnosis committed alone at 3f3fccc7d0, 50-XF-CHECK PROBLEMS 0; 50-VERIFICATION.md round 2 (8bedd97216) SC4) |
| HXF-02 | Phase 50 | Complete (2026-11-07, by hand: all 13 kept by verbatim ruling (f36c7e50d6), V61 constant, D50-15 gate and EMS records equal; 50-VERIFICATION.md round 2 (8bedd97216) SC4) |
| HNYQ-01 | Phase 50 | Complete (2026-11-07, by hand: 41/42 compliant, 33 gaps developer-ruled residuals (6e198f3740), ordering by R50-21 and its check (1466cf8160, 418bf1eaee); 50-VERIFICATION.md round 2 (8bedd97216) SC5) |
| HGATE-01 | Phase 51 | Complete (2026-11-16, by hand: the packet and gate test files are green at R 6eb598361a99fb0c8f09444fdf56facdf5b0d6cd -- 79 passed after R; packet equals its renderer and every figure names its command) |
| HGATE-02 | Phase 51 | Complete (2026-11-16, by hand: the equal path -- six shards at F efbbf7884cbdeb99ed4f24be032c0a6a9473a0bf, union-check whole 8929 failed 13 PROBLEMS 0; SUITE-MEASURE-PHASE-51.json run_commit F, 13 failed ids, no shard at the ceiling, records commit 420bb2ffd1) |
| HGATE-03 | Phase 51 | Complete (2026-11-16, by hand: the eight Q11 picks QR44-01..04, R44-98, R44-101, R44-102, R44-118 asked singly in calls 6 and 7 and each answered "Ratify", recorded verbatim at R 6eb598361a99fb0c8f09444fdf56facdf5b0d6cd) |
| HGATE-04 | Phase 51 | Complete (2026-11-16, by hand: R 6eb598361a99fb0c8f09444fdf56facdf5b0d6cd exists -- the blocking checkpoint asked by the orchestrator's own AskUserQuestion, 25 items answered by the developer, record committed alone with the records commit as its one parent; gate_problems []) |

*Filled by the roadmap.*

---
*Requirements defined: 2026-11-04 under the v6.1 start rulings Q1-Q11; wording is the orchestrator's,
presented to the developer for approval.*
