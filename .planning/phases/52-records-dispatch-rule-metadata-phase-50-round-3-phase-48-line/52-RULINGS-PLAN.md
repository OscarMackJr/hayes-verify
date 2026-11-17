# Phase 52 -- planning-time picks

## What this record is

Two judgement calls surfaced by the Phase 52 planner (2026-11-17) that no developer ruling names. The
developer had instructed "keep going unattended" in the main session; under that standing instruction the
orchestrator records each as an **agent pick, not a developer selection**, so it can be reviewed and
reversed. Neither is a code, count or assertion change (start ruling Q7 does not reach them).

## R52-01 -- the mapping readings (agent pick)

D52-01 ("The earning SUMMARY (Recommended)") puts each missing id into the one SUMMARY its traceability
row (`.planning/milestones/v6.1-REQUIREMENTS.md`) and phase VERIFICATION name as completing it. The nine
Phase 49 ids and five named ids (HTST-02, HTST-04, HSEAL-01, HSEAL-03, HSEAL-07) need a reading (four
bullets):

- **Phase 49 ids and `f8662d2902`.** All nine Phase 49 traceability rows also cite f8662d2902, 49-06's
  record commit (`49-HARDENING-RECORD.md`). It records the completion; it does not complete the work. Not
  counted: no id goes to 49-06.
- **HTST-02 -> 50-15.** Its row cites "the widened frame rules and their load-bearing tests, T-50-20
  accept, R50-18/R50-20 carries"; the highest plan among the cited commits and markers is 50-15 (the
  R50-20 carry). The alternative reading is 50-14, where the load-bearing tests landed.
- **HTST-04 -> 51-01.** Its row's phase column says 50, but the row (D51-03) and `51-VERIFICATION.md:77`
  both name 51-01's commit 3e187430b5 as what closed it.
- **HSEAL-01 -> 48-03, HSEAL-07 -> 48-03, HSEAL-03 -> 48-04** (added after the plan-checker's W5). Their
  traceability rows cite only earlier-plan items (HSEAL-01/07: 48-01 commits 3df70246c3, aea8725498;
  HSEAL-03: 3df70246c3 and R48-10 from 48-02). The pins follow the highest Source Plan in
  `48-VERIFICATION.md:102-108` (the 47-METADATA-CHECK precedent); 199ee615b2 `docs(48-03)` names
  HSEAL-01/04/07. The alternative reading is the earlier plan each row cites.

The pre-registered 17-file mapping in `52-02-PLAN.md` follows these readings; `52-METADATA-CHECK.py.txt`
re-derives them.

## R52-02 -- line citations that drift by one (agent pick: disclose, do not edit)

The ruled insert-only form (D52-01, D52-02) adds one frontmatter line per SUMMARY, so body line numbers
shift by one. The planner measured 13 citations that will read one line off at HEAD: 4 in
50-PREREGISTRATION-ADDENDUM, 1 in round-2 `50-VERIFICATION.md` (50-14-SUMMARY.md:240), 7 in
`51-RESEARCH.md`, 1 in `.planning/v6.1-MILESTONE-AUDIT.md`. Each still holds at the commit at which it was
written, and no test reads them at HEAD (the v6.1 packet's quotes are marker-sliced, line-checked only at
the cited commit). Pick: none is edited (round 2 must stay byte-unchanged under Q13; the audit is not
edited under the close rulings); the drift is listed by `52-METADATA-CHECK.py.txt`'s DRIFT leg and
disclosed in the 52-02 SUMMARY.

**Provenance.** Both picks are the orchestrator's, made 2026-11-17 under the developer's "keep going
unattended"; no AskUserQuestion was asked for them. They are put to the developer at the Phase 55 gate if
not reviewed earlier.

**Carried to the packet:** R52-01, R52-02

## R52-03 -- W52-01, the records check judged after the tracking commit (agent pick)

The Phase 52 verification (52-VERIFICATION.md, W52-01) found that `52-RECORDS-CHECK.py.txt --base 3c698a02d1`
prints `PROBLEM K4: ROADMAP.md bytes at HEAD differ from base`, PROBLEMS 1, at HEAD 3138046c41. Its K4
whole-file leg compares all of ROADMAP.md with P0; the planned hand-tracking commit 3138046c41 (made after
52-03 Task 3, as the plans required) ticked the 52-01..03 lines and the Phase 52 progress row. No Phase 48
line changed. Reproduced by the orchestrator. The check passed at aa945a34b4 and at 8eddc654d6 (the
verifier's in-memory reload: no problems, m1-m4 caught).

Pick: the check is recorded as judged at 8eddc654d6 (the last commit before Phase 52 tracking); neither the
check nor ROADMAP is changed in Phase 52; the KGOV-01 traceability row is corrected to say where the check
passed. This is the same class as V50R3-01 (a committed check judged at HEAD after later planned changes),
so it is carried to the Phase 55 gate with it, where the developer rules whether such checks are judged at
their phase commit or brought in line with HEAD.

**Provenance.** The orchestrator's pick, 2026-11-17, under the developer's "keep going unattended"; no
AskUserQuestion was asked for it.

**Carried to the packet:** W52-01, R52-03
