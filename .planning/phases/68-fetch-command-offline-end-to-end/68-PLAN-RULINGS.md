# Phase 68 plan-time rulings

These are developer selections made through the orchestrator's own AskUserQuestion on 2026-12-01, after
68-RESEARCH.md reported STOP S1. Each is recorded verbatim. Agent text never rules.

The orchestrator disclosed its error: D68-01 was asked (68-CONTEXT.md) without naming three facts.
- `tests/test_run_service_retained_gates.py::test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport` pins the transport's importers to `FIVE_IMPORTERS`.
- REQUIREMENTS.md:114 lists "Reusing or editing `demo1b_github_transport`" as out of scope under Q5.
- Start ruling Q5's option "Reuse DEMO-1B transport" was offered and not selected.

D68-07 was also asked on a premise that research measured to be false.

## R68-01 -- Transport (re-ask of D68-01; supersedes D68-01)

**Question (verbatim):** "Re-ask of D68-01, which I asked without naming the conflict. The LIVE-04 test test_no_src_module_outside_the_pinned_demo1b_set_imports_the_transport pins the modules that import demo1b_github_transport to exactly five demo1b modules, and REQUIREMENTS.md:114 (Q5) puts reusing it out of scope. How should the fetch command get its transport?"

**Options offered, in order:** `New narrowed transport (Recommended)`; `Add a sixth importer`; `Re-ask Q5 as a whole`.

**Selected (verbatim):** "New narrowed transport (Recommended)" -- "The fetch module carries its own GET-only transport, allowing only RiskMVP @ 42aa362c on the four API paths, with no import of demo1b. A named test proves it allows nothing the DEMO-1B allowlist refuses. LIVE-04, Q5 and SC3 stay true; D68-01 is superseded."

**Effect:**
- D68-01 is superseded.
- D68-02 still applies to the new transport: it may only narrow what is allowed, never widen it.
- D68-03 is unchanged.
- `demo1b_github_transport.py`, `FIVE_IMPORTERS` and every LIVE-04 test stay unchanged.

## R68-02 -- "Recorded, not live" label (re-ask of D68-07; supersedes D68-07)

**Question (verbatim):** "Re-ask of D68-07, whose premise was wrong. The sealed package and terminal record do NOT carry retained_set_sha256 or a retained source. They bind it indirectly (the record's manifest_sha256 covers the manifest that carries it), and the package's only plain words are the fixed 'fixture run over committed fixtures ... It is not a live assessment.' How should 'recorded, not live' be shown?"

**Options offered, in order:** `Assert the existing chain (Recommended)`; `Add explicit wording`.

**Selected (verbatim):** "Assert the existing chain (Recommended)" -- "A named test asserts the indirect binding chain (set sha -> manifest -> terminal record, and the package's corpus digest) plus the existing 'not a live assessment' sentence. No src change, and no golden moves."

## R68-03 -- Flags (amends D68-12)

**Question (verbatim):** "The fetch needs the base fixture manifest to build the index and materialised manifest, and src may not spell a tests/ path. D68-12 showed only --out. Which flags should the command take?"

**Options offered, in order:** `--out and --fixture-dir (Recommended)`; `--out only, fixture found itself`.

**Selected (verbatim):** "--out and --fixture-dir (Recommended)" -- "Both are absolute paths. --fixture-dir names the base fixture directory, and it is refused if it is missing or isn't the expected corpus."

## R68-04 -- Workflow blob selection

**Question (verbatim):** "The retained set has three workflow slots (S033, S039, S042), all served by one workflow blob. What if the real RiskMVP tree has zero or several .github/workflows/*.y(a)ml files?"

**Options offered, in order:** `Exactly one, else refuse (Recommended)`; `You decide`.

**Selected (verbatim):** "Exactly one, else refuse (Recommended)" -- "Zero or several workflow blobs is a named refusal before any blob GET, so nothing is guessed."

## R68-05 -- Phase 68 seam and tripwire (D65-07)

**Question (verbatim):** "Phase 68 needs its seam section ruled before its first plan (D65-07). The draft below passed a CHECK66 rehearsal (PROBLEMS 0, SELF-TEST 58/58). It names the new module, so ruling it also fixes the name riskmvp_fetch.py, which avoids every swept prefix and discovery token. Adding a src module also turns tests/test_demo1a_profile_boundaries.py:1185 (len(outside) == 61) red, unless it is bumped to 62 with the name added in the same commit. Adopt both?"

**Options offered, in order:** `Adopt seam + bump (Recommended)`; `Adopt seam, other name`.

**Selected (verbatim):** "Adopt seam + bump (Recommended)" -- "Append the seam section verbatim and bump the tripwire count from 61 to 62, adding riskmvp_fetch.py, in the module's own commit."

**Ruled text (the preview shown with the selected option):**

```
## Seam -- Phase 68
- existing: `tests/suite_shards.json`,
  `tests/test_demo1a_profile_boundaries.py`
- new: `src/hayes_verify/riskmvp_fetch.py`,
  `tests/test_riskmvp_fetch.py`

Tripwire (same commit as the module):
  len(outside) == 61  ->  62
  + riskmvp_fetch.py in new_since_phase_23
```

The seam section is appended to `.planning/v6.6-DISPATCH-RULE.md` in the three-line CHECK66 form (heading, `- existing:`, `- new:` on one line each). It is preceded by an `## Amendment -- Phase 68 seam` paragraph citing R68-05, following the Phase 66/67 precedent.

The orchestrator rehearsed it in a scratch copy of `.planning`, with GIT_DIR pointing at the repo. CHECK66 printed `PLANS 36`, `PROBLEMS 0` and `SELF-TEST 58/58`, the same as the repo baseline.

## Plan-checker round 1 (2026-12-01): ISSUES 2 blockers, 9 warnings. Asked together in one AskUserQuestion.

## R68-06 -- Transitive import of demo3_fixture_run (plan-checker B1, research A3)

**Question (verbatim):** "Plan 68-02's fetch module imports hayes_verify.demo3_fixture_run (for load_fixture, fixture_corpus_sha256, MANIFEST_NAME), which transitively reaches demo1a_assessment_package_writer and aa4_run_record_sink. REQUIREMENTS.md:114 (Q5) puts "reusing ... any demo1a_*/demo1b_* module" out of scope. Is the transitive import allowed?"

**Options offered, in order:** `Allow the transitive import (Recommended)`; `Reimplement in the module`.

**Selected (verbatim):** "Allow the transitive import (Recommended)" -- "The run-service entry already imports demo3_fixture_run, and the fetch calls no demo1a/demo1b code directly. Recorded as R68-06; 68-02 runs as written."

## R68-07 -- Phase-end compare cap (plan-checker B2)

**Question (verbatim):** "Plan 68-04 splits the slow DEMO-0 files to keep every group under 900 s. The checker estimates the test_demo0_terminal_determinism.py chunk holding two full subprocess builds at roughly 760-1,020 s, which is likely over the cap (Phase 67 measured 1,524 s for the whole file). X67-08's 3,600 s exception was for Phase 67 only. What should the cap be?"

**Options offered, in order:** `3,600 s for that file (Recommended)`; `One node per group, 900 s`.

**Selected (verbatim):** "3,600 s for that file (Recommended)" -- "Adopt the X67-08 shape for Phase 68: test_demo0_terminal_determinism.py (and any single file that alone exceeds 900 s) gets its own background run capped at 3,600 s. Every other group stays at 900 s."

## R68-08 -- The three DEMO-0 reds in the 68-04 compare (plan-checker W1)

**Question (verbatim):** "In the 68-04 phase-end compare, the three DEMO-0 nodes R66-C01..C03 are red in BASE65 too, so the judge sees them as unchanged. The plan currently relies on an orchestrator 'statement' that they are expected (X67-09 covered Phase 67 only). How should they be handled?"

**Options offered, in order:** `Rely on BASE65 equality (Recommended)`; `Rule them expected for 68`.

**Selected (verbatim):** "Rely on BASE65 equality (Recommended)" -- "Drop the 'statement'. They pass the judge as unchanged against BASE65 under R66-C01..C03 (re-baseline: environmental). Count each location separately and check the pre-registered error lines. Any other change is a STOP."

## R68-09 -- Plan revision scope after plan-checker round 1

**Question (verbatim):** "After these rulings, how should the plans be revised?"

**Options offered, in order:** `Fix all warnings, re-check (Recommended)`; `Blockers only`.

**Selected (verbatim):** "Fix all warnings, re-check (Recommended)" -- "gsd-planner applies your rulings and fixes W1-W9. W9 splits 68-02 Task 1 and backgrounds the probes. Unlabelled picks are labelled "Agent pick (not a ruling)": the shard-6 placement and the tripwire docstring paragraph. Then the plan-checker runs round 2, and I report back before committing."

## Plan-checker round 2 (2026-12-01): 0 blockers, 8 warnings, 3 info. Asked together in one AskUserQuestion.

## R68-10 -- Plan-checker round 2 warnings

**Question (verbatim):** "Plan-checker round 2 on the Phase 68 plans: no blockers, all round-1 findings closed, all 39 threat rows pass, and every pinned script and dry run reproduces. It raised 8 new warnings, mostly planner-level:
1. Check each of the three DEMO-0 failures separately, using only the 23 named group outputs.
2. Cross-reference the five probe-backed 68-02 rows to the 68-03 tests that re-prove them, and have me read the probe in the 68-02 SUMMARY before dispatching 68-03.
5. Prefix two test names that also exist in test_demo1b_run.py.
6. Group G20-mk is pre-set to 3,600 s on a misquoted 2,990 s figure. The measured times were 505 s and 559 s, so set it to 900 s and let the one-time re-run handle any overrun.
7. Add a positive control to test 2's request counter.
Plus 3 small info fixes. How should these be handled?"

**Options offered, in order:** `Fix all, re-check (Recommended)`; `Fix all, no re-check`; `Accept as disclosed`.

**Selected (verbatim):** "Fix all, re-check (Recommended)" -- "gsd-planner fixes warnings 1, 2, 5, 6 and 7 plus the 3 info items. Then the plan-checker runs round 3, and I report back before committing."

## R68-11 -- Adoption-manifest scan (round 2 warning 3)

**Question (verbatim):** "Warning 3: test_demo1a_adoption_manifest.py scans src/hayes_verify/*.py and tests/test_*.py, so it will read the two new Phase 68 files. It only flags an adoption header or a byte-copied origin blob, so the risk is low, but the 68-04 compare doesn't run it. What should happen?"

**Options offered, in order:** `Run it in 68-03's pre-commit sweep (Recommended)`; `Add it to the 68-04 compare set`; `Record as a Phase 69 item`.

**Selected (verbatim):** "Run it in 68-03's pre-commit sweep (Recommended)" -- "Add that one file to 68-03 Task 2's pre-commit run. The 68-04 file set, digests and node counts stay as pre-registered."

## R68-12 -- RESEARCH open-questions marker (round 2 warning 4)

**Question (verbatim):** "Warning 4: the committed 68-RESEARCH.md section 'Open Questions' has no (RESOLVED) marker. Its questions are resolved by R68-01..06 and mapped in 68-01's § Common. What should be done?"

**Options offered, in order:** `Line-neutral heading suffix (Recommended)`; `Leave it, disclose`.

**Selected (verbatim):** "Line-neutral heading suffix (Recommended)" -- "I append ' (RESOLVED: R68-01..06)' to that one heading line with a byte-exact edit that adds no lines, committed with the STATE/ROADMAP update."

## R68-13 -- Plan-checker round 3 warnings (0 blockers, 4 warnings)

**Question (verbatim):** "Plan-checker round 3 on the Phase 68 plans: no blockers, all round-2 items closed as ruled, all 39 threat rows pass, and every digest and rehearsal reproduces. It raised 4 low warnings, all in 68-04:
1-3. Three stale or garbled prose lines: a must_haves line still says 'two' 3,600 s runs, a facts line describes the old pooled check, and a TAB byte replaced '\t' in a path.
4. The new failures script fails closed but can raise a FALSE STOP if a passing test's captured output contains a 'file.py:N: X' line, because it scans the -rA PASSES section too.
How should these be handled?"

**Options offered, in order:** `Fix all 4, targeted re-check (Recommended)`; `Fix 1-3, keep 4 as is`; `Accept all as disclosed`.

**Selected (verbatim):** "Fix all 4, targeted re-check (Recommended)" -- "The planner fixes the 3 prose lines and limits the failures script to the FAILURES/ERRORS sections, then re-pins its sha. A short checker pass covers only those edits and the re-pinned script, and I report back before committing."

## R68-14 -- Review warnings CR68-WR-01 / CR68-WR-02 after verification (given 2026-12-02)

**Context.** 68-VERIFICATION.md (round 1) passed 5/5 with the two warnings carried as an orchestrator agent pick.
The verifier noted that X66-U1 has the orchestrator take the recommended option, and that 68-REVIEW.md recommends
adding tests, so the carry departed from X66-U1. The orchestrator put the choice to the developer.

**Question (verbatim):** "Phase 68 passed verification 5/5 with no gaps. The code review raised two test-gap warnings: CR68-WR-01 (most read-refusal checks in the fetch transport are untested) and CR68-WR-02 (no test proves TLS can't be switched off, and the redirect test skips the real redirect path). I had picked 'carry them to the Phase 69 go/no-go packet', but the verifier correctly pointed out that your X66-U1 ruling says I take the recommended option, and the review recommends adding the tests. How should they be handled?"

**Options offered, in order:** `Add the tests now (Recommended)` -- "Matches X66-U1 and the review. A gap plan 68-05 adds tests only, no source change, then reruns the affected test files and re-verifies. Costs one plan plus the run time, roughly 1.5–2 h."; `Carry to the go/no-go packet` -- "No change in Phase 68. Both warnings are written into the Phase 69 plan and quoted in the go/no-go packet, so you weigh them at that checkpoint. Faster; the tests stay weak until a later milestone."

**Selected (verbatim):** "Add the tests now (Recommended)"

**Scope.** This covers CR68-WR-01 and CR68-WR-02 only. The eight Info items CR68-IN-01..08 were not named and are
not covered; they stay carried as disclosed in 68-VERIFICATION.md.
