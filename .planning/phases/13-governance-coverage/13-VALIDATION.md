---
phase: 13
slug: governance-coverage
status: draft
nyquist_compliant: false
wave_0_complete: true
created: 2026-09-07
---

# Phase 13 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `13-RESEARCH.md` § Validation Architecture. Every command below is written for
> `./.venv/Scripts/python.exe` per CLAUDE.md's interpreter-binding invariant (T-1-28) — a bare
> `python` here analyses the sibling worktree, not this repository.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (version pinned by `pyproject.toml`; unchanged since Phase 12) |
| **Config file** | `pyproject.toml` — `[tool.pytest.ini_options]`, `addopts` includes `--basetemp=.pytest-temp` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -x <file>` (single file, scoped) |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | Single file: ~1–20s. `--collect-only` per selector: ~0.2–1.3s (measured). **Full suite: 425s at last measure (commit `ca043e7122`), but has ranged 8.5–30 min in this same tree on the same day — budget pessimistically.** |

**Concurrency hazard (binding):** `--basetemp=.pytest-temp` is a *fixed* path. Two pytest processes
in this tree share it and delete each other's live `tmp_path`. Never run two pytest invocations
concurrently, and never nest one inside another. This is why D13-08 declines an in-suite gate over
the `-k` counts, and why Phase 13's waves are sequential rather than parallel.

---

## Sampling Rate

- **After every task commit:** the narrowest relevant scoped run for the file that task touched —
  a single test file, or a single `--collect-only` selector. Never the full suite mid-phase.
- **After every plan wave:** the new or modified test file(s) for that wave only, e.g.
  `./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_phase_seven_security.py`
- **Before `/gsd:verify-work`:** full suite green, run **exactly once**, as part of GOV-04's
  last-wave re-measurement. Do not run the full suite twice for two different purposes in one phase.
- **Max feedback latency:** ~20s for the scoped per-task runs; the single full-suite run is the
  phase's one long pole.

---

## Per-Task Verification Map

Task IDs are assigned by the planner. Rows below are the requirement-level contract each plan's
tasks must satisfy; the planner fills `Task ID` / `Plan` / `Wave` when plans are written.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 13-01 Task 1 | 13-01 | 1 | GOV-01 | T-13-02 | `07-SECURITY.md` exists and enumerates Phase 7's 53 distinct `T-7-NN` IDs across 91 row occurrences, stating `T-7-23` absent rather than passing over it | written-record | code inspection: `ls .planning/phases/07-stream-evidence-readers/07-SECURITY.md` | N/A — a document | ✅ green |
| 13-02 Task 1 | 13-02 | 2 | GOV-01 | T-13-08 | Every `test_*` citation in `07-SECURITY.md`'s mitigation cells resolves to a collected test; command-citations and `accept` rows are enumerated and named as not machine-resolvable; anything in none of the three kinds fails closed as a Finding | integration / AST fixture | `./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_phase_seven_security.py` | ❌ W0 — new file | ✅ green |
| 13-02 Task 1 | 13-02 | 2 | GOV-01 | T-13-08 | The resolver cannot pass vacuously — a synthetic unresolvable citation makes it fail | non-vacuity control | same file, dedicated control test | ❌ W0 | ✅ green |
| 13-04 Task 2 | 13-04 | 4 | GOV-02 | T-13-19 | `09-05-PLAN.md` Task 2 and `09-07-PLAN.md` Task 1 state the counts a live `--collect-only` actually produces; diff shows only the count changed, never the test names T-9-p cites | fixture (one-shot) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q --collect-only -k "disjoint or another_streams_authority"` and the `09-07` four-needle analogue | ✅ target files exist | ✅ green |
| 13-04 Task 1 | 13-04 | 4 | GOV-02 | T-13-23 | All 26 `collects exactly N` criteria across 13 files are measured once and every wrong one corrected | **written record only — explicitly NO gate** (D13-08) | the dated sweep table; each row names its own `--collect-only` command | N/A by design | ✅ green |
| 13-06 Task 1 | 13-06 | 6 | GOV-03 | T-13-39 | Each `requirements-completed` value rests on a cited passage — the file's own body (D13-10), or that phase's `*-VERIFICATION.md` Requirements Coverage row (D13-17) | **written record only — no gate** (an editorial judgement over prose, not a machine-checkable predicate) | `13-COVERAGE-RECORD.md`'s per-file citation table | N/A by design | ✅ green |
| 13-06 Task 2 | 13-06 | 6 | GOV-03 | T-13-34 | All 14 v2.0 REQ-IDs — **derived** from `v2.0-REQUIREMENTS.md`, never hand-listed — appear across the 24 SUMMARYs' `requirements-completed` fields, none orphaned (SC3's load-bearing half, preserved by D13-17) | fixture (one-shot script, not a standing gate — the 24-file population is closed and will not grow) | a script re-deriving the 14 IDs and asserting each appears in ≥1 of the 24 files | ❌ W0 — short script | ✅ green |
| 13-06 Task 1 | 13-06 | 6 | GOV-03 | T-13-33 | The seven files where frontmatter now contradicts the body's "contributes to" disclaimer are disclosed **per file**, quoting the disclaimer and naming the overriding `07-VERIFICATION.md` row (D13-17's mandatory consequence) | written record | `13-COVERAGE-RECORD.md` per-file rows | N/A by design | ✅ green |
| 13-08 Task 1 | 13-08 | 8 | GOV-04 | T-13-42 | Every §1 row of `13-CERTIFICATION-RECOMMENDATION.md` names the re-runnable command its figure was measured with | fixture (copy-and-scope sibling of `test_every_section_one_row_names_the_bound_command_it_was_measured_with`) | `./.venv/Scripts/python.exe -m pytest -q -x tests/test_governance_coverage_certification_recommendation.py` | ❌ W0 — new file | ✅ green |
| 13-08 Task 1 | 13-08 | 8 | GOV-04 | T-13-41 | The document carries the `RECOMMENDATION ONLY` marker and records no ruling | fixture (copy-and-scope marker gate) | same new file | ❌ W0 | ✅ green |
| 13-09 Task 2 | 13-09 | 9 | GOV-04 | T-13-55 | The Phase 13 ruling record classifies as exactly one of `RULED` / `NOT PERFORMED` / `PARTIAL` / `DEFECT`; a fabricated or malformed record is detectable | fixture (copy-and-scope four-state classifier + its state controls) | same new file | ❌ W0 | ✅ green |
| 13-07 Task 2 (manual only — no fixture shipped; see 13-08 Task 1) | 13-07 | 7 | GOV-04 | T-13-44 | The Phase 13 documents do not re-present a closed judgement (D4-15, D5-13, D7-02 stay terminal) | fixture (copy-and-scope re-presentation sweep + three-leg non-vacuity control) | same new file | ❌ W0 | ❌ red |
| 13-09 Task 1 | 13-09 | 9 | GOV-04 | T-13-54, T-13-58 | The blocking question is genuinely put and the response — or its absence — recorded verbatim, with no ruling authored or inferred by an agent | **human-checkpoint** — not a test | `checkpoint:human-verify gate="blocking"`, held **inline** by the orchestrating session per D13-16, `autonomous: false`, never auto-approved regardless of `workflow.auto_advance` | N/A — human action | ✅ green |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

- [x] `tests/test_governance_coverage_phase_seven_security.py` — GOV-01's citation resolver gate.
      Copy-and-scope from plan `10-08`'s cross-file citation resolver and plan `10-10`'s AST
      citation gate in `tests/test_portfolio_envelope_boundary_agreement.py`. **Never widen those.**
- [x] `tests/test_governance_coverage_certification_recommendation.py` — GOV-04's copy-and-scope
      sibling of `tests/test_portfolio_certification_record.py`. `RECOMMENDATION_PATH` is
      **path-pinned** to the Phase 9 file at `:67`; Phase 13 gets its own constant, and the Phase 9
      one is not touched.
- [x] GOV-03's SC3 half — delivered as a one-shot `./.venv/Scripts/python.exe -c "..."`
      invocation recorded in `13-COVERAGE-RECORD.md` § Coverage arithmetic (plan `13-06`
      Task 2), **not** a tracked `scripts/*.py` file: a tracked script would move
      `test_lint_line_length_regression.py`'s pinned 137/345/94 ungated-surface figures
      (plan `13-06`'s own environment invariant 3).
- No framework install needed. pytest and ruff are configured and working in this tree.

**Naming constraint (D12-19, binding):** neither new file may carry the `aa4_` / `test_aa4_` prefix.
`_derive_aa4_suite_surface()` in `tests/test_aa4_suite_offline.py` keys membership on exactly that
prefix, and a new match silently changes the import-closure gate's behaviour.
`tests/test_lint_line_length_regression.py` is the precedent name shape. Both names above comply.

**E501 constraint (live gate):** every line written into a tracked `.py` under `src/` or `tests/`
is enforced at 100 columns. Phase 12 closed with exactly 12 named, argued residuals — do not add a
thirteenth, and add **no** new `# noqa: E501`, or
`test_the_only_ruff_suppression_is_the_documented_one` turns red. Lint per-file only
(`./.venv/Scripts/python.exe -m ruff check <file>`); repo-wide `ruff check src tests` and
`ruff check --fix` are both forbidden by T-1-11.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The 24 un-corrected `collects exactly N` criteria stay correct over time | GOV-02 | D13-08: a gate would need pytest nested inside pytest, and `--basetemp=.pytest-temp` is a fixed path a nested run shares with its parent — a measured hazard in this tree. These are criteria in *closed* plans; nothing re-runs them, so a red suite would signal only that an unrelated test was added. | Re-run the sweep manually: one `--collect-only` per selector, comparing to the dated table. **The sweep table must state plainly that no gate enforces these counts** rather than implying one — the exact failure shape CLAUDE.md's threat-model rule exists to catch. |
| A `requirements-completed` value genuinely rests on its cited passage | GOV-03 | D13-10's rule is an editorial judgement over prose. No predicate can decide whether a body "states what it delivered". `13-RESEARCH.md`'s per-file evidence table is an *input* to that act, not a substitute for it — the researcher flagged its Delivery? column MEDIUM confidence. | The executor re-reads each cited sentence before filling the field, and records the passage in `13-COVERAGE-RECORD.md`. |
| Symbol-form citations, not line numbers, in Phase 13's own new prose and docstrings | GOV-01, GOV-04 (D11-04) | **`13-RESEARCH.md` § C-3:** `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line` scans only `_CITATION_SCANNED_FILES`, a five-entry tuple that contains none of Phase 13's documents — and copy-and-scope discipline forbids widening it. This is manual discipline, **not** a gate. Say so; do not imply coverage that does not exist. | Reviewer checks new prose for `path:NN` line citations and rejects them in favour of symbol names. |
| The CERT-03 ruling itself | GOV-04 | CLAUDE.md § Human checkpoints: an agent may prepare a recommendation; it may not rule, and may not record a ruling that was not given. Never auto-approvable. A partial ruling closes only the part ruled on. | Held inline by the orchestrating session (D13-16). If the checkpoint is not performed, the correct record is that it was not performed. The 2026-09-03 decline is **not** re-opened. |
| The Phase 13 documents do not re-present D4-15, D5-13 or D7-02 | GOV-04 | Plan `13-08` Task 1 recorded, in `13-08-SUMMARY.md`, the deliberate decision not to ship a Phase-13-scoped re-presentation sweep: Phase 13 has no third-party closed judgement of its own that its documents could accidentally re-present, and `D4-15`/`D5-13`/`D7-02` remain Phase 9's own gate's concern (`tests/test_portfolio_certification_record.py`). No fixture for this behavior exists in Phase 13's own test surface — confirmed by reading `tests/test_governance_coverage_certification_recommendation.py`'s function names, none of which sweeps for re-presentation. | Behavior confirmed manually only: plan `13-07` bounded the three identifiers inside `13-CERTIFICATION-RECOMMENDATION.md`'s own `## 3. Prior judgements, closed` section and verified by splitting the document on level-two headings (`13-07-SUMMARY.md`); plan `13-09` Task 2 confirmed the same bounding holds in `13-09-SUMMARY.md`. Re-verifying means re-reading both documents' section 3 by hand; no gate re-runs this check. |

---

## Validation Sign-Off

- [x] All tasks have an `<automated>` verify command or a Wave 0 dependency, **or** appear in the
      Manual-Only table above with a stated reason — confirmed: `13-09-PLAN.md` Task 1 is the
      sole phase task without one, and it is the Manual-Only table's "The CERT-03 ruling
      itself" row.
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify — only one task
      in the whole phase lacks one, and it is bounded by automated tasks on both sides.
- [x] Wave 0 covers both MISSING test files and the GOV-03 derivation — the derivation is a
      one-shot invocation, not a script file, per the corrected Wave 0 checkbox above.
- [x] No watch-mode flags; no concurrent pytest invocations anywhere in the phase — confirmed
      across all nine plans' own verification records; every pytest invocation ran singly, never
      nested or concurrent.
- [x] Feedback latency < 20s for scoped runs; one full-suite run, in GOV-04's last wave — the
      phase's one full-suite run (1304 passed, 0 failed, 1 skipped, 385.46s) ran in plan `13-08`
      Task 2, after the phase's last test file landed, per this document's own § Sampling Rate.
- [x] Every `mitigate` row in every Phase 13 `<threat_model>` names its enforcing check or carries
      `accept` with a rationale (CLAUDE.md, binding on the plan-checker) — confirmed by reading
      all nine `13-0N-PLAN.md` `<threat_model>` blocks in full during this reconciliation; every
      `mitigate` row names a command, test, or grep, and every `accept` row carries a stated
      rationale.
- [ ] `nyquist_compliant: true` set in frontmatter — **left unchecked.** The Per-Task
      Verification Map row for "The Phase 13 documents do not re-present a closed judgement" is
      `❌ red`: its contract calls for a fixture and none was shipped (see the Manual-Only table
      entry above and `13-09-SUMMARY.md`). A `mitigate` row with no named enforcing check is not
      a mitigation per CLAUDE.md, and this flag is not set `true` to close the phase over it.

**Approval:** The CERT-03 checkpoint (`13-09-PLAN.md` Task 1) was genuinely put and ruled on
2026-09-07; the classifier
`tests/test_governance_coverage_certification_recommendation.py::_summary_state` returns `RULED`
against `13-09-SUMMARY.md`, and that ruling is recorded verbatim there — not reproduced here.
This validation contract's own sign-off is **not** fully green: `nyquist_compliant` is `false`
because the re-presentation-sweep row above has no shipped fixture. A declined checkpoint would
not have made this contract unapprovable; an honestly-red coverage row is a different thing and
is recorded as such, not smoothed over.

## Amendment — the phase's own code review, and its gap closure (2026-09-07)

`.planning/phases/13-governance-coverage/13-REVIEW.md` exists and is not cited anywhere above.
It is a full adversarial code review of this phase's own two governance gate files
(`tests/test_governance_coverage_phase_seven_security.py`,
`tests/test_governance_coverage_certification_recommendation.py`), completed 2026-09-07 and
committed 29 minutes after the phase's last plan (`13-09`) closed. It found **6 CRITICAL, 11
WARNING, and 6 INFO findings** — every one of them inside the two files this phase shipped
specifically to make GOV-01's and GOV-04's claims durable.

`.planning/phases/13-governance-coverage/13-VERIFICATION.md`, run separately and independently,
returned `gaps_found` at **3/4** success criteria: SC2 and SC3 fully verified, SC4 verified for its
literal text with a disclosed warning, and SC1 FAILED. It independently re-executed three of
`13-REVIEW.md`'s six CRITICAL reproduction snippets (CR-01, CR-04, CR-06) against the live tree and
confirmed the identical defective results the review reported, before any gap-closure plan ran.

Plans `13-10` through `13-14` are the gap-closure wave, executed on the Phase 12 precedent
(`12-LINT-MEASUREMENT.md` § "Gap closure round two"): every CRITICAL closed in code with a control
observed RED against the unrepaired predicate first, and every one of `13-REVIEW.md`'s twenty-three
findings dispositioned in writing.
`.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md` carries that finding-by-finding
disposition — twenty-one `closed` with a named, grep-confirmed check, one `corrected`, and one
`accept` with a stated reason (WR-10, a deliberate, non-bulk judgement). Whether this amendment,
together with the gap-closure wave it records, is sufficient to change `nyquist_compliant` from
`false` to `true` is re-verification's call, not this plan's own — this section states what
happened and cites where the full record lives; it does not re-score the sign-off above.
