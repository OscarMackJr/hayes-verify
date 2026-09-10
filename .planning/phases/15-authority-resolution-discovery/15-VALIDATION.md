---
phase: 15
slug: authority-resolution-discovery
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-09
---

# Phase 15 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `15-RESEARCH.md` § Validation Architecture. The Per-Task Verification Map is
> populated by the planner; every other section is fixed before planning begins.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest (installed in `./.venv`; no literal version pin in `pyproject.toml`) |
| **Config file** | `pyproject.toml` — `[tool.pytest.ini_options]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_<module>.py --basetemp=.pytest-temp` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --basetemp=.pytest-temp` |
| **Estimated runtime** | quick run ~5–30s per file; full suite 8.5–30 min (measured range in this tree, same day) |

**Interpreter binding (T-1-28) is part of the command, not a suggestion.** Every command in this
document invokes `./.venv/Scripts/python.exe`. Bare `python` resolves a sibling worktree at
`C:\temp\standars\hayes-aa4-runtime-promotion\src` that shadows `hayes_verify` and silently tests
the wrong repository.

**Concurrent pytest is unsafe in this tree.** `--basetemp=.pytest-temp` is a fixed path, so two
simultaneous runs delete each other's live `tmp_path`. Every plan owns its own wave; no parallel
test execution.

---

## Sampling Rate

- **After every task commit:** the quick run command for whichever `test_demo0_*.py` file that
  task's code touches.
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
- **Before `/gsd:verify-work`:** one full-suite run, reconciled arithmetically against the standing
  baseline `1 failed, 1362 passed in 352.67s` (STATE.md, plan `14-14`). The 1 failure is a named
  pre-existing environmental artifact, not a regression target — the phase gate is
  "no *new* failures", proved by arithmetic against that baseline, not "zero failures".
- **Max feedback latency:** 30s at task granularity, 5 min at wave granularity.

**Full-suite budget for this phase: exactly one run, at the phase gate.** Suite runtime has been
measured between 8.5 and 30 minutes in this same tree on the same day, so per-plan full runs are not
affordable. Plans cite the standing baseline rather than re-running it.

---

## Per-Task Verification Map

*Populated by the planner from PLAN.md task IDs. Each row must name a command a reader can run.*

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| *TBD — planner fills* | | | | | | | | | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

### Requirement → test map (fixed pre-planning)

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| AUTH-01 | Hayes commit + EMS commit resolved from git, not transcribed; branch/tag/dirty-count present | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_git_reader.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-01 | `commit_drift_from_pin` computed live, not a dead literal | unit, non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_git_reader.py -k drift -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-02 | Every cited source classified `PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED` | unit | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-02 | A `CANDIDATE` source cannot raise `demo_eligible` to true — observed RED first against the real D15-10 fixtures | unit, RED-first | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -k candidate_cannot -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-02 | `ACTIVATED` partition empty over the real ledger, AND classifier structurally *capable* of reaching it | unit + structural non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_source_classifier.py -k activated -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-03 | Population gate fails closed on all 9 mutant arms, each with its own exact `BLOCKING_REASON` | mutation-kill | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_population_gate_mutation_kills.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-03 | The unmutated real catalog passes (80 unique IDs, both endpoints present) | unit, positive path | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_population_gate.py -k real_catalog -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-04 | All 17 components resolve to `found`/`moved`/`absent`, none silently skipped | unit + non-vacuity | `./.venv/Scripts/python.exe -m pytest tests/test_demo0_component_discovery.py -x --basetemp=.pytest-temp` | ❌ W0 |
| AUTH-04 | `_SWEPT_MODULE_STEM_GLOBS` widened to include `demo0_*.py`, drift assertion updated in the same edit | regression | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -x --basetemp=.pytest-temp` | ✓ exists — edit, not create |

---

## Wave 0 Requirements

- [ ] `tests/test_demo0_git_reader.py` — stubs for AUTH-01
- [ ] `tests/test_demo0_source_classifier.py` — stubs for AUTH-02
- [ ] `tests/test_demo0_population_gate.py` — stubs for AUTH-03 positive path
- [ ] `tests/test_demo0_population_gate_mutation_kills.py` — stubs for AUTH-03 fail-closed arms
- [ ] `tests/test_demo0_component_discovery.py` — stubs for AUTH-04
- [ ] `.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md` — the mutant ledger
      the D15-08 harness pins itself against (PM-01..PM-09)
- [ ] `generated/demo/` — new directory, no existing scaffold
- [ ] `schemas/demo0_authority_record.schema.json` — recommended, no existing scaffold

*No framework install needed — pytest is already the project framework and already configured.*

---

## Non-Vacuity Audit — what would make each named check fail

> This project's documented defect class is **a control that passes identically with the feature
> under test disabled** (met five times in six phases; plan `14-14` reached the "mutation kill,
> never a count of forms" rule after three consecutive overclaims). A check whose failure condition
> cannot be stated here is a check that cannot fire, and must not be counted as a mitigation.

| Check | What makes it fail |
|-------|--------------------|
| `test_demo0_git_reader.py` drift leg | Fails if `commit_drift_from_pin` is hard-coded rather than computed from a live `rev-parse HEAD`. Non-vacuity leg monkeypatches a resolved commit ≠ `RECORDED_PIN` and asserts the field flips to `True`. |
| `test_demo0_source_classifier.py` candidate-cannot-raise leg | Must be **observed RED pre-fix** (AUTH-02's own mandate) against the two real untracked EMS onboarding files (D15-10). Fails if the classifier or the eligibility function is changed to skip the classification check. |
| `test_demo0_source_classifier.py` `ACTIVATED`-emptiness leg | Emptiness alone can never fail — nothing in the real ledger triggers `ACTIVATED` either way. **Must** be paired with a synthetic-input leg proving the classifier *can* reach `ACTIVATED` given a D15-09-shaped input. Without that pairing the check is vacuous by construction (RESEARCH Pitfall 3). |
| `test_demo0_population_gate_mutation_kills.py` | Fails if any of PM-01..PM-09 survives — i.e. if field-absence/field-emptiness handling regresses to checking wrong *values* only. A surviving mutant is a finding about the controls, not about the mutant. |
| `test_demo0_component_discovery.py` | Two assertion legs required. Fails if the discovered/declared comparison narrows silently (a search regresses to matching nothing) **or** widens silently (a signature loosens and matches an unintended file). Follows `test_the_swept_module_discovery_pin_is_not_vacuous`. |
| `tests/test_portfolio_enforced_claim_gate.py` (widened) | Fails if `demo0_*.py` modules land in `src/hayes_verify/` without `_SWEPT_MODULE_STEM_GLOBS` / `_SWEPT_MODULE_STEMS` being updated in the same commit. The existing drift assertion (line 126) already fires when the two constants disagree. |

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| The 17-vs-14 component reconciliation is written down | AUTH-04 / D15-14 | A written record, not a runtime behavior — SC4 grades it "by written record" | Read the reconciliation section of the phase's inventory artifact; confirm all 17 spec § 4 items are enumerated and the four collapsed AA4 entries are named |
| The `UNRESOLVED` fourth state is recorded as a deliberate addition to a three-state requirement | AUTH-02 / D15-11 | Judgement about whether the addition is disclosed, not a computable property | Confirm the artifact and plan record `UNRESOLVED` as an addition with the `13-02` enforcement-kind precedent cited |
| The dirty-path count's raw-vs-filtered choice is stated, with **both** numbers recorded | AUTH-01 / Claude's Discretion | Which number is authoritative is a recorded decision; that both appear is checkable, that the choice is right is not | Confirm the record carries both `dirty_path_count_raw` and `dirty_path_count_filtered` and names which is authoritative |

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Every check in the Non-Vacuity Audit names a real failure condition
- [ ] Feedback latency < 30s at task granularity
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
