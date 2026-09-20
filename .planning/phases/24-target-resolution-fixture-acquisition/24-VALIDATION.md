---
phase: 24
slug: target-resolution-fixture-acquisition
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-20
signed_off: 2026-09-20
---

# Phase 24 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `24-RESEARCH.md` § Validation Architecture (lines 697-740).

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | `pytest` (already configured and exercised by the current suite) |
| **Config file** | `pyproject.toml` — existing, **unmodified by this phase**. It already sets `addopts = "--basetemp=.pytest-temp"`; never pass `--basetemp` yourself (repository memory: a non-ignored in-repo basetemp trips the credential sweep). |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never** bare `python` (CLAUDE.md § Environment invariants, T-1-28) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <single test file>` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` |
| **Estimated runtime** | Single file: seconds. `tests/test_demo1a_*.py` glob: **1140 collected** across 30 files (measured 2026-09-20). DEMO-0 regression: **1133 collected** (Phase 23 close record). Full suite: **8.5–30 minutes** — highly variable in this tree; background it. |

**Backgrounding rule (repository memory — executor watchdog):** any pytest invocation expected to
exceed ~60 seconds MUST be backgrounded. A 600s silence kills a `gsd-executor` mid-plan with
uncommitted work. The DEMO-0 regression alone has been measured at 608.94s.

**Never judge pass/fail from a piped command's exit code** (repository memory) — `| tail` reports
`tail`'s exit status, not pytest's. Read the summary line.

---

## Sampling Rate

- **After every task commit:** the single new/edited test file —
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`
- **After every plan wave:** the full `demo1a` glob —
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py`
  (baseline **1140 collected**), plus, after any `src/hayes_verify/demo1a_*.py` change, the DEMO-0
  regression — `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`
  (baseline **1133 collected**). Both backgrounded.
- **Before `/gsd-verify-work`:** full suite green.
- **Max feedback latency:** ~60 seconds for the per-task sample; wave gates budgeted pessimistically.

**Subset caution (repository memory):** subset verification hides mutation-kill regressions — a new
refusal inside a shared builder can disarm a mutant with no test file edited. The per-wave glob, not
the per-task file, is the real gate.

---

## Per-Task Verification Map

Task-level rows are filled by the planner as each PLAN.md is written; the requirement-level rows
below are fixed by research and bind every plan that claims the requirement.

| Req / Guard | Behavior verified | Test Type | Automated Command | File Exists | Status |
|-------------|-------------------|-----------|-------------------|-------------|--------|
| TARGET-01 | Moved ref, short SHA, substituted repository and missing object are each a distinct, individually reachable governed stop | unit, against `tmp_path` throwaway repos | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_<resolver>.py -k moved_ref` (+ three siblings) | ❌ new file | ⬜ pending |
| TARGET-02 | The three legacy pinned allowlists are byte-unchanged | structural / named command wrapped in a named test | `git diff --quiet <pre-Phase-24 HEAD> -- src/hayes_verify/aa4_git_object_provider.py src/hayes_verify/stream_git_object_provider.py src/hayes_verify/demo0_git_reader.py` exits 0 — planner MUST re-pin the revision at plan-writing time | ❌ new named test | ⬜ pending |
| ACQUIRE-01 | Repository evidence acquired at the contracted SHA for exactly the `EMS_REPOSITORY_EVIDENCE`-classed controls | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_evidence_acquisition.py` | ❌ new file | ⬜ pending |
| ACQUIRE-02 | Platform evidence comes only from authored fixture responses; import-closure + network block prove no network call is possible | unit + structural (`assert_pure` + `aa4_suite_netblock`) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_platform_evidence_provider.py` | ❌ new file | ⬜ pending |
| ACQUIRE-02 (scope) | The approved profile's four other evidence classes resolve `UNSUPPORTED` through the authority-absent fallback with no acquisition attempted (D24-06) | unit | named test in the acquisition test file | ❌ new | ⬜ pending |
| ACQUIRE-03 | Every evidence record schema-conforms, carries the `fixture:` source marker, and its digest is **recomputed**, not trusted; an unmarked record is refused | unit + schema validation | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_evidence_acquisition.py -k provenance` | ❌ new (schema frozen, exists) | ⬜ pending |
| ACQUIRE-04 | Credential sweep covers every new fixture directory; no credential or token material present | repository-wide sweep (exists) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` | ✅ existing | ⬜ pending |
| D24-05 guard 1 (T-23-105 / AR-4) | Widened ancestry walk surfaces the six previously-escaping shapes; declared-set cardinality pin updated | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_ancestry.py` | ✅ existing (extend) | ⬜ pending |
| D24-05 guard 2 (VER-23-01) | `_consumes_a_profile` fires on the candidate path or an unruled rule id | unit + planted leg | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py -k consumes_a_profile` | ✅ existing (extend) | ⬜ pending |
| D24-05 guard 3 (SEC-23-01) | Boundary-sweep module scope widened, or a declared non-`demo1a_` scope exemption written | unit / governance | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase23_governance.py` (or a new `test_demo1a_phase24_governance.py`) | ✅ existing / ❌ new — planner's call | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

---

## Wave 0 Requirements

**None.** The test framework, the frozen schemas (`schemas/demo1a_assessment_package.schema.json`),
the credential sweep (`tests/test_aa4_suite_credential_sweep.py`), the import-closure analyser
(`tests/test_aa4_launcher_purity.py` → `assert_pure` / `import_closure`) and the network block
(`tests/aa4_suite_netblock.py`) all already exist and are already exercised by the current suite.

The D24-05 guard plan extends three **existing** test files, so no fixture or framework scaffolding
is a precondition for Wave 1.

**Fixture placement constraint (ACQUIRE-04):** new fixtures MUST land under `tests/fixtures/demo1a/`
— never under `generated/` or `evidence/`. Those are `.gitignore`d, and the credential sweep derives
its surface from `git ls-files` ∪ `git ls-files --others --exclude-standard`, so an ignored path is
invisible to the sweep (and, per repository memory, `ignored` also outranks `not tracked` for
classification).

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Any `checkpoint:human-verify` gate a plan declares | governance | CLAUDE.md § Human checkpoints — never satisfied by agent-authored text, never auto-approvable regardless of `workflow.auto_advance` | Obtain the ruling from the developer verbatim. If not performed, the correct record is that it has not been performed. |

All other phase behaviors have automated verification.

---

## Validation Sign-Off

- [x] All tasks have an `<automated>` verify or a declared Wave 0 dependency
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify
- [x] Wave 0 covers all MISSING references (N/A — no Wave 0 gaps)
- [x] No watch-mode flags
- [x] Every pytest command uses `./.venv/Scripts/python.exe`, never bare `python`
- [x] Every >60s pytest invocation is backgrounded
- [x] Feedback latency < 60s for per-task samples
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-09-20, by the orchestrator, against the eight plans as committed.

### Derivation of this sign-off

Each box was ticked from a measurement over the eight plan bodies (threat-model blocks excluded,
since those legitimately *describe* forbidden commands as prohibitions), not from any agent's
self-report:

| Claim | Measured |
|-------|----------|
| Every task has `read_first`, `acceptance_criteria`, `verify` | 8 plans × 3 tasks = **24 tasks**; 24 `read_first`, 24 `acceptance_criteria`, 25 `verify` |
| Automated verify coverage | **45 `<automated>` blocks** across 24 tasks — no task relies solely on a Wave 0 reference |
| Interpreter binding | **130** occurrences of `./.venv/Scripts/python.exe`; **0** bare `python` `-m` invocations |
| Watch mode | none (`--looponfail` / `-f` absent) |
| Piped-tail exit-code judging | none — no `pytest … \| tail/head` anywhere |
| `--basetemp` | never passed; all 8 textual hits are prohibitions instructing the executor not to pass it |
| Destructive git / repo-wide ruff | never invoked; all 12 textual hits are prohibitions |

**Concurrency precondition for the RED ledger.** The eight plans deliberately omit
`24-RED-OBSERVATIONS.md` from every `files_modified` so wave-mates can each append a dated section
without forcing a wave boundary. That is safe here, and the precondition was checked rather than
assumed: `.planning/config.json` sets `workflow.use_worktrees: false`, and
`get-shit-done/workflows/execute-phase.md:122` states that without worktrees all executor agents
"execute sequentially on the main working tree instead of in parallel worktrees." Same-wave plans
therefore cannot append concurrently. **If `use_worktrees` is ever set true for this phase, this
sign-off must be revisited** — two simultaneous appends would then be a live lost-update surface.
