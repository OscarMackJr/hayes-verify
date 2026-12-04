---
phase: 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba
verified: 2026-12-04T18:05:00Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
disclosures:
  - "SC5: the full governed six-shard suite (~5.5 h) was NOT run, by instruction and as SC5 itself allows ('Targeted tests run at phase end'). SC5 is verified over the targeted set only: the 12 phase-end gate runs of 70-04 (read from SCRATCH 70-04-gate-1..12.txt) plus my own two re-runs (70-V-pytest-1/2.txt). Tests outside that set that read tests/suite_shards.json (test_suite_shard_completeness, _signed_list, _six_measurement, _six_tools, test_demo3_debt_pins, test_demo3_debt_suite_measurement) and every whole-repo walker were not run in this phase. A hidden outcome change in them would surface only at RREG-01 (Phase 72's full suite). No full-suite result is claimed."
  - "CR70-WR-01 (pair check sees only the template filled with fixed samples; RUN_PACKAGE.md:31-35 says 'the pair is checked') is confirmed: no run_service_*.py module has any overlap or retained-set/store-root comparison (grep empty). It does not defeat SC3 as worded: SC3 asks that a check refuse 'the ! pair' when --retained-set is not --out, and the drafted ! pair is what tests/test_v67_run_package.py checks, by a planted mismatch through the real argument parsers. In a fixture-only milestone no developer-filled values exist to check. But the RUN_PACKAGE.md sentence and threat row T-70-04-03 ('the run reads a retained set other than the fetch output') claim more than the test enforces. This is the CLAUDE.md 'prose asserting a control' pattern. Severity WARNING, carried. No committed record carries it to a later phase yet; RPKG-01 (Phase 72, 'both ! commands') is the natural home."
  - "CR70-WR-02 (overlap clause fails open for Win32-equivalent spellings) is confirmed: I reproduced the copied normalisation with the venv interpreter (-I, scratch cwd): paths_overlap('C:/s/r.', 'C:/s/r/retained') False, 'C:/s/r ' False, '//?/C:/s/r' False, each accepted as absolute. The overlap clause is D70-05, not SC3; SC3's mismatch clause fails closed for these inputs. It does not defeat any SC. It does weaken the T-70-04-04/T-70-04-05 mitigations. Severity WARNING, carried."
  - "CR70-WR-03 (after the D70-01 re-pin no test pins HEAD:CLAUDE.md beyond its 8091-B prefix) is confirmed by reading claude_base_problems (prefix-only by design, R70-02) and the re-pinned v6.1/v6.2 gates (now compare two fixed historical commits). SC4 asks only that a test fail when the committed first 8091 bytes differ, and that holds. The suffix window in Phases 71-72 is not covered by any SC. Severity WARNING, carried; it bears directly on § Scope integrity before RAMD-01 (Phase 73). Measured now: HEAD:CLAUDE.md is exactly 8091 B, sha256 0555b210...3d7ee2, equal to e1d67fed21:CLAUDE.md, and the working tree is clean for CLAUDE.md."
  - "CR70-WR-04 (the blocked-cleanup leg of the generic Exception branch is untested) is confirmed by reading riskmvp_fetch.py:811-816 and the new tests. SC2/RFIX-01 name the exhausted-rename path and 'a blocked cleanup', both covered. The extra path comes from the Open Question 4 agent pick. Severity WARNING, carried."
  - "Agent picks, NOT rulings: (1) 70-01 pick (c): RGATE-01..03 get the 'seam to be appended verbatim by ruling before that phase's first plan' line, though R70-01's option text does not name RGATE. (2) Open Question 4 (70-03): the leftover is named on every refusal path, plus the generic-Exception FETCH_FAILED rewrite. 70-PLAN-RULINGS.md records that OQ4 was not asked. Neither was ruled by the developer. Per the orchestrator, the developer later instructed 'continue unattended using recommendations'. I found no committed record of that instruction in the phase directory or STATE.md, so it is relayed, not verified by me. They are recorded here as agent picks accepted under that instruction, never as rulings. 70-01 picks (a), (b), (d), (e) and the 70-03/70-04 executor picks are likewise agent picks."
  - "The developer precondition commit e1d67fed21 (parent 1673c996d8) itself edits tests/demo3_run_request_draft.py and CLAUDE.md before the dispatch check exists. It is the ruled developer step, not a v6.7 plan edit, so SC1's 'before the first v6.7 source edit' is judged over plan commits only."
  - "REQUIREMENTS.md RGOV-01 and RFIX-01..03 were ticked by hand at 487420ae7a, before this run. The tick is not evidence and I did not rely on it. All five SCs verify, so the tick need not be reverted."
  - "The pytest runs used the default basetemp, no --basetemp, and ran one at a time in the background after a 0 venv-python check. git status --porcelain: 266 before my runs and 267 after, the one addition being this untracked 70-VERIFICATION.md."
---

# Phase 70: Governance & C8 Fixes -- Dispatch Rule, Fetch Cleanup, Amendment Base, Retained-Set Check: Verification Report

**Phase Goal:** `.planning/v6.7-DISPATCH-RULE.md` records the v6.7 seam for all 16 requirements, and a committed check holds every v6.7 plan to it, before the first source edit. Then the three C8 fixes are made on fixtures. An exhausted fetch rename refuses and leaves no `<out>.partial`, or names the leftover when cleanup is blocked (CR69-WR-01). The two `!` commands use distinct placeholders, and the pair is refused when `--retained-set` is not the fetch's `--out` (CR69-WR-04). The amendment draft, the walkthrough and the package tests name the amendment base as the committed 8091-B CLAUDE.md by length and sha256 (CR69-WR-03).
**Verified:** 2026-12-04T18:05:00Z
**Status:** passed
**Re-verification:** No. This is the initial verification; no prior 70-VERIFICATION.md existed.

## Goal Achievement

### Observable Truths (ROADMAP SC1..SC5)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | The dispatch rule states the per-requirement seam and the never-edited set. A committed check asserts that every v6.7 plan carries a permitted-paths section inside the seam, with negative controls, and it was committed before the first v6.7 source edit. | VERIFIED | `.planning/v6.7-DISPATCH-RULE.md` § Seam per requirement names all 16 ids: RGOV-01; RFIX-01..03 with real paths; RDEBT-01..03, RREG-01, RPKG-01, RAMD-01, RRUN-01, RREC-01..02 under the R70-01 "seam to be appended by ruling" line; RGATE-01..03 under the same line as agent pick (c). § The v6.7 rule lists the never-edited set: demo1a/1b and the 45-file chain, docs/schemas demo1a/1b, `.gitignore`, `v4.1-DEMO1B-CONSUMPTION.json`, both v4.1 audit paths, `69-CHECKPOINT-OWNER.md`, `69-CHECKPOINT-GONOGO.md`, the five R70-03 modules, v66 package and test, and the first 8091 B of CLAUDE.md (sha256 0555b210…). I ran `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt`: `PLANS 4` / `PROBLEMS 0`, exit 0. With `--self-test`: `SELF-TEST 70/70`, exit 0, including `CASE out-of-seam D.seam ok`, `CASE existing riskmvp_fetch.py in a Phase 71 plan -> D.seam ok`, `CASE CLAUDE.md in a Phase 70 plan -> D.seam, not D.never (R70-02) ok`, and 24 `CASE never … ok` lines. Order: `git rev-list --reverse e1d67fed21..HEAD` shows 35b1578a6e (adds only the two `.planning/v6.7-DISPATCH-*` files) as the 7th commit. The first commit touching any non-.planning path is 3a1865df52 (9th). `git rev-list 3a1865df52 | grep -c ^35b1578a6e` = 1. The rule and the check are unchanged since 35b1578a6e. |
| 2 | Named tests show the exhausted-rename refusal leaving no `<out>.partial`, and a blocked cleanup naming the leftover, with an in-memory load-bearing leg (RFIX-01). | VERIFIED | `riskmvp_fetch.py` diff vs e1d67fed21: `_remove_temp` retries `shutil.rmtree` over `RENAME_RETRY_WAITS_SECONDS` through `_sleep`; `_with_leftover` appends `leftover <path>`; `except FetchRefusedError` / `except Exception` re-raise naming it; `_output_problem` returns `temp sibling exists: <path>`. Tests: `test_an_exhausted_rename_leaves_no_partial_sibling_when_a_retried_cleanup_succeeds` asserts the listing `[]` with 8 rename attempts and 3 rmtree calls. `test_a_blocked_cleanup_after_an_exhausted_rename_names_the_leftover_and_the_next_fetch_names_it` asserts `detail: rename; leftover <partial>`, then the next fetch with `temp sibling exists`, with 0 requests. Load-bearing legs `test_the_cleanup_retry_is_load_bearing` (in-memory `_Mutant` `(None,)`), `test_the_leftover_naming_is_load_bearing` and `test_the_temp_sibling_detail_is_load_bearing` patch in memory and assert that the module sha256 is unchanged. My run: 70-V-pytest-1.txt `59 passed` (44 fetch + 15 v67), PYTEST_EXIT=0, with the RED lines printed. Weakness: CR70-WR-04 (carried). |
| 3 | A named test shows the `!` pair refused when `--retained-set` differs from `--out`. The commands use distinct placeholders for fetch output, store root and retained set. An in-memory load-bearing leg shows the check matters (RFIX-03). | VERIFIED (template scope; CR70-WR-01/02 carried) | `docs/v67_run_package/RUN_PACKAGE.md` has two `!` lines. The fetch `--out` and the run `--retained-set` are both `<ABS RETAINED PARENT>/retained-riskmvp-42aa362c`; `--store-root` is `<ABS STORE ROOT>`; the inputs are `<ABS INPUTS DIR>`; `<ABS NEW DIR>` is gone. `test_the_pair_is_refused_when_the_retained_set_is_not_the_fetch_out` plants `--retained-set <ABS INPUTS DIR>/…` and gets exactly `[MISMATCH]` through the real `riskmvp_fetch._parse_arguments` / `run_service_entry._parse_arguments`. `test_the_commands_use_distinct_placeholders_for_out_store_root_and_retained_set` checks the placeholders. `test_the_retained_set_clause_is_load_bearing` disarms `retained_set_mismatch` in memory. The check runs over the drafted pair only. Developer-filled values are checked by nothing (WR-01), and the overlap clause fails open for `r.`, `r `, `\\?\` (WR-02, reproduced). Neither defeats SC3 as worded; see the disclosures. |
| 4 | The swap commit is recorded with measured length and sha256. The draft, walkthrough and tests name the base by length and sha256. A named test fails when the committed first 8091 B differ (RFIX-02). | VERIFIED (CR70-WR-03 carried) | Measured now: `git show e1d67fed21:CLAUDE.md` and `git show HEAD:CLAUDE.md` are each 8091 B, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`, byte-identical. `e1d67fed21^` = 1673c996d8…; the swap commit touches only CLAUDE.md and `tests/demo3_run_request_draft.py`. Recorded in 70-04-SUMMARY § Records. `CLAUDE_MD_AMENDMENT_DRAFT.md:4-5` and `WALKTHROUGH.md:11-12` carry "committed base is 8091 bytes, sha256 `0555b210…`"; no doc in the package says "past byte". `test_the_committed_claude_md_prefix_is_the_named_base` reads `HEAD:CLAUDE.md` through `blob_at` and checks the swap commit's length and sha256. `test_the_claude_md_base_check_is_load_bearing` flips bytes 100 and 8090 and truncates to 8090 (each refused), and it disarms `_prefix_sha256` in memory. `test_the_amendment_draft_and_walkthrough_name_the_base_by_length_and_sha256` and its load-bearing leg plant a "past byte 8091" text. Green in my run. |
| 5 | No existing test changes outcome against the v6.6 final suite unless a Phase 70 plan names it. Targeted tests run at phase end, with no network. | VERIFIED (targeted scope only; full suite not run) | The existing-test edits are exactly the plan-named ones: (a) the 8 D70-01 nodes named verbatim in 70-02-PLAN must_haves. The developer swap turned them red; they are now green, so they are unchanged against the v6.6 final suite. (b) `test_an_existing_output_directory_is_refused`, third leg only, named in 70-03-PLAN Task 1. `git diff e1d67fed21 HEAD -- tests/test_riskmvp_fetch.py` has exactly one removed `assert` line. (c) `tests/suite_shards.json` +1 file, collected 3485→3506, unsharded 9535→9556 (+21 = 6 + 15 new nodes). The phase-end gate in 70-04-gate-1..12.txt is all passed: 8 / 44 / 15 / 11 / 8 / 61 / 41 / 1 / 15 / 29 / 1 / 23. All ran with `-p tests.aa4_suite_netblock`. My re-runs: see Behavioral Spot-Checks. Coverage limit: see disclosure 1. |

**Score:** 5/5 truths verified

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `.planning/v6.7-DISPATCH-RULE.md` | seam for 16 ids, never-edited set, machine-read Phase 70 seam | VERIFIED | The Phase 70 seam lists 6 existing and 4 new files, equal to R70-04. A prefix pin of 11827 B (sha256 86f30048…) is held by the check. |
| `.planning/v6.7-DISPATCH-CHECK.py.txt` | plan check with negative controls | VERIFIED | 489 lines. The default run and the self-test pass (above). |
| `src/hayes_verify/riskmvp_fetch.py` | retried cleanup, named leftover, temp-sibling detail | VERIFIED | Substantive. It is wired into `fetch_retained_set` and `main`. |
| `tests/test_riskmvp_fetch.py` | RFIX-01 named and load-bearing tests | VERIFIED | 6 new nodes and 1 plan-named edit. |
| `tests/test_v61_closing_gate.py`, `tests/test_v62_closing_gate.py`, `tests/test_v61_closing_packet.py` | D70-01 re-pin to 1673c996d8 | VERIFIED | The 8 nodes are green in the gate and in my re-run. The five R70-03 modules are byte-identical to e1d67fed21. |
| `docs/v67_run_package/{RUN_PACKAGE,WALKTHROUGH,CLAUDE_MD_AMENDMENT_DRAFT}.md` | named base, distinct placeholders | VERIFIED | The draft opens with `**AGENT DRAFT -- NOT ADOPTED.**`. RUN_PACKAGE.md:31-35 overstates the check (WR-01). |
| `tests/test_v67_run_package.py` | RFIX-02/03 checks and load-bearing legs | VERIFIED | 15 nodes, in shard 6. |
| `tests/suite_shards.json` | new file in shard 6, counts raised | VERIFIED | `test_suite_shard_partition.py` 11 passed (gate 4). |

### Key Link Verification

| From | To | Via | Status |
|------|----|-----|--------|
| `fetch_retained_set` except-branches | `_remove_temp` / `_with_leftover` | direct calls, looked up through module globals (load-bearing legs patch them) | WIRED |
| `main` / `fetch_retained_set` | `_output_problem` tuple | `FetchRefusedError(problem[0], detail=problem[1])` | WIRED |
| `package_pair_problems` | real parsers | `PARSERS` → `fetch._parse_arguments`, `entry._parse_arguments` | WIRED (template-only: WR-01) |
| `claude_base_problems` | committed `HEAD:CLAUDE.md` | `packet46.blob_at(REPO_ROOT, "HEAD", "CLAUDE.md")` | WIRED (prefix-only: WR-03) |
| v6.7 plans | dispatch rule | each plan's "Permitted paths (v6.7 dispatch rule)" section; check reports `PLANS 4` | WIRED |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Dispatch check | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` (to 70-V-dispatch.txt) | `PLANS 4`, `PROBLEMS 0`, exit 0 | PASS |
| Dispatch self-test | `… --self-test` (to 70-V-dispatch-self.txt) | `SELF-TEST 70/70`, exit 0 | PASS |
| RFIX-01/02/03 tests | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock tests/test_v67_run_package.py tests/test_riskmvp_fetch.py` (background, 70-V-pytest-1.txt, unpiped) | `59 passed in 11.66s`, PYTEST_EXIT=0 | PASS |
| D70-01 nodes, v66 frozen tests, shard partition | 8 named nodes + `tests/test_v66_run_package.py tests/test_v66_gate_records.py tests/test_suite_shard_partition.py` (background, 70-V-pytest-2.txt, unpiped) | `34 passed in 73.13s` (8 + 15 + 11), exit 0 | PASS |
| Phase surface | `git diff --name-only e1d67fed21 HEAD -- . ':!.planning'` | exactly the 10 R70-04 paths | PASS |
| Frozen set | `git diff --quiet e1d67fed21 HEAD -- docs/v66_run_package tests/test_v66_run_package.py CLAUDE.md .gitignore pyproject.toml` + the five R70-03 modules | exit 0 | PASS |
| Full suite | not run, by instruction | n/a | n/a |

### Probe Execution

This phase declares no `scripts/*/tests/probe-*.sh`. SKIPPED.

### Requirements Coverage

| Requirement | Source Plan | Status | Evidence |
|-------------|-------------|--------|----------|
| RGOV-01 | 70-01 | SATISFIED | SC1 |
| RFIX-01 | 70-03 | SATISFIED | SC2 |
| RFIX-02 | 70-02, 70-04 | SATISFIED | SC4 (+ D70-01 re-pin, SC5) |
| RFIX-03 | 70-04 | SATISFIED (template scope) | SC3; CR70-WR-01/02 carried |

The four ids are claimed across the plans' `requirements:` frontmatter: 70-01 [RGOV-01], 70-02 [RFIX-02], 70-03 [RFIX-01], 70-04 [RFIX-02, RFIX-03]. REQUIREMENTS.md traceability maps exactly these four to Phase 70, so none is orphaned. The hand tick at 487420ae7a is consistent with this result; it was not used as evidence.

### Anti-Patterns Found

The non-.planning surface is 10 files, every one in the R70-04 seam. Added lines contain no TBD, FIXME, XXX, TODO or HACK (count 0). There are no blockers.

### Code-review findings (70-REVIEW.md, 1beb087d1d: 0 Critical, 4 Warning, 7 Info): do any defeat an SC?

- **CR70-WR-01**: does not defeat SC3; WARNING, carried. The RUN_PACKAGE.md wording and the T-70-04-03 mitigation overclaim. See the disclosures.
- **CR70-WR-02**: confirmed by reproduction. It is in the D70-05 overlap clause, not SC3's mismatch clause. WARNING, carried.
- **CR70-WR-03**: does not defeat SC4 (prefix pin as ruled by R70-02). The suffix is unguarded until Phase 73. WARNING, carried.
- **CR70-WR-04**: does not defeat SC2. The untested path comes from the OQ4 agent pick. WARNING, carried.
- **CR70-IN-01..07**: Info. None touches an SC.

No committed record yet carries CR70-WR-01..04 / IN-01..07 to a later phase. At HEAD only 70-REVIEW.md names them.

### Human Verification Required

None. Every criterion was checkable by record, git and targeted tests.

### Gaps Summary

There are no gaps. SC1..SC5 and RGOV-01, RFIX-01..03 are achieved in the committed tree. Four limits remain:
- SC5 rests on the targeted set only; the full suite was not run.
- SC3 is met for the drafted pair, not for values a developer will fill.
- The four CR70 warnings are real and unrecorded outside 70-REVIEW.md. WR-01 (package prose overclaims the check) and WR-03 (CLAUDE.md suffix unguarded before Phase 73) most warrant a developer disposition before RPKG-01/RAMD-01.
- RGATE seam pick (c) and OQ4 are agent picks accepted under the relayed "continue unattended using recommendations" instruction, not rulings.

---

_Verified: 2026-12-04T18:05:00Z_
_Verifier: Claude (gsd-verifier)_
