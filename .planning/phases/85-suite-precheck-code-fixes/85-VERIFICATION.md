---
phase: 85-suite-precheck-code-fixes
verified: 2026-12-13T14:44:15Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
head: b25d91e04b
phase_base: a973cad7bf
---

# Phase 85: Suite Precheck & Code Fixes Verification Report

> Close note (orchestrator, 2026-12-13): `verified` was written as 16:30:00Z, later than this file's own commit
> (6d91203ace, 14:44:15Z), so it could not be the real instant; it is set to that commit instant, an upper bound.
> Caught by `test_new_verified_and_reviewed_instants_are_real`.

**Phase Goal (ROADMAP.md, verbatim):** The AUD71-5 test no longer leaves dangling links under the basetemp. The
dangling-link walk and the shard precheck become committed scripts under `scripts/`. The demo5 read model refuses a
missing terminal or row key and deep nesting in the consumption record with a coded refusal (AUD71-6, CR83-IN-01).
The real-render driver fails closed with a tested exit code on resolve, listing, input-build and manifest-parse
errors (CR83-IN-02). Each fix is RED first. Any item declined at the Phase 84 sitting and routed here is fixed the
same way.

**Verified:** 2026-12-13, at HEAD b25d91e04b (phase base a973cad7bf)
**Status:** passed
**Re-verification:** No. This is the initial verification. Gap plans 85-09/85-10 (R85-E3) ran before it.

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Success criterion | Status | Evidence (verifier's own runs unless stated) |
|---|---|---|---|
| 1 | A named test fails if the AUD71-5 test leaves a dangling link, and it was red before the fix. The verify set includes `test_no_test_writes_the_real_consumption_record`. The committed walk prints `DANGLING 0` (CDFIX-01) | VERIFIED | `tests/test_v67_consumption_record.py::test_the_aud71_5_test_leaves_no_dangling_link` exists. RED commit b59206c173 (+16 lines, test only) precedes fix fa8b36230e (`try/finally: path.unlink()`). **Independent RED re-run** (`C:/temp/v72-p85/verify/red_repro.txt`): the BASE a973cad7bf test function leaves `DANGLING 3` and HEAD's leaves `DANGLING 0`. The verify set, with the demo1b sweep node, passed in `v-run1.txt`. `scripts/suite_dangling_walk.py` printed `DANGLING 0` afterwards (`v-walk.txt`). `scripts/suite_precheck.py` is committed, and its 85-09 gap legs fail against the pre-fix script (79a66ed0fa) and pass at HEAD (5/5 re-run in `red_repro.txt`). |
| 2 | One named plant per read-model key and for deep nesting yields a coded refusal, each red before the fix. `tests/test_demo5_purity.py` passes (CDFIX-02) | VERIFIED | `_records_shape_problem` (src/hayes_verify/demo5_read_model.py:197-206) adds five fixed `READ_RECORDS_UNREADABLE` details. `_parse_consumption` catches `(ValueError, RecursionError)`. The plants are `MISSING_KEY_PLANTS` (five) plus `test_a_deeply_nested_consumption_record_gives_case_b`. RED commit e82dd68e32 precedes fix e50e3cd215. Per-plant detail equality (CR85-WR-04) is `EXPECTED_MISSING_KEY_DETAIL` plus `test_the_missing_key_details_are_load_bearing` (bb4f521ade RED, then b6746c6115). Read model (63) and purity pass in `v-run1.txt`. |
| 3 | Each driver failure leg in `tests/test_demo5_real_render_driver.py` asserts its exit code over a fixture store, each red before the fix (CDFIX-03) | VERIFIED | Legs at :767/:784/:801/:831/:852/:878 assert `outcome == 7/8/8/9/10/7` and `_files(out) == []`. `main` wraps shadow, the output-dir probe, overlap (7), listings (8), build (9) and manifest (10). RED d2b39d587c precedes fix 90d4285222. The WR-03 probe leg's RED 74d1b70821 precedes fix d5b0f19ab4. Driver 21/21 passed in `v-run1.txt`. Code 5 (`deliver`) was already guarded. |
| 4 | No new or renamed `run_service_*` module, no `CLAUDE.md` or `.gitignore` edit, and every new test file is assigned to a shard | VERIFIED | `git diff --name-status a973cad7bf HEAD`: no `run_service` path, and CLAUDE.md, .gitignore and pyproject.toml are empty. The only new test file, `tests/test_suite_precheck_scripts.py`, is in shard-1. Shards sum to 377+1534+1667+1498+1311+3685 = **10072 = `unsharded_collected`**. Collect-only (`v-collect.txt`) gives precheck 36, driver 21, read model 63, frontmatter 15 and v67 22. The shard-1 delta 321 to 377 is 36+9+6+5 = 56, and the shard-6 delta is +1 (v67). Partition and completeness gates passed (`v-run1.txt`, `v-run2.txt`). |
| 5 | Each of the 18 carried Phase 84 findings has a named in-memory plant shown red before its fix. DEBT72 and SIT84 `--check-record` over the unchanged ruled records still print `PROBLEMS 0` (CDFIX-04) | VERIFIED | All 18 named plants are found by grep in T, DEBT72 or SIT84 (table below). **Independent RED re-runs** (`v-checker-red.txt`): DEBT72 at f2bb0e870f gives `SELF-TEST 25/30` with the five planned FAIL lines, and SIT84 at ffbcc3f7ab gives `SELF-TEST 40/46` with the six planned FAIL lines. Both are exactly as the SUMMARYs say. At HEAD: DEBT72 `SELF-TEST 30/30`, `RETIRED 4 OPEN 0 / ITEMS 4 / PROBLEMS 0`; SIT84 `SELF-TEST 46/46`, `UNRULED 0 / PROBLEMS 0` (`v-checkers.txt`). The ruled records (`v7.2-RECORD-DEBT-RULINGS.md`, `84-SITTING-RULINGS.md`, `84-SITTING-PACKET.md`) show an empty diff a973cad7bf..HEAD. The CR84G2-WR-03 mutant was re-run: `MUTANT-LEG AssertionError quoted-passed`, `REAL-LEG PASSED`. |

**Score:** 5/5 truths verified.

"Any item declined at the Phase 84 sitting and routed here": SIT84 `--check-record` prints `DECLINE 0 ROUTE85 0`, so
none exists.

### The 18 CDFIX-04 findings (plant presence verified by grep; RED commits verified present in a973cad7bf..HEAD)

| Finding | Fixing commit | RED commit | Named plant (present) |
|---|---|---|---|
| WR-01 | 2cd2adc755 | c20de77528 | `inst-secondary-both-keys` |
| WR-02 | aa25804fe3 | c06cee9061 | `sum-completed-empty`, `sum-partial-key`, `sum-status-not-complete`, `sum-legacy-requirements`, `sum-partial-word` |
| WR-03 | 482c3fa490 | ffbcc3f7ab | SIT84 `WR-03 question rewritten` / `deleted` (RED re-run) |
| WR-04 | 482c3fa490 | ffbcc3f7ab | SIT84 `WR-04 record/routes over a relabelled packet` (RED re-run) |
| WR-05 | 76a3b480e0 | f2bb0e870f | DEBT72 `WR-05 unquoted label` / `backticked label` (RED re-run) |
| WR-06 | 76a3b480e0 | f2bb0e870f | DEBT72 `WR-06 inexact selection` (RED re-run) |
| WR-07 | 76a3b480e0 | f2bb0e870f | DEBT72 `WR-07 V71 from the HEAD tree` (RED re-run) |
| IN-01 | 2cd2adc755 | c20de77528 | `inst-impossible-date` |
| IN-02 | aa25804fe3 | c06cee9061 | `cite-7-hex`, `cite-upper-hex` |
| IN-03 | 482c3fa490 | ffbcc3f7ab | SIT84 `IN-03 header drift` (RED re-run) |
| IN-04 | d07c465c69 | f4e1b050c0 | `test_the_coarse_scope_count_sees_lowercase_and_nested_paths` |
| IN-05 | 76a3b480e0, 482c3fa490 | f2bb0e870f, ffbcc3f7ab | DEBT72 and SIT84 `IN-05 --rev reads committed blobs` (RED re-run) |
| CR84G-IN-01 | 2cd2adc755 | c20de77528 | `test_placeholder_suffixes_are_subsumed_by_is_midnight` |
| CR84G2-WR-01 | 2cd2adc755 | c20de77528 | `inst-overflow-own-midnight`; quiet `quiet-0001-03h`, `quiet-9999-23h` |
| CR84G2-WR-02 | 2cd2adc755 | c20de77528 | `inst-midnight-own-offset` and the committed in-test mutant leg (T:955 `functools.partial(rule_inst_a, midnight=utc_only)`) |
| CR84G2-WR-03 | d07c465c69 (seam 4c32b597ed) | f4e1b050c0 | `test_the_floor_val_count_follows_the_frontmatter`; mutant `substring_passed_count` (see note V85-1) |
| CR84G2-IN-01 | d07c465c69 | f4e1b050c0 | `test_the_floor_comparison_calls_coarse_verification_once` |
| CR84G2-IN-02 | d07c465c69 | f4e1b050c0 | `test_the_module_docstring_dates_the_utc_judgement_to_84_06` |

I did not independently re-run the T-file REDs for c20de77528, c06cee9061 and f4e1b050c0. For those, the evidence is
the RED-before-fix commit order plus the SUMMARY-recorded `E   AssertionError` lines. The DEBT72/SIT84 REDs and the
CR84G2-WR-03 mutant were re-run.

### R85-E3 gap closure (orchestrator-recorded facts, each checked)

| Finding | Plan | RED | Fix | Verifier check |
|---|---|---|---|---|
| CR85-WR-01 | 85-09 | 79a66ed0fa | 28dfcb427b | `_check_porcelain_rc`: OLD AssertionError, HEAD PASSED |
| CR85-WR-02 | 85-09 | 79a66ed0fa | 28dfcb427b | `_check_head_rc` and `_check_frozen_usage`: OLD AssertionError, HEAD PASSED |
| CR85-IN-01 | 85-09 | 79a66ed0fa | 28dfcb427b | `_check_git_missing`: OLD AssertionError, HEAD PASSED |
| CR85-IN-02 | 85-09 | 79a66ed0fa | 28dfcb427b | `_check_n0_ascii`: OLD AssertionError, HEAD PASSED |
| CR85-WR-03 | 85-10 | 74d1b70821 | d5b0f19ab4 | probe wrapped at demo5_real_render.py:554-557; leg :878 green |
| CR85-WR-04 | 85-10 | bb4f521ade | b6746c6115 | equality assertion at test_demo5_read_model.py:1563; mutant leg :1597 green |

All the listed commits exist in `a973cad7bf..HEAD`: 79a66ed0fa, 28dfcb427b, a6406a0564 (85-09 SUMMARY), 74d1b70821,
d5b0f19ab4, bb4f521ade, b6746c6115, 25839e429f and 6fa6906005. The gap diff `965e08731c..HEAD` deletes no test line.
CR85-IN-03..08 carry to Phase 86's disposition table per R85-E3, so they are not gaps of this phase.

### Required Artifacts

| Artifact | Status | Details |
|---|---|---|
| `scripts/suite_dangling_walk.py` | VERIFIED | `dangling_count`, `main` prints `DANGLING <n>`, deletes nothing; used by precheck (runpy) and by the v67 test |
| `scripts/suite_precheck.py` | VERIFIED | six CHECK lines; 40-hex sha / ASCII N0 usage gate (exit 2); git return codes and OSError honoured; driven by 36 tests |
| `tests/test_suite_precheck_scripts.py` | VERIFIED | 36 collected, shard-1, all pass |
| `src/hayes_verify/demo5_read_model.py` | VERIFIED | five missing-key details, RecursionError caught |
| `scripts/demo5_real_render.py` | VERIFIED | `_fail` helper, codes 7-10, `build_inputs_fn` seam |
| `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` / `84-SITTING-CHECK.py.txt` | VERIFIED | 30/30 and 46/46 self-tests; `PROBLEMS 0` over ruled records |
| `tests/test_planning_record_frontmatter.py` | VERIFIED | 15 collected, all pass |
| `tests/suite_shards.json` | VERIFIED | sum 10072 = unsharded 10072 |

### Key Link Verification

| From | To | Via | Status |
|---|---|---|---|
| `scripts/suite_precheck.py` | `scripts/suite_dangling_walk.py` | `runpy.run_path(WALK_PATH)["dangling_count"]` | WIRED |
| `test_the_aud71_5_test_leaves_no_dangling_link` | the walk and the AUD71-5 test | runpy plus a direct call into `inner` | WIRED |
| driver tests | `scripts/demo5_real_render.py` | `DRIVER = runpy.run_path(DRIVER_PATH)` | WIRED |
| `test_the_recurrence_floor_is_pinned` | `floor_counts` | one `coarse_verification` call (AST test green) | WIRED |
| DEBT72/SIT84 `--self-test` | plants | `case(...)` harness | WIRED (FAIL at RED commits, ok at HEAD) |

### Data-Flow Trace (Level 4)

Not applicable. The phase produces checkers, scripts and a read-model refusal, not rendered dynamic UI. The refusal
path's data flow is exercised by the plants above over real fixture builders.

### Behavioral Spot-Checks / Probe Execution

All scratch output is under `C:/temp/v72-p85/verify/`. Every pytest run followed a process check of `0`, used no
`--basetemp`, and ran one at a time.

| Behaviour | Command / file | Result | Status |
|---|---|---|---|
| Phase 85 test files and the CDFIX-01 verify set | `v-run1.txt`: precheck, driver, read model, purity, the two v67 AUD71-5 nodes, the demo1b sweep node, frontmatter, shard partition | `163 passed in 60.12s`, exit 0, 0 FAILED/ERROR/SKIPPED | PASS |
| Phase gate subset | `v-run2.txt`: line-length regression, run_service pins, driver allowlist node, the v67 real-record sweep node, shard completeness | `23 passed in 41.72s`, exit 0 | PASS |
| Walk after the runs | `scripts/suite_dangling_walk.py` | `DANGLING 0` | PASS |
| Pre-fix vs HEAD re-runs | `red_repro.py` | see SC1/SC5 and the gap table | PASS |
| RED-commit checker self-tests | `checker_red.py` (in-memory exec of the committed blob with its real `__file__`) | 25/30 and 40/46, the planned FAIL lines | PASS |
| HEAD checkers | `v-checkers.txt` | 30/30, 46/46, PROBLEMS 0 both | PASS |
| Lint on the touched scripts and test | `ruff check` (4 files) | `All checks passed!` | PASS |
| Porcelain after every verifier step | `git status --porcelain \| wc -l` | 266 | PASS (no repo writes) |

No probe scripts (`scripts/*/tests/probe-*.sh`) are declared by this phase.

### Requirements Coverage

| Requirement | Source plans | Status | Evidence |
|---|---|---|---|
| CDFIX-01 | 85-01 (completed), 85-09 (contributed) | SATISFIED | SC1 |
| CDFIX-02 | 85-02 (completed), 85-10 (contributed) | SATISFIED | SC2. The real-render pin test is end-suite only (D78-10), so it was not run here, as the requirement states |
| CDFIX-03 | 85-03 (completed), 85-10 (contributed) | SATISFIED | SC3 |
| CDFIX-04 | 85-04..07 (contributed), 85-08 (completed, orchestrator pick 5) | SATISFIED | SC5 |

Every plan `requirements:` id (01:[CDFIX-01], 02:[CDFIX-02], 03:[CDFIX-03], 04-08:[CDFIX-04], 09:[CDFIX-01],
10:[CDFIX-02, CDFIX-03]) is accounted for. REQUIREMENTS.md maps exactly CDFIX-01..04 to Phase 85, so no requirement is
orphaned. REQUIREMENTS.md still shows all four as `[ ]` / Pending, and ROADMAP still shows the ten 85 plan boxes
unticked. Both are orchestrator hand-ticks (the plans forbid executors to tick), not gaps.

### Threat-model audit (every row, last `<threat_model>` block of each plan)

Script `C:/temp/v72-p85/verify/threat_audit.py`, output `threat_audit.txt`, covers 87 rows across 85-01..85-10. Every
`test_*` name cited in a Mitigation cell exists in tests/, scripts/, src/ or the two checkers: **0 missing**. There is
one `accept` row, T-85-16, which accepts the real-render pin as end-suite only (D78-10). Rows citing commands instead
of tests name the command in backticks. T-85-71 (CR84G2-WR-03) partly rests on a scratch file; see V85-1.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| scripts/suite_precheck.py | 128 | `porcelain =len(` (space dropped in 28dfcb427b); `ruff format --check` reports 1 file would be reformatted | Info (CR85G-IN-03) | cosmetic; also makes the 85-09 "additive" claim not byte-exact |
| tests/suite_estimates.json | precheck row | `"summary_line": "26 passed in 0.29s"`, but the file now collects 36 | Info | estimate row stale after 85-09. Seconds are negligible, and Phase 86 re-measures |

The phase files contain no TBD, FIXME or XXX markers, so the debt-marker gate holds. The precheck docstring's "no `cd`, no
`chdir`" is prose, not a marker.

### Human Verification Required

None. Every SC can be checked by fixture test, code inspection or written record, and was checked here.

## Disclosures carried forward (from the SUMMARYs and the orchestrator; none is a developer ruling unless marked)

**Developer rulings (genuine, recorded in 85-EXECUTION-RULINGS.md):**
- **R85-E1** "Every line, accept (Recommended)". The WR-02 regex judges every frontmatter line. The two hits at
  82-01-SUMMARY.md lines 7 and 32 (the D82-01 `.partial` temp file) are an accepted known residual in an
  already-flagged file.
- **R85-E2** "Outcome lines (Recommended)". The 85-07 rehearsal acceptance is SETS_SAME plus `HEAD problems 0`. The
  PINNED message count grew from 56 to 131, which is the intended effect of WR-02. T-85-64 rests on the set
  comparison. `$SP/85-07-stop.txt` exists by design (STOP_RECORDED).
- **R85-E3** "Gap plan now (Recommended)". This produced gap plans 85-09/85-10. IN-03..08 carry to Phase 86.

**Agent, planner and orchestrator picks (not rulings):**
- **OQ1 driver error-line form (85-03, orchestrator agent pick 1):** the line is `error <stage>: <ExcType>`, with no
  message. This **deviates from D85-06's literal text** `error <stage> <ExcType>: <msg>`, because D82-02 forbids paths
  and values in driver output. A message form would need a developer ruling.
- 85-03 agent pick 2: the code-10 route was probed first. No rewritten manifest survives `read_run`, so the
  `build_inputs_fn` seam was added.
- 85-10 planner pick: the CR85-WR-03 output-dir probe counts as stage `resolve`, code 7. No new code was added.
- 85-09 planner picks: the head CHECK line keeps print-then-compare order, and a non-zero `git status` fails porcelain
  with no `CHECK porcelain` line.
- **85-09 Task 2 `chdir|^cd ` grep:** the acceptance value was 0, but 1 was measured. The match is the 85-01 docstring
  at scripts/suite_precheck.py:7 ("no `cd`, no `chdir`"). The value at BASE 965e08731c was also 1 (the verifier
  re-measured 1 at both). The tightened grep `os\.chdir|chdir\(|^\s*cd ` prints 0. **The orchestrator accepted this as
  a plan-check defect. That is an orchestrator pick, NOT a developer ruling.**
- 85-01 agent picks: the diff pathspec is ported verbatim, including `.planning/STATE.md`. The venv count drops the own
  and parent WINPID lines. A non-zero `ps -W` return code fails `venv`.
- 85-02 agent picks: the wording of the five detail strings, and the package-control check placed last.
- 85-05 agent pick: `S.question` appended to SUBIDS (research A5). 85-06: the own-offset leg of `is_midnight` was kept
  and pinned. The review offered keep, or drop under a ruling; keep needs no ruling.
- 85-08 orchestrator pick 5 (v7.2 Q8): 85-08 carries `requirements-completed: [CDFIX-04]`. CR84G2-IN-01 keeps both
  floor assert lines byte-identical, with a comment marking the duplicate.

**Execution deviations disclosed in the SUMMARYs:**
- **RED-grep host quirk** (85-01, -02, -03, -06, -07, -08): on this host, pytest's short-summary `FAILED <node>` lines
  carry no ` - AssertionError` suffix. So the plans' `^FAILED .* - (AssertionError|assert)` greps printed 0. The RED
  evidence is instead the `E   AssertionError` lines plus a raw-exception grep printing 0.
- 85-01: manifests edited by an asserted byte replacement through the venv interpreter instead of the Edit tool.
  85-10: an anchored `sed -i` instead of the Edit tool. The diffs are exactly the value lines.
- 85-02: residue. Other run-record keys still raise an uncoded KeyError when missing: terminal `reason_code`,
  `stopped_at`, `cause_code`, `known_limitations`; accounting `accounting_state`, `outcome`,
  `unresolved_condition`, `reason_code`; package control `evaluator_output`, `cited_records`; and
  `package["fixture_statement"]`. **Phase 86 must not claim that the read model is fully shape-checked.** Also in
  85-02: the test helpers were added, one process check read 1 and then 0 on re-check, and `ruff format --check`
  flags a pre-existing line at :943.
- 85-03: the probe file has a third control line. The artifact `contains` string named `_error_entry(` where the code
  uses `_fail(`. The seam commit lands in Task 1.
- 85-04: a stray `cat > /dev/null` was stopped by its own pid (870), and the diff was then audited in full.
- 85-05: three ruff findings were fixed in the fix commit. The WR-04 plant relabels inside the P84-01 slice. `--rev`
  refuses a leading `-`.
- 85-06: the rehearsal printed more than planned and was identical. The SUMMARY was re-committed once (2af7c871f4,
  then a10f683216) after a `partial` frontmatter hit.
- 85-08: `coarse_scope_counts` gained a defaulted `floor`. The mutant output has an extra detail line. The heavy set
  took 868.57 s against an estimate of about 264 s (a duration, not a count).
- 85-09: the Edit tool wrote the `\u00b2`/`\u0663` escapes as literal UTF-8, and they were restored byte-exactly before
  RED. The RUF015 rewrite was disclosed.

## Notes and open items for the developer (not phase gaps)

- **V85-1 (verifier, Info):** the CR84G2-WR-03 mutant kill is not executable from the committed suite.
  `substring_passed_count` is defined in T, but no committed test passes it, so the kill lives only in
  `$SP/85-08-mutant.py`. Plan 85-08 designed it that way (T-85-71 names the scratch file). The verifier reproduced it
  (`MUTANT-LEG AssertionError quoted-passed`). CR84G2-WR-02, by contrast, has its mutant leg in-test. Phase 86's
  disposition row for CR84G2-WR-03 should name the scratch evidence, or a committed mutant leg should be added.
- **CR85G-IN-01..06 (85-REVIEW-GAPS.md, Info, not dispositioned).** None breaks an SC. Each is open for the
  developer's disposition:
  - IN-01: `run()` with cp1252 `text=True` can return `stdout=None`, which escapes as an AttributeError.
  - IN-02: N0 of 4301 or more digits escapes from `int()`.
  - IN-03: the dropped space at :128, confirmed.
  - IN-04: the `git-missing` load-bearing row disarms the whole `main`, and its `traced` check is vacuous.
  - IN-05: `control_raised` is misnamed.
  - IN-06: the usage line does not say why a sha was refused.
- **Phase 86 row count (open question, not ruled):** R85-E3 carries CR85-IN-03..08 (six items) to Phase 86's table.
  That implies more rows than D85-04's figure, but no figure has been ruled. The current ROADMAP Phase 86 text and
  CDEND-03 are unchanged, and this report does not state a new figure. The developer needs to rule on the count
  before the Phase 86 SC3 / CDEND-03 wording changes. Whether CR85G-IN-01..06 also enter that table is part of the
  same question.
- **85-VALIDATION.md is still `status: draft`, `wave_0_complete: false`.** Every row reads `pending`, and there are no
  85-09/85-10 rows. The plans forbid executors to edit it, so it is orchestrator-owned. The Phase 84 precedent made
  VALIDATION compliant before verification.
- **CR85-IN-08 (carried):** the dangling-link legs skip when the OS refuses symlinks. In this verifier run they executed
  (0 skipped).

## Gaps Summary

There are no gaps. All five Success Criteria hold in the code at b25d91e04b. They were checked by the verifier's own
targeted runs (163 + 23 passed), independent pre-fix/HEAD re-runs of the precheck gap legs, the AUD71-5 dangling
count, the DEBT72/SIT84 RED self-tests and the CR84G2-WR-03 mutant, and the checker record judgements (`PROBLEMS 0`).
The shard manifest sums to `unsharded_collected` (10072). The items above are open developer decisions and Info
notes, not blockers.

---

_Verified: 2026-12-13_
_Verifier: Claude (gsd-verifier)_
