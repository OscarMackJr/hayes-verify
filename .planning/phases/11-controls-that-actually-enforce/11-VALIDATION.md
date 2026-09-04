---
phase: 11
slug: controls-that-actually-enforce
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-04
---

# Phase 11 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `11-RESEARCH.md` § *Validation Architecture*. Every value below is measured, not
> assumed — see that section for the evidence and `file:line` citations.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.4.2 |
| **Config file** | `pyproject.toml` — `addopts` pins `--basetemp=.pytest-temp` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest <the task's test file> -q` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | ~510 seconds full suite (measured: `1263 passed in 510.50s`) |

**Interpreter binding is load-bearing.** Never invoke bare `python` — a sibling worktree at
`C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter
and silently tests the wrong repository (T-1-28, CLAUDE.md § *Environment invariants*).

**`--basetemp` is fixed, so `tmp_path` is not concurrency-safe.** Two pytest runs in this tree
delete each other's temp dirs. D11-13 avoids `tmp_path` entirely by using in-test Python source
strings; new tests should follow that idiom rather than writing files.

---

## Sampling Rate

- **After every task commit:** Run `./.venv/Scripts/python.exe -m pytest <task's test file> -q`
- **After every plan wave:** Run `./.venv/Scripts/python.exe -m pytest -q` (full suite, ~510s)
- **Before `/gsd:verify-work`:** Full suite must be green at **1263 + N passed, 0 failed**
- **Max feedback latency:** ~15 seconds per-task (single file); ~510 seconds per-wave
- **Additional per-wave gate — worktree preservation:** `git status --porcelain` must still show
  **7 modified tracked / 249 untracked** paths. This tree carries unrelated Wave 2D work (T-1-11);
  a drift in either count means a task wrote outside its surface.

---

## Per-Task Verification Map

Task IDs are assigned by the planner. This map is seeded at requirement granularity and MUST be
completed with one row per task once `*-PLAN.md` files exist.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | CONTROL-01 | TBD | Two independent prefix derivations agree with each other and `==` the reader's `_REASON_PREFIX_BY_STREAM` entry for all 3 streams; a mutated adapter `PORT_*` constant turns the test red | unit | `./.venv/Scripts/python.exe -m pytest tests/test_stream_portfolio_reader.py tests/test_stream_identity_authority.py -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | CONTROL-02 | TBD | No module under `src/hayes_verify/` imports or calls `stream_identity_authority`; a later production caller turns the suite red rather than letting the canonical docstring go quietly false | unit | `./.venv/Scripts/python.exe -m pytest -k stream_identity_authority -q` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | CONTROL-02 | TBD | `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118` state the same thing, verified by reading both side by side; edits disclosed in a Phase 11 decision record | written record | code inspection — read both passages side by side | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | CONTROL-03 | TBD | Every module-level constant across the 8 in-scope modules that carries a claim-phrase either carries a resolving `# enforced-by:` marker whose named test references the constant, or is reworded; discovered set `==` glob-derived oracle | unit | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_enforced_claim_gate.py -q` | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Non-Vacuity Controls (phase-specific, MANDATORY)

Every gate in this repository carries a control observed to fire. A test never seen to fail proves
nothing. These are the legs this phase's gates must have, **by direction**:

| Gate component | Leg | Direction | Modelled on |
|---|---|---|---|
| D11-02 two-derivation pin | All 3 streams' derivations agree and match the table | Positive | Hand-computed in `11-RESEARCH.md` § *Prefix Derivation* |
| D11-02 mutation control | A synthetically mutated adapter `PORT_*` code turns the test red | **Negative — must be observed to fire** | `test_portfolio_phase_governance.py:294` synthetic-offender idiom (in-test source string, no file edit) |
| D11-08 absence pin | Sweep finds zero real importers of `stream_identity_authority` today | Positive | Ground truth confirmed in `11-RESEARCH.md` § *CONTROL-02 Absence Pin* |
| D11-08 absence pin | Sweep fires on a synthetic source that **does** import the module | **Negative — must be observed to fire** | `test_stream_phase_governance.py:144` inline self-check |
| D11-09/10 citation resolution | 4 legs: invented-prefixed unresolved; real-prefixed resolved; invented-unprefixed unresolved; stem-vs-function discriminates | Both | 10-08's four legs, `test_portfolio_envelope_boundary_agreement.py:2501-2553` |
| D11-09/10 name-reference walk | (a) marker naming a real, resolving test that does **not** reference the constant is **caught** | **Negative — must be observed to fire** | The historical instance is available today: `test_the_reason_vocabularies_do_not_overlap_across_streams` resolves and never reads `_REASON_PREFIX_BY_STREAM` |
| D11-09/10 name-reference walk | (b) marker naming a test that **does** reference the constant — directly or via a called helper — **passes** | Positive, exercising `_called_names_within` closure | 10-06's call-graph closure |
| D11-13 synthetic false-claim offender | Analyser fires on in-test source carrying an unmarked claim-phrase, before it is ever pointed at real modules | **Negative first, then positive** | `test_portfolio_phase_governance.py:294,509,695,825` |
| D11-14 discovered-set pin | Gate's discovered set `==` glob-derived 8-module oracle | Positive | `ls src/hayes_verify/{portfolio,stream}_*.py` yields exactly 8 |
| D11-14 discovered-set pin | The comparison is proven non-vacuous — a narrowed set is actually caught | **Negative — must be observed to fire** | 10-08's leg 1/3 shape; no filesystem mutation |

**Directional requirement from D11-10:** the name-reference walk needs non-vacuity legs in **both**
directions. A gate with only the positive leg would have certified WARNING-1 as satisfied.

---

## Historical Regression Cases

Any candidate design must be evaluated against these two before it is accepted:

1. **Would it have caught WARNING-1?** It must. The cited test
   (`test_the_reason_vocabularies_do_not_overlap_across_streams`) was real, collected, and passing,
   and simply never read the table. Resolution-only checking (10-08 verbatim, unmodified) passes it
   unchanged — that is the wrong design. Only the name-reference walk catches it.
2. **Would it have caught `MODULE_NAME_BY_STREAM`?** It would not, unless that constant carries a
   claim-phrase. This is a **known, accepted limit** of D11-09's claim-scoped detection, recorded in
   CONTEXT.md § *Deferred Ideas* — not a gap in this phase's design. Do not silently absorb it and
   do not silently widen scope to close it.

---

## Wave 0 Requirements

- [ ] New assertions in `tests/test_stream_portfolio_reader.py` and/or
      `tests/test_stream_identity_authority.py` — D11-02's two-derivation pin plus its mutation
      control (CONTROL-01)
- [ ] A new absence-pin test for D11-08 (file chosen by planner) (CONTROL-02)
- [ ] `tests/test_portfolio_enforced_claim_gate.py` — or a planner-chosen stem, **checked against
      `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker`** before it is created —
      carrying the entire CONTROL-03 gate
- [ ] No new fixtures or `conftest.py` changes anticipated; this phase's tests are self-contained
      static analysis over `src/` plus in-test source strings

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| `09-CONTEXT.md:391-394` and `09-02-PLAN.md:110-118` agree after the D11-07 rewrite | CONTROL-02 | ROADMAP success criterion 2 specifies the check as *"verified by reading both passages side by side"* — an agreement-of-prose judgement no test settles | Open both passages; confirm neither asserts production consumption of `evaluate_claim`; confirm both point at the same canonical statement in `stream_identity_authority.py`'s module docstring |
| Per-hit disposition of each claim-phrase ban finding (marker vs. reword) | CONTROL-03 | CONTEXT.md § *Claude's Discretion* — both outcomes are legitimate; the record must say which was chosen and why | For each of the 12 measured hits, record the disposition and its rationale in the phase's decision record |

**Not a manual verification:** nothing in this phase requires or authorizes a human checkpoint
ruling. Per CLAUDE.md § *Human checkpoints*, no agent may author or record a ruling that was not
given. Editing shipped Phase 9 planning documents (D11-07) is governance-sensitive and requires
disclosure, not approval-by-agent.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Per-Task Verification Map completed with real task IDs once plans exist
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] Every gate carries its non-vacuity control, **observed to fire**, in both required directions
- [ ] No watch-mode flags
- [ ] Full suite green, and worktree still at 7 modified / 249 untracked
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
