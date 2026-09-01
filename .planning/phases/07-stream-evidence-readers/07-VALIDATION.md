---
phase: 7
slug: stream-evidence-readers
status: active
nyquist_compliant: true
wave_0_complete: false
created: 2026-09-01
updated: 2026-09-01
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

Bound to the finalized 10-plan set (2026-09-01). Task IDs follow `{phase}-{plan}-{task}`. All test
files listed are created by this phase — none exists yet, so every row is `❌ W0` until its wave
runs. The executor fills Status.

Every command below is prefixed by `./.venv/Scripts/python.exe -m ` — elided in the table only for
width. Bare `python` is never correct here (threat T-1-28).

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---------|------|------|-------------|------------|-----------------|-----------|-------------------|-------------|--------|
| 07-01-01 | 01 | 1 | ADAPT-02 | — | Envelope schema exists and is itself a valid JSON Schema | schema | `pytest tests/test_stream_portfolio_envelope_schema.py::test_schema_is_itself_valid -x` | ❌ W0 | ⬜ pending |
| 07-01-02 | 01 | 1 | ADAPT-02 | — | A silent-default record is invalid **by construction**: `BLOCKED` without reasons, `RESOLVED` carrying a primary reason, `RESOLVED` with no recorded state, and unknown fields are all rejected | schema, **4 negative controls** | `pytest tests/test_stream_portfolio_envelope_schema.py -x` | ❌ W0 | ⬜ pending |
| 07-01-03 | 01 | 1 | REF-01 | — | Recorded abbreviations expand to exactly the pinned full 40-char object names (D7-01) | fixture, live-object-store | `pytest tests/test_stream_portfolio_envelope_schema.py::test_recorded_abbreviations_expand_to_the_pinned_object_names -x` | ❌ W0 | ⬜ pending |
| 07-02-01 | 02 | 2 | ADAPT-01 | — | Impure provider authored as the single git boundary | unit | `pytest tests/test_stream_git_object_provider.py -x` | ❌ W0 | ⬜ pending |
| 07-02-02 | 02 | 2 | ADAPT-01 · V5 input validation | Leading-dash OID; mutating verb | A malformed object name is refused **before** `subprocess` is reached; the verb allowlist is exactly the four read-only verbs and refuses mutating verbs | unit, **negative control** | `pytest tests/test_stream_git_object_provider.py::test_malformed_object_name_is_refused_before_subprocess_is_reached -x` · `::test_allowed_verbs_are_exactly_the_four_read_only_verbs -x` · `::test_verb_allowlist_refuses_mutating_verbs -x` | ❌ W0 | ⬜ pending |
| 07-03-01 | 03 | 3 | ADAPT-01, REF-01 | — | Each pinned commit resolves to a commit object; each artifact is present at its pinned commit; **not** read from the working tree | fixture, live-object-store | `pytest tests/test_stream_git_object_provider.py::test_each_pinned_stream_commit_resolves_to_a_commit_object -x` · `::test_a_stream_artifact_is_not_read_from_the_working_tree -x` | ❌ W0 | ⬜ pending |
| 07-03-02 | 03 | 3 | ADAPT-01 | Ambient `GIT_DIR`; injected fsmonitor | Ambient git env/config cannot redirect the stream read; an injected fsmonitor config cannot execute a program; confinement failure yields a **governed read, never a payload** | unit, **3 negative controls** | `pytest tests/test_stream_git_object_provider.py::test_ambient_git_dir_cannot_redirect_the_stream_read -x` · `::test_injected_fsmonitor_config_cannot_execute_a_program -x` · `::test_confinement_failure_yields_a_governed_read_never_a_payload -x` | ❌ W0 | ⬜ pending |
| 07-03-03 | 03 | 3 | REF-01 | — | The provider is the **only** Phase-7 module importing a network-capable module | structural/AST | `pytest tests/test_stream_phase_governance.py::test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module -x` | ❌ W0 | ⬜ pending |
| 07-04-01 | 04 | 4 | ADAPT-03 | — | AA4 adapter transcribes recorded state from five named artifact fields, byte-faithfully, without recomputing | unit, pure adapter | `pytest tests/test_stream_adapter_aa4.py::test_the_recorded_state_is_transcribed_from_five_named_artifact_fields -x` · `::test_the_transcribed_records_are_byte_faithful -x` | ❌ W0 | ⬜ pending |
| 07-04-02 | 04 | 4 | ADAPT-03 | — | `recorded_state: BLOCKED` does **not** make `read_state` BLOCKED; a still-open disposition is not flattened; each failure mode yields its own distinct code | unit, **5 negative controls** | `pytest tests/test_stream_adapter_aa4.py -x` | ❌ W0 | ⬜ pending |
| 07-05-01 | 05 | 5 | ADAPT-04 | — | Ruby adapter transcribes recorded state from three named fields; counts and negative invariants intact | unit, pure adapter | `pytest tests/test_stream_adapter_ruby.py::test_the_recorded_state_is_transcribed_from_three_named_fields -x` · `::test_the_counts_and_negative_invariants_are_transcribed_intact -x` | ❌ W0 | ⬜ pending |
| 07-05-02 | 05 | 5 | ADAPT-04, REF-01 | Cited-hash mismatch | A cited-hash mismatch **blocks rather than reports** (D7-12/D7-14); an unresolvable citation blocks and is still listed; the AA4 cross-stream claim is carried verbatim **and** flagged | fixture, **negative control** | `pytest tests/test_stream_adapter_ruby.py::test_a_cited_hash_mismatch_blocks_rather_than_reports -x` · `::test_an_unresolvable_citation_blocks_and_is_still_listed -x` · `::test_the_aa4_claim_is_both_carried_verbatim_and_flagged -x` | ❌ W0 | ⬜ pending |
| 07-06-01 | 06 | 6 | ADAPT-05 | — | C++ adapter transcribes seven named fields; `persistent_control_results` transcribed as **zero** — never implying evidence that does not exist | unit, pure adapter | `pytest tests/test_stream_adapter_cpp3.py::test_the_recorded_state_is_transcribed_from_seven_named_fields -x` · `::test_persistent_control_results_is_transcribed_as_zero -x` | ❌ W0 | ⬜ pending |
| 07-06-02 | 06 | 6 | ADAPT-05, REF-01 | Ambiguous abbreviation | All six abbreviations expand to exactly one object; an ambiguous abbreviation yields its own code; the citation set is exactly what the record declares (divergence in **either** direction fails) | fixture, **3 negative controls** | `pytest tests/test_stream_adapter_cpp3.py::test_all_six_abbreviations_expand_to_exactly_one_object -x` · `::test_an_ambiguous_abbreviation_yields_its_own_code -x` · `::test_the_citation_set_is_exactly_what_the_record_declares -x` | ❌ W0 | ⬜ pending |
| 07-06-03 | 06 | 6 | ADAPT-05 | Approver identifier leak | No Phase-7 file carries the CPP3 approver identifier | repo sweep | `pytest tests/test_stream_phase_governance.py::test_no_phase_seven_file_carries_the_cpp3_approver_identifier -x` | ❌ W0 | ⬜ pending |
| 07-07-01 | 07 | 7 | **Criterion 4** · ADAPT-03/04/05 | — | Each adapter's transitive import closure is exactly the two allowed modules; helpers are **imported not copied**; the gate is proven live by rejecting the reader | structural/AST, **negative control** | `pytest tests/test_stream_adapters_purity.py::test_each_adapter_closure_is_exactly_the_two_allowed_modules -x` · `::test_the_helpers_are_imported_not_copied -x` · `::test_the_purity_gate_rejects_the_reader -x` | ❌ W0 | ⬜ pending |
| 07-07-02 | 07 | 7 | ADAPT-01 | Silent two-stream degradation | The reader itself produces exactly three named envelopes; a manifest missing a stream **raises rather than returning two** (D7-19) | unit, **negative control** | `pytest tests/test_stream_portfolio_reader.py::test_reader_produces_exactly_three_named_envelopes -x` · `::test_a_manifest_missing_a_stream_raises_rather_than_returning_two -x` | ❌ W0 | ⬜ pending |
| 07-08-01 | 08 | 8 | ADAPT-01, ADAPT-02, REF-01 | — | All three streams resolve from committed objects; every cited object resolves at reader level; every stream addressed by pinned commit, **not** by HEAD (D7-04) | fixture, live-object-store | `pytest tests/test_stream_portfolio_reader.py::test_all_three_streams_resolve_from_committed_objects -x` · `::test_every_cited_object_resolves_at_reader_level -x` · `::test_every_stream_is_addressed_by_pinned_commit_not_by_head -x` | ❌ W0 | ⬜ pending |
| 07-08-02 | 08 | 8 | REF-01 (hash identity) | Reserialization masking a mismatch | Carried payload reproduces the pinned object bytes; the carried hash is the hash of the **raw** object, not of a reserialization | fixture, live-object-store | `pytest tests/test_stream_portfolio_reader.py::test_the_carried_payload_reproduces_the_pinned_object_bytes -x` · `::test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization -x` · `::test_the_ruby_cited_hash_is_verified_end_to_end -x` | ❌ W0 | ⬜ pending |
| 07-08-03 | 08 | 8 | ADAPT-01 | Layer mutating the repository | Anchor asymmetry reported, not flattened: AA4 anchored by a ref, Ruby/C++ reachable from **no** ref; the anchoring worktree is pinned-and-dated, not derived; **the layer created no ref** naming any pinned stream commit | fixture, live-object-store | `pytest tests/test_stream_portfolio_reader.py::test_the_anchor_asymmetry_is_reported_not_flattened -x` · `::test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref -x` · `::test_the_layer_created_no_ref_naming_any_pinned_stream_commit -x` | ❌ W0 | ⬜ pending |
| 07-09-01 | 09 | 9 | ADAPT-02 | Silent omission from the portfolio | D7-18's three negative controls through the **real** provider: nonexistent OID → governed BLOCKED, ambiguous prefix → its own distinct code, malformed OID → a third distinct code; the blocked stream is **still present** in the portfolio | fixture, **3 negative controls** | `pytest tests/test_stream_portfolio_reader.py::test_a_nonexistent_cited_oid_yields_a_governed_blocked_envelope -x` · `::test_an_ambiguous_cited_prefix_yields_its_own_distinct_code -x` · `::test_a_malformed_cited_oid_yields_a_third_distinct_code -x` · `::test_the_blocked_stream_is_still_present_in_the_portfolio -x` | ❌ W0 | ⬜ pending |
| 07-09-02 | 09 | 9 | ADAPT-02, REF-01 | Declared-but-unreachable reason code | Every declared reason code is driven by a **positive assertion**, not merely declared; reason vocabularies do not overlap across streams; the ambiguous-prefix control is still genuinely ambiguous today | fixture | `pytest tests/test_stream_portfolio_reader.py::test_every_declared_port_reason_code_is_driven_by_a_positive_assertion -x` · `::test_the_reason_vocabularies_do_not_overlap_across_streams -x` · `::test_the_ambiguous_prefix_control_is_still_ambiguous_today -x` | ❌ W0 | ⬜ pending |
| 07-10-01 | 10 | 10 | ADAPT-01, REF-01 | Agent authoring a ruling | The prepared recommendation states the fragility **and the action not taken**, and **records no ruling** | doc gate | `pytest tests/test_stream_phase_governance.py::test_the_anchor_recommendation_states_the_fragility_and_the_action_not_taken -x` · `::test_the_anchor_recommendation_records_no_ruling -x` | ❌ W0 | ⬜ pending |
| 07-10-02 | 10 | 10 | REF-01 | Bare `python` (T-1-28) | No Phase-7 plan invokes a bare `python`; every plan contributes at least one bound invocation, so the gate cannot pass vacuously | plan-text gate | `pytest tests/test_stream_phase_governance.py::test_no_phase_seven_plan_invokes_a_bare_python -x` · `::test_every_phase_seven_plan_contributes_at_least_one_bound_invocation -x` | ❌ W0 | ⬜ pending |
| 07-10-03 | 10 | 10 | ADAPT-01 | Auto-approved checkpoint | **`checkpoint:human-verify gate="blocking"`** — see § Manual-Only Verifications. Not automatable, not auto-approvable | **manual** | — | n/a | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

**Negative controls must be observed red before they are believed** (ROADMAP criterion 3). For each
row marked *negative control*, the executor must record having seen the test fail against the
un-fixed code before the mitigation lands. A negative control that has only ever been observed green
proves nothing.

---

## Wave 0 Requirements

No file for this phase exists yet — all 16 are created by the plans. Concrete names are now fixed
(see naming constraint below); the owning plan and wave are given for each.

**Tests** (8):

- [ ] `tests/test_stream_portfolio_envelope_schema.py` — plan 07-01, wave 1
- [ ] `tests/test_stream_git_object_provider.py` — plans 07-02/07-03, waves 2–3. Mirrors
      `tests/test_aa4_git_object_provider.py`'s structure and its decoy-repository convention.
- [ ] `tests/test_stream_phase_governance.py` — plans 07-03/07-06/07-10, waves 3, 6, 10. Exists
      because **no existing sweep gate reaches this phase's files**: all four Phase-5 sweeps are
      `aa4_`-prefix scoped, so a `stream_*`-named surface is ungated until this file gates it.
      Pins `_EXPECTED_PLAN_COUNT = 10`.
- [ ] `tests/test_stream_adapter_aa4.py` — plan 07-04, wave 4
- [ ] `tests/test_stream_adapter_ruby.py` — plan 07-05, wave 5
- [ ] `tests/test_stream_adapter_cpp3.py` — plan 07-06, wave 6
- [ ] `tests/test_stream_adapters_purity.py` — plan 07-07, wave 7. **Imports** `assert_pure` /
      `import_closure` from `tests/test_aa4_launcher_purity.py`; does **not** copy them (Phase 2
      `02-05` precedent — copying forks the gate).
- [ ] `tests/test_stream_portfolio_reader.py` — plans 07-07/07-08/07-09, waves 7–9

**Source** (5): `src/hayes_verify/stream_git_object_provider.py` (07-02) ·
`stream_adapter_aa4.py` (07-04) · `stream_adapter_ruby.py` (07-05) · `stream_adapter_cpp3.py`
(07-06) · `stream_portfolio_reader.py` (07-07)

**Schemas / data** (2): `schemas/stream_portfolio_envelope.schema.json` (07-01) ·
`schemas/stream_manifest.json` (07-01, the committed pinned full-SHA manifest per D7-01)

**Document** (1): the prepared anchor-fragility recommendation (07-10 Task 1)

**Naming constraint — structural, not cosmetic.** Four Phase-5 gates glob bare `aa4_*` /
`test_aa4_*` with no phase scoping and will silently pull any new matching file into a closed,
byte-pinned golden artifact. Phase 6 established the precedent for avoiding this (`d8_closure_*`,
`tests/d8_closure_structural_map.py:26-35`). Every name above is `stream_*`/`test_stream_*`-stemmed
and was checked against those four globs and D5-16's eleven name markers. This cuts both ways: it
keeps the new files out of closed gates, and it means nothing existing gates them — which is why
`test_stream_phase_governance.py` exists.

No framework install is required — pytest 8.x and `jsonschema` are both present.

---

## Manual-Only Verifications

| Behavior | Task | Requirement | Why Manual | Test Instructions |
|----------|------|-------------|------------|-------------------|
| Anchor-fragility recommendation (D7-02) | **07-10-03** — `checkpoint:human-verify gate="blocking"`, plan `autonomous: false` | ADAPT-01 (reporting), REF-01 | The Ruby and C++ commits are unreachable from any ref, anchored only by the detached HEAD of the sibling worktree `C:/temp/hayes-rb0-benchmark`. The layer **reports** this and must never repair it — creating a tag or branch is a repository mutation, and this layer's identity is that it creates nothing. Whether to durably anchor the objects is a human's ruling, not an agent's. | Read the emitted recommendation. Confirm it names the fragility, names the action **not** taken, and rules on nothing. Do **not** create a ref. Per `CLAUDE.md` § Human checkpoints this gate is **never** auto-approvable regardless of `workflow.auto_advance`, is never satisfied by agent-authored text, and a partial ruling closes only the part ruled on. An agent may prepare this recommendation; it may not rule on it, and it may not record a ruling that was not given. If the checkpoint has not been performed, the correct record is that it has not been performed. |

All other phase behaviors have automated verification.

---

## Validation Sign-Off

Checked items were verified by `gsd-plan-checker` against the finalized 10-plan set on 2026-09-01.
Unchecked items are execution-time obligations and cannot be closed before the waves run.

- [x] All tasks have `<automated>` verify or Wave 0 dependencies — every `auto` task carries a
      concrete command
- [x] Sampling continuity: no 3 consecutive tasks without automated verify
- [x] Wave 0 covers all MISSING references — fully covered by plans 07-01/02/03
- [x] No watch-mode flags; no full-E2E suites
- [x] Feedback latency < 20s — full suite measured 16.94s
- [x] `nyquist_compliant: true` set in frontmatter
- [ ] Every negative control observed **red** before it is believed *(execution-time)*
- [ ] Full suite ≥ 778 passing at phase gate *(execution-time)*
- [ ] Task 07-10-03 blocking human checkpoint performed by the developer *(execution-time; not
      agent-satisfiable)*

**Approval:** pending — no developer sign-off has been given. The checks above record an agent
verification only, which is not a ruling.
