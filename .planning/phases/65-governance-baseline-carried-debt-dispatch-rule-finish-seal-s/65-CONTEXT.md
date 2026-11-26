# Phase 65: Governance, Baseline & Carried Debt -- Dispatch Rule, FINISH_SEAL Stop, CR641-W1/W2 - Context

**Gathered:** 2026-11-26
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 65 is the first phase of v6.6, "EMS 2.0.3 Live Demo Readiness". It delivers four things, in this order:

1. **DGOV-01.** `.planning/v6.6-DISPATCH-RULE.md` records the v6.6 seam, and a committed check holds every v6.6
   plan to it.
2. **DREG-01 baseline.** The full governed six-shard suite runs once and its record is committed before the
   first v6.6 source edit. The end-of-milestone run belongs to Phase 69.
3. **DDEBT-01.** FINISH_SEAL refuses an applicability set that does not bind to the 2.0.3 triple.
4. **DDEBT-02 and DDEBT-03.** CR641-W1 is closed with an exact-type binding predicate, and CR641-W2 is closed with
   a load-bearing leg specific to the 64.1 clause.

Phase 65 fixes none of the 15 reds (Phase 66) and does no re-pin (Phase 67). It adds no fetch command (Phase 68) and
does nothing live. CLAUDE.md § Scope governs unamended.

</domain>

<decisions>
## Implementation Decisions

Every decision below is the developer's selection, made in this session's discuss-phase through the main session's
own `AskUserQuestion`. Each option marked "(Recommended)" was the orchestrator's recommendation. The verbatim
options are in `65-DISCUSSION-LOG.md`. No free-text notes were given.

### FINISH_SEAL stop (DDEBT-01)
- **D65-01:** A miscited applicability set at FINISH_SEAL is **refused with the existing
  `terminal.SVC_APPLICABILITY_NOT_BOUND` envelope (exit 34 through `main`'s mapping at
  `run_service_entry.py:~1854`). Nothing is written, and the consumed run is left unfinished**, so a later
  invocation with the bound set can finish it. No new refusal code is added. FINISH_SEAL does not re-seal, because
  its terminal record is already durable. That is the difference from VERIFY (seals FAILED) and RESUME (seals
  BLOCKED). [Selected: "Refuse, exit 34 NOT_BOUND (Recommended)"]
- **D65-02:** The stop covers **both FINISH_SEAL arms**: `_finishable` and `_finishable_beside_stray_package`
  (R44-106/R44-110). It is checked once, before either arm is evaluated (`run_service_entry.py:1433` branch).
  The named test exercises each arm, and an in-memory load-bearing leg shows the clause matters. Per DDEBT-01, no
  existing refusal code or outcome changes beyond what the test names. [Selected: "Both arms (Recommended)"]

### CR641-W1 (DDEBT-02)
- **D65-03:** Close the bypass with the **exact-type predicate**, the fix given in 64.1-REVIEW.md: `type(...) is dict` /
  `type(...) is list`, and the citation read through `dict.get(record, ...)` in `_applicability_bound`
  (`run_service_entry.py:569`, the review's `:579-592`), matching `_pinned_records_bound`. run() gets no
  canonicalising transform. Because the same predicate also gates the fresh path (`_INPUT_CHECKS`,
  `_pre_run_applicability_refusal`) and replay, the plan must **name every changed outcome** for a subclass input
  on those paths. The agreement test against the launcher's `_citations_bound`
  (`tests/test_run_service_entry_sources.py:390-407`) must still pass, or any change to it is named and put to the
  developer. A named test drives a dict subclass with an overridden `.get` through `run()` and asserts the binding
  check refuses it. [Selected: "Exact-type predicate (Recommended)"]
- **D65-04:** **CR641-I1..I4 are not folded in.** They stay carried debt (R641-E2). Phase 65 does only what
  DDEBT-02 and DDEBT-03 name. [Selected: "None (Recommended)"]

### CR641-W2 (DDEBT-03)
- (Fixed by the requirement and the review; nothing was asked.) In
  `tests/test_run_service_applicability_pin.py:399-408`, the disarmed leg swaps in a counting stand-in that
  returns True. It asserts that the stand-in was called exactly once with `(records, manifest, fixture_directory)`,
  that `rebuilt == [1]`, and that `state["package"] == PACKAGE_GOLDEN_PATH.read_bytes()`. The disarm must reach
  only the `_verified_rebuild` clause, not every `_applicability_bound` call site module-wide. Disarming is
  in-memory (`pytest.MonkeyPatch()` undone in `finally`), never on disk (see the memory
  "classifier-denies-on-disk-disarm-legs").

### Dispatch rule and check (DGOV-01)
- **D65-05:** The check is **one milestone-level script, `.planning/v6.6-DISPATCH-CHECK.py`**, and it carries its
  own self-test with negative controls that show it refuses an out-of-seam path. The plan-checker and executor run
  it over every v6.6 plan. It is not under `tests/`, so it is not a source edit, it can commit before the
  baseline, and it does not touch `tests/suite_shards.json`. Each v6.6 plan carries a permitted-paths section,
  which the check parses. [Selected: "One .planning script (Recommended)"]
- **D65-06:** "Existing file" is judged **against a pinned v6.6 base commit, never HEAD**. The question named the
  v6.6 opening commit `fdd84a4be9`, the analogue of v6.5's `f46c390cc9`. The check reads only plan text and
  `git ls-tree` at that base, so later commits cannot turn it red. That is the failure mode of the 62/63
  checks, which fail at HEAD. The planner confirms the base by
  `git diff --name-only fdd84a4be9 HEAD -- . ':!.planning'` printing nothing, and states the derivation. If
  that fails, the planner asks the developer; it does not choose another base. [Selected: "Against a pinned v6.6
  base (Recommended)"]
- **D65-07:** **Seams are appended per phase by ruling.** Phase 65 writes the seam for what is known now: Phase 65's
  own files, and the fixed never-edited set (`demo1a_*`/`demo1b_*`, the DEMO-1A/1B chain, `.gitignore`, the
  v4.1 consumption record and audit marker, and the first 8091 bytes of CLAUDE.md). Phases 66-69 each append
  their own seam section to `.planning/v6.6-DISPATCH-RULE.md`, ruled verbatim by the developer, before their
  first plan. The rule file is append-only. No broad class pre-allowance is granted. [Selected: "Append per phase
  by ruling (Recommended)"]

### Baseline (DREG-01, the baseline half)
- **D65-08:** **The order is rule → pre-register → baseline → debt**, and `git log` must show it:
  1. Commit the dispatch rule and the check.
  2. Commit the expected red set alone, before shard 1: F641's 15 reds, node-level (shard 2 ×2, shard 3 ×7,
     shard 5 ×3, shard 6 ×3, per `64.1-WREG-RESULT.md`).
  3. Run the full six-shard suite in the background, through `run_in_background` and never in the foreground or
     inside an executor. Read Kernel-Power 506/507 for each shard. Commit the node-level record, which follows the
     format of `64.1-WREG-BASELINE-F.txt`, and its classification.
  4. Only then commit the DDEBT-01..03 RED tests and fixes. The RED tests are source edits and come after the
     baseline.
  [Selected: "Rule → pre-register → baseline → debt (Recommended)"]
- **D65-09:** **Divergence is recorded, ruled per test, and its fixes are deferred.** Every difference between the
  baseline and the pre-registered set (a new red, or one of the 15 now passing) is classified, with a
  Kernel-Power or live `../ems` HEAD cause named where one applies (see the memory
  "demo0-provenance-reads-live-ems-head"). It goes to the developer at a blocking checkpoint, one test at a time,
  only to decide whether it joins Phase 66's diagnosis list. Phase 65 fixes no red. [Selected: "Record, rule per
  test, defer fixes (Recommended)"]

### Claude's Discretion
- How the plans are split, as long as the D65-08 order holds and the baseline plan is run by the orchestrator.
- Whether the FINISH_SEAL test is driven through `run()` in process. Via `main`, `_PINNED_CHECKS` refuses a
  miscited pinned file first with exit 34, so the in-process route is the reachable one. Record that note.
- Reusing `64.1-WREG-CLASSIFY.py.txt` as the classifier, or adapting it, provided the classifier is committed
  before shard 1.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Milestone rulings and requirements
- `.planning/v6.6-MILESTONE-START-RULINGS.md`: Q1-Q12. Q4 puts debt first, Q5 fixes the fetch shape and leaves
  LIVE-04 alone, Q7 orders the full re-pin, and Q8 sets a baseline plus one end run.
- `.planning/REQUIREMENTS.md` § DGOV-01, § DDEBT-01..03, § DREG-01: the requirement text, including "never repaired
  silently".
- `.planning/ROADMAP.md` § Phase 65: the goal and the five success criteria.
- `CLAUDE.md`: the threat-model rule (every `mitigate` row names its check), the environment invariants (the
  `./.venv/Scripts/python.exe` interpreter, the protected worktree) and § Scope.

### Carried-debt sources
- `.planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding/64.1-REVIEW.md`: CR641-W1 (with the fix
  code), CR641-W2 (with the missing assertions), and I1-I4 (not folded, D65-04).
- `.planning/v6.5-AUDIT-R2-RULINGS.md` § R2-3: FINISH_SEAL carried as debt, outside A1.
- `.planning/milestones/v6.5-ROADMAP.md:262-272`: the wording of the Known-Gaps carry.

### Prior dispatch-rule and baseline patterns
- `.planning/v6.5-DISPATCH-RULE.md`: structure to follow (verbatim rulings, seam per requirement, base derivation).
- `.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-DISPATCH-CHECK-R2.py.txt`
  and `.planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding/64.1-DISPATCH-CHECK.py.txt`: prior
  check scripts. D65-06 replaces their HEAD-relative judgement with a base-relative one.
- `.planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding/64.1-WREG-BASELINE-F.txt`,
  `64.1-WREG-EXPECTED.txt`, `64.1-WREG-CLASSIFY.py.txt`, `64.1-WREG-RESULT.md`, `64.1-RUN-RECORD.md`: the node-level
  baseline, the pre-registration, the classifier and the result format. The 15 F641 reds come from here.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `terminal.SVC_APPLICABILITY_NOT_BOUND`, already mapped to `EXIT_APPLICABILITY_FILE_REFUSED` (34) in `main`'s
  exit mapping (`run_service_entry.py:~1853-1858`). D65-01 reuses it.
- `_pinned_records_bound` (`run_service_entry.py:~862-874`): the exact-type pattern D65-03 copies.
- `_applicability_bound` (`run_service_entry.py:569`), the predicate. It is reached by name through `globals()` at
  call time, which is how in-memory disarm legs swap it.

### Established Patterns
- FINISH_SEAL branch (`run_service_entry.py:1433-1470`): it builds the final event, then checks `_finishable` or
  `_finishable_beside_stray_package`, and otherwise returns `not_intact` (STORE_LOG_NOT_INTACT, exit 33). The new
  stop sits before that arm check (D65-02).
- `_verify_inputs_refusal` (`:1146`) is the precedent for "refuse and leave the consumed run unsealed".
- Helpers are looked up through `globals()[...]` so that tests can monkeypatch them in memory. Load-bearing legs use
  `pytest.MonkeyPatch()` undone in `finally`.

### Integration Points
- `tests/test_run_service_applicability_pin.py`: STOPTEST and the load-bearing leg at `:399-408` (DDEBT-03). It is
  the natural home for the DDEBT-01 and DDEBT-02 named tests.
- `tests/test_run_service_entry_sources.py:390-407`: the predicate-shape agreement test with the launcher's
  `_citations_bound`. Re-check it after D65-03.
- The crash-matrix module lists pin the `run_service_*` names, so Phase 65 must not add a `run_service_*` module
  (see the memory "crash-matrix-pins-run-service-module-names").

</code_context>

<specifics>
## Specific Ideas

- The baseline is long. Since Phase 40 the full suite has taken about 5.5 h as 6 serial shards. Run it only through
  `run_in_background`, check for a second venv python process first, and use no in-repo `--basetemp`.
- Pre-registration is committed alone, before shard 1, so that the expected set is evidence and not derived after the
  fact.

</specifics>

<deferred>
## Deferred Ideas

- CR641-I1..I4 (more STOPTEST plants, the `_verified_rebuild` and `_existing_run` docstrings, the I4 note) stay
  carried debt (D65-04).
- Fixing any baseline red, or any divergence, is Phase 66 (DRED-01), by per-test ruling (D65-09).
- The seams for Phases 66-69 are appended by ruling at each phase (D65-07).

</deferred>

---

*Phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s*
*Context gathered: 2026-11-26*
