# Hayes Verify — AA4 Controlled Live-Repository Assessment

## What This Is

Hayes Verify is an evidence collection and evaluation engine for controlled,
authority-first repository assurance. AA4 is its controlled live-repository
demonstration workstream: assessing `OscarMackJr/bluto` at an immutable revision
under `CONTROLLED_NON_PRODUCTION` scope, using a scoped GitHub App and a
governed, fail-closed evidence path. It is for the operator and reviewer running
EMS-governed assurance work, where every result must be traceable to an
attributable authorization.

## Core Value

A missing target identity, reviewer authority, evidence, runtime binding, or
execution authorization must always produce a **governed stop** — never an
inferred PASS or FAIL.

## Current Milestone: v8.0 DEMO-6 Review Console

**Goal:** A non-developer can prepare, run and inspect an assessment in a local browser console, without PowerShell
or raw JSON, over fixture stores only.

**Authority.** The v8.0 start rulings (`.planning/v8.0-MILESTONE-START-RULINGS.md`, 310fc6bf5d):
- Q1: DEMO-6 Review Console. Q9: version v8.0.
- Q2: stdlib server bound to localhost, no new dependencies, no `pyproject.toml` change.
- Q3: all eight screens (New Review, Target/Classification, Review Plan, Authorization, Run Status, Results, Control
  Detail, Export); Run starts the run service over fixture stores; Authorization records an approval but cannot
  unlock a live run.
- Q4: the 11 demo5 read-model residue keys (v7.2 C6) come in first; R7-IN-01..06 and the 43 section-E ids stay carried.
- Q5: fixture-only, enforced by a named test that fails if any console path reaches the network or a live
  acquisition. CLAUDE.md § Scope is not amended.
- Q6: one codebase research, to `.planning/research/v8.0/RESEARCH.md`. Q7: one governed suite at the end, with the
  v7.2 end suite as baseline. Q8: unattended, stop at gates.

**Target features:**
- Coded refusals for the 11 read-model keys that still raise an uncoded KeyError.
- A localhost console serving the eight DEMO-6 screens over the existing run service and demo5 report contract.
- A test-enforced fixture-only boundary.

Phases continue from 87. The v7.2 opening section below is history.

## Current Milestone: v7.2 Carried-Debt Cleanup

**Goal:** Dispose of every item the v7.1 archive carries (`.planning/milestones/v7.1-ROADMAP.md` § Known Gaps at
Close). Each item is fixed with a named test or check, or accepted by a recorded developer ruling. One governed suite
at the end shows no unregistered red. The work is fixture-only.

**Authority.** The v7.2 start rulings (`.planning/v7.2-MILESTONE-START-RULINGS.md`, 26bbc23764):
- Q1: carried-debt cleanup. The version is v7.2, from the command argument, so no version question was asked.
- Q3: all v7.1 carries. The 14 audit-open items stay out.
- Q4: AUD71-1..4 retired by one ruling record, with no cited file edited, plus a forward recurrence check.
- Q5: one governed suite, at the end. The v7.1 end suite (FROZEN1 aa49d2aa72, 11 pre-registered reds) is the
  baseline. AUD71-5 is fixed first, and the Re-sharding rule applies if shard-3 exceeds 3600 s.
- Q6: done when every item is disposed of and no red is unregistered.
- Q7: one triage research, written to `.planning/research/v7.2/RESEARCH.md`. It is agent-written and not binding.
- Q8: unattended, stopping at gates. Every STOP, blocking checkpoint, divergence and accept-by-ruling disposition is
  asked of the developer.

CLAUDE.md § Scope governs in full: no run, fetch, network access, push, merge, dispatch, activation or evidence
promotion. The v4.1 and v6.7 amendments are spent.

**Target features:**
- **Suite precheck unblocked:** AUD71-5, the dangling `.pytest-temp` links planted by
  `tests/test_v67_consumption_record.py`.
- **Code and test hardening:** AUD71-6 (read-model shape residue), CR83-CR-03/04, WR-01/03/04, IN-01..05,
  CR83G-WR-01..03 and IN-01..02, and the AUD71-7 scratch-only enforcements made durable or accepted.
- **Records:** the Q4 retirement record for AUD71-1..4 with measured extents, plus a forward check against recurrence.
- **Close:** the end suite with the shard-3 ceiling handled under the Re-sharding rule, and a disposition table.

The v7.1 section below is history.

## Current Milestone: v7.1 Post-Demo Cleanup

**Goal:** Dispose of every item the v7.0 archive carries (`.planning/milestones/v7.0-ROADMAP.md` § Known Gaps at
Close): 65 in-scope rows. Each is fixed with a named test or check, or accepted by a recorded developer ruling. A
full-suite baseline taken before the first source edit and a second full suite at the end show no unregistered red.
The work is fixture-only.

**Authority.** The v7.1 start rulings (`.planning/v7.1-MILESTONE-START-RULINGS.md`, 9f10c402d5):
- Q1: the post-demo cleanup.
- Q2: version v7.1.
- Q3: all carried items; the 14 audit-open items stay out.
- Q4: record-only debt retired by one ruling record; no cited SUMMARY, VALIDATION or VERIFICATION is edited.
- Q5: the full suite as a baseline before the first source edit, and once at the end.
- Q6: done when every item is disposed of and no red is unregistered.
- Q7: one triage research (`.planning/research/v7.1/RESEARCH.md`, 45ea4b20c0; agent-written, not binding).
- Q8: unattended, stopping at gates. Every STOP, blocking checkpoint, divergence and accept-by-ruling disposition is
  asked of the developer.

CLAUDE.md § Scope governs in full: no run, fetch, network access, push, merge, dispatch, activation or evidence
promotion. The v6.7 and v7.0 amendments are spent.

**Found by the triage (Q7).** Of the 65 rows:
- 52 are still open, 12 are open at moved lines, and 1 is already closed (OA-SYNTH, f925311a6a and e904ffacef);
- 32 are proposed FIX and 32 ACCEPT-BY-RULING. These are proposals, not rulings.

**Target features:**
- **Baseline:** the six-shard suite at a frozen commit with its reds pre-registered, and the reshard rule
  (CLBASE-01/02).
- **Records and rulings:** the Q4 retirement record with measured extents (CLREC-01), and the blocking disposition
  sitting for every proposed acceptance (CLDISP-01/02).
- **Fixes:** demo5 contract hardening (CLD5-01..04) and governance pins (CLGOV-01); driver, real-render test and
  run-service test hardening (CLDRV-01/02, CLRS-01).
- **Close:** the end suite and the 65-row disposition table (CLEND-01/02).

The v7.0 section below is history.

## Current Milestone: v7.0 DEMO-5 Report Contract

**Goal:** Build a canonical results schema and a deterministic Markdown report over the run-service package. A
reviewer can trace every conclusion it shows to its source record. The report keeps the outcome categories distinct,
labels where each result's evidence came from, and shows no percentage as compliance. It is proven on fixtures and
by one read-only render of the real v6.7 run, kept outside the repository.

**Authority.** The v7.0 start rulings (`.planning/v7.0-MILESTONE-START-RULINGS.md`):
- Q1: version v7.0.
- Q2 and Q10: fixtures plus one real render that reads the store and the retained set read-only.
- Q3: every DEMO-5 output except review supplements.
- Q4: the short-route done rule.
- Q5: summary confirmed.
- Q6: one codebase research (943146fd8e).
- Q7: disclose the synthetic evidence of the v6.7 run and label evidence origin for each control.
- Q8: the category mapping is ruled at a blocking checkpoint before any renderer code.
- Q9: PASS is shown as "PASS (criterion matched)", never "compliant".
- U1 ("continue unattended using recommendations"): agent picks P1-P4, and requirements and roadmap approved as
  agent picks.

CLAUDE.md § Scope governs in full: no run, fetch, network access, push, merge, dispatch, activation or evidence
promotion.

**Found at the opening (Q7).** In the sealed v6.7 package, 14 of the 21 controls (count corrected under Q11) cite only
`fixture:synthetic` records. These are 9 of the 10 PASS results and all 5 HUMAN_REVIEW_REQUIRED results. Only 033,
039 (mixed) and 042 cite RiskMVP material. The v6.7 records disclosed only the four placeholders. The run-service
binding is a DEMO-8 readiness question.

**Target features:**
- **Disclosure and semantics:** a dated synthetic-evidence disclosure (D5DIS-01); the category table, drafted, ruled
  at a checkpoint and then committed (D5SEM-01..03).
- **Contract:** the results schema (D5SCH-01/02); the read model (D5READ-01/02); live, evidence-origin and placeholder
  labels (D5LABEL-01..03); governance pins (D5GOV-01).
- **Report:** sections (D5RPT-01), citations and evidence trace (D5TRACE-01/02), limitations (D5LIM-01), redaction
  (D5RED-01) and determinism (D5DET-01).
- **The one real render:** outside the repo, cited by hash (D5REAL-01).

## Current Milestone: v6.7 RiskMVP One Live Run

**Goal:** Close the v6.6 C8 preconditions on fixtures, put the amended run package to the developer again for owner
approval, adopt the one-run CLAUDE.md amendment in the developer's wording, and, after the developer's go/no-go, have
the developer run the fetch and the run service once against RiskMVP `42aa362c` with `!`; then record the
consumption and the outcome.

**Authority.** The v6.7 start rulings (`.planning/v6.7-MILESTONE-START-RULINGS.md`, Q1-Q7; fc5b22c89a and the
opening commit) and the v6.6 close ruling C8 (9c9c4ff436):
- the one run (Q1); CR69-WR-01/03/04 fixed first and owner approval of the amended package asked again (C8);
- carried debt CR69-WR-02, CR69-IN-01..07, WR66/IN66/IN67/CR651 fixed (Q2);
- the amendment appended after the developer's own committed 8091-B CLAUDE.md swap, named by sha256 (Q3);
- the full governed suite once, before the gates (Q4); summary confirmed (Q5); research skipped (Q6);
- requirements approved (Q7).

CLAUDE.md § Scope governs unamended, and every phase is fixture-only, until the adopted amendment is appended. No push,
merge, dispatch, activation, promotion, target mutation or second run. No agent holds the credential or starts the
run. The v6.6 records are not edited, except package files by ruling (RPKG-01).

**Target features:**
- **C8 fixes:** no partial set left after exhausted rename retries (RFIX-01); the amendment base named by length and
  sha256 (RFIX-02); fetch `--out` checked against run `--retained-set` (RFIX-03).
- **Carried debt:** CR69-WR-02 (RDEBT-01), CR69-IN-01..07 (RDEBT-02), WR66/IN66/IN67/CR651 (RDEBT-03).
- **Regression and package:** the full suite once before the gates (RREG-01); the amended run package (RPKG-01);
  governance (RGOV-01).
- **Gates, amendment and the run:** owner approval, amendment wording and go/no-go (RGATE-01..03); the amendment
  appended (RAMD-01); the developer's one run (RRUN-01); a second-run refusal, the consumption record and the outcome
  record (RREC-01/02).

## Current Milestone: v6.6 EMS 2.0.3 Live Demo Readiness

**Goal:** On fixtures only, make the 2.0.3-wired run service ready for one live demo run against RiskMVP
`42aa362c`: close the carried debt, pin the whole run to EMS 2.0.3, add a separate read-only fetch command that
fills a retained set, prove the path end to end on a recorded opener, and stop at a blocking go/no-go gate. No run
starts in v6.6.

**Authority.** The v6.6 start rulings (`.planning/v6.6-MILESTONE-START-RULINGS.md`, Q1-Q11; 238d6bab2b and the
opening commit):
- live run via the run service (Q1), ending at a go/no-go gate (Q2); owner approval asked at a gate (Q3);
- debt first: FINISH_SEAL stop, CR641-W1/W2, the 15 reds, the re-pin (Q4);
- a separate fetch command, not `run_service_*`, run by the developer with `!` (Q5);
- controls 030/052/062/075 kept and labelled synthetic (Q6);
- a full re-pin of request and profile to 2.0.3, retiring the v6.5 split (Q7);
- the full governed suite as a baseline and once at the end (Q8); summary confirmed (Q9); research skipped (Q10);
- requirements approved (Q11).

CLAUDE.md § Scope governs unamended in v6.6; the one-run amendment is drafted as text only. The v6.5 records are not
edited.

**Target features:**
- **Debt:** FINISH_SEAL refuses a miscited set (DDEBT-01); CR641-W1/W2 closed (DDEBT-02/03); the 15 reds fixed or
  re-baselined per test by ruling (DRED-01).
- **Re-pin:** request and schema pin only 2.0.3 (DPIN-01); a 2.0.3 profile approved by the developer (DPIN-02);
  changed outputs ruled per file (DOUT-01).
- **Fetch and end to end:** a read-only fetch command proven on a recorded opener (DFETCH-01); the run service turns
  its retained set into a sealed package offline (DE2E-01); the four synthetic controls labelled (DSYN-01).
- **Run package and gates:** request, `RSA-` authorization draft, `!` commands, amendment text and walkthrough
  (DPKG-01); owner approval and go/no-go checkpoints (DGATE-01); governance (DGOV-01) and regression (DREG-01).

## Current Milestone: v6.5 EMS 2.0.3 Wiring

**Goal:** On fixtures only, make the run service resolve applicability from EMS 2.0.3 instead of the v1
authority at `62a8955`, so that the 21 approved controls reach their evaluators for the first time. The
evidence is a records file built offline from the v6.4 decision reader and re-derived byte-for-byte,
and every changed output is ruled by the developer, one file at a time.

**Authority.** The v6.5 start rulings (`.planning/v6.5-MILESTONE-START-RULINGS.md`, Q0-Q12; 7f408e4c3e, c0256d6476 and the opening commit):
- a milestone, not a quick task (Q0);
- fixture-only, with no run request (Q1);
- only the run service is wired; DEMO-1A/1B and the 45 byte pins are untouched (Q2);
- 2.0.3 replaces v1 in the run service (Q3);
- profile `347364b8` is kept, and the profile/authority split is ruled (Q4);
- an offline `ems_v2_` builder writes the same 8-key records (Q5);
- every changed output is ruled per file at a blocking checkpoint (Q6);
- v6.4 Q5/Q8/Q9 are superseded within the seam only (Q7);
- phases 62/63/64 (Q8); summary confirmed (Q9); research per phase (Q10);
- requirements approved (Q11); the full governed suite runs once in Phase 64 (Q12).

CLAUDE.md § Scope governs unamended. The v6.4 records are not edited.

**Target features:**
- **Translation (Phase 62):** a dispatch rule and seam check, with a baseline (WGOV-01); the
  `ems_v2_run_records` builder, with the code mapping and source stamp ruled by the developer
  (WBLD-01); the replaced `PINNED_APPLICABILITY_RECORDS.json`, re-derived byte-for-byte (WREC-01).
- **Binding switch (Phase 63):** the run service bound only to 1544dc1, the v2 path and blob
  `e8637ed0aa`, with a v1-citation negative control (WBIND-01); the profile/authority split recorded
  and tested (WSPLIT-01); the not-wired gate narrowed to the builder (WGATE-01).
- **Outcomes (Phase 64):** the changed expected and golden outputs, each ruled at a blocking
  checkpoint (WOUT-01); then the full governed suite and the audit (WREG-01, Q12).

## Current Milestone: v6.4 EMS 2.0.3 Decision Reader

**Goal:** On fixtures only, re-pin Hayes's EMS applicability authority from `62a8955` to EMS 2.0.3 at
`1544dc19ba235d732c832d1651895550ed5a265d` in new files, once the developer's three EMS verify steps
print PASS; carry the eight classification facts for the target in a new record; read the published v2
decisions with the three consumption rules into a committed decision view; and end with targeted tests,
the milestone audit and close rulings.

**Authority.** The EMS-2.0.3 re-pin rulings (`.planning/EMS-2.0.3-REPIN-RULING.md`, E1-E5;
aca959a35f, b3246a3762): re-pin once the three verify steps print PASS, the output recorded first (E1),
the condition kept (E5); open v6.4 for it (E2); read the published v2 shape, apply the three consumption
rules and carry the eight classification facts, each value the developer's (E4, superseding E3). The
v6.4 start rulings (`.planning/v6.4-MILESTONE-START-RULINGS.md`, Q1-Q13; c5f4072703, 5739ec097e,
deda78fbbe): fixture-only (Q1); named "v6.4 EMS 2.0.3 Decision Reader" (Q2); targeted tests + audit,
with no gate packet and no full governed suite (Q3); the code scoped first, with the forks put to the
developer (Q4, Q5-Q12); the summary confirmed "Looks good" (Q13). New files only: the permitted paths
are `src/hayes_verify/ems_v2_decision_reader.py`, `schemas/ems_v2_*.schema.json`,
`tests/test_ems_v2_*.py`, `tests/fixtures/ems_v2/` and `docs/ems_v2/`; no existing `src/`, `schemas/`,
`tests/` or `scripts/` file is edited and `.gitignore` is never touched (Q9). Any existing test whose
outcome changes against a baseline measured before the first edit is put to the developer per test
(Q11). CLAUDE.md § Scope governs unamended. The v6.3 close rulings (df1d4aaa43), the v6.3 audit
(c49c9f0cf0) and E1-E5 are not edited, re-opened or re-ruled; NEXT and NEXT_NONE keep the v6.0
selections.

**Target features:**
- **Verify first (Phase 59):** the developer's three EMS verify steps, run with `!`, committed verbatim
  by script, with a committed check asserting three PASS results and the pin sha; a non-PASS stops for
  the developer (E1, E5, Q10). A v6.4 dispatch record states the new-files-only rule and the per-test
  red-test rule (Q9, Q11).
- **Vendor and pin (Phase 59):** only after that check passes, a byte-copy of the 2.0.3 authority the
  developer shows with `!`, under `tests/fixtures/ems_v2/` with its git blob id and checked against
  `../ems` at the pin when pytest runs, and a pin record under `docs/ems_v2/` declaring `1544dc19ba`
  the current Hayes applicability pin; the shipped v1 chain keeps `62a8955` unedited (Q5, Q6).
- **Target classification (Phase 60):** a new schema and a committed record for RiskMVP `42aa362c`,
  all eight facts required, each `KNOWN_TRUE`, `KNOWN_FALSE` or `UNKNOWN`, every value given by the
  developer one at a time at a blocking checkpoint; a fact left `UNKNOWN` keeps a rule-based control at
  `APPLICABILITY_UNRESOLVED` (Q7, E4).
- **Decision reader (Phase 61):** a new module applying the three consumption rules exactly, with
  synthetic throwaway-repo tests and tests over the vendored copy, and a committed decision view over
  the 80 controls, regenerated and checked by a test, not wired into the evaluators or the run service
  (Q6, Q8, E4).

**Not in this milestone:** any live run, live acquisition or run request; any CLAUDE.md edit; moving
`CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN` or any other v1 constant, the approved profile, a golden or any
pinned record (Q5); wiring into the evaluators or the run service (Q8); editing any existing file (Q9);
a gate packet or the full governed suite (Q3); NEXT/NEXT_NONE; push, merge, dispatch, activation,
promotion or target mutation. Phases 59-61 (Q12), strictly sequential: 59 verify and vendor, 60 target
classification, 61 decision reader.

<details>
<summary>v6.3 milestone goal and target features (shipped 2026-11-20 — click to expand)</summary>

## Current Milestone: v6.3 DEMO-4 Record Closure

**Goal:** On fixtures and records only, close the four items v6.2 carried forward (C5 SUMMARY
metadata, C7 verification status, C8 Nyquist for 52-55, C9 stale ROADMAP text), and end with each
phase verified, the milestone audit and close rulings.

**Authority.** The v6.3 start rulings (`.planning/v6.3-MILESTONE-START-RULINGS.md`, Q1-Q14;
ab0070c640, 17ece36e2e, c34a3aba2d): "carried debt only, v6.3" (Q1); fixture-only, with no run, no run
request and nothing appended to CLAUDE.md (Q2); named "v6.3 DEMO-4 Record Closure" (Q3); verification
and audit only, with no gate packet and no governed-suite freeze (Q4); the debt scoped first, with the
forks put to the developer (Q5, Q6-Q13); the summary confirmed "Looks good" (Q14). Records-only: no
edit under `src/`, `schemas/`, `tests/` or `scripts/`, each plan listing its `.planning/` paths, and
any need for code is a stop for the developer (Q6); item forks are ruled now and only their sub-forks
are asked at each phase (Q7). CLAUDE.md § Scope governs unamended. The Phase 55 gate record
(R 1ec1ad6674), the v6.2 close rulings and the v6.2 audit are not edited, re-opened or re-ruled;
NEXT and NEXT_NONE stand as kept at R.

**Target features:**
- **C5 SUMMARY metadata:** 55-07, 55-08 and 55-09 SUMMARYs hand-written by the orchestrator from the
  committed records, earning KGATE-02, KGATE-03 and KROUTE-01; no existing file edited (Q8).
- **C9 ROADMAP text:** ROADMAP.md :2448 (the Phase 54 plan and wave count) and :301 (the Q1-Q21
  citation) corrected by a raw-byte, CRLF-preserving, line-neutral edit (Q11).
- **A v6.3 dispatch record** stating the records-only rule (Q6, Q7), and the full-sha Phase 54 check
  commands disclosed in the Phase 56 record, the v6.2 audit unedited (Q13).
- **C8 Nyquist** for v6.2's phases: 52 recorded N/A; 53 and 55 rows mapped to existing passing nodes or
  committed record checks, unsettled rows put to the developer at a residual checkpoint; 54 rests on
  P54_W4 (Q10).
- **C7 re-verification** of 52, 53 and 55 to new `-R2` files, originals unedited, 52's item-2 tests
  re-run at HEAD, already-ruled HEAD-red checks named as ruled (Q9).

**Not in this milestone:** any new capability; any live run, live acquisition or run request; any
CLAUDE.md edit; any edit under `src/`, `schemas/`, `tests/` or `scripts/`; push, merge, dispatch,
activation, promotion or target mutation; the standing facts (shard-6 over the ceiling, the 9 expected
failures, the gate check judged with `--end`, NEXT/NEXT_NONE). Phases 56-58 (Q12): 56 records, 57
Nyquist, 58 re-verification; v6.3 records live outside `phases/52-*`..`55-*` except the C5 SUMMARYs.

</details>

<details>
<summary>v6.2 milestone goal and target features (shipped 2026-11-19 — click to expand)</summary>

## Current Milestone: v6.2 DEMO-4 Debt Closure

**Goal:** On fixtures only, fix or record the debt v6.1 carried forward, and end at a blocking gate
where the developer rules on each carried item's outcome.

**Authority.** The v6.2 start rulings (`.planning/v6.2-MILESTONE-START-RULINGS.md`, Q1-Q20;
8e8c6c0773, 0a30aa7bbe, 0f44a69211): "carried debt only, v6.2" (Q1); fixture-only, with no run, no run
request and nothing appended to CLAUDE.md (Q2); named "v6.2 DEMO-4 Debt Closure" (Q3); end at a
blocking gate (Q4); the debt scoped first, with the forks put to the developer (Q5, Q6-Q19); the
summary confirmed "Looks good" (Q20). Each plan names its permitted paths (Q6); a ruled fork
pre-authorizes only the codes, counts and assertions it names, and anything else is a developer stop
(Q7); item forks are ruled now and only their sub-forks are asked at each phase (Q8). CLAUDE.md § Scope
governs unamended. The v6.1 gate record (R 6eb598361a), close rulings and audit are not re-opened.

**Target features:**
- **The integration warnings WR1-WR5:** `compare` defaults to the V61 ids (Q9); both seal checks kept,
  each proven load-bearing (Q10); FIG lines for the 14th seal code and exit 36 in the v6.2 packet (Q11);
  the line-neutral comment fix at `tests/v61_closing_packet.py:690` (Q12); a round-3 re-verification of
  Phase 50 to a new file (Q13).
- **Nyquist validation** of phases 48-51, Phase 47 recorded N/A, residuals at a developer checkpoint
  (Q14).
- **The SUMMARY metadata** back-filled by hand for the 27 v6.1 ids (Q15).
- **Routing:** the 41 CR5129* findings (grouped) and T-50-98 (singly) put to the gate as items (Q16);
  a v6.2-only `**Carried to the packet:**` guard (Q17).
- **The three Q19 extras:** the 13 expected failing ids diagnosed or re-ruled; the ROADMAP Phase 48
  "3 plans" line; NEXT/NEXT_NONE put to the developer again at the gate.
- **A closing blocking gate** over the governed six-shard suite at a frozen F. The developer rules on
  each carried item's outcome.

**Not in this milestone:** any new capability; any live run, live acquisition or run request; any
CLAUDE.md edit; push, merge, dispatch, activation, promotion or target mutation; editing the v6.1 gate
and packet modules beyond WR4. Phases 52-55 (Q18): 52 records, 53 code, 54 Nyquist, 55 gate.

</details>

<details>
<summary>v6.1 milestone goal and target features (shipped 2026-11-16 — click to expand)</summary>

## Current Milestone: v6.1 DEMO-4 Hardening

**Goal:** On fixtures only, fix the debt v6.0 carried forward, and end at a blocking gate where the
developer rules on each carried item's outcome.

**Authority.** The v6.1 start rulings (`.planning/v6.1-MILESTONE-START-RULINGS.md`, Q1-Q6, ce9c845473):
carried debt only, nothing new (Q1); fixture-only, with no run, no run request and nothing appended to
CLAUDE.md (Q2); end at a blocking gate (Q4); each carried item scoped by a read-only agent before
requirements, with design forks put to the developer (Q5). CLAUDE.md § Scope governs unamended. The
v6.0 gate record (R c89791251b), close rulings and audit are not re-opened; NEXT and NEXT_NONE stay
NOT YET RULED.

**Target features:**
- **The nine gate debt items** (CR45-W2, T-45-62, T-43-63, T-43-64, CR43-07, T-44-119, T-44-120,
  T-44-118, T-44-136) and the DEBT_ALL list, each ruled "Fix in the next milestone" at the v6.0 gate.
- **The close C4 items:** WR41-02 (request identity across URL spellings), WR44-03 (a FAILED seal
  beside a possibly valid package), CR45R3-W1 (retained-alias spellings) and integration warnings
  W1-W3. W4 is the developer's own uncommitted CLAUDE.md swap and is not agent work.
- **Nyquist validation** for the v6.0 phases, all seven partial at the close (C5).
- **A closing blocking gate.** The developer rules on each carried item's outcome.

**Not in this milestone:** any new capability; any live run, live acquisition or run request; any
CLAUDE.md edit; push, merge, dispatch, activation, promotion or target mutation. Which items become
requirements is scoped at requirements, and anything left out is recorded there. Phases continue from 47.

</details>

<details>
<summary>v6.0 milestone goal and target features (shipped 2026-11-04 — click to expand)</summary>

## Current Milestone: v6.0 DEMO-4 — Generalized Assessment Run Service

**Goal:** On fixtures only, turn the existing acquisition, collector, evaluator and package primitives into
one run-service transaction with a persistent, auditable run lifecycle, and end at a blocking gate.

**Authority.** The v6.0 start rulings (`.planning/v6.0-MILESTONE-START-RULINGS.md`, Q1-Q8, ba327723bc):
re-sharding is this milestone's first phase (Q1, the vehicle RS4 named in
`.planning/RESHARD-RULINGS-2026-10-13.md`); fixture-only, and the GATE-02 draft Scope amendment is not
appended (Q2); all four DEMO-4 parts built (Q3); a Python library with one CLI entry, no listener (Q4);
end at a blocking gate (Q6). CLAUDE.md § Scope governs unamended: no live run, live acquisition, push,
merge, dispatch, activation or promotion in any phase. The 2026-09-09 roadmap's DEMO-4 text is planning
context, not authority.

**Target features:**
- **Re-sharding first.** Six shards from the Phase 39 close-run timings (RS2, RS3), each measured under
  60 minutes, with a new measurement record; the pinned Phase 39 records are superseded by a stated
  decision, not edited.
- **Service contract and lifecycle.** One run-service contract and entry, as a library with one `-m`
  command and JSON output: plan validation, authority check, exact target/SHA binding, a persistent
  lifecycle, an immutable run manifest and per-control accounting.
- **Terminal blocked/failed records.** Every refused or failed run seals a complete terminal record; a
  missing source never disappears or becomes PASS/FAIL.
- **Idempotency, single-use and retry.** Duplicate requests create no duplicate side effects and cannot
  consume expired or already-consumed authority; safe retry/resume rules are stated and tested.
- **Live entry for the demo3 layer.** The 21-control layer wired to the existing v4.1 read-only GitHub
  transport (List A paths only), proven on recorded fixtures and never exercised live.
- **A closing blocking gate.** The developer reviews the service as built and decides what is next.

**Not in this milestone:** any live run or live acquisition; appending the GATE-02 draft amendment to
CLAUDE.md; a network listener or a new web dependency; AA4/Bluto runtime recovery; setting any EMS value;
push, merge, dispatch, activation, promotion or target mutation; DEMO-5..9. Phases continue from 40.

</details>

<details>
<summary>v5.0 milestone goal and target features (shipped 2026-10-13 — click to expand)</summary>

## Current Milestone: v5.0 DEMO-2+3 — Reusable Acquisition and Supported Control Execution

**Goal:** Make the approved 21-control profile's controls machine-evaluable end to end, on fixtures only;
extend the reusable acquisition to the four evidence classes v4.1 left without a seam; and end at a blocking
gate with a prepared request for a new one-run authorization, which the developer decides.

**Authority.** The v5.0 start rulings (`.planning/v5.0-MILESTONE-START-RULINGS.md`, Q1-Q9, 78af255e27):
AA4/Bluto recovery out (Q1); the 21-control profile approved in Phase 23 (Q2); all four classes -- service,
organizational, application, EMS (Q3); end at a gate with a run request, no run (Q4); W1 handled as a request
to EMS with unresolved applicability left UNRESOLVED (Q5); a maintenance phase first for the suite runtime
(Q6). CLAUDE.md § Scope governs unamended: no live run, live acquisition, push, merge, dispatch, activation or
promotion in any phase.

**Target features:**
- **Suite runtime first.** The governed full suite fits the 2-hour in-session limit (e.g. a deterministic
  split whose counts add up), recorded as the contract; no production behaviour changes.
- **Per-control evidence design** for each of the 21 controls -- Hayes proposals, never EMS authority.
- **Acquisition for the service, organizational, application and EMS classes** on the reusable seams,
  proven on recorded fixtures only.
- **Evaluator paths** for each of the 21 controls, or a recorded unsupported reason; the actual supported
  count is measured, never invented; artifact presence is never treated as effectiveness or compliance.
- **W1 request to EMS** for `not_applicable_rule`; no success criterion depends on EMS acting.
- **A closing blocking gate** with a prepared request for a new one-run authorization.

**Not in this milestone:** any live run or live acquisition; AA4/Bluto runtime recovery; setting any EMS
value; push, merge, dispatch, activation, promotion or target mutation; DEMO-4..9. Phases continue from 33.

</details>

<details>
<summary>v4.1 milestone goal and target features (shipped 2026-10-03 — click to expand)</summary>

## Current Milestone: v4.1 DEMO-1B — One-Run Acceptance

**Goal:** Assess the developer-named target once, live and read-only — `https://github.com/oscarmackjr-twg/RiskMVP`
at `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, under the approved 21-control profile and all six evidence
classes — into one local, non-promoted assessment package, and end at the DEMO-1 acceptance certification gate.

**Authority.** The target tuple, profile, classes, single-use authorization and Scope amendment were ruled at
Phase 27's closing review gate (`27-CHECKPOINT-DEMO1B-GATE.md`) and are not re-opened. The v4.1 start rulings
(`.planning/v4.1-MILESTONE-START-RULINGS.md`, Q1-Q5) add: diagnose audit W1 before anything live (Q1); leave
the four evidence classes without an acquisition seam UNSUPPORTED, disclosed (Q2); the authorization expires
at v4.1's close, used or not (Q3); the developer starts the run with `! <command>` and holds the credential
(Q4). The Scope amendment is appended to CLAUDE.md (§ Scope amendment — v4.1 DEMO-1B one-run acceptance).

**Target features:**
- **W1 diagnosis, fixture-only, ending at a blocking gate.** Every real run as built resolves all 21 controls
  UNSUPPORTED at applicability (v4.0 audit W1). Measure why for this target, and what within EMS authority
  could change it; Hayes sets no EMS value. The developer rules before the transport build and the run.
- **A live read-only GitHub transport** for the repository and platform providers, built and proven on
  fixtures and never exercised live before the run.
- **A blocking go/no-go checkpoint**, then the one authorized run, started by the developer, producing one
  local non-promoted package under `evidence/demo1a_runs/`.
- **DEMO-1 acceptance certification** — the developer's ruling on whether the run package meets the charter's
  acceptance criterion. Never a compliance conclusion about the target, never an aggregate score.

**Not in this milestone:** a second run; push, merge, workflow dispatch, binding activation, evidence
promotion or target mutation; acquisition seams for the service, organizational, application and EMS classes;
setting any EMS value; any live action before the go/no-go checkpoint; DEMO-2..9. Phases continue from 28.

</details>

<details>
<summary>v4.0 milestone goal and target features (shipped — click to expand)</summary>

## Current Milestone: v4.0 DEMO-1A — External Repository Assessment MVP: Build & Certification

**Goal:** Build and certify, on fixtures only, the first complete and repeatable EMS/Hayes
assessment transaction for a repository outside the EMS/Hayes development and certification
baseline. Stop at the human review gate, which alone can open DEMO-1B's one authorized acceptance run.

**Charter.** The developer's DEMO-1 description of 2026-09-15 is the governing charter. It is
recorded verbatim, with every start ruling, in `.planning/v4.0-MILESTONE-START-RULINGS.md`, and it
defines *DEMO-1: External Repository Assessment MVP*. Its acceptance criterion is that an
independently selected external codebase can be assessed end-to-end, with every control in the
declared scope accounted for and every machine conclusion traceable to authoritative EMS semantics
and retained evidence. That criterion is met only in DEMO-1B.

**Two authority domains, by developer ruling.**

- **DEMO-1A: Build & Certification. This milestone, v4.0.** Fixtures only. No live GitHub
  acquisition, no external assessment, no live assessment persistence. CLAUDE.md § Scope applies
  unchanged.
- **Human review gate, closing v4.0.** The developer names the target repository, its exact commit
  SHA and its owner approval, and approves the exact supported-control profile and evidence-source
  classes. The developer also issues a single-use run authorization and adopts any CLAUDE.md
  amendment that run needs. An agent may prepare the gate's packet; it may not rule.
- **DEMO-1B: One-Run Acceptance. v4.1, not opened.** Its bounds: the exact repository, commit SHA,
  supported-control profile and evidence-source classes; read-only GitHub API access; a local
  non-promoted assessment package; single-use authorization. It ends in DEMO-1 acceptance
  certification: the developer's ruling on the run package, not a compliance conclusion about the
  target.

**Target features:**

- **Read-only reconciliation of `origin/main` first.** Public `origin/main` (`ee9aa25545`) is not
  in this branch's history. It carries a synthetic-only WS1–WS10 new-repository onboarding MVP
  (identity, classification, a current applicability compiler, a frozen plan, evidence requests,
  checkout verification, a review queue, outcome, an evidence bundle and reassessment) with tests and
  schemas, plus tracked evaluator-registry and family code and `aa4_live_evaluator.py`. Its committed
  objects are read (`git show` only; no merge, checkout, fetch or cherry-pick) and classified for
  reuse against the charter before the contracts are frozen. Anything adopted is copied and scoped
  into new files with provenance.
- **Contracts first.** The target contract (repository identity bound to an exact SHA), the
  supported-control profile contract and the assessment-package contract, stopping for developer
  review before any implementation phase.
- **A supported-control profile derived from DEMO-0.** The ten eligibility conditions are mapped
  per control and a bounded candidate profile is proposed for developer approval. EMS-side gaps are
  written as requests to EMS governance, never set by Hayes. Controls without authority resolve
  `UNSUPPORTED` or `HUMAN_REVIEW`.
- **EMS classification and applicability resolution** for a declared target, from pinned EMS
  authority.
- **Read-only acquisition with provenance.** Repository and platform evidence routes, proven only
  against fixture repositories and recorded platform responses.
- **Deterministic collector and evaluator execution** over the profile, with fail-closed handling
  of missing, unsupported, conflicting and insufficient evidence.
- **The assessment package**, persisted for fixture runs only. It holds the run manifest, target and
  authority bindings, evidence records, per-control results, evaluator rationale, provenance,
  unresolved and human-review conditions, and known limitations.
- **One stable orchestration entry point** with machine-readable JSON output and deterministic replay.
- **A DEMO-1A certification package** prepared for the developer's review gate.

**Measured starting point: DEMO-0, accepted as recorded.** Measured from
`generated/demo/demo_0_control_support_matrix.json`:

- 0 of 80 controls are demo-eligible.
- Eligibility conditions 2, 4, 6, 7, 8, 9 and 10 are unmet for all 80.
- Condition 5 failed for 56 and is not demonstrated for 24.
- Condition 3 failed for 14, where the EMS catalog and the scope registry disagree.
- Every control names a collector and an evaluator, so evaluator code is not what is missing.
- The candidate v1_8 registry also yields 0.
- Condition 2 names target classification as a missing input.

**DEMO-0 scope limitation, disclosed 2026-09-15 (developer selection).** DEMO-0 reconciled this branch's
tree only. Two of its component statuses describe this branch, not public `origin/main`, which is
83 commits outside this branch's history: onboarding/current-policy applicability recorded as
`folded-into-sibling`, and `aa4_live_evaluator.py` recorded as `absent`. DEMO-0 stays accepted and
unchanged, and the acceptance is not re-opened. `origin/main`'s own onboarding inventory counts 46
supported and 34 unsupported controls against evaluator registry v1.10. That registry reads
`status: DRAFT`, `registry_state: CANDIDATE_FROZEN` there, and the inventory defines "supported" in
its own terms. Those figures sit beside DEMO-0's 0 of 80 and never correct it. Measurements and
rulings: `.planning/v4.0-MILESTONE-START-RULINGS.md` § Addendum (Q7-Q8).

**Explicitly not in scope.**

- **DEMO-1B and everything requiring a live run:** live GitHub acquisition, external assessment,
  live assessment persistence, and GitHub App use against any target. These are opened only as v4.1,
  after the review gate.
- **Naming, contacting or authorizing a target.** The developer does that at the gate.
  DiagramTelerikBlazor and every other roadmap-mentioned name stay unauthorized.
- **The charter's exclusions:** UI implementation, evidence promotion, target-repository mutation,
  unsupported-control inference, and compliance certification.
- **Changing EMS authority from this repository.** EMS-side gaps are requests, not edits
  (`AUTHORITY.md`).
- **Push, merge, or reuse of any prior authorization.** `AA4-BLUTO-ONE-RUN-002` stays expired and
  unused.
- **Merging, checking out, fetching or cherry-picking `origin/main`.** DEMO-1A reads its committed
  objects only; a merge stays unauthorized under CLAUDE.md § Scope (v4.0 start rulings Q7).
- **DEMO-2..9.**

</details>

<details>
<summary>v3.0 milestone goal and target features (shipped — click to expand)</summary>

**Shipped 2026-09-15.** This section is kept as v3.0's scoping record; see § Current State.

**Goal:** Determine exactly what the current EMS and Hayes-Verify sources actually support for a
future user-facing external-codebase demo — an exact, defensible capability ledger — and stop at the
human review gate.

**Governing specification.** `EMS-HAYES-DEMO-0-SPEC-1.0.0`, saved at the repository root as
`DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md`. The 2026-09-09
`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` is planning context and
**explicitly non-normative** — its own Part 04 says so, and its DEMO-0 conclusions must not be used
in place of current repository evidence.

**Target features:**

- **Authority resolution with exact identity** — record the Hayes commit and the EMS commit;
  distinguish published from candidate from activated; fail closed unless the authoritative control
  population is exactly 80 unique IDs `EMS-CTRL-001`..`EMS-CTRL-080`
- **The 80-control support matrix** — exactly one row per EMS control carrying all nineteen fields
  the spec § 5 names, classified against the nine-state machine-support vocabulary (§ 6), with
  `demo_eligible` gated on all ten conditions (§ 7). The demo-eligible count is an **output**, never
  a target: not 15, not 20, not 25, not 80
- **Generic execution-path reconciliation** — whether the current `hayes-verify evaluate` path uses
  real control-specific evaluator-registry bindings or still reaches bootstrap behavior, whether it
  collects sufficient real repository evidence, and whether it is fit for an external-codebase demo.
  Report the result; do **not** rewrite the CLI in this milestone
- **AA4 reuse matrix and runtime-gap status** — the fourteen AA4 components of § 9 classified
  `REUSE_AS_IS` / `GENERALIZE` / `REFERENCE_PATTERN_ONLY` / `SUPERSEDED` /
  `BLOCKED_PENDING_AUTHORITY` / `NOT_RELEVANT_TO_DEMO`, and the three named runtime gaps
  (authorization-aware launcher, mixed typed-source support, complete fail-closed blocked-run
  persistence) classified `RESOLVED` / `PARTIALLY_RESOLVED` / `UNRESOLVED` / `SUPERSEDED` from
  current repository evidence rather than from the September roadmap's conclusion
- **External-target eligibility criteria** — the criteria of § 11 written down. No target is
  authorized and no external repository is accessed. Telerik, PBCONNECT, Hometown and Bluto are not
  authorized by having appeared in roadmap material
- **Reconciliation tooling with its own tests** — exact 80-population, uniqueness, deterministic
  ordering, candidate authority not classified as published, an unsupported evaluator unable to
  reach `MACHINE_READY`, a missing evidence authority unable to reach `demo_eligible`, malformed and
  missing sources failing closed, and repeated runs over unchanged inputs semantically equivalent
- **The four artifacts, and the gate put rather than ruled** —
  `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` plus
  `generated/demo/demo_0_{control_support,component_reuse,runtime_gap}_matrix.json` and
  `demo_0_summary.json`, terminating at `NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW`

**EMS authority binding, decided 2026-09-09.** The EMS source is the sibling repository
`C:/temp/standars/ems`, pinned to its **committed objects at HEAD
`62a8955dc28d9458cd1167fad314926e057c31fc`** (branch
`feature/ems-aa3-archive-applicability-authority`; latest tag `ems-v0.6.0-wave2c`). Verified this
session: `registry/control_catalog.yaml` is clean at HEAD and carries exactly 80 unique control IDs,
`EMS-CTRL-001` through `EMS-CTRL-080`. That repository's working tree carries **116 dirty paths**,
among them eighteen untracked `registry/new_repository_onboarding_*_authority.json` files covering
precisely DEMO-0's subject matter — external-repository classification, applicability, evidence
authority, human-review authority. Those are recorded as **candidate, not published**: the spec
forbids treating a candidate artifact as published authority merely because it exists, and an
uncommitted working tree cannot supply the exact commit identity the spec requires or make the
determinism tests meaningful. The EMS repository is read only; nothing in it is modified.

**Two assumptions, stated rather than buried.**

1. **The Wave 2D evaluator registry is read, never modified.**
   `registry/wave2d_evaluator_registry_v1_8.json` is the artifact binding EMS controls to
   evaluators, so the reconciliation cannot see the control/evaluator relationship without reading
   it — even though Wave 2D work itself stays out of scope. Read-only, and its `_draft` variants are
   treated as candidate, not published. This is the same reference-not-create discipline v2.0
   established for the portfolio layer.
   *Amended 2026-09-11 (Phase 15, measured):* on `planning/aa4-d8-milestone`,
   `registry/wave2d_evaluator_registry_v1_8.json` is **untracked** -- present in the working tree,
   never committed on this branch -- and so is its `_v1_8_draft.json` variant. The committed
   evaluator registries here are v1, v1_1, v1_2 and v1_5 (with their publication specs); v1_5 is the
   highest committed version. Under AUTH-02's classifier an untracked source is not `PUBLISHED`, so
   the v1.8 binding this assumption names cannot serve as published authority on this branch. The
   authority record's hand-declared source ledger (`demo0_authority_record.CITED_SOURCE_PATHS`) cites
   the `_v1_8_draft.json` variant, which classifies `CANDIDATE` / `SOURCE_DRAFT_NAMED`, and does not
   cite `_v1_8.json` itself. The read-only discipline above is unchanged; what changes is that v1.8 is
   candidate, not published. See `phases/15-authority-resolution-discovery/15-08-SUMMARY.md` and
   `15-AUTHORITY-DECISIONS.md`.
2. **DEMO-0 deliverables land on `planning/aa4-d8-milestone`**, alongside the planning artifacts,
   because that is where every commit of the last three milestones has gone.

**`DEMO_0_STATUS = BLOCKED` is a legitimate terminal state.** The spec is explicit: do not fabricate
missing information to avoid it. A blocked reconciliation that names its exact blocking reason is a
successful milestone outcome; an unblocked one built on invented semantics is not.

**Explicitly not in scope.**

- **DEMO-1 and everything after it.** The spec's final line forbids continuing into DEMO-1 or
  implementing the external review product. The milestone stops at the human review gate.
- **Rewriting the generic CLI**, activating collectors, promoting evidence, publishing or approving
  authority, changing EMS controls or applicability, adding control IDs, or issuing any compliance
  conclusion — all prohibited by § 15, and all consistent with this project's standing scope
  constraint.
- **Executing a live assessment or accessing an external target.** Unchanged from every prior
  milestone: AA4 executions remain 0.
- **v2.1's carried debt** — the two permanently red tests, Phase 11's unevidenced
  `nyquist_compliant: false`, the systemic `T-<phase>-<n>` ID collisions, and the incomplete
  `14-UAT.md`. Recorded in STATE.md § Deferred Items; not swept into this milestone.

</details>

<details>
<summary>v2.1 milestone goal and target features (shipped — click to expand)</summary>


**Goal:** Discharge the debt v1.0 and v2.0 closed over — close the remaining fail-open paths, make
every control that *claims* to be enforced actually enforced, and give the lint and governance gates
the teeth they were assumed to have.

**Target features:**

- **Close the remaining fail-open asymmetry** — the coverage matrix and the certification gate agree
  on what a well-formed envelope is, in both directions, with a degradation test per field (v2.0
  audit GAP-1; verifier W-2's unreachable check-4 arm for ruby and cpp3)
- **Make two claimed-but-absent controls real** — `_REASON_PREFIX_BY_STREAM` genuinely cross-checked
  rather than merely commented as such, and IDENT-03's production wiring either built or its absence
  stated honestly in one place instead of contradicted across two (WARNING-1, GAP-2)
- **Make lint enforcement true** — E501 selected so the declared `line-length = 100` is actually
  enforced, the lines it surfaces fixed, and v1.0's W6 discharged (WR-07)
- **Close governance coverage** — Phase 7's missing `SECURITY.md`, W-3's two wrong `-k` counts, and
  the thin SUMMARY frontmatter; plus a *prepared, non-binding* CERT-03 recommendation
- **Triage and discharge v1.0's 11 remaining `tech_debt` items**, re-derived against the live tree
  rather than read from the v1.0 audit's deliberately un-retro-edited prose

**Why this milestone exists.** v2.0 shipped as `tech_debt` with the debt enumerated rather than
smoothed over, and its sharpest finding was not a missing control but a *present* one that could not
fail against the input that mattered. Three of those were fixed on 2026-09-03; the audit found more
of the same class the same day, in two independent places. This milestone is the follow-through.

**Explicitly not in scope.**

- **D7-02's anchor exposure stays declined.** Presented 2026-09-02 and declined; terminal under
  D3-29/D4-15 semantics, and Phase 9 shipped gates specifically against re-presenting a closed
  judgement. It remains recorded as a standing hazard in `ROADMAP.md`.
- **Ruling on CERT-03.** This milestone *prepares* the recommendation and puts the question. An
  agent may not rule and may not record a ruling that was not given.
- **D9-01..03.** Still blocked on the same four prerequisites, none inside this repository's power.

All five target features shipped. See
[`milestones/v2.1-ROADMAP.md`](./milestones/v2.1-ROADMAP.md).

</details>

<details>
<summary>v2.0 milestone goal and target features (shipped — click to expand)</summary>

**Goal:** A read-only federated assurance layer across the AA4, Ruby, and C++ streams that
references each stream's committed evidence rather than creating any, behind a distinct portfolio
certification gate.

**Target features:**

- Read-only evidence adapters per stream — AA4 (D8 closure record and authorization ledger), Ruby
  (the RB-6G closure chain), C++ (CPP3 closeout `b51c050f63`)
- Identity preservation — each stream's immutable target, authorization, reviewer, evidence, and
  certification carried through unchanged (PORT-02)
- Reference-not-create — the layer cites stream artifacts and never re-derives, re-runs, or
  re-certifies them (PORT-03)
- Technical coverage matrix and executive certification behind a distinct portfolio gate (PORT-04)

**Sequencing decision, 2026-09-01.** PORT-01..04 is re-sequenced **ahead of** D9-01..03. The prior
ordering (§ Out of Scope, "planned for after D9") parked the portfolio layer behind a gate this
repository cannot open: D9 rests on four prerequisites — a fresh attributable authorization, a
distinct reviewer identity, the reconstructed target tuple, and a provisioned secure-edit helper —
and v1.0's readiness declaration states that none of the four is inside this repository's power to
change. PORT has no technical dependency on D9: it is read-only, creates no evidence, and a layer
that cites AA4's `0 executions` and `BLOCKED` state is as valid as one citing a completed run. That
is what fail-closed federation means.

**Why it is buildable now.** All three evidence chains are in this repository's object store,
verified rather than assumed: `b51c050f63` ("Close CPP3 demonstration roadmap") resolves here and
carries `cpp3_roadmap_closeout_review.json`, and the Ruby governance chain (RB-6G15 → 6G16 → 6G17A
→ 6G17B → final closure) is in the same history. Federation here means reading committed objects,
not reaching across repositories.

**Hard boundary, carried from v1.0.** A CPP3 or RB-6G18 result is **not** AA4 authority, and the
closed Ruby and C++ streams are never reworked. The layer references; it never re-derives. PORT-02
is what enforces this.

All four target features shipped. See
[`milestones/v2.0-ROADMAP.md`](./milestones/v2.0-ROADMAP.md).

</details>

## Current State

**SHIPPED: v8.0 — DEMO-6 Review Console, 2026-12-19.** 6 phases (87, 88, 89, 90, 91, 92), 42 plans, 15/15
requirements ticked. A local browser console, `python -m hayes_verify.demo6_console_server` (stdlib `http.server`,
loopback only), serves the eight DEMO-6 screens over fixture stores only: runs start in a console-built sandbox root,
approvals are a separate console record, one Host, token and Origin gate covers every route, and every value is
escaped. The 11 read-model residue keys refuse with a code. The developer walked the journey (CLOSED 3/3). One
governed suite at FROZEN1 641da05b57 `FINDINGS 0`; Phase 92 disposed AUD80-1..6 (45 ids) and re-ran shards 3/4/6 at
FROZEN92 305ad58be9 `FINDINGS 0`. No run against a target, fetch, network access, push, merge, dispatch, activation or
promotion. Closed by hand under `.planning/v8.0-CLOSE-RULINGS.md` (C1-C6, 08c45dae2d); local annotated tag v8.0, not
pushed. Archive: `.planning/milestones/v8.0-ROADMAP.md`; audits `.planning/v8.0-MILESTONE-AUDIT.md` (15331968b0) and
`.planning/v8.0-MILESTONE-AUDIT-R2.md` (tech_debt, no gaps, d25f9273de). Carried, not fixed, to the next milestone:
CR92-WR-01 (an idle connection blocks Ctrl-C shutdown), CR92-WR-02 and CR92-IN-01..05 (C1). Noted at the close, not
carried: AUD80-4/5, walked-vs-shipped console bytes, shards 1/2/5 not re-run after Phase 92, and three record figures
(C2-C5). **No milestone is open**; start one with `/gsd-new-milestone`. CLAUDE.md § Scope stands for every later
milestone. The v8.0 opening section, `## Current Milestone: v8.0 DEMO-6 Review Console`, is history.

**SHIPPED: v7.2 — Carried-Debt Cleanup, 2026-12-16.** 3 phases (84, 85, 86), 36 plans, 11/11 requirements ticked.
Fixtures and records only: every item the v7.1 archive carried, 32 in-scope items, plus the 18 Phase 84 review
findings (CDFIX-04) and the 12 Phase 85 review items (R85-C1), disposed of: 62 rows, 35 FIXED with a named test or
check and 27 ACCEPTED by a recorded developer ruling. The forward recurrence check
`tests/test_planning_record_frontmatter.py` (a9caac1cb3) landed before the first phase-84 SUMMARY and gives 15 passed;
AUD71-1..4 are retired by ruling (R84-01..R84-04, `.planning/v7.2-RECORD-DEBT-RULINGS.md`). The developer ruled at two
blocking sittings (R84-01..R84-16, 93e438c85c; R86-01..R86-13, 25d5251c83). AUD71-5 is fixed and the dangling-link walk
and shard precheck are committed under `scripts/`; the demo5 read model and the real-render driver refuse malformed
input with a code; the 18 CDFIX-04 findings are fixed (Phase 85). CHECK86 and END72 succeed the frozen CHECK83 and
ENDCHK (Phase 86). The governed suite ran once: pass 1 at FROZEN1 732965c3af `FINDINGS 0` with shard-3 at 3686.40 s,
so the D86-05 pass 2 ran at FROZEN_R 3186ef00ca (max shard 2681.43 s); run rulings R86-E01..E03; classification
`FINDINGS 0` (2d751be9e0). The disposition table `.planning/v7.2-DISPOSITION.md` (7ba5036991) reads `ROWS 62`,
`EXTRA 6`, `PROBLEMS 0` under END72, with an uncounted § E of 43 carried ids. No run, fetch, network access, push,
merge, dispatch, activation or promotion. Closed by hand under `.planning/v7.2-CLOSE-RULINGS.md` (C1, C2 and C4,
411542f6d7; audit rulings C5-C9, 4e1ea657c7; C10, 1dbe536730); local annotated tag v7.2, not pushed. Archive:
`.planning/milestones/v7.2-ROADMAP.md`; audit `.planning/v7.2-MILESTONE-AUDIT.md` (tech_debt, no gaps, 6ad9815204).
Carried, not fixed, to the next milestone: R7-IN-01..06 and the 43 § E ids (C5), and the AUD72-2 read-model residue,
11 keys that still raise an uncoded KeyError, for a later demo5 hardening pass (C6), as the archive's Known Gaps at
Close lists them. Ruled at the close: the driver error form `error <stage>: <ExcType>` is ratified (C7); the Phase 86
SUMMARYs' `requirements-completed: []` is noted, with no backfill (C8); AUD72-5 (a)-(d) are accepted as disclosed
residuals (C9). The 14 audit-open items are noted in the close rulings only (C4). **No milestone is open**; start one
with `/gsd-new-milestone`. CLAUDE.md § Scope stands for every later milestone. The v7.2 opening section, `## Current
Milestone: v7.2 Carried-Debt Cleanup`, is history.

**SHIPPED: v7.1 — Post-Demo Cleanup, 2026-12-12.** 5 phases (79, 80, 81, 82, 83), 24 plans, 16/16 requirements
ticked. Fixtures and records only: every item the v7.0 archive carried, 65 in-scope rows, disposed of, each fixed
with a named test or check or accepted by a recorded developer ruling. The six-shard baseline ran at FROZEN1
4d73c2a404 before any source or test edit, and the end suite at FROZEN1 aa49d2aa72 (pass 1: 10050 nodes, 11 reds,
all pre-registered, CLASS83 `FINDINGS 0`). The developer ruled at two blocking sittings (R80-01..R80-40,
1f7073b217; R83-01..R83-33, 01cb9789e8). The demo5 read model, labels, report, schema and citations refuse
malformed input with a code (Phase 81); the real-render driver fails closed and the CR72 test gaps are closed (Phase
82). The disposition table `.planning/v7.1-DISPOSITION.md` (3cffbdfa5c) reads section A 31 FIXED / 33 ACCEPTED / 1
CLOSED and section B 14 FIXED / 23 ACCEPTED, with `ROWS 65`, `EXTRA 37`, `PROBLEMS 0` under the END check hardened
at 7257e33bc0. No run, fetch, network access, push, merge, dispatch, activation or promotion. Closed by hand under
`.planning/v7.1-CLOSE-RULINGS.md` (C1-C4, 39a68ee235; audit rulings C5-C11, eb9914fa33; C12, 1dea39ab3a); local annotated tag v7.1,
not pushed. Archive: `.planning/milestones/v7.1-ROADMAP.md`; audit `.planning/v7.1-MILESTONE-AUDIT.md` (tech_debt,
no gaps, 4f89b73e8c). Carried, not fixed, to the next milestone: AUD71-1..7 (C5-C11; AUD71-3 recorded only, AUD71-4
disclosed as errata), the Phase 83 review findings CR83-CR-03/04, CR83-WR-01/03/04, CR83-IN-01..05 and
CR83G-WR-01..03/IN-01..02 (R83-V01, R83-V04, R83-V05), and shard-3, which ran 3897.89 s at the end while the
manifest still records 3584.91 s (R83-E04), as the archive's Known Gaps at Close lists them. **No milestone is
open.** CLAUDE.md § Scope stands for every later milestone. The v7.1 opening section, `## Current Milestone: v7.1
Post-Demo Cleanup`, is history.

**SHIPPED: v7.0 — DEMO-5 Report Contract, 2026-12-08.** 4 phases (75, 76, 77, 78), 21 plans, 19/19 requirements
ticked. Fixtures plus one read-only real render: the synthetic-evidence disclosure appended under a test (b86df7507a;
14 of the 21 v6.7 controls cite only `fixture:synthetic` records, Q7 with the count corrected by Q11, so the opening
section's "13" below is superseded), the category table ruled by the developer at the blocking Phase 75 sitting
(2e09c94b37) before any renderer code, the ruled table as data, the closed results schema, the labels and the pure
read model (Phase 76), the Markdown report with citations, limitations, redaction and determinism (Phase 77), and
the one real render of the v6.7 store and retained set, read-only, to `C:/temp/v70-render/` outside the repository
(sha256 `6f4cffb1…9b16`, 68269 bytes, pinned at 96e20f5f7d). No run, fetch, network access, push, merge, dispatch,
activation or promotion. Closed by hand under `.planning/v7.0-CLOSE-RULINGS.md` (C1-C4, c9e9a368b1; audit rulings
C5-C7, 578ef2f656); local annotated tag v7.0, not pushed. Archive: `.planning/milestones/v7.0-ROADMAP.md`; audit
`.planning/v7.0-MILESTONE-AUDIT.md` (tech_debt, no gaps, 724ea002f8). Carried, not fixed, to the post-demo cleanup
milestone: the 31 carried rows of `.planning/v7.0-CLEANUP-LIST.md`, AUD70-1..4 (C5-C7; AUD70-4 noted only), the
v6.7 carries AUD67-1 and AUD67-3..6, CR72-CR-01/02 and CR72-WR-01..04/IN-01..08, the shard-3 reshard, and META-66
with the v6.6 Nyquist frontmatter, as the archive's Known Gaps at Close lists them; AUD67-2 is closed by b86df7507a
(R75-01a; C7). **No milestone is open.** CLAUDE.md § Scope stands for every later milestone. The v7.0 opening
section, `## Current Milestone: v7.0 DEMO-5 Report Contract`, is history.

**SHIPPED: v6.7 — RiskMVP One Live Run, 2026-12-06.** 6 phases (70, 71, 72, 73, 74, 74.1), 31 plans, 17/17
requirements ticked. **The one run happened:** the developer started it with `!` at 2026-12-06T23:52:55Z against RiskMVP
at `42aa362c`, holding the read-only credential, and it ended SEALED with exit 0 (package sha256 `71d59427…52a1f9`,
under the developer's local store root, not promoted). The consumption record `.planning/v6.7-RISKMVP-CONSUMPTION.json`
was committed alone (f71011899d) and the outcome record `74-OUTCOME.md` with its pinning test at 9adc0dde86. Before
it: the C8 fixes (RFIX-01..03) and the carried debt (RDEBT-01..04) on fixtures, the second-run refusal and the amended
package (RREC-01, RPKG-01), the full suite once (RREG-01), owner approval "Approve the amended package" (a14a0cf532),
wording "Adopt as shown" (f5da4c49c7), the CLAUDE.md v6.7 amendment appended after the 8091-B base (369a302be9), "Go"
(8fd3c67eee), and the inserted Phase 74.1 (`ci.yml` by exact path, D74.1-01). Authorization `RSA-V67-RISKMVP-42AA362C`
is consumed and expired, and no second run is authorized; `.planning/v6.7-MILESTONE-AUDIT.md` is also the designed
close marker that refuses any new fetch or run start. Closed by hand under `.planning/v6.7-CLOSE-RULINGS.md` (C1-C4,
98bc23c1b0; audit rulings C5-C8, 55fd8d4417); local annotated tag v6.7, not pushed. Archive:
`.planning/milestones/v6.7-ROADMAP.md`; audit `.planning/v6.7-MILESTONE-AUDIT.md` (tech_debt, no gaps, f21089eee2).
Carried, not fixed, to the post-demo cleanup milestone: CR72-CR-01/02 (S2), CR72-WR-01..04 and CR72-IN-01..08 (S3),
and AUD67-1..6 (C5-C8; AUD67-2 leaves `test_every_test_file_is_assigned_to_exactly_one_shard` red at HEAD), as the
archive's Known Gaps at Close lists them. **No milestone is open.** CLAUDE.md § Scope stands for every later milestone;
the v6.7 amendment applied to v6.7 only. The v6.7 opening section, `## Current Milestone: v6.7 RiskMVP One Live Run`,
is history.

**SHIPPED: v6.6 — EMS 2.0.3 Live Demo Readiness, 2026-12-04.** 6 phases (65, 65.1, 66, 67, 68, 69), 57 plans, 14/14
requirements ticked. Fixture-only, ending at the developer's go/no-go gate: **no run occurred in v6.6**, and CLAUDE.md
§ Scope is unamended (the one-run amendment exists only as drafted text). The carried debt is closed (FINISH_SEAL stop,
CR641-W1/W2, the 15 reds ruled per test); the request and a new approved profile pin only EMS 2.0.3 (1544dc1, the v2
path, blob e8637ed0aa), with the profile digest approved by the developer; a read-only fetch command proven on a
recorded opener feeds a retained set that seals offline; the four synthetic controls are labelled; and the run
package `docs/v66_run_package/` is drafted with nothing applied. Owner approval "Approve the run package"
(bc00f8ef1a) and go/no-go "Go" (24dbfe1c27). Closed by hand under `.planning/v6.6-CLOSE-RULINGS.md` (C1-C4,
f85ff14c75; audit rulings C5-C8, 9c9c4ff436); local annotated tag v6.6, not pushed. Archive:
`.planning/milestones/v6.6-ROADMAP.md`; audit `.planning/v6.6-MILESTONE-AUDIT.md` (tech_debt, no gaps). Carried, not
fixed: META-66 (C5), Nyquist frontmatter (C6), CR69-IN-01..07 with CR69-WR-01..04 (C7), and the rest of the archive's
Known Gaps at Close. Under C8 the approval and the Go stand for v6.6 as recorded; the run milestone must fix
CR69-WR-01/03/04 and ask owner approval of the amended package again before any run. No milestone is open next. A
later milestone may open for the one run, per the Go and C8; nothing is opened by this close. The v6.6 opening
section, `## Current Milestone: v6.6 EMS 2.0.3 Live Demo Readiness`, is history.

**SHIPPED: v6.5 — EMS 2.0.3 Wiring, 2026-11-26.** 4 phases (62, 63, 64, 64.1), 37 plans, 8/8 requirements ticked.
Fixture-only: no run was prepared or started, and CLAUDE.md § Scope is unamended. The run service now resolves
applicability from EMS 2.0.3 (1544dc1, the v2 path, blob e8637ed0aa) instead of the v1 authority at `62a8955`: the
offline `ems_v2_run_records` builder writes the 21 records in the existing 8-key form, re-derived byte-for-byte and
installed over `PINNED_APPLICABILITY_RECORDS.json`; the v1 bytes and the v1 citation are each refused by a named stop;
the profile `347364b8` is unchanged, with the profile/authority split recorded and tested; the not-wired gate admits
only the builder; and every changed output was ruled per file by the developer. Phase 64.1 closed the audit's A1
gap: a verify over a miscited applicability set seals FAILED and resume is BLOCKED. Closed by hand under
`.planning/v6.5-CLOSE-RULINGS.md` (C1-C4; d4f4d8d01f), with C3 "Close, carry as listed (Recommended)" and C4 "Note in
rulings only (Recommended)"; local annotated tag v6.5, not pushed. Archive: `.planning/milestones/v6.5-ROADMAP.md`;
audits `.planning/v6.5-MILESTONE-AUDIT.md` (round 1) and `.planning/v6.5-MILESTONE-AUDIT-R2.md` (round 2, tech_debt,
no gaps). Carried, not fixed: META-65, Nyquist frontmatter and FINISH_SEAL scope (R2-1..3), CR641-W1/W2 and I1-I4
(R641-E2), and the rest of the archive's Known Gaps at Close. Next milestone is undecided and nothing is opened. The
v6.5 opening section, `## Current Milestone: v6.5 EMS 2.0.3 Wiring`, is history.

**SHIPPED: v6.4 — EMS 2.0.3 Decision Reader, 2026-11-22.** 3 phases (59-61), 36 plans, 8/8 requirements
ticked. Fixture-only and new files only, except the R59-01 shard rows: no run was prepared or started, and CLAUDE.md
§ Scope is unamended. The developer's three EMS verify steps are on the record; the 2.0.3 authority is vendored
(blob e8637ed0aa) with a pin record under `docs/ems_v2/` declaring `1544dc19ba` the current Hayes applicability pin;
the RiskMVP `42aa362c` eight-fact record carries the developer's values; and a new decision reader with a committed
decision view over the 80 controls applies the three consumption rules. The v1 chain still keeps `62a8955` by design
(Q5), and the 2.0.3 reader is not wired in (Q8). Closed by hand under `.planning/v6.4-CLOSE-RULINGS.md` (C1-C4;
21c43436d8), with C3 META-64 "Close, carry it (Recommended)" and C4 "Close, carry as listed (Recommended)"; local
annotated tag v6.4, not pushed. Archive: `.planning/milestones/v6.4-ROADMAP.md`; audit
`.planning/v6.4-MILESTONE-AUDIT.md` (tech_debt, no gaps). Carried, not fixed: META-64 and the rest of the archive's
Known Gaps at Close. Next milestone is undecided and nothing is opened; whether or when the 2.0.3 reader is wired in
is not decided. The v6.4 opening paragraph below is history.

**OPENED: v6.4 — EMS 2.0.3 Decision Reader, 2026-11-20.** Started with
`/gsd-new-milestone v6.4` under the EMS-2.0.3 re-pin rulings (E1-E3, aca959a35f; E4-E5, b3246a3762;
E4 supersedes E3) and the v6.4 start rulings (Q1-Q4, c5f4072703; Q5-Q12, 5739ec097e; Q13,
deda78fbbe; all asked 2026-11-20). Fixture-only (Q1) and new files only (Q9); CLAUDE.md is unedited and
§ Scope unamended. No run is prepared or started, and no pin moves until the developer's three EMS
verify steps print PASS (E1, E5). Phases 59-61. The v6.3 paragraph below ("Next milestone is undecided
and nothing is opened") is left as written because it was true when made.

**SHIPPED: v6.3 — DEMO-4 Record Closure, 2026-11-20.** 3 phases (56-58), 21 plans, 6/6 requirements
ticked. Records-only and fixture-only: no `src/`, `schemas/`, `tests/` or `scripts/` file changed, no run was
prepared or started, CLAUDE.md § Scope is unamended and CLAUDE.md is byte-unchanged in HEAD. The four items v6.2
carried (C5, C7, C8, C9) and the Q13 disclosure are closed: the 55-07/08/09 SUMMARYs, the ROADMAP lines, Nyquist
for 52/53/55 (16 residual rows ruled by the developer), and passed round-2 re-verifications of 52, 53 and 55 in
the Phase 58 directory. Closed by hand under `.planning/v6.3-CLOSE-RULINGS.md` (C1-C4; df1d4aaa43), with C3
META-57 "Close, carry it (Recommended)" and C4 NYQ-56 "Accept as recorded (Recommended)"; local annotated tag
v6.3, not pushed. Archive: `.planning/milestones/v6.3-ROADMAP.md`; audit `.planning/v6.3-MILESTONE-AUDIT.md`
(tech_debt, no gaps). Carried, not fixed: META-57 and the rest of the archive's Known Gaps at Close. The EMS
2.0.3 re-pin notice is outside v6.3 and not applied. Next milestone is undecided and nothing is opened. The
v6.3 opening paragraph below is history.

**OPENED: v6.3 — DEMO-4 Record Closure, 2026-11-19.** Started with `/gsd-new-milestone`
under the v6.3 start rulings (Q1-Q5, ab0070c640; Q6-Q13, 17ece36e2e; Q14, c34a3aba2d; all asked
2026-11-19). Carried v6.2 debt only (C5, C7, C8, C9) plus the Q13 disclosure; fixture-only and
records-only; CLAUDE.md is unedited. No run is prepared or started. Phases 56-58. The v6.2 paragraph
below ("Next milestone is undecided and nothing is opened") is left as written because it was true
when made.

**SHIPPED: v6.2 — DEMO-4 Debt Closure, 2026-11-19.** 4 phases (52-55), 28 plans, 14/14 requirements
ticked. Fixture-only throughout: no run was prepared or started and no run request was made, CLAUDE.md
§ Scope is unamended, CLAUDE.md is byte-unchanged in HEAD since the v6.1 opening commit 1e84ed5e89, and
no `src/` or `schemas/` file changed. The carried v6.1 debt was fixed, recorded or ruled item by item;
the 13 expected failing ids were settled to nine (R53-08 "Confirm the nine"), and the governed six-shard
suite at F 1d72f59bc3 failed exactly those 9 (shard-6 over the ceiling, ruled RUN_CEILING). The closing
gate was performed by the developer (R 1ec1ad6674): the 14 outcome items "Accept the outcome as
recorded"; the 24 picks "Ratify"; NEXT and NEXT_NONE kept. Closed by hand under
`.planning/v6.2-CLOSE-RULINGS.md` (C1-C10; 1451034f34, d1d56936fe), with C4 "Judged at its phase end",
C6 "Ratify the reading", C10 "Accept as recorded" and C5, C7, C8, C9 "Close, carry it"; local annotated
tag v6.2, not pushed. Archive: `.planning/milestones/v6.2-ROADMAP.md`; audit
`.planning/v6.2-MILESTONE-AUDIT.md` (tech_debt, no gaps). Carried, not fixed: META-55, VER-STATUS,
NYQ-V62, ROADMAP-54-PLANS, and the rest of the archive's Known Gaps at Close; the gate check reads
PROBLEMS 1 at HEAD and is judged at R. Next milestone is undecided and nothing is opened. The v6.2
opening paragraph below is history.

**OPENED: v6.2 — DEMO-4 Debt Closure, 2026-11-17.** Started with `/gsd-new-milestone` under the
v6.2 start rulings (Q1-Q5 asked 2026-11-16, 8e8c6c0773; Q6-Q20 asked 2026-11-17, 0a30aa7bbe and
0f44a69211). Carried v6.1 debt only, plus the three Q19 extras; fixture-only; CLAUDE.md is unedited. No
run is prepared or started. The v6.1 paragraph below ("Next milestone is not defined and nothing is
opened") is left as written because it was true when made.

**SHIPPED: v6.1 — DEMO-4 Hardening, 2026-11-16.** 5 phases (47-51), 80 plans, 31/31 requirements
ticked. Fixture-only throughout: no run was prepared or started and no run request was made, CLAUDE.md
§ Scope is unamended, and CLAUDE.md is byte-unchanged in HEAD since the opening commit 1e84ed5e89. The
carried v6.0 debt was fixed, recorded or ruled item by item; the 13 expected failures were all kept by
ruling, and the governed six-shard suite at F efbbf7884c failed exactly those 13. The closing gate was
performed by the developer (R 6eb598361a): the 17 outcome items "Accept the outcome as recorded"; the
8 Q11 picks "Ratify". Closed by hand under `.planning/v6.1-CLOSE-RULINGS.md` (C1-C5; 4fc73f5cbc,
2b2fbeb085), with C4 "Accept the 14 ids now" and C5 "Close, carry them"; local annotated tag v6.1, not
pushed. Archive: `.planning/milestones/v6.1-ROADMAP.md`; audit `.planning/v6.1-MILESTONE-AUDIT.md`
(tech_debt, no gaps). Carried, not fixed: WR1-WR5, Nyquist (47 missing, 48-51 partial), the SUMMARY
metadata for 27 ids, the 41 CR5129* findings and T-50-98 not routed to the gate, the 13 expected
failing ids, and the rest of the archive's Known Gaps at Close. Next milestone is not defined and
nothing is opened. The v6.1 opening paragraph below is history.

**OPENED: v6.1 — DEMO-4 Hardening, 2026-11-04.** Started with
`/gsd-new-milestone 6.1` under the v6.1 start rulings (ce9c845473). Carried v6.0 debt only;
fixture-only; CLAUDE.md is unedited. No run is prepared or started. The v6.0 paragraph below
("Next milestone is not defined and nothing is opened") is left as written because it was true
when made.

**SHIPPED: v6.0 — DEMO-4: Generalized Assessment Run Service, 2026-11-04.** 7 phases (40-46), 77
plans, 31/31 requirements ticked. Fixture-only throughout: no run was prepared or started, CLAUDE.md
§ Scope is unamended, and CLAUDE.md is byte-unchanged in HEAD since the opening commit ba327723bc. The
run service is a library with one `-m` command, proven on fixtures and on recorded synthetic responses
(R45-03). The closing gate was performed by the developer (R c89791251b): ACCEPT "Accept as built"; the
nine debt items and DEBT_ALL "Fix in the next milestone"; NEXT and NEXT_NONE both selected, so both stay
NOT YET RULED (the orchestrator's interpretation of R46-01). Closed by hand under
`.planning/v6.0-CLOSE-RULINGS.md` (C1-C5; 064b01f908, 5268b84527). Archive:
`.planning/milestones/v6.0-ROADMAP.md`; audit `.planning/v6.0-MILESTONE-AUDIT.md` (tech_debt, no
blockers). Carried, not fixed: the gate's debt, the seven C4 items, Nyquist 7 partial (C5), the 13
known failing ids, and the rest of the archive's Known Gaps at Close. Next milestone is not defined and
nothing is opened. The v6.0 opening paragraph below is history.

**OPENED: v6.0 — DEMO-4: Generalized Assessment Run Service, 2026-10-13.** Started with
`/gsd-new-milestone DEMO-4` under the v6.0 start rulings (ba327723bc). Fixture-only; CLAUDE.md is
unedited and the GATE-02 draft amendment is not appended. Re-sharding to six shards is the first phase.
No run is prepared or started. The v5.0 paragraph below ("Next milestone is not defined and nothing is
opened") is left as written because it was true when made.

**SHIPPED: v5.0 — DEMO-2+3: Reusable Acquisition and Supported Control Execution, 2026-10-13.** 7
phases (33-39), 75 plans, 25/25 requirements ticked. Fixture-only throughout: no run was prepared or
started, and CLAUDE.md § Scope is unamended. GATE-02 was performed by the developer (R d667f67bda), a
decision whether to request a new authorization. The Phase 39 debt acceptance checkpoint was performed
by the developer (R39 ac4940634d: six groups "Accept", G2 "Not ruling now"), followed by three rulings
(cbdfe24f31): "Accept the five", "Counts as met", "Carry as recorded". Closed by hand under
`.planning/v5.0-CLOSE-RULINGS.md` (8dd3b32485). Archive: `.planning/milestones/v5.0-ROADMAP.md`; audits
`.planning/v5.0-MILESTONE-AUDIT.md` and `.planning/v5.0-MILESTONE-AUDIT-R2.md` (both tech_debt; R2 holds
64 items, carried as it states them). Carried, not fixed: Phase 39 validation partial, eleven known
failing tests, every shard over the 3600 s re-sharding threshold, and the rest of the archive's Known
Gaps at Close. Next milestone is not defined and nothing is opened. The v5.0 in-progress state below
is history.

**v5.0 in progress: Phase 37 (Fixture End-to-End Package) complete, 2026-10-10.** One entry,
`src/hayes_verify/demo3_fixture_run.py`, runs all 21 controls through acquisition, collectors and
evaluators over a recorded fixture and seals one document; `fixture_package_launcher.py` is the
`-m` command that supplies real EMS applicability and nothing else.
- Under real EMS authority the package reads 21 of 21 not applicable, rule absent (live-reachable
  0/21). Under the test-only seam a separate artifact, never called a package, reads 10 PASS, 6
  HUMAN_REVIEW_REQUIRED and 5 UNSUPPORTED on the clean fixture (fixture-evaluable 16/21).
- Both documents are committed goldens that a second process reproduces byte for byte. The
  comparison record `docs/demo3/FIXTURE_RUN_COMPARISON.json` agrees with the post-criteria
  pre-registration on all 21 controls and reports the known difference from the Phase 34 record
  (0 against 16). It carries four pinned limitation codes and no score or compliance claim.
- The close review found two Criticals, both reproduced and closed by gap plan 37-10: a share
  spelling that bypassed the protected-tree check, and a git replace ref accepted as the pinned EMS
  authority. Open with the developer: eight carried Warnings, the entry and launcher being
  Windows-only after the fix, one new test with no observed failing run, and the certified git
  reader still honouring replace refs (`37-VERIFICATION.md`, `37-EXECUTION-RULINGS.md`).
- Fixture-only. No live run, network, credential or GitHub access.
- EVAL-04 validated in Phase 37. EVAL-01..03 were completed in Phase 36, which has no block here.
  Next: Phase 38, which ends at the blocking GATE-02 checkpoint.

**Phase 35 (Acquisition for the Four Classes) complete, 2026-10-07.** Two pure
modules, `src/hayes_verify/demo2_supplied_artifact_seam.py` and `demo2_evidence_acquisition.py`, add
the supplied-artifact seam for the service, organizational, application and EMS classes.
- The seam ingests a digest-bound artifact with closed provenance. It keeps only two facts about the
  bytes, never the bytes themselves (R35-G9). It discloses the evidence-authority comparison rather
  than remapping the class.
- A six-class orchestrator keeps SOURCE_UNAVAILABLE, ACQUISITION_INCOMPLETE and EVIDENCE_MISSING
  distinct. It never raises for any seam answer, and its output is bound to the closed schema
  `docs/demo3/ACQUISITION_OUTPUT.schema.json` that Phase 36 consumes.
- Proven on recorded fixtures only. The demo1a and demo1b orchestrators are byte-stable.
- Four review rounds and seven gap plans, under developer rulings R35-G1..G10 (`35-GAP-RULINGS.md`).
- ACQ-01..05 validated in Phase 35.

**Phase 34 (Per-Control Evidence Design, W1 Request & Blocking Design Ruling) complete,
2026-10-05.** The 21-row Hayes-proposal design record (`docs/demo3/PER_CONTROL_DESIGN_RECORD.json`,
frozen at sha256 `275c8f5c…`), the pure derivation `src/hayes_verify/demo3_support_derivation.py`, the
W1 request to EMS for `not_applicable_rule` (filed NOT_TRANSMITTED; transmitting it is the developer's
act) and the field-length measurement are committed. DESIGN-03 was ruled by the developer at the
orchestrator's own AskUserQuestion (ruling-record commit `01bd6f1720`): SEAM admitted, criteria
developer-ruled, no-criterion outcome UNSUPPORTED, six-token vocabulary, presence-only counted,
EMS evidence as a supplied artifact, CTRL-033 UNSUPPORTED by design. The pre-registered expected counts
are fixture-evaluable 0/21 and live-reachable 0/21, so Phase 36 checks a control only once its
criterion is developer-ruled. DESIGN-01..04 and W1-01/02 validated in Phase 34. Next: Phase 35.

**Phase 33 (Governed Suite Runtime) complete, 2026-10-04.** The governed full suite now
runs as three serial shards from the committed manifest `tests/suite_shards.json` (2375 / 2322 / 2424 s,
each under the 60-minute ceiling), proven the same suite as one unsharded run node id for node id
(`.planning/suite-runtime/SUITE-SHARD-RUN-RECORD.md`). SUITE-01..03 validated in Phase 33. Next: Phase 34.

**SHIPPED: v4.1 — DEMO-1B: One-Run Acceptance, 2026-10-03.** 5 phases (28-32), 35 plans, 20/20
requirements. The one authorized run was made and consumed; the sealed package replays byte-identically;
the developer ruled ACCEPTANCE "Meets" at the blocking gate (R fc2ac0c888) and the acceptance record reads
`ACCEPTED` (a ruling on the run package, not a conclusion about the target). Archive:
`.planning/milestones/v4.1-ROADMAP.md`; audit `.planning/v4.1-MILESTONE-AUDIT.md` (tech_debt). The one-run
authorization is consumed and expired; CLAUDE.md § Scope governs every later milestone. Next milestone is
not opened. The v4.1-opened state below is history.

**OPENED: v4.1 — DEMO-1B: One-Run Acceptance, 2026-09-27.** Started with
`/gsd-new-milestone 4.1 DEMO-1B` under the Phase 27 gate rulings and the v4.1 start rulings; the Scope
amendment is appended to CLAUDE.md. No run has started and the authorization is unconsumed. The v4.0
paragraph below ("v4.1 ... is not opened") is left as written because it was true when made.

**SHIPPED: v4.0 — DEMO-1A: External Repository Assessment MVP: Build & Certification, 2026-09-27.**
8 phases (20-27), 98 plans, 38/38 requirements; certified as a build record on fixtures only and stopped at the
closing review gate, all 13 items ruled by the developer. Archive: `.planning/milestones/v4.0-ROADMAP.md`; audit
`.planning/v4.0-MILESTONE-AUDIT.md` (tech_debt, carried W1-W5). Next: v4.1 DEMO-1B (one-run acceptance) is not
opened; opening it needs `/gsd-new-milestone` and the adopted CLAUDE.md Scope amendment. The v3.0 state below is history.

**SHIPPED: v3.0 — DEMO-0: Current Authority and Supported-Control Reconciliation, 2026-09-15.** 5
phases (15–19), 66 plans, 431 commits since `v2.1`. All 23 requirements satisfied; EXEC-02 carries a
disclosed substitution the developer ruled adequate. Every phase carries a `SECURITY.md` with
`threats_open: 0` (546 threats registered) and a validated `VALIDATION.md`. Milestone audit:
`tech_debt`. Closed as `override_closeout`: phases 15–18 carry stale verification digests by
developer choice (Q5, Q8). Archive: `.planning/milestones/v3.0-ROADMAP.md`.

Delivered: an exact, defensible capability ledger, measured from committed objects. The terminal
record reads `DEMO_0_STATUS = BLOCKED` / `LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, with 80 of 80 controls
reconciled, 0 demo-eligible, `generic_cli_demo_ready = false`, `external_target_class = BLOCKED`, 5 of
14 AA4 components reusable, and 2 of 3 runtime gaps open. The developer performed
`HUMAN_DEMO_0_RECONCILIATION_REVIEW` on 2026-09-15 and accepted the BLOCKED record.

**Carried, honestly rather than quietly:** GC-WR-01..03 as disclosed debt by developer selection;
`nyquist_compliant: false` for phases 15, 17 and 19; `17-REVIEW.md`'s seven undispositioned warnings;
five Phase 15 threat rows open at `low` by ruling; the two D2 red tests; and `14-UAT.md`. See STATE.md
§ Deferred Items and `milestones/v3.0-ROADMAP.md` § *Milestone Summary*.

**Next milestone: not defined.** Nothing beyond DEMO-0 is authorized (spec § 18; CLAUDE.md scope).
DEMO-1 would consume an acceptance of scope that DEMO-0's review does not give.

*Superseded the same day:* the developer started v4.0 (DEMO-1A) with `/gsd-new-milestone 4.0 DEMO-1`
and the rulings in `.planning/v4.0-MILESTONE-START-RULINGS.md`. That authorizes planning and a
fixture-only build of DEMO-1A. It authorizes no target, no live run and no DEMO-1B. The paragraph
above is left as written because it was true when made.

**SHIPPED: v2.1 — Maintenance/Cleanup, 2026-09-09.** 6 phases (10, 11, 12, 13, 13.1, 14), 65 plans,
391 commits since `v2.0`. All 15 requirements satisfied and independently verified; every phase
carries a `VERIFICATION.md` reading `passed` and a `SECURITY.md` with `threats_open: 0` (658 threats
registered). Milestone audit: `passed`. Archive: `.planning/milestones/v2.1-ROADMAP.md`.

Delivered: the v1.0 fail-open asymmetry closed, two claimed-but-absent controls made real, lint
enforcement made true against a measured 234-violation baseline, governance coverage completed, and
v1.0's ten remaining `tech_debt` items triaged to zero pending. Phase 13.1 additionally made both
floating evidence anchors durable under a dated developer authorisation — the only repository
mutation in the milestone.

**Carried into the next milestone, honestly rather than quietly:** two permanently red tests under
the developer's D2 acceptance (`xfail`/`skip` deliberately refused); Phase 11's `nyquist_compliant`
reverted to `false` and unevidenced, needing an amended condition plus a fresh full-suite budget;
systemic threat-ID collisions such that **`T-<phase>-<n>` is not a key in this repository**; and an
incomplete `14-UAT.md`. See STATE.md § Deferred Items and `milestones/v2.1-ROADMAP.md` §
*Milestone Summary*.

**The milestone's transferable lesson**, recorded because it recurred five times in six phases: a
cited enforcing check must actually enforce, and *"nothing failed"* is not evidence that it does.
The security audit at close found 13 threat rows naming mechanisms that did not enforce what they
claimed — five citing a gate hard-pinned to a different phase entirely — and in every single case the
underlying invariant held anyway. That is exactly why they survived undetected.

<details>
<summary>Previous — v2.1 in flight (superseded 2026-09-09)</summary>

**In flight: v2.1 — Maintenance/Cleanup.** Phase 10 (Envelope Boundary Agreement) completed
2026-09-04, discharging BOUNDARY-01..03: the coverage matrix and the certification gate now agree
in both directions on what a well-formed envelope is, and check 4's arm is proven unreachable for
ruby and cpp3 by a named test rather than by two `==` pins and a comment. 10 plans; the first
verification pass returned `gaps_found` and five gap-closure plans (10-06..10-10) closed it, with
re-verification `passed` at 11/11 must-haves. Suite **1263 passed, 0 failed**.

The phase's own lesson is a narrower restatement of v2.0's: nine of the fourteen round-1 review
findings were prose asserting a control the mechanism beneath it did not provide — a docstring
claiming "provably no second path", a comment claiming a helper could not be added invisibly, a
per-module allowlist whose consumer flattened the direction away. Every one read exactly like a
control. Phases 11–14 remain open; Phase 10 carries no `SECURITY.md`, which Phase 13 is scoped to
address across all phases.

</details>

**Shipped: v2.0 — Portfolio Convergence (2026-09-03).** 3 phases, 24 plans, 41 tasks, 14/14
requirements, discharging anchors PORT-01..04. A read-only federated assurance layer now reads all
three streams from committed Git objects and decides, fail-closed, whether the portfolio can be
recommended for certification — without ever recording a ruling. 8 new modules and 4 new schemas;
the five pure ones carry a transitive import closure of exactly `{__future__, typing}`.

Suite: **1184 passed, 0 failed, 0 skipped**. Audit status `tech_debt` — every requirement met, no
blockers, debt enumerated rather than smoothed over.

The milestone's sharpest lesson is recorded in
[`phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md`](./phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md)
Finding 1: the certification gate's trust boundary *was* correctly identified in the threat model,
*did* carry a named and passing control, and still leaked three fail-open paths — because "never
raises" and "fails closed" are different properties and only the first was tested. Two independent
gates (goal verification, 15/15; the review's own six malformed shapes) both passed the defective
code. Found by code review, reproduced by hand, fixed the same day.

**Shipped: v1.0 — AA4 D8 Implementation & Readiness (2026-09-01).** 6 phases, 53 plans, 114 tasks,
33/33 requirements. The four approved static-only modules exist, the D8 gate is closed by a written
implementation review and a corrected readiness declaration, and a fresh one-run authorization is
now *requestable* — which was the milestone's entire purpose. Suite at close: 765 passed
(778 at `v1.0.1`).

**Next milestone: not yet defined.** See § Current Milestone above for the two named candidates.

<details>
<summary>v1.0 milestone goal and target features (shipped — click to expand)</summary>

**Goal:** Build the approved static-only AA4 implementation scope and close the
D8 capability/readiness gate, so a fresh attributable one-run authorization
becomes requestable.

**Target features:**
- `aa4_github_app_launcher.py` — dedicated GitHub App launcher for the scoped installation
- `aa4_live_runtime.py` — CTRL-039 live environment source plus a frozen local binding object
- `aa4_real_evidence.py` — real-evidence acquisition surface, static/fixture-driven
- `aa4_run_orchestration.py` — orchestration that can seal a complete blocked run
- Fixture test suites for all four modules, no network
- Implementation review and corrected readiness — the D8 gate itself

All six shipped. See [`milestones/v1.0-ROADMAP.md`](./milestones/v1.0-ROADMAP.md).

</details>

## Requirements

### Validated

<!-- Shipped and confirmed valuable. -->

- ✓ CTRL-039 distinct-reviewer gate closed — `jo2082` provisioned and approved AA4 PRs #38–#45
- ✓ Client binding, readiness, D6/D7 templates, D8 capability reconciliation, recovery contract, and implementation-scope correction merged (PRs #38–#45)
- ✓ Evaluator/collector engine, contracts, provenance, and Wave 2D evaluator registry (pre-existing, unrelated to AA4 scope)
- ✓ Dedicated GitHub App launcher for App `4738698` / installation `157004879` — v1.0 (LAUNCH-01..06)
- ✓ CTRL-039 live environment source and frozen local binding object — v1.0 (RUNTIME-01..06)
- ✓ Real-evidence acquisition surface within the GET-only collector constraint — v1.0 (EVIDENCE-01..06)
- ✓ Run orchestration able to seal a complete blocked run — v1.0 (ORCH-01..06)
- ✓ Fixture tests for every new module, proven offline — v1.0 (TEST-01..04)
- ✓ Implementation review and corrected readiness closing D8 — v1.0 (GATE-01..05)
- ✓ Read-only federated assurance layer across AA4, Ruby, and C++ — v2.0 (PORT-01, via ADAPT-01..05)
- ✓ Each stream's immutable target, authorization, reviewer, evidence, and certification preserved
  unchanged — v2.0 (PORT-02, via IDENT-01..03)
- ✓ The layer references stream evidence and approvals rather than creating them — v2.0 (PORT-03,
  via REF-01..03), proven by an 18-object byte-identity comparison bracketing a real full-layer run
- ✓ Technical coverage matrix and certification behind a distinct portfolio gate — v2.0 (PORT-04,
  via CERT-01..03)
- ✓ Envelope boundary agreement in both directions, check-4's arm proven unreachable by a named
  test — v2.1 (BOUNDARY-01..03)
- ✓ Two claimed-but-absent controls made real; no phantom gate remains in the phase, confirmed by
  AST resolution of 62 of 63 mitigations — v2.1 (CONTROL-01..03)
- ✓ Lint enforcement made true rather than asserted, against a measured baseline of 234 E501
  violations across 53 tracked files — v2.1 (LINT-01..03)
- ✓ Governance coverage complete, six CRITICAL fail-opens closed each with a control observed RED
  first — v2.1 (GOV-01..04)
- ✓ v1.0's ten remaining `tech_debt` items triaged: 19 rows, zero pending — v2.1 (DEBT-01/02)
- ✓ Every phase in the project carries a `SECURITY.md` with `threats_open: 0` — v2.1 (the standard
  GOV-01 argued for, finally applied to the milestone that argued it)
- ✓ Generic execution path reconciled against the six § 8 questions, each answer carrying a
  resolving citation — v3.0 (EXEC-01, Phase 17)
- ✓ A single explicit demo-readiness conclusion with its minimum integration gap, the CLI not
  rewritten — v3.0 (EXEC-02, Phase 17). Ticked **with a disclosed substitution**: the tracked
  closure's byte-identity is proven (`git diff --quiet` against the `v2.1` blob, exit 0), but the
  evaluator registry and family modules are untracked, so no committed pre-milestone state exists
  to compare against. A SHA-256 snapshot at `735d7fc7` with `pre_milestone_identity: UNRESOLVED`
  and the named `--manifest-check` stands in its place, and the developer ruled `pass` on that
  substitution's adequacy in `17-UAT.md` test 1. Not a literal satisfaction of the clause
- ✓ The eight § 11 external-target eligibility criteria written down, nothing external contacted,
  the four roadmap names recorded as not authorized — v3.0 (TGT-01, Phase 17)
- ✓ All fourteen § 9 AA4 components classified against the six-state reuse vocabulary, every row
  carrying a cited source path and evidence, an uncited row refused by the writer — v3.0 (REUSE-01,
  Phase 18). Measured: 3 `REUSE_AS_IS`, 2 `GENERALIZE`, 4 `REFERENCE_PATTERN_ONLY`, 5
  `BLOCKED_PENDING_AUTHORITY`
- ✓ The three named runtime gaps statused from current repository evidence over a yardstick
  pre-registered at `c548e0769c` (digest `14dbab78`, unchanged since), no status citing the September
  roadmap, no correction implemented — v3.0 (REUSE-02, Phase 18). Measured: launcher
  `PARTIALLY_RESOLVED`, mixed typed-source `RESOLVED`, blocked-run persistence `PARTIALLY_RESOLVED`
  (capped by the unperformed D4-15 ruling)
- ✓ No AA4 candidate or proposed artifact classified as published authority, asserted through
  AUTH-02's own classifier; all five AA4 candidate-surface members carry `authority_admitted: false`
  — v3.0 (REUSE-03, Phase 18)
- ✓ Both repository identities resolved from Git, published / candidate / activated authority
  distinguished at every cited source, and the 80-control population gate failing closed on every
  malformed shape — v3.0 (AUTH-02..04, Phase 15)
- ✓ One row per EMS control with all nineteen fields, nine-state classification, and `demo_eligible`
  derived from all ten conditions — measured 0 of 80 — v3.0 (CTRL-01..06, Phase 16)
- ✓ Hayes and EMS commits, EMS branch, latest tag and dirty-path count carried in `demo_0_summary.json`
  and report § 1, resolved from Git at build — v3.0 (AUTH-01, Phase 19; carried from Phase 15 by
  developer ruling)
- ✓ The report and the four JSON artifacts at the spec § 13 paths, every report claim resolving to its
  source, and the terminal state recorded with the human gate reached and not performed — v3.0
  (OUT-01..04, Phase 19)
- ✓ Deterministic output, fail-closed refusal of malformed and missing inputs observed RED first, and a
  full suite no smaller and no less green than the v2.1 baseline beyond the accepted D2 residual — v3.0
  (TEST-01..03, Phase 19)

*Record-keeping note, 2026-09-12:* Phase 15's `AUTH-02..04` and Phase 16's `CTRL-01..06` are marked
`Complete` in `REQUIREMENTS.md`'s Traceability table but were never transcribed into this Validated
list by their own transitions. They are not restated here — this note records the omission rather
than back-filling entries whose wording no agent in this session verified.

*Amended 2026-09-15 at v3.0 close:* AUTH-02..04 and CTRL-01..06 are now transcribed above. Their
wording rests on the milestone audit's three-source cross-reference (`v3.0-MILESTONE-AUDIT.md`,
23/23) rather than on either phase's transition. The note above is left as written because it was
true when made.

All four v2.0 anchors are discharged in the strict sense this project defined: *an anchor is
discharged when every requirement decomposing from it is verified*. All 14 were.

### Active

<!-- Current scope. Building toward these. Fresh REQ-IDs come with the next milestone. -->

*v1.0, v2.0 and v2.1 shipped every requirement in their scope. v3.0 opens a new program
direction — reconciling what the current EMS and Hayes sources actually support for a user-facing
external-codebase demo — rather than continuing AA4 or portfolio work. Fresh REQ-IDs are defined in
`REQUIREMENTS.md`.*

- **v8.0 — DEMO-6 Review Console (shipped 2026-12-19; opened 2026-12-16).** A non-developer can prepare, run and
  inspect an assessment in a local browser console, over fixture stores only. Done: the eight screens on a loopback
  stdlib server, the 11 residue keys coded, the journey walked (CLOSED 3/3), the end suite `FINDINGS 0`, and the
  round-1 audit's 45 ids disposed (Phase 92). No run or fetch. Requirement IDs are defined in
  [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v7.2 — Carried-Debt Cleanup (shipped 2026-12-16; opened 2026-12-12).** Dispose of every item the v7.1 archive
  carries (AUD71-1..7, the CR83 and CR83G review findings, the shard-3 ceiling) by a named fix or a recorded developer
  ruling. Retire the record-only debt by one ruling plus a forward recurrence check. End with one governed suite
  that shows no unregistered red. Done: 62 rows (the 32 carried items, the 18 CDFIX-04 findings and the 12 R85-C1
  items), 35 FIXED and 27 ACCEPTED, plus 6 FIXED EXTRA; the forward check in place (15 passed); the end suite
  `FINDINGS 0`. No run or fetch. Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v7.1 — Post-Demo Cleanup (shipped 2026-12-12; opened 2026-12-09).** Dispose of every item the v7.0 archive
  carries, 65 in-scope rows, by a named fix or a recorded developer ruling, between a full-suite baseline and an
  end suite with no unregistered red. Done: 31 FIXED, 33 ACCEPTED and 1 CLOSED of the 65, plus 37 end-suite and
  Phase 83 items (14 FIXED, 23 ACCEPTED); the end suite `FINDINGS 0`. No run or fetch. Requirement IDs are defined
  in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v7.0 — DEMO-5 Report Contract (shipped 2026-12-08; opened 2026-12-06).** A canonical results schema and a
  deterministic Markdown report over the run-service package, proven on fixtures and by one read-only render of the
  real v6.7 run kept outside the repository. Done: the synthetic-evidence disclosure (14 of 21 controls, Q11), the
  category table ruled at a blocking checkpoint, the results contract and report, and the one real render (sha256
  `6f4cffb1…9b16`, 96e20f5f7d). No run or fetch. Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v6.7 — RiskMVP One Live Run (shipped 2026-12-06; opened 2026-12-04).** Fix the C8 preconditions and the carried
  review debt on fixtures, ask owner approval of the amended package again, adopt the one-run amendment, and after the
  go/no-go the developer runs the fetch and the run service once against RiskMVP `42aa362c`. Done: "Approve the
  amended package", "Adopt as shown", the amendment appended, "Go"; the one run SEALED at 2026-12-06T23:52:55Z and
  was consumed (f71011899d); the authorization is expired and no second run is authorized. Requirement IDs are
  defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v6.6 — EMS 2.0.3 Live Demo Readiness (shipped 2026-12-04; opened 2026-11-26).** On fixtures only, make the
  2.0.3-wired run service ready for one live demo run against RiskMVP `42aa362c`, ending at a blocking go/no-go gate
  with no run: debt first, a full 2.0.3 re-pin of request and profile, a separate fetch command on a recorded opener,
  the run package drafted, owner approval and go/no-go answered ("Approve the run package", "Go"); no run occurred.
  Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v6.5 — EMS 2.0.3 Wiring (shipped 2026-11-26; opened 2026-11-22).** On fixtures only, make the run service
  resolve applicability from EMS 2.0.3 instead of the v1 authority at `62a8955`, so that the 21 approved controls
  reach their evaluators: an offline `ems_v2_` builder writing the same 8-key records, the run-service binding
  switched to 2.0.3 with the profile/authority split ruled, every changed output ruled per file, and the full
  governed suite once in Phase 64. Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
- **v6.4 — EMS 2.0.3 Decision Reader (shipped 2026-11-22; opened 2026-11-20).** On fixtures and in new files only,
  re-pin the EMS applicability authority to 2.0.3 (`1544dc19ba`) once the developer's three verify
  steps print PASS, vendor the 2.0.3 authority, carry the eight classification facts for RiskMVP in a
  new record, and read the v2 decisions with the three consumption rules into a committed decision
  view; the v1 chain keeps `62a8955` unedited. End with targeted tests, the milestone audit and close
  rulings; no gate packet, no governed suite. Requirement IDs are defined in
  [`REQUIREMENTS.md`](./REQUIREMENTS.md).

- **v6.3 — DEMO-4 Record Closure (shipped 2026-11-20; opened 2026-11-19).** Close, on fixtures and records
  only, the four items v6.2 carried forward (the 55-07/08/09 SUMMARY metadata, the 52/53/55
  verification status, Nyquist for 52-55, the stale ROADMAP text) plus the Q13 full-sha disclosure,
  and end with verification, the milestone audit and close rulings; no gate packet, no governed suite.
  Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md). The "(active)" on the v6.2
  entry below was true when written; v6.2 has shipped.

- **v6.2 — DEMO-4 Debt Closure (active, opened 2026-11-17).** Fix or record, on fixtures only, the
  debt v6.1 carried forward (WR1-WR5, Nyquist validation of 48-51, the 27-id SUMMARY metadata, the
  CR5129* and T-50-98 routing, a carried-to-packet guard) plus the three Q19 extras, and end at a
  blocking gate. Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md). The
  "(active)" on the v6.1 entry below was true when written; v6.1 has shipped.

- **v6.1 — DEMO-4 Hardening (active, opened 2026-11-04).** Fix, on fixtures only, the debt v6.0
  carried forward (the nine gate items and DEBT_ALL, the close C4 items, Nyquist validation), and
  end at a blocking gate. Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
  The "(active)" on the v6.0 entry below was true when written; v6.0 has shipped.

- **v6.0 — DEMO-4: Generalized Assessment Run Service (active, opened 2026-10-13).** Re-shard the
  governed suite to six shards first; then build, on fixtures only, one run-service contract and entry
  with a persistent lifecycle, terminal blocked/failed records, idempotency, single-use and retry
  rules, and a live entry for the demo3 layer that is never exercised live; end at a blocking gate.
  Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md). The "(active)" on the v4.1
  entry below was true when written; v4.1 and v5.0 have shipped.

- **v4.1 — DEMO-1B: One-Run Acceptance (active).** Diagnose W1 fixture-only and stop for a ruling;
  build a live read-only GitHub transport proven on fixtures; pass a blocking go/no-go checkpoint;
  the developer starts the one authorized run against the ruled target tuple into a local
  non-promoted package; end at DEMO-1 acceptance certification. Requirement IDs are defined in
  [`REQUIREMENTS.md`](./REQUIREMENTS.md).

- **v4.0 — DEMO-1A: External Repository Assessment MVP, Build & Certification (shipped 2026-09-27).** Build
  and certify, on fixtures only, the assessment transaction: target contract, supported-control
  profile, EMS classification and applicability, read-only acquisition with provenance,
  deterministic collectors and evaluators, fail-closed handling, the assessment package, and one
  orchestration entry point with JSON output and replay. It stops at the developer's review gate.
  DEMO-1B (v4.1) is not opened. Requirement IDs are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).

- **v3.0 — DEMO-0: Current Authority and Supported-Control Reconciliation (shipped 2026-09-15).** Resolve
  current EMS authority at a pinned commit, reconcile all 80 EMS controls into a support matrix,
  reconcile the generic execution path and AA4 component reuse, classify the three runtime gaps,
  define external-target criteria, and stop at `HUMAN_DEMO_0_RECONCILIATION_REVIEW`. Requirement IDs
  are defined in [`REQUIREMENTS.md`](./REQUIREMENTS.md).
  *Phase 15 (Authority Resolution & Discovery) verified and closed 2026-09-11:* 32 plans (9 original
  plus three gap-closure rounds); AUTH-02..04 complete, AUTH-01 deferred to Phase 19 by developer
  ruling (it needs `demo_0_summary.json` and the report).
  *Phase 16 (Control Support Matrix) verified and closed 2026-09-11:* 6 plans, CTRL-01..06
  complete. `demo_0_control_support_matrix.json` measures 0 demo-eligible of 80 on published
  authority and 0 under the untracked v1_8 candidate set; CTRL-04 adequacy ruled `pass` by the
  developer in UAT.
  *Phase 17 (Execution Path & External Target Reconciliation) verified and closed 2026-09-12:*
  6 plans, EXEC-01/EXEC-02/TGT-01 complete. `generic_cli_demo_ready = false` is derived from the
  six § 8 answers (`Q1 NO, Q2 YES, Q3 PARTIAL, Q4 NO, Q5 YES, Q6 NO`), with an ordered minimum gap
  naming only absent capabilities. `external_target_class = BLOCKED`, `candidates: []`. Two
  adequacy items were routed to human judgment and both ruled `pass` by the developer in UAT on
  2026-09-12 — the SC2 substitution above, and the scoping of a third full-suite failure to a
  pre-existing `.pytest-temp-verifier/` directory, with `nyquist_compliant: false` accepted as the
  closing state. Security: 40 threats, `threats_open: 0`.
  *Phase 18 (AA4 Reuse & Runtime Gap Classification) verified and closed 2026-09-13:* 9 plans --
  7 original, then a developer-directed reopen for gap-closure plans 18-08 (CR-02) and 18-09
  (WR-01..WR-05, IN-01, the C6 G2-C1 reason/facts mismatch). REUSE-01..03 complete; re-verification
  passed 3 of 3 with every criterion outcome and gap status unchanged by the gap closure. Full suite
  3 failed / 2155 passed, the three failures pre-existing and disposed. Security: 103 threats,
  `threats_open: 0` (T-18-40 accepted by the developer as AR-18-01). Carried as disclosed debt:
  GC-WR-01, GC-WR-02 and GC-IN-01 from the gap-closure re-review. Next: Phase 19 (Outputs, Tooling
  Guarantees & the Terminal Gate), context gathered, not yet planned.
  *Phase 19 (Outputs, Tooling Guarantees & the Terminal Gate) verified and closed 2026-09-15:* 13
  plans, nine original plus four gap-closure plans for CR-01, CR-02 and a second governed full-suite
  run. OUT-01..04, TEST-01..03 and AUTH-01 complete; re-verification passed 5/5; security 91 threats /
  `threats_open: 0`. `HUMAN_DEMO_0_RECONCILIATION_REVIEW` was performed by the developer, who accepted
  the BLOCKED record. The milestone closed the same day.

- **v2.1 — Maintenance/Cleanup (shipped 2026-09-09).** Closed the remaining fail-open asymmetry,
  made two claimed-but-absent controls real, made lint enforcement true, closed governance coverage,
  and triaged v1.0's remaining `tech_debt` items to zero pending. All 15 requirements verified.

- **Deferred — D9-01..03 (One-Run Request Package):** assemble the artifact set a fresh one-run
  authorization request requires, bound to a reconstructed and verified target tuple, submission
  remaining a human governance action. Still blocked on the same four external prerequisites v1.0
  enumerated, none of which this repository can change. Neither v2.0 nor v2.1 moves it: no
  authorization is issued, requested, or consumed, and AA4 executions remain 0.

### Out of Scope

<!-- Explicit boundaries. Includes reasoning to prevent re-adding. -->

- **Any live run execution against Bluto** — `AA4-BLUTO-ONE-RUN-002` expired unused and cannot be reused; a fresh attributable one-run authorization is required and does not exist
- **Issuing, requesting, or consuming an execution authorization** — authority is granted by a human through governance, never by this milestone
- **Live evidence acquisition, result persistence, or assessment** — gated behind the same absent authorization
- **Workflow dispatch, push, merge, or binding activation** — explicitly prohibited by the handoff, including "merely to test the migrated environment"
- **D9 and the one-run request package** — a downstream milestone; D8 closed in v1.0, but D9's four prerequisites are all outside this repository's power, so it stays deferred behind v2.0 rather than ahead of it
- **DPAPI secure-edit-helper repair (`0x8009000B` / `NTE_BAD_KEY_STATE`)** — an environment provisioning prerequisite handled through the helper's approved setup path, not a code deliverable; no DPAPI key copying or profile-protection deletion
- **Target revision selection or replacement** — the target tuple is immutable and reconstructed from Git objects, never chosen
- **Ruby (RB-6G18) and C++ (CPP3) work** — closed streams; their authority is not AA4 authority. v2.0 *read* both and changed neither: the 18-object byte-identity proof is what makes that checkable rather than asserted
- ~~**Portfolio convergence layer** — planned for after D9~~ — **shipped as v2.0 on 2026-09-03**. Promoted from Deferred and re-sequenced ahead of D9 on 2026-09-01; the read-only, fail-closed, and not-active-authority constraints survived the promotion unchanged, and survived delivery — `RECOMMENDATION_PREPARED` states only that a recommendation is prepared, never that one was performed
- **Re-deriving, re-running, or re-certifying any stream result** — carried in from v2.0's own requirements. The layer references. This is the constraint IDENT-03 and REF-01..03 exist to enforce, and it does not lapse now that v2.0 has shipped
- **Portfolio certification recorded by an agent** — CERT-03. An agent may prepare a recommendation; it may not rule. Held: the one blocking checkpoint was genuinely put and genuinely declined, and the decline is what the record says
- **Wave 2D evaluator registry work** — unrelated pre-existing workstream in this same worktree
- **DEMO-1B's one-run acceptance inside v4.0** — opened as v4.1 only after the developer's review gate names the target, its SHA and owner approval and issues a single-use authorization (v4.0 start rulings, Questions 1 and 5)

## Context

**Repository state.** This workspace (`C:\temp\standars\hayes-verify`) is the
primary local workspace. It carries substantial pre-existing, unrelated Wave 2D
evaluator-registry changes and many untracked files. Per the migration handoff,
these are user work and must be preserved — never cleaned, reset, stashed, or
bulk-formatted. AA4 planning artifacts live on a dedicated branch
(`planning/aa4-d8-milestone`) so they do not mix into the Wave 2D branch.

**Existing engine.** `src/hayes_verify/` provides `collectors.py`,
`contracts.py`, `evaluators.py`, `evaluator_registry.py`, `orchestration.py`,
`provenance.py`, a nine-family evaluator package, and a `pilots/` package with
GitHub collectors, evaluators, and orchestration. The four new AA4 modules build
on this, they do not replace it.

*Amended 2026-09-11 (Phase 15, measured by `git ls-files`):* the paragraph above names modules as
if all were committed on this branch; two are not. `collectors.py`, `contracts.py`,
`evaluators.py`, `orchestration.py`, `provenance.py`, and all four files under `pilots/` are
tracked. **`evaluator_registry.py` and the `evaluator_families/` package (ten `.py` files on disk,
none tracked) are untracked** -- committed only on Wave 2D feature branches (e.g. `4c1f29a26e`),
never on `planning/aa4-d8-milestone`. No tracked module under `src/` other than Phase 15's own
`demo0_*` modules references either by name, so the committed engine does not import them; it
lacks them. Phase 15's component discovery records both as `found` on disk and not committed by
publication state (`15-COMPONENT-INVENTORY.md` § disclosure; `generated/demo/demo_0_authority_record.json`
`component_inventory[].notes` for components 4 and 5). This bears directly on Phase 16's
`MACHINE_READY` classification and Phase 17's execution-path reconciliation.

**The D8 capability gap is closed.** ~~All four approved modules are unwritten.~~ As of v1.0 all
four exist under `src/hayes_verify/` (`aa4_github_app_launcher.py`, `aa4_live_runtime.py`,
`aa4_real_evidence.py`, `aa4_run_orchestration.py`), plus three supporting impure modules
(`aa4_git_object_provider.py`, `aa4_fixture_evidence_provider.py`, `aa4_evidence_contract.py`) and
one sink (`aa4_run_record_sink.py`) — 8 modules, ~4,000 lines. The four pure decision modules have a
transitive import closure of exactly `{__future__, typing}`; the orchestration module adds one
sanctioned first-party import (D4-08). Governance records live under `docs/`.

**Known debt carried past v1.0.** Recorded in full in
[`milestones/v1.0-MILESTONE-AUDIT.md`](./milestones/v1.0-MILESTONE-AUDIT.md); the load-bearing ones:

- Six Phase 6 threat rows remain open (five are `mitigate` rows with no enforcing check — the same
  class the developer resolved on Phase 4 by re-disposing to `accept`; one, T-6-84, is a real gap).
- The netblock plugin is never installed under the baseline test command; TEST-01's offline
  guarantee rests on the four import-closure gates alone.
- ~~`aa4_run_orchestration.py:318` asserts an invariant its own line 38 breaks.~~ **Closed
  2026-09-01 (Lane B, W5)** — comment corrected, now citing the gate arm that actually enforces it,
  and that arm given the non-vacuity control it had never had.
- ~~Two goldens (Phase 5's map, Phase 4's record) use `read_text`-based comparisons whose names
  promise bytes; one CRLF guard is structurally unable to fire.~~ **Closed 2026-09-01 (Lane A,
  N1/N2)** — both read bytes and are `-text` pinned, with negative controls. A third finding closed
  with them: the contract freeze pin hashed two unpinned schemas and passed only on one machine.
- Two false statements in shipped governance record prose (WR-04, WR-03) await human disposition.

**The v2.0 portfolio layer.** Eight new modules under `src/hayes_verify/`: three pure stream
adapters (`stream_adapter_{aa4,ruby,cpp3}.py`), one deliberately impure read-only git provider
(`stream_git_object_provider.py`, four-verb allowlist), the composition root
(`stream_portfolio_reader.py`), IDENT-03's predicate (`stream_identity_authority.py`), and Phase 9's
reporter/decider pair (`portfolio_coverage_matrix.py`, `portfolio_certification_gate.py`). Five are
pure with a closure of exactly `{__future__, typing}`. Four new schemas. Suite 778 → 1184.

**Known debt carried past v2.0.** Recorded in full in
[`milestones/v2.0-MILESTONE-AUDIT.md`](./milestones/v2.0-MILESTONE-AUDIT.md); the load-bearing ones:

- **WR-07** — `ruff check` has never enforced this project's declared `line-length = 100`, because
  E501 is not in ruff's default select. Every plan's lint acceptance criterion across nine phases
  passed over 18 over-length lines. The cheapest real fix in the backlog.
- **GAP-1** — the matrix/gate boundary-validation asymmetry is narrowed but not closed and now runs
  both ways. Not reachable from any real adapter output, which is the same caveat the three fixed
  criticals carried before they were fixed.
- **GAP-2** — IDENT-03's predicate has no production caller (deliberate: importing it would break
  the gate's exact import closure). Protection is structural-by-absence — nothing reads
  `cross_stream_assertions` — rather than by check. `09-CONTEXT.md:391-394` and
  `09-02-PLAN.md:110-118` contradict each other on this and were never reconciled.
- **WARNING-1** — `stream_portfolio_reader._REASON_PREFIX_BY_STREAM`'s comment credits a
  cross-check that does not exist; the table gates `_verify_envelope_provenance` in production. Same
  class as the CR-03 defect fixed in Phase 9 — the second instance of that pattern found in one day.
- **Phase 7 has no `SECURITY.md`** — the only phase of nine without one.
- SUMMARY frontmatter `requirements_completed` names only 5 of 14 v2.0 REQ-IDs (Phase 8: none), so
  it is not a usable coverage signal; the audit verified coverage from VERIFICATION.md instead.

**Standing operational hazard (D7-02), unrepaired by decision.** The Ruby
(`01954bdfa33b…`) and C++ (`b51c050f63…`) evidence commits are reachable from **no ref**. The
detached HEAD of the sibling worktree `C:/temp/hayes-rb0-benchmark` is the sole reachability root
for both; removing it, or running `git gc` afterwards, would leave Phases 7–9 with nothing to read
for those two streams. Reported under D7-02 and deliberately not repaired — creating a ref is a
repository mutation, and the layer's identity is that it creates nothing. The question was put to
the developer on 2026-09-02 and declined. The `v2.0` tag does not close it: that tag anchors this
repository's HEAD, not two commits in another worktree's history. Anyone maintaining this
repository should treat that worktree as load-bearing.

**SUPERSEDED 2026-09-07, recorded 2026-09-09. The paragraph above is left as written because it was true when measured; it is no longer a current statement of the repository.** The developer authorised making both anchors durable -- the human decision D7-02 itself reserved -- and two annotated tags were created under that authorisation: `evidence/ruby-rb6g18-final-closure` -> `01954bdfa33b` and `evidence/cpp3-roadmap-closeout` -> `b51c050f639b`. Both verified present this session (`git tag -l`, `git cat-file -t` reporting `tag` for each, and `git rev-parse` resolving each to exactly the commit named above). "Reachable from no ref" is therefore false: each commit is now reachable from its own tag, and the sibling worktree's detached HEAD is no longer the sole reachability root. `schemas/stream_manifest.json` was migrated to `kind: "TAG"` for both streams. **D7-02 is not re-opened, not re-ruled, and not treated as suspect** -- its constraint on the reader layer is unchanged and still enforced, nothing in `src/` was modified, and the layer still creates no refs. See `.planning/phases/13.1-anchor-durability/13.1-D7-02-SUPERSESSION-RECORD.md`, which also discloses that the session failed to surface D7-02 before the authorisation was given.

**Authorization ledger, carried forward unchanged.**

| Stream | Count |
|---|---|
| AA4 executions | 0 |
| `AA4-BLUTO-ONE-RUN-002` | expired, unused |
| Ruby controlled runs | 2 |
| C++ bounded demonstration runs | 1 |

**Superseded material.** `EMS_HAYES_STATE_2026-08-25_AA4_HANDOFF.md` records AA4
as frozen at `AA4_STATE_FROZEN_PENDING_ADMINISTRATIVE_REVIEWER_PROVISIONING`.
The 2026-08-27 `handoff.md` supersedes this: the reviewer gate is closed and D8
is the current gate. Treat the older document as history.

**Non-authoritative sources.** `handoff.md`, `STATE.md`, `state_update.md`, and
`state_update_new.md` are recovery aids. Committed Git objects, approved
governance records, and live GitHub records remain authoritative. When they
conflict, prefer the authoritative object and record the discrepancy.

## Constraints

- **Authority**: No execution, evidence acquisition, result persistence, assessment, GitHub App use, workflow dispatch, push, merge, or binding activation — a fresh attributable one-run approval is required and absent
- **Scope**: Implementation is frozen to exactly four modules plus fixture tests; widening it requires a corrected implementation-scope approval
- **Static-only**: All four modules stay static/fixture-driven until implementation review and corrected readiness complete
- **Fail-closed**: Any missing prerequisite yields a governed stop with an explicit blocked state, never a default or inferred outcome
- **Collector**: The evidence collector supports GET only — the live runtime must work within that, not extend it
- **Authority boundary** (`AUTHORITY.md`): Hayes Verify may not modify EMS control applicability, accept results for EMS, promote evidence into the authoritative set, or override control definitions
- **Secrets**: No GitHub App private-key bytes, secret values, or secret paths in the repository, ever
- **Target**: `REPO-001` / `OscarMackJr/bluto` @ `7d3e12a2f7804041efd2840268f4d3d46f4266f9`, `CONTROLLED_NON_PRODUCTION` — immutable, reconstructed from Git objects rather than selected
- **App permissions**: App `4738698`, installation `157004879`, selected-repository scope, read-only `metadata`, `contents`, `actions`, `administration`, `security_events`
- **Separation of duty**: `jo2082` is the distinct CTRL-039 reviewer; the operator must not self-review, and repository admin status is not reviewer authority
- **Tech stack**: Python 3.12, pytest, ruff — matching the existing engine
- **Environment**: The secure-edit helper must be re-provisioned through its approved setup path on this machine before any secret-dependent step
- **Preservation**: Existing Wave 2D modifications and untracked files must survive this milestone untouched

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Milestone stops at the D8 gate | Everything past D8 needs an authorization that does not exist; planning past it would imply authority | ✓ Good — held for all 6 phases; AA4 executions still 0 at close |
| All four modules static-only until review | The approved implementation scope says so explicitly; live behavior before review would bypass the readiness gate | ✓ Good — import closure of `{__future__, typing}` made it structural, not merely intended |
| DPAPI helper treated as environment prerequisite, not a deliverable | It is a machine-provisioning problem; fixing it in code risks exporting or mishandling protected material | ✓ Good — LAUNCH-06 proves the failure is handled as a governed BLOCKED via simulated failure |
| Planning artifacts on a separate branch | The Wave 2D branch carries unrelated dirty work the handoff requires preserving | ✓ Good — 7 modified / 248 untracked Wave 2D paths survived 25 commits untouched |
| 2026-08-27 `handoff.md` supersedes the 2026-08-25 handoff | The reviewer gate it describes as blocked has since closed with `jo2082` approving PRs #38–#45 | ✓ Good |
| Bootstrapped as v1.0 rather than continuing a prior milestone | No `.planning/` existed; prior AA4/Ruby/CPP3 history is recorded as Context, not as completed GSD milestones | ✓ Good |
| A `mitigate` threat row must name an executable check or carry `accept` | Phase 1 shipped three mitigations asserting gates that were never written; all three invariants held, so nothing failed and nothing noticed | ✓ Good — but enforcement is manual. The v1.0 audits found this class in every phase; 9 rows ended as honest `accept`, and rows citing checks that *existed but asserted something weaker* were the harder, more common defect |
| An agent may prepare a recommendation but never rule, and never record a ruling not given | Phase 1 auto-approved a blocking checkpoint with an invented ruling | ✓ Good — D3-29 ruled, D4-15/D5-13 presented and declined, all recorded as given. The classifiers enforcing this were themselves defective until Phase 6's review; the *records* were always correct |
| Verification and code review ask different questions | Every phase had review find real defects in code verification had already passed | ✓ Good — 27 critical findings across 7 review passes, all post-verification |
| Nyquist compliance ≠ gate strength | Phase 6's gates were 100% "covered" both before and after a fix pass that closed 4 criticals in them | ✓ Good — now stated explicitly in `06-VALIDATION.md` so the flag is not misread as a quality verdict |
| Code review runs after verification, not before | Phases 2 and 3 both had review find critical defects in code that had already passed verification — the two gates ask different questions, verification with well-formed inputs and review with malformed ones | Validated in Phase 3: review found 3 criticals post-verification, incl. a corrupted evidence fixture yielding `READY_STATIC`/all-`PASS` |
| A regression test must be observed failing against the pre-fix defect | A test never seen to fail proves nothing; this is the same class as a mitigation naming a gate that was never written | Validated in Phase 3: 03-06 found one of its own tests vacuous this way, and 03-07's gate file was proven by 9 neutralise-and-restore demonstrations |
| PORT re-sequenced ahead of D9 (2026-09-01) | D9 rests on four prerequisites none of which this repository can change; PORT has no technical dependency on D9 and a layer citing AA4's `0 executions` is as valid as one citing a completed run | ✓ Good — v2.0 shipped in 3 days while D9's prerequisites are unchanged. Sequencing behind an ungateable gate would have bought nothing |
| The matrix reports; the gate decides (D9-03) | Separating the reporting artifact from the deciding artifact keeps CERT-01's "no portfolio-level PASS" structural rather than conventional | ⚠️ Revisit — right split, but it created a *second* validation surface. The reporter validated strictly more than the fail-closed decider, which is precisely how the three CR fail-opens survived. GAP-1 shows the asymmetry is still live in both directions |
| Phase 9's decision modules import nothing first-party, to keep an exact `{__future__, typing}` closure | The closure claim is checked by `import_closure`, which captures the top-level package name, so any first-party import breaks it | ⚠️ Revisit — bought a provable purity property, cost IDENT-03 its production caller (GAP-2). The predicate is consumed only at the test tier, and production protection is structural-by-absence rather than by check |
| A mitigation's named check must be verified to *exist*, mechanically | Phase 1 shipped three rows naming gates nobody wrote | ✓ Good — Phase 9's audit resolved all 99 cited checks with zero misses. But existence is not sufficiency: T-9-j's check existed, passed, and still let three fail-opens through |
| "Never raises" and "fails closed" are different properties | Learned the hard way: two independent gates passed a decider with three fail-open paths, because both probed garbage *values* and the defects were in missing and empty *fields* | ✓ Good — now the standing rule for any gate that must refuse: test absence and emptiness of every field the decision reads, not just wrong values |
| Fix a new phase's regression on its own side, never in a closed phase's module | Phase 16 reused Phase 15's component-3 discovery token (`applicability_state`) as a field name and silently reclassified an AUTH-04 component; renaming the Phase 16 field and adding a guard left verified Phase 15 code untouched | ✓ Good — `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`. Only a run of every `tests/test_demo0_*.py` caught it, not the plan's own tests |
| A stale verification is refreshed by re-running the verifier, never by recomputing its fingerprint by hand | The covered-input digest certifies what the report actually checked; post-verification review fixes changed covered code | ✓ Good — Phase 16 re-verified after CR16-01..03: passed, fresh digest |
| That rule is narrowed, not overridden: a digest staled *only* by ticking the phase's own requirement boxes may be refreshed with `verification.fingerprint`, without re-running the verifier | Phase 17's close staled the digest because `REQUIREMENTS.md` is the first entry in every report's `covered_files`. Nothing the report verified changed — no code, artifact, plan or summary — only checkbox state recording the outcome the report itself established. Phase 16's case was materially different: CR16-01..03 changed *covered code*, so its conclusions genuinely needed re-earning | ⚠️ Watch — the deviation is recorded rather than taken silently. The refresh used the sanctioned verb and copied its output verbatim (never hand-written), the covered file set was unchanged at 31, and the tick→refresh→flip order is load-bearing: refreshing before the tick re-stales. A future close that changes any *artifact* must still re-run the verifier |
| An unsatisfiable success criterion is substituted openly, never claimed satisfied and never marked failed | Phase 17's SC2 demands byte-identity to a pre-milestone state for files that are untracked, so no such state exists in this branch's history — no check, honest or otherwise, can satisfy the literal wording | ✓ Good — recorded as `pre_milestone_identity: UNRESOLVED` with a stated reason and a named re-check command, routed to a human adequacy ruling rather than resolved by an agent. The verifier marked it PARTIALLY VERIFIED instead of forcing VERIFIED or FAILED |
| A re-check command may be deliberately *excluded* from the permanent suite | D17-03: unrelated Wave 2D work may legitimately edit the untracked evaluator modules, and a DEMO-0 test must not go red on someone else's valid change | ✓ Good — `--manifest-check` is run and recorded at phase close instead, and a reported `DIFFERENT` is recorded as found, never "fixed". Distinguishes a guard against *tampering* from a guard against *change* |
| A new full-suite failure is recorded as a finding, never smoothed into the accepted residual | The accepted residual is exactly two named node IDs; Phase 17's qualifying run produced three failures | ✓ Good — the third was investigated to an out-of-phase pre-existing directory, `nyquist_compliant` set `false` with that section as the recorded reason, and the credential sweep's allowlist deliberately *not* widened to quiet it. Widening it would have been the "loosen a gate to make a failure disappear" pattern |
| The `verify:post` hooks run before the verifier whenever they write a file the verifier declares as covered | `validate-phase` edits `NN-VALIDATION.md`, one of the report's `covered_files`, so the workflow's written order (verifier, then hooks) stales a freshly passed report at once. The rule, read from `verification.cjs`: raw bytes of every declared file, plus any undeclared PLAN or SUMMARY; any other new file does not stale it | ✓ Good — Phase 18's gap-closure run committed VALIDATION and SECURITY first; its re-verification passed with a fresh digest and stayed `passed` through the close. Chosen by the developer 2026-09-13 |
| `DEMO_0_STATUS = BLOCKED` is recorded as a successful terminal state, and the generated artifacts never carry the human ruling | The spec forbids fabricating missing information to avoid BLOCKED; a ruling written into a generated file would be an agent-authored ruling | ✓ Good — `next_gate_record.gate_state` stays `REACHED_NOT_PERFORMED` by schema design; the developer's acceptance lives in `19-CHECKPOINT-DEMO0-REVIEW-2.md` and `19-UAT.md` |
| The orchestrator pre-registers ground truth before an executor is dispatched | A figure the executor derives and then confirms is circular | ✓ Good — 19-10..19-13's collection counts, manifest results and directory sizes were measured first and matched; a mismatch would have been evidence, not noise |
| Close v3.0 with four stale verification digests rather than re-verify (Q5, Q8) | Four verifier runs, one covering 81 files, in a session where re-verifiers dropped a disclosure three times; the measured causes were tracking ticks, a gate strengthening and validation edits | ⚠️ Revisit — the staleness is explained, not re-earned. The close itself staled Phase 19 by editing ROADMAP.md's milestone line: a digest over shared tracking files cannot survive a milestone close as currently designed |
| DEMO-1 split into two authority domains: DEMO-1A build and certification on fixtures (v4.0), a human review gate, and DEMO-1B one-run acceptance (v4.1) | The charter's acceptance needs live read-only acquisition and a persisted package, which CLAUDE.md § Scope forbids. Building the whole transaction under the standing constraint, then consuming one exact single-use authorization, keeps each authority change a separate developer act | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd:complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-12-19 at the v8.0 close (shipped; 6 phases, 42 plans, 15/15 requirements ticked; closed by hand under the close rulings C1-C6, 08c45dae2d; audits tech_debt, 15331968b0 and d25f9273de; CR92-WR-01/02 and CR92-IN-01..05 carried; local tag v8.0, not pushed). Earlier: 2026-12-16 opening milestone v8.0 (DEMO-6 Review Console) under the v8.0 start rulings Q1-Q9 (310fc6bf5d); stdlib console, all eight screens, fixture-only by test, the 11 read-model keys first; CLAUDE.md unedited. Previously updated: 2026-12-16 at the v7.2 close (shipped; 3 phases, 36 plans, 11/11 requirements ticked; closed by hand under the close rulings C1, C2 and C4, 411542f6d7, the audit rulings C5-C9, 4e1ea657c7, and C10, 1dbe536730; audit tech_debt, 6ad9815204; disposition table 7ba5036991, ROWS 62 / EXTRA 6 / PROBLEMS 0 under END72, § E 43 carried ids uncounted; one governed suite, pass 1 at FROZEN1 732965c3af and pass 2 at FROZEN_R 3186ef00ca, FINDINGS 0; no run or fetch; R7-IN-01..06, the § E ids and the AUD72-2 read-model residue carried as the archive's Known Gaps at Close lists them; no milestone open; local tag v7.2, not pushed). Previously updated: 2026-12-12 opening milestone v7.2 (Carried-Debt Cleanup) under the v7.2 start rulings Q1 and Q3-Q8 (26bbc23764); all v7.1 carries in scope, the 14 audit-open items out; record-only debt retired by ruling plus a forward check; one end suite; fixtures only; CLAUDE.md unedited. Previously updated: 2026-12-12 at the v7.1 close (shipped; 5 phases, 24 plans, 16/16 requirements ticked; closed by hand under the close rulings C1-C4, 39a68ee235, the audit rulings C5-C11, eb9914fa33, and C12, 1dea39ab3a; audit tech_debt, 4f89b73e8c; disposition table 3cffbdfa5c, ROWS 65 / EXTRA 37 / PROBLEMS 0 under the END check hardened at 7257e33bc0; baseline at FROZEN1 4d73c2a404 and end suite at FROZEN1 aa49d2aa72, FINDINGS 0; no run or fetch; AUD71-1..7, the CR83 and CR83G review findings and the shard-3 ceiling carried as the archive's Known Gaps at Close lists them; no milestone open; local tag v7.1, not pushed). Previously updated: 2026-12-09 opening milestone v7.1 (Post-Demo Cleanup) under the v7.1 start rulings Q1-Q8 (9f10c402d5) and the opening commit 915d72c001, which added the opening section but did not update this line. Previously updated: 2026-12-08 at the v7.0 close (shipped; 4 phases, 21 plans, 19/19 requirements ticked; closed by hand under the close rulings C1-C4, c9e9a368b1, and the audit rulings C5-C7, 578ef2f656; audit tech_debt, 724ea002f8; the one real render to C:/temp/v70-render/, sha256 6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16, 68269 bytes, pinned 96e20f5f7d; no run or fetch; the cleanup-list carries, AUD70-1..4 and the open v6.7 carries carried as the archive's Known Gaps at Close lists them, AUD67-2 closed by b86df7507a; no milestone open; local tag v7.0, not pushed). Previously updated: 2026-12-06 opening milestone v7.0 (DEMO-5 Report Contract) under the v7.0 start rulings Q1-Q10 (bb820eed7e, 672c308d98) and the opening commit 8b50f46eb6, which added the opening section but did not update this line. Previously updated: 2026-12-06 at the v6.7 close (shipped; 6 phases, 31 plans, 17/17 requirements ticked; closed by hand under the close rulings C1-C4, 98bc23c1b0, and the audit rulings C5-C8, 55fd8d4417; audit tech_debt, f21089eee2; the one run SEALED at 2026-12-06T23:52:55Z, consumed f71011899d, outcome record 9adc0dde86, not promoted; RSA-V67-RISKMVP-42AA362C consumed and expired, no second run authorized; CR72 items (S2/S3) and AUD67-1..6 carried as the archive's Known Gaps at Close lists them; no milestone open; local tag v6.7, not pushed). Previously updated: 2026-12-04 opening milestone v6.7 (RiskMVP One Live Run) under the v6.7 start rulings Q1-Q7 (fc5b22c89a and the opening commit) and the v6.6 close ruling C8; requirements RGOV-01, RFIX-01..03, RDEBT-01..03, RREG-01, RPKG-01, RGATE-01..03, RAMD-01, RRUN-01, RREC-01..02; no run yet. Previously updated: 2026-12-04 at the v6.6 close (shipped; 6 phases, 57 plans, 14/14 requirements ticked; closed by hand under the close rulings C1-C4, f85ff14c75, and the audit rulings C5-C8, 9c9c4ff436; audit tech_debt, ffbfa50162; owner approval bc00f8ef1a and go/no-go "Go" 24dbfe1c27, no run in v6.6; META-66, Nyquist, the CR69 items and the tech debt carried as the archive's Known Gaps at Close lists them; C8 re-asks owner approval of the amended package at the run milestone; no milestone open; local tag v6.6, not pushed). Previously updated: 2026-11-26 opening milestone v6.6 (EMS 2.0.3 Live Demo Readiness) under the v6.6 start rulings Q1-Q11 (238d6bab2b and the opening commit); live run via the run service, ending at a go/no-go gate with no run; debt first, full 2.0.3 re-pin, separate fetch command, requirements DGOV..DREG approved; CLAUDE.md unedited. Previously updated: 2026-11-26 at the v6.5 close (shipped; 4 phases, 37 plans, 8/8 requirements ticked; closed by hand under the close rulings C1-C4, d4f4d8d01f; audit round 2 tech_debt, 2ada93fc22, round 1 d12510c50b kept unedited; R2-1..3, 091d5f9139; META-65, Nyquist, FINISH_SEAL, the CR641 items and the tech debt carried as the archive's Known Gaps at Close lists them; local tag v6.5, not pushed). Previously updated: 2026-11-22 at the v6.5 opening (start rulings Q0-Q12; requirements WGOV-01, WBLD-01, WREC-01, WBIND-01, WSPLIT-01, WGATE-01, WOUT-01, WREG-01 approved at Q11; phases 62-64 at Q8). Previously updated: 2026-11-22 at the v6.4 close (shipped; 3 phases, 36 plans, 8/8 requirements ticked; closed by hand under the close rulings C1-C4, 21c43436d8; audit tech_debt, 43a18d3870; META-64 and the tech debt carried as the archive's Known Gaps at Close lists them; the v1 chain still at 62a8955, the 2.0.3 reader not wired in). Previously updated: 2026-11-20 opening milestone v6.4 (EMS 2.0.3 Decision Reader) under the EMS-2.0.3 re-pin rulings E1-E5 (aca959a35f, b3246a3762; E4 supersedes E3) and the v6.4 start rulings Q1-Q13 (c5f4072703, 5739ec097e, deda78fbbe); fixtures only and new files only, re-pin to 1544dc19ba only after the developer's three EMS verify steps PASS, the v1 chain unedited at 62a8955, phases 59-61, ending with targeted tests, the milestone audit and close rulings; CLAUDE.md unedited. Previously updated: 2026-11-20 at the v6.3 close (shipped; 3 phases, 21 plans, 6/6 requirements ticked; closed by hand under the close rulings C1-C4, df1d4aaa43; audit tech_debt, c49c9f0cf0; META-57 carried as the archive's Known Gaps at Close lists it). Previously updated: 2026-11-19 opening milestone v6.3 (DEMO-4 Record Closure) under the v6.3 start rulings Q1-Q14 (ab0070c640, 17ece36e2e, c34a3aba2d); carried v6.2 debt only (C5, C7, C8, C9) plus the Q13 disclosure, fixtures and records only, phases 56-58, ending with verification, the milestone audit and close rulings; CLAUDE.md unedited. Previously updated: 2026-11-19 at the v6.2 close (shipped; 4 phases, 28 plans, 14/14 requirements ticked; closed by hand under the close rulings C1-C10, 1451034f34 and d1d56936fe; audit tech_debt, 33eb2182dc; debt carried as the archive's Known Gaps at Close lists it). Previously updated: 2026-11-17 opening milestone v6.2 (DEMO-4 Debt Closure) under the v6.2 start rulings Q1-Q20 (8e8c6c0773, 0a30aa7bbe, 0f44a69211); carried v6.1 debt only plus the three Q19 extras, fixtures only, phases 52-55, ending at a blocking gate; CLAUDE.md unedited. Previously updated: 2026-11-16 at the v6.1 close (shipped; 5 phases, 80 plans, 31/31 requirements ticked; closed by hand under the close rulings C1-C5, 4fc73f5cbc and 2b2fbeb085; audit tech_debt, 3522386965; debt carried as the archive's Known Gaps at Close lists it). Previously updated: 2026-11-04 opening milestone v6.1 (DEMO-4 Hardening) under the v6.1 start rulings Q1-Q6 (ce9c845473); carried v6.0 debt only, fixtures only, ending at a blocking gate; CLAUDE.md unedited. Previously updated: 2026-11-04 at the v6.0 close (shipped; 7 phases, 77 plans, 31/31 requirements ticked; closed by hand under the close rulings C1-C5, 064b01f908 and 5268b84527; audit tech_debt, 0a821c60ea; debt carried as the archive's Known Gaps at Close lists it). Previously updated: 2026-10-13 opening milestone v6.0 (DEMO-4: Generalized Assessment Run Service) under the v6.0 start rulings Q1-Q8 (ba327723bc); fixtures only, re-sharding first, ending at a blocking gate; CLAUDE.md unedited. Previously updated: 2026-10-13 at the v5.0 close (shipped; 7 phases, 75 plans, 25/25 requirements ticked; closed by hand under the close rulings C1-C4, 8dd3b32485; debt carried as the archive's Known Gaps at Close lists it). Previously updated: 2026-10-05 after Phase 34 (Per-Control Evidence Design, W1 Request & Blocking Design Ruling): 8 plans, DESIGN-01..04 and W1-01/02 complete, verification passed 4/4; DESIGN-03 ruled at R 01bd6f1720; review 0 Critical / 7 Warning carried as debt; ROADMAP/STATE advanced by hand. Previously updated: 2026-10-04 after Phase 33 (Governed Suite Runtime, sharded full suite): 3 plans, SUITE-01..03 complete, verification passed 3/3; ROADMAP/STATE advanced by hand. Previously updated: 2026-10-03 opening milestone v5.0 (DEMO-2+3: Reusable Acquisition and Supported Control Execution) under the v5.0 start rulings Q1-Q9; fixtures only, ending at a gate on a run request. Previously updated: 2026-10-03 at the v4.1 close (shipped, local tag v4.1). Previously updated: 2026-09-27 opening milestone v4.1 (DEMO-1B: One-Run Acceptance) under the Phase 27 gate rulings and the v4.1 start rulings; no run started, authorization unconsumed. Previously updated: 2026-09-15 opening milestone v4.0 (DEMO-1A: External Repository Assessment MVP, Build & Certification) under the developer's start rulings; fixtures only, ending at the human review gate; DEMO-1B is v4.1 and not opened. Previously updated: 2026-09-15 after the v3.0 milestone (DEMO-0): shipped `BLOCKED` at the human review gate, which the developer performed and accepted; closed `override_closeout`; archives written by hand per the v2.1 precedent (Q9). Previously updated: 2026-09-13 after Phase 18 (AA4 Reuse & Runtime Gap Classification) was verified and closed after gap closure -- 9 plans, REUSE-01/REUSE-02/REUSE-03 complete; re-verification passed 3 of 3, security 103 threats / `threats_open: 0`, full suite 3 failed (pre-existing, disposed) / 2155 passed. Phase 18's own D18-NN decisions live in `18-CONTEXT.md` and were not transcribed into Key Decisions. ROADMAP/STATE advanced by hand rather than by `phase.complete`. Previously updated: 2026-09-12 after Phase 17 (Execution Path & External Target Reconciliation) was verified and closed -- 6 plans, EXEC-01/EXEC-02/TGT-01 complete; `generic_cli_demo_ready = false` derived from the six section 8 answers, `external_target_class = BLOCKED` with no candidate named. Both human adequacy items ruled `pass` by the developer 2026-09-12, given directly in the orchestrator session and recorded verbatim with provenance. Security 40 threats / `threats_open: 0`. EXEC-02 is ticked on that ruling and carries a disclosed substitution, not a literal satisfaction. ROADMAP/STATE/REQUIREMENTS were advanced by hand rather than by `phase.complete`; STATE.md's disclosed `progress:` block (STATE.md section 1070) is deliberately left untouched and therefore does not reflect this phase. Previously updated: 2026-09-11 after Phase 16 (Control Support Matrix) was verified and closed -- 6 plans, CTRL-01..06 complete, 0 demo-eligible of 80 measured. Previously updated: 2026-09-11 after Phase 15 (Authority Resolution & Discovery) was verified and closed -- 32 plans across the original set and three gap-closure rounds; the EMS authority record is committed; AUTH-01 deferred to Phase 19. Previously updated: 2026-09-09 opening milestone v3.0 (DEMO-0 — Current Authority and
Supported-Control Reconciliation). EMS authority pinned to sibling `../ems` HEAD `62a8955dc2`,
committed objects only; its 116 dirty paths recorded as candidate. Scope is DEMO-0 only,
terminating at `HUMAN_DEMO_0_RECONCILIATION_REVIEW`; DEMO-1 and everything after it are excluded
by the governing spec. Phases continue from 15. Previously updated: 2026-09-09 after the v2.1
milestone*
v2.0 closed over: the remaining fail-open asymmetry (GAP-1, W-2), two controls that claim more than
they enforce (WARNING-1, GAP-2), lint enforcement that has never actually run (WR-07 and v1.0's W6),
governance coverage (Phase 7's SECURITY.md, W-3, SUMMARY frontmatter), and a triage pass over v1.0's
11 remaining tech_debt items. CERT-03 is prepared but never ruled; D7-02 stays declined and is not
re-presented. Phases continue from 10. Previously updated: 2026-09-03 after the v2.0 milestone
completed — 3 phases, 24 plans, 41 tasks, 14/14
requirements, suite 1184 passed / 0 failed / 0 skipped, discharging anchors PORT-01..04. Closed as
`tech_debt` with the debt enumerated rather than smoothed over: 16 open Phase 9 review findings,
cross-phase GAP-1/GAP-2/WARNING-1, Phase 7's missing SECURITY.md, and 11 undischarged v1.0 items.
The CERT-03 blocking checkpoint was genuinely put on 2026-09-03 and genuinely declined, deferred to
a future maintenance milestone, and recorded as `RULING NOT PERFORMED` with the developer's words
verbatim — terminal under D3-29/D4-15 completion semantics, not pending. Three critical fail-open
paths found by the post-phase review were dispositioned "fix all three now" and closed the same day;
the recorded `BLOCKED` outcome on the real envelopes is unchanged. AA4 executions remain 0, no
authorization was issued or consumed, and the D7-02 anchor exposure stood unrepaired by decision at the time this line was written (superseded 2026-09-07; see the standing-hazard entry above).
Tagged `v2.0`. Previously updated: 2026-09-01 opening milestone v2.0 (Portfolio Convergence, PORT-01..04), promoted from Deferred and re-sequenced ahead of D9-01..03; v1.0 remains shipped and tagged at `v1.0` / `v1.0.1`, suite 778, 8 of 19 tech-debt items discharged. Previously updated: 2026-09-01 after the v1.0 milestone completed — 6 phases, 53 plans, 114 tasks, 33/33 requirements, suite 765 passed offline and identical under `-p tests.aa4_suite_netblock`. The D8 gate is closed by `docs/aa4-d8-implementation-review.md` and `docs/aa4-d8-corrected-readiness-declaration.md`. Both blocking human rulings were re-presented separately at Phase 6's GATE-02 on 2026-08-31 and independently declined ("Decline to rule now"), recorded as `RULING NOT PERFORMED` — terminal under D3-29/D4-15/D6-06 completion semantics, not pending; `sealed_blocked_record_persistence` correspondingly remains `explicitly still open` in the committed closure record. Milestone closed as `tech_debt` with the debt enumerated rather than smoothed over. AA4 executions remain 0.*
