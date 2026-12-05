# Withdrawn gap-plan drafts 72-11 and 72-12

These drafts were withdrawn by ruling R-SR-S3 "Carry + withdraw (Recommended)" on 2026-12-05
(`.planning/v6.7-SHORT-ROUTE-PROPOSAL.md`, 5219f1f4b5). They are **not executed in v6.7**.

They are kept byte-identical to the pause-time drafts, as the starting point for the post-demo cleanup milestone.
They are renamed from `*-PLAN.md` so that no workflow reads them as pending plans.

| File | Was | sha256 |
|---|---|---|
| 72-11-DRAFT.md | 72-11-PLAN.md | 931566434f9ad0b167f0b2eb72cfa5ae01e61a747870384e6b1ab5afc36a5d34 |
| 72-12-DRAFT.md | 72-12-PLAN.md | 881d1e03a992c7dfe0f4f202d800a499a0ca899de0e8dcf86bc92ae93e691ab1 |

## Items carried to the cleanup milestone

- **CR72-CR-01 and CR72-CR-02.** Accepted by R-SR-S2. The rationale is in the proposal's S2.
- **CR72-WR-01..04 and CR72-IN-01..08.** Carried by R-SR-S3.
- The finding text is in `../72-REVIEW.md` (665129393b). The superseded dispositions are R72-E2..E21, as scoped in
  the proposal's S2 and S3.

## Plan-checker findings on the drafts (2026-12-05, one round; the drafts were never revised)

**Verdict: ISSUES**
- 6 blockers, 4 warnings, 5 info items.
- Threat audit, every row from the last `<threat_model>` block: 72-11 has 13 rows with 0 problems; 72-12 has 19
  rows with 0 problems.
- Dispatch check: PLANS 27, PROBLEMS 0.

### Blockers

- **B1. 72-11 acceptance at about line 356.** It expects a `cause_code=cause,` count of 1. HEAD already has 2
  (`run_service_entry.py:1512`, `:1522`), so the count after Task 2 would be 3.
- **B2. 72-11 lines 265 and 355.** It expects "three distinct RED lines". The three existing `_leg` tests already
  print matching lines, so the counts would be 6 and then 9.
- **B3. 72-12 SEAL_STATEMENT and the dispatch precondition.** They list only 2 of 72-11's 4 seal causes. On
  resume the own-root codes are seal causes (exit 30), not exit 35.
- **B4. 72-11 `test_the_foreign_record_seal_is_load_bearing`.** It disarms the record publish, not the WR-01
  clause.
  - Proposed fix: make a module-level `_V67_RECORD_SEAL_CAUSE` name read at call time, and patch it to None.
  - As drafted, T-72-74 names a check that does not enforce its clause.
- **B5. 72-11 step (4).** `tests/test_v67_consumption_record.py:378` and `:391` stay bound to the real
  `.planning`.
  - Once the v6.7 audit file exists, `:378` turns red permanently, which is the hazard R72-E15 was meant to
    avoid.
  - Proposed fix: inject `_own_root` into both tests, and check that every `_v67_inputs()` run in the file is
    injected.
- **B6. 72-12 new test vs its acceptance grep.** The literal "before any target read" in the test itself makes
  the expected `grep -c` of 0 impossible.

### Warnings

- **W1. 72-12 RED fixture.** It patches `V67_PLANNING_DIRECTORY` before the constant exists. Use
  `raising=False` in RED, as the 72-03 precedent did.
- **W2. 72-12 new statements.** They must be defined before the `CONSUMPTION_STATEMENTS` tuple
  (`tests/test_v67_run_package.py:1123`), or the module raises NameError at import.
- **W3. Run-command template.** No test ties the run command's `--repository-root` to the new own-root pin.
- **W4. Wave graph.** 72-09 and 72-11 were both in wave 9 after 72-08. Moot now that the drafts are withdrawn.

### Info

- **I1.** No expected value is stated for the `.upper()` grep in 72-11 Task 3. HEAD prints 3.
- **I2.** Coverage gaps in 72-11's legs:
  - At the consumption point, the pin clause and the own-`.planning` clause have no legs of their own.
  - SVC_OWN_ROOT_NOT_A_REPOSITORY has no named seal test.
  - The close-check leg disarms the whole helper rather than the close check alone.
- **I3.** Two agent picks narrow ruled wording:
  - The pin uses a lexical `path_key` compare where R72-E3 says "resolves to".
  - The root is copied at import, where R72-E16 says "read at call time".
- **I4.** For the v6.7 id, the own-root record/marker start check is redundant with the pin.
- **I5.** No trap findings: no new `run_service_*` module, no `.gitignore` edit, no RESEARCH.md line numbers, no
  byte-pinned file edited, and `_git_out` passes rule (l).

### The two open questions

- **(a) The SVC cause carried as `StoreRefusedError` inside the R44-06 handler.** Sound against the crash matrix.
  - The sited race plant keys on cause SVC_AUTHORIZATION_ALREADY_CONSUMED, which the real race still produces.
  - The 14-site count and the reason pins are unchanged.
  - Residual: it contradicts the class docstring ("STORE_* codes"). Pin that with a comment.
- **(b) The WR-01 leg as drafted.** It does not prove the clause is load-bearing; see B4.
