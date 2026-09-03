---
phase: 10
slug: envelope-boundary-agreement
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-03
---

# Phase 10 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `10-RESEARCH.md` § Validation Architecture (`:734-810`). Plan-time draft — the
> Per-Task Verification Map is reconciled against real task IDs during execution.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 (installed in `.venv`) |
| **Config file** | `pyproject.toml:25-28` — `[tool.pytest.ini_options]`, `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Baseline** | **1188** tests collected pre-Phase-10 (re-measured 2026-09-03 after quick task 260903-os4 added 4 tests; the earlier 1184 figure predates it) |
| **Estimated runtime** | quick ~5s · full suite ~90s |

**Interpreter binding (T-1-28, measured — non-negotiable).** Every command above names
`./.venv/Scripts/python.exe` explicitly. Bare `python` resolves `hayes_verify` to the sibling
worktree `C:\temp\standars\hayes-aa4-runtime-promotion\src` and silently tests the wrong repository.

**Concurrency hazard.** `--basetemp=.pytest-temp` is a fixed path: two concurrent pytest runs in this
tree delete each other's live `tmp_path`. `--collect-only` is unaffected (no execution, no
`tmp_path`). A full-suite run must be run alone.

---

## Sampling Rate

- **After every task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -q`
- **After the D10-16 fixture repair specifically:** `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q` — the repair's blast radius is entirely inside this file
- **After every plan wave:** `./.venv/Scripts/python.exe -m pytest -q`
- **Before `/gsd:verify-work`:** full suite green, delta accounted for against the 1184 baseline
- **Max feedback latency:** ~5s (quick) · ~90s (full)

### Granularity decision — the 8×5×2 grid

Per-case `@pytest.mark.parametrize` at single-mutation granularity is **correct, not over-sampling**.
It is this repository's established idiom: `test_an_anchor_whose_durability_cannot_be_determined_is_malformed_never_durable`
(6 cases), `test_a_read_state_outside_the_schema_enum_is_refused_rather_than_evaluated` (5 cases),
and `test_a_module_that_is_not_the_expected_streams_own_is_refused` (5 cases) all parametrize one
mutation per case with one assertion, never a bundled loop. A parametrize id names the exact
field/kind combination in pytest's own failure output.

**The real under/over-sampling risk is field-awareness, not cardinality.** D10-04's fifth kind
(whitespace-only) is meaningless for the non-string fields: `identity`, `citations` and
`stream_recorded_state` are lists, `anchor_status` is a dict. D10-04's cited precedent (06-REVIEW
WR-01) concerned a *string* field under a schema `minLength: 1`, which does not apply here. A
mechanically-built 8×5 grid that stringifies `anchor_status` to produce a "whitespace-only" case
tests a mutation no real producer could emit and inflates the count without adding coverage.

**Required of the plan:** either (a) skip whitespace-only for non-string fields with the reason
stated, or (b) substitute a type-appropriate fifth kind (e.g. an empty-string entry *inside* a list).
Whichever is chosen must be written down — silently applying kind 5 to a dict is the failure mode.

---

## Per-Task Verification Map

Plan-time draft: task IDs are `TBD` until plans exist. Requirement → command binding is fixed.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | 1 | BOUNDARY-01 | T-10-vacuous-table | Both predicates refuse-or-accept together on every field×kind case; four named divergences each closed in a stated direction | unit (parametrized) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "agreement" -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | 1 | BOUNDARY-01 (drift) | T-10-ast-undercount | Both modules' AST-collected envelope field-read sets are **equal**; any asymmetry on an explicit commented allowlist | unit (AST, no runtime) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "field_set" -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | 1 | BOUNDARY-02 | T-10-check4-unsound | Structural leg: `CERTIFICATION_STREAM_BLOCKED` reachable only via `BLOCKING_RECORDED_STATUS.get(...)`. Driven leg: aa4 + `"expired"` still refuses | unit (structural + driven) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "unreachab" -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | 1 | BOUNDARY-02 (regression) | T-10-sweep-narrowed | D9-05 fragment tuples pinned by `==`; **file-surface derivation** pinned (glob patterns, non-empty, exact expected filename set); synthetic offender proves the sweep fires | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "sweep or surface" -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | 1 | BOUNDARY-03 | T-10-decorative-gate | In-process synthetic offender trips the detector; clean control does **not**; both legs collected on every run | unit + one-time recorded RED | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_envelope_boundary_agreement.py -k "non_vacuity or offender" -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | 2 | D10-16 fixture repair | T-10-fixture-widening | `_clean_envelope` **and the two inline literal builders** still yield `is None` / `RECOMMENDATION_PREPARED` after gaining `identity`/`citations`; no assertion's pass criterion loosened | regression (existing Phase-9 file) | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q` | ✓ exists | ⬜ pending |

**D10-16 scope correction (from research, priority 4).** CONTEXT.md names only `_clean_envelope`
(`:643-659`). Research found **two further literal envelope builders in the same file** that lack
`identity`/`citations` and break identically once the gate checks them:
`test_the_gate_accepts_a_synthetic_fully_clean_stream` (`:234-249`) and
`test_the_non_refusing_arm_is_reachable_at_all` (`:524-562`). All three are fixture inputs, not
gates — the disclosed-exception rule (D10-16) covers them, but the SUMMARY must name all three, not
one. `tests/test_portfolio_coverage_matrix.py` was checked in full and carries no such literals.

---

## Wave 0 Requirements

- [ ] `tests/test_portfolio_envelope_boundary_agreement.py` — the single new test file (D10-07);
      carries the agreement table, the field-set AST gate, the check-4 unreachability legs, the
      sweep regression, and all non-vacuity controls. Covers BOUNDARY-01/02/03 in full.
- [ ] `.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` — D10-12's decision
      record. Not a test file, but ROADMAP criterion 1 depends on it ("the choice written down"), so
      it is a Wave 0 artifact, not a documentation afterthought.
- [x] No framework install needed — pytest, `ast`, `copy`, `json`, `pathlib` all present.

### Selector namespace (D10-17, re-measured against 1188 collected tests)

| Selector | Collects today | Verdict |
|---|---|---|
| `-k envelope` | 90 | ✗ over-collects badly — never use bare |
| `-k boundary` | 1 unrelated collision | ✗ collides |
| `-k agreement` | **1** | ✗ **no longer safe** — collides with `test_the_anchor_disagreement_detector_fires_on_synthetic_offenders`, shipped by quick task 260903-os4 on 2026-09-03 |
| `-k degradation` | 0 | ✓ safe |
| `-k envelope_boundary` | 0 | ✓ safe (plan-measured) |
| `-k field_read_set` | 0 | ✓ safe (plan-measured) |
| `-k check_4` | 0 | ✓ safe (plan-measured) |
| `-k verdict_sweep` | 0 | ✓ safe (plan-measured) |

**Lesson, recorded because it recurred within one session:** a selector measured safe at time T can
be invalidated by unrelated work committed at T+1. `agreement` went from 0 to 1 in under two hours.
This is exactly why D10-17 requires the count be taken at plan-write time and re-verified at
execution — a count is a measurement with an expiry, not a fact.

Every `-k` count in a plan's acceptance criteria is obtained by **running the selection at
plan-write time and pasting the collected number** — never by counting test definitions. This is
what produced both of W-3's over-collections (09-05 Task 2 states 2/collects 3; 09-07 Task 1 states
4/collects 5).

```
./.venv/Scripts/python.exe -m pytest --collect-only -q -k "<selector>"
```

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Pre-fix RED observation of the degradation sweep | BOUNDARY-03 | The pre-fix state ceases to exist once the fix lands; it cannot be re-observed by a collected test. Per D10-13 the *shipped* synthetic-offender gate is what discharges the criterion — this observation is supporting evidence, recorded verbatim in the SUMMARY. | Before applying the strict-union edits, run the new agreement test against the unrepaired modules and record the failing case ids verbatim. Then apply the fix and record GREEN. |

**Every other phase behavior has automated verification.** No live run, no external service, no
runtime signal — this phase's entire observable surface is test-tier, which is what makes ROADMAP's
"checkable by fixture test, code inspection, or written record" satisfiable here.

---

## What distinguishes a real gate from a decorative one (this codebase's bar)

Per CLAUDE.md § Threat models, restated in D10-08. Each of this phase's three new sweeps must have:

1. **A named test function observed failing on the pre-fix code** — recorded once in the SUMMARY.
2. **An `==` or structural assertion**, never a loose containment check a partial fix could satisfy.
3. **Its own non-vacuity control, collected on every pytest run** — not a one-time manual step.
   This is the property D10-13 names as the difference between "real and enforced" and "decorative".

The in-tree precedent is four paired offender tests in `test_portfolio_phase_governance.py`:
`test_the_verdict_token_detector_can_actually_fire`, `test_the_matrix_key_walker_finds_a_planted_key`,
`test_the_arithmetic_visitor_fires_on_synthetic_offenders`, `test_the_writer_detector_fires_on_a_synthetic_writer`.
Each pairs a **positive** offender leg with a **negative** clean-control leg. This phase's controls
must carry both legs, and must be built in memory (D10-14) — never on disk (`.pytest-temp`
collision) and never by mutating tracked source (T-1-11).

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references (new test file + decision record)
- [ ] No watch-mode flags
- [ ] Feedback latency < 90s
- [ ] Every `-k` count pasted from a real `--collect-only` run, not counted by hand (D10-17)
- [ ] Whitespace-only kind resolved field-aware, with the choice written down
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
