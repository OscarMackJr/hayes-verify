---
phase: 03
slug: real-evidence-acquisition
audited: 2026-08-31
threats_total: 63
threats_closed: 60
threats_accepted: 2
threats_open: 0
asvs_level: not-configured
status: secured
remediated: 2026-08-31
remediation_note: "T-3-56 closed by remediation after the audit — see § Remediation 2026-08-31.
  Commit 6f436695e5 adds tests/test_aa4_real_evidence_purity.py::
  test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half, a three-arm __doc__
  gate whose third arm asserts the claim is still factually true rather than merely still written.
  All three arms demonstrated firing. Suite 764 → 765 passed."
audit_mode: verify-only
register_authored_at_plan_time: true
suite_at_audit: "764 passed, 0 failed, 0 skipped"
open_threats: []
remediated_threats:
  - id: T-3-56
    category: Repudiation
    closed: 2026-08-31
    commit: 6f436695e5
    was: "`mitigate` row whose only enforcing artefact is a docstring requirement. No test, no
      schema constraint, no runnable command. The invariant held (verified by reading
      tests/test_aa4_real_evidence_purity.py:256-263 and by measuring that `read_text` is genuinely
      absent from FORBIDDEN_CALLS), but nothing in the tree would fail if it stopped holding. Same
      class as Phase 4's T-4-66."
    now: "tests/test_aa4_real_evidence_purity.py::
      test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half — asserts against
      __doc__ rather than file text, so a comment cannot satisfy it."
accepted_risks:
  - id: AR-01
    threat: T-3-10
    disposition_origin: "plan register (03-02-PLAN.md) — not created by this audit"
  - id: AR-02
    threat: T-3-17
    disposition_origin: "plan register (03-03-PLAN.md) — not created by this audit"
---

# Phase 03 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Register origin:** `register_authored_at_plan_time: true`. All eight `03-0N-PLAN.md` files carry a
parseable `<threat_model>` block. Extraction confirms **63 distinct `T-3-NN` rows, T-3-01 through
T-3-63, with no gaps** (verified by script against every plan's block; `T-3-18` and `T-3-25` each
appear in a second plan as a cross-reference, not as a duplicate row). **61 carry `mitigate`, 2 carry
`accept` (T-3-10, T-3-17).** This audit ran in **verify-only** mode: it confirms each `mitigate`
row's named enforcing check exists *and asserts what the row claims*. It did not scan for new
threats.

**Bar applied.** A row is CLOSED only when the named check exists in the tree *today* and the
assertion it makes is the assertion the row claims. A row naming a gate that exists nowhere is OPEN.
So is a row whose named test exists but asserts something adjacent, and so is a row whose named
control cannot fail in the direction the row says it guards. This is the failure class Phase 1
shipped three times (T-1-07, T-1-19, T-1-22) and that `CLAUDE.md` exists to stop.

**Interpreter binding (T-1-28).** Every command in this audit ran as `./.venv/Scripts/python.exe`.
Origin preflight: `hayes_verify.__file__` → `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`,
Python 3.12.10. No bare `python` was invoked.

---

## Verification Depth — stated, not implied

An audit that implies uniform depth across 63 threats is itself the failure mode this repository
exists to catch. Each row below carries a depth marker:

| Marker | Meaning |
|--------|---------|
| **D** | **Driven.** I executed the mechanism, re-ran the named command, or injected a synthetic regression against it this session and observed the outcome. Not inferred. |
| **R** | **Read.** I read the named check's body in full and confirmed the assertions it makes match the row's claim. Not executed in isolation. |
| **C** | **Cited + green.** The name resolves to a real `def` and it passed in the full-suite run. Body not read line-by-line. |

Counts: **D = 32**, **R = 31**, **C = 0**.

**C is zero, and that is a fact about Phase 3's size rather than about this audit's diligence.**
Phase 3's owned test surface is six files totalling ~2,700 lines; all six were read end to end
(`test_aa4_real_evidence.py` 981, `test_aa4_real_evidence_purity.py` 662, `test_aa4_evidence_contract.py`
296, `test_aa4_fixture_evidence_provider.py` 294, `test_aa4_real_evidence_checkpoint_record.py` 254,
`test_aa4_one_run_authorization_artifact.py` 215), plus the load-bearing regions of
`tests/test_aa4_governed_result_schema.py` and all of `src/hayes_verify/aa4_evidence_contract.py`
and the check/wrapper/entry-point regions of `src/hayes_verify/aa4_real_evidence.py`. No row was
resolved by citation alone.

**Nine synthetic regressions were injected in memory** (via scratchpad-only pytest plugins; no
worktree file was modified) to test whether the phase's controls actually discriminate. Results are
recorded per row and summarised in § Non-Vacuity Injection Results.

---

## Trust Boundaries

Consolidated from the eight plans' own `<threat_model>` trust-boundary tables (**33 distinct
entries**; the load-bearing ones are given here).

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| governance narrative → committed record | `AA4-BLUTO-ONE-RUN-002` existed only as Markdown prose. Transcribing it into a machine-read artefact is the whole point of plan 03-02 and the whole risk. | Grant metadata |
| absent attribution → invented attribution | `handoff.md:19` names a real person (`James O'Meara`, `jo2082`) **four lines above** the authorization window at `:23`. An agent filling `granted_to` would plausibly reach for it. Verified live this session. | Personal identifiers |
| missing key → null value → whitespace value | The D-11 conflation class. Phase 1 and Phase 2 each shipped an instance verification missed. | Field states |
| could not verify → verified and failed | An absent authorization reported as "expired", or a broken clock reported as "unexpired", satisfies the letter of a governed stop while inverting its meaning. | Reason codes |
| fixture grant → real grant | Phase 4 seals records carrying the authorization *id*, not the fixture path. Directory separation does not survive sealing. | Identifiers |
| frozen `contracts/` → Phase 3 read path | The freeze binds the schemas byte-for-byte. A drifted schema, or a local copy read instead, silently changes what "conformant" means. | Schema bytes |
| validator construction → validation meaning | Without `registry=`, `.validate()` *raises* rather than validates, and the negative control still passes. The `$ref` vacuity trap. | Validation verdicts |
| `ContractBundle` object → `validate_result` | The forbidden `wave2d_evaluation_result` schema sits one attribute access away on any `ContractBundle` handle. D3-13's whole reason for existing. | Capability handles |
| import closure → capability claim | `assert_pure` bounds the *import*, not the *capability*. A `Path`-accepting seam would leave the gate green while the module holds filesystem reach. **This is T-3-56's boundary — the one OPEN row.** | Capability handles |
| a check that always passes → a check | `promotion_boundary` would be vacuous without a synthetic offender. | Check verdicts |
| `Z` versus `+00:00` → an expiry verdict | `'Z'` (0x5A) sorts above `'+'` (0x2B), so identical instants compare wrongly across formats. | Timestamps |
| provider exception → ungoverned crash | D-05 requires every governance outcome to be a returned dict, never a raised exception. | Control flow |
| per-check verdict → assessment result | `checks[].verdict` is `PASS`/`FAIL`. Entering `wave2d_evaluation_result` structurally *forces* an inferred verdict. | State vocabulary |
| static-only surface → EMS authoritative set | `AUTHORITY.md:16`. The boundary EVIDENCE-05 exists to hold. | Evidence records |
| agent-authored text → a human ruling | The boundary Phase 1 crossed. An agent may recommend; it may not rule. **Phase 3's D3-29 checkpoint was genuinely performed — see below.** | Checkpoint records |
| a hand-written file list → the real tree | T-2-43: an enumeration compared to itself cannot detect an omission, and it materialised in Phase 2. | File surface |
| named mitigation → existing check | `CLAUDE.md`'s central rule. This document is the check on that boundary. | Mitigation claims |
| phase work → protected Wave 2D worktree | Seven modified tracked and ~249 untracked paths of unrelated user work share this tree (T-1-11). | Tracked/untracked paths |
| interpreter `sys.path` → test evidence | `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter (T-1-28). Measured, not hypothetical. | Module resolution |

---

## Threat Register

63 rows across eight plans. **60 closed, 2 accepted, 1 open.**

### Plan 03-01 — governed-envelope check-enum widening (8 → 13)

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-01 | Tampering | the widening silently changing something other than the check enum | **Named check renamed out from under the row — see Caveat C-1.** Substance verified on the successor `tests/test_aa4_governed_result_schema.py:201` `::test_phase_one_to_three_check_names_survive_the_phase_four_widening`, which pins `enum[:13]` **in order** (:215-229) — the exact thirteen values Phase 3 shipped — plus per-phase subset assertions (:245-247). Driven live: `state` enum `["READY_STATIC","BLOCKED"]`, `verdict` enum `["PASS","FAIL"]`, `$defs.provenance.properties` exactly the five governed keys with `additionalProperties: false`. Continuous pins for those three exist and are stronger than the row's one-time commands: `:125` `::test_schema_rejects_malformed_record[_mutate_state_ready]` (state `"READY"` → "is not one of") and `:131` `::test_schema_rejects_unlisted_provenance_key` | D | closed |
| T-3-02 | Repudiation | the widening asserted non-regressing without a check that could fail | Same successor. The row's specific claim — "asserts both earlier phases' name sets are still subsets, so a regression fails **by name in this plan's own file**" — is met exactly at `:245-247` (Phase 1, Phase 2, Phase 3, three separate subset assertions), in `tests/test_aa4_governed_result_schema.py`, the file plan 03-01 owns. **See Caveat C-1** | R | closed |
| T-3-03 | Repudiation | an unmeasured baseline making regression accounting unfalsifiable | `03-01-SUMMARY.md:17,63,92,94` records the pre-edit baseline as a **measured number** (`312 passed`, matched against D3-30's recorded `312 passed in 3.36s` at HEAD `54180a452b`) and post-edit `314 passed, 0 failed, 0 errors` — satisfying the row's "≥ 314" floor. Named command `./.venv/Scripts/python.exe -m pytest -q` re-run this session: **764 passed, 0 failed, 0 skipped** | D | closed |
| T-3-04 | Elevation of Privilege | a new enum value admitting a PASS/FAIL assessment verdict (EVIDENCE-03) | Driven: `state` enum is still exactly `["READY_STATIC","BLOCKED"]`; the five added values sit at enum positions 8-12 as `checks[].check` **names**; `verdict` remains the per-check `["PASS","FAIL"]`. `tests/test_aa4_real_evidence_purity.py:527` `::test_phase_three_emits_no_evaluation_result` sweeps the derived surface (three arms, floor `>= 5` files) and `tests/test_aa4_real_evidence.py:971` `::test_no_envelope_carries_an_evaluation_result_shape` sweeps every produced envelope across ten scenarios. **Naming slip only:** the row calls that test "Gate B-1"; Gate B-1 is its neighbour `::test_no_phase_three_file_reaches_a_promotion_surface`. Both exist and both pass | D | closed |

### Plan 03-02 — the committed one-run authorization substrate

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-05 | Spoofing | `granted_to` — an invented attribution about a named individual | `tests/test_aa4_one_run_authorization_artifact.py:98` `::test_committed_authorization_grantee_is_null_and_carries_no_personal_identifier` — `granted_to is None` and `granted_by is None` by identity, never truthiness (:101-102); whole-file sweep for `jo2082` / `Meara` / `James O` / `@` (:104-106); synthetic `grantee_note` control at :110-114 that **calls `_contains_personal_identifier`**, the same predicate the real sweep calls, never a restatement | R | closed |
| T-3-06 | Repudiation | malformed collapsed into unattributable (the D-11 class) | `:117` `::test_absent_granted_to_key_and_explicit_null_are_distinguishable` — missing-key fixture: `"granted_to" not in missing` **and** the exact message `'granted_to' is a required property`; explicit-null fixture: `granted_to is None` **and** `errors == []`. Structural half: `schemas/aa4_one_run_authorization.schema.json` `required` includes `granted_to`, typed `["string","null"]` | R | closed |
| T-3-07 | Repudiation | activity inferred from the window rather than read from an explicit field | `:132` `::test_absent_status_key_is_rejected` (exact message). The positive case that gives it teeth: `authorization_synthetic_revoked_NOT_A_REAL_GRANT.json` (`status: "revoked"`, window open to 2099) drives `tests/test_aa4_real_evidence.py:355` `::test_revoked_authorization_is_not_active_even_with_an_open_window`, asserting `EVIDENCE_AUTHORIZATION_NOT_ACTIVE` present and `EXPIRED` absent — an inference-from-window implementation returns `READY_STATIC` and fails | R | closed |
| T-3-08 | Spoofing | a fixture authorization id mistaken for a real grant in a Phase 4 sealed record | `:141` `::test_fixture_authorizations_use_the_reserved_prefix_and_never_a_real_grant_id` (glob-derived, floor `>= 6`, synthetic `AA4-BLUTO-ONE-RUN-999` control **calling** `_fixture_is_offending`) and `:161` `::test_no_committed_artifact_outside_the_fixture_directory_uses_the_reserved_prefix` (four-directory walk, `schemas`/`contracts` floors, **both** `_FIXTURE_DIRS` entries proved to do real skip-work at `:211-212`, synthetic control at `:215`) | R | closed |
| T-3-09 | Tampering | the window silently normalised or mistranscribed during transfer from prose | `:88` `::test_committed_authorization_is_the_expired_002_window` — pins `window_start_utc == "2026-08-27T16:29:37Z"`, `window_end_utc == "2026-08-27T17:29:37Z"`, plus `status`, `consumed`, `record_kind`. **Driven:** `handoff.md:23` read live reads `2026-08-27T16:29:37Z` through `2026-08-27T17:29:37Z` — byte-identical, `Z` form preserved as the row requires | D | closed |
| **T-3-10** | **Repudiation** | **a timestamp-validity claim resting on `format: "date-time"`** | **ACCEPTED — see AR-01 in § Accepted Risks Log. Rationale re-measured this session and holds exactly** | **D** | **accepted** |
| T-3-11 | Elevation of Privilege | committing an authorization record read as issuing, reviving, or consuming one | `:88` pins `status == "expired"` and `consumed is False`. Behavioural half: `tests/test_aa4_real_evidence.py:369` `::test_expired_authorization_yields_blocked_never_a_verdict` drives the **real `CommittedAuthorizationSource`** and asserts `BLOCKED`, `primary_reason == EVIDENCE_AUTHORIZATION_EXPIRED`, no `result_state` key at any depth, no `"WARNING"` value, `state not in ("PASS","FAIL")` | R | closed |

### Plan 03-03 — the evidence-record validator over the frozen contracts schemas

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-12 | Repudiation | the `$ref` vacuity trap | `tests/test_aa4_evidence_contract.py:105` `::test_wellformed_record_validates_with_zero_errors` (asserts `== []`, not merely "did not raise") **and** `:110` `::test_naive_no_registry_form_is_the_trap_this_module_avoids` — `pytest.raises(Unresolvable, match="Unresolvable")`, the exact type, never a bare `Exception`, on the **same** record, with the registry-backed re-assertion at `:120` | R | closed |
| T-3-13 | Tampering | a parallel or drifted evidence schema masquerading as the frozen one | `:164` `::test_evidence_schema_matches_the_contract_freeze_pin` — both digests vs `contract_freeze.json` (:179-180) **and** vs the literal `<interfaces>` digests (:184-189), so a coordinated edit to schema *and* freeze still fails; resolved path asserted under `contracts/schemas/` (:195-197); one-byte inline control (:200-204). Plus `:220` `::test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle`, whose control **calls** `_is_forbidden_duplicate` three ways including a negative arm. **See Caveat C-4** on the floor set | D | closed |
| T-3-14 | Elevation of Privilege | the phase acquiring a handle on `validate_result` | `:278` `::test_module_does_not_import_contracts_or_any_first_party_module` — AST import targets (not substring), `offenders == set()`, synthetic `import hayes_verify.contracts` control (:286-287). Phase-wide half: `tests/test_aa4_real_evidence_purity.py:451` Gate B-1 forbids `validate_result` and `run_evaluation` as call/attribute names across the derived surface, with a three-armed control (:501-511) | R | closed |
| T-3-15 | Tampering | an edit under `contracts/`, breaking the hash freeze | Re-run this session: `git status --porcelain contracts/` → **empty**; `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` → `{"status": "PASS", "contract_count": 5, "errors": []}`, exit 0 (Gate B-2) | D | closed |
| T-3-16 | Tampering | `src/hayes_verify/contracts.py` modified, with eight importers downstream | Re-run this session: `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` → **exit 0** | D | closed |
| **T-3-17** | **Repudiation** | **a claim that the schema validates timestamp shape** | **ACCEPTED — see AR-02 in § Accepted Risks Log. Rationale re-measured this session and holds exactly; the required docstring statement is present at `src/hayes_verify/aa4_evidence_contract.py:36-42`** | **D** | **accepted** |
| T-3-18 | Tampering | path traversal out of the frozen bundle via a schema name argument | `:259` `::test_schema_path_outside_the_frozen_bundle_is_refused` — three payloads, each asserted to raise `SchemaPathOutsideContractsBundleError` **by that exact type**, plus a positive-reach control (:266-271). **Driven three ways this session:** (1) all three payloads genuinely *reach* the containment guard — none short-circuits at an earlier check, which is the exact defect Phase 4 found in T-4-19; (2) the guard is load-bearing — an injected regression comparing **unresolved** paths (the classic form of this bug) flips two of the three parametrizations red; (3) the positive reach returns 1362 bytes. Enforcing structure at `aa4_evidence_contract.py:92-107` resolves before containment-checking, before opening. **See Caveat C-5** | D | closed |

### Plan 03-04 — the impure fixture/provenance provider and its five zero-argument seams

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-19 | Elevation of Privilege | a seam typed `(path: Path)` (the CR-03 class) | `tests/test_aa4_fixture_evidence_provider.py:276` `::test_every_seam_call_signature_is_zero_argument` — asserts `["self"]` for all **five** `_SEAM_CLASSES` (:45-51) via `_call_signature_is_zero_argument`, and the inline `_OffendingSeam` control (`__call__(self, path)`) **calls the same predicate** (:284) rather than restating it. Named command re-run: `[['self'], ['self'], ['self'], ['self']]` for the four Protocols | R | closed |
| T-3-20 | Tampering | a record originating anywhere but a committed local fixture (EVIDENCE-06) | `:178` `::test_every_record_source_names_a_committed_file_in_the_fixture_directory` (`_source_is_offending` called by both the real loop and the `github:OscarMackJr/bluto` control). **Driven:** injecting a changed `FIXTURE_SOURCE_PREFIX` turns eight Phase 3 tests red including Gate F-3 | D | closed |
| T-3-21 | Information Disclosure | a network reach in "static" mode | `:287` `::test_provider_imports_nothing_network_capable` — `_network_capable_offenders` over AST import targets **and** dotted heads, covering the ten network modules plus three forbidden first-party targets; the `import subprocess` control calls the same predicate (:294) | R | closed |
| T-3-22 | Tampering | one shared provenance object failing one of the two schemas (D3-11) | `:138` `::test_every_record_carries_a_seven_key_contracts_provenance` — exact key-set equality **and** `contracts_provenance_errors(...) == []` per record, over a list first asserted non-empty (:140). `:148` `::test_governed_provenance_omits_repository_path_or_url` — exact five-key set **and** explicit key absence | R | closed |
| T-3-23 | Repudiation | a `Z` instant compared lexicographically against a `+00:00` one | `:257` `::test_normalize_utc_instant_maps_both_suffix_forms_to_one_value` — asserts `normalize(zulu) == normalize(offset) == offset`, **and states its own counterexample** (`zulu != offset` at :264, `ord("Z") > ord("+")` at :265), plus `None` for `""`, `"   "`, `"NOT-A-DATE"` and a truncated form. **Driven:** a pass-through normalizer flips this test red | D | closed |
| T-3-24 | Repudiation | a malformed input classified as a different state, or as a valid one | `:214` `::test_absent_and_unparsable_authorization_are_distinguishable` — absent: `authorization_present is False` **with** `parse_error is None`; unparsable: `present is True`, `authorization is None`, `parse_error` a non-empty string. `:229` `::test_malformed_fixture_is_classified_not_raised` — `records == []` and `read_error == "JSONDecodeError"`, with the confinement boundary explicitly redirected so the observed failure is the parse error and not a traversal refusal | R | closed |
| T-3-25 | Tampering | a fixture path escaping the evidence directory | `:188` `::test_fixture_path_outside_the_evidence_directory_is_refused` — `pytest.raises(FixturePathOutsideEvidenceDirectoryError)` by exact type at construction time, paired **in the same test** with a reach control that constructs an in-directory source and asserts `authorization_present is True`, so the refusal is proved against a case that succeeds | R | closed |
| T-3-26 | Elevation of Privilege | authority boundary — a record marked promoted, or a `wave2d_evaluation_result` constructed | Structural: an evidence record has thirteen keys under `additionalProperties: false` and `promotion_state` is not among them (proved by `tests/test_aa4_evidence_contract.py:142-144`, the `authorization_id` "Additional properties are not allowed" parametrization). Gates: `test_provider_imports_nothing_network_capable`, Gate B-1 `:451`, `::test_phase_three_emits_no_evaluation_result` `:527`, Gate B-2 PASS (re-run) | R | closed |
| T-3-27 | Tampering | widening the shared purity analyser's allowlists as a side effect | Re-run: `git diff --quiet -- tests/test_aa4_launcher_purity.py` → **exit 0**. Continuous half: `tests/test_aa4_real_evidence_purity.py:162` asserts `ALLOWED_IMPORTS == frozenset({"__future__","typing"})`; driven live, it is exactly that | D | closed |

### Plan 03-05 — the pure evidence-acquisition module

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-28 | Elevation of Privilege | an absent or unverifiable authorization treated as authorized | `tests/test_aa4_real_evidence.py:209` `::test_absent_authorization_is_a_tier_one_governed_stop` (asserts `BLOCKED`, its **own** code, and `EXPIRED`/`NOT_ACTIVE` absent) and `:369` `::test_expired_authorization_yields_blocked_never_a_verdict`. The unconditional-evaluation claim is pinned by `:747` `::test_every_check_verdict_is_recorded_including_passes`, which asserts all five checks are present in `CHECK_NAMES` order in **every** envelope. **Minor mis-citation:** the row credits "Gate F-1" with proving the module has no path around them; Gate F-1 is the import-closure gate and proves no such thing. The two named behavioural tests do | R | closed |
| T-3-29 | Repudiation | "could not verify" collapsed into "verified and failed" | Sixteen codes with three declared tiers, pinned by `:938` `::test_reason_vocabulary_is_internally_consistent` (uniqueness, `ALL_REASON_CODES == PRIMARY_REASON_PRECEDENCE` as sets, `getattr(module, code) == code`, tier-1 indices strictly below tier-2). Expiry-skip logic at `aa4_real_evidence.py:624-633`. Named tests all present: `:230`, `:304`, `:388`. **Driven:** a raising clock and an unparsable clock string yield **different** codes (`EVIDENCE_CLOCK_UNAVAILABLE` vs `EVIDENCE_CLOCK_MALFORMED`), confirmed by suite instrumentation and by re-running the named command | D | closed |
| T-3-30 | Repudiation | the derived `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` displacing its cause | `:725` `::test_acquisition_not_attempted_never_outranks_its_cause` — asserts the code present, all four dependent checks `FAIL` carrying it, `primary_reason != EVIDENCE_ACQUISITION_NOT_ATTEMPTED`, `primary_reason == EVIDENCE_AUTHORIZATION_EXPIRED`, **and** `PRIMARY_REASON_PRECEDENCE[-1] == EVIDENCE_ACQUISITION_NOT_ATTEMPTED`. All four assertions, not a disjunction | R | closed |
| T-3-31 | Repudiation | bare truthiness on a committed field | Module: explicit key-presence at `aa4_real_evidence.py:587` (`any(key not in record for key in _AUTHORIZATION_REQUIRED_KEYS)`) and `.strip()` at `:637`. Tests `:322` and `:338`. **Driven:** injecting bare truthiness for `granted_to` (so `"   "` reads as attributable) turns `::test_whitespace_only_grantee_is_unattributable` red — the CR-01 defect class is genuinely caught. `normalize_utc_instant(None)` → `None`, confirmed live | D | closed |
| T-3-32 | Repudiation | evidence assembled and withheld, reported as never attempted | `:704` `::test_fixture_provider_is_never_invoked_when_authorization_blocks` — counting seam, `blocked_calls == []`, `evidence_records == []`, `evidence_record_count == 0`, **plus** the positive control asserting the same counting seam is invoked exactly once on the active path (:720-722). The entry point does not call the seam at all when authorization blocks (`aa4_real_evidence.py:757-763`) | R | closed |
| T-3-33 | Elevation of Privilege | an inferred PASS/FAIL assessment verdict (EVIDENCE-03) | State derived solely as `"READY_STATIC" if not reasons else "BLOCKED"` (`:845`), no special-casing. `:906` `::test_every_governed_envelope_validates_against_the_shared_schema` exercises the `allOf`/`if`/`then` coupling over **ten** parametrized scenarios, so a silent-default record is invalid by construction. `:971` `::test_no_envelope_carries_an_evaluation_result_shape` over the same ten | R | closed |
| T-3-34 | Elevation of Privilege | promotion of evidence past the EMS boundary | **The preliminary "no persistent check" call on this row is corrected — the check is persistent.** `:801` `::test_promotion_marker_in_a_record_is_refused` drives **all three** forbidden keys (`promotion_state`, `promoted`, `authoritative`) through the real entry point, asserting `EVIDENCE_PROMOTION_MARKER_PRESENT` and `BLOCKED` for each, **plus** the passing control on real fixture records (:812-816). Suite instrumentation confirms `_check_promotion_boundary` actually emits its code during the run. Structural halves verified: `::test_promotion_state_const_rejects_both_other_vocabulary_values` (`test_aa4_real_evidence_purity.py:597`), Gate B-1, Gate B-2 PASS | D | closed |
| T-3-35 | Information Disclosure | any capability at all in the pure module | Gate F-1 `tests/test_aa4_real_evidence_purity.py:251` `::test_real_evidence_import_closure_is_allowlisted`, applying the **imported** `assert_pure` (identity-pinned at `:160-161`); driven live, `ALLOWED_IMPORTS == frozenset({'typing','__future__'})`. The row's own stated narrowing is honest and verified: `read_text` is genuinely **not** among the nine `FORBIDDEN_CALLS` (driven: `['__import__','breakpoint','compile','eval','exec','import_module','input','open','print']`), which is why the row correctly rests on the closure **together with** `::test_every_seam_call_signature_is_zero_argument`. Both exist and pass | D | closed |
| T-3-36 | Denial of Service | a provider exception escaping as an ungoverned crash | Named command (03-05 Task 2 `<verify>`) re-run verbatim this session — a raising and a non-dict authorization provider both return `(detail, code)` pairs, as do a malformed and a raising clock. **Measured and corrected — see Caveat C-2:** the command covers **two** of the four wrappers, not four. The other two were driven directly by this audit (fixture raise → `EVIDENCE_FIXTURE_PROVIDER_UNAVAILABLE`; provenance raise → `EVIDENCE_PROVENANCE_MALFORMED`; both non-dict paths likewise), and **all four** `except Exception` branches are continuously enforced today: injecting a no-catch regression into each of the three wrappers the command misses turns a named test red every time — `tests/test_aa4_suite_governed_stops.py`, a **Phase 5** file the row does not name | D | closed |
| T-3-37 | Repudiation | a shared reason code losing one check's evidence to last-write-wins | `aa4_real_evidence.py:507-514` uses `setdefault(code, {}).setdefault(check_name, ...)`. Named command re-run verbatim: prints `{'C': {'a': {'x': 1}, 'b': {'y': 2}}}`, and it **discriminates** — under a last-write-wins substitution the same command prints `{'C': {'b': {'y': 2}}}`. Real-path property driven: on the committed record, `detail['by_code']['EVIDENCE_ACQUISITION_NOT_ATTEMPTED']` carries all four contributing check names. **CLOSED on the named command, which is what `CLAUDE.md` route 3 admits — but see Caveat C-3, which is this audit's single most important measurement** | D | closed |

### Plan 03-06 — the behavioural fixture suite

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-38 | Repudiation | a suite that cannot detect a reason-code collapse | Every governed-stop test asserts its own code **and** names the codes that must be absent: `:209` (EXPIRED, NOT_ACTIVE absent), `:230` (EXPIRED, NOT_ACTIVE, UNATTRIBUTABLE absent), `:322` (MALFORMED, EXPIRED, NOT_ACTIVE absent), `:355` (EXPIRED absent). `:388` `::test_absent_and_expired_are_distinct_reason_codes` asserts the two differ **directly**, that neither appears in the other's code set, and that their precedence indices are ordered. No disjunctions anywhere in this file | R | closed |
| T-3-39 | Repudiation | a broken clock reported as unexpired, or a malformed record as expired | `:304` `::test_broken_clock_never_reports_unexpired` — three parametrizations (raising provider, non-string return, unparsable string), each asserting `BLOCKED`, its expected code, `EXPIRED` **absent**, and the `authorization` check verdict `FAIL`; run against the **active** fixture (the `_run` default), so a clock-ignoring implementation returns `READY_STATIC` and fails. `:230` covers both malformed fixtures | R | closed |
| T-3-40 | Repudiation | a whitespace-only committed field reading as present (CR-01 class) | `:338` `::test_whitespace_only_grantee_is_unattributable` — `granted_to="   "` on the otherwise-active fixture, asserting `BLOCKED` **and** `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`, with the CR-01 comment. **Driven: it is the only test that goes red under the bare-truthiness injection.** Timestamp half: `::test_pure_and_provider_normalizers_agree` parametrizes `""` and `"   "` among 22 values | D | closed |
| T-3-41 | Tampering | one shared provenance object satisfying neither schema properly | `:449` `::test_evidence_provenance_and_envelope_provenance_are_distinct_shapes` — **all four** directions asserted with the two specific measured messages: (a) record provenance passes contracts `== []`; (b) same object fails governed `$defs/provenance` with "Additional properties are not allowed" naming `repository_path_or_url`; (c) envelope provenance passes governed `== []`; (d) same object fails contracts with "'repository_path_or_url' is a required property". Non-vacuous by construction — one shared shape cannot satisfy (a) and (c) | R | closed |
| T-3-42 | Repudiation | the `$ref` vacuity trap at the suite level | `:480` `::test_records_validate_against_the_contracts_evidence_schema` — positive path `== []` over a list asserted non-empty twice (`_ready_static_envelope` at :421 and `assert records` at :485). `:490` `::test_contracts_validator_rejects_malformed_record` — **three specific messages**, never a bare exception | R | closed |
| T-3-43 | Repudiation | a naive lexicographic expiry comparison across the two suffix forms | `:561` `::test_timestamp_offset_form_does_not_change_the_verdict` — both forms × two clocks, asserting identical `state`, identical `primary_reason`, **and** identical code sets; the inside-window clock is pinned digit-for-digit onto the window's own start boundary, the one value where the hazard can flip a verdict. States its own counterexample at :602-605. **Driven: a pass-through normalizer turns this test red**, along with `::test_calendar_invalid_window_end_is_malformed_not_ready_static` and the provider-level normalizer test | D | closed |
| T-3-44 | Repudiation | evidence assembled and withheld, presented as never attempted | `:704` — counting seam, both directions: not called on the blocked path (:712), called **exactly once** on the active path (:722) | R | closed |
| T-3-45 | Repudiation | a check silently dropping out, or an always-passing check | `:747` `::test_every_check_verdict_is_recorded_including_passes` — over three scenarios: exactly five checks, `== list(CHECK_NAMES)` in order, exact key set per check, and the `authorization` verdict proved to take **both** `PASS` and `FAIL` across scenarios (:776-777). `:801` `::test_promotion_marker_in_a_record_is_refused` gives `promotion_boundary` its fail direction. Suite instrumentation confirms every one of the fifteen check-emitted reason codes is actually emitted during the run — **no dead branch of the T-4-19 shape exists in this module** | R | closed |
| T-3-46 | Elevation of Privilege | an inferred PASS/FAIL verdict reaching the envelope | `:971` `::test_no_envelope_carries_an_evaluation_result_shape` — over all ten scenarios: no `result_state` key **at any depth** (recursive `_contains_key`), `state in ("READY_STATIC","BLOCKED")`, `state not in ("PASS","FAIL","WARNING","NOT_EVALUATED")`. `:906` validates every scenario against the shared schema's `allOf`/`if`/`then` coupling | R | closed |
| T-3-47 | Repudiation | the check-name enum and `CHECK_NAMES` drifting apart | `:955` `::test_check_names_are_accepted_by_the_shared_schema_enum` — subset against the **on-disk** schema **and** the exact five-name tuple. Driven: the five names occupy enum positions 8-12, so the tuple is in schema order as the row claims. Schema-side mirror `tests/test_aa4_governed_result_schema.py:171` `::test_phase_three_check_names_validate` exists and additionally validates a full record built from those names | D | closed |
| T-3-48 | Tampering | a non-vacuity demonstration left un-restored | Re-run: `git diff --quiet -- src/hayes_verify/` → **exit 0** | D | closed |

### Plan 03-07 — the structural gates

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-49 | Repudiation | a `mitigate` row naming a gate in this file that was never written | `tests/test_aa4_real_evidence_purity.py:649` `::test_phase_three_gate_names_referenced_by_plan_threat_models_all_exist` — asserts all **nine** names in `_GATE_NAMES_CITED_BY_PLAN_THREAT_MODELS` are callable module attributes. Verified by script: all nine resolve, all nine are genuinely cited by plans 03-01…03-06, and **no tuple entry is uncited**. **See Caveat C-6** for the two cited-but-untupled names | D | closed |
| T-3-50 | Repudiation | a file-surface gate that cannot detect an omission (T-2-43) | `:168` `::test_phase_three_file_surface_is_derived_from_the_tree` — derives by name marker **and** fixture-directory membership, set equality with **both** difference directions named in the message (:197-202), and three non-vacuity floors (one per search dir at :207-210, `>= 8` under the fixture dir at :212). The row's own residual bound (hand-authored markers) is stated in the row and in the docstring | R | closed |
| T-3-51 | Tampering | a local copy of the analyser silently substituted | `:153` `::test_purity_analyser_is_the_launcher_gates_analyser` — `assert_pure.__module__` and `import_closure.__module__` both `"test_aa4_launcher_purity"`, plus `ALLOWED_IMPORTS == frozenset({"__future__","typing"})`. Driven live. `git diff --quiet -- tests/test_aa4_launcher_purity.py` exit 0 | D | closed |
| T-3-52 | Information Disclosure | a network reach anywhere in the phase surface | Gate F-1 `:251`; `:268` `::test_real_evidence_does_not_import_its_providers` (AST, synthetic control at :284-285); Gate F-2 `:304` `::test_phase_three_network_capable_imports_are_confined` — ten forbidden modules, floor `>= 5` files (:317), comparison on full target **and** dotted head (:322-323), four synthetic family controls (:329-332) | R | closed |
| T-3-53 | Tampering | a record fabricated rather than traced to a committed fixture | Gate F-3 `:335` `::test_every_record_source_is_a_declared_local_fixture` — declared set derived from the fixture directory by glob (floor `>= 2`), record list asserted non-empty, membership compared derived-set-contains-record-source, and the `github:` control **calls** `_is_offending_source`. **Driven: changing `FIXTURE_SOURCE_PREFIX` turns this gate red** | D | closed |
| T-3-54 | Elevation of Privilege | evidence promoted past the EMS boundary | Gate B-1 `:451` `::test_no_phase_three_file_reaches_a_promotion_surface` — five forbidden imports, nine forbidden call/attribute names, two forbidden literals, floor `>= 5`, and a **three-armed** synthetic control asserting each arm fires independently (:501-511). `:597` `::test_promotion_state_const_rejects_both_other_vocabulary_values` — the negative control that makes the frozen `const "NOT_PROMOTED"` citable at all, plus the positive `== []` and the vocabulary-set pin. Gate B-2 PASS re-run | R | closed |
| T-3-55 | Elevation of Privilege | a `wave2d_evaluation_result` constructed | `:527` `::test_phase_three_emits_no_evaluation_result` — three arms (string literal, `ast.Dict` key, forbidden schema filename), floor `>= 5`, synthetic `{'result_state': 'PASS'}` control at :570-571. The row claims exactly one control and exactly one exists. **See Caveat C-7** on the per-file literal-arm exclusion | R | closed |
| **T-3-56** | **Repudiation** | **a purity claim wider than what the analyser actually bounds** | **OPEN — see § Open Threats.** The row names **no test, no schema constraint, and no runnable command**. Its enforcing artefact is a docstring requirement. The docstring is present and its content is *correct* (verified word by word at `:256-263`, and its factual claim re-measured: `read_text` is genuinely absent from `FORBIDDEN_CALLS`) — but nothing in the tree would fail if it were rewritten to the wider, false claim | **D** | **open** |
| T-3-57 | Tampering | key material committed anywhere in the phase surface (TEST-03) | `:221` `::test_phase_three_files_exist_and_carry_no_key_material` — existence assertion over **all nineteen** owned files with **no exclusion** (:233-234), then byte-content sweep with the **imported** `_contains_key_material` (six patterns, never redeclared), `_THIS_FILE_ENTRY` excluded from the byte scan only, and the `"\n".join(_KEY_MATERIAL_PATTERNS)` synthetic control (:243-244) | R | closed |
| T-3-58 | Tampering | a non-vacuity demonstration left un-restored | Re-run: `git diff --quiet -- src/hayes_verify/` → **exit 0**; `git diff --quiet -- tests/test_aa4_launcher_purity.py` → exit 0 | D | closed |

### Plan 03-08 — the checkpoint gate and the phase-close mitigation audit

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-3-59 | Repudiation | a partial ruling recorded as full approval | **The preliminary "no persistent check" call on this row is corrected — the check is persistent.** `tests/test_aa4_real_evidence_checkpoint_record.py:117-118` — `_summary_state` returns `"DEFECT"` when both markers are present **without** `PARTIAL_MARKER`, and `"PARTIAL"` only when all three are present. DEFECT control 3 at `:217-218` and the PARTIAL control at `:201-205` prove both branches. **Driven live:** the classifier returns `RULED` on the real `03-08-SUMMARY.md`; the derived checkpoint-plan list is `['03-08-PLAN.md']`. Exactly the shape Phase 4's T-4-67 turned out to have | D | closed |
| T-3-60 | Repudiation | an approval asserted in agent prose without the verbatim marker | `:236` `::test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` — sweeps **every** `*-SUMMARY.md` in the phase directory, three `_APPROVAL_ASSERTION_WORDS` case-insensitively inside the ruling section, requiring `DEVELOPER RESPONSE (VERBATIM):` alongside; the bare-`approved` synthetic offender at `:253-254` **calls** `_claims_ruling_without_verbatim_marker`. **See Caveat C-8** on the heading-scoped reach | R | closed |
| T-3-61 | Repudiation | the checkpoint gate itself deleted, making every state test vacuous | `:145` `::test_phase_contains_at_least_one_checkpoint_plan` — `_checkpoint_plans()` derived by globbing the phase directory for `checkpoint:human-verify` (never a hard-coded plan number), asserted non-empty, plus the `03-08-PLAN.md` membership pin. Driven live: derived list is `['03-08-PLAN.md']` | D | closed |
| T-3-62 | Repudiation | a `mitigate` row across 03-01…03-08 naming a check never written | Both halves verified. Point-in-time: `03-08-SUMMARY.md:286-386` carries the threat-ID → named-check → present/absent table; parsed by script this session — **all 63 distinct `T-3-NN` ids present**, plus the carried-forward rows. The 21-gate selection is recorded at `:388-390` as 24 collected / 24 passed. Continuous: `::test_phase_three_gate_names_referenced_by_plan_threat_models_all_exist`. A 20-node explicit selection of the phase's principal gates re-run this session: **20 passed**. **See Caveat C-9** — that table is where the two dangling and three no-persistent-check rows were marked `present` | D | closed |
| T-3-63 | Repudiation | a new phase file invisible to the surface derivation (T-2-43) | Driven: `len(PHASE_THREE_FILES_OWNED) == 19` with the module-level `assert` at `tests/test_aa4_real_evidence_purity.py:102`, `"tests/test_aa4_real_evidence_checkpoint_record.py"` present at `:91`, and `::test_phase_three_file_surface_is_derived_from_the_tree` green. The two touched-but-not-owned shared files are stated explicitly with D3-13's reasoning in the module docstring (`:18-27`) | D | closed |

*Status: open · closed · accepted*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Non-Vacuity Injection Results

Nine synthetic regressions injected in memory via scratchpad-only pytest plugins. **No worktree file
was modified.** Each answers the question a citation cannot: *would anything fail if this stopped
being true?*

| Injected regression | Suite result | Row(s) it bears on |
|---|---|---|
| `_merge_detail` → last-write-wins | **764 passed — nothing detected it** | T-3-37 (Caveat C-3) |
| `_call_fixture_evidence_provider` stops catching `Exception` | 1 failed (`test_aa4_suite_governed_stops.py::test_evidence_fixture_provider_unavailable_is_a_governed_stop`) | T-3-36 |
| `_call_governed_provenance_provider` stops catching `Exception` | 1 failed (`::test_evidence_provenance_malformed_is_a_governed_stop`) | T-3-36 |
| `_call_authorization_provider` stops catching `Exception` | 1 failed (`::test_evidence_authorization_provider_unavailable_is_a_governed_stop`) | T-3-36 |
| `_check_provenance_stamp` never fires its own code | 1 failed (`::test_evidence_provenance_stamp_missing_is_a_governed_stop`) | T-3-45, WR-02 context |
| `normalize_utc_instant` → pass-through (both modules) | 4 failed, incl. `::test_timestamp_offset_form_does_not_change_the_verdict` | T-3-23, T-3-43 |
| `FIXTURE_SOURCE_PREFIX` changed | 8 failed, incl. Gate F-3 | T-3-20, T-3-53 |
| `granted_to` attribution → bare truthiness | 1 failed (`::test_whitespace_only_grantee_is_unattributable`) | T-3-31, T-3-40 |
| `_read_schema_bytes` containment compares **unresolved** paths | 2 of 3 parametrizations failed | T-3-18 |

**Suite instrumentation** (wrapping every check function and call wrapper for one full run) confirms
every one of the fifteen check-emitted reason codes is genuinely emitted during the suite, and that
all four call wrappers reach their failure classifications. **Phase 3 has no unreachable governed
branch of the kind Phase 4's T-4-19 exposed** — `PATH_OUTSIDE_ROOT`'s analogue does not exist here.

---

## Open Threats (BLOCKER)

### T-3-56 — Repudiation — a `mitigate` row with no named enforcing check

**Row text, in full:** "Task 2 requires Gate F-1's docstring to state the narrower true claim in the
file itself: `assert_pure` does not detect an injected-`Path` read, because `read_text` is not among
the nine `FORBIDDEN_CALLS`, so the gate bounds imports and call sites rather than capability in
general. It must name `tests/test_aa4_fixture_evidence_provider.py::test_every_seam_call_signature_is_zero_argument`
as the other half the capability claim rests on. This is the same correction
`src/hayes_verify/aa4_git_object_provider.py:16-21` was forced to make after CR-03."

**No test function. No schema constraint. No runnable command with an assertion.** The mitigation is
a documentation requirement. Under `CLAUDE.md` § "What does not satisfy it" — "'The design makes Z
impossible' with nothing executable behind it. If it is genuinely structural, name the test that
would fail if someone changed the structure" — this row should not have been written as `mitigate`.

**The invariant holds today, and I verified it two ways rather than one:**

1. **The docstring is present and complete.** `tests/test_aa4_real_evidence_purity.py:256-263`
   states the narrower claim in the file itself and names
   `tests/test_aa4_fixture_evidence_provider.py::test_every_seam_call_signature_is_zero_argument`
   as the other half. Every element the row requires is there.
2. **The claim the docstring makes is factually true.** Driven this session:
   `FORBIDDEN_CALLS == {'__import__','breakpoint','compile','eval','exec','import_module','input','open','print'}`
   — nine entries, and `read_text` is genuinely not among them. So the docstring is not merely
   present, it is *accurate*, which is more than the row asked me to check.

**What is missing is falsifiability.** Nothing in the tree asserts any part of that docstring. A
future edit that rewrote it to the wider, false claim — "Gate F-1 proves this module holds no
capability" — would ship green, and a reader would then over-trust a gate that bounds imports and
call sites only. That is precisely the CR-03 class this row exists to prevent, one layer up.

`03-08-SUMMARY.md:368` records this row as `present` on the basis "verified present by reading the
file" — which is honest, and is exactly the admission that no executable check exists. Phase 4's
T-4-66 was the identical shape and was ruled OPEN.

**To close — two legitimate routes, and this audit takes neither:**

1. **Write the check.** The precedent already exists in this repository:
   `tests/test_aa4_suite_offline.py:710-730` asserts required claim substrings against `__doc__`
   attributes — "never file text — so a comment cannot satisfy the assertion" — including a
   negative arm asserting a retired overclaiming sentence has not returned. Applying that same
   pattern to `test_real_evidence_import_closure_is_allowlisted.__doc__` (assert the narrower-claim
   substring present, assert the named other-half node id present, assert a synthetic wider-claim
   sentence absent) would close this row with roughly fifteen lines, in the phase's own idiom.
2. **Re-dispose the row to `accept`** with the rationale that the docstring's accuracy is
   reviewer-verified rather than machine-verified, bounded to one docstring in one file, and that
   the two capability gates it describes (Gate F-1 and the zero-argument seam contract) are
   themselves both CLOSED in this audit.

**This audit creates no acceptance.** Per `CLAUDE.md`, an agent may prepare a recommendation; it may
not rule, and it may not record a ruling that was not given. Recording an acceptance the developer
did not give is the T-1-07 failure mode this repository exists to catch. The choice between the two
routes belongs to the plan author or the developer.

**Residual risk: low, and documentation-only.** The threat is that a reader over-trusts a gate. It
does not describe a capability the code holds. Both underlying capability gates are verified CLOSED
(T-3-19, T-3-35), and the seam-signature gate carries its own offender control.

---

## Accepted Risks Log

**Two accepted risks, both carrying disposition `accept` in the plan register as authored — neither
created by this audit.** My job on these was to test whether the rationales are real, not to record
new ones. Both were re-measured this session and both hold exactly.

### AR-01 — T-3-10 — the authorization schema does not, and must not, validate timestamp shape

| Field | Value |
|---|---|
| **Threat** | T-3-10 (Repudiation), source `03-02-PLAN.md` |
| **Disposition** | `accept`, as authored |
| **Component** | a timestamp-validity claim resting on `format: "date-time"` |

**The rationale, re-measured 2026-08-31 on `./.venv/Scripts/python.exe`:**

| Claim in the rationale | Measured today | Holds? |
|---|---|---|
| `rfc3339-validator` is absent | `importlib.util.find_spec("rfc3339_validator")` → `None` | yes |
| `date-time` is not a registered checker | `FormatChecker().checkers` = `['date','email','idn-email','ipv4','ipv6','regex','time','uuid']` — no `date-time` | yes |
| the default validator ignores `format` | `Draft202012Validator(schema).iter_errors({"t":"NOT-A-DATE"})` → `[]` | yes |
| *(stronger than the row claimed)* even **with** a `FormatChecker`, nothing fires | same probe with `format_checker=FormatChecker()` → `[]` | yes |
| the schema does not declare `format` on the window fields | `schemas/aa4_one_run_authorization.schema.json` — `window_start_utc` / `window_end_utc` are `{"type":"string","minLength":20}`, no `format` | yes |
| installing it would edit `pyproject.toml`, forbidden by D-01 | `git diff --quiet -- pyproject.toml` exit 0 | yes |
| timestamp well-formedness is enforced elsewhere | `aa4_real_evidence.normalize_utc_instant` + `_is_calendar_valid_instant` (CR-02), pinned by `::test_pure_and_provider_normalizers_agree` over 22 values incl. calendar-invalid ones | yes |

**Assessment: the acceptance is real and the register is honest.** The schema deliberately declines
to declare a constraint it could not enforce, rather than declaring one that would read like a
control and do nothing. No row in the Phase 3 register claims the schema validates timestamp shape —
verified by re-reading all 63 mitigation cells.

**What would change this.** If `rfc3339-validator` ever enters the venv, or if any validator in this
repository is constructed with a `FormatChecker`, both rationales must be revisited.

### AR-02 — T-3-17 — the same, for the evidence-record validator

| Field | Value |
|---|---|
| **Threat** | T-3-17 (Repudiation), source `03-03-PLAN.md` |
| **Disposition** | `accept`, as authored |
| **Component** | a claim that the frozen contracts schema validates timestamp shape |

Same measurements as AR-01, and one additional requirement the row imposes on itself which I checked
separately: *"Task 1 requires the module docstring to state this in the file itself, so a later
reader cannot infer a control that is not there."* **Verified present** at
`src/hayes_verify/aa4_evidence_contract.py:36-42`, stating that `format` is inert, why, that
`rfc3339-validator` must not be added, and that *"No timestamp well-formedness claim may rest on this
schema's `collected_at_utc` fields validating."*

**Note on the shape of this acceptance versus T-3-56's disposition.** T-3-17 and T-3-56 both rest on
a docstring, and both docstrings are present and accurate. The difference that separates them is the
disposition, not the evidence: T-3-17 carries `accept`, which under `CLAUDE.md` needs a rationale and
nothing more, and its rationale is measured and true. T-3-56 carries `mitigate`, which needs an
enforcing check. That is the whole of the distinction, and it is the distinction `CLAUDE.md` exists
to draw.

---

## D3-29 — the blocking human code-inspection checkpoint

**RULED — genuinely performed, 2026-08-29. This audit does not re-rule it and did not modify it.**

`03-08-PLAN.md` Task 3 carries the blocking `checkpoint:human-verify` gate for ROADMAP criterion 3.
`03-08-SUMMARY.md:411-463` records a verbatim developer response under
`DEVELOPER RESPONSE (VERBATIM):` closing all four inspection points, explicitly marked
*"This is a full ruling — all four inspection points are closed; none is left for a later session,"*
with the agent's own mapping annotation clearly separated and explicitly **not** attributed to the
developer as their reasoning.

Verified this session by driving the phase's own classifier rather than by reading:
`_summary_state(03-08-SUMMARY.md) == "RULED"`, and `_checkpoint_plans()` derives exactly
`['03-08-PLAN.md']`. The `RULED` branch requires `VERBATIM_MARKER` **followed by a non-empty line
inside the marker's own paragraph** (the CR-03 scoping fix), so it cannot be satisfied by an empty
response with unrelated later content.

`03-08-SUMMARY.md:450` records that **no code changed as a result of the ruling** — all four answers
ratified the code as it stood. Unlike Phase 4's D4-15, this checkpoint is closed, and it is closed
correctly.

---

## Unregistered Flags

**None of the eight SUMMARY files carries a `## Threat Flags` heading.**

| SUMMARY | `## Threat Flags` |
|---------|-------------------|
| 03-01 … 03-08 (all eight) | **Absent** |

**Assessment: template-completeness gap, not a new attack surface.** Every capability this phase
introduces is registered: the two new impure modules' filesystem reach (T-3-18, T-3-21, T-3-25,
T-3-35, T-3-52), the new committed authorization artefact (T-3-05…T-3-11), the new contracts-schema
read path (T-3-12…T-3-15), the record-assembly surface (T-3-19…T-3-27), the pure evaluation surface
(T-3-28…T-3-37), and the checkpoint gate (T-3-59…T-3-61). I found no new network endpoint, no new
auth path, no file-write sink of any kind (Phase 3 writes nothing; the write capability arrives in
Phase 4), and no schema change at a trust boundary lacking a threat row.

`unregistered_flag` count: **0**. But the missing headings mean the executor's own flagging step
produced no record for **any** of the eight plans, so this conclusion rests entirely on my direct
inspection rather than on any executor declaration. Phase 4 had one heading of nine; Phase 3 has zero
of eight. Future phases should require the heading.

---

## Caveats and Register Hygiene

**C-1 — A later phase's correct rename silently invalidated two earlier rows' citations.** T-3-01 and
T-3-02 both name `test_phase_three_check_enum_is_exactly_thirteen_values` as their enforcing check.
That function **no longer exists as a definition anywhere in the tree.** Phase 4's plan 04-01
legitimately widened the shared check enum 13 → 18 — an equality assertion cannot survive a widening
— and rewrote it as `test_phase_one_to_three_check_names_survive_the_phase_four_widening`
(`tests/test_aa4_governed_result_schema.py:201`), which preserves the substance and asserts strictly
more: an in-order pin on `enum[:13]` plus three per-phase subset assertions, with the full 18-value
pin moved to `::test_phase_four_check_enum_is_exactly_eighteen_values`. **Both rows are closed on the
successor.** But the direction of decay is worth stating plainly: Phase 4's audit recorded the mirror
of this as its caveat C-2 for T-4-02 and noted that its own continuous gate could not have caught it
(its extraction pattern requires a `tests/…py::test_…` form, and these rows cite bare function
names). Phase 3's equivalent gate (T-3-49) has the same blind spot, for the same reason. **A shipped
register is not a static document; it decays as later phases refactor the checks it names, and
nothing in this repository currently detects that decay.** The general fix is to widen either phase's
gate-name extraction to bare function names and run it across *all* phases' registers, not only its
own.

**C-2 — T-3-36's named command covers two of the four wrappers it claims.** The row says "all four
call wrappers"; plan 03-05 Task 2's `<verify>` command exercises `_call_authorization_provider`
(raise + non-dict) and `_call_clock_provider` (malformed + raise) only. I drove the other two
directly, and injection-tested all four: every branch is continuously enforced — but by
`tests/test_aa4_suite_governed_stops.py`, a **Phase 5** file created under plan 05-15 that the row
does not and could not name. So this is the inverse of C-1: there, a later phase broke an earlier
citation; here, a later phase supplied enforcement an earlier row only asserted. **Closed on the
enforcement that exists, not on the citation.** Register-accuracy defect only.

**C-3 — T-3-37 is the one Phase 3 property that survives a full-suite green under regression, and it
is the single most useful measurement in this audit.** Replacing `_merge_detail` with last-write-wins
leaves the suite at **764 passed**. Nothing in the tree reads `envelope["detail"]["by_code"]` — grep
across `tests/` returns zero hits — so the additive-merge invariant is unasserted by any test. The
row is nevertheless **CLOSED**, and the reason matters: it names an explicit, fully-quoted runnable
command whose text is given verbatim in the plan, which I re-ran to its stated output, and which
**discriminates** (under the regression the same command prints `{'C': {'b': {'y': 2}}}`). That is
`CLAUDE.md` route 3 — "A named command with its assertion" — satisfied literally, and it is exactly
what separates this row from T-3-56, which names no command at all. **But the distinction between a
standing invariant like `git diff --quiet -- pyproject.toml` and a task verify command that ran once
during implementation is real, and this row sits on the wrong side of it.** The property is genuinely
load-bearing: `EVIDENCE_ACQUISITION_NOT_ATTEMPTED` is reported by four checks at once on the
real-world path, and I confirmed live that all four contributions survive today. One assertion in
`::test_acquisition_not_attempted_never_outranks_its_cause` — that
`by_code["EVIDENCE_ACQUISITION_NOT_ATTEMPTED"]` has exactly the four dependent check names as keys —
would make it continuous. Recommended, not required.

**C-4 — T-3-13's "per-directory non-emptiness" is satisfied for two of three searched directories,
necessarily.** `::test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle` searches
`schemas`, `src`, `tests` but asserts floors only for `schemas` and `tests` (`:239-243`). Measured:
`src/` contains **0** `*.json` files, so a `src` floor would be unsatisfiable. The implementation is
correct and the omission is forced; the register cell's phrasing is loose. Same shape as Phase 4's
C-3. Register-accuracy defect only.

**C-5 — T-3-18's "the traversal target genuinely exists" assertion checks a different file than any
payload resolves to.** `tests/test_aa4_evidence_contract.py:275` asserts `Path("pyproject.toml").is_file()`
— **CWD-relative**, and unrelated to any payload's resolved target. Measured: payload 1
(`"../pyproject.toml"`) resolves to `<repo>/contracts/pyproject.toml`, which **does not exist**;
payloads 2 and 3 resolve to files that do. The row's stated purpose for the assertion ("so the
refusal cannot pass merely because the path was absent") is not met by that assertion — but it is met
structurally, because `_read_schema_bytes` raises *before* any read, so target absence can never mask
the guard. And the guard is proved load-bearing by the unresolved-path injection. **Closed; the
assertion is decorative rather than enforcing.** Same CWD-relative fragility class as Phase 4's WR-08.

**C-6 — T-3-49's gate tuple is hand-authored, with a stated but narrow scope.**
`_GATE_NAMES_CITED_BY_PLAN_THREAT_MODELS` holds nine names and its docstring scopes the claim to
"plans 03-01 through 03-06." Verified by script: all nine resolve, all nine are cited, and no entry
is uncited. But **two further gate names cited by plan threat models and living in that same file are
outside the tuple** — `test_promotion_state_const_rejects_both_other_vocabulary_values` (cited by
T-3-54, plan 03-07) and `test_phase_three_gate_names_referenced_by_plan_threat_models_all_exist`
(cited by T-3-62, plan 03-08). The scoping is honest and the row's claim is met exactly as written;
the residual is that renaming either of those two would break a live citation with nothing to notice.
Same reach limit Phase 4 recorded as C-11.

**C-7 — `::test_phase_three_emits_no_evaluation_result` excludes a whole file from one arm.**
`_D316_BEHAVIOURAL_PROOF_ENTRY = "tests/test_aa4_real_evidence.py"` is excluded from the
`result_state` string-literal arm, by file rather than by function span, with the reason documented at
`:517-524` (that file legitimately asserts the literal's *absence* from produced envelopes). The
exclusion is correctly reasoned and narrowly scoped — that file still participates fully in the
dict-key and schema-filename arms, so an actual `{'result_state': ...}` construction there would
still be caught. Recorded, not blocking. Note this is a **wider** exclusion than `_THIS_FILE_ENTRY`
and, like Phase 4's T-4-66, its scoping is reviewer-verified rather than machine-verified.

**C-8 — T-3-60's sweep is scoped to summaries carrying the exact ruling heading.**
`_claims_ruling_without_verbatim_marker` returns `False` when `_ruling_section` finds no
`RULING_HEADING`, so a SUMMARY that asserted an approval *outside* any checkpoint section, or under a
drifted heading, would not be flagged. The row's own wording — "inside the ruling section" — matches
this exactly, so the claim is met. Narrow reach limit, recorded. Note also that
`::test_every_phase_three_checkpoint_summary_is_in_a_permissible_state` calls `pytest.skip` inside its
loop, so a missing SUMMARY for *any* checkpoint plan would skip the whole test including its seven
classifier controls; today the derived list has one entry and its SUMMARY exists.

**C-9 — the phase's own mitigation-enforcement audit resolved by citation existence, not assertion
content.** `03-08-SUMMARY.md:286-386` covers all 63 rows and marks every `mitigate` row `present`. It
was honest where it could be — T-3-36 reads "verified at plan authoring time", T-3-37 "verified at
plan authoring time", T-3-56 "verified present by reading the file" — and those three phrases are the
admission that no executable check exists behind them. But they were still scored `present`, which is
the softening this document exists to catch. It also marked T-3-01 and T-3-02 `present` against a
function that existed on 2026-08-29 and was renamed by Phase 4 shortly afterwards. **A citation that
resolves is not a mitigation that enforces, and a citation that resolved once is not a citation that
resolves now.**

**C-10 — WR-02 is real, was measured, and invalidates no register row.** The phase's code review left
WR-02 open by explicit developer scope decision: `_check_provenance_stamp`
(`aa4_real_evidence.py:657`) tests `"repository_path_or_url" in provenance` — key presence only —
while the same file correctly applies `.strip()` to `granted_to` at `:637`. Reproduced this session: a
provenance with `repository_path_or_url = "   "` yields `_check_provenance_stamp(...).codes == []`
**and** `contracts_provenance_errors(...) == []` (the frozen schema's `minLength: 1` is satisfied by a
space). I then checked every row that could rest on it: **T-3-22** claims key-set shape, not value
content, and its named tests assert exactly that; **T-3-31** and **T-3-40** are scoped by their own
component text to `granted_to`, which *is* `.strip()`-checked and *is* proved by injection;
**T-3-45**'s always-passing-check claim is about `promotion_boundary` and is met. And
`_check_provenance_stamp` is not vacuous overall — injecting a version that never fires turns a named
test red. **No `mitigate` row is broken by WR-02.** It is an open review warning about a value the
governed surface reports as stamped when it carries nothing usable, and it should stay on the
remediation list on its own merits, not as a threat-register defect. The neighbouring assertion at
`tests/test_aa4_real_evidence.py:444-445` (`isinstance(..., str)` and `!= ""`) is likewise blind to
whitespace.

**C-11 — Register scope.** The eight plans' `<threat_model>` blocks also carry carried-forward rows
outside the `T-3-NN` range: T-1-07, T-1-09 (×5), T-1-11 (×8), T-1-25 (×4), T-1-27, T-1-28 (×8),
T-1-30, T-2-43 (×2), and the shared supply-chain row `T-3-SC` (×8). These are outside the 63-row
register this audit was scoped to and are **not** counted in `threats_total`. Spot-checked live as
part of the environment preflight: T-1-28 (interpreter origin resolves to this repository), T-1-11
(no destructive git or ruff command run; worktree preserved), T-1-25 / T-3-SC
(`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exit 0), T-1-07 (the D3-29
checkpoint was genuinely ruled — see above). Note also that `03-08-SUMMARY.md:280` counts the
register as "61 `mitigate` + 4 `accept`" because it folds two carried-forward T-1-09 `accept` rows
into the total; the `T-3-NN`-scoped figure is 61 + 2, as recorded in this document's frontmatter.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Accepted | Open | Run By |
|------------|---------------|--------|----------|------|--------|
| 2026-08-31 | 63 | 60 | 2 | 1 | `gsd-security-auditor` — mitigation-existence and assertion-content audit |

**Verification performed.** Full suite: **764 passed, 0 failed, 0 skipped** — matching the stated
baseline exactly. Phase 3 selection (6 owned test files): **107 passed**. Explicit 20-node gate
selection across the nine T-3-49 gates plus the checkpoint, seam-signature, traversal-refusal and
schema-enum checks: **20 passed**. Live drives this session, each under `./.venv/Scripts/python.exe`:

- `format: "date-time"` inertness re-measured four ways for AR-01/AR-02 — `rfc3339_validator` absent,
  `date-time` unregistered, default validator silent, and silent even *with* a `FormatChecker`.
- `_read_schema_bytes` driven against all three T-3-18 payloads plus both legitimate names; each
  payload's resolved target and existence recorded; the containment guard proved load-bearing.
- Suite-wide instrumentation of all five check functions and all four call wrappers over one full run
  — every check-emitted reason code observed; no unreachable governed branch found.
- Nine synthetic regressions injected in memory (see § Non-Vacuity Injection Results).
- `_summary_state` driven on the real `03-08-SUMMARY.md` (`RULED`) and `_checkpoint_plans()` derived
  (`['03-08-PLAN.md']`).
- `handoff.md:23` read and compared byte-for-byte against the pinned window literals and the committed
  `schemas/aa4_one_run_authorization.json`.
- Schema enums read live: `check` (18 values, Phase 3's five at positions 8-12), `state`, `verdict`,
  `$defs.provenance` (five keys, `additionalProperties: false`).
- `ALLOWED_IMPORTS`, `FORBIDDEN_CALLS` (9), `_KEY_MATERIAL_PATTERNS` (6) read live from the imported
  launcher analyser.
- `PHASE_THREE_FILES_OWNED` inspected — 19 entries, checkpoint file present.
- `03-08-SUMMARY.md`'s mitigation-enforcement table parsed by script — all 63 distinct `T-3-NN` ids
  present.
- Register extracted by script from all eight plans — 63 distinct rows, no gaps, 61 `mitigate` /
  2 `accept`; all 61 mitigation cells' `test_*` citations resolved against a 994-function AST index.
- Boundary state: `git status --porcelain contracts/` empty; `validate_contract_bundle.py --root .`
  → `PASS, contract_count 5, errors []`; `git diff --quiet` exit 0 for `pyproject.toml`,
  `src/hayes_verify/contracts.py`, `src/hayes_verify/`, and `tests/test_aa4_launcher_purity.py`.
- Interpreter-origin preflight: `hayes_verify.__file__` resolves to this repository's
  `src/hayes_verify` (T-1-28).

**Constraints honoured.** No implementation file, test file, schema, fixture, plan or summary was
modified by this audit. The only file written is this one. Python was invoked only as
`./.venv/Scripts/python.exe`; no bare `python`. No `git clean`, `git reset`, `git stash`, or
`git checkout --`; no `git add`, no commit. No `ruff check --fix` and no repo-wide
`ruff check src tests`. All probe scripts and injection plugins were written to the session
scratchpad and loaded via `PYTHONPATH`, never into the worktree; every injection was an in-memory
attribute patch, reverted by process exit. Nothing was deleted. The D3-29 checkpoint ruling was read
and classifier-verified, never re-ruled and never edited.

**Notable finding.** Phase 3 is materially stronger than Phase 4 was at the same point. Its controls
call their predicates rather than restating them (`_contains_personal_identifier`,
`_fixture_is_offending`, `_is_forbidden_duplicate`, `_source_is_offending`,
`_call_signature_is_zero_argument`, `_network_capable_offenders`, `_is_offending_source`,
`_claims_ruling_without_verbatim_marker` — eight distinct instances of the pattern Phase 4's T-4-45
got wrong); **no disjunctive assertion of the T-4-40 shape exists anywhere in the six owned test
files**; and no governed branch is unreachable, so nothing of the T-4-19 shape exists either. Three
Critical review findings were fixed with regressions demonstrated failing pre-fix, and I confirmed by
injection that all three regressions still discriminate today.

The failure class `CLAUDE.md` was written to stop **did recur, once, in its mildest form**: T-3-56 is
a `mitigate` row whose enforcing mechanism is a docstring. Two adjacent rows (T-3-36, T-3-37) name
runnable commands that satisfy the letter of the rule while leaving no continuous check behind — and
one of those, T-3-37, I measured to survive a full-suite green under regression. The phase's own
close-out audit marked all three `present`, using language that honestly admitted what it had done
("verified at plan authoring time", "verified present by reading the file") and scored them `present`
anyway. **That phrasing is the tell, and it is worth teaching: when a self-audit has to describe how
it verified a row rather than name what enforces it, the row has no enforcing check.**

---

## Sign-Off

- [x] All 63 threats have a disposition (61 `mitigate`, 2 `accept`)
- [x] Accepted risks documented in Accepted Risks Log (AR-01, AR-02 — both pre-existing register
      dispositions, re-measured; **none created by this audit**)
- [x] Trust boundaries consolidated (33 distinct entries across eight plans)
- [x] Verification depth stated per row (D = 32, R = 31, C = 0)
- [x] `threats_open: 0` confirmed — T-3-56 closed by remediation 2026-08-31 (`6f436695e5`); see
  § Remediation 2026-08-31

---

## Remediation 2026-08-31 — T-3-56 closed

Applied after the audit, in the same session. **The T-3-56 section above describes the
pre-remediation state and is retained unedited as the audit record.**

`tests/test_aa4_real_evidence_purity.py::test_gate_f_one_states_its_narrower_true_claim_and_names_the_other_half`
asserts against `__doc__`, never file text, so a comment cannot satisfy the check — the mechanism
`tests/test_aa4_suite_offline.py` already established for this shape of requirement.

Three arms, because the requirement has three separable ways to rot, **each demonstrated firing**:

| Arm | What it guards | Regression injected | Result |
|---|---|---|---|
| 1 | the narrower claim is stated | `"never its capability in general"` removed from the docstring | `AssertionError` |
| 2 | the cited other half resolves | `test_every_seam_call_signature_is_zero_argument` renamed away in its own file | `AssertionError` (file restored byte-for-byte) |
| 3 | **the claim is still factually true** | `read_text` added to `FORBIDDEN_CALLS` | `AssertionError` |

Arm 3 is what makes this a gate over the property rather than a string comparison over prose. If
`read_text` were ever added to `FORBIDDEN_CALLS`, `assert_pure` would begin detecting an injected
`Path` read, the docstring's careful understatement would become false, and a reader would be
misled in the *opposite* direction — an under-claim presented as a limit. Arm 3 catches that; arms
1 and 2 alone would not.

**Deviation recorded.** `tests/test_aa4_real_evidence_purity.py` is one of D5-04's 21 extended-pin
paths. That pin is a plan-verify `git diff --quiet` command, **not a suite gate** — the suite never
runs it — and it exists to stop a phase editing a prior phase's files mid-execution. This edit is a
security remediation outside any phase execution, closing that same phase's own open threat.
Recorded here rather than done silently.

**Final register: 60 mitigated + 1 remediated + 2 accepted = 63 dispositioned. `threats_open: 0`.**

### Still worth acting on, though not a threat gap

T-3-37 is CLOSED on its named runnable command, and that command genuinely discriminates. But the
audit measured that **replacing `_merge_detail` with last-write-wins leaves the full suite green at
765 passed**, because nothing in `tests/` reads `envelope["detail"]["by_code"]` — independently
confirmed, zero references. The register row is satisfied; the suite has a real hole behind it. A
dedicated assertion on the merged detail structure would close it. Not required for
`threats_open: 0`, and deliberately not bundled into this remediation.
- [ ] `status: verified` set in frontmatter — **`issues_found`**

**Approval:** withheld pending closure of **T-3-56**. It closes either by writing the check — the
`__doc__`-assertion pattern at `tests/test_aa4_suite_offline.py:710-730` is the repository's own
precedent and would take about fifteen lines — or by re-disposing the row to `accept` with a
rationale. That is a decision for the plan author or the developer, not for this audit.

This is a mechanical verification that each `mitigate` row's named check exists and asserts its claim.
It is **not** a human checkpoint ruling. It does not close, reopen, re-rule or alter **D3-29**, which
was genuinely performed and fully ruled by the developer on 2026-08-29 and is recorded as `RULED`.
