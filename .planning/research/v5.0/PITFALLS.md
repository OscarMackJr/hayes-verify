# Domain Pitfalls -- v5.0 DEMO-2+3 (Reusable Acquisition and Supported Control Execution)

**Domain:** Adding fixture-proven acquisition for four evidence classes and per-control evaluators to a governed, certified, fixture-only assessment pipeline
**Researched:** 2026-10-03
**Overall confidence:** HIGH for repository-internal mechanisms (read from CLAUDE.md, the memory index and linked notes, v4.0 and v4.1 audits, Phase 32 REVIEW/-2/-3/-4 and SECURITY, the v4.1 PITFALLS, the v5.0 start rulings, the approved profile JSON and the W1 diagnosis). No external API is involved, so no web research was needed. Items marked (inferred) are my reading of how an existing mechanism will meet new code and have not been run -- no pytest was run for this file.

**Phase labels.** Phases continue from 33. I use these working labels, which the roadmap may renumber:
**P-MAINT** (suite runtime, first), **P-DESIGN** (per-control evidence design), **P-ACQ** (service/organizational/application/EMS acquisition), **P-EVAL** (evaluators), **P-W1** (EMS request), **P-GATE** (closing blocking gate and run request).

**Facts the pitfalls rest on (measured, not recalled):**
- The approved profile (`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`) holds 21 controls. Each carries `when_authority_absent: UNSUPPORTED` and `human_review_triggers: []`. Its top-level keys are `approval, controls, ems_pin, evidence_source_classes, profile_id, profile_kind, profile_version, schema_version`.
- The ruled target contract cannot carry the 8 classification inputs EMS names, because `additionalProperties: false` (D22-07, D23-20). `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` measured the nine-position applicability refusal chain; position 4 is `EMS_NOT_APPLICABLE_RULE_ABSENT`.
- `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` is an existing W1-style request register: 176 rows under 5 request ids, "Transmitting a request is not Hayes's act". The register is the precedent for the P-W1 form.
- v4.1 close: 4974 tests passed, 9 known failures carried, 1:54:03 wall clock. `pyproject.toml` is on the guard hook's `DENY_PATHS` ("byte-unchanged through Phase 27"). The guard also denies `--basetemp` and any second concurrent `-m pytest`.
- `origin/main` counts "46 supported / 34 unsupported" against registry v1.10 (`DRAFT`/`CANDIDATE_FROZEN`). DEMO-0 counted 0 of 80. Neither is a Hayes v5.0 figure.

---

## Critical Pitfalls

### Pitfall 1: Splitting the suite so the parts no longer add up to the whole (or only move the time)

**What goes wrong:** The maintenance phase must fit a 4974-test, 1h54m suite under a 2-hour in-session limit. Three failure shapes:
1. A split is described as covering the suite, but a file, a parametrization or a `-k` expression drops out. Shards green, whole-suite behaviour lost, and nothing fails.
2. Shards cannot run in parallel here. The guard hook denies a second concurrent `-m pytest`, and the fixed `--basetemp=.pytest-temp` makes concurrent runs delete each other's live `tmp_path`. Serial shards total the same wall time. The split only helps if each shard stays under the per-command ceiling, and the sum is still about 2 hours unless tests are made faster.
3. The "fix" is to edit `pyproject.toml` (denied by the guard; byte-unchanged through Phase 27), override `--basetemp` (denied; it also trips the credential sweep, per 19-09), or mark slow tests `skip`/`xfail`. Skipping is a silent loss of coverage.

**Why it happens:** "Fits in 2 hours" is a number, and the cheapest way to move a number is to run less. v4.1 left only six minutes of margin, so any v5.0 tests added after the maintenance phase push the whole thing back over.

**Prevention:**
- Define the contract as an enumerated partition: shard N = an explicit list of test files (or node-id prefixes) committed in one tracked manifest outside `pyproject.toml`, with a collected-count per shard that sums to the whole-tree `--collect-only` count. Name the executable check, for example `test_suite_partition_covers_every_collected_test_exactly_once` (union equals collected set, intersection empty, the manifest count equals the sum).
- Pre-register the figures before dispatch: collected total, per-shard counts, per-shard wall clock from a measured serial run. Do not let the executor derive and then confirm them (circular).
- State the unchanged-production claim as a command: `git diff --quiet -- src schemas contracts` exits 0 across the phase. Prove the "no coverage dropped" claim by comparing the multiset of passed node ids before and after, not the pass count alone.
- Budget for growth. v5.0 will add tests after this phase. Set the shard ceiling with headroom (for example each shard at most 75 percent of the limit) so P-ACQ and P-EVAL do not re-break it.
- The 9 known failures (DI-26-01, DI-26-02, DI-28-SUITE-01 x4, DI-31-SUITE-01 x3) must keep the same node ids in the same shards. A new failing id is a regression, not "the known nine".

**Warning signs:** A shard count that is "about" something. A manifest that lists directories instead of files. A skip or `-x`/`--deselect` in the run command. Wall-time claims from a single foreground run.

**Phase:** P-MAINT. Re-check the sum at P-GATE with the final collected count.

---

### Pitfall 2: Suite-splitting hazards -- basetemp collisions, whole-repo walkers, pinned populations

**What goes wrong:** Several tests behave differently when the tree or `.pytest-temp` differs from a fresh session.
- `--basetemp=.pytest-temp` is in-repo and fixed. Two pytest processes (including a leftover from a killed shard) delete each other's live `tmp_path`, which looks like a flaky test defect.
- Leftovers in `.pytest-temp` stay on disk for the whole session. A dangling junction there failed six `test_demo0_runtime_gap_matrix*.py` tests only in the full suite (Phase 31, two aborted full suites). Running shards in sequence in one session means shard 2 sees shard 1's leftovers. Whole-repo walkers (`demo0_runtime_gap_matrix._walk_repository_files`, the credential sweep, the DEMO-1A reconciliation pin) behave differently shard by shard.
- A non-ignored `--basetemp=.pytest-temp-*` trips the credential sweep on the run's own temp dir.
- A walker or pinned set that passed in a full run can fail in a shard because the file it reads was produced by an earlier test (order dependence), or pass in a shard because the file it should reject is absent.

**Prevention:**
- Never override `--basetemp`. Before each shard, check for a live process: `ps -W | grep -i venv | grep -ic "pytho[n]"` returns 0. (A plain `grep -ic pytest` is blind to `python -m pytest` on Windows.) Background each shard only through `run_in_background`, never `nohup` or `&`.
- Wipe-and-verify step between shards, done by the harness rather than by hand: assert `.pytest-temp` holds no dangling links (walk it with `os.walk` and `onerror=raise`) as a precondition. Name it as a command with its assertion, and do not delete leftovers while a gate runs.
- Run the whole-repo-walker files (credential sweep, gap matrix, reconciliation pin, line-length gate, suite-offline) in every shard configuration at least once. Pre-register which shard owns each walker so none is orphaned by the split.
- Any new test that creates links, junctions or long paths must clean them up. Add a named test that fails if `tmp_path` leaves a dangling link behind, for example `test_no_test_leaves_a_dangling_link_in_basetemp`.
- When a test "fails in suite, passes alone", check `.pytest-temp/` and the process list before bisecting.
- Commit any `tests/test_aa4_*` edit before judging GREEN. That file classifies CANDIDATE while dirty and fails other tests.

**Warning signs:** `FileNotFoundError` or `WinError 145` under `.pytest-temp`; the credential sweep naming paths under a temp dir; six gap-matrix failures only after another file ran.

**Phase:** P-MAINT (design), every later phase (each runs a shard before closing).

---

### Pitfall 3: Fixtures shaped to fit the schema, the evaluator or the count

**What goes wrong:** New acquisition and evaluator code is proven on recorded fixtures. A fixture written to satisfy the schema or evaluator the same plan writes proves only that the two agree. Phase 32 planning measured this: a schema capped codes at 31 characters, the synthetic packet was "shaped to satisfy" it, and three real values were 33-36 characters (`LIVE_GITHUB_REPOSITORY_METADATA_READ` at 36). Every test would have passed and the real artifact would have failed one plan later. The v4.0 W3 warning is the same family: committed goldens were amended entry-point output, not raw sealed bytes.

For v5.0 this bites harder. The four new classes have no live exemplar, so the fixtures are invented. Real service, organizational, application and EMS evidence will have missing fields, extra fields, pagination, odd enum values, empty strings and non-ASCII. A fixture that exercises only clean complete input makes each evaluator look supported.

**Prevention:**
- Before any plan is accepted, run a read-only script over the real artifacts that exist (the approved profile, `evidence_source_classes`, the EMS authority registry at the pin, the existing sealed v4.1 package and its schema) and print max length and distinct values per code-shaped field. Hand the figures to the planner and checker.
- Each new evidence-class fixture set must include, per control: a complete case, a missing-field case, an empty-value case, an extra-field case and a conflicting-values case, drawn from the real shapes where one exists. Name the test that enforces it, for example `test_every_evaluator_has_a_fixture_for_each_degraded_input_kind`.
- Schemas for new evidence records use exact `enum`/`const` per field with the real values in the synthetic fixture. Add a negative control that a value shaped slightly wrong is refused.
- Treat any sentence "fixture shaped so it satisfies the pattern" in a plan as a flag. Do not add unfounded invented provenance either: where the real shape is unknown (service, organizational), record it as an assumption in the evidence design and keep the control UNSUPPORTED rather than inventing the shape.
- Keep a fixture's expected result pre-registered in a tracked file written before the evaluator, so the evaluator is judged against a prediction (cf. the Phase 28 prediction at sha256 `33228caa...`).

**Warning signs:** Fixture and schema land in the same commit. All fixtures have every field. A plan with no real-value measurement step. Goldens regenerated from the new code's own output.

**Phase:** P-DESIGN (measure), P-ACQ and P-EVAL (enforce).

---

### Pitfall 4: Invented support counts

**What goes wrong:** The milestone says "the actual supported count is measured, never invented". The traps are specific here.
- Importing a figure from elsewhere: `origin/main`'s "46 supported / 34 unsupported" (registry v1.10, `DRAFT`, with its own definition of "supported") or DEMO-0's 0 of 80. Neither is a measurement of the 21-control profile on this branch.
- A count typed into a summary, ROADMAP line, gate packet or REQUIREMENTS prose rather than derived by code.
- Counting by the wrong field. `reconciliation-final-state-vs-technical-state` shows how: `judgement.technical_state` gives 53 `adapt` where `outcome.final_state` gives 41 plus 12 blocked. A count over a field near the right one gives a plausible wrong number.
- Defining "supported" loosely: a control with an evaluator function is not supported if its evidence class has no acquisition seam, or if applicability stays UNRESOLVED for any real target. Under CLAUDE.md and W1 every control still resolves UNSUPPORTED at applicability for an external target, so "supported on fixtures" and "supported on a real run" differ and must not share a word.
- A count that only goes up by adding evaluator paths, never down, with no mechanism for a control to fall back to "recorded unsupported reason".

**Prevention:**
- Produce the count by one function that walks the 21 controls and returns, per control, an enumerated state plus reason code, and a count by state that is asserted to sum to 21. Test: `test_support_matrix_counts_sum_to_twenty_one_and_are_derived_from_rows`. Never accept a hand-typed count. A tracked document quoting a count must cite the generating command and the digest of the matrix it came from.
- Define two terms in the ruling record before any code: "fixture-evaluable" (an evaluator and an acquisition fixture exist and pass) and "live-supported" (also: acquisition seam exists, applicability resolvable). Report both, and expect live-supported to be 0 while W1 stands. Say that plainly in the first paragraph of the gate packet.
- Pre-register the expected count per class before P-EVAL starts (cf. Pre-register ground truth before dispatch), then compare after. A mismatch is a finding, not a number to adjust.
- Forbid importing the origin/main or DEMO-0 figures except as labelled context, with a test that the matrix source contains no literal `46` or `34` outside a cited context block. (inferred; narrow this to a named literal check when the matrix exists.)

**Warning signs:** A round number. A count equal to the control count. A count that appears in prose before any generated artifact. The words "supported" and "passing" used interchangeably.

**Phase:** P-DESIGN (define terms), P-EVAL (derive), P-GATE (report).

---

### Pitfall 5: Artifact presence treated as effectiveness or compliance

**What goes wrong:** The easiest evaluator for an organizational, service or EMS control is "file X exists" or "record Y has a field". That proves an artifact was found, not that the control operates. The start rulings and PROJECT.md both say artifact presence is never effectiveness. The charter excludes "compliance certification" and "unsupported-control inference". Concretely at risk:
- An organizational evidence class (policy documents, owners, review records) is naturally a document-presence check. Mapping "CODEOWNERS exists" to a PASS verdict is a compliance claim.
- Service evidence (health, runtime, alerting) described by a static config file is declared intent, not observed behaviour. `PLATFORM_ALERT_FLAG_MAY_BE_ABSENT` is already a recorded caveat in the v4.1 packet vocabulary.
- An aggregate across the 21 results (a score, "N of 21 compliant", a green banner).

**Prevention:**
- The evaluator output vocabulary must have no value that reads as compliance. Admit only states such as EVIDENCE_PRESENT_UNASSESSED, EVIDENCE_MISSING, EVIDENCE_CONFLICTING, EVIDENCE_INSUFFICIENT, UNSUPPORTED, HUMAN_REVIEW. Pin the set with a structural test: `test_evaluator_outcome_vocabulary_is_exactly_the_allowlisted_set` (equality, not subset) and a schema `enum` with a negative control rejecting `PASS`, `COMPLIANT` and `EFFECTIVE`.
- For every control, the evidence design records what the evidence can and cannot show. A control whose only available evidence is presence must state "presence only" in its rationale and may not resolve above that. Test: `test_every_presence_only_control_carries_the_presence_only_rationale_code`.
- No aggregate. Add a sweep over the new packages and docs for aggregate keys (`score`, `compliant_count`, `percent`), written the way the existing governance sweeps are, with a negative control that plants one and watches it fire.
- Where judgement is needed, route to `HUMAN_REVIEW` with a trigger (the profile's `human_review_triggers` is empty for the controls inspected, so widening it is a profile change; see Pitfall 8).

**Warning signs:** An evaluator that returns on the first matching file. A rationale string containing "satisfies", "meets" or "complies". A fixture named `*_passing*`.

**Phase:** P-DESIGN (vocabulary), P-EVAL (enforcement), P-GATE (packet wording).

---

### Pitfall 6: Evaluators that turn missing evidence into PASS (fail-open)

**What goes wrong:** This is the documented recurring defect. Phase 9: `anchor_status.get("reachable_from_ref") is False` is False for `None`, so a deleted anchor read as durable. `read_state` compared to the literal "BLOCKED" and never to its enum, so every other token fell through three checks. A `Final` mapping was documented but read by no code. The verifier passed 15/15 while the code reviewer found 3 Criticals, because the verifier probes garbage values, not absent or empty fields. Phase 32 then needed four review rounds (1/1/1/0 Criticals), each a neighbouring route the previous fix left open.

New evaluators are exactly this kind of decider. The existing precedence is `EVIDENCE_UNSUPPORTED > EVIDENCE_MISSING > EVIDENCE_CONFLICTING > EVIDENCE_INSUFFICIENT`, designed against fixtures that never truncate or omit. Specific traps:
- `dict.get(key)` truthiness on `0`, `""`, `[]`, or `None`, giving a PASS-shaped path.
- An `all([])` over an empty evidence list returns True. A `for` over zero records falls through to the default return.
- A `try/except` that returns the "no problem" shape.
- Comparing to a literal rather than to the enum, so an unknown state falls through.
- An acquisition failure (empty class, unreadable record) indistinguishable from "evidence genuinely absent".
- Applying the new evaluators only to the cases the fixture exercises, while the default branch of the dispatcher returns a non-UNSUPPORTED state.

**Prevention:**
- The default of every evaluator and of the dispatcher is UNSUPPORTED or EVIDENCE_MISSING, never a positive state. The only way to a positive-leaning state is an explicit, tested path.
- Per evaluator, a generated degraded-input table is the required test shape: for every field the decision reads, assert the verdict for absent, `None`, empty, wrong type, empty container, unknown enum token, and duplicate record. Name it: `test_every_evaluator_field_degradation_never_yields_a_positive_state`. Brief fixers with the invariant to hold ("no degraded input yields a positive state"), not the reproduced example. Phase 32 round-4 findings were all neighbours of an example.
- Mutation discipline per check: each refusal needs a named disarm/restore (weaken that one check, watch its named test fail, restore). The importable-module-absent ImportError is not RED (see Pitfall 14).
- Do not let a gsd-verifier pass settle a refusal-path question. Use a code review round, and always run a confirmation review after each gap round.
- Positive control and negative control for every guard: a test that fails if the guard leg is deleted.

**Warning signs:** `.get(..., default)` with a truthy default. `is False` / `is True` on a value that can be `None`. An evaluator whose last line is `return SOMETHING_POSITIVE`. Any `except` in an evaluator.

**Phase:** P-EVAL (primary), P-ACQ (acquisition-failure vs absence distinction).

---

### Pitfall 7: Hayes setting EMS values (W1 and the evidence design)

**What goes wrong:** Hayes may file requests, never set EMS values. Plausible v5.0 violations:
- Making a control evaluable by supplying a `not_applicable_rule` in a fixture or a local copy of the EMS applicability authority. The fixture becomes an authority the evaluator trusts. The W1 chain's position 4 `_not_applicable_rule_present` is exactly the check that a convenient fixture would satisfy.
- Widening the target contract so it carries the 8 EMS classification inputs (production, internet_exposed, contains_customer_data, ai_enabled, owner, tier, service_criticality, data_classification) and populating them from Hayes-side guesses. The register already records this as a "Hayes-side contract fact", but the values are EMS-owned classification.
- Writing the W1 request as a statement of the answer ("EMS rule: control X is not applicable when Y") rather than a request for an authority.
- A success criterion that depends on EMS acting, or a gate narrative that quietly assumes the rule will be published.
- Editing anything under `../ems` (denied by the guard and by project rules; not read for this research).
- Per-control evidence design written in authoritative voice ("the control requires...") rather than as a Hayes proposal.

**Prevention:**
- Unresolved applicability stays UNRESOLVED and is disclosed. Test: `test_unresolved_applicability_is_never_converted_to_a_resolved_state_by_a_fixture` drives a fixture that omits `not_applicable_rule` and asserts the run still refuses at the same chain position with the same code (`EMS_NOT_APPLICABLE_RULE_ABSENT`). Evaluator tests that need applicability resolved must inject it through a clearly labelled test-only seam that is asserted unreachable from the entry point, mirroring the earlier "unreachable from the entry point" proofs.
- A sweep over `src/hayes_verify` and `docs/` that no module writes to, or constructs, an EMS authority document, and that no committed EMS-shaped file lacks provenance naming EMS commit `62a8955dc28d9458cd1167fad314926e057c31fc`. Written with a planted-violation negative control.
- The W1 request is a document in the existing register format (`DEMO_1A_EMS_AUTHORITY_REQUESTS.md`): Gap, Missing authority, Evidence, "Hayes sets no EMS value". Generated from code over the measured chain, not typed. Transmitting it is the developer's act, not an agent's; the record must say "not transmitted" unless the developer records otherwise.
- Each per-control evidence design is labelled "Hayes proposal" in a required schema field with a `const`, and carries no `authority` or `requires` verbs. Test the label.
- No milestone success criterion may mention EMS publication. Check REQUIREMENTS.md with a script for criteria that depend on EMS behaviour.

**Warning signs:** A fixture named `applicability_resolved`. A target contract diff. The words "EMS will" or "once EMS publishes" in a success criterion. A request document with a definite rule body.

**Phase:** P-DESIGN (labelling), P-EVAL (applicability handling), P-W1 (the request), P-GATE (disclosure).

---

### Pitfall 8: Digest-pinned and certified files (the approved profile, the target contract, certification records)

**What goes wrong:** The approved profile was ruled in Phase 23 and carries an `approval` block; the v4.0 audit recorded 43 certification digests recomputed against HEAD, and the DEMO-1A reconciliation pins a population by blob (289 rows). Making the 21 controls evaluable end to end may seem to require editing them: widening `human_review_triggers`, adding evidence classes, changing `when_authority_absent`, adding fields to the target contract (which is `additionalProperties: false`), or amending a golden. Any such edit either breaks a digest or, worse, is "fixed" by recomputing the digest by hand, which certifies checks nobody re-ran. A verification report's `covered_digest` also goes `stale` from any byte change in a declared covered file (line endings included) or from an undeclared PLAN/SUMMARY; REQUIREMENTS.md is in every report's covered set, so ticking boxes stales earlier phases.

Also: the sealed v4.1 package replays byte for byte offline and its digests are cited in the acceptance record. Extending shared schemas or builders risks changing that replay.

**Prevention:**
- Default rule: do not edit certified or ruled files. Extend by adding new files and new, additive code beside the old (the G11 rule). Where a profile change is truly needed, it is a developer ruling asked verbatim, not an agent edit, and the supersession pattern (`DEMO_1A_RECONCILIATION_SUPERSESSION.json`, `DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json`) is the precedent for amend-forward.
- Pre-register a digest manifest before dispatch: sha256 of the approved profile, target contract schema, certification JSONs, the v4.1 package and replay record. After each phase, the check is a named command: `git diff --quiet <baseline> HEAD -- docs/demo1a docs/demo1b schemas contracts` exits 0, unless a ruling names the change.
- Never recompute a digest to clear a mismatch. A genuine mismatch means a fresh verifier run or a ruling.
- Tick REQUIREMENTS boxes before the final verifier run. Run `verify:post` hooks (validate-phase edits VALIDATION.md) before the verifier. Diagnose `stale` by diffing covered files, not by recomputing.
- Preserve line endings. The Edit tool normalizes LF lines in mixed-ending planning files; `roadmap.update-plan-progress` injects bare LF; compare raw bytes in Python after every ROADMAP or planning edit. After an LF-normalise, `git update-index -q --refresh -- <paths>` clears a false ` M`.
- CLAUDE.md edits are append-only (it is line-number-cited 15x from 03-RESEARCH.md).
- The existing Phase 22/23 ruling "profile does not carry classification" means an evaluator needing classification must take it from the run-time input, not from a widened profile. State that in the design.

**Warning signs:** `git diff --stat` touching `docs/demo1a/*`, `schemas/*`, `contracts/*`. A task titled "update the profile". A digest recomputation in a diff. A `stale` report cleared without a verifier run.

**Phase:** P-DESIGN (decide where extensions live), every phase (the baseline diff check).

---

### Pitfall 9: Sweeps and pinned sets that new modules trip, and the temptation to route around them

**What goes wrong:** New `src/hayes_verify/*.py` and `tests/*.py` files meet many whole-tree gates, several of which are only visible in the full suite:
- `test_suite_wide_network_capable_imports_are_confined` (`tests/test_aa4_suite_offline.py`): fails closed for any module importing a network-capable module not sanctioned by name. New acquisition code that imports `urllib`, `http`, `socket`, `subprocess` or `ssl` trips it. (Acquisition here is fixtures only, so the right answer is not to import them at all.)
- The credential sweep (`test_aa4_suite_credential_sweep.py`): tracked plus untracked-but-not-ignored files; any new fixture carrying a token-shaped string trips it.
- `tests/test_lint_line_length_regression.py`: pins the exact set of E501 single-token carve-out lines. Ruff-clean long string literals go red only in the full suite.
- Phase 15 component discovery: raw-text token search over `src/hayes_verify/**/*.py` (and the `demo1a_*.py` set). A new module that merely names `applicability_state`, or contains a path-suffix literal like `_live_evaluator.py`, reclassifies a DEMO-0 component. v5.0 is full of such words: "evaluator", "applicability", "live".
- The DEMO-1A reconciliation population pin, the helper-import pins and the DEMO-0 pins (T-32-09).
- `.gitignore` as a pinned population path (blob `131669fb`). See Pitfall 11.
- The `generated/` ignore rule: every path under `generated/` classifies UNRESOLVED / `SOURCE_PATH_GITIGNORED`, never CANDIDATE.

The temptation, seen several times, is to route around: widen the allowlist, add to `_SINGLE_TOKEN_CARVE_OUT_LINES`, add a sanctioned import, fragment a token (`"_live" + "_evaluat" + "or.py"`), rename in a way that disguises it, or relax an existing assertion. Phase 28 and 32 both show checks being "fixed" by weakening them.

**Prevention:**
- Treat a trip as a design signal, not an obstacle. The allowed responses are: choose a different name or shorter literal (verified before the change), reflow the line, or make the module not import the capability. The forbidden responses are listed in the dispatch prompt: no allowlist growth, no pin edit, no token fragmentation, no assertion change. Any forced assertion change goes to the developer as its own ruling.
- Required after adding or editing any module: run the whole `tests/test_demo0_*.py` collection (backgrounded), `tests/test_lint_line_length_regression.py`, the credential sweep, the suite-offline test and the helper-import tests, joined to the commit with `&&`, never `;`. (A `;` committed a 101-column line while the gate returned `1 failed`.) Run the repo `ruff check` only on files the task edited, never `--fix`, never repo-wide.
- Add the v5.0 files to a pre-registered "expected new files" list, so a new module that silently reclassifies something is caught by the discovery comparison: compare live `discover_all_components` statuses to `component_inventory` in `generated/demo/demo_0_authority_record.json` after every module.
- Use an untracked-but-not-ignored path (under `schemas/`, `src/` or `tests/`) when a CANDIDATE fixture is needed, and check `git check-ignore -q -- <path>` first.
- An executor may not widen anything: say so in the prompt, with the accepted path stated ("hand-revert with Edit; escalate").

**Warning signs:** A diff that touches `test_aa4_suite_offline.py`, the carve-out set, a pin constant or the discovery test. A string split across `+`. A passing targeted run presented as the plan's verification.

**Phase:** P-ACQ and P-EVAL (each new module), P-MAINT (decide which shard owns each sweep).

---

### Pitfall 10: Whole-repo walkers and subset verification hide regressions

**What goes wrong:** Targeted runs stay green while the full suite is red. Examples already recorded: `.gitignore` edits (full only), a new refusal inside a shared builder that disarmed a mutation kill two waves earlier with no test file edited (167- and 118-test subsets both green), `test_demo0_*` flips from a new module. With shards (Pitfall 1), the "full" suite is now N invocations, and a plan's own `<verify>` list is the exact thing an executor will run.

**Prevention:**
- A plan touching a shared builder (the evaluator registry, `build_record`-like composition, the schema loader, the support matrix) must run the full sibling test set (all `tests/test_demo1a_*.py`, `tests/test_demo1b_*.py`, `tests/test_demo0_*.py`) as a stated success criterion in the dispatch prompt.
- Every refusal added in a shared builder needs the question: "can this raise before an earlier kill's assertion?" Rebuild-under-mutant tests (`test_demo1a_reconciliation_mutation_kills.py`) must be in the post-change set.
- The fix must restore both properties with named controls (mutant killed by its named killer, and the new refusal fires on a genuinely bad input), never delete or loosen the killer.
- Call out the budget: one qualifying full run per phase at most; pre-register the expected pass/fail so the run is not spent on a structurally red configuration.

**Warning signs:** "Targeted tests pass" as the only verification. A dispatch prompt that lists a verify command and no sibling set.

**Phase:** P-ACQ, P-EVAL, P-GATE.

---

### Pitfall 11: `.gitignore` and other pinned paths edited "just for hygiene"

**What goes wrong:** `.gitignore` is a pinned population path (blob `131669fb`). `test_no_tracked_population_path_has_moved_since_the_measurement_commit` fails on any edit, only in the full suite. Reverted twice already (8df89da751 for a `.scratch/` rule; 37ff956ca3 after a 1.5 h rerun). A new milestone with new fixtures, evidence directories and package outputs makes the temptation to add an ignore rule high. `generated/` is already wholesale ignored; `evidence/` is ignored; `.pytest-temp/` is ignored but `.pytest-temp-*` is not.

**Prevention:**
- Forbid `.gitignore` edits in every executor and fixer prompt. Local-only ignores go to `.git/info/exclude`.
- Named check before any governed full suite: `git rev-parse HEAD:.gitignore` equals `131669fb...` (print the full blob id from the pin; I only have the abbreviated form). Add the command to the phase's closing checklist.
- Put new fixtures under `tests/` or `docs/`, not under an ignored or generated path. Put any local scratch outside the repository; executors write path-holding files to the scratchpad, not the repo root (a stray `.gsd_scratch_dir_*.txt` evaded a tracked-only baseline and sits on the credential sweep surface).
- After every executor, compare the full `git status --porcelain` line count (untracked included) against the pre-dispatch baseline, not `--untracked-files=no`.

**Warning signs:** `.gitignore` in any `git diff --name-only`. A porcelain count that grows by one.

**Phase:** All phases; verify at each phase close.

---

### Pitfall 12: The closing gate becoming agent-ruled, or the run request being mistaken for an authorization

**What goes wrong:** P-GATE ends at a blocking gate with a prepared request for a new one-run authorization. CLAUDE.md § Scope still forbids any live run and the v4.1 authorization is consumed and expired; the v4.1 audit file now exists as a close marker that `demo1b_run.py` treats as refusing every further run start. Hazards:
- The gate packet or a status line reads as if an authorization exists ("authorized", "ready to run"). Any run needs its own CLAUDE.md Scope amendment by the developer.
- An agent records, infers or auto-approves the ruling (Phase 1 precedent), including through `workflow.auto_advance`. A `checkpoint:human-verify` is never auto-approvable.
- A relayed ruling is later flagged as fabricated and an agent re-rules or discards it; or the converse, an unnamed item filed under a ruling that did not name it.
- The packet leads with mechanical success rather than the measured outcome (the same trap as v4.1 Pitfall 6). Here the honest headline is the derived support matrix: fixture-evaluable N of 21, live-supported probably 0, applicability UNRESOLVED.
- The request names a target, a SHA or a credential before the developer has ruled them. RiskMVP's tuple was ruled for v4.1 only.
- The prepared command accidentally runnable by an agent, or the preparation touches the live-run entry point.

**Prevention:**
- The packet's headline fields (matrix counts by state, applicability state, W1 status) are populated by function call from generated artifacts, as unformatted required fields, with a schema constraint and a test that omission fails.
- `test_gate_packet_never_asserts_a_ruling_the_developer_did_not_make` and a test that the gate record's unruled state reads "not performed". Bind any committed ruling record to the ruling commit and to the checkpoint blob at that commit (the Phase 32 CR-01 lesson: schema-only validation accepted a fabricated ACCEPTED record). Create the binding test in the same commit as any record, and cover the other routes: other file names, subdirectories, undecodable files, non-lowercase suffix.
- A ruling covers only what its question named. Ask again for the rest; check each item against the verbatim question.
- The authorization request text states "no run is authorized by this record" and a test greps for authorizing verbs in the request file, alongside a negative control.
- Do not touch `demo1b_run.py` or its close marker handling. Add a check: `git diff --quiet <baseline> HEAD -- src/hayes_verify/demo1b_run.py` exits 0.
- Read § Task 2 — Checkpoint Status in `02-06-SUMMARY.md` before touching anything near the Phase 02 ruling. Do not re-rule or "re-verify" it.

**Warning signs:** A checkpoint task with an `auto` mode. A ruling record with no verbatim quote. "Approved" in a commit message authored by an agent. A schema that validates a ruling shape without binding it.

**Phase:** P-GATE (primary), and P-W1 (the W1 request is not a ruling either).

---

### Pitfall 13: Governance tests hardened too lightly (fail-open guards), and review rounds not budgeted

**What goes wrong:** Phase 27 took four review rounds (5/1/1/0 Criticals); Phase 32 took four (1/1/1/0). Each Critical was in the previous round's fix. The recurring defect shapes are structural AST/text guards defeated by ordinary code: aliasing (`from x import y as z`), dotted imports, `importlib`, `getattr` with folded constants, early `return` before the guard, `logging`/`sys.stdout`/`warnings` as unmodelled output routes, `json.load` missing from a loader allowlist, sweeps that `except ValueError: continue`, substring or "any 40-hex" binding to ledgers, counts trusted from a summary line. v5.0 will add similar guards (no network import in acquisition code, no EMS-value writes, vocabulary pins).

**Prevention:**
- Budget at least two confirmation review rounds for P-ACQ and P-EVAL governance tests. Always run a confirmation review after each gap round.
- Brief planners up front: exact whole-token matching plus shape checks; ancestry/digest binding to the certifying tree; count-versus-list consistency; a negative control for each guard leg.
- A guard that skips unparseable input must instead report it as a problem when the file name or bytes suggest it is in scope.
- Fixes are additive (new helpers beside old). No existing assertion is relaxed; a forced change goes to the developer.
- Brief fixers with the invariant, not the example. Reproduce each finding's scope yourself with a full-tree walk before sizing it (five, seven and nine were all claimed for one defect).
- The plan-checker samples threat rows. After any PASS, run a script over every `mitigate` row, parse the last `<threat_model>` block (a first-match audit printed "rows 0, PROBLEMS 0"), exclude the threat block when collecting the names a plan creates, assert the row count, and check wave ordering for cross-plan references.

**Warning signs:** A guard test whose negative control was never run. Review finding counts that fall by exactly one per round. A threat row naming "grep gate" or "AST gate" with no test of that name.

**Phase:** P-ACQ, P-EVAL, P-GATE.

---

### Pitfall 14: Executor behaviours already seen

| Behaviour | Seen in | Prevention for dispatch prompts |
|---|---|---|
| Module and tests written together; "RED" recorded by moving the module away (ImportError) | Phase 30 (30-03, 30-04) | Make a per-check disarm/restore a HARD ACCEPTANCE CONDITION naming the checks; state module-absent ImportError is not acceptable; run a mutation pass at review for plans accepted without it |
| Reaches for `git checkout --`, `reset`, `stash`, `restore` to undo a mistake | 19-10 | Name the undo path: "revert by hand with Edit, confirm `git diff --quiet -- <file>` exits 0". The guard hook denies these, but only as a second layer |
| Foreground pytest over 600 s killed by the stream watchdog with uncommitted WIP; or ends its turn mid-run with 0 commits | 19-01, 19-04 | Background every pytest over a minute with output to a file and poll to completion; check commits and processes before accepting "completed"; resume via SendMessage |
| Scratch files at repo root, escaping a tracked-only baseline | 19-11 | Scratch lives in the scratchpad directory; compare full porcelain count |
| `git add`, gate and `git commit` joined with `;` | 20-05 | Join with `&&`, or read the gate output first |
| Piped pytest (`| tail`) exit code taken as pytest's | recorded | Never judge pass/fail from a piped command; read the summary line |
| Bare `python` from the GSD workflow's default build/test sniff | Phase 2 onward | Substitute `./.venv/Scripts/python.exe`; the guard denies bare `python`/`pytest` |
| Quoted heredoc scripts failing to parse; heredoc text containing a banned token denied | v3.0 close | Write scripts with the Write tool, then run the file; venv Python 3.12 `read_text` has no `newline=` |
| Silently changes an existing assertion, or edits `pyproject.toml`/`.gitignore`, to get green | 27, 31 | Audit with numstat/diff for removed assertion lines; zero removed lines; forbid by name |
| Fixer widens a pinned set or sanctions an import | Phase 28/32 | Dispatch prompt: any trip is escalated, not routed around |
| Verifier rewrites a report and drops prior disclosures, even when named in the prompt | Ph 18, 19 | Keyword-count diff against `git show HEAD:` before committing |
| State/roadmap tracking helpers rewrite progress and line endings (`state.*`, `roadmap.update-plan-progress`, `phase.complete`, `requirements.mark-complete`) | many | Forbid the helpers plan-wide, or diff against `git show HEAD:` after each; hand-tick REQUIREMENTS with a derivation. `phase.complete` miscounts phase directories |
| `gsd-sdk commit` with empty `--files` stages all of `.planning/` | Ph 16 | Always pass explicit paths; audit `git show --name-status` |
| Code-review workflow's git-diff fallback returns the 1.1 MB wrong file list | Phase 2 | Pass `--files` or enumerate the phase surface from known commits; redirect a re-review to a new path with a distinct ID prefix (it overwrites a cited REVIEW.md) |
| Bash `cd` persisting across calls gave a false "files do not exist" | Phase 2 | Absolute paths in every check |

**Phase:** every phase; the prompt template is owned by whoever dispatches (put it in a reusable file under `.planning/` once, in P-MAINT, so later phases cannot omit a line).

---

## Moderate Pitfalls

### Pitfall 15: Four evidence classes treated as one shape

**What goes wrong:** Service, organizational, application and EMS evidence have different provenance and different trust. EMS evidence is the most dangerous to blur: it is the authority side, and Hayes reading an EMS repository file is a different act from Hayes assessing a target. A single generic acquirer with a class tag invites cross-class substitution (an application record satisfying an organizational control). The profile already declares `evidence_source_classes` and `demo1a_contracts.py` refuses an evidence record whose class is not declared in the embedded profile.
**Prevention:** One acquisition function per class on the existing reusable seams, each returning records tagged with its own class, and a test that a record of class A offered to a control declaring class B is refused (`test_a_record_of_the_wrong_class_is_refused_for_every_control`). Keep the seams zero-argument injected (the proven discipline from `demo1a_repository_evidence_provider`) so no seam accepts a path or credential parameter. Add each new module to the import-purity allowlist deliberately and assert it with the existing `assert_pure` style, naming the test.
**Phase:** P-ACQ.

### Pitfall 16: Acquisition failure indistinguishable from absence of evidence

**What goes wrong:** Even on fixtures, a malformed, truncated or unreadable record must not read as `EVIDENCE_MISSING`. The v4.1 PITFALLS (Pitfall 4) specified `ACQUISITION_INCOMPLETE`; the new classes need the same distinction without any network. Fixtures can model it (a truncated JSON, a missing page marker).
**Prevention:** An acquisition result carries a state separate from the evidence verdict, with a reason code. Test `test_an_unreadable_record_yields_acquisition_incomplete_not_evidence_missing` for each class. Evaluators receive an incomplete acquisition and must return UNSUPPORTED or HUMAN_REVIEW, never a positive state (Pitfall 6).
**Phase:** P-ACQ, enforced again in P-EVAL.

### Pitfall 17: Sealed-package replay contract drifting (volatile pointers, goldens)

**What goes wrong:** ENTRY-02 replay compares modulo three pre-registered volatile pointers (D3). v4.0 W2 already found `_golden_reproduces` is looser than PACKAGE-03's pinned rule. New per-control results add fields to the package; any new time-varying or order-varying field (a set serialised in iteration order, a wall-clock stamp, a dict built from `os.listdir`) breaks byte-identical replay or, if the comparison is loosened, hides drift. Goldens are amended entry-point output (W3), so regenerating them with the new code launders a regression.
**Prevention:** Additive schema changes only; any new field is deterministic and derived from fixture content. Test `test_replaying_new_evaluator_output_twice_is_byte_identical` per class. Do not extend the volatile-pointer set without a measured justification and a ruling. Do not regenerate the committed v4.1 replay record or package; new goldens go in new files and are hand-checked against predictions (Pitfall 3).
**Phase:** P-EVAL.

### Pitfall 18: Synthetic fixtures carrying credential-shaped or private-content strings

**What goes wrong:** Realistic service/application fixtures include tokens, keys, internal hostnames and emails. The credential sweep fails on tracked or untracked-not-ignored files, and Phase 32's private-content sweep uses a 32-character window. A fixture with a real-looking AWS key pattern, or a copy of real data from a prior run, fails the sweep or leaks.
**Prevention:** Fixtures use obviously synthetic values that are not matched by the sweep's six patterns, generated rather than copied from `evidence/demo1a_runs/` (never read the sealed live package into a fixture; the live data was local and non-promoted). Test the fixtures with the sweep before committing. Do not exclude a fixture directory from the sweep.
**Phase:** P-ACQ.

### Pitfall 19: Interpreter binding and sibling-worktree shadowing

**What goes wrong:** A sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter, so bare `python` analyses and tests the wrong repository (T-1-28, measured). Any helper script written for measuring counts (Pitfall 4) or digests (Pitfall 8) that runs under bare `python` produces plausible but wrong numbers.
**Prevention:** Every measurement script runs as `./.venv/Scripts/python.exe`, and scripts print `hayes_verify.__file__` first, asserted to be inside this repository. The guard denies bare `python`, but only on the command text.
**Phase:** All.

### Pitfall 20: Protected-worktree contamination

**What goes wrong:** The tree has about 250 unrelated modified and untracked Wave 2D paths. `git clean`, `reset`, `stash`, `checkout --`, `ruff check --fix` and repo-wide ruff are all forbidden (T-1-11). A new untracked v5.0 fixture or scratch directory is indistinguishable from them to a tracked-only check.
**Prevention:** Lint only the files the task edits. Commit with `gsd-sdk commit` and explicit `--files`, then audit `git show --name-status`. Record the full porcelain count before each dispatch. Keep the Wave 2D paths untouched; a v5.0 diff must not include any of them: `git diff --name-only <baseline> HEAD` intersected with the baseline's modified set is empty (named command).
**Phase:** All.

---

## Minor Pitfalls

- **UTC date drift** in generated records and STATE.md; check dates against the system clock, not a typed value.
- **Verification digest stales** after REQUIREMENTS ticks (see Pitfall 8); schedule ticks before the final verifier run.
- **`phase.complete` and `milestone.complete`** are unreliable (skipped ROADMAP write, false `milestone_complete`, `percent: 108`). Milestone close here is by hand (the v2.1, v3.0, v4.0, v4.1 precedent); check STATE.md and ROADMAP.md after any helper call.
- **`phases.clear`** in new-milestone would delete the decision record (15 phase directories, 143 SUMMARY files); skip it.
- **Gap analysis is milestone-wide**: other phases' REQ ids read "Not covered"; read only the phase's own prefix.
- **plan-phase UI gate false positive**: "reviewer" contains "view"; treat as `--skip-ui`.
- **Plan tasks hardcode RESEARCH.md line numbers** (24-02 Task 3 pins 10 lines); keep planning-document edits line-neutral.
- **VALIDATION.md left in `draft`** (4 phases in v4.1): close nyquist validation per phase rather than at the milestone end.
- **Decision-coverage gate** misses phase-prefixed ids (D2-NN); only the plan-checker verifies them.
- **origin/main divergence**: "doesn't exist" claims must be checked across all refs. v4.0 Q7 rules read-only reconciliation, never merge. Do not import `onboarding_*` or `evaluator_registry` modules from `origin/main` as if tracked here.

## Phase-Specific Warnings

| Phase topic | Likely pitfall | Mitigation (executable where possible) |
|-------------|----------------|-----------------------------------------|
| P-MAINT suite runtime | 1, 2, 11, 19 | Partition manifest with a coverage/sum test; pre-registered counts and per-shard times; `ps -W` process check between shards; `git diff --quiet -- src schemas contracts` |
| P-DESIGN evidence design | 3, 4, 5, 7, 8 | Real-value measurement script; "Hayes proposal" const label; two defined support terms; baseline digest manifest |
| P-ACQ acquisition (4 classes) | 3, 9, 10, 15, 16, 18 | Per-class seam, wrong-class refusal test, `ACQUISITION_INCOMPLETE` distinct state, sweeps run after every module, no network import |
| P-EVAL evaluators | 4, 5, 6, 7, 10, 13, 17 | Degraded-input table test; allowlisted outcome vocabulary with negative control; derived support matrix summing to 21; applicability stays UNRESOLVED; full sibling set run |
| P-W1 EMS request | 7, 12 | Generated from the measured chain, register format, "not transmitted" unless the developer records otherwise, no success criterion depends on EMS |
| P-GATE closing gate | 4, 12, 13 | Packet headline fields populated by function; gate record bound to the ruling commit; no authorizing verbs; `demo1b_run.py` unchanged |
| Every phase | 14, 19, 20 | Reusable executor dispatch template; interpreter-binding print; porcelain-count comparison |

## Research flags for the roadmap

- **P-MAINT needs a measurement first.** I did not run the suite. Per-file durations, and which files own the long tests (DEMO-0 summary build is about 180 s per call), are unknown to me for the 4974-test tree. Plan a measured-timing step before choosing the partition. (LOW confidence on any partition I could suggest.)
- **P-ACQ: the real shapes of service and organizational evidence are unknown** (no live exemplar; v4.1 left those classes without a seam). Expect the evidence design to conclude "UNSUPPORTED, shape unknown" for some controls. That is a valid and honest result; do not pad it.
- **P-EVAL depends on a decision I cannot make:** whether evaluators may be exercised on fixtures with applicability injected by a test-only seam, given W1 position 4. This needs an explicit developer ruling or a documented design decision before planning, because it determines whether "machine-evaluable end to end" can be shown at all without the entry point reaching evaluators (v4.0 W1: evaluators were never exercised on real inputs through the entry point).
- **Profile change need.** If any control cannot be made evaluable without widening `human_review_triggers`, evidence classes or the target contract, that is a developer ruling, not a plan task (Pitfall 8).

## Sources

- `C:\temp\standars\hayes-verify\CLAUDE.md` (threat-model rule; environment invariants; Scope; critical anti-patterns; v4.1 amendment)
- `.planning/v5.0-MILESTONE-START-RULINGS.md` (Q1-Q9 verbatim)
- `.planning/PROJECT.md` (v5.0 goal and target features; DEMO-0 scope limitation; origin/main figures)
- `.planning/v4.0-MILESTONE-AUDIT.md` (W1-W5), `.planning/v4.1-MILESTONE-AUDIT.md` (suite 1:54:03, 9 known failures, tech debt)
- `.planning/phases/32-demo-1-acceptance-certification/32-REVIEW.md`, `-2`, `-3`, `-4`, `32-SECURITY.md` (CR-01 and the fail-open sweeps: skip routes, alias and importlib bypasses, leak routes, unbound record sweep; 84 threats, 13 PARTIAL)
- `.planning/research/v4.1/PITFALLS.md` (Pitfalls 4, 6, 9 carried forward)
- `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`, `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`, `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md` (read for the facts above)
- Auto-memory notes (all under `C:\Users\OMack\.claude\projects\C--temp-standars-hayes-verify\memory\`): synthetic-fixture-shaped-to-fit-hides-real-value-failures, in-repo-basetemp-leftovers-break-whole-repo-walkers, in-repo-basetemp-trips-credential-sweep, pytest-fixed-basetemp-collides-across-sessions, gitignore-is-a-pinned-population-path, phase-15-discovery-token-collision, subset-verification-hides-mutation-kill-regressions, executors-substitute-import-error-for-red, executors-reach-for-forbidden-git-undo, executor-watchdog-kills-foreground-long-pytest, executor-scratch-files-escape-tracked-only-baseline, verification-digest-stales-on-shared-files, verifier-probes-values-not-missing-fields, governance-test-hardening-needs-review-rounds, ruff-clean-is-not-the-lint-contract, plan-checker-samples-threat-rows, threat-audit-must-exclude-the-threat-block, generated-dir-artifacts-cannot-classify-candidate, pre-register-ground-truth-before-dispatch, reverification-drops-prior-disclosures, reconciliation-final-state-vs-technical-state, guard-hook-enforces-claude-md-rules, full-suite-runtime-varies-8-to-30-min, origin-main-diverged-onboarding-mvp. Index entries read but not opened (cited only by their one-line descriptions): the state.*/roadmap.*/phase.complete helper notes, milestone-close-by-hand, the Phase 02 checkpoint ruling notes.

---
*Pitfalls research for: adding four-class acquisition and 21-control evaluators to hayes-verify (v5.0 DEMO-2+3)*
*Researched: 2026-10-03*
