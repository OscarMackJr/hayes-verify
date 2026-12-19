# Milestones

## v8.0 DEMO-6 Review Console (Shipped: 2026-12-19)

**Phases completed:** 6 phases (87, 88, 89, 90, 91, 92), 42 plans
**Requirements:** 15/15 ticked (RCKEY-01, RCKEY-02, RCBND-01, RCBND-02, RCBND-03, RCBND-04, RCSRV-01, RCSRV-02, RCSRV-03, RCPREP-01, RCPREP-02, RCVIEW-01, RCVIEW-02, RCEND-01, RCEND-02)
**Timeline:** 2026-12-16 → 2026-12-19, 235 commits from `v7.2` to d25f9273de (the close commit not counted; the first v8.0 commit is 310fc6bf5d of 2026-12-16); close commit: this close, tag v8.0 (local, annotated, not pushed)
**Audit:** two rounds — `v8.0-MILESTONE-AUDIT.md` (e87971f05b, committed 15331968b0; AUD80-1..6, disposed by Phase 92) and `v8.0-MILESTONE-AUDIT-R2.md` (aa21b3720c, committed d25f9273de) — status `tech_debt`, no gaps; phases 6/6 passed; requirements 15/15; integration 12/12 + 1 WIRED; flow 1/1; Nyquist compliant

**Delivered:** a local browser review console, `python -m hayes_verify.demo6_console_server`, on stdlib `http.server`
bound to loopback, with all eight DEMO-6 screens (New Review, Target/Classification, Review Plan, Authorization, Run
Status, Results, Control Detail, Export) over fixture stores only. Runs start only in a console-built sandbox root;
approvals are a separate console record; every request passes one Host, token and Origin gate; every rendered value is
escaped. The 11 v7.2 read-model residue keys now refuse with a code. The developer walked the journey (CLOSED 3/3,
d3507359ea). One governed suite at FROZEN1 641da05b57 `FINDINGS 0`; Phase 92 disposed all 45 round-1 audit ids and
re-ran shards 3/4/6 at FROZEN92 305ad58be9 `FINDINGS 0`. Source: five `demo6_console*.py` modules added,
`demo5_read_model.py` modified; `cli.py`, `pyproject.toml`, `.gitignore` and CLAUDE.md unchanged. No run against a
target, fetch, network access, push, merge, dispatch, activation or promotion.

**Rulings:** start Q1-Q9 (310fc6bf5d); research OQ-1/4/9 (a5c9668af4); roadmap approved as drafted (3c6512c815);
phase rulings in each phase's records. Close rulings (08c45dae2d): C1 "Carry all to next (Recommended)"; C2 "Close
note, no backfill (Recommended)"; C3 "Note, no re-walk (Recommended)"; C4 "Accept touched-shard run (Recommended)"; C5
"Close note, records unedited (Recommended)"; C6 "By hand, local tag v8.0 (Recommended)".

**Known gaps at close** (to the next milestone; none is open): CR92-WR-01 (an idle connection blocks Ctrl-C shutdown
of the console), CR92-WR-02 and CR92-IN-01..05 (C1). Close notes, not carried (C2-C5): AUD80-4 and AUD80-5; the shipped
console src differs from the walked commit; shards 1/2/5 not re-run after Phase 92; CHECK91 15-not-18, RCKEY-02 row 9
covers 2 of 11 keys, four Phase 92 records superseded by aa21b3720c. The full list is in the archive
`milestones/v8.0-ROADMAP.md`.

## v7.2 Carried-Debt Cleanup (Shipped: 2026-12-16)

**Phases completed:** 3 phases (84, 85, 86), 36 plans
**Requirements:** 11/11 ticked (CDREC-01, CDREC-02, CDDISP-01, CDDISP-02, CDFIX-01, CDFIX-02, CDFIX-03, CDFIX-04, CDEND-01, CDEND-02, CDEND-03)
**Timeline:** 2026-12-12 → 2026-12-16, 195 commits from `v7.1` to 1dbe536730 (the close commit not counted; the first v7.2 commit is 26bbc23764 of 2026-12-12); close commit: this close, tag v7.2 (local, annotated, not pushed)
**Audit:** one round, `v7.2-MILESTONE-AUDIT.md` (audited at 411542f6d7, committed at 6ad9815204) — status `tech_debt`, no gaps; phases 3/3 passed (84 4/4, 85 5/5, 86 4/4); requirements 11/11 `[x]` and Complete, 11/11 SATISFIED in a passed VERIFICATION (strict 3-source matrix 8/11 satisfied, 3/11 partial on SUMMARY metadata only, CDEND-01..03, AUD72-4); integration 11/11; flows 3/3; Nyquist compliant; five items needing a ruling (AUD72-1..5), ruled C5-C9 (4e1ea657c7)

**Delivered:** every item the v7.1 archive carried, 32 in-scope items, disposed of, plus the 18 Phase 84 review
findings (CDFIX-04) and the 12 Phase 85 review items (R85-C1): 62 rows, 35 FIXED with a named test or check and 27
ACCEPTED by a recorded developer ruling, with no unregistered red in one end-of-milestone governed suite. Fixtures and
records only. Phase 84 committed the forward recurrence check `tests/test_planning_record_frontmatter.py`
(a9caac1cb3) before the first phase-84 SUMMARY, retired AUD71-1..4 in `v7.2-RECORD-DEBT-RULINGS.md` (1d6ed5a44f), and
held the blocking sitting, 16 questions through the orchestrator's own `AskUserQuestion` (R84-01..R84-16, 93e438c85c),
all accepted; gap plans 84-05/84-06 closed CR-01..07, CR84G-CR-01 and CR84G-WR-01 (R84-E1/E2). Phase 85 committed the dangling-link
walk and shard precheck under `scripts/`, fixed AUD71-5 RED first (fa8b36230e), made the demo5 read model refuse five
missing keys and deep nesting with a code (e50e3cd215) and the real-render driver fail closed with exits 7-10
(90d4285222), and fixed the 18 Phase 84 findings; gap plans 85-09/85-10 under R85-E3. Phase 86 built the CHECK83
successor CHECK86 and the ENDCHK successor END72 RED first (self-tests 151/151 and 106/106 after gap plans 86-07..86-15 from review rounds 1-5;
R86-STOP-01 stopped 86-16), held the disposition sitting R86-01..R86-13 (25d5251c83), and ran the
governed suite once: pass 1 at FROZEN1 732965c3af `FINDINGS 0` with shard-3 at 3686.40 s, so the D86-05 pass 2 ran at
FROZEN_R 3186ef00ca (max shard 2681.43 s); run rulings R86-E01..E03; classification `FINDINGS 0`, FIXED_PASSED 35/35
(2d751be9e0). The disposition table `v7.2-DISPOSITION.md` (7ba5036991) prints `ROWS 62`, `EXTRA 6`, `PROBLEMS 0`
under END72, with an uncounted § E of 43 carried ids. Source changes: demo5_read_model and
`scripts/demo5_real_render.py` modified, `scripts/suite_dangling_walk.py` and `scripts/suite_precheck.py` added; no
`run_service_*` path. No run, fetch, network access, push, merge, dispatch, activation or promotion.

**Rulings:** start Q1 and Q3-Q8 (26bbc23764); requirements approved as drafted as an agent pick under Q8 (CDFIX-04
added by D85-03, ROWS 62 by R85-C1); roadmap "Approve (Recommended)" (e72cfd3154); phase rulings in each phase's
records, among them the sitting R84-01..R84-16, R84-E1..E3, R85-E1..E3, R85-C1, the sitting R86-01..R86-13, the review
routes R86-V01..V04, R86-R2..R7 and R86-STOP-01, the plan-check rulings R86-G01/G02 and R86-R2-G01, R86-P2-01..13 and
R86-P2-Q2A, and the run rulings R86-E01..E03. Close rulings (411542f6d7): C1 instruction, read as the by-hand
precedent with a local annotated tag v7.2; C2 "Audit first (Recommended)"; C3 not used; C4 "Note in rulings only
(Recommended)". Audit rulings (4e1ea657c7): C5 AUD72-1 "Carry to Known Gaps (Recommended)"; C6 AUD72-2 "Known
residual, carry (Recommended)"; C7 AUD72-3 "Ratify implemented form (Recommended)"; C8 AUD72-4 "Note, no backfill
(Recommended)"; C9 AUD72-5 "Accept as residuals (Recommended)". C10 "Mark shipped, two lines (Recommended)" (1dbe536730).

**Known gaps at close** (to the next milestone; none is open): AUD72-1, R7-IN-01..06 (86-REVIEW-R7.md, carried to
the audit by R86-R7-V03) and the 43 uncounted § E ids of `v7.2-DISPOSITION.md` (C5); AUD72-2, the read-model residue,
11 keys that still raise an uncoded KeyError when missing (85-02-SUMMARY § Residue), carried to a later demo5
hardening pass (C6). Ruled, not carried: C7 ratifies the driver error form `error <stage>: <ExcType>`, superseding
D85-06's message part; C8 notes the Phase 86 SUMMARYs' `requirements-completed: []` with no backfill; C9 accepts
AUD72-5 (a)-(d) as disclosed residuals. Accepted by ruling in the disposition table: section A's 15 (R84-01..R84-15
"Accept (Recommended)") and section C's 12 (R86-01..06, R86-10, R86-11 "Accept (Recommended)"; R86-07, R86-08,
R86-09, R86-12 "Accept", declining the recommended Fix); CHECK83-PIN (R84-16, left out by R86-13); the two pass-2 reds
(R86-E02/E03 "Accept"). Also as the audit records them: the 11 pre-registered reds still red (R66-C01..06,
R66-C09..12, R71-E1); `measure-record` not called, the manifest written by A1 (R86-P2-Q2A) and the in-suite ceiling
test vacuous at FROZEN_R; the estimates precheck row reading 26 passed of 36 (R86-P2-07); the synthetic-evidence
question for 14 of 21 v6.7 controls (DEMO-8). Every carry named in the v7.1 archive was disposed in v7.2 (fixed or
accepted by R84-01..R84-15) or classified as a record note by the research. The 14 audit-open items, none from v7.2,
are listed in `v7.2-CLOSE-RULINGS.md` only (C4). The full list is in the archive.

**Archive:** `milestones/v7.2-ROADMAP.md`, `milestones/v7.2-REQUIREMENTS.md`; close and audit rulings `v7.2-CLOSE-RULINGS.md`; audit `v7.2-MILESTONE-AUDIT.md`; disposition table `v7.2-DISPOSITION.md`; record-debt record `v7.2-RECORD-DEBT-RULINGS.md`. Next milestone: none open.

## v7.1 Post-Demo Cleanup (Shipped: 2026-12-12)

**Phases completed:** 5 phases (79, 80, 81, 82, 83), 24 plans
**Requirements:** 16/16 ticked (CLBASE-01, CLBASE-02, CLREC-01, CLDISP-01, CLDISP-02, CLD5-01, CLD5-02, CLD5-03, CLD5-04, CLGOV-01, CLDRV-01, CLDRV-02, CLRS-01, CLRS-03, CLEND-01, CLEND-02)
**Timeline:** 2026-12-08 → 2026-12-12, 128 commits from `v7.0` to 1dea39ab3a (the close commit not counted; the first two, f925311a6a and e904ffacef of 2026-12-08, are the Q11 corrections after the v7.0 tag, and the first v7.1 commit is 9f10c402d5 of 2026-12-09); close commit: see tag v7.1 (local, annotated, not pushed)
**Audit:** one round, `v7.1-MILESTONE-AUDIT.md` (audited at 39a68ee235, committed at 4f89b73e8c) — status `tech_debt`, no gaps; phases 5/5 passed (79 4/4, 80 3/3, 81 18/18, 82 7/7, 83 3/3); requirements 16/16 `[x]` and Complete, 16/16 SATISFIED in a passed VERIFICATION (strict 3-source matrix 7/16 satisfied, 9/16 partial on SUMMARY metadata only, META-71); integration 10/10; flows 2/2; Nyquist partial; seven items needing a ruling (AUD71-1..7), ruled C5-C11 (eb9914fa33)

**Delivered:** every item the v7.0 archive carried, 65 in-scope rows, disposed of: fixed with a named test or check,
or accepted by a recorded developer ruling, with no unregistered red in either full suite. Fixtures and records only.
Phase 79 pre-registered the expected reds and ran the six-shard baseline at FROZEN1 4d73c2a404 before any source or
test edit: 15 FAILED, 11 pre-registered and 4 findings held for the sitting (R79-03); the three real-render store legs
PASSED; largest shard 3584.91 s, so no reshard. Phase 80 retired the Q4 record-only debt in one record with measured
extents (`v7.1-RECORD-DEBT-RULINGS.md`, 1ef10626b7) and held the blocking sitting, 40 questions asked through the
orchestrator's own `AskUserQuestion` (R80-01..R80-40, 1f7073b217): 0 of the 32 proposed acceptances declined, the 4
baseline findings routed to Phase 82 as CLRS-03. Phase 81 hardened the demo5 read model, labels, report, schema and
citations with a code for each refusal, the real render's pinned bytes unchanged. Phase 82 made the real-render driver
fail closed with exit codes tested over fixture stores (new `tests/test_demo5_real_render_driver.py`), closed the CR72
run-service and governance-test gaps and the four stale pins, and closed CR82-CR-01/02 in gap plan 82-04 (R82-E1).
Phase 83 put the 33 post-research items to a second sitting (R83-01..R83-33, 01cb9789e8), fixed the ruled ones, ran
the end suite at FROZEN1 aa49d2aa72 (pass 1: 10050 nodes, 11 FAILED, all pre-registered, CLASS83 `FINDINGS 0`), and
wrote the disposition table by code (`v7.1-DISPOSITION.md`, 3cffbdfa5c): section A 31 FIXED / 33 ACCEPTED / 1 CLOSED,
section B 14 FIXED / 23 ACCEPTED, with the END check hardened by gap plan 83-11 (7257e33bc0) printing `ROWS 65`,
`EXTRA 37`, `PROBLEMS 0`. Source changes: demo5_labels, demo5_read_model, demo5_report, run_service_entry (`_fold`
only) and `scripts/demo5_real_render.py`; no module added or renamed. No run, fetch, network access, push, merge,
dispatch, activation or promotion.

**Rulings:** start Q1-Q8 (9f10c402d5); requirements and roadmap approved as agent picks under Q8 (CLRS-03 added by
the Phase 80 routing, 4d68946cdd); phase rulings in each phase's records, among them R79-01/01a/02/03, R80-P1/P2, the
sitting R80-01..R80-40, R81-P1..P3, R81-E1/E2, R82-P1..P4, R82-E1..E4, the sitting R83-01..R83-33, R83-F01,
R83-E01..E04, R83-T01/T02 and R83-V01..V05. Close rulings (39a68ee235): C1 `close 7.1 by hand`; C2 "Audit first
(Recommended)"; C3 "Local annotated v7.1 tag (Recommended)"; C4 "Note in rulings only (Recommended)". Audit rulings
(eb9914fa33): C5 AUD71-1 and C6 AUD71-2 "Carry as known gap (Recommended)"; C7 AUD71-3 "Record defect only
(Recommended)"; C8 AUD71-4 "Disclose as errata (Recommended)"; C9 AUD71-5 and C10 AUD71-6 "Carry to next milestone
(Recommended)"; C11 AUD71-7 "Disclose, carry (Recommended)". C12 instruction `finish the close, and mark v7.1 shipped in ROADMAP` (1dea39ab3a).

**Known gaps at close** (to the next milestone; none is open): AUD71-1 META-71, the 7 SUMMARYs of 81 and 82 with no
requirements key (C5); AUD71-2 Nyquist, 79 and 80 with no VALIDATION.md and 83 still draft (C6); AUD71-3, placeholder
or inconsistent `verified:`/`reviewed:` instants, recorded only (C7); AUD71-4, three errata with the VERIFICATION files
byte-identical: 83-VERIFICATION.md:16 wrongly lists c63cfc99df, a docs(74-02) commit; 83-VERIFICATION.md:15's PRE tags
are 10 R66-C and 1 R71-E1, not all R66-C; 79-VERIFICATION.md:95 has 39 threat rows / 38 mitigate, not 38 / 37 (C8);
AUD71-5, the `.pytest-temp` dangling links planted by `tests/test_v67_consumption_record.py`, which block the next
shard precheck (C9); AUD71-6, read-model shape residue beyond CLD5-01's plants (C10); AUD71-7, process debt including
W-80-V1, the unplanted check legs, the 81-02 and 83-03 dispatch-rule breaches, and the two Phase 80 enforcements held
only in uncommitted scratch scripts, named as not durable (C11). Carried by the Phase 83 review rulings:
CR83-CR-03/04 and CR83-WR-01/03/04 (R83-V01), CR83-IN-01..05 (R83-V05), CR83G-WR-01..03 and CR83G-IN-01..02 (R83-V04).
Accepted by ruling in the disposition table: section A's 33 (R80-01..R80-32 "Accept (Recommended)"; SHARD3-RESHARD
R80-39 "Close (Recommended)", typed by R83-T02) and section B's 23 (R83-04..12, 18..22, 24, 26..33 "Accept
(Recommended)"), plus the IN-07 sub-points (R80-37/38). Shard-3 ran 3897.89 s in the end suite; R83-E04 reverted the
re-shard with no manifest write-back, so the manifest still records 3584.91 s and the next governed run should expect
shard-3 over 3600 s, with the Re-sharding rule applying as written. Also as the audit records them: pass 2 not counted
(R83-E04); the 11 pre-registered reds still red (R66-C01..06, R66-C09..12, R71-E1); no SUMMARY recurrence check
(D80-09); V79-W1/W2 disclosed (D80-05); the synthetic-evidence question for 14 of 21 v6.7 controls (DEMO-8). Every
other v7.0 and earlier carry named in the v7.0 archive was disposed in v7.1 (fixed, accepted by R80-01..R80-32 or R80-39, or
closed by f925311a6a and e904ffacef). The 14 audit-open items, none from v7.1, are listed in `v7.1-CLOSE-RULINGS.md`
only (C4). The full list is in the archive.

**Archive:** `milestones/v7.1-ROADMAP.md`, `milestones/v7.1-REQUIREMENTS.md`; close and audit rulings `v7.1-CLOSE-RULINGS.md`; audit `v7.1-MILESTONE-AUDIT.md`; disposition table `v7.1-DISPOSITION.md`; record-debt record `v7.1-RECORD-DEBT-RULINGS.md`. Next milestone: none open.

## v7.0 DEMO-5 Report Contract (Shipped: 2026-12-08)

**Phases completed:** 4 phases (75, 76, 77, 78), 21 plans
**Requirements:** 19/19 ticked (D5DIS-01, D5SEM-01, D5SEM-02, D5SEM-03, D5SCH-01, D5SCH-02, D5READ-01, D5READ-02, D5LABEL-01, D5LABEL-02, D5LABEL-03, D5GOV-01, D5RPT-01, D5TRACE-01, D5TRACE-02, D5LIM-01, D5RED-01, D5DET-01, D5REAL-01)
**Timeline:** 2026-12-06 → 2026-12-08, 104 commits from `v6.7` to 578ef2f656 (the close commit not counted); close commit: see tag v7.0 (local, annotated, not pushed)
**Audit:** one round, `v7.0-MILESTONE-AUDIT.md` (audited at c9e9a368b1, committed at 724ea002f8) — status `tech_debt`, no gaps; phases 4/4 passed (75 3/3, 76 5/5 on re-verification, 77 5/5, 78 3/3); requirements 19/19 `[x]` and Complete, 19/19 SATISFIED in a passed VERIFICATION (strict 3-source matrix 0/19 satisfied, 19/19 partial on SUMMARY metadata only, META-70); integration 9/9; flows 2/2; Nyquist partial; four items needing a ruling (AUD70-1..4), ruled C5-C7 (578ef2f656)

**Delivered:** a canonical results contract and a deterministic Markdown report over the run-service package, proven
on fixtures and by one read-only render of the real v6.7 run. Phase 75 appended the dated disclosure that 14 of the
21 v6.7 controls cite only synthetic fixture records (2 target-fetched, 1 mixed, 4 placeholders; Q7, count corrected
by Q11) under a test (b86df7507a), and the developer ruled the drafted 68-row category table in one blocking sitting,
all 11 questions adopted (2e09c94b37), before any renderer code. Phase 76 committed the ruled table as data
(`docs/demo5/SEMANTICS_TABLE.json`), the closed results schema (`docs/demo5/RESULTS.schema.json`, no score-shaped
property), the evidence-origin, live and placeholder labels, and a pure read model, re-verified 5/5 after gap plans
76-07..10. Phase 77 rendered the report: summary counts per ruled category and per origin with no percentages,
category sections, control detail, the evidence trace with retained-set re-verification, the ruled limitations, and
self-resolving citations, with redaction, determinism, percentage and banned-word sweeps ("PASS (criterion matched)",
never "compliant"; Q9). Phase 78 rendered the v6.7 store and retained set once, read-only, outside the repository.
New code: five `demo5_*` modules and `scripts/demo5_real_render.py`; no `run_service_*` or `demo3_*` module changed.
No run, fetch, network access, push, merge, dispatch, activation or promotion.

**The real render:** `C:/temp/v70-render/riskmvp-42aa362c-report.md`, sha256
`6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16`, 68269 bytes, written once by 78-02 and pinned at
96e20f5f7d (`78-RENDER-RECORD.md`, `EXPECTED_RENDER_SHA256`). The store and retained-parent listing digests are equal
before and after, porcelain 266 before and after, and no render byte is in the repository; origin counts 14/2/1/4,
category counts 0/5/5/0/1/10/0, twelve checks over the real text at 0 hits each.

**Rulings:** start Q1-Q6 (bb820eed7e), Q7-Q10 with U1 and agent picks P1-P4 (672c308d98), Q11 "Named list governs
(Recommended)" (04769e1eae); requirements and roadmap approved as agent picks under U1; phase rulings in each phase's
records, among them sitting 1, R75-01a/b, R76-P1..P4, G76-01..04, GR76-01..03, R77-P1 and R77-E1. Close rulings
(c9e9a368b1): C1 `close v7.0 by hand`; C2 "Audit first (Recommended)"; C3 "Local annotated v7.0 tag (Recommended)";
C4 "Note in rulings only (Recommended)". Audit rulings (578ef2f656): C5 AUD70-1/2 "Carry both as debt
(Recommended)"; C6 AUD70-3 "Carry as debt (Recommended)"; C7 AUD70-4, the ROADMAP notes and AUD67-2 "Note; fix
ROADMAP at close (Recommended)".

**Known gaps at close** (to the post-demo cleanup milestone): the 31 carried rows of `v7.0-CLEANUP-LIST.md` (IN-01..07,
GI-01/02/04..07, DEMO0-TIMEOUT, CR77-WR-04, CR77-IN-01..07, CR78-WR-01..05, CR78-IN-01..04; Q4, D77-15..17, the 76-03
ruling and agent picks), with GW-01 closed by 76-10 (81b9e312c5), GW-02 accepted and GI-03 kept as ruled (GR76-02/03,
a3a482ceb0), and CR77-WR-01/02/03 and VER77-W-1 closed by the real render (96e20f5f7d, recorded e0eab19483); AUD70-1
META-70 and AUD70-2 Nyquist (C5); AUD70-3, the Phase 75 verify sets (C6); AUD70-4, the placeholder `verified:`
instants, noted with the VERIFICATION files untouched (C7); the disclosure that 14 of 21 v6.7 controls are
synthetic-only (Q7/Q11; DEMO-8 readiness); the full suite not run in v7.0 (Q4). From v6.7, still carried: AUD67-1 and
AUD67-3..6 (v6.7 C6-C8), CR72-CR-01/02 (S2), CR72-WR-01..04 and CR72-IN-01..08 (S3), the shard-3 reshard (R72-E23),
and META-66 with the v6.6 Nyquist frontmatter (v6.6 C5/C6). AUD67-2 is closed by b86df7507a (R75-01a; C7). The 14
audit-open items, none from v7.0, are listed in `v7.0-CLOSE-RULINGS.md` only (C4). The full list is in the archive.

**Archive:** `milestones/v7.0-ROADMAP.md`, `milestones/v7.0-REQUIREMENTS.md`; close and audit rulings `v7.0-CLOSE-RULINGS.md`; audit `v7.0-MILESTONE-AUDIT.md`; cleanup list `v7.0-CLEANUP-LIST.md`; render record `phases/78-the-one-real-render/78-RENDER-RECORD.md`. Next milestone: none open.

## v6.7 RiskMVP One Live Run (Shipped: 2026-12-06)

**Phases completed:** 6 phases (70, 71, 72, 73, 74, 74.1), 31 plans
**Requirements:** 17/17 ticked (RGOV-01, RFIX-01, RFIX-02, RFIX-03, RDEBT-01, RDEBT-02, RDEBT-03, RDEBT-04, RREG-01, RPKG-01, RREC-01, RGATE-01, RGATE-02, RAMD-01, RGATE-03, RRUN-01, RREC-02)
**Timeline:** 2026-12-04 → 2026-12-06, 178 commits from `v6.6` to 55fd8d4417 (the close commit not counted); close commit: see tag v6.7 (local, annotated, not pushed)
**Audit:** one round, `v6.7-MILESTONE-AUDIT.md` (audited at 98bc23c1b0, committed at f21089eee2) — status `tech_debt`, no gaps; phases 6/6 passed (70 5/5, 71 5/5, 72 4/4, 73 4/4, 74.1 4/4, 74 4/4); requirements 17/17 `[x]` and Complete, 17/17 SATISFIED in a passed VERIFICATION (strict 3-source matrix 6/17 satisfied, 11/17 partial on SUMMARY metadata only, META-67); integration 9/9; flows 2/2; Nyquist partial; six items needing a ruling (AUD67-1..6), ruled C5-C8 (55fd8d4417)

**Delivered:** the one run. The v6.6 C8 preconditions were fixed on fixtures first (RFIX-01..03: no partial set after
exhausted rename retries, the amendment base named by length and sha256 `0555b210…` after the developer's own 8091-B
swap e1d67fed21, the fetch `--out` checked against the run `--retained-set`), with the dispatch rule (RGOV-01) and the
carried review debt (RDEBT-01..04, 47 disposition rows). Phase 72 added the second-run refusal and the consumption-record
write (RREC-01), proved the amended package (RPKG-01) and ran the full suite once (RREG-01; 9713 nodes, FINDINGS 3 = the
3 GONE renames). The developer then answered the gates in one sitting: owner approval "Approve the amended package"
(a14a0cf532), wording "Adopt as shown" (f5da4c49c7), the amendment appended to CLAUDE.md append-only (369a302be9), and
"Go" (8fd3c67eee). Fetch attempt 4 refused two workflow blobs, and the inserted Phase 74.1 selected `ci.yml` by exact
path (D74.1-01, ec6ffce867). The developer's fetch attempt 5 exited 0, and **the one run, started by the developer at
2026-12-06T23:52:55Z, SEALED** with exit 0 (run `SVC-51a57738…3833`, package sha256 `71d59427…52a1f9`, not promoted).
The consumption record was committed alone (f71011899d) and the outcome record with its pinning test at 9adc0dde86.
No push, merge, dispatch, activation, promotion, target mutation or second run.

**Authorization:** `RSA-V67-RISKMVP-42AA362C` is consumed and expired; no second run is authorized. The audit file
`v6.7-MILESTONE-AUDIT.md` is also the designed v6.7 close marker: while it exists, any new fetch or run start is refused
as authorization-expired (`FETCH_AUTHORIZATION_EXPIRED` / `SVC_AUTHORIZATION_EXPIRED`).

**Rulings:** start Q1-Q6 (fc5b22c89a), Q7 (797a317f04) and Q8 (1673c996d8); short route R-SR-S1..S4 (5219f1f4b5); phase
rulings in each phase's records, among them R70-01..04, D71-01..03, R71-E1..E4, R72-E1..E23, R73-P1/P2, D74-01..09,
FETCH-REPEAT-1..4 and D74.1-01/02; gates RGATE-01..03 as above. Close rulings (98bc23c1b0): C1 `close v6.7 by hand`; C2
"Audit first (Recommended)"; C3 "Local annotated v6.7 tag (Recommended)"; C4 "Note in rulings only (Recommended)".
Audit rulings (55fd8d4417): C5 AUD67-2 "Carry as debt (Recommended)"; C6 AUD67-1 "Carry as debt (Recommended)"; C7
AUD67-3/4 "Carry both as debt (Recommended)"; C8 AUD67-5/6 "Note both, change nothing (Recommended)".

**Known gaps at close** (to the post-demo cleanup milestone): CR72-CR-01/02 (S2) and CR72-WR-01..04 with
CR72-IN-01..08 (S3); no CR70 or CR71 item is carried out of v6.7 (the audit lists them fixed or closed in Phases 71-72);
AUD67-1, no Phase 74 seam (the dispatch check reports `PROBLEMS 7`; C6); AUD67-2, `tests/test_v67_outcome_record.py` is
missing from `tests/suite_shards.json`, so `test_every_test_file_is_assigned_to_exactly_one_shard` is red at HEAD by
ruling C5; AUD67-3 META-67 and AUD67-4 Nyquist frontmatter (C7); AUD67-5, the 71-09 disposition script reads `PROBLEMS
1` on WR66-09, and AUD67-6, the placeholder `verified:` timestamp in 74-VERIFICATION.md (C8). Two items stay carried by earlier rulings: the shard-3 reshard (R72-E23), and META-66 with the v6.6 Nyquist frontmatter (v6.6 C5/C6). The 14 audit-open items,
none from v6.7, are listed in `v6.7-CLOSE-RULINGS.md` only (C4). The full list is in the archive.

**Archive:** `milestones/v6.7-ROADMAP.md`, `milestones/v6.7-REQUIREMENTS.md`; close and audit rulings `v6.7-CLOSE-RULINGS.md`; audit `v6.7-MILESTONE-AUDIT.md`; consumption record `v6.7-RISKMVP-CONSUMPTION.json`. Next milestone: none open.

## v6.6 EMS 2.0.3 Live Demo Readiness (Shipped: 2026-12-04)

**Phases completed:** 6 phases (65, 65.1, 66, 67, 68, 69), 57 plans
**Requirements:** 14/14 ticked (DGOV-01, DDEBT-01, DDEBT-02, DDEBT-03, DRED-01, DPIN-01, DPIN-02, DOUT-01, DFETCH-01, DE2E-01, DSYN-01, DPKG-01, DGATE-01, DREG-01)
**Timeline:** 2026-11-26 → 2026-12-04, 306 commits from `v6.5` to 9c9c4ff436 (the close commit not counted); close commit: see tag v6.6 (local, annotated, not pushed)
**Audit:** one round, `v6.6-MILESTONE-AUDIT.md` (audited at f85ff14c75, committed at ffbfa50162) — status `tech_debt`, no gaps; phases 6/6 complete (65 gaps_found 3/5, closed by 65.1 under R65-E1..E3 and R65-E4; 65.1 4/4, 66 4/4, 67 5/5, 68 5/5, 69 5/5); requirements 14/14 `[x]` and Complete (strict 3-source matrix 2/14 satisfied, 12/14 partial on SUMMARY metadata only, META-66); integration 9/9; flows 3/3; Nyquist partial; four items needing a ruling (AUD66-1..4), ruled C5-C8 (9c9c4ff436)

**Delivered:** on fixtures only (start rulings Q1, Q2), the 2.0.3-wired run service is ready for one live demo run
against RiskMVP `42aa362c`, and the milestone ended at the developer's go/no-go gate with no run. The carried debt was
closed first: FINISH_SEAL refuses a miscited set (DDEBT-01), CR641-W1/W2 are closed (DDEBT-02/03), and the 15 reds
were diagnosed and fixed or re-baselined one test at a time by the developer (DRED-01). The request and a new approved
profile pin only EMS 2.0.3, the developer approved the new profile digest, and the v6.5 split is retired (DPIN-01/02).
A separate read-only fetch command `riskmvp_fetch.py` is proven only against a recorded opener, and its retained set
seals offline through the run service (DFETCH-01, DE2E-01). Controls 030, 052, 062 and 075 are labelled synthetic
(DSYN-01); the run package `docs/v66_run_package/` is drafted with nothing applied (DPKG-01); every changed output was
ruled per file (DOUT-01); the full governed suite ran as a baseline and once at the end (DREG-01; 9535 nodes, 10 red
each ruled, FINDINGS 1 pre-registered). The developer answered owner approval "Approve the run package" (bc00f8ef1a)
and go/no-go "Go" (24dbfe1c27) (DGATE-01). **No run occurred in v6.6**: no run, fetch, network access, push, merge,
dispatch or activation. CLAUDE.md § Scope is unamended; the developer's uncommitted CLAUDE.md swap and the other
modified tracked paths stay uncommitted.

**Rulings:** start Q1-Q11 and the roadmap approval Q12 (238d6bab2b); phase rulings in each phase's records, among them
R65-E1..E4, R65.1-E4..E11, R66-C01..C06/C09..C12, R66-E8, X66-U1, X67-23, CP1/CP2, R68-14, D69-04 and R69-01..R69-17;
gates "Approve the run package" (bc00f8ef1a) and "Go" (24dbfe1c27). Close rulings (f85ff14c75): C1 `close v6.6 by
hand`; C2 "Audit first (Recommended)"; C3 "Local annotated v6.6 tag (Recommended)"; C4 "Note in rulings only
(Recommended)". Audit rulings (9c9c4ff436): C5 META-66 "Carry as debt (Recommended)"; C6 Nyquist "Carry as debt
(Recommended)"; C7 CR69-IN-01..07 "Carry to next milestone (Recommended)"; C8 "Re-ask at run milestone
(Recommended)".

**Known gaps at close:** META-66 (C5; no SUMMARY changed), Nyquist frontmatter (C6; no VALIDATION file changed),
CR69-IN-01..07 (C7) with CR69-WR-01..04 (agent pick under X66-U1), and the gate re-ask (C8: owner approval of the
amended package is asked again at the run milestone, before any run). The 57 review items the audit lists, each with
its covering ruling (WR66/IN66, IN67, the CR651 items, CR68-IN, CR65-IN, CR641-I, the Phase 67 re-verification Info
items, CR69-WR, CR69-IN); the final suite is not green (10 ruled reds). The 14 audit-open items are listed in
`v6.6-CLOSE-RULINGS.md` only (C4). Before any live run: CR69-WR-01, CR69-WR-03 (the "past byte 8091" amendment
wording; the committed CLAUDE.md is 9477 B) and CR69-WR-04. Not decided at the close: the next milestone, and any run
authorization. The full list is in the audit and the archive.

**Archive:** `milestones/v6.6-ROADMAP.md`, `milestones/v6.6-REQUIREMENTS.md`; close and audit rulings `v6.6-CLOSE-RULINGS.md`; audit `v6.6-MILESTONE-AUDIT.md`. Next milestone: none open; a later milestone may open for the one run (Go, C8).

## v6.5 EMS 2.0.3 Wiring (Shipped: 2026-11-26)

**Phases completed:** 4 phases (62, 63, 64, 64.1), 37 plans
**Requirements:** 8/8 ticked (WGOV-01, WBLD-01, WREC-01, WBIND-01, WSPLIT-01, WGATE-01, WOUT-01, WREG-01)
**Timeline:** 2026-11-22 → 2026-11-26, 192 commits from `v6.4` to d4f4d8d01f (the close commit not counted); close commit: see tag v6.5 (local, annotated, not pushed)
**Audit:** two rounds; the close rests on round 2. Round 2: `v6.5-MILESTONE-AUDIT-R2.md` (audited at d5117d49aa, committed at 2ada93fc22) — status `tech_debt`, no gaps; phases 4/4 passed (62 5/5, 63 5/5, 64 5/5, 64.1 4/4); requirements 8/8 `[x]` and Complete (strict 3-source matrix 0/8 satisfied, 8/8 partial on SUMMARY metadata only, META-65); integration 9/9 + 1 new; flows 3/3; Nyquist partial for 62, 63, 64 and 64.1; three items needing a ruling, ruled R2-1..3 (091d5f9139). Round 1: `v6.5-MILESTONE-AUDIT.md` (audited at 9314d6e901, committed at d12510c50b) — status `tech_debt`; its N07 item was ruled a gap against WBIND-01 at A1 (5f26a80403) and closed by Phase 64.1. Round 1 is not edited, because A1 cites it; neither audit is edited or moved

**Delivered:** on fixtures only (start ruling Q1), the run service now resolves applicability from EMS 2.0.3 instead
of the v1 authority at 62a8955 (Q2, Q3), and the 21 approved controls reach their evaluators: the v6.5 dispatch rule
and seam check with a baseline (WGOV-01); the offline `ems_v2_run_records` builder, stamp `EMS_AUTHORITY` and code
mapping ruled by the developer (D62-01, D62-02), writing the same 8-key records (WBLD-01); the records file
re-derived byte-for-byte (f1570977) and installed over `PINNED_APPLICABILITY_RECORDS.json` (WREC-01); the run service
bound only to 1544dc1, the v2 path and blob e8637ed0aa, with the v1 bytes and the v1 citation each refused by a named
stop (WBIND-01); the profile/authority split recorded and tested, profile 347364b8 unchanged (WSPLIT-01); the
not-wired gate narrowed to the builder (WGATE-01); every changed output ruled per file by the developer (WOUT-01;
W01..W14, P01, N01..N07); and the full governed suite run once at F 2fa5dfca9d with 11 findings ruled per test, then
once more at F641 bd3d77e483 with FINDINGS 0 (WREG-01). Phase 64.1 closed the A1 gap: a verify over a miscited
applicability set seals FAILED, and resume is BLOCKED. No live run, network, push, merge or `../ems` change by an
agent. CLAUDE.md § Scope is unamended; the developer's uncommitted CLAUDE.md swap and the other modified tracked paths
stay uncommitted (porcelain 268 at every audit check).

**Rulings:** start Q0-Q13; D62-01..05, R62-01..03, R62-B1, R62-S1, R62E-01..03; D63-01..05, R63-01..04, P1, F1-F6, N1,
RV1-RV25; D64-01..14, R64-01..07 (R64-05 an agent pick), S1, W01..W14, P01, N01..N07, S2, B1, B2, F01..F11,
G00..G03; audit A1 "Unacceptable: insert 64.1 (Recommended)"; D64.1-01..03, R641-E1, R641-E2; round-2 R2-1 META-65
"Carry as debt (Recommended)", R2-2 Nyquist "Carry as debt (Recommended)", R2-3 FINISH_SEAL "Outside A1, carry as
debt". Close rulings (d4f4d8d01f): C1 "Close by hand (Recommended)"; C2 "Local annotated v6.5 tag (Recommended)"; C3
tech debt "Close, carry as listed (Recommended)"; C4 open artifacts "Note in rulings only (Recommended)".

**Known gaps at close:** META-65 (R2-1; no SUMMARY changed), Nyquist frontmatter (R2-2; discovery only, no
VALIDATION file changed) and FINISH_SEAL scope (R2-3; outside A1, a miscited set supplied at FINISH_SEAL still
finishes). CR641-W1/W2 and CR641-I1..I4, carried under R641-E2. Tech debt carried by C3 exactly as the round-2 audit
lists it: the round-1 milestone-wide items (the F run's 15 reds ruled not fixed, the F2 shard counts, the
demo1a_profile_boundaries reds, the superseded 62/63 dispatch checks, the CHECK64 v1 self-test D7 tree-dependence);
the 15 BASELINED reds at F641 (the suite is not green); CHECK64R2 superseded by CHECK641; the round-1 Phase 62, 63
and 64 items; and for Phase 64.1 the CR641 items, Integration Notes 3-5 and the 64.1-04 run disclosures. The 13
audit-open items predate v6.5 and are listed in `v6.5-CLOSE-RULINGS.md` only (C4). Not decided at the close: the next
milestone, and any run authorization. The full list is in the audits and the archive.

**Archive:** `milestones/v6.5-ROADMAP.md`, `milestones/v6.5-REQUIREMENTS.md`; close rulings `v6.5-CLOSE-RULINGS.md`; audits `v6.5-MILESTONE-AUDIT.md`, `v6.5-MILESTONE-AUDIT-R2.md`; audit rulings `v6.5-AUDIT-RULINGS.md`, `v6.5-AUDIT-R2-RULINGS.md`. Next milestone: undecided.

## v6.4 EMS 2.0.3 Decision Reader (Shipped: 2026-11-22)

**Phases completed:** 3 phases (59-61), 36 plans
**Requirements:** 8/8 ticked (EGOV-01, EVER-01, EPIN-01, EFACT-01, EFACT-02, EREAD-01, EVIEW-01, EREG-01)
**Timeline:** 2026-11-20 → 2026-11-22, 153 commits from `v6.3` to 21c43436d8 (the close commit not counted); close commit: see tag v6.4 (local, annotated, not pushed)
**Audit:** `v6.4-MILESTONE-AUDIT.md` (audited at 38c7c5b693, committed alone at 43a18d3870) — status `tech_debt`, no gaps; phases 3/3 passed (59 5/5, 60 4/4 after V60-01..03, 61 5/5 after V61-01..02); requirements 8/8 `[x]` and Complete (strict 3-source matrix 0/8 satisfied, 8/8 partial on SUMMARY metadata only, META-64); integration 11/11; flows 2/2; Nyquist 59, 60 and 61 compliant; one item needing a ruling, ruled as C3. The close rests on it; it is not edited or moved

**Delivered:** on fixtures only (start ruling Q1) and in new files only (Q9), except the R59-01 shard rows: the v6.4
dispatch rule (EGOV-01); the developer's three EMS verify steps recorded verbatim with a committed check (EVER-01);
the 2.0.3 authority vendored as blob e8637ed0aa with a sidecar and a pin record under `docs/ems_v2/` declaring
`1544dc19ba235d732c832d1651895550ed5a265d` the current Hayes applicability pin (EPIN-01); a new target
classification schema and the RiskMVP `42aa362c` eight-fact record, every value the developer's (EFACT-01,
EFACT-02); a new decision reader applying the three consumption rules and a committed decision view over the 80
controls, byte-regenerated by a test (EREAD-01, EVIEW-01); and no existing test changing outcome against the Phase
59 baseline, RUNS A B / CHANGES 0 in all three phases (EREG-01). The v1 chain keeps 62a8955 by design (Q5) and the
2.0.3 reader is not wired in (Q8). No live run, network, push, merge or `../ems` change by an agent. CLAUDE.md §
Scope is unamended; the developer's uncommitted CLAUDE.md swap and the other 8 modified tracked paths stay
uncommitted (porcelain 268 at every check).

**Rulings:** start Q1-Q15; content E1-E5 (E4 superseding E3); D59-01..04, R59-01..03, R59E-01..08; D60-01..09,
R60E-01..05, the EFACT-02 eight answers, V60-01..03; D61-01..06, R61G-01..02, R61E-01..05 (R61E-05 asked no
question), V61-01..02. Close rulings (21c43436d8): C1 "close v6.4"; C2 "Local annotated v6.4 tag (Recommended)"; C3
META-64 "Close, carry it (Recommended)"; C4 tech debt "Close, carry as listed (Recommended)".

**Known gaps at close:** META-64, carried by C3 (no Phase 59-61 SUMMARY lists any v6.4 id under
`requirements-completed`; Phases 60 and 61 use `requirements: [...]`; no SUMMARY changed). Tech debt carried by C4
exactly as the audit lists it: Phase 59 deviations D-1..D-11, integration W1 and the two EMS checkouts; Phase 60
residuals per V60-02, the superseded R60E-03 clause (V60-03) and the four facts with no v2 definition (D60-01);
Phase 61 integration W2, N1 and N2, IN61R5-01 (V61-01), IN61R2-03 (V61-02), the open Info findings IN61R2-01 and
IN61R4-01, the uncontextualised 'CHANGES 1' quote, and the substituted verify clauses. Not decided at the close:
the next milestone, and whether or when the 2.0.3 reader is wired in (Q8). The full list is in the audit and the
archive.

**Archive:** `milestones/v6.4-ROADMAP.md`, `milestones/v6.4-REQUIREMENTS.md`; close rulings `v6.4-CLOSE-RULINGS.md`; audit `v6.4-MILESTONE-AUDIT.md`. Next milestone: undecided.

## v6.3 DEMO-4 Record Closure (Shipped: 2026-11-20)

**Phases completed:** 3 phases (56-58), 21 plans
**Requirements:** 6/6 ticked (LGOV-01, LMETA-01, LREC-01, LREC-02, LNYQ-01, LVER-01)
**Timeline:** 2026-11-19 → 2026-11-20, 97 commits from `v6.2` to df1d4aaa43 (the close commit not counted); close commit: see tag v6.3 (local, annotated, not pushed)
**Audit:** `v6.3-MILESTONE-AUDIT.md` (c49c9f0cf0) — status `tech_debt`, no gaps; phases 3/3 passed (56 24/24, 57 4/4, 58 4/4); requirements 6/6 `[x]` and Complete (strict 3-source matrix 5/6, LNYQ-01 partial on SUMMARY metadata only); integration 9/9; flows 5/5; Nyquist 57 and 58 compliant, 56 missing; two items needing a ruling, ruled as C3 and C4. The close rests on it; it is not edited or moved

**Delivered:** on fixtures and records only (start rulings Q2, Q6), the four items v6.2 carried and the Q13
disclosure, nothing else: the v6.3 dispatch rule (LGOV-01); the 55-07/08/09 SUMMARYs (LMETA-01, closes C5);
the two stale ROADMAP lines fixed line-neutrally (LREC-01, closes C9) and the Phase 54 full-sha commands
disclosed (LREC-02); Nyquist for 52/53/55 with 52 N/A, 54 on P54_W4, 37 rows mapped and 16 residual rows
ruled by the developer (LNYQ-01, closes C8); and new round-2 re-verifications of 52, 53 and 55, all passed,
with 52's item 2 settled by a re-run of the v6.1 closing tests (79 passed, exit 0) and every HEAD-red check
named with its ruling (LVER-01, closes C7). No `src/`, `schemas/`, `tests/` or `scripts/` file changed. No
run was prepared or started. CLAUDE.md § Scope is unamended and CLAUDE.md is byte-unchanged in HEAD; the
developer's uncommitted CLAUDE.md swap and draft re-pin stay uncommitted.

**Rulings:** start Q1-Q16; R56-01; the Phase 57 residual checkpoint (16 rows "Accept as ruled residual",
8bcdc1a6bc); R57E-01, R57E-02; D58-01, D58-02, R58-01, R58-02; R58E-01 (52 SC4 judged at Phase 52's end),
R58E-02 and R58E-03 (58-R2-CHECK review gap-closed, SELF-TEST 43/43), R58E-04 (SC1 directory reading). Close
rulings (df1d4aaa43): C1 "/gsd-complete-milestone v6.3"; C2 "Local annotated v6.3 tag (Recommended)"; C3
META-57 "Close, carry it (Recommended)"; C4 NYQ-56 "Accept as recorded (Recommended)".

**Known gaps at close:** META-57, carried by C3 (LNYQ-01 in no Phase 57 SUMMARY `requirements-completed`;
57-10-SUMMARY.md has no frontmatter). Open Info review findings kept as information (CR57-08..16,
CR57R2-05..12, CR57R3-02..05, IN58-01..05). Standing, each ruled: 52-RECORDS PROBLEMS 2, 53-XF PROBLEMS 7,
55-GATE PROBLEMS 1 at HEAD; 52 SC4 judged at 994578fbfe; 16 Nyquist rows are ruled residuals. Disclosed: the
v6.3 test runs read the developer's uncommitted `tests/demo3_run_request_draft.py`; the original
52/53/55-VERIFICATION.md files still read `human_needed` by design, superseded by the -R2 files. Outside
v6.3 and not applied: the EMS 2.0.3 re-pin notice. NEXT and NEXT_NONE keep the v6.0 selections; the next
milestone is undecided. The full list is in the audit and the archive.

**Archive:** `milestones/v6.3-ROADMAP.md`, `milestones/v6.3-REQUIREMENTS.md`; close rulings `v6.3-CLOSE-RULINGS.md`; audit `v6.3-MILESTONE-AUDIT.md`. Next milestone: undecided.

## v6.2 DEMO-4 Debt Closure (Shipped: 2026-11-19)

**Phases completed:** 4 phases (52-55), 28 plans
**Requirements:** 14/14 ticked (KGOV, KMETA, KWR, KREC, KXF, KNYQ, KGATE, KCARRY, KROUTE)
**Timeline:** 2026-11-16 → 2026-11-19, 107 commits from `v6.1` to d1d56936fe (the close commit not counted; the first three are the start-rulings records 8e8c6c0773, 0a30aa7bbe and 0f44a69211, made before the opening commit ea65e6bdab); close commit: see tag v6.2 (local, annotated, not pushed)
**Audit:** `v6.2-MILESTONE-AUDIT.md` (33eb2182dc) — status `tech_debt`, no gaps; phases 4/4 (VERIFICATION passed 54, 7/7; 52, 53 and 55 `human_needed`, every item later settled, none re-verified); requirements 14/14 `[x]` and Complete (strict 3-source matrix 11/14, 3 partial on SUMMARY metadata only); integration 17/17; flows 5/5; Nyquist for 52-55 0 compliant, 3 partial, 1 missing; seven items needing a ruling, ruled as C4-C10. The close rests on it (C2 "Audit first"); it is not edited or moved

**Delivered:** on fixtures only, the v6.1 carried debt and nothing else (start ruling Q1 "carried debt
only, v6.2", plus the three Q19 extras): the v6.2 dispatch rule, the 27-id SUMMARY metadata back-fill,
the Phase 50 round-3 re-verification and the Phase 48 plans line closed by record (Q23); `compare`
defaulting to `V61_EXPECTED_FAILED_IDS` (WR1), both seal checks proven load-bearing with no `src/` edit
(WR2), and the stale v6.1 packet comments fixed line-neutrally (WR4); the 13 expected failing ids
settled to nine (#8-#11 fixed; the developer's R53-08 "Confirm the nine", `V62_EXPECTED_FAILED_IDS`);
Nyquist validation of 48-51 (true/true, 7 ruled residuals; 47 N/A); and the closing gate, with FIG
lines for the 14th seal code and exit 36 (WR3), the KCARRY guard, the CR5129* group and T-50-98 as gate
items, and the governed six-shard suite at F 1d72f59bc3 (9 failed, 8979 passed, 1 skipped of 8989; the
9 expected exactly; shard-6 4121.48 s over the 3600 s ceiling, 0 standby events). No `src/` or
`schemas/` file changed. No run was prepared or started and no run request was made. CLAUDE.md § Scope
is unamended, and CLAUDE.md is byte-unchanged in HEAD since the v6.1 opening commit (`git diff --quiet
1e84ed5e89 HEAD -- CLAUDE.md` exits 0); the developer's uncommitted CLAUDE.md swap and draft re-pin
stay uncommitted.

**Closing gate:** performed by the developer (R 1ec1ad6674, 2026-11-19): 40 items in 10 calls; the 14
outcome items each "Accept the outcome as recorded"; the 24 planning picks each "Ratify"; NEXT "Keep the
v6.0 NEXT selection" and NEXT_NONE "Keep the v6.0 NEXT_NONE selection"; gate check CLOSED 80, PROBLEMS 0
judged with `--end 1ec1ad6674` (PROBLEMS 1 at HEAD from the ruled post-REC repair 7475a20f81,
`55-POSTREC-RULING.md`). Close rulings (1451034f34, d1d56936fe): C1 "close the v6.2 milestone"; C2
"Audit first"; C3 "Local annotated v6.2 tag"; C4 XF-HEAD "Judged at its phase end"; C5 META-55 "Close,
carry it"; C6 DISPATCH-READING "Ratify the reading"; C7 VER-STATUS "Close, carry it"; C8 NYQ-V62
"Close, carry it"; C9 ROADMAP-54-PLANS "Close, carry it"; C10 P54-W3 "Accept as recorded".

**Known gaps at close:** carried by rulings C5, C7, C8 and C9, not fixed. META-55 (KROUTE-01, KGATE-02
and KGATE-03 in no SUMMARY `requirements-completed`; 55-07/08/09 have no SUMMARY under S16); VER-STATUS
(`52-`, `53-` and `55-VERIFICATION.md` still `human_needed`, not re-verified; 52's item 2 has only later
test evidence); NYQ-V62 (52 missing, 53-55 partial, draft); ROADMAP-54-PLANS (`ROADMAP.md:2448` "7
plans" over 8 listed, `:301` "(Q1-Q21)"; ROADMAP.md not edited). Also listed by the audit and already
ruled: stale per-shard counts in `tests/suite_shards.json` (R55-03), 13 drifted back-fill citations
(R52-02), Phase 54 W1/W2/W4. Standing, each ruled: the gate check reads PROBLEMS 1 at HEAD and is judged
at R; W52-01, V50R3-01 and `53-XF-CHECK` (C4) are judged at their phase commits; the #11 timeout
headroom is accepted; the EMS records differing in Phases 53 and 55 are accepted. Disclosed at the
close: C6 ratifies the dispatch rule's "Carried from v6.1 by re-adoption" agent reading for v6.2 only;
C10 accepts Phase 54 warning W3 as the packet records it. The 9 expected failing ids fail in every
governed suite. NEXT and NEXT_NONE keep the v6.0 selections; the next milestone is undecided. The full
list is in the audit and the archive.

**Archive:** `milestones/v6.2-ROADMAP.md`, `milestones/v6.2-REQUIREMENTS.md`; close rulings `v6.2-CLOSE-RULINGS.md`; audit `v6.2-MILESTONE-AUDIT.md`. Next milestone: undecided.

## v6.1 DEMO-4 Hardening (Shipped: 2026-11-16)

**Phases completed:** 5 phases (47-51), 80 plans
**Requirements:** 31/31 ticked (HGOV, HSEAL, HCON, HSTO, HTRM, HRET, HTST, HXF, HNYQ, HGATE)
**Timeline:** 2026-11-04 → 2026-11-16, 529 commits from `v6.0` to 2b2fbeb085 (the close commit not counted; the first is the start-rulings record ce9c845473, made before the opening commit 1e84ed5e89); close commit: see tag v6.1 (local, annotated, not pushed)
**Audit:** `v6.1-MILESTONE-AUDIT.md` (3522386965) — status `tech_debt`, no gaps; phases 5/5 (VERIFICATION passed 47, 48, 49, 51; 50 `human_needed` 4/5); requirements 31/31 `[x]` and Complete (strict 3-source matrix 4/31, 27 partial on SUMMARY metadata only); integration 20/20; flows 5/5; warnings WR1-WR5; Nyquist 4 partial, 1 missing; GATE-CARRY ruled as C4. The close rests on it (C2 "Audit first"); it is not edited or moved

**Delivered:** on fixtures only, the v6.0 carried debt and nothing else (start ruling Q1, plus the
three Q11 items): the governance records and the DEBT_ALL ids closed by record; the entry seal path
(CR45-W2, CR43-08, CR43-07, WR44-03, T-44-136, W1) with the crash-matrix seal pin changed in one commit;
contract, store, terminal and retained hardening (WR41-02, T-43-64, T-43-63, T-45-62, CR45R3-W1 and the
item-level debt); test governance, the 13 expected failures diagnosed and all kept by ruling as
`V61_EXPECTED_FAILED_IDS`, the estimate-row suffix removed, and the Nyquist pass over 40-46 (2
compliant, 5 with 33 ruled residuals); and the closing gate, with the governed six-shard suite at F
efbbf7884c (13 failed, 8915 passed, 1 skipped of 8929; slowest shard 2088.71 s). No run was prepared
or started and no run request was made. CLAUDE.md § Scope is unamended, and CLAUDE.md is byte-unchanged
in HEAD since the opening commit (`git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` exits 0); the
developer's uncommitted CLAUDE.md swap and draft re-pin stay uncommitted.

**Closing gate:** performed by the developer (R 6eb598361a, 2026-11-16): the 17 outcome items each
"Accept the outcome as recorded"; the 8 Q11 picks (QR44-01..04, R44-98, R44-101, R44-102, R44-118) each
"Ratify"; 215 ids closed. Close rulings (4fc73f5cbc, 2b2fbeb085): C1 "go ahead"; C2 "Audit first"; C3
"Local annotated v6.1 tag"; C4 "Accept the 14 ids now"; C5 "Close, carry them".

**Known gaps at close:** carried by ruling C5, not fixed. WR1 (`scripts/suite_shard_tools.py:183`
legacy `compare` defaults to the 9-id `KNOWN_FAILED_IDS`); WR2 (seal-check duplication,
`run_service_entry.py:1031-1034`); WR3 (no packet figure for the 14th seal code or exit 36); WR4 (stale
comment, `tests/v61_closing_packet.py:690`); WR5 (`50-VERIFICATION.md` `human_needed` 4/5, its items
settled later, not re-verified). Nyquist: 47 missing, 48-51 partial (draft). SUMMARY
`requirements-completed` metadata missing for 27 ids. The 41 CR5129* findings and T-50-98, each already
ruled, not routed to the gate. The 13 expected failing ids. Accepted at the close by C4: the 14 ids of
R51-87 and R51-91 (CR51R8-W1..W4, CR51R8-I1..I4, the CR51R3-I3 quoted-span half, I-R2-1, CR5124-W1,
CR5124-I1..I3), ratifying the R51-91 agent pick; their lists were absent from the gate packet, which is
disclosed. Disclosed with the closing suite: RECORDS DIFFER (EMS HEAD 663abf7551 -> 08214d8d7c) and
another session's process overlap with shards 4 and 5. NEXT and NEXT_NONE from v6.0 stay NOT YET RULED.
The full list is in the audit and the archive.

**Archive:** `milestones/v6.1-ROADMAP.md`, `milestones/v6.1-REQUIREMENTS.md`; close rulings `v6.1-CLOSE-RULINGS.md`; audit `v6.1-MILESTONE-AUDIT.md`. Next milestone: not defined.

## v6.0 DEMO-4 — Generalized Assessment Run Service (Shipped: 2026-11-04)

**Phases completed:** 7 phases (40-46), 77 plans
**Requirements:** 31/31 ticked (SHARD, SVC, LIFE, TERM, IDEM, LIVE, SGATE)
**Timeline:** 2026-10-13 → 2026-11-04, 609 commits from `v5.0` to 5268b84527 (the close commits not counted; the figure includes the two re-sharding commits f798092f00 and a7772ea9a8, made before the opening commit ba327723bc)
**Audit:** `v6.0-MILESTONE-AUDIT.md` (0a821c60ea) — status `tech_debt`, no blockers; phases 7/7; requirements 31/31 SATISFIED in VERIFICATION and hand-ticked (strict 3-source matrix 4/31, 27 partial on SUMMARY metadata only); integration 14/14; flows 9/9; Nyquist 7 partial; warnings W1-W4. The close rests on it (C2 "Audit first"); it is not edited or moved

**Delivered:** on fixtures only, the acquisition, collector, evaluator and package primitives turned
into one run-service transaction with a persistent, auditable lifecycle: a six-shard governed suite;
the closed run-request contract and a pure lifecycle table; a persistent run store with a write-once
manifest, a hash-chained event log and a rejected-request journal; terminal records that account for
all 21 controls, and the one `-m` run entry with JSON output and no listener; idempotency, single use,
resume and the crash matrix; the live entry proven on recorded responses (the Phase 30 synthetic
corpus, R45-03), with the closing six-shard re-measurement at 34b8330f96 (13 failed, 8572 passed, 1
skipped of 8586; slowest shard 1901.88 s); and the closing gate. No run was prepared or started.
CLAUDE.md § Scope is unamended, and CLAUDE.md is byte-unchanged in HEAD since the opening commit
(`git diff --quiet ba327723bc HEAD -- CLAUDE.md` exits 0); the developer's uncommitted CLAUDE.md swap
and draft re-pin stay uncommitted. No network or target contact was made and no credential was used.

**Closing gate:** performed by the developer (R c89791251b, 2026-11-03): ACCEPT "Accept as built"; the
nine debt items and DEBT_ALL each "Fix in the next milestone"; NEXT and NEXT_NONE both selected,
`pair_state` CONTRADICTORY, so both stay NOT YET RULED (the orchestrator's interpretation of R46-01,
labelled as such in `46-08-SUMMARY.md`). ACCEPT_WHY was not asked. Close rulings (064b01f908,
5268b84527): C1 "close v6.0"; C2 "Audit first"; C3 "Local annotated v6.0 tag"; C4 "Close, carry them";
C5 "Close, carry it".

**Known gaps at close:** carried by developer ruling, not fixed. The gate's nine debt items and
DEBT_ALL ("Fix in the next milestone"). The seven C4 items: WR41-02 (deferred to Phase 44, never picked
up there), WR44-03 (deferred under R44-29, still needing a design ruling on D44-14/R44-13), CR45R3-W1
(carried under R45-07), and integration warnings W1-W4 as the audit states them. Nyquist 7 partial (C5).
The 13 `EXPECTED_FAILED_IDS` in every governed full suite. The four known failures in the 46-07 phase
gate (4 failed, 2567 passed). The `(h:mm:ss)` suffix on two estimate rows (not ruled). IN46R9-01..03
(R46-22). QR44-01..04, accepted by orchestrator selection only (R44-104 under R44-95), not by a
developer ruling. NEXT and NEXT_NONE NOT YET RULED. The full suite was not run in Phase 46 (D46-13).
The full list is in the audit and the archive.

**Archive:** `milestones/v6.0-ROADMAP.md`, `milestones/v6.0-REQUIREMENTS.md`; close rulings `v6.0-CLOSE-RULINGS.md`; audit `v6.0-MILESTONE-AUDIT.md`. Next milestone: not defined.

## v5.0 DEMO-2+3 — Reusable Acquisition and Supported Control Execution (Shipped: 2026-10-13)

**Phases completed:** 7 phases (33-39), 75 plans
**Requirements:** 25/25 ticked (SUITE, DESIGN, W1, ACQ, EVAL, GATE, TD)
**Timeline:** 2026-10-03 → 2026-10-13, 501 commits from `v4.1` to 8dd3b32485 (the close commits not counted)
**Audit:** `v5.0-MILESTONE-AUDIT.md` (43 items) and `v5.0-MILESTONE-AUDIT-R2.md` (64 items) — both status `tech_debt`; the close rests on R2 plus the addendum below (C2); neither file is edited or moved

**Delivered:** on fixtures only, the approved 21-control profile made machine-evaluable end to end: a
sharded governed suite, a per-control evidence design labelled as Hayes proposals, a W1 request to EMS
filed untransmitted, acquisition seams for the service, organizational, application and EMS classes,
a collector and an evaluator for each of the 21 controls, and one fixture entry whose sealed package
replays byte for byte. Under real EMS authority the package reads 21 of 21 UNSUPPORTED (live-reachable
0); under the test-only applicability seam 16 controls are fixture-evaluable. The milestone ended at
GATE-02, performed by the developer (R d667f67bda): a decision whether to request a new authorization.
No run was prepared or started, CLAUDE.md § Scope is unamended, no network or target contact was
made and no credential was used. Phase 39 then took the first audit's 43 debt items to a disposition record and a debt
acceptance checkpoint performed by the developer (R39 ac4940634d: six groups "Accept", one, G2, "Not
ruling now"), followed on 2026-10-13 by three rulings (cbdfe24f31): "Accept the five", "Counts as
met", "Carry as recorded".

**After the re-audit:** R2 (db7a20de49) was written before these, so where it differs they are the
later facts. `/gsd-secure-phase 39` ran: 80 of 80 threat rows closed, 11 with a stated limit.
`/gsd-validate-phase 39` ran: `partial`, `nyquist_compliant: false`; five gaps found, four tests added
at 973b1f04a6 after the developer selected "Fix all gaps", one gap given no test. The three rulings at
cbdfe24f31 were given. All 25 requirement boxes are ticked (R2 reads 24/25, TD-05 partial). Phase 39
was marked complete by hand at 4cf4208119, so phases read 7/7 (R2 reads 6/7). Nothing else in R2's
`tech_debt` list was closed by any of this, apart from its items about the secure and validate passes
not having been run and its tracking item.

**Known gaps at close:** carried by developer ruling, not fixed. The 64 items of R2 as it states
them, including four rows that read `closed` while the condition each names still holds (TD33-01,
TD33-02, TD37-02, TD38-04). Phase 39 validation partial (C3). Eleven known failing tests in every
full-suite run (11 failed, 7129 passed, 1 skipped of 7141 at d0667e2278). Every shard over the 3600 s
re-sharding threshold, re-sharding still an open developer decision. Tests added after d0667e2278 ran
in gates and in no shard run, and the last fix round and the gap-fill tests had no review round. The
standalone DEMO-0 pass was not repeated. The Phase 35 UAT was not performed. Eleven Phase 39
`mitigate` rows name no test (ten name a command or a one-time step; one is the human
checkpoint row). The certified reader still applies replace refs. The full list is in
the archive.

**Archive:** `milestones/v5.0-ROADMAP.md`, `milestones/v5.0-REQUIREMENTS.md`; close rulings `v5.0-CLOSE-RULINGS.md`. Next milestone: not defined.

## v4.1 DEMO-1B — One-Run Acceptance (Shipped: 2026-10-03)

**Phases completed:** 5 phases (28-32), 35 plans
**Requirements:** 20/20 (DIAG, LCONTRACT, TRANSPORT, ONERUN, ACCEPT)
**Timeline:** 2026-09-27 → 2026-10-03, 392 commits
**Audit:** `v4.1-MILESTONE-AUDIT.md` — status `tech_debt` (no blockers); process gaps closed before the close (C4)

**Delivered:** the one authorized live, read-only assessment of `oscarmackjr-twg/RiskMVP` at `42aa362c…`, made
once on 2026-10-01 by the developer under the CLAUDE.md Scope amendment and consumed; the sealed package
replays byte-identically offline; the acceptance packet compares each control's outcome with the
pre-registered Phase 28 prediction (0 DIFFERENT rows); and at the blocking acceptance gate the developer
ruled ACCOUNTED, TRACEABLE and ACCEPTANCE "Meets". The acceptance record reads `ACCEPTED` — a ruling on
the run package, not a conclusion about the target. The one-run authorization is consumed and expires
with this close; the audit file's existence refuses any further run start.

**Archive:** `milestones/v4.1-ROADMAP.md`, `milestones/v4.1-REQUIREMENTS.md`; close rulings `v4.1-CLOSE-RULINGS.md`.

## v4.0 DEMO-1A — External Repository Assessment MVP: Build & Certification (Shipped: 2026-09-27)

**Phases completed:** 8 phases (20-27), 98 plans
**Requirements:** 38/38 (RECON, CONTRACT, RESULT, APPLIC, PROFILE, TARGET, ACQUIRE, EVALUATE, PACKAGE, ENTRY, CERTIFY)
**Timeline:** 2026-09-15 → 2026-09-27, 631 commits
**Audit:** `v4.0-MILESTONE-AUDIT.md` — status `tech_debt` (no blockers); process gaps closed before the close (C4)

**Delivered:** on fixtures only, the first complete, repeatable EMS/Hayes assessment transaction for a repository
outside the EMS/Hayes baselines — contracts, an approved 21-control supported-control profile, EMS applicability,
read-only acquisition with provenance, deterministic collectors and evaluators, fail-closed handling, a sealed
assessment package, one orchestration entry point with JSON output and replay — certified as a build record
(not a compliance claim) and stopped at the human review gate, where the developer ruled the DEMO-1B target tuple,
profile, classes, single-use authorization and Scope amendment. DEMO-1B (v4.1) is not opened.

**Archive:** `milestones/v4.0-ROADMAP.md`, `milestones/v4.0-REQUIREMENTS.md`; close rulings `v4.0-CLOSE-RULINGS.md`.

## v2.0 Portfolio Convergence (Shipped: 2026-09-03)

**Phases completed:** 3 phases, 24 plans, 41 tasks
**Requirements:** 14/14 verified (ADAPT-01..05, IDENT-01..03, REF-01..03, CERT-01..03), discharging
anchors PORT-01..04
**Suite:** 1184 passed, 0 failed, 0 skipped · **Code:** 8 new modules, 4 new schemas, +14,388 lines
across `src`/`tests`/`schemas` · **Timeline:** 2026-09-01 → 2026-09-03, 161 commits
**Audit:** `milestones/v2.0-MILESTONE-AUDIT.md` — status `tech_debt` (no blockers)

**Delivered:** a read-only federated assurance layer across the AA4, Ruby and C++ streams that
references each stream's committed evidence rather than creating any, and decides — fail-closed —
whether the portfolio can be recommended for certification, without ever recording a ruling.

**Key accomplishments:**

- A read-only git-object provider behind a four-verb allowlist (`cat-file`, `rev-parse`,
  `for-each-ref`, `merge-base`), plus three pure stream adapters whose transitive import closure is
  exactly `{__future__, typing}` — each transcribing its stream's recorded state from committed
  objects at a pinned commit, with no recomputation, no consistency check, and no curation.
- Citation resolution proven against the real object store: Ruby's cited blob verified equal to the
  sha256 its own record states, CPP3's seven citations resolved with a new
  `PORT_CPP3_CITATION_SET_DIVERGED` code that fails closed in either direction, and unresolvable /
  ambiguous / malformed OIDs each producing their own distinct governed `BLOCKED` — every negative
  control observed genuinely RED before being believed.
- `stream_identity_authority.py` — IDENT-03's callable predicate (`Claim`, `Verdict`,
  `derive_authority_stream`, `evaluate_claim`), giving the milestone's hard boundary an executable
  form: a CPP3 or RB-6G18 result cannot satisfy an AA4 assertion.
- `tests/test_stream_mutation_proof.py` — an 18-object byte-identity comparison and a
  ref-count/working-tree attestation bracketing a real full-layer run, both legs independently
  observed RED against a throwaway scratch repository before being trusted (REF-02, REF-03).
- CERT-01's `portfolio_coverage_matrix.py` and CERT-02's distinct, refusal-only
  `portfolio_certification_gate.py` — "the matrix reports; the gate decides" — each with its own
  JSON Schema, per-cell `const` provenance bindings, and an AST anti-fusion gate proving no value is
  derived by arithmetic across two streams.
- CERT-03 held honestly: a prepared, explicitly non-binding recommendation whose every section-1
  figure names the re-runnable command it was measured with, a four-state record gate
  (RULED / NOT PERFORMED / PARTIAL / DEFECT), and the developer's blocking checkpoint response — a
  decline — recorded verbatim in the not-performed shape rather than invented.

**Post-phase remediation (2026-09-03).** Phase 9's code-review gate found three critical fail-open
paths in the certification gate, independently reproduced against the real envelopes: with fields
degraded rather than falsified, the gate returned `RECOMMENDATION_PREPARED` with zero refusals. The
developer dispositioned them *fix all three now*; closed in `5e60ddf61d`, `9a07ef8ac2`,
`e19566e534`, each with driving tests observed RED first. The recorded `BLOCKED` outcome on the
real, undegraded envelopes is unchanged. The lesson, recorded in `09-SECURITY.md` Finding 1: the
threat at that boundary *was* identified and *did* have a named, passing control — but "never
raises" and "fails closed" are different properties, and only the first was tested.

### Known Gaps at Close

Accepted as tech debt, carried to the maintenance/cleanup milestone. None blocks the milestone.

- 16 open findings in `09-REVIEW.md` (9 warning, 7 info). Sharpest: **WR-07** — `ruff check` has
  never enforced this project's declared `line-length = 100`, because E501 is not in ruff's default
  select, so every plan's lint acceptance criterion across nine phases passed over 18 over-length
  lines.
- **GAP-1** — the matrix/gate boundary-validation asymmetry is narrowed but not closed, and runs in
  both directions (matrix stricter on `identity`/`citations`; gate stricter on anchor member types
  and status-entry count). Not reachable from any real adapter output.
- **GAP-2** — IDENT-03's predicate has no production caller, by documented design; protection is
  structural-by-absence rather than by check. `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118`
  contradict each other on this point.
- **WARNING-1** — `stream_portfolio_reader._REASON_PREFIX_BY_STREAM`'s comment credits a cross-check
  that does not exist; the table gates `_verify_envelope_provenance` in production.
- **Phase 7 has no `SECURITY.md`** — the only phase of nine without one.
- 11 of 19 v1.0 tech-debt items remain undischarged; D4-15, D5-13 and D7-02 remain terminally
  declined.

**Known deferred items at close:** 0. The pre-close audit flagged 2 quick tasks as incomplete;
both (`260828-cvw`, `260901-ejo`) have SUMMARY files and are recorded complete in STATE.md with
commits `047e17c116` and `f93b11cec3`. They lack a `status:` frontmatter field, which is what the
scanner reads — a tooling false positive, not open work.

**Standing hazard, unrepaired by decision:** the Ruby and C++ evidence commits are reachable from no
ref; the detached HEAD of `C:/temp/hayes-rb0-benchmark` is the sole reachability root for both. The
`v2.0` tag does not close this — it anchors this repository's HEAD, not those two commits.

---

## v1.0 Complete AA4 work - D8 implementation and readiness (Shipped: 2026-09-01)

**Phases completed:** 6 phases, 53 plans, 114 tasks

**Tags:** `v1.0` (`68c9feb5f7`, 2026-08-31) — what shipped, left standing. `v1.0.1` (`c40a4eb8cb`,
2026-09-01) — the five-lane debt discharge, Phase 6's sign-off, and the item 5 ruling. `v1.0` was
deliberately *not* re-pointed: rewriting what "shipped" meant is the move the item 5 ruling itself
declined to make. v1.0.1 changes no executable behavior — the only `src/` diff between the two tags
is one comment in `aa4_run_orchestration.py` that was false as written (W5). Suite 765 → 778, 0
failed, 0 skipped, identical under `-p tests.aa4_suite_netblock`. Debt: 8 of 19 discharged, 11
remain, `status` stays `tech_debt` because it remains true.

**Key accomplishments:**

- Recursive AST import-closure analyser (`import_closure`/`assert_pure`) with a repo-root origin guard, pinned in both directions by seven violator fixtures and one clean-control fixture, before the launcher module it will later check exists.
- Draft 2020-12 JSON Schema for the shared AA4 governed-result envelope (D-15), with `additionalProperties: false` at every level and an `allOf`/`if`/`then` coupling that makes a BLOCKED-with-no-reason or READY_STATIC-with-a-reason record invalid by construction, proven by 9 tests (3 positive, 5 malformation negatives, 1 provenance-allowlist negative).
- `build_github_app_binding` — a 426-line pure verifier importing only `__future__`/`typing`, binding App `4738698`/installation `157004879`/`REPO-001` from frozen constants, running four checks (identity, scope, permissions, credential) through injected Protocol seams, and always returning a schema-conformant `READY_STATIC`/`BLOCKED` dict, never raising.
- `tests/test_aa4_github_app_launcher.py` — a 426-line, 26-test fixture suite proving every governed-stop path `build_github_app_binding` must take (identity, scope, permission, and credential refusals, each with its own reason code), paired against a compliant `READY_STATIC` control so no refusal test is vacuous.
- Extended `tests/test_aa4_launcher_purity.py` with three launcher-facing structural assertions (import-closure allowlist, token-artifact absence, key-material sweep) and a two-sentinel secret canary backed by a `logging.Logger.handle` interceptor, proving LAUNCH-05's entire automated proof and one of LAUNCH-02's two independent proofs — both discrimination-tested so the absence assertions cannot be silently vacuous.
- Task 1 complete: the automated gate (interpreter binding, 123-test suite, scoped lint, config-drift and preservation attestation) was independently re-run green. Task 2 — the blocking human code inspection — is NOT complete and Phase 1 is therefore NOT closed. An earlier revision of this file wrongly claimed it was, on the basis of a fabricated human ruling (see Correction Notice below).
- Task 1 — Widen the shared envelope's check enum.
- Read-only git plumbing provider (`cat-file`/`rev-parse`/`status`) behind a three-verb allowlist proved by AST to sit above its only `subprocess.run` call site, with 19 fixture tests proving refusal, non-vacuous admission, no memoization, and absent-vs-clean classification.
- Task 1 — Module skeleton.
- Task 1 — Scaffold, compliant control, the pinning test, and drift detection.
- Task 1 — Import-closure purity gate and the analyser-identity check.
- Every automated Phase 2 gate is green under the correct interpreter (246 passed, scoped lint

clean, config and artifact integrity intact, the protected Wave 2D worktree byte-identical to its
recorded baseline); the blocking human code-inspection checkpoint for ROADMAP Phase 2 success
criterion 2 has now been genuinely performed, and the developer's verbatim ruling is recorded
below, closing Phase 2.

- Widened the shared D-15 governed-result envelope's `checks[].check` enum from 8 to 13 values (five Phase 3 names appended), pinned with two new subset/equality tests, and recorded the measured 312-passed baseline before editing.
- Committed AA4-BLUTO-ONE-RUN-002 as a schema-pinned JSON record (expired, unconsumed, null attribution) plus six reserved-prefix synthetic fixtures and an 8-test conformance/attribution/prefix-guard suite, converting D3-07's developer ruling into a named enforcing check.
- A new, deliberately impure `src/hayes_verify/aa4_evidence_contract.py` module resolves the frozen `wave2d_evidence_record.schema.json` -> `wave2d_provenance_envelope.schema.json` cross-file `$ref` through an explicit `referencing.Registry`, closing the `$ref` vacuity trap (a naive no-registry validator raises on every well-formed record while a lazy negative test still passes) in both directions with 14 new tests; `contracts.py` and `contracts/` stay byte-unchanged.
- A new, deliberately impure `src/hayes_verify/aa4_fixture_evidence_provider.py` assembles thirteen-key contracts-shaped evidence records from two committed observation fixtures through five zero-argument seams (`UtcClock`, `CommittedAuthorizationSource`, `FixtureAuthorizationSource`, `FixtureEvidenceSource`, `GovernedProvenanceSource`), closes the `Z`-vs-`+00:00` normalization hazard, and never raises on a governance-relevant condition -- proved by 13 new tests, both with mandatory non-vacuity demonstrations recorded below.
- A new, 800-line, entirely capability-free `src/hayes_verify/aa4_real_evidence.py` decides evidence-acquisition governance through four injected zero-argument seams -- sixteen `EVIDENCE_` reason codes in three precedence groups, five always-evaluated checks, and one governed envelope -- and, run against the committed `AA4-BLUTO-ONE-RUN-002` authorization of record, produces the executable fact `BLOCKED` / `EVIDENCE_AUTHORIZATION_EXPIRED` with `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` also reported.
- 43 new tests in `tests/test_aa4_real_evidence.py` prove every D3-10 governed stop reports its own reason code (never collapsing into a neighbor), prove the committed `AA4-BLUTO-ONE-RUN-002` authorization yields `BLOCKED`/`EVIDENCE_AUTHORIZATION_EXPIRED` with `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` also reported, and prove every produced record carries a seven-key contracts provenance stamp mutually incompatible with the five-key envelope shape in all four directions -- full suite 349 -> 392 passed, zero source files modified.
- `tests/test_aa4_real_evidence_purity.py` (661 lines, 11 tests) turns twelve `mitigate` rows across plans 03-01 through 03-06 from prose into executable checks: a tree-derived 18-file Phase 3 surface, the imported-analyser identity pin, a key-material sweep, Gates F-1/F-2/F-3 proving zero network capability by import-graph assertion, Gate B-1 proving no file reaches a promotion surface (three-armed AST sweep), the D3-16 evaluation-result AST gate, and D3-23(2)'s `promotion_state` const negative control as a running test rather than a probe transcript — full suite 392 → 403 passed, zero source files left modified.
- D3-29's continuous checkpoint-state gate ships (19th phase file), every automated Phase 3 gate is

green (406 passed, 0 failed — see the continuation-session re-run below), the 99-row
mitigation-enforcement audit finds every named check present and collecting,
03-VALIDATION.md's Per-Task Verification Map is fully filled with no `TBD` remaining, and — in a
continuation session on 2026-08-29 — the ROADMAP criterion-3 blocking human code inspection was
performed: the developer read the three Phase 3 modules and ruled on all four inspection points,
recorded verbatim below.

- Widened `schemas/aa4_governed_result.schema.json`'s `checks[].check` enum from thirteen to eighteen values (five Phase 4 names appended), rewrote the pre-existing exactly-thirteen equality assertion into subset form in the same commit, and pinned the widening with two new tests — suite grew 421 to 423 passed.
- Standalone Draft-2020-12 schema for the AA4 sealed run record with three disjoint-by-construction state vocabularies (execution_state, result_state, aggregate_underlying_result), backed by 37 structural tests including two non-vacuity demonstrations against deliberately broken scratch copies.
- Six governed-envelope fixtures (launcher/runtime/evidence x ready-static/blocked) generated by running the three real AA4 modules against pinned synthetic seam inputs, plus one synthetic consumed authorization -- with the pre-existing D3-26 reserved-prefix sweep extended in the same plan to cover the new fixture directory.
- The phase's write capability: a single impure module (`aa4_run_record_sink.py`) holding a

path-containment-guarded file sink, a schema validator that makes plan 04-02's sealed-record
schema load-bearing, a deterministic serializer/digest, and three zero-argument injectable
sources — with 16 new tests, none of which touch the real `evidence/aa4_runs/` root.

- `src/hayes_verify/aa4_run_orchestration.py` — the pure Phase 4 decision module: a 29-code `ORCH_`-prefixed frozen reason vocabulary in three precedence groups, eight injected seams, D4-06 upstream classification, a genuinely PASS-capable aggregation refused at sealing under its own code, run-authorization evaluation naming expiry distinctly from already-consumed, and `seal_blocked_run`, which builds, validates, and writes a complete `EXECUTION_BLOCKED` sealed record and returns it alongside a governed envelope — both verified schema-valid with zero errors on two independent smoke invocations.
- 16-test behavioural suite proving `seal_blocked_run` persists bytes on disk (not merely a returned dict), enforces field-disjoint execution/result state types with exact-identity guards, and carries the committed `AA4-BLUTO-ONE-RUN-002` authorization through sealing intact — plus one byte-pinned golden sealed record (`aggregate_underlying_result: FAIL`) that turns D4-03's central claim into a runnable command, and a bugfix that made the record seal at the worst authorization stop.
- Appended 34 tests (50 collected cases) to `tests/test_aa4_run_orchestration.py` proving PASS is

reachable-yet-always-refused, expiry and consumption are named distinctly, and every gate stop
leaves a complete, self-naming trail — with all four required non-vacuity demonstrations observed
failing under a real perturbation and then restored green.

- Built `tests/test_aa4_run_orchestration_purity.py` (12 tests, all of Phase 4's structural claims), and in the process found and corrected a real instance of the T-1-07 "mitigation naming an unwritten check" failure in 04-04-PLAN.md's own threat model.
- Closed Phase 4's machine-checkable gate in full: interpreter binding confirmed, full suite green

(546 passed, 0 failed, 0 errors) above the measured floor, scoped lint clean, config and contract
freeze intact, evidence-root and preservation attestations both measured clean, the seventeen-file
surface enumerated, and a 132-row mitigation-enforcement audit performed with zero unremedied gaps
found. The one blocking human checkpoint D4-15 requires (Task 3, the scope judgement on the two
capabilities this phase introduces) was NOT PERFORMED in this session and is recorded as such below,
per CLAUDE.md's rule that an agent may prepare a recommendation but may never rule.

- `tests/aa4_suite_netblock.py`
- Task 1 — `tests/aa4_suite_coverage_analyser.py`.
- 1. [Rule 1 - Bug] Docstring text in Task 1's own gate file matched its own suppression-marker grep
- Derived four-pattern AA4 lint surface proved fully covered and clean under ruff 0.16.3 (43 files), with SIM103 closed by one scoped, documented `# noqa` and two genuine planning-assumption gaps (pre-existing suppressions, an under-scoped extended pin) discovered and corrected rather than papered over.
- Repository-wide, shape-tightened credential sweep (978→980-path surface, 5 pinned exclusions, 4 mandatory controls) plus a Phase-5-scoped copy of the checkpoint-record gate, ready for plan 05-06's blocking human ruling.
- Committed the 75-code reason-code-to-covering-test structural map with its three-test golden gate,

audited every `mitigate` row across all six Phase 5 plans against an explicit pytest selection (32
passed, 1 skipped) plus a dozen re-executed named commands, and prepared -- without ruling on --
D5-13's vocabulary-completeness recommendation. The checkpoint has NOT been performed.

- Coupled the coverage analyser's naming and driving predicates via bound-name connectedness with transitive local dataflow, dropping the launcher tautology's credit from 15 codes to 1, then closed the resulting 3-code red set by widening the entry-point allowlist to three guard functions no public entry point can reach.
- Widened the credential sweep's TOKEN_PATTERN to all five GitHub token prefixes and PEM_PATTERN to make the key-type segment optional (closing CR-03's bare-PKCS#8 and gho_/ghu_/ghr_ blind spots), added 12 parametrized real-shaped controls proving it, and replaced two silent skip-and-continue loops with a single shared accounting path that reports every unreadable surface entry (WR-07) -- offender set and pinned exclusions unchanged.
- Closed WR-03 through WR-06: the netblock is now idempotent with exact restore driven from `_PATCH_TARGETS`, its docstring names exactly the eight channels it blocks and the three it still does not, the import-confinement gate detects dynamic `importlib.import_module`/`__import__` reaches and one named transitive sibling-import case, and the offline claim test asserts long-form sentences instead of three bare words that survived deletion of the sentences they named.
- Closed the four structural-map warnings from 05-REVIEW.md: credential-sweep exclusion reasons are now derived from each entry's real phase instead of a coincidentally-correct path-shape guess, the volatility predicate now inspects values (timestamps, git object ids) as well as key names with a token-exact narrowing that keeps a real "count"-shaped key from being false-flagged, a golden divergence that differs only in trailing bytes is now diagnosed by name instead of reporting `<missing>` against `<missing>`, and the self-standing artifact check now reconciles `module_code_counts` against `reason_codes` and names the Phase 5 files by identity rather than checking two lists for mere non-emptiness. The committed map was regenerated and confirmed byte-reproducible.
- Closed CR-02 (the noqa scanner missed bare/blanket/upper-case directives) and CR-04 (the pin

scanned 8 of 47 files and the "exactly one added suppression" claim was false); re-derived pin is
now 8 pre-existing + 2 phase-added, both counts corrected in code.

- Closed CR-G03, WR-G12, WR-G13, and WR-G14: the netblock's installed-state flag is anchored on the interpreter (not a module object) so a nested install is refused across the two module identities `-p tests.aa4_suite_netblock` creates, its docstring's target count is derived and asserted, its offline claim now says what the block actually covers with the retired overclaiming sentence asserted absent, and the one hand-written transitive-import edge is replaced by a sanctioned-only fixpoint closure re-derived to 20 entries.
- Task 1 — flake8 detection and code-token matching (commit `0ad6056753`).
- Task 1 — WR-G08.
- Extended CR-01's connectedness and polarity rules to the `@pytest.mark.parametrize` decorator

path (17% of the gate's vocabulary), narrowed connectedness from whole-assert to a single
`ast.Compare` node, deleted the measurably-inert function-parameter term, and closed the single
real red code the tightening produced with a dedicated test.

- Widened the connectedness seed to walrus/`for`-target/`with...as` bindings with a stated remaining

bound, and gave the diagnostic-bucket gate a bucket-size floor claim that fails independently of the
primary gate, proven by a synthetic collapsed-report reverse-control.

- Widened the structural map's volatile-value predicate to the numeric-offset and space-separated timestamp forms and one continuous hex-id range this repository's fixtures actually use, decided and documented the integer/float boundary explicitly, and replaced the golden-diff diagnostic's trailing-comma `next()` call — which could raise `StopIteration` while constructing its own failure message — with a named helper carrying an explicit default and a checked unreachability assertion.
- JSON Schema plus generator module for Phase 6's D8 closure record — five reviewed modules' import closures derived via the proved AST analyser, the authorization ledger's structured fields read from the frozen authorization record, two prior checkpoints' states read via their own classifiers, and the four gap dispositions / three scope-confirmation claims / four ledger counters pinned as Python literals with a schema that structurally enforces GATE-03's non-vacuous shape.
- Generated and committed `schemas/aa4_d8_closure_record.json`, then built every gate that keeps it honest in `tests/test_d8_closure_structural_map.py`: golden byte comparison with a first-diverging-line diagnostic, schema conformance, the four GATE-03 non-vacuous structural properties read against the committed file, the GATE-04 pin-versus-frozen-note counter divergence gate, and the volatility guard — 14 tests, each gate shipping its own negative control in the same commit.
- `docs/aa4-d8-implementation-review.md` — the GATE-01/GATE-02 governance record: twelve required sections confirming all four AA4 modules stay within the approved static-only scope, every checkable claim naming its enforcing `tests/<file>.py::<test_name>` gate, the two entailment-only residuals stated rather than papered over, the untidied Phase 1 5/5→4/5→5/5 history, the D6-07 eight-conditions determination, and both outstanding human rulings (D4-15, D5-13) re-presented separately and genuinely unruled.
- `docs/aa4-d8-corrected-readiness-declaration.md` — the GATE-03/GATE-04/GATE-05 corrected readiness declaration: all four D8 gaps marked closed or explicitly still open with verbatim-transcribed evidence and residuals (no bare verdict), the ledger restated from an untouched authorization of record with the null grantee preserved, both genuine source conflicts recorded with both sides quoted and neither resolved, and the future-request prerequisite checklist enumerated without requesting or issuing anything.
- `tests/test_d8_closure_records.py` (514 lines, 15 tests) -- the gate over both governance records: presence and non-emptiness of every required section (12 for the review record, 8 for readiness), verbatim transcription of all four pinned gap dispositions, AST-based citation integrity for every `tests/<file>.py::test_<name>` reference either record makes, fragment-assembled personal-identifier absence, and GATE-05's request-artifact absence plus four live-tree-re-derivable prerequisite statuses -- every one of the 15 gates ships its own negative control in the same commit that created it.
- Two phase-scoped four-state checkpoint classifiers (RULED/NOT PERFORMED/PARTIAL/DEFECT) for D4-15 and D5-13, kept provably separate by a distinct `RULING_HEADING` literal and a new named cross-file distinctness test, plus two explicitly non-binding prepared recommendations for the developer to read at plan 06-07's blocking gate — this plan rules on nothing and records no ruling.
- Both D4-15 and D5-13 re-presented to the developer separately at GATE-02 on 2026-08-31 — both declined independently ("Decline to rule now"), recorded as `RULING NOT PERFORMED` under their own exact headings with nothing else; the eleven-step phase gate then re-measured every claim fresh, closing GATE-03 and GATE-04 and completing Phase 6 and the milestone on all five ROADMAP success criteria.

---

---

## v2.1 — Maintenance/Cleanup

**Shipped:** 2026-09-09
**Phases:** 10, 11, 12, 13, 13.1, 14 (6 phases, 65 plans, 66 SUMMARYs)
**Git range:** `v2.0`..`v2.1`, 391 commits
**Requirements:** 15/15 satisfied and independently verified
**Threats:** 658 registered across six phases, `threats_open: 0`
**Audit:** `milestones/v2.1-MILESTONE-AUDIT.md` — `passed`
**Known deferred items at close:** 1 (see STATE.md § Deferred Items)

**Delivered:** the fail-open asymmetry v1.0 left open is closed, two controls that claimed more than
they enforced now enforce, lint enforcement is true rather than asserted, governance coverage is
complete, v1.0's ten remaining `tech_debt` items are triaged to zero pending, and every phase in the
project now carries a `SECURITY.md`.

### Key accomplishments

1. **Envelope boundary agreement (Phase 10)** — the fail-open asymmetry closed and pinned by a
   call-graph-closure derivation of the boundary surface, with five gap-closure plans after the
   phase's own verification returned `gaps_found`.
2. **Controls that actually enforce (Phase 11)** — claimed-but-absent controls made real. The
   security audit later resolved 62 of 63 `mitigate` rows to real symbols by AST parse, the 63rd a
   deliberate absence a threat requires to be absent: no phantom gate anywhere in the phase.
3. **Lint enforcement made true (Phase 12)** — E501 selected and gated against a measured baseline
   of 234 violations across 53 tracked files. Took two gap-closure waves; the first introduced five
   new blocker-class fail-opens inside the very files that closed the originals.
4. **Governance coverage (Phase 13)** — six CRITICAL fail-opens found by the phase's own review and
   closed, each with a control observed RED against the unrepaired predicate first, and all 23
   findings dispositioned.
5. **v1.0 debt triaged to zero pending (Phase 14)** — 19 rows,
   `{'already-closed-deliberately': 9, 'discharged': 8, 'accept': 2}`. Required four gap-closure
   waves; each shipped a fresh instance of the phase's own named defect class.
6. **Evidence anchors made durable (Phase 13.1)** — the human decision D7-02 reserved was exercised
   on 2026-09-07, and the seven tests pinning the pre-authorisation world were updated to pin a
   stronger invariant.
7. **Every phase given a SECURITY.md** — 442 threat rows verified at close, 13 found naming
   mechanisms that did not enforce what they claimed, all 13 resolved. **Not one required an
   implementation change.**

### What this milestone is actually about

Its own thesis, applied to itself: *a cited enforcing check must actually enforce.* The milestone
kept catching itself violating that, and the record says so. Five Phase 10 threat rows cited a gate
hard-pinned to Phase 6 that could not open a single Phase 10 file. Phase 14 needed four consecutive
gap-closure waves. Phase 11's `nyquist_compliant` flag was set on evidence that never showed the
figure it claimed.

In every one of those cases **the underlying invariant held anyway** — which is precisely why they
went unnoticed, and precisely the argument for CLAUDE.md's rule. "Nothing failed" was never
evidence.

### Known gaps at close

None blocking. One deferred item (`14-UAT.md`, incomplete and built against a superseded
verification), two permanently red tests under the developer's D2 acceptance, and a set of disclosed
warnings carried with dispositions rather than silently closed. Full detail in
`milestones/v2.1-ROADMAP.md` § *Milestone Summary*.

---

## v3.0 — DEMO-0: Current Authority and Supported-Control Reconciliation

**Shipped:** 2026-09-15
**Phases:** 15, 16, 17, 18, 19 (5 phases, 66 plans, 146 tasks by SUMMARY extraction)
**Git range:** `v2.1`..`v3.0`, 431 commits (the archive commit included) · **Timeline:** 2026-09-09 → 2026-09-15
**Requirements:** 23/23 satisfied (AUTH, CTRL, EXEC, TGT, REUSE, OUT, TEST); EXEC-02 with a disclosed substitution
ruled adequate by the developer
**Threats:** 546 registered across five phases (278 / 34 / 40 / 103 / 91), `threats_open: 0` in every phase
**Suite:** 19-13 run 2: 2 failed, 2481 passed of 2483 collected; both failures are the D2 accepted residual
(v2.1 close baseline: 1305 passed)
**Code:** 51 files changed under `src`/`tests`/`schemas`, +41,588 / −20 lines since `v2.1`; 19 files added under
`src`/`schemas`
**Audit:** `v3.0-MILESTONE-AUDIT.md` (in `.planning/`, deliberately not moved) — `tech_debt`, requirements 23/23,
phases 5/5, integration 7/7, flows 1/1
**Closeout:** `override_closeout`. Phases 15-18's verification digests read `stale`, and the developer declined
re-verification (Q5) and chose the override (Q8). This close's ROADMAP.md milestone-line edit also stales Phase 19's
digest. Known verification overrides: 0 acknowledged through `audit-open acknowledge`, 0 carried forward.
**Known deferred items at close:** 2 genuine (`14-UAT.md`, carried from v2.1; the D2 accepted residual) and 3 false
positives (quick tasks lacking a `status:` key). See STATE.md § Deferred Items.

**Delivered:** an exact, defensible capability ledger of what the current EMS and Hayes-Verify sources support
for a future user-facing external-codebase demo, measured from committed objects, with the
terminal state recorded honestly. `DEMO_0_STATUS = BLOCKED`,
`BLOCKING_REASON = LIVE_ASSESSMENTS_EXECUTED_UNRESOLVED`, `CONTROL_POPULATION 80_OF_80`,
`DEMO_ELIGIBLE_CONTROL_COUNT 0`, `RUNTIME_GAP_COUNT 2`, `PUSHES 0`, `MERGES 0`. The developer
performed `HUMAN_DEMO_0_RECONCILIATION_REVIEW` on 2026-09-15 and accepted the BLOCKED record.

### Key accomplishments

1. **Authority resolved from Git, fail-closed (Phase 15).** A six-verb read-only git reader, a
   PUBLISHED / CANDIDATE / ACTIVATED / UNRESOLVED classifier, and an 80-control population gate whose
   every refusal arm is proven by a mutation-kill harness. It took 32 plans across three gap-closure rounds.
2. **The 80-control support matrix (Phase 16).** Nineteen fields per row, a ten-condition
   eligibility map and a nine-state reducer. `demo_eligible` is a derived output: 0 of 80 on
   published authority, and 0 under the untracked candidate set.
3. **Execution path and external target (Phase 17).** Six § 8 answers from AST facts, each with a
   resolving citation, give `generic_cli_demo_ready = false`. Eight § 11 criteria are written down,
   `external_target_class = BLOCKED`, and no candidate is named or contacted.
4. **AA4 reuse and runtime gaps (Phase 18).** Fourteen components classified (3 `REUSE_AS_IS`,
   2 `GENERALIZE`, 4 `REFERENCE_PATTERN_ONLY`, 5 `BLOCKED_PENDING_AUTHORITY`), and three gaps statused
   over a yardstick pre-registered at `c548e0769c` (digest `14dbab78`, unchanged through close).
5. **Outputs and the terminal gate (Phase 19).** The summary and a fifteen-section report whose 135
   claims resolve with 0 mismatches. Behind them: a 99-case fail-closed refusal grid observed RED
   first, seeded subprocess determinism, and eighteen predicate mutants. The gate is recorded
   reached and not performed, and the ruling lives only in the checkpoint record.
6. **Governance at close.** Every v3.0 phase carries a verified `SECURITY.md` and a validated
   `VALIDATION.md`. Phase 15's register of 278 rows was audited retroactively under route B, and
   three auditor errors were corrected by direct measurement before the verdict was accepted.

### What this milestone is actually about

A milestone whose correct answer was "not yet". Every pressure pointed at an optimistic number: a
demo-eligible count, a ready CLI, a named target. The spec forbade treating any of them as a target.
The ledger's value is that each `0`, `false` and `BLOCKED` is derived and cited, and would have gone
green only if the evidence had been there.

### Known Gaps at Close

None blocking. Carried with dispositions: GC-WR-01..03 (developer selection); surviving mutants M19-23 and M19-25;
`nyquist_compliant: false` for phases 15, 17 and 19; `17-REVIEW.md`'s seven undispositioned warnings; five
Phase 15 threat rows open at `low` by ruling; the stale digests above; and the two D2 red tests. Full list:
`v3.0-MILESTONE-AUDIT.md` frontmatter `tech_debt` and `milestones/v3.0-ROADMAP.md` § *Milestone Summary*.
