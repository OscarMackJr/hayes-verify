---
phase: 47-governance-records-debt-closed-by-record
verified: 2026-11-04T00:00:00Z
verified_at_head: b625cad72d
status: passed
score: 4/4 must-haves verified
overrides_applied: 0
---

# Phase 47: Governance Records & Debt Closed by Record Verification Report

**Phase Goal:** Before any code phase, the records that govern v6.1 are true. The Phase 40 rule-4
exception is recorded as lapsed and every v6.1 dispatch carries its plan's permitted-paths list (Q7);
each DEBT_ALL id that is already fixed or stale at HEAD is closed by a written record citing current
file:line; and the stale test name in `43-VALIDATION.md` and the missing `requirements-completed`
SUMMARY metadata are corrected by hand. No `src/`, `schemas/` or `tests/` file changes in this phase.

**Verified:** 2026-11-04, at HEAD `b625cad72d`
**Status:** passed
**Re-verification:** No (initial verification)

Agent-written by the verifier. It rules on nothing. Every command below was run by the verifier in
its own process; SUMMARY claims were used only as pointers. pytest was not run (orchestrator
instruction; records-only phase).

## Goal Achievement

### Observable Truths (ROADMAP § Phase 47 success criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | A written record states the CR40R4-16 lapse under Q7, the per-plan permitted `src/`/`schemas/`/`tests/` list carried by each dispatch prompt, and the always-forbidden set; later PLAN.md files can be inspected for the list | VERIFIED | `.planning/v6.1-DISPATCH-RULE.md` (committed 209ef83c27): quotes rule 4 verbatim (matches template :24-27, read by verifier); states the exception "has lapsed for milestone v6.1 under start ruling Q7"; quotes Q7 and Q8 selections verbatim, both matching `.planning/v6.1-MILESTONE-START-RULINGS.md:139,143,153,157`; requires heading `## Permitted paths (v6.1 dispatch rule)` in each v6.1 PLAN.md and that the dispatch prompt carry it verbatim; states "rules 1-3, the rest of rule 4, and rules 5-15 still bind" (template has 15 numbered rules, counted by verifier); forbids `pyproject.toml`, `.gitignore`, any `conftest.py`, `tests/__init__.py`, `generated/`, `contracts/`, sibling EMS tree (a superset of Q7's list, as D47-01 specifies). Template blob at HEAD and in the worktree: `6de48d7211c95dfedc017f5e04a99a8aa6ee85a7`; `git diff --quiet 829a95ebb3 HEAD -- .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md` exit 0; its last commit is d5bdb8462a (Phase 40). Both Phase 47 plans carry the heading (47-01-PLAN.md:54, 47-02-PLAN.md:66). |
| 2 | Each DEBT_ALL id closed by record cites a current file:line at HEAD that inspection confirms fixed or stale; every id not closed is listed against its owning v6.1 phase | VERIFIED | Check run by path: `47-DEBT-ALL-CHECK.py.txt` printed `ENTRIES packet=67 record=67 missing=0 extra=0`, `IDS expanded=107 record=107 missing=0 extra=0 duplicates=0`, `OWNERS 47 closed: 4; 47 fixed: 1; 48: 2; 49: 26; 50: 36; 51 gate: 35; 51 gate (no clear owner): 3; total 107`, `PROBLEMS 0`, exit 0; `--self-test` printed `SELF-TEST 5/5`, exit 0. Independent awk count of `> ` lines inside derived blocks of packet § DEBT_ALL (:1838-1991): 67; packet unchanged since 829a95ebb3. Record table: 107 rows, 0 duplicate ids. Exactly 4 CLOSED BY RECORD rows. Each cited line re-printed at HEAD by the verifier (see § B11 below). CR43-09 is still open at HEAD and listed OPEN owner 48. All 24 B6/B12 rows read `OPEN \| 51 gate` (verifier's own awk tally: 24 of 24). |
| 3 | `43-VALIDATION.md` names `test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate` and not the pre-43-08 name, by a line-neutral edit | VERIFIED | HEAD line 65 names the new test; old name count 0, new name count 1; 109 lines at HEAD and at 829a95ebb3; CR bytes 0; `git diff --numstat 829a95ebb3 HEAD` reads `1 1`; `--word-diff` shows the test-name token as the only change; one commit (7e16f65ce2). The test exists at `tests/test_run_service_entry_sources.py:191`; the old name appears nowhere in `tests/` or `src/`. |
| 4 | Each of the 27 ids appears in the SUMMARY that completed it, by hand, no `requirements.mark-complete`; `git diff --quiet <phase-start> HEAD -- src schemas tests pyproject.toml .gitignore` exits 0 | VERIFIED | `47-METADATA-CHECK.py.txt` printed `IDS v6.0=31 covered=31`, `MISSING `, `PROBLEMS 0`, exit 0; `--self-test` `SELF-TEST 2/2`, exit 0. Verifier's own scan (`verify47-meta.py`, scratchpad) over all 77 phase 40-46 SUMMARY files at HEAD: each of the 27 ids in exactly one SUMMARY, 0 CR bytes, and each inserted line is a single `+requirements-completed: [...]` line. `git diff --numstat 829a95ebb3 HEAD` on the 12 files: `1 0` each (12 lines). Traceability phases in `.planning/milestones/v6.0-REQUIREMENTS.md:190-220` match each SUMMARY's phase. `.planning/REQUIREMENTS.md` and `v6.0-REQUIREMENTS.md` are not in the 829a95ebb3..HEAD surface, so no helper ticked a box. `git diff --quiet 829a95ebb3 HEAD -- src schemas tests scripts pyproject.toml .gitignore` exit 0. |

**Score:** 4/4 truths verified

### B11 re-verification at HEAD b625cad72d (verifier's own `git show HEAD:<file> | sed -n`)

| Id | Cited line at HEAD | Reads as the record claims? |
|----|--------------------|-----------------------------|
| T-43-12 | `tests/test_run_service_crash_matrix.py:715` `def test_t_43_12_a_store_refusal_mid_run_or_while_sealing_is_sealed_by_the_next_invocation(`; record `44-VERIFICATION.md:261` "Phase 43 residuals T-43-12 and T-43-52: closed on the next invocation." (body :261-283 names this node and its legs) | Yes |
| T-43-52 | `tests/test_run_service_crash_matrix.py:794` `def test_t_43_52_an_exception_before_consumption_is_resumed_by_the_next_invocation(`; same record | Yes |
| T-43-14 | `tests/test_run_service_ledger.py:192` and `:479` (the two ledger tests); `44-02-PLAN.md:409` row "T-43-14 ... closed by the ledger: ..." naming both nodes | Yes |
| R5-IN42-01 | `tests/test_run_service_store_gates.py:17` (docstring on `vars(x)`/`locals(x)`), `:665` (`problems.append(f"namespace call with an argument: ...")`), `:1400` (plant `vars_of_tempfile_os` expecting `namespace call with an argument: vars`); `42-07-PLAN.md:93` T-42-50 now states the `vars(x)` refusal and names `test_the_no_delete_gate_fires_on_planted_modules`; `42-VERIFICATION.md:209` "resolved in the 42-07 restatement" | Yes |
| CR43-09 | `src/hayes_verify/run_service_entry.py:5-8` lists the module's own reads as request, authorization, pinned applicability and bound files; `:420` reads `retained.INDEX_NAME` inside `_expected_package_corpus` (:406, called at :1139 and :1819), which the list does not name | Still open, correctly NOT closed |

The B11 test run (`84 passed in 4.40s`) is executor-reported and was not re-run here. Since `src`
and `tests` are byte-identical between 829a95ebb3 and HEAD, the cited lines and tests are the ones
that run measured.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `.planning/v6.1-DISPATCH-RULE.md` | v6.1 dispatch rule (HGOV-01) | VERIFIED | Substantive; LF only; the plans of phases 48-51 cite it later (not yet written) |
| `47-DEBT-DISPOSITION.md` | 107 ids with disposition and owner (HGOV-02) | VERIFIED | LF only; GC43-IN-08 row reads `FIXED IN 47 (D47-06)` |
| `47-DEBT-ALL-CHECK.py.txt` | id-equality and rule check | VERIFIED | Rules at :135-202 cover closure outside B11, missing cited path or line, B6/B12 not at the gate, the FIXED post-state, the status phrase and heading. The check confirms a cited line exists, not what it says; the verifier checked content by hand (above) |
| `47-METADATA-CHECK.py.txt` | pinned mapping and R1/R2 re-derivation | VERIFIED | Rules at :68-151; run here |
| `43-VALIDATION.md` | line 65 fixed | VERIFIED | see truth 3 |
| 12 v6.0 SUMMARY files | one inserted frontmatter line each | VERIFIED | see truth 4 |

### Phase surface (verifier's `git diff --name-status 829a95ebb3 HEAD`)

23 paths: `.planning/ROADMAP.md`, `.planning/STATE.md` (orchestrator tracking commits dd00c055e1,
0f7b951abc, b625cad72d), the 12 SUMMARY files, `43-VALIDATION.md`, the 8 Phase 47 directory files and
`.planning/v6.1-DISPATCH-RULE.md`. Nothing is under `src/`, `schemas/`, `tests/`, `scripts/`,
`generated/` or `contracts/`, and neither `pyproject.toml` nor `.gitignore` appears.
`git diff --quiet 1e84ed5e89 HEAD -- CLAUDE.md` exit 0. The worktree's ` M CLAUDE.md` is the
developer's uncommitted swap and was not compared. Porcelain count after verification: 268 (= N0);
`CLAUDE.md` and `tests/demo3_run_request_draft.py` still ` M`.

### Behavioral Spot-Checks / Probe Execution

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| DEBT_ALL equality and rules | `./.venv/Scripts/python.exe .planning/phases/47-.../47-DEBT-ALL-CHECK.py.txt` | `PROBLEMS 0`, exit 0 | PASS |
| Its mutation self-test | same, `--self-test` | m1-m5 caught, `SELF-TEST 5/5`, exit 0 | PASS |
| Metadata coverage and mapping | `./.venv/Scripts/python.exe .planning/phases/47-.../47-METADATA-CHECK.py.txt` | `covered=31`, `PROBLEMS 0`, exit 0 | PASS |
| Its mutation self-test | same, `--self-test` | `SELF-TEST 2/2`, exit 0 | PASS |
| Independent SUMMARY scan | `./.venv/Scripts/python.exe <scratchpad>/verify47-meta.py` | 27 ids each in exactly one SUMMARY; 0 CR | PASS |

No `scripts/*/tests/probe-*.sh` is declared by either plan.

### Threat register audit (both plans, every row)

| Row | Disposition | Named check exists? | Run? |
|-----|-------------|---------------------|------|
| T-47-01 | mitigate | `git diff --quiet` + `git hash-object` on template; three shard tests exist | diff/hash re-run here (exit 0, blob matches); shard tests executor-run inside `137 passed` |
| T-47-02 | mitigate | `47-DEBT-ALL-CHECK.py.txt` rules :135-179; six B11 nodes exist | check re-run here; nodes executor-run (`84 passed`) |
| T-47-03 | mitigate | same check, ENTRIES/IDS lines, m1/m2 | re-run here |
| T-47-04 | mitigate | B6_B12 tuple (24 ids) and rule :198, m3 | re-run here |
| T-47-05 | mitigate | status-phrase and heading rules :200-202, m4; literal headings in dispatch rule | re-run here; headings present |
| T-47-06 / T-47-15 | mitigate | `git diff --quiet 829a95ebb3 HEAD -- src schemas tests ...` | re-run here (exit 0); surface printed by verifier |
| T-47-07 / T-47-18 | mitigate | `sha256sum CLAUDE.md`, porcelain for the two ` M` paths, N0 count | porcelain re-checked here (268, both ` M`); the sha is executor-reported |
| T-47-08 | mitigate | `hayes_verify.__file__` binding print | executor-reported only (no pytest run here) |
| T-47-09 / T-47-19 | mitigate | `ps -W` venv-python count | executor-reported only |
| T-47-10 | accept | rationale given (`.py.txt` not matched by `git ls-files '*.py'`) | verifier: `git ls-files '*.py'` lists 0 paths under phases/47 |
| T-47-11 | mitigate | insert-script reverse assertion; numstat `1 0` ×12 | numstat re-run here; insert script is executor scratch |
| T-47-12 | mitigate | `47-METADATA-CHECK.py.txt` (PINNED, R1/R2 at :127-151) | re-run here |
| T-47-13 | mitigate | tracking-file diff / name-status | verifier: REQUIREMENTS files untouched in range; ROADMAP/STATE only in orchestrator tracking commits |
| T-47-14 | mitigate | `(109, 0, 0, 1, True)` one-liner; numstat `1 1` | equivalent measured here (109 lines, old 0, new 1, CR 0, numstat 1 1) |
| T-47-20 | mitigate | FIXED post-state rule :183-190 and m5 | re-run here, 5/5 |
| T-47-16 | mitigate | template diff/hash; three shard tests | as T-47-01 |
| T-47-17 | mitigate | `tests/test_v6_closing_packet.py`, `tests/test_v6_closing_gate.py` | executor-reported `137 passed in 372.66s`; not re-run by instruction |
| T-47-SC | accept | rationale given | n/a |

Every mitigate row names a check that exists. Rows whose check can only be observed during
execution (T-47-08, -09, -19, the CLAUDE.md sha in -07/-18, the test runs in -01/-02/-16/-17) rest
on the executor's recorded outputs. No CLAUDE.md threat-model violation found.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| HGOV-01 | 47-01 | SATISFIED | truth 1 |
| HGOV-02 | 47-01 | SATISFIED | truth 2 |
| HGOV-03 | 47-02 | SATISFIED | truths 3 and 4 |

No orphaned requirements: REQUIREMENTS.md maps only HGOV-01..03 to Phase 47 (:131-133). The boxes
are still unticked and the rows read Pending. That is correct for a hand-tracked tick that waits on
this verification.

### Anti-Patterns Found

No TBD/FIXME/XXX markers in any file this phase created or in its inserted lines. The ignored
`__pycache__/47-DEBT-ALL-CHECK.py.cpython-312.pyc` (12:41, pre-dating this verification) is
ignored by git and does not change the porcelain count. Info only.

Info: across phases 40-46, LIVE-02/03/04 appear in more than one SUMMARY's `requirements-completed`.
They are pre-existing lists, outside the 27, and unchanged by this phase (47-02 truth: "the LIVE
lists ... are unchanged").

## Disclosures carried

- **R47-01 (Guard).** The guard denied 47-01 Task 1's verify one-liner because it contains the
  sibling-tree literal. The developer ruled "Checks run from script files (Recommended)"
  (5bd3afac91; plan note 59d5c0eb45). The scope as the orchestrator read it covers 47-01's checks
  only. The verifier ran both checks by path and no command named the literal.
- **R47-02 (m5 leg) and the m5 defect.** 47-02's read-only rehearsal found that self-test leg m5
  built its baseline from the real record, so after the GC43-IN-08 flip m5 could never be caught
  (4/5). The developer ruled "Permit the one-line fix (Recommended)". The fix (de7e38d968) has
  numstat `2 1`, not literally one line: one added `m5_base = replace_row(...)` line and the baseline
  call made conditional on `name == "m5"`. It stays within the m5 baseline, as the ruling's scope
  reads, and m1-m4 are behaviourally unchanged. The 2-line form was disclosed in 47-02-SUMMARY.md.
  The verifier's self-test now reads 5/5 against the post-flip record. R47-02 is recorded in
  47-RULINGS-EXECUTE.md; 47-02-PLAN.md's permitted list was not amended.
- **CR43-09 owner reading.** CR43-09 is not closed (the :420 read is unnamed by :5-8). Its owner 48
  is agent reading 5 in the disposition record, not a ruling: no v6.1 requirement or criterion names
  CR43-09. The disposition SUMMARY calls it "re-opened"; it was never closed, so "kept open" is the
  accurate word.
- **R1/R2 agent reading.** The mapping of the 27 ids to 12 SUMMARYs (R1 highest plan named by the
  VERIFICATION row; R2 last-executed plan, including SHARD-01..04 -> 40-08 because 40-08 requires
  40-09) is the planner's reading of D47-05, not a developer ruling. It is mechanically re-derived
  by `47-METADATA-CHECK.py.txt` and the phases match traceability, but its premise is unruled.
- **Other owner readings.** Readings 1-4 and 6 in § Owner readings of the disposition record are
  agent readings (GC43-IN-05/07 -> 49, CR45-I3 -> 49, the GC43B/C/D items -> 49, IN41-05 -> 50,
  CR40R4-17 -> 50). Three ids read `51 gate (no clear owner)`.
- **B6/B12 deferral.** Per D47-03 ("Phase 51 gate (Recommended)"), the 24 B6/B12 ids are not closed
  and all read OPEN owner `51 gate`; they go to the v6.1 review packet and closing checkpoint.
- **15-file scope.** 47-02-PLAN.md `files_modified` names 15 paths (METADATA-CHECK, 12 SUMMARYs,
  43-VALIDATION.md, 47-DEBT-DISPOSITION.md). R47-02 added one change to a 16th path
  (`47-DEBT-ALL-CHECK.py.txt`), so 47-02-SUMMARY.md reports `files: 16`. The verifier found no path in
  the phase surface outside the two plans' lists, the R47-02 path and orchestrator tracking.
- **Not re-run.** pytest was not run by the verifier. The `84 passed` (B11 nodes) and `137 passed in
  372.66s` (five governance test files) figures are executor-reported.

### Human Verification Required

None for this phase's criteria. The agent readings above are routed to the Phase 51 gate by the
phase's own records and are not open checks of Phase 47.

### Gaps Summary

No gaps. All four roadmap criteria hold at HEAD b625cad72d by commands the verifier ran itself.

---

_Verified: 2026-11-04 at b625cad72d_
_Verifier: Claude (gsd-verifier)_
