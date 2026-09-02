---
phase: 8
slug: identity-preservation-non-substitution
status: verified
threats_open: 0
asvs_level: 1
created: 2026-09-02
updated: 2026-09-02
---

# Phase 8 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

This audit verifies, by reading the current tree (post code-review, post 14-commit fix cycle
`bc7c812b7d`..`618a5a43a7`), that every threat row's named enforcing check exists and fires. It does
not accept `08-XX-SUMMARY.md`'s "Threat Model Resolution" tables as evidence on their own — every row
below was independently re-derived: named tests were grepped for and located by line number, schema
constraints were read from `schemas/stream_portfolio_envelope.schema.json`, and several were executed
directly with `./.venv/Scripts/python.exe` (never the full suite; targeted files/`-k` filters only,
per the project's standing instruction that the full 1048-test suite was already run green in
`08-REVIEW-FIX.md`).

`08-XX-SUMMARY.md` files in this phase carry no `## Threat Flags` section (this project's SUMMARY
template uses `## Threat Model Resolution` instead); its rows were cross-checked against the register
below and introduce no unmapped attack surface — see § Unregistered Flags.

---

## Trust Boundaries

| Boundary | Description |
|----------|-------------|
| pinned git object → pure adapter | Each stream's record content crosses here; the adapter transcribes and never derives |
| adapter constant ↔ manifest | Independently-written copies of the same identity/citation pairs; divergence must fail rather than pass quietly |
| envelope → schema validator | The envelope's shape contract; an omitted or mis-stated identity entry must be rejected |
| adapter code → envelope | The only place cross-stream contamination can enter |
| envelope → reader | Where the provenance binding fires; a failing envelope must stop the run |
| three envelopes → any consumer | The three streams must stay separately attributable; no aggregate is constructed in this phase |
| claim → predicate | Untrusted input: a claim declares its own authority stream and may declare it wrongly |
| layer runtime → this repository's git | Where a write would occur if one occurred |
| layer runtime → the filesystem | The reader reads `schemas/stream_manifest.json` from disk |
| this phase's own plan documents → the sibling-worktree hazard (T-1-28) | Every command a plan instructs a reader to run must be bound to `./.venv/Scripts/python.exe` |

---

## Threat Register

61 `mitigate` rows + 6 `accept` rows = 67 numbered (`T-8-01`..`T-8-67`) across 08-01 through 08-07,
plus one recurring `T-8-SC` (supply-chain / no-package-installed) accept row per plan, not counted in
the 67 (identical disposition and rationale in every plan; verified once, see § Accepted Risks Log).

### 08-01 — CPP3 divergence repair (5 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-01 | Repudiation | mitigate | CLOSED | `tests/test_stream_adapter_cpp3.py:699 test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` — present, exercises `declared_fields` |
| T-8-02 | Tampering | mitigate | CLOSED | `tests/test_stream_adapter_cpp3.py:680 test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges` — present |
| T-8-03 | Tampering | mitigate | CLOSED | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — re-run by this audit, exit 0 |
| T-8-04 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | `tests/test_stream_phase_governance.py:593 test_no_phase_eight_plan_invokes_a_bare_python` and `:614 test_every_phase_eight_plan_contributes_at_least_one_bound_invocation`, scoped via `_PHASE_EIGHT_DIR`/`_PHASE_EIGHT_PLAN_GLOB`/`_PHASE_EIGHT_EXPECTED_PLAN_COUNT=7`; both re-run by this audit, 2 passed. See § Re-Audit 2026-09-02 |
| T-8-05 | Information disclosure | accept | CLOSED | Rationale recorded in register; `test_no_phase_seven_file_carries_the_cpp3_approver_identifier` re-confirmed present and green |

### 08-02 — Schema `identity` field + adapter wiring (9 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-06 | Tampering | mitigate | CLOSED | `tests/test_stream_portfolio_envelope_schema.py` (28 passed, re-run by this audit); every adapter test ends in `_validator().validate(envelope)` |
| T-8-07 | Spoofing | mitigate | CLOSED | `identity_entry`'s `allOf` clauses at `schemas/stream_portfolio_envelope.schema.json:252-303`; negative controls `test_a_not_declared_identity_entry_with_a_non_null_value_is_rejected` (line 229), `..._declared_by_is_rejected` (line 238), plus WR-06/WR-07 additions `..._field_path_is_rejected` (line 247), `test_a_declared_null_identity_entry_with_a_non_null_value_is_rejected` (line 261) — all present |
| T-8-08 | Spoofing | mitigate | CLOSED | Root `allOf` `minItems:5, maxItems:5` at schema line 115-116 plus CR-04's five `contains`/`minContains:1`/`maxContains:1` arms (`identity_covering_the_five_kinds`, lines 112-141); negative controls at lines 308, 315, 326 present |
| T-8-09 | Tampering | mitigate | CLOSED | `test_the_identity_sources_match_the_manifest_identity_block` present in all three adapter test files (aa4:164, ruby:219, cpp3:210) |
| T-8-10 | Information disclosure | mitigate | CLOSED | `test_no_phase_seven_file_carries_the_cpp3_approver_identifier` present; WR-04 fix widened its sweep to include Phase 8's own docs (`_STREAM_PHASE_DOC_DIRS`, confirmed in tree) — strengthens, does not weaken, this row |
| T-8-11 | Repudiation | mitigate | CLOSED | `tests/test_aa4_suite_coverage.py` present (`test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name` etc.); plan-time diff claim is historical and not independently re-checkable, but the coverage gate that would catch a future violation exists and is green |
| T-8-12 | Tampering | mitigate | CLOSED | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — re-run by this audit, exit 0 |
| T-8-13 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | Same gate as T-8-04, per-file coverage confirms `08-02-PLAN.md` reached. See § Re-Audit 2026-09-02 |
| T-8-14 | Elevation of privilege | accept | CLOSED | Rationale recorded; `read_all_streams` confirmed to return `tuple[dict, ...]` (line 315), never a merged object |

### 08-03 — Independent comparison legs (8 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-15 | Repudiation | mitigate | CLOSED | Exact count assertions present in all three adapter test files (grepped; literal counts confirmed by 08-VERIFICATION.md's independent re-run, 92 passed) |
| T-8-16 | Spoofing | mitigate | CLOSED | `_independent_walk` defined in all three test files (aa4:237, ruby:283, cpp3:279); `_walk_dotted_field` occurs **0** times in all three — confirmed by this audit's own grep, not cited from SUMMARY |
| T-8-17 | Tampering | mitigate | CLOSED | `test_every_declared_identity_value_sits_in_a_blob_whose_hash_the_envelope_records` present in all three (aa4:299, ruby:342, cpp3:340) |
| T-8-18 | Information disclosure | mitigate | CLOSED | `test_the_reviewer_identity_is_verified_without_writing_its_value` present (cpp3:384); paired with the governance sweep (T-8-10) |
| T-8-19 | Spoofing | mitigate | CLOSED | `test_the_identity_presence_classes_match_the_measured_record` present in all three (aa4:328, ruby:373, cpp3:370) |
| T-8-20 | Tampering | mitigate | CLOSED | `git status --porcelain --  src/hayes_verify schemas tests` shows no modified tracked paths (re-confirmed by this audit at the whole-phase level, § Worktree Integrity below) |
| T-8-21 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | Same gate as T-8-04, per-file coverage confirms `08-03-PLAN.md` reached. See § Re-Audit 2026-09-02 |
| T-8-22 | Denial of service | accept | CLOSED | Rationale recorded ("no test in this plan uses `tmp_path`; carried to 08-07's register") |

### 08-04 — Provenance binding at reader runtime (11 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-23 | Spoofing | mitigate | CLOSED | `_verify_envelope_provenance`'s `declared_by` membership check (`stream_portfolio_reader.py:191-196`); `test_the_artifact_declaring_variant_raises_a_provenance_error` present (line 716) |
| T-8-24 | Spoofing | mitigate | CLOSED | Reason-code-prefix check (lines 198-206); `test_the_reason_code_emitting_variant_raises_a_provenance_error` present (line 723) |
| T-8-25 | Spoofing | mitigate | CLOSED | `stream_id` membership check (lines 154-159); `test_the_stream_id_claiming_variant_raises_a_provenance_error` present (line 730) |
| T-8-26 | Repudiation | mitigate | CLOSED | `test_the_uncontaminated_reader_raises_no_provenance_error` present (line 782), positive control |
| T-8-27 | Tampering | mitigate | CLOSED | `_verify_envelope_provenance` called at both `read_stream` (line 311) and `read_all_streams` (line 353); `test_a_single_stream_read_is_also_provenance_checked` present (line 790) |
| T-8-28 | Tampering | mitigate | CLOSED | `_collapse_offenders` (line 800), `test_the_three_streams_do_not_collapse_onto_one_vocabulary` (line 863), `test_the_collapse_detector_fires_on_a_synthetic_collapsed_trio` (line 892) — all present |
| T-8-29 | Repudiation | mitigate | CLOSED | `str`-instance scoping documented and exercised in `_collapse_offenders`; the real-trio test at line 863 would fail if scoping admitted non-strings |
| T-8-30 | Tampering | mitigate | CLOSED | `git status --porcelain -- src/hayes_verify/stream_adapter_ruby.py` — re-run by this audit, no output |
| T-8-31 | Elevation of privilege | mitigate | CLOSED | `read_all_streams` return type confirmed `tuple[dict, ...]` (line 315), built from a `STREAM_IDS` generator — no combined object constructed |
| T-8-32 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | Same gate as T-8-04, per-file coverage confirms `08-04-PLAN.md` reached. See § Re-Audit 2026-09-02 |
| T-8-33 | Information disclosure | mitigate | CLOSED | Neither `stream_portfolio_reader.py` nor its test file writes the CPP3 approver value; governance sweep (T-8-10) covers both by stem |

### 08-05 — No-arithmetic gate (10 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-34 | Tampering | mitigate | CLOSED | `test_no_pure_stream_module_derives_a_value_by_arithmetic` (line 956) and `test_every_transcribed_entry_value_is_carried_not_computed` (line 985) present; re-run by this audit — 6 passed under `-k "arithmetic or transcribed or vacuous"` |
| T-8-35 | Repudiation | mitigate | CLOSED | `test_the_arithmetic_visitor_fires_on_synthetic_offenders` present (line 808) |
| T-8-36 | Repudiation | mitigate | CLOSED | `test_the_pure_stream_module_surface_is_not_vacuous` present (line 916), asserts three named members present and two exempt modules absent |
| T-8-37 | Tampering | mitigate | CLOSED | `_ARITHMETIC_EXEMPTIONS` equality assertion at line 976 (`findings == _ARITHMETIC_EXEMPTIONS`), not containment |
| T-8-38 | Tampering | mitigate | CLOSED | Historical RED observation, recorded in `08-05-SUMMARY.md`; the exclusion map (`_IMPURE_MODULES_EXEMPT_FROM_THE_ARITHMETIC_GATE`) confirmed present and narrowly scoped in current tree |
| T-8-39 | Spoofing | mitigate | CLOSED | `_derive_pure_stream_module_surface` (line 901) walks the tree (`rglob("*.py")`, stem-prefix filter) rather than an enumerated list — confirmed by reading the function; independently confirmed to discover `stream_identity_authority.py` (this audit ran the derivation logic directly) |
| T-8-40 | Repudiation | mitigate | CLOSED | `_FORBIDDEN_DERIVATION_CALLEES` present (line 701), resolved via `ast.Attribute`; driven by `test_the_arithmetic_visitor_fires_on_synthetic_offenders` |
| T-8-41 | Denial of service | accept | CLOSED | Rationale recorded (`len`/`sorted` deliberately outside the forbidden-callee set, with reasoning in the constant's own comment) |
| T-8-42 | Tampering | mitigate | CLOSED | `git status --porcelain src/hayes_verify/` — clean, re-confirmed at whole-phase level |
| T-8-43 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | Same gate as T-8-04, per-file coverage confirms `08-05-PLAN.md` reached. See § Re-Audit 2026-09-02 |

### 08-06 — Authority-substitution predicate (12 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-44 | Spoofing | mitigate | CLOSED | `evaluate_claim` check 3 present; `test_a_claim_resting_on_rb6g18s_aa4_assertion_as_aa4_authority_is_refused` present (line 361), run live against the real Ruby envelope |
| T-8-45 | Spoofing | mitigate | CLOSED | `evaluate_claim` check 4 present; fixture-only arm tests present |
| T-8-46 | Tampering | mitigate | CLOSED | `derive_authority_stream`'s three-signal agreement rule (lines 117-160) returns `None` on disagreement; `test_an_envelope_whose_three_signals_disagree_has_no_derivable_authority` present (line 208) |
| T-8-47 | Repudiation | mitigate | CLOSED | `test_the_fixture_only_arms_are_capable_of_firing` (line 323) and `test_the_canonical_refusal_is_not_produced_by_a_permissive_predicate` (line 428) both present |
| T-8-48 | Repudiation | mitigate | CLOSED | `test_neither_cpp3_nor_aa4_declares_a_cross_stream_assertion_today` present (line 337) |
| T-8-49 | Elevation of privilege | mitigate | CLOSED | `test_stream_identity_authority_import_closure_is_allowlisted` (`tests/test_stream_adapters_purity.py:96`) using `assert_pure` verbatim; guarded by `test_the_helpers_are_imported_not_copied` (line 57) |
| T-8-50 | Tampering | mitigate | CLOSED | `test_the_stream_tables_match_the_adapters` present (line 159) |
| T-8-51 | Elevation of privilege | mitigate | CLOSED | `test_the_same_assertion_claimed_as_ruby_authority_is_upheld` present (line 415) |
| T-8-52 | Elevation of privilege | accept | CLOSED | Rationale recorded; `Verdict` confirmed scoped to one claim/one envelope, no portfolio field |
| T-8-53 | Tampering | mitigate | CLOSED | `_derive_pure_stream_module_surface`'s tree-walk (T-8-39) independently confirmed by this audit to discover `stream_identity_authority.py`; `test_no_pure_stream_module_derives_a_value_by_arithmetic` therefore covers it. **Caveat:** `test_the_pure_stream_module_surface_is_not_vacuous` does not itself assert this module's membership (08-REVIEW.md IN-02, disclosed, deliberately left as an Info-level, out-of-fix-scope finding) — the arithmetic gate itself is unaffected and was independently re-run green by this audit |
| T-8-54 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | Same gate as T-8-04, per-file coverage confirms `08-06-PLAN.md` reached. See § Re-Audit 2026-09-02 |
| T-8-55 | Tampering | mitigate | CLOSED | `git status --porcelain src/hayes_verify/stream_adapter_ruby.py` — clean, re-confirmed |

### 08-07 — Mutation proof (12 rows)

| Threat ID | Category | Disposition | Status | Evidence |
|---|---|---|---|---|
| T-8-56 | Tampering | mitigate | CLOSED | `test_a_full_layer_run_leaves_every_one_of_the_eighteen_objects_byte_identical` (line 318); `test_the_comparator_reports_a_mutated_blob_in_a_scratch_repository` (line 251) — both present |
| T-8-57 | Tampering | mitigate | CLOSED | `test_a_full_layer_run_creates_no_ref_and_no_working_tree_change` (line 364); `test_the_attestation_reports_a_created_ref_in_a_scratch_repository` (line 286) — both present |
| T-8-58 | Tampering | mitigate | CLOSED | `test_the_attestation_reports_a_created_untracked_file_in_a_scratch_repository` present (line 301) |
| T-8-59 | Elevation of privilege | mitigate | CLOSED | `test_the_git_verb_allowlist_admits_no_write_verb` (line 425); `_WRITE_GIT_VERBS` counted at exactly 22 entries by this audit; `ALLOWED_GIT_VERBS` confirmed disjoint |
| T-8-60 | Repudiation | mitigate | CLOSED | `_compare` (line 184) vacuity control recorded in `08-07-SUMMARY.md`; function present in current tree |
| T-8-61 | Repudiation | mitigate | CLOSED | `test_the_object_enumeration_is_the_full_eighteen` present (line 88) |
| T-8-62 | Repudiation | mitigate | CLOSED | `test_the_two_ref02_legs_fail_differently` present (line 452); read in full — genuine `ast`-based self-inspection confirming the two named functions are independent |
| T-8-63 | Tampering | mitigate | CLOSED | `_scratch_repository` (line 221) asserts `repository_root_confirmed(root) is True` (line 244) before any mutation; `git status --porcelain` re-confirmed clean at whole-phase level |
| T-8-64 | Denial of service | accept | CLOSED | Rationale recorded (cannot fix here; `pyproject.toml` pinned under D-01; operational mitigation — sequential waves) |
| T-8-65 | Information disclosure | mitigate | CLOSED | `_assembled_scratch_author_email` (line 214) assembles from fragments under the `.invalid` TLD; `tests/test_aa4_suite_credential_sweep.py` present and covers untracked/temp paths |
| T-8-66 | Spoofing | mitigate | CLOSED (2026-09-02 re-audit) | Same gate as T-8-04, per-file coverage confirms `08-07-PLAN.md` reached. See § Re-Audit 2026-09-02. **Caveat carried forward:** this row's mitigation text also claims the gate "now sweeps the new file too" (i.e. `tests/test_stream_mutation_proof.py`) — the interpreter-binding gate scans only `08-*-PLAN.md` documents for bare `python` invocation text, never source/test files, so it does not and cannot perform that sweep; the claim still appears to conflate this gate with the unrelated `_PHASE_SANCTIONED_IMPORTS`/network-import gate (T-8-67's actual mechanism). This does not reopen T-8-66 — the threat this row actually registers is bare `python` in plan 08-07's own commands, which the new gate does enforce for `08-07-PLAN.md` specifically — but the stray claim remains inaccurate prose and should be corrected if this row's cell is ever edited again |
| T-8-67 | Elevation of privilege | mitigate | CLOSED | `_PHASE_SANCTIONED_IMPORTS` present (`tests/test_stream_phase_governance.py:90`); `test_the_provider_is_the_only_phase_seven_module_importing_a_network_capable_module` present (line 141), equality-checked (not containment) |

---

## Open

None. The single open item from the 2026-09-02 audit (below, preserved for record) is resolved — see
§ Re-Audit 2026-09-02.

### [RESOLVED 2026-09-02] The "Bare python (T-1-28)" mitigation was not enforced for this phase's own plan documents

**Threats affected:** T-8-04, T-8-13, T-8-21, T-8-32, T-8-43, T-8-54, T-8-66 (7 of 61 `mitigate` rows,
one per plan).

**Claimed mitigation (each row, materially identical):** "Every command in this plan is
`./.venv/Scripts/python.exe`; the shipped Phase-7 interpreter-binding gate inside
`tests/test_stream_phase_governance.py` is run in Task N's sweep."

**What existed in the tree at the time this finding was raised:** `tests/test_stream_phase_governance.py:504
test_no_phase_seven_plan_invokes_a_bare_python` was real, present, and green. Its subject set,
however, was hard-scoped:

```
tests/test_stream_phase_governance.py:472  _PHASE_SEVEN_DIR = REPO_ROOT / ".planning" / "phases" / "07-stream-evidence-readers"
tests/test_stream_phase_governance.py:473  _PLAN_GLOB = "07-*-PLAN.md"
```

This gate scanned exactly Phase 7's ten `07-*-PLAN.md` documents for bare `python` invocations. It was
itself a scoped copy of `tests/test_d8_closure_interpreter_binding.py`'s gate, which scans Phase 6's
`06-*-PLAN.md` documents (`PHASE_DIR = ".../06-d8-gate-closure"`). At the time, only these two files
existed, covering Phases 6 and 7 respectively. **No gate anywhere in the tree scanned
`08-*-PLAN.md` for a bare `python` invocation.**

Re-running "the shipped Phase-7 interpreter-binding gate" during Phase 8's own tasks re-confirmed only
that Phase 7's documents had not regressed — a fact unrelated to whether Phase 8's own plan text or
executed commands used the bound interpreter. This was the exact shape CLAUDE.md's threat-model rule
describes: a named gate is cited, the gate genuinely exists and genuinely passes, but it does not
cover the surface the row claims it covers.

**The invariant happened to hold at the time.** The prior audit independently grepped all seven
`08-*-PLAN.md` files for bare `python ` invocations and found zero. Per CLAUDE.md: *"A row whose
mitigation text describes an intention with no named, existing enforcing check is OPEN, not closed —
even if the invariant holds today."* The invariant holding was not the mitigation; a gate that would
catch its violation is — and commit `2227e9f300` subsequently wrote that gate. See
§ Re-Audit 2026-09-02.

---

## Re-Audit 2026-09-02

Scope: only the seven previously-OPEN rows (T-8-04, T-8-13, T-8-21, T-8-32, T-8-43, T-8-54, T-8-66).
The other 60 rows were not re-verified and are unchanged from the 2026-09-02 initial audit above.
Trigger: commit `2227e9f300` ("test(08): scope the interpreter-binding gate to Phase 8's own
plans"), reported to add a Phase-8-scoped copy of the interpreter-binding gate in
`tests/test_stream_phase_governance.py`. Per this repository's standing rule, the commit message's
claim is not itself evidence; the tree was independently checked.

**1. The named tests exist, are not skipped, and pass.**
`tests/test_stream_phase_governance.py:593 test_no_phase_eight_plan_invokes_a_bare_python` and
`:614 test_every_phase_eight_plan_contributes_at_least_one_bound_invocation` are both present. Run
directly (targeted, not the full suite):

```
$ ./.venv/Scripts/python.exe -m pytest tests/test_stream_phase_governance.py -k "phase_eight" -v
tests/test_stream_phase_governance.py::test_no_phase_eight_plan_invokes_a_bare_python PASSED
tests/test_stream_phase_governance.py::test_every_phase_eight_plan_contributes_at_least_one_bound_invocation PASSED
2 passed, 15 deselected in 0.45s
```

Neither test carries a `@pytest.mark.skip`/`skipif`/`xfail` marker (confirmed by reading the
function bodies at lines 593-611 and 614-633).

**2. Scoped to Phase 8, not a widened Phase-7 gate.** Confirmed by reading
`tests/test_stream_phase_governance.py:560-562`:

```
_PHASE_EIGHT_DIR = REPO_ROOT / ".planning" / "phases" / "08-identity-preservation-non-substitution"
_PHASE_EIGHT_PLAN_GLOB = "08-*-PLAN.md"
_PHASE_EIGHT_EXPECTED_PLAN_COUNT = 7
```

These are declared separately from, and do not modify, `_PHASE_SEVEN_DIR` / `_PLAN_GLOB` /
`_EXPECTED_PLAN_COUNT` (lines 472-474) or Phase 6's constants in
`test_d8_closure_interpreter_binding.py`.

**3. Non-vacuous — the crux check.**
- **Input-set guard raises, does not pass, on a short/empty glob.** `_phase_eight_plan_files`
  (line 565) raises `AssertionError` if `len(plans) != 7`, before any scan runs — a missing or
  shrunken plan set cannot pass silently.
- **`bound` pre-assertion.** `test_no_phase_eight_plan_invokes_a_bare_python` asserts
  `bound` (the list of bound invocations) is non-empty *before* asserting `offenders` is empty
  (lines 601-606) — a scanner reaching nothing fails on the pre-assertion rather than passing
  vacuously on the offender check.
- **Per-file coverage asserted.** `test_every_phase_eight_plan_contributes_at_least_one_bound_
  invocation` (line 614) computes a per-plan bound-invocation count and asserts `unreached` is
  empty — one deeply-read plan cannot satisfy the sweep for all seven; each of the seven
  `08-*-PLAN.md` files must individually contribute at least one bound invocation.
- **Restoration confirmed independently.** This audit checked `08-01-PLAN.md` against HEAD
  (`git diff --quiet` exit 0, no `git status --porcelain` output) and confirmed no bare `python `
  invocation is present in the file today (`grep -n "python"` shows every occurrence is either
  prose naming `./.venv/Scripts/python.exe`/bare `python` or a `./.venv/Scripts/python.exe`-bound
  command). This audit additionally performed its own independent RED/GREEN cycle rather than
  relying on the orchestrator's report alone: induced a bare `python` at
  `08-01-PLAN.md:132` (replacing `./.venv/Scripts/python.exe` with `python` in one `<automated>`
  verify command), re-ran `test_no_phase_eight_plan_invokes_a_bare_python`, observed it fail and
  name the exact offender (`08-01-PLAN.md:132: <automated>python -m pytest ...`), then restored the
  line via editor (never `git checkout --`, per the protected-worktree constraint) and confirmed
  byte-identical restoration by SHA-256
  (`fb0e060d5e247e0c8e8c9f6dc0295ea9e943db6bf84dbce1185be0be484244d7`, matching before and after)
  and `git diff --quiet -- .planning/phases/08-identity-preservation-non-substitution/08-01-PLAN.md`
  (exit 0). The two targeted tests were re-run green after restoration.

**4. Scanner imported, not copied.** `tests/test_stream_phase_governance.py:71-75` imports
`Invocation`, `_bare_python_invocations`, `_python_invocations` from
`test_d8_closure_interpreter_binding` by name; no local reimplementation of the scan logic exists in
the Phase 8 block (lines 560-633 contain only the scoping constants, the plan-file/invocation
helpers, and the two test functions — no `ast`/regex invocation-parsing logic of their own).

**Conclusion:** all four checks hold. The seven rows are CLOSED.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| AR-8-05 | T-8-05 | This plan touches neither `review_authorization.approver` nor its value; the CPP3-approver-identifier sweep (widened by WR-04 to cover Phase 8's own docs) re-confirms it | Plan author (08-01) | 2026-09-01 |
| AR-8-14 | T-8-14 | Nothing in plan 08-02 aggregates across streams; `read_all_streams` returns a three-tuple. Fusion risk is explicitly deferred to Phase 9 CERT-01 | Plan author (08-02) | 2026-09-01 |
| AR-8-22 | T-8-22 | No test in plan 08-03 uses `tmp_path`; the fixed-`--basetemp` collision risk is introduced in plan 08-07 and carried in that plan's own register (see T-8-64) | Plan author (08-03) | 2026-09-01 |
| AR-8-41 | T-8-41 | `len`/`sorted` are deliberately excluded from `_FORBIDDEN_DERIVATION_CALLEES` to avoid blocking legitimate cardinality/ordering code; the value-path visitor covers derivation expressed through ordering directly | Plan author (08-05) | 2026-09-01 |
| AR-8-52 | T-8-52 | `Verdict` is scoped to one claim against one envelope and carries no portfolio field; no aggregate is built in this phase. A portfolio-level verdict is Phase 9 CERT-01's scope | Plan author (08-06) | 2026-09-01 |
| AR-8-64 | T-8-64 | `pyproject.toml`'s fixed `--basetemp` cannot be changed under this phase's scope (D-01 pin). Mitigated operationally: the hazard is stated in the new file's own module docstring, and this repository's waves run strictly sequentially, so no two plans in this phase ran pytest concurrently | Plan author (08-07) | 2026-09-01 |
| AR-8-SC | T-8-SC (×7, one per plan) | No package is installed anywhere in this phase; `pyproject.toml` immutability is asserted by `git diff --quiet` in every plan that touches source. `08-RESEARCH.md` § Package Legitimacy Audit records no subject to audit | Plan authors (08-01..08-07) | 2026-09-01 |

*Accepted risks do not resurface in future audit runs.*

---

## Unregistered Flags

None. This project's SUMMARY.md template does not carry a `## Threat Flags` section (`## Threat Model
Resolution` is used instead, one row per register entry, checked against the register above). No new
attack surface without a threat mapping was found. The one genuinely new module introduced mid-phase
(`src/hayes_verify/stream_identity_authority.py`, added in plan 08-06 rather than pre-declared in
08-01) is fully covered by its own plan's threat rows (T-8-44..T-8-55) and is confirmed swept by the
arithmetic-derivation gate (T-8-39/T-8-53) and the purity gate (T-8-49).

The code review (`08-REVIEW.md`) found 4 Critical + 10 Warning defects not originally named as
threat-register rows — CR-01 (Ruby hash-vanish fail-open), CR-02 (Ruby citation-set completeness),
CR-03 (`stream_identity_authority`'s false never-raise claim), CR-04 (schema's unenforced five-kind
coverage), plus WR-01..WR-10. These were genuine implementation gaps discovered after plan-time
register authoring, not attack surface without a threat mapping — each maps directly onto an existing
`mitigate` row's intended protection (CR-01/CR-02 → T-8-09/T-8-15/T-8-23; CR-03 → T-8-44..T-8-51;
CR-04 → T-8-07/T-8-08). All 14 were fixed in commits `bc7c812b7d`..`618a5a43a7` and independently
re-verified present in the current tree by this audit (see per-row evidence above). The 4 Info-level
findings (IN-01..IN-04) remain open by design (out of `fix_scope: critical_warning`) and do not
correspond to any register row's disposition; IN-02 is cited as a caveat under T-8-53 above.

---

## Worktree Integrity (re-confirmed by this audit)

```
$ git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py
exit 0

$ git status --porcelain -- src/hayes_verify/stream_adapter_ruby.py src/hayes_verify/stream_portfolio_reader.py src/hayes_verify/stream_identity_authority.py
(no output)
```

No `git clean`, `git reset`, `git stash`, or `git checkout --` was run by this audit. No `ruff --fix`
and no repo-wide `ruff check` was run. All Python invocations in this audit used
`./.venv/Scripts/python.exe`.

**Re-audit 2026-09-02 addendum:** one temporary edit was made to
`.planning/phases/08-identity-preservation-non-substitution/08-01-PLAN.md` (a single bare `python`
induced at line 132, per § Re-Audit 2026-09-02 point 3) and reverted by editor before this audit
concluded. Confirmed restored byte-identical by SHA-256 and `git diff --quiet` (exit 0). No other
file outside `08-SECURITY.md` was modified by this audit.

```
$ git diff --quiet -- .planning/phases/08-identity-preservation-non-substitution/08-01-PLAN.md
exit 0
```

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-09-02 | 67 (+7 recurring T-8-SC) | 60 | 7 | Claude (gsd-security-auditor) |
| 2026-09-02 (re-audit) | 67 (+7 recurring T-8-SC) | 67 | 0 | Claude (gsd-security-auditor) — scope: T-8-04, T-8-13, T-8-21, T-8-32, T-8-43, T-8-54, T-8-66 only; other 60 rows not re-verified, carried forward unchanged |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer)
- [x] Accepted risks documented in Accepted Risks Log
- [x] `threats_open: 0` confirmed — all 7 previously-open rows closed by the Phase-8-scoped
      interpreter-binding gate (`tests/test_stream_phase_governance.py:593,614`), verified per
      § Re-Audit 2026-09-02
- [x] `status: verified` set in frontmatter

**Approval:** granted — 0 threats open. 67/67 `mitigate`/`accept` rows CLOSED across the two audit
passes; 6 `accept` rows CLOSED via Accepted Risks Log entries; the recurring `T-8-SC` accept row
CLOSED once for all seven plans (§ Accepted Risks Log, AR-8-SC).
