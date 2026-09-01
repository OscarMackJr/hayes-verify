---
phase: 7
slug: stream-evidence-readers
status: draft
nyquist_compliant: false
wave_0_complete: false
created: 2026-09-01
---

# Phase 7 — Validation Strategy

> Per-phase validation contract for feedback sampling during execution.
> Derived from `07-RESEARCH.md` § Validation Architecture.

---

## Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | pytest 8.x (project pin `>=8,<9`, `pyproject.toml`) |
| **Config file** | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q <the test file(s) this task touches> -x` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q` |
| **Estimated runtime** | ~17 seconds full suite (measured 2026-09-01: **778 passed, 0 failed, 0 skipped**, 16.94s) |

**Interpreter binding is not optional.** Per `CLAUDE.md` § Environment invariants (threat T-1-28),
every command above uses `./.venv/Scripts/python.exe`. Bare `python` resolves `hayes_verify` from
the sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` and silently tests the
*wrong repository*. Substitute the venv interpreter into any workflow-supplied `python -m ...`
command before running it.

**Baseline is a floor, not a target.** A drop below 778 passing is never absorbed as "expected
churn" — it is a regression until proven otherwise.

---

## Sampling Rate

- **After every task commit:** Run the specific test file(s) that task's action touches, with `-x`
  (fail fast)
- **After every plan wave:** Run `./.venv/Scripts/python.exe -m pytest -q` — the full 778+ baseline
  must stay green
- **Before `/gsd:verify-work`:** Full suite green, **plus** the four repository-wide sweep gates
  re-run explicitly, because every file this phase adds is new surface for all four:
  - `tests/test_aa4_suite_structural_map.py`
  - `tests/test_aa4_suite_lint.py`
  - `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`
  - `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
- **Max feedback latency:** ~17 seconds (full suite); under 2 seconds for a single-file quick run

---

## Per-Task Verification Map

Task IDs are assigned by the planner. This table maps each phase **requirement** to its proving
test now; the planner must attach each row to a concrete task ID and the executor fills Status.

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| TBD | TBD | TBD | ADAPT-01 | — | Each stream resolves from a committed Git object, never a working-tree file and never another repository | fixture/integration | `pytest tests/test_<reader>.py::test_all_three_streams_resolve_from_committed_objects -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ADAPT-02 | — | Missing/ambiguous/unresolvable artifact yields governed `BLOCKED` with its own reason code — never silent omission | fixture, **negative control** | `pytest tests/test_<reader>.py::test_unresolvable_stream_object_yields_blocked_envelope -x` and `::test_ambiguous_prefix_yields_blocked_envelope -x` | ❌ W0 (D7-18) | ⬜ pending |
| TBD | TBD | TBD | ADAPT-02 (cardinality) | — | Fewer than three envelopes fails in Phase 7 itself, not deferred to Phase 9 | fixture | `pytest tests/test_<reader>.py::test_reader_produces_exactly_three_named_envelopes -x` | ❌ W0 (D7-19) | ⬜ pending |
| TBD | TBD | TBD | ADAPT-03 | — | AA4 adapter reports recorded state without recomputing or re-deriving | unit, pure adapter | `pytest tests/test_<aa4_adapter>.py -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ADAPT-04 | — | Ruby adapter reports RB-6G recorded state from committed objects | unit, pure adapter | `pytest tests/test_<ruby_adapter>.py -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | ADAPT-05 | — | C++ adapter reports CPP3 closeout state, never implying persistent evidence that does not exist | unit, pure adapter | `pytest tests/test_<cpp_adapter>.py::test_persistent_control_results_transcribed_as_zero -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | REF-01 | — | Every cited artifact resolves; an unresolvable citation **fails the gate** rather than being skipped | fixture, live-object-store | `pytest tests/test_<reader>.py::test_nine_citation_objects_resolve_against_the_live_store -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | REF-01 (hash identity) | — | A citation resolving to different bytes than its stated hash fails closed, never merely reported | fixture, live-object-store | `pytest tests/test_<reader>.py::test_cited_hash_matches_pinned_object_bytes -x` | ❌ W0 (D7-12/D7-14) | ⬜ pending |
| TBD | TBD | TBD | Criterion 4 (import closure) | — | Reader's transitive import closure carries no network and no write capability | structural/AST | `pytest tests/test_<adapter>_purity.py::test_<adapter>_import_closure_is_allowlisted -x` — **imports** `assert_pure`/`import_closure` from `tests/test_aa4_launcher_purity.py`, does not copy them (Phase 2 `02-05` precedent) | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | V5 input validation | Leading-dash OID | An OID string beginning with `-` is rejected before reaching `subprocess.run` argv, not parsed by git as a CLI option | unit, negative control | `pytest tests/test_<new_provider>.py::test_leading_dash_oid_is_rejected_before_subprocess -x` | ❌ W0 | ⬜ pending |
| TBD | TBD | TBD | Provider confinement | Ambient `GIT_DIR` | Ambient git environment/config cannot redirect which repository the child git reads | unit | `pytest tests/test_<new_provider>.py -x` (mirrors `test_ambient_git_dir_cannot_redirect_the_binding`) | ❌ W0 | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Negative controls must be observed red before they are believed** (ROADMAP criterion 3). For each
row marked *negative control*, the executor must record having seen the test fail against the
un-fixed code before the mitigation lands. A negative control that has only ever been observed green
proves nothing.

---

## Wave 0 Requirements

No test file for this phase exists yet. Wave 0 must create:

- [ ] `tests/test_<new_provider>.py` — ADAPT-01, REF-01, and the two provider-confinement rows:
      round-trip, verb allowlist, environment allowlist, confinement. Mirrors
      `tests/test_aa4_git_object_provider.py`'s structure and its decoy-repository convention.
- [ ] `tests/test_<aa4_adapter>_purity.py`, `tests/test_<ruby_adapter>_purity.py`,
      `tests/test_<cpp_adapter>_purity.py` — criterion 4 and ADAPT-03/04/05. Import
      `assert_pure` / `import_closure` from `tests/test_aa4_launcher_purity.py`; do **not** copy them.
- [ ] `tests/test_<portfolio_envelope>_schema.py` — schema-level tests mirroring
      `tests/test_aa4_governed_result_schema.py`: positive `READY`/`BLOCKED`-analog records,
      `additionalProperties: false` rejection, `if`/`then` coupling rejection.
- [ ] `tests/test_<reader>.py` — reader-level integration: D7-19 cardinality, D7-18 negative control
      (synthetic non-existent + ambiguous-prefix records through the *real* adapter and *real*
      provider), REF-01's nine-citation resolution sweep, D7-14's hash-identity gate.
- [ ] `schemas/<name>_portfolio_envelope.schema.json` — new schema. No framework install needed;
      `jsonschema` is already present.
- [ ] `schemas/<name>_stream_manifest.json` — the committed pinned full-SHA manifest (D7-01).
- [ ] `src/hayes_verify/<new_provider>.py` + three adapter modules — implementation rather than
      test, listed because no code exists for any of them yet.

**Naming constraint — structural, not cosmetic.** Four Phase-5 gates glob on `aa4_*` / `test_aa4_*`
filenames and will silently pull any new matching file into a closed, byte-pinned golden artifact.
Phase 6 established the precedent for avoiding this (`d8_closure_*`). Every `<name>` placeholder
above must resolve to a **non-`aa4_`-prefixed** filename, or the new files will be absorbed into
gates that were closed against a different surface.

No framework install is required — pytest 8.x and `jsonschema` are both present.

---

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Anchor-fragility recommendation (D7-02) | ADAPT-01 (reporting), REF-01 | The Ruby and C++ commits are unreachable from any ref, anchored only by the detached HEAD of the sibling worktree `C:/temp/hayes-rb0-benchmark`. The layer **reports** this and must never repair it — creating a tag or branch is a repository mutation, and this layer's identity is that it creates nothing. Whether to durably anchor the objects is a human's ruling, not an agent's. | Read the emitted recommendation. Confirm it names the fragility, names no action taken, and rules on nothing. Do **not** create a ref. Per `CLAUDE.md` § Human checkpoints, an agent may prepare this recommendation; it may not rule on it, and it may not record a ruling that was not given. |

All other phase behaviors have automated verification.

---

## Validation Sign-Off

- [ ] All tasks have `<automated>` verify or Wave 0 dependencies
- [ ] Sampling continuity: no 3 consecutive tasks without automated verify
- [ ] Wave 0 covers all MISSING references
- [ ] No watch-mode flags
- [ ] Feedback latency < 20s
- [ ] Every negative control observed **red** before it is believed
- [ ] Full suite ≥ 778 passing at phase gate
- [ ] `nyquist_compliant: true` set in frontmatter

**Approval:** pending
