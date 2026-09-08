# 14-DEBT-CLOSURE.md — v1.0's 19-item `tech_debt` census, final disposition

**Written:** 2026-09-08, by plan `14-07` (Wave 7), Task 1. This is DEBT-02's closing statement and
`.planning/ROADMAP.md`'s Phase 14 Success Criterion 3's evidence.

**What this is.** `14-DEBT-TRIAGE.md` (plan `14-01`) re-measured all 19 of v1.0's `tech_debt` items
against the live tree and classified each with a four-label vocabulary — nine
`already-closed-deliberately`, ten `still-true-and-actionable`, none `already-closed-incidentally`,
none `still-true-and-correctly-accepted`. Plan `14-02` routed three of the ten
(`still-true-and-actionable`) items — V1-01, V1-12, V1-15 — to a blocking developer checkpoint and
recorded a genuine, complete ruling. Plans `14-03` through `14-06` discharged the remaining seven
`still-true-and-actionable` items with named tests. This document is the final accounting: it takes
all 19 rows and gives each one **final disposition**, drawn from exactly four allowed values, with
every `discharged` row citing a test a resolver (Task 2, below) proves is defined at module level, and
every `accept` row carrying a rationale the same resolver proves is non-empty.

**What this document does not do.** It **supersedes nothing and edits nothing**.
`.planning/milestones/v1.0-MILESTONE-AUDIT.md` and `14-DEBT-TRIAGE.md` are both left byte-unchanged
by this plan:

```
./.venv/Scripts/python.exe -c "import subprocess; r = subprocess.run(['git','diff','--quiet','--','.planning/milestones/v1.0-MILESTONE-AUDIT.md','.planning/phases/14-v1-0-debt-triage/14-DEBT-TRIAGE.md']); print('prior-records-unchanged-exit', r.returncode)"
prior-records-unchanged-exit 0
```

It does not tick any ROADMAP or REQUIREMENTS checkbox (§ Named non-actions, item 2). It does not
re-open, re-rule, or re-verify plan `14-02`'s checkpoint — the developer's verbatim ruling is carried
below exactly as `14-02-SUMMARY.md` records it, with no rationale invented on the developer's behalf.

---

## 1. The disposition table — all 19 rows

Same row order and IDs as `14-DEBT-TRIAGE.md` § 4. Columns: `ID | Item | Final disposition |
Enforcing test or reason`.

Allowed values in **Final disposition**, and nothing else: `already-closed-deliberately`,
`discharged`, `accept`, `requires-developer-disposition`.

| ID | Item | Final disposition | Enforcing test or reason |
|---|---|---|---|
| V1-01 | Boundary 5 | accept | Developer's verbatim ruling (`14-02-SUMMARY.md` § "Task 3 -- Status", `DEVELOPER RESPONSE (VERBATIM):` block): "V1-01: accept". No further words were recorded verbatim. What is being accepted, for a reader's context (this is `14-JUDGEMENT-CALLS.md`'s own prepared analysis, offered to the developer before the ruling -- **not** the developer's words, and not attributed to them): the netblock plugin (`tests/aa4_suite_netblock.py`) is never installed under the baseline `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp` command; `pyproject.toml`'s `addopts` is left unchanged; TEST-01's offline guarantee under the baseline command continues to rest on the four import-closure gates alone. `tests/test_aa4_suite_offline.py::test_offline_claim_records_both_channels_and_their_limits` already keeps the module's own docstring honest about this limit and keeps a previously-retired overclaiming sentence from reappearing -- cited as the check that keeps the accepted state honestly disclosed, not as a new mitigation this plan created. |
| V1-02 | W1 | discharged | `tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site` (plan `14-06` Task 1). |
| V1-03 | W2 | discharged | Both halves, cited separately because W2 has two independent directions: `tests/test_aa4_github_app_launcher.py::test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum` (forward correspondence, plan `14-05` Task 2) and `tests/test_aa4_suite_analyser.py::test_every_governed_check_enum_value_is_emitted_by_exactly_one_module` (cross-module reverse totality, plan `14-05` Task 3). |
| V1-04 | W3 | discharged | `tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering` (plan `14-06` Task 2). One interlock test covers both V1-04 and V1-05: the symptom's tier-2-only placement (W3's own claim) and its dependence on `aa4_real_evidence.PRIMARY_REASON_PRECEDENCE`'s ordering (W4's own claim) are two legs of the same order-dependence property, driven by the same real-order/reversed-order fixture pair -- splitting them into two tests would duplicate the fixture construction without adding a distinguishing assertion. |
| V1-05 | W4 | discharged | `tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering` (plan `14-06` Task 2). Same test and same reason as V1-04's row, immediately above. |
| V1-06 | W5 | already-closed-deliberately | Lane B, 2026-09-01 (`8b4b68389d`, merged `5f398c8677`). Enforcing check: `tests/test_aa4_run_orchestration_purity.py::test_the_sanctioned_import_set_arm_catches_an_unlisted_first_party_import`. |
| V1-07 | W6 | already-closed-deliberately | Phase 12, requirement LINT-03/D12-17, 2026-09-06 (`12-LINT-MEASUREMENT.md` § "W6 re-derived"). Enforcing check: `tests/test_lint_line_length_regression.py::test_the_tracked_surface_covers_w6s_ungated_population`. |
| V1-08 | W7 | discharged | Both halves cited separately, same reasoning as V1-03: `tests/test_d8_closure_structural_map.py::test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope` (`REVIEWED_MODULES` totality, plan `14-04` Task 1) and `tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope` (`MODULE_ENTRY_POINTS` totality, plan `14-04` Task 2) -- two independently hand-maintained sets, each needing its own totality gate. |
| V1-09 | N1 | already-closed-deliberately | Lane A, 2026-09-01 (`e688f9a006`, merged `5ec76de811`). Enforcing check: `tests/test_aa4_suite_structural_map.py::test_structural_map_matches_the_golden_byte_for_byte`, with mandatory negative control `tests/test_aa4_suite_structural_map.py::test_a_crlf_golden_is_caught_rather_than_hidden_by_the_reader`. |
| V1-10 | N2 | already-closed-deliberately | Lane A, 2026-09-01 (`e688f9a006`, merged `5ec76de811`). Enforcing check: `tests/test_aa4_run_orchestration.py::test_no_reserved_fixture_prefix_leaked_into_the_golden_record`, with mandatory negative control `tests/test_aa4_run_orchestration.py::test_the_golden_contract_predicate_catches_each_synthetic_offender`. |
| V1-11 | N3 | discharged | `tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares` (plan `14-03` Task 1). |
| V1-12 | N4 | requires-developer-disposition | **This is the row this closure record must not paper over.** The developer *did* rule, on 2026-09-08 (plan `14-02` Task 3): verbatim, "V1-12: Pin by test" (`14-02-SUMMARY.md` § "Task 3 -- Status", `DEVELOPER RESPONSE (VERBATIM):` block). That ruling directs a fix -- a new test asserting `validate_evidence_record`'s own correctness, including that its `registry=` construction is genuinely load-bearing (`14-JUDGEMENT-CALLS.md` § V1-12, option (a)). Plan `14-02`'s own binding constraint required that no fix be implemented in that plan regardless of what was ruled, and verified this session, no later plan implemented it either: `./.venv/Scripts/python.exe -c "import subprocess; out = subprocess.run(['git','grep','-rn','--','validate_evidence_record','--','*.py'], capture_output=True, text=True, cwd='.'); print(out.stdout)"` finds exactly one hit anywhere in the tree, `src/hayes_verify/aa4_evidence_contract.py:162`'s own `def` -- no test file references the name. This row therefore is **not** `discharged` (no enforcing test exists) and is **not** `accept` (the developer did not accept the risk; they directed engineering work). Recorded here under `requires-developer-disposition` as the closest of the four allowed values, with the mismatch stated explicitly rather than smoothed over: this value's literal definition elsewhere in this document ("routed, presented, and not answered") does not describe V1-12 precisely -- a ruling **was** given. What genuinely remains outstanding is not a developer decision but an unimplemented, unplanned engineering task the ruling directs. Next action: author a follow-up plan adding a test that constructs `validate_evidence_record` directly and asserts (i) a valid record raises nothing, (ii) an invalid record raises `jsonschema.exceptions.ValidationError`, and (iii) the `registry=` kwarg is genuinely load-bearing, per `14-JUDGEMENT-CALLS.md`'s own option (a). Date ruling given: 2026-09-08. Date follow-up plan authored: none yet. |
| V1-13 | WR-04/WR-03 prose | already-closed-deliberately | Developer ruling, 2026-09-01 (`3d5dcc701f`). Enforcing check: `tests/test_d8_closure_records.py::test_the_readiness_record_transcribes_every_pinned_disposition`. |
| V1-14 | two stale planning artifacts | already-closed-deliberately | Lane E, Option 1, 2026-09-01 (quick task 260901-ejo; `1d37a42441`, `de0121708a`, `f93b11cec3`). No automated test pins this absence -- `14-DEBT-TRIAGE.md` records this explicitly. The check named there and reproduced here is the command itself: `./.venv/Scripts/python.exe -c "import pathlib; print('HANDOFF.json exists:', pathlib.Path('.planning/HANDOFF.json').is_file()); print('continue-here.md exists:', pathlib.Path('.planning/phases/02-ctrl-039-live-runtime-frozen-binding/.continue-here.md').is_file())"` -- both print `False` in this session. |
| V1-15 | Phase 2 fsmonitor flake | accept | Developer's verbatim ruling (`14-02-SUMMARY.md` § "Task 3 -- Status"): "V1-15: accept with residual stated". That phrase is, word for word, `14-JUDGEMENT-CALLS.md`'s own label for its option (a): accept the flake's load-conditional gate, with the residual explicitly named rather than silently accepted -- a critical security gate's enforcement (`tests/test_aa4_git_object_provider.py::test_injected_fsmonitor_config_cannot_execute_a_program`) remains load-conditional, and any "0 skipped" full-suite attestation over it remains not reliably reproducible. See § 4, below, for this run's own observed skip-or-pass status, added as an evidence update only -- not a disposition change. |
| V1-16 | Phase 3 T-3-37 | discharged | `tests/test_aa4_real_evidence.py::test_envelope_by_code_keeps_every_contributing_checks_detail` (plan `14-03` Task 2). |
| V1-17 | T-4-66 six-row class | already-closed-deliberately | Lane D, 2026-09-01 (`df191bf889`; register `1659dd11f7`). Enforcing check: `tests/test_d8_closure_interpreter_binding.py::test_no_phase_six_plan_invokes_a_bare_python`, non-vacuity pinned by `tests/test_d8_closure_interpreter_binding.py::test_every_plan_contributes_at_least_one_bound_invocation`. |
| V1-18 | T-6-84 | already-closed-deliberately | Lane C, 2026-09-01 (`565415233d`; register `e2c6d5693b`, merged `25d92e4717`). Enforcing check: `tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function`. |
| V1-19 | T-6-10 | already-closed-deliberately | Lane D, 2026-09-01 (`1659dd11f7`). This is a corrected record (`06-01-PLAN.md:462`), not an enforcing test -- the same shape `13-REVIEW-DISPOSITIONS.md` calls `corrected` -- and `14-DEBT-TRIAGE.md` records it the same way; carried unchanged here. |

---

## 2. Count reconciliation

Arithmetic, shown once:

```
19 total
 − 9  already-closed-deliberately  (V1-06, V1-07, V1-09, V1-10, V1-13, V1-14, V1-17, V1-18, V1-19)
 − 7  discharged                   (V1-02, V1-03, V1-04, V1-05, V1-08, V1-11, V1-16)
 − 2  accept                       (V1-01, V1-15)
 − 1  requires-developer-disposition (V1-12)
 ────
 =  0
```

9 + 7 + 2 + 1 = 19.

**Programmatic self-count**, run against this document's own table:

```
./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (V1-(?:0[1-9]|1[0-9])) \|', t, re.M); print(len(rows), len(set(rows)))"
19 19
```

**Per-disposition count, derived from the same parse** (so the prose numbers above and the table
cannot drift independently of one another):

```
./.venv/Scripts/python.exe -c "
import re, pathlib
from collections import Counter
t = pathlib.Path('.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md').read_text(encoding='utf-8')
rows = re.findall(r'^\| (V1-\d\d) \|[^|]*\|([^|]*)\|', t, re.M)
print(len(rows), Counter(d.strip() for _, d in rows))
"
19 Counter({'already-closed-deliberately': 9, 'discharged': 7, 'accept': 2, 'requires-developer-disposition': 1})
```

Matches the arithmetic above exactly: 9 already-closed, 7 discharged, 2 accept, 1
requires-developer-disposition, 19 total.

---

## 3. Success Criterion 3, answered directly

`.planning/ROADMAP.md`'s Phase 14 Success Criterion 3 asks for "a follow-up written record confirm[ing]
zero of the items remain in an unclassified or ambiguous state -- the state DEBT-01 exists to
eliminate." **Zero items remain unclassified or ambiguous.** Every one of the 19 rows above carries
exactly one of four precisely defined values, and the count reconciles programmatically against the
table itself (§ 2) rather than by prose assertion alone.

This is not the same claim as "every item is closed." One row, V1-12, is
`requires-developer-disposition` -- and per § 1's row, that label is being used as the closest
available bucket for a state this document's own four-value vocabulary did not anticipate: a
developer ruling **was** given (2026-09-08, quoted verbatim), directing a fix that remains
unimplemented and unplanned. This is a **definite classification**, not an ambiguous one: a reader
who reads V1-12's row learns precisely what happened (a ruling, quoted), precisely what remains
(an unimplemented test, no follow-up plan), and precisely what the next action is (author that follow-up
plan). SC3's own wording is about *ambiguity*, not about *completeness of engineering work* --
"requires-developer-disposition" would misdescribe V1-12 if read as "awaiting a developer decision,"
so this document states outright: V1-12 is **not** awaiting a developer decision. It is awaiting a
follow-up plan to execute a decision the developer already gave. No sentence in this document claims
SC3 is met by a route this record does not support, and no accept was fabricated to make this
paragraph read cleaner than the tree actually is.

DEBT-02 (`.planning/REQUIREMENTS.md`) asks that every still-true-and-actionable item be "either
discharged with its own enforcing check, or re-dispositioned to accept with a written rationale."
V1-12 is neither. **DEBT-02 is therefore not complete after this plan**, and this document does not
tick it (§ Named non-actions, item 2) -- stated here as the reasoned evidence for whichever later
step (`/gsd:verify-work`) makes that determination.

---

## 4. Full-suite verification

Taken by Task 3, after every other task in this plan (Tasks 1 and 2, both above) was complete, and
after confirming no other pytest process was running in this tree.

**Command:**
```
./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp
```

**Final line, verbatim:**
```
1323 passed in 360.02s (0:06:00)
```
Exit code `0`. No failures, no errors, no skips.

**Reconciliation against the standing pre-phase figure (1307 passed / 0 failed / 214.42s at HEAD).**
This phase added exactly 16 new test functions across six prior plans and this one:

```
14-02:  3  (tests/test_governance_coverage_phase_fourteen_checkpoint.py, all three new)
14-03:  2  (test_upstream_tier_sets_classify_no_code_no_module_declares,
            test_envelope_by_code_keeps_every_contributing_checks_detail)
14-04:  2  (test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope,
            test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope)
14-05:  2  (test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum,
            test_every_governed_check_enum_value_is_emitted_by_exactly_one_module)
14-06:  2  (test_every_sealed_record_passed_through_the_single_validation_site,
            test_the_tier_two_primary_reason_rests_on_phase_threes_ordering)
14-07:  5  (this plan's own tests/test_governance_coverage_phase_fourteen_debt_closure.py)
──────
   16  total added
```

`1307 + 16 = 1323` -- an **exact match** against this run's own total. No discrepancy to investigate;
nothing was dropped, silently skipped, or double-counted.

**The fsmonitor test's status in this run.** `tests/test_aa4_git_object_provider.py::
test_injected_fsmonitor_config_cannot_execute_a_program` (V1-15's own enforcing gate) is not named
individually in `-q` output, but this run's summary line reads "1323 passed" with **no skipped
count at all** -- pytest's `-q` summary always reports a nonzero skip count explicitly when one
exists (e.g. "N passed, M skipped"), and none appears here. This run's total (1323) also matches the
reconciliation above exactly, which would not hold if one test had skipped instead of passed. **This
run's observation: the fsmonitor test passed, not skipped.** Per this plan's own action text, this is
recorded as an evidence update to V1-15's row only -- **not** a disposition change. V1-15's row (§ 1)
still reads `accept`, exactly as the developer ruled; a single passing observation neither confirms
nor refutes the flake's own non-determinism (`14-RESEARCH.md` Open Question 2), any more than a
single skip would have.

**Closing assertions, all re-run after the full-suite run above:**

| Assertion | Command | Result |
|---|---|---|
| Production code unchanged, this plan | `git diff --quiet -- src/; echo $?` | `src-unchanged-this-plan-exit=0` |
| Frozen surfaces unchanged | `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md pyproject.toml schemas/; echo $?` | `frozen-surfaces-unchanged-exit=0` |
| Worktree baseline | `git status --porcelain`, parsed | `untracked: 250 >=245: True`; `wave2d_modified_tracked: 7` -- the same seven paths this plan started with (`examples/pilot_request.json`, `generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json`, `generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json`, `generated/wave2d/evaluator-expansion/priority2_remaining_summary.json`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, `scripts/Protect-HayesVerifyDefaultBranch.ps1`, `scripts/build_priority2_remaining_backlog.py`) |
| ROADMAP.md raw-byte profile | `./.venv/Scripts/python.exe -c "d=open('.planning/ROADMAP.md','rb').read(); print('CRLF',d.count(b'\r\n'),'bareCR',d.count(b'\r')-d.count(b'\r\n'),'bareLF',d.count(b'\n')-d.count(b'\r\n'))"` (CLAUDE.md's own command shape) | `CRLF 475 bareCR 2 bareLF 3` -- identical to the baseline stated in CLAUDE.md |
| No ROADMAP/REQUIREMENTS checkbox ticked | `grep -n "DEBT-02" .planning/REQUIREMENTS.md`; `grep -n "Phase 14" .planning/ROADMAP.md` | `- [ ] **DEBT-02**` (unticked); `- [ ] **Phase 14: v1.0 Debt Triage**` (unticked) |

Every frozen surface and the protected worktree are provably intact after the phase's one budgeted
full-suite run.

---

## 5. Corrections this phase made to earlier records

Three corrections, each in the WR-05 shape (`13-REVIEW-DISPOSITIONS.md:63`): what was wrong, how it
was found, what is actually true, and that it is recorded rather than silently amended.

1. **`14-RESEARCH.md`'s Architectural Responsibility Map cited the wrong path for
   `MODULE_ENTRY_POINTS`.** What was wrong: that map's W7 row cited
   `src/hayes_verify/aa4_suite_coverage_analyser.py`. How it was found: plan `14-01` Task 1, verifying
   V1-08's evidence directly rather than trusting RESEARCH's citation -- `./.venv/Scripts/python.exe
   -c "import pathlib; print(pathlib.Path('src/hayes_verify/aa4_suite_coverage_analyser.py').is_file())"`
   prints `False`. What is actually true: the constant lives at
   `tests/aa4_suite_coverage_analyser.py:150`, confirmed present there and consistent with
   `14-PATTERNS.md`'s own citation. This is recorded in `14-DEBT-TRIAGE.md`'s V1-08 row; the W7
   finding itself (two hand-maintained sets, no totality assertion) was unaffected -- only the file's
   location was wrong.

2. **The audit's own W1 characterisation ("Phase 4 has ~32 `_seal` paths and one validated") does not
   match the live tree.** What was wrong: this plan's own Task 1 `<behavior>` block (in `14-06-PLAN.md`)
   repeated that framing and additionally asserted that "gate 1, gate 2 or gate 3 unmet" each force
   `seal_blocked_run` to return `sealed_record is None`. How it was found: plan `14-06` Task 1,
   deriving `seal_blocked_run`'s actual shape via `ast` rather than trusting either the audit's prose
   or the plan's own `<behavior>` text, then driving each named gate's unmet path against the real
   function. What is actually true, re-confirmed this session (`git diff --quiet -- src/` exits `0`,
   so nothing in the production module has changed since `14-06` measured this): there is one
   record-construction site adjacent to one validation call site (`_call_record_validator`, exactly
   two grep hits, `src/hayes_verify/aa4_run_orchestration.py:582` and `:1182`) -- not ~32
   validated-or-not arms. Gate 1 (`underlying_results`) and gate 2 (`run_authorization`) unmet do
   **not** force `sealed_record is None` -- `tests/test_aa4_run_orchestration.py`'s own pre-existing
   `test_required_underlying_result_set_is_frozen_at_three` and
   `test_absent_authorization_still_seals_a_complete_record` prove the record still seals under both
   maximally-unmet conditions (ORCH-01/ORCH-03 require exactly this). Only gate 3
   (`result_aggregation`), a failed clock seam, and a failed provenance seam genuinely force
   `sealed_record is None`. `14-06-SUMMARY.md` records this correction in full; this document carries
   it forward rather than re-deriving it, and V1-02's row above cites the test that discharges the
   *actual* property (a single validation site, exercised against the three real blocking paths), not
   the plan's originally assumed pair.

3. **This plan's own Task 1 instructions assumed only two outcomes for the three routed-checkpoint
   items (V1-01, V1-12, V1-15): "`accept` if a developer ruling says so, verbatim; `requires-
   developer-disposition` otherwise."** What was wrong: that binary does not describe V1-12, where a
   ruling **was** given but directs unimplemented, unplanned work. How it was found: re-reading
   `14-02-SUMMARY.md`'s verbatim developer-response block directly (not summarised) and independently
   confirming, this session, that no test anywhere in the tree exercises
   `validate_evidence_record` (§ 1, V1-12's own row, cites the exact command run). What is actually
   true: V1-12's row is recorded under `requires-developer-disposition` as the closest available value
   in this document's four-label vocabulary, with the mismatch stated explicitly in that row and in
   § 3 above, rather than either forcing it into `accept` (which would misstate that the developer
   took the risk) or silently treating the label's literal "not answered" wording as accurate (it is
   not -- the developer did answer).

---

## 6. Named non-actions

Seven things this plan deliberately did not do, so a later reader does not mistake silence for
completion or for an oversight:

1. **`.planning/milestones/v1.0-MILESTONE-AUDIT.md` was not edited.**
   `git diff --quiet -- .planning/milestones/v1.0-MILESTONE-AUDIT.md` exits `0` (confirmed in this
   document's header and re-confirmed in Task 3's closing assertions).
2. **No `.planning/ROADMAP.md` or `.planning/REQUIREMENTS.md` checkbox was ticked.** Phase completion
   is `/gsd:verify-work`'s business, not this plan's (per this plan's own binding constraints). This
   is also the correct outcome on the evidence: § 3 above shows DEBT-02 is not fully satisfiable yet
   (V1-12 remains `requires-developer-disposition`), so ticking it here would be exactly the
   fabricated-green failure this whole phase exists to catch.
3. **`pyproject.toml` was not modified.** `git diff --quiet -- pyproject.toml` exits `0`. V1-01's
   `accept` disposition (§ 1) leaves the netblock plugin opt-in, as ruled.
4. **`classify_upstream_envelope`'s tier-2 arm (`codes[0]`) was not made precedence-aware.** V1-04/W3's
   debt was never that the *behaviour* was wrong -- Phase 3's `PRIMARY_REASON_PRECEDENCE` ordering
   already makes the real-world result correct, confirmed by plan `14-06`'s reversed-order RED
   capture (the interlock test fails when the ordering is reversed, proving the code's correctness
   genuinely depends on that ordering rather than computing precedence itself). The debt was the
   *missing assertion* that this dependency exists and holds -- which plan `14-06` Task 2 supplied.
   Changing the production arm itself was never in scope and was not done; `git diff --quiet -- src/`
   exits `0` for this entire plan.
5. **`.planning/phases/13.1-anchor-durability/` was not touched.** It is a differently-named piece of
   work (Ruby/C++ anchor-durability tagging, developer-authorised 2026-09-07) that briefly collided
   with this phase's directory name before being renamed. Confirmed this session:
   `git diff --quiet -- .planning/phases/13.1-anchor-durability/` exits `0`. Its D7-02 supersession,
   `ANCH-01`, and its two evidence tags are not referenced by any row in § 1.
6. **D4-15, D5-13 and D7-02 were not re-opened, mentioned as open, or re-characterised.** D4-15 and
   D5-13 are terminally declined Phase 6 checkpoints; D7-02 was superseded by a genuine 2026-09-07
   developer decision unrelated to this phase's v1.0 `tech_debt` block. None of the 19 rows above,
   and no section of this document, names any of the three as open or re-litigates their prior
   dispositions.
7. **No item's out-of-scope reason was found absent from the tree.** Per `14-04-SUMMARY.md` § "Out-of-
   scope reasons -- none absent": every entry in both W7 allowlists (`_AA4_MODULES_DELIBERATELY_
   OUT_OF_D8_REVIEW_SCOPE`, `_AA4_MODULES_WITH_NO_ENTRY_POINT_ALLOWLIST`) carried a tree-derived
   reason of at least 20 stripped characters; none required a "no recorded reason found" fallback.
   Stated here because this plan's own instructions asked it to be surfaced whether or not it
   occurred, and it did not occur.

---

*Phase: 14-v1-0-debt-triage*
*Plan: 14-07, Task 1*
