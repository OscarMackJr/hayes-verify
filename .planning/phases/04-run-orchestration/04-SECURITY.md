---
phase: 04
slug: run-orchestration
audited: 2026-08-31
threats_total: 74
threats_closed: 73
threats_accepted: 1
threats_open: 0
asvs_level: not-configured
status: secured
remediated: 2026-08-31
remediation_note: "T-4-19, T-4-40 and T-4-45 closed by remediation after the initial audit — see
  § Remediation 2026-08-31. Each fix carries a regression demonstrated failing against the pre-fix
  behaviour. Suite 763 → 764 passed, 0 failed, 0 skipped; offline equality holds. T-4-66 was
  re-disposed from `mitigate` to `accept` by the developer on 2026-08-31 and is recorded as AR-01
  in § Accepted Risks Log. Note that `04-08-PLAN.md`'s own row still reads `mitigate` and was
  deliberately not edited; AR-01 is the authoritative disposition."
accepted_risks:
  - id: AR-01
    threat: T-4-66
    category: Repudiation
    accepted_by: developer
    accepted: 2026-08-31
    summary: "The `_THIS_FILE_ENTRY` arm-scoping in tests/test_aa4_run_orchestration_purity.py is
      reviewer-verified, not machine-verified. Correctly scoped today; a future widening into the
      import or call arms would not fail anything. Bounded to one file; revisit if a second
      self-excluding entry is added or the exclusion is widened."
---

# Phase 04 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Register origin:** `register_authored_at_plan_time: true`. All nine `04-*-PLAN.md` files carry a
parseable `<threat_model>` block. Extraction confirms **74 distinct `T-4-NN` rows, T-4-01 through
T-4-74, with no gaps** (verified by script against every plan's `<threat_model>` block). This audit
ran in **verify-only** mode: it confirms each `mitigate` row's named enforcing check exists *and
asserts what the row claims*. It did not scan for new threats.

**Every one of the 74 rows carries disposition `mitigate`. There are zero `accept` rows.** Under
`CLAUDE.md` § "Threat models: a mitigation must name what enforces it", that means all 74 must name
an executable enforcing check — a test function, a schema constraint, or a specific runnable command
with its assertion.

**Bar applied.** A row is CLOSED only when the named check exists in the tree *today* and the
assertion it makes is the assertion the row claims. A row naming a gate that exists nowhere is OPEN.
So is a row whose named test exists but asserts something adjacent, and so is a row whose named
control cannot fail in the direction the row says it guards. This is the failure class Phase 1
shipped three times (T-1-07 grep gate, T-1-19, T-1-22) and that `CLAUDE.md` exists to stop.

**Interpreter binding (T-1-28).** Every command in this audit ran as `./.venv/Scripts/python.exe`.
Origin preflight on every session: `hayes_verify.__file__` →
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`. No bare `python` was invoked.

---

## Verification Depth — stated, not implied

An audit that implies uniform depth across 74 threats is itself the failure mode this repository
exists to catch. Each row below carries a depth marker:

| Marker | Meaning |
|--------|---------|
| **D** | **Driven.** I executed the mechanism or probed it directly this session and observed its behaviour. Not inferred. |
| **R** | **Read.** I read the named check's body in full and confirmed the assertions it makes match the row's claim. Not executed in isolation. |
| **C** | **Cited + green.** The named function resolves to a real `def` in the named file, and it passed in the full-suite run. Its body was not read line-by-line. |

Counts: **D = 17**, **R = 33**, **C = 24**. The four OPEN rows are all **D** — each was measured, not
suspected.

---

## Trust Boundaries

Consolidated from the nine plans' own `<threat_model>` trust-boundary tables (48 distinct entries;
the load-bearing ones are given here).

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| an untrusted `run_id` → a filesystem path | The classic traversal vector, and this is the first AA4 module that writes. `run_id` arrives through an injected provider. | Path components |
| the pure module → filesystem capability | D4-01's whole claim. The allowlist bounds the *import*, not the *capability*: an injected `Path` with a write method passes `assert_pure` today. | Capability handles |
| the test suite → the real `evidence/aa4_runs/` root | D4-16. A stale record between runs is exactly what makes a golden byte comparison pass for the wrong reason. | Evidence artefacts |
| execution state → assessment result status | `handoff.md:93` — ORCH-02's textual origin. Both are strings; only a disjoint enum and a type guard stop one being written into the other's slot. | State vocabulary |
| computed aggregate → sealed record | ORCH-04. A `PASS` that reaches a record and a `PASS` silently downgraded are both failures, in opposite directions. | Aggregation verdict |
| authorization record → permission to seal | ORCH-05's access-control decision. Expiry and prior consumption are different refusals. | Grant metadata |
| upstream reason code → tier | A tier-1 code misclassified as tier-2 converts "could not verify" into "verified and failed" — the conflation this project exists to catch. | Reason codes |
| "the checker could not run" → "the record is wrong" | The D-11 conflation at the validator seam. | Validation verdicts |
| a committed sealed record → a real successful AA4 run | The ledger reads `executions = 0`. A committed record depicting success would be the most convincing false artefact this repository could hold. | Fixture bytes |
| unconstrained `detail` → "schema-conformant" | The envelope's `detail` is `{"type":"object"}`; a record nested there validates unconditionally. The sealed schema's own root replaces that boundary. | Record shape |
| shared schema → four phases' records | `schemas/aa4_governed_result.schema.json` is emitted against by Phases 1–4. An edit here invalidates records three phases away. | Envelope schema |
| agent-authored text → a human ruling | The boundary Phase 1 crossed. An agent may recommend; it may not rule, and may not record a ruling that was not given. | Checkpoint records |
| a `mitigate` row → an existing check | `CLAUDE.md`'s central rule. This document is the check on that boundary. | Mitigation claims |
| the frozen Wave 2D vocabulary → an AA4 compatibility claim | Claiming compatibility in prose costs nothing and proves nothing. | Vocabulary membership |
| any deletion code → the protected Wave 2D worktree | ~255 `git status --porcelain` entries of unrelated user work sit one `rmtree` away (T-1-11). | Tracked/untracked paths |
| shadowing sibling worktree → analysed repository | `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on the system interpreter (T-1-28). Measured, not hypothetical. | Module resolution |
| static-only scope → live AA4 capability | The boundary the whole milestone holds, and the one this phase's two new capabilities press against. **D4-15 is the human judgement on it — declined, see below.** | Write + `PASS`-capable aggregation |

---

## Threat Register

74 rows across nine plans. **70 closed, 4 open.**

### Plan 04-01 — governed-envelope check-enum widening (13 → 18)

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-01 | Tampering | shared check enum reordered/truncated by the widening | `tests/test_aa4_governed_result_schema.py:280` `::test_phase_four_check_enum_is_exactly_eighteen_values` — full ordered equality over all 18 values (read at :291–309). `state`/`verdict`/`provenance` enums confirmed unchanged in `schemas/aa4_governed_result.schema.json` | R | closed |
| T-4-02 | Repudiation | the retired equality assertion leaving no successor | `tests/test_aa4_governed_result_schema.py:201` `::test_phase_one_to_three_check_names_survive_the_phase_four_widening` — pins `enum[:13]` in order (:215–229) plus per-phase subset assertions (:245–247). Old name confirmed **absent as a definition** tree-wide (grep: only two docstring mentions, both prose describing the rewrite). **See Caveat C-2** | R | closed |
| T-4-03 | Repudiation | a prior phase's check names silently dropped | Same test's three subset assertions, one per prior phase (:245–247); `tests/test_aa4_live_runtime.py` and `tests/test_aa4_real_evidence.py` both green in the full-suite run | R | closed |
| T-4-04 | Repudiation | pre-existing red absorbed as Phase 4 breakage | `04-01-SUMMARY.md:16,78,108` records the pre-edit baseline as a measured number (**421 passed, 0 failed, 0 errors**) and the post-Task-2 count (**423**, = 421 + 2). Named command `./.venv/Scripts/python.exe -m pytest -q` | R | closed |
| T-4-05 | Elevation of Privilege | five new check *names* mistaken for new *states* | `schemas/aa4_governed_result.schema.json` `state` enum still `["READY_STATIC","BLOCKED"]`; `verdict` still `["PASS","FAIL"]`. Gate B-1 `tests/test_aa4_run_orchestration_purity.py:534` `::test_no_phase_four_file_reaches_a_promotion_surface` sweeps the whole phase surface — three arms, floor `>= 5` files, three synthetic controls (:578–587) | R | closed |

### Plan 04-02 — sealed-run-record schema

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-74 | Tampering | an unlisted key smuggled into the sealed record | `schemas/aa4_sealed_run_record.schema.json:7` root `additionalProperties: false`, and at `:46` (`authorization`), `:79` (`underlying_result`), `:91` (`gate_trail_entry`) — every nested object. Enforced by `tests/test_aa4_sealed_run_record_schema.py:94` `::test_schema_rejects_an_unlisted_top_level_key` with a `promotion_state` payload | R | closed |
| T-4-06 | Repudiation | execution state and result state interchangeable | `tests/test_aa4_sealed_run_record_schema.py:101` `::test_execution_state_and_result_state_enums_are_disjoint`; schema `:31` `["EXECUTION_BLOCKED"]` vs `:32` `["UNRESOLVED"]` — disjoint. Second layer: `tests/test_aa4_run_orchestration.py:312` | R | closed |
| T-4-07 | Repudiation | absent and unknown authorization metadata conflated | `tests/test_aa4_sealed_run_record_schema.py:189` `::test_authorization_metadata_fields_are_required` (parametrized) + `:200` `::test_authorization_metadata_fields_accept_explicit_null`. Schema `:47–62`: all six required, all `["string","null"]` | R | closed |
| T-4-08 | Elevation of Privilege | a `PASS` sealed as a result state | `::test_result_state_rejects_pass` (:122, parametrized) + `::test_aggregate_underlying_result_has_no_pass_member` (:142). Schema `:33` `["UNRESOLVED","EXECUTION_BLOCKED","FAIL"]` — no `PASS` member exists to set | R | closed |
| T-4-09 | Spoofing | a sealed record impersonating a grant or an evaluation result | `::test_record_kind_is_required_and_const_pinned` (:209) + `::test_record_kind_rejects_other_record_kinds` (:220). Schema `:24` `const: "SEALED_RUN_RECORD"`. D4-14 guard: `tests/test_aa4_run_orchestration_purity.py:648` | R | closed |
| T-4-10 | Tampering | traversal in `run_id` (schema half) | Schema `:28` `pattern: "^AA4-RUN-[A-Za-z0-9._-]+$"`; `::test_run_id_pattern_refuses_path_separators` (:293). **The runtime half this row also names is OPEN — see T-4-19** | R | closed |
| T-4-11 | Repudiation | ORCH-04 satisfied vacuously by a vocabulary with no `PASS` | `::test_underlying_result_classification_can_express_pass` (:163); schema `:85` `["PASS","FAIL","UNRESOLVED","EXECUTION_BLOCKED"]`. Behavioural half driven live: `aggregate_underlying_results(("PASS","PASS","PASS")) == "PASS"` | D | closed |

### Plan 04-03 — envelope and authorization fixtures

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-12 | Tampering | hand-typed fixtures drifting from module output | `tests/test_aa4_run_orchestration_fixtures.py:388` `::test_committed_envelope_fixtures_match_module_output` — re-runs the builders and compares to committed bytes | C | closed |
| T-4-13 | Spoofing | a fixture read as a real run | `:455` `::test_every_phase_four_fixture_is_double_marked` — `fixture_kind == FIXTURE_NOT_A_REAL_RUN` on every envelope file (:472), `REAL_GRANT_ID_PREFIX not in raw_text` (:473), synthetic offender control (:479–491) | R | closed |
| T-4-14 | Repudiation | the widened exclusion turning the sweep vacuous | `tests/test_aa4_one_run_authorization_artifact.py:201–202` (`schemas`/`contracts` floors), **`:211–212`** (both `_FIXTURE_DIRS` entries proved to do real skip-work), `:215` synthetic offender. Observed-failing demonstration recorded verbatim at `04-03-SUMMARY.md:209–225`. **See Caveat C-3** | R | closed |
| T-4-15 | Repudiation | consumption unprovable against a `consumed: false` record | Fixture `tests/fixtures/aa4_run_orchestration/authorization_synthetic_consumed_FIXTURE_NOT_A_REAL_GRANT.json` exists. Enduring assertions at `tests/test_aa4_run_orchestration_fixtures.py:495–500`: schema-valid (`errors == []`), `consumed is True`, `status == "active"`, reserved prefix. **The preliminary "no persistent check" call on this row is corrected — the check is persistent** | R | closed |
| T-4-16 | Tampering | a Phase 4 fixture filename colliding with a prior phase's marker | Standing gates, not a one-time criterion: `tests/test_aa4_live_runtime_purity.py:277`, `tests/test_aa4_real_evidence_purity.py:168`, `tests/test_aa4_run_orchestration_purity.py:149` — three tree-derived set-equality surfaces, all green. A colliding filename turns one red on every `pytest` run | R | closed |
| T-4-17 | Repudiation | a fixture sweep passing over an empty directory | `:381` `::test_fixture_directory_derivation_is_non_empty`; `:464` `assert len(discovered) >= 7` | R | closed |
| T-4-18 | Spoofing | a redeclared "offending" predicate diverging from Phase 3's | `:461` `assert _fixture_is_offending.__module__ == "test_aa4_one_run_authorization_artifact"`; imports at `:28–30`, never redeclared | R | closed |

### Plan 04-04 — the sink, the validator, the serializer

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| **T-4-19** | **Tampering** | **a sink write escaping `evidence/aa4_runs/` via traversal in `run_id`** | **OPEN — see the Open Threats section.** The row names `_require_in_root` as a mitigation half and claims the test "asserts a path-class refusal for each". Measured: all seven parametrized payloads short-circuit at `_run_id_is_malformed`; `PATH_OUTSIDE_ROOT` is returned by no test in the tree | **D** | **open** |
| T-4-20 | Denial of Service | a write failure crashing the caller | `tests/test_aa4_run_record_sink.py:120` `::test_sink_write_failure_is_returned_not_raised` — drives a **real** `OSError` by `mkdir`-ing the target filename (:124–125), not by monkeypatching `open`; asserts `refusal == "WRITE_FAILED"` and `refusal_detail` keys `== {"error_type"}` | R | closed |
| T-4-21 | Information Disclosure | an offending value or record content leaking into a refusal detail | `src/hayes_verify/aa4_run_record_sink.py:162–165` — synthetic dict carrying `value_type`/`value_length`, never the value; `:191`, `:207`, `:234` all `{"error_type": ...}` only; `:177`/`:226` empty. `:334` `parse_error` is a type name. Swept by `tests/test_aa4_run_orchestration_purity.py:205` | R | closed |
| T-4-22 | Repudiation | "validator unavailable" collapsing into "record invalid" | Four tests, all present after the 04-08 T-1-07 correction: `tests/test_aa4_run_record_sink.py:202`, `:210`, `:222`, and `:236` `::test_validator_reports_unavailable_when_the_schema_cannot_be_loaded` (monkeypatches `SCHEMA_DIR`, asserts `validator_available is False` not `valid is False`). Module `:294–307` returns the three-key verdict | R | closed |
| T-4-23 | Tampering | the loader reading a parallel copy of the schema | `tests/test_aa4_sealed_run_record_schema.py:309` `::test_validator_loads_the_committed_schema` — resolved-path identity, `$id` comparison, four-directory sweep asserting exactly one file of that name, **with an explicit `visited_any_file` non-emptiness guard (:341)** so an empty walk cannot satisfy uniqueness. Module `:258–267` reads fresh, never caches | R | closed |
| T-4-24 | Tampering | the suite writing into the real evidence root | `tests/test_aa4_run_record_sink.py:291` `::test_full_suite_never_writes_the_real_evidence_root` — arm 1 (real root holds no `*.json`) + inline control (:306–310); arm 2 (AST: every `RunRecordSink(...)` construction across the tree-derived Phase 4 files carries `tmp_path`) + floor `>= 3` + inline control (:326–329). Live: `evidence/` absent; `git status --porcelain -- evidence/` empty. **See Caveat C-6 (WR-08/WR-14)** | D | closed |
| T-4-25 | Tampering | a deletion construct entering the sink or its suite | Named command re-run this session: `rmtree`, `shutil`, `unlink`, `rmdir`, `git clean` each **grep count 0** in both `src/hayes_verify/aa4_run_record_sink.py` and `tests/test_aa4_run_record_sink.py` | D | closed |
| T-4-26 | Repudiation | non-deterministic serialization defeating the golden comparison | `src/hayes_verify/aa4_run_record_sink.py:109` — single serializer, `sort_keys=True`, one trailing newline; `:218` `newline="\n"`. `tests/test_aa4_run_record_sink.py:188` `::test_serializer_is_deterministic_across_key_insertion_order` — two insertion orders, equal text, equal digest, no `\r` | R | closed |

### Plan 04-05 — the pure orchestration module

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-27 | Elevation of Privilege | the pure module acquiring capability | Import block is exactly `__future__`, `typing`, and the sanctioned `normalize_utc_instant` (`aa4_run_orchestration.py:34–38`). Named commands re-run: `open(` = 0, `print(` = 0, `raise ` = 0 in the module. Gates `tests/test_aa4_run_orchestration_purity.py:256` and `:444` | D | closed |
| T-4-28 | Repudiation | an unclassified upstream code silently ignored | `classify_upstream_envelope` routes unknown codes to `ORCH_UPSTREAM_REASON_CODE_UNCLASSIFIED`. Completeness driven live: tier-set union covers **all** declared codes of all three upstream modules (launcher 15, runtime 14, evidence 16 — **0 uncovered each**), sets disjoint. Gate `tests/test_aa4_run_orchestration.py:819` | D | closed |
| T-4-29 | Repudiation | ORCH-04 proved by a function that cannot express `PASS` | Driven live: `AGGREGATE_PRECEDENCE == ("UNRESOLVED","EXECUTION_BLOCKED","FAIL","PASS")`; all-`PASS` → `PASS`; one `FAIL` → `FAIL`; one `UNRESOLVED` → `UNRESOLVED`. Gates `tests/test_aa4_run_orchestration.py:647` and `:729` | D | closed |
| T-4-30 | Repudiation | a `PASS` aggregate downgraded rather than refused | `tests/test_aa4_run_orchestration.py:755` `::test_pass_aggregate_is_refused_at_sealing_under_its_own_code`; `aa4_run_orchestration.py:1026–1029` stops under `ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING` and builds no record (`:1069–1082`) | R | closed |
| T-4-31 | Elevation of Privilege | a consumed grant refused as merely expired | `:927` `::test_expired_committed_authorization_is_refused_by_name` and `:946` `::test_consumed_authorization_is_refused_distinctly_from_expired` (run against 04-03's synthetic `consumed: true` fixture; asserts `EXPIRED` **and** `NOT_ACTIVE` both absent, so the refusal is attributable to consumption alone) | R | closed |
| T-4-32 | Repudiation | a broken clock reporting "not expired" | `:1063` `::test_broken_clock_never_reports_an_authorization_pass` (parametrized: raising provider, non-dict return, unnormalizable instant) and `:1075` `::test_clock_failure_code_survives_an_absent_authorization`. `:936` asserts `EXPIRED` is the **primary** reason on the committed record | R | closed |
| T-4-33 | Repudiation | an execution state written into a result-state slot | `:312` `::test_execution_state_and_result_state_are_not_interchangeable` — four arms read in full: field disjointness (:319), both refusal directions (:322–338), mandatory reach control (:343–349), exact type identity via anonymous tuple **and subclass** (:351–367). **See Caveat C-5 (WR-04): the pipeline-level guard call is a tautology; the function-level gate is not** | R | closed |
| T-4-34 | Tampering | a schema-invalid record reaching disk | `:244` `::test_schema_invalid_record_is_a_governed_stop_and_is_not_written` — two arms, each asserting `record_conformance` STOPPED, `record_persistence` NOT_REACHED, and `list(tmp_path.glob("*.json")) == []` | R | closed |
| T-4-35 | Repudiation | an incomplete gate trail | `:1225` `::test_gate_trail_is_complete_including_not_reached_gates` — `[entry["gate"] for entry in trail] == list(GATE_NAMES)` (**exact ordered equality**, :1241/:1254), stronger than the schema half. Schema `:70–74` `minItems: 5` + `unmet_prerequisite` required (`:92`). **See Caveat C-7 (WR-09)** | R | closed |
| T-4-36 | Repudiation | a non-derived value breaking the golden comparison | `:474` `::test_sealed_record_matches_the_golden_fixture_byte_for_byte`; `datetime` confirmed absent from the module's imports (`:34–38`); no clock read anywhere | R | closed |
| T-4-37 | Denial of Service | a provider exception propagating out of the module | Named command re-run: literal `raise ` **count 0** in `src/hayes_verify/aa4_run_orchestration.py`. Gates `:195` and `:844`. **See Caveat C-8 (WR-13): an implicit `TypeError` on a non-iterable is outside the literal's reach** | D | closed |

### Plan 04-06 — sealing, persistence, and the golden record

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-38 | Repudiation | ORCH-01's verb "persists" proved only against a return value | `tests/test_aa4_run_orchestration.py:173` `::test_seal_blocked_run_persists_a_schema_conformant_record` — asserts the file exists on disk under the injected root and its bytes equal `serialize_record(...).encode("utf-8")`, plus the digest reference | C | closed |
| T-4-39 | Tampering | validation performed after the write | `:244` — asserts `record_conformance` STOPPED, `record_persistence` NOT_REACHED, root empty. Observed-failing-against-reordered-module demonstration recorded in `04-06-SUMMARY.md` | R | closed |
| **T-4-40** | **Repudiation** | **a path refusal collapsing into a write failure** | **OPEN — see the Open Threats section.** `:195` fully asserts its direction (`:212–213`). The row's claim that `:225` "asserts the mirror image" is not met: `:239` is a disjunction (`PATH_REFUSED or AUTHORIZATION_MALFORMED`), so the "present" half is unpinned. Measured today: `PATH_REFUSED` present, `AUTHORIZATION_MALFORMED` absent — the property holds, the assertion does not pin it | **D** | **open** |
| T-4-41 | Repudiation | `SCHEMA_INVALID` and `VALIDATOR_UNAVAILABLE` collapsing | `:244` two arms, each asserting one code present and the other **absent** (:254–255, :266–267) | R | closed |
| T-4-42 | Repudiation | `isinstance` weakening the type guard | `:312` arm (d) — anonymous same-shaped `NamedTuple` (:353–359) **and** a subclass of `ExecutionState` (:361–367), both refused. `isinstance` would pass the subclass; exact-identity does not. Observed-failing demonstration recorded in `04-06-SUMMARY.md` | R | closed |
| T-4-43 | Repudiation | authorization metadata hard-coded twice and diverging | `:389` `::test_authorization_metadata_matches_the_committed_record` — reads the committed JSON in the same test; `:415` `::test_absent_authorization_still_seals_a_complete_record` proves the keys survive as explicit nulls at the worst stop | R | closed |
| T-4-44 | Repudiation | a regenerated golden fixture passing the byte comparison after a governed property changed | `:501` `::test_golden_record_carries_the_expected_governed_properties` — asserts the committed file's properties independently of any fresh seal. Observed-failing-on-one-second-perturbation demonstration recorded in `04-06-SUMMARY.md` | C | closed |
| **T-4-45** | **Spoofing** | **a committed sealed record depicting a successful run** | **OPEN — see the Open Threats section.** The real assertions at `:554–561` hold and the derivation is asserted non-empty (`:551`). The row's claim of "a synthetic offender control **on the same predicate**" is not met: `:565–576` re-implements the boolean inline; `_offending_run_records` is never called on the synthetic | **R** | **open** |
| T-4-46 | Repudiation | an AA4/Wave-2D compatibility claim made in prose | `:591` `::test_every_run_state_maps_onto_the_frozen_vocabulary` — reads `contracts/registry/evaluation_status_vocabulary.json`, asserts membership per triple, asserts the map covers every member of all three state vocabularies (`:604–606`), inline absent-value control (`:609–611`). Live: `git status --porcelain contracts/` empty — the read changed nothing | D | closed |
| T-4-47 | Tampering | a sealing test writing outside `tmp_path` | Named command re-run: `rmtree`, `shutil`, `unlink`, `rmdir`, `EVIDENCE_RUNS_DIR` each **grep count 0** in `tests/test_aa4_run_orchestration.py`. Phase gate `tests/test_aa4_run_record_sink.py:291` arm 2 covers this file by tree derivation. Live: `evidence/` absent | D | closed |

### Plan 04-07 — ORCH-04 / ORCH-05 / ORCH-06 behavioural closure

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-48 | Repudiation | the suppression matrix green while `PASS` is unreachable | `:647` `::test_aggregation_returns_pass_on_an_all_clean_input`, written before any suppression test. Vacuity **demonstrated**: `04-07-SUMMARY.md:178–192` records removing `"PASS"` from `AGGREGATE_PRECEDENCE`, the suppression matrix still passing, and the positive control failing. Live: `PASS` reachable (see T-4-29) | D | closed |
| T-4-49 | Repudiation | a refused `PASS` still leaving a record | `:755` — asserts `sealed_record is None`, the exact primary reason, both underlying-result stop codes absent, nothing written | C | closed |
| T-4-50 | Repudiation | tier sets drifting as upstream modules add codes | `:819` `::test_upstream_tier_sets_classify_every_code_each_module_declares`. Driven live: union covers all 45 declared codes across the three modules, sets disjoint. Observed-failing-with-one-code-removed demonstration recorded in `04-07-SUMMARY.md` | D | closed |
| T-4-51 | Repudiation | a tier-1 code mapped to `FAIL` | `:779` `::test_tier_one_maps_to_unresolved_and_tier_two_maps_to_fail` (tier-1-only, tier-2-only, mixed; synthesised **and** real committed envelopes) + `:844` `::test_malformed_upstream_envelope_is_a_tier_one_stop` | C | closed |
| T-4-52 | Elevation of Privilege | a requiredness lever through the seam | `:883` `::test_required_underlying_result_set_is_frozen_at_three` — frozen 3-tuple (:888–892), `inspect.signature(seal_blocked_run)` asserted to be exactly the eight seams with **no requiredness parameter** (:894–904), and three entries present even when all three providers raise (:906–920) | R | closed |
| T-4-53 | Elevation of Privilege | expiry present but not primary | `:936` asserts `envelope["primary_reason"] == ORCH_AUTHORIZATION_EXPIRED` — ROADMAP criterion 5's wording — plus the gate's `unmet_prerequisite`, and consumed/absent/malformed all absent (:941–943) | R | closed |
| T-4-54 | Repudiation | consumption refusal attributable to expiry instead | `:946` — asserts `EXPIRED` and `NOT_ACTIVE` both absent alongside `ALREADY_CONSUMED` present | R | closed |
| T-4-55 | Repudiation | offset-versus-`Z` timestamp form changing the verdict | `:1016` `::test_timestamp_offset_form_does_not_change_the_refusal` + `:960–995` `::test_status_and_window_are_evaluated_independently` (all four status × window combinations, D3-06). Observed-failing-under-raw-string-comparison demonstration recorded in `04-07-SUMMARY.md`. **See Caveat C-9 (WR-11)** | R | closed |
| T-4-56 | Repudiation | a clock failure producing an authorization pass | `:1063`, parametrized over raising provider / non-dict return / unnormalizable instant | C | closed |
| T-4-57 | Repudiation | a gate trail naming no unmet prerequisite | `:1159` `::test_gate_trail_names_the_gate_and_the_unmet_prerequisite` (parametrized one stopping scenario per gate) + `:1225`. Observed-failing-when-a-`NOT_REACHED`-gate-is-omitted demonstration recorded in `04-07-SUMMARY.md` | C | closed |
| T-4-58 | Repudiation | a derived-consequence code displacing the real cause | `:1260` `::test_not_reached_gates_are_marked_in_the_checks_array_too` — asserts `ORCH_GATE_NOT_REACHED` on the not-reached checks **and** that it is not the primary reason, which is `ORCH_PASS_AGGREGATE_REFUSED_AT_SEALING` (:1274–1275) | R | closed |

### Plan 04-08 — purity, capability confinement, and the standing mitigation-existence gate

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-59 | Spoofing | a local copy of the purity analyser with a widened allowlist | `tests/test_aa4_run_orchestration_purity.py:132` `::test_purity_analyser_is_the_launcher_gates_analyser` — `assert_pure.__module__` / `import_closure.__module__` identity pins plus `ALLOWED_IMPORTS == frozenset({"__future__","typing"})` | C | closed |
| T-4-60 | Elevation of Privilege | a write reached through an unallowlisted import | `:256` `::test_orchestration_import_closure_is_allowlisted` — `_DISALLOWED_CAPABILITY_MODULES` (`:244–253`) names and rules out `pathlib`, `io`, `os`, `json`, `hashlib`, `datetime`, `jsonschema`, `referencing` individually; the `violator_file_write.py` fixture proves the gate detects `open` | R | closed |
| T-4-61 | Elevation of Privilege | the sanctioned import widening into a general first-party dependency | `:343` `::test_orchestration_does_not_import_its_providers` — AST import targets (not substring), asserts the only `hayes_verify` target is `aa4_real_evidence` and the only name from it is `normalize_utc_instant`, with a synthetic offender control. **The gate is stricter and more accurate than the module's own comment — see Caveat C-4** | R | closed |
| T-4-62 | Repudiation | `normalize_utc_instant` reimplemented rather than imported | `:372` `::test_normalize_utc_instant_is_imported_not_reimplemented` — object identity, `def` absent from source, no AST function of that name | C | closed |
| T-4-63 | Elevation of Privilege | a network-capable import entering the phase surface | `:403` `::test_phase_four_network_capable_imports_are_confined` — ten-module frozenset (`:380–400`), floor `>= 3` (:410), four synthetic controls across the forbidden families (:422–425) | R | closed |
| T-4-64 | Elevation of Privilege | write capability spreading beyond the sink | `:444` `::test_sink_module_is_the_only_writer_in_phase_four` — AST predicate over `open` + `{write_text, write_bytes, mkdir, touch}`, floor `>= 2`, **set equality** `== {"src/hayes_verify/aa4_run_record_sink.py"}` (:462), and the `violator_file_write.py` fixture as the inline control proving the predicate discriminates on capability not filename (:471–474) | R | closed |
| T-4-65 | Spoofing | a reserved-prefix leak across run ids and envelope fixtures | `:648` `::test_reserved_prefix_covers_run_ids_and_envelope_fixtures` — four arms, per-glob non-emptiness, synthetic offender per arm, and the `_fixture_is_offending.__module__` identity pin at `:663` | R | closed |
| **T-4-66** | **Repudiation** | **the `_THIS_FILE_ENTRY` exclusion widening from byte-content arms into the existence/import/call arms** | **OPEN — see the Open Threats section.** The row names **no test, no schema constraint, and no runnable command**. I verified the invariant holds today by reading all four occurrences (`:220`, `:566`, `:619`, `:796`), but nothing in the tree would fail if it stopped holding. This is the exact `CLAUDE.md` violation class | **R** | **open** |

### Plan 04-09 — checkpoint gate and the phase-close mitigation audit

| Threat ID | Category | Component | Verified enforcing check | Depth | Status |
|-----------|----------|-----------|--------------------------|-------|--------|
| T-4-67 | Repudiation | a partial ruling recorded as full approval | `tests/test_aa4_run_orchestration_checkpoint_record.py:126–127` — `_summary_state` returns `"DEFECT"` when both markers are present **without** `PARTIAL RULING`. Driven live: `both-no-partial → DEFECT`, `partial → PARTIAL`. DEFECT control 3 at `:297–298`. **The preliminary "no persistent check" call on this row is corrected** | D | closed |
| T-4-68 | Repudiation | an approval asserted in agent prose with no verbatim marker | `:322` `::test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` — sweeps every `*-SUMMARY.md` in the phase directory for `_APPROVAL_ASSERTION_WORDS` inside the ruling section requiring `DEVELOPER RESPONSE (VERBATIM):`, with the bare-`approved` synthetic offender (:339–340) | R | closed |
| T-4-69 | Repudiation | the checkpoint gate passing over an empty set | `:154` `::test_phase_contains_at_least_one_checkpoint_plan` — `_checkpoint_plans()` derived by globbing for `checkpoint:human-verify`, asserted non-empty, plus the `04-09-PLAN.md` membership pin. Driven live: derived list is `['04-09-PLAN.md']` | D | closed |
| T-4-70 | Repudiation | `RULING_HEADING` / `PHASE_DIR` drifting between the gate and the SUMMARY | Driven live: `PHASE_DIR.name == "04-run-orchestration"`, `RULING_HEADING in 04-09-SUMMARY.md == True`, `_summary_state == "NOT PERFORMED"`. **Reverse control driven:** replacing the SUMMARY heading with a variant flips the classifier to `DEFECT`, so `::test_every_phase_four_checkpoint_summary_is_in_a_permissible_state` goes red on drift. **The preliminary "no persistent check" call on this row is corrected — but see Caveat C-10 for the one drift form it misses** | D | closed |
| T-4-71 | Repudiation | a `mitigate` row naming a check that was never written | Both halves verified. Continuous: `tests/test_aa4_run_orchestration_purity.py:736` `::test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist` — reads every `04-*-PLAN.md`'s `<threat_model>`, asserts each block exists, extracts `tests/…::test_…` references with a floor of **20**, AST-resolves each; `_DEFERRED_PLAN_AUDIT_ENTRIES` confirmed **empty** (`:733`). Point-in-time: `04-09-SUMMARY.md` carries the audit table, verified by script to contain **all 74 distinct `T-4-NN` ids**. **See Caveat C-11 for the gate's reach limit** | D | closed |
| T-4-72 | Repudiation | a new file created without being enrolled in the phase surface | Driven live: `len(PHASE_FOUR_FILES_OWNED) == 17`, `"tests/test_aa4_run_orchestration_checkpoint_record.py"` present. Gate `:149` `::test_phase_four_file_surface_is_derived_from_the_tree` green | D | closed |
| T-4-73 | Tampering | a suite run leaving artefacts in the real `evidence/` root | Driven live after the full suite: `evidence/` **does not exist**; `git status --porcelain -- evidence/` **empty**. Per-test enforcement `tests/test_aa4_run_record_sink.py:291` | D | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Remediation 2026-08-31 — T-4-19, T-4-40, T-4-45 closed

Applied after the initial audit, in the same session. **The three sections below in § Open Threats
describe the pre-remediation state and are retained unedited as the audit record.** Each fix was
demonstrated failing against the pre-fix behaviour before it was committed, per this repository's
standing requirement that a control be proved non-vacuous rather than asserted to be.

No `src/` file was modified. All three defects were in the *tests*, which is the point: the
mitigations existed in the implementation and were real; what was missing was any check that would
fail if they stopped being real.

### T-4-19 — CLOSED

`tests/test_aa4_run_record_sink.py`. Two changes:

1. The parametrized case now pins the **exact** refusal per payload
   (`result["refusal"] == expected_refusal`) instead of the disjunction over both codes.
2. New `test_sink_path_outside_root_refusal_is_reachable_and_load_bearing` reaches the second guard
   for the first time, following this repository's precedent for a guard no public entry point
   reaches on its own — drive it directly *and* through the real entry point with only the first
   guard neutralised, in one function that also exercises the real `__call__`.

**Non-vacuity, measured.** A complete deletion of `_require_in_root` surfaces as an uncaught
`ValueError` at `aa4_run_record_sink.py:239` (`relative_to`), so the realistic regression was
modelled instead: a containment guard that compares **unresolved** paths — the classic form of this
bug. Under that regression the sink silently wrote `escape.json` *outside* its root, and:

| | old assertion | new assertion |
|---|---|---|
| broken guard, first guard intact (the old test's own conditions) | **passes** on all 7 payloads | n/a |
| broken guard, first guard bypassed | — | **fails** (`refusal` is `None`, file written) |

The old disjunction was blind to the regression by construction: every payload it supplies is
rejected by `_run_id_is_malformed` first, so `_require_in_root`'s state could not affect the result.

**Note on the fix itself:** the first draft constructed the sink from a local `root` alias and was
caught by D4-16's own arm two (`test_full_suite_never_writes_the_real_evidence_root`), which
requires every `RunRecordSink(...)` construction in the derived Phase 4 files to pass an argument
whose source text contains `tmp_path`. The construction was changed to comply. That gate working on
a new edit, unprompted, is worth recording.

### T-4-40 — CLOSED

`tests/test_aa4_run_orchestration.py`. The disjunction became two pinned assertions —
`"ORCH_SINK_PATH_REFUSED" in codes` and `"ORCH_AUTHORIZATION_MALFORMED" not in codes` — matching
what the test's own docstring already claimed.

**Non-vacuity, driven.** A run stopped *before* the sink (authorization id `AA4-BLUTO-a/b`, whose
`/` `_is_safe_identifier` rejects) emits `['ORCH_AUTHORIZATION_MALFORMED',
'ORCH_UNDERLYING_RESULT_FAILED']`. The old disjunction **passes** on those codes; the new assertion
**fails**. This also repairs the neighbouring `ORCH_SINK_WRITE_FAILED` negative, which was vacuous
in that state — trivially absent from a run that never attempted a write.

### T-4-45 — CLOSED

`tests/test_aa4_run_orchestration.py`. The record-level predicate was extracted into
`_run_record_is_offending(record)`; `_offending_run_records` now calls it, and the synthetic control
calls it too instead of restating the boolean inline. The control gained one case per condition plus
a negative arm, so no single arm can carry it and a predicate that called everything an offender
would fail.

**Non-vacuity, driven.** Against a predicate with the aggregate arm deleted: the real assertion
stays green (committed records are clean), the **old inline control stays green**, and the **new
control fails**.

---

## Open Threats (BLOCKERS)

### T-4-19 — Tampering — the sink's containment guard has no test that reaches it

**Row claims:** `RunRecordSink.__call__` "passes the candidate through `_require_in_root` before
writing", and `::test_sink_refuses_paths_outside_its_root` "parametrizes seven payloads, asserts a
**path-class refusal for each**".

**Measured this session** (`./.venv/Scripts/python.exe`, sink driven directly against a
`TemporaryDirectory` root):

```
'AA4-RUN-../escape'           -> RUN_ID_MALFORMED
'AA4-RUN-../../pyproject'     -> RUN_ID_MALFORMED
'AA4-RUN-a/b'                 -> RUN_ID_MALFORMED
'AA4-RUN-a\b'                 -> RUN_ID_MALFORMED
'C:\Users\escape\AA4-RUN-x'   -> RUN_ID_MALFORMED
''                            -> RUN_ID_MALFORMED
42                            -> RUN_ID_MALFORMED
```

All seven short-circuit at `_run_id_is_malformed` (`aa4_run_record_sink.py:123–133`). Not one reaches
`_require_in_root` (`:83–98`). The refusal branch at `:171–178` that returns `PATH_OUTSIDE_ROOT` is
**dead under every test in the suite**. A repository-wide grep confirms `PATH_OUTSIDE_ROOT` appears
in exactly two places: its own return at `:176`, and the disjunctive assertion at
`tests/test_aa4_run_record_sink.py:101`. It is asserted nowhere as an expected value.

The disjunction at `:101` (`in ("RUN_ID_MALFORMED", "PATH_OUTSIDE_ROOT")`) hides this: the test would
pass unchanged if `_require_in_root` were deleted from `__call__` entirely.

**Residual risk is genuinely low** — the property "a sink write cannot escape its root" does hold,
enforced by `_run_id_is_malformed`, and the phase's own review verified by hand that a symlink inside
the root pointing outside it is correctly refused. But that is an unasserted property, and the
mitigation row names the untested half as one of its two mechanisms.

**Status:** raised as **WR-06** by Phase 4's own code review and **deferred rather than fixed**. It is
recorded in `04-09-SUMMARY.md`'s mitigation-enforcement audit as `present` — resolved by citation
existence rather than by whether the check asserts the claim. That is the softening this audit exists
to catch.

**To close:** replace the disjunction with a per-case expected refusal (`("payload", "expected")`
parametrize), and add one case that reaches the resolver — the phase review's own suggested
`test_sink_refuses_a_symlink_that_escapes_its_root` with a `pytest.skip` on platforms lacking symlink
privilege. Alternatively, if the guard is accepted as defence-in-depth that no reachable input can
exercise, re-dispose the row to `accept` with that rationale — but it must not stay `mitigate` while
citing a control nothing drives.

### T-4-40 — Repudiation — the mirror-image assertion is disjunctive

**Row claims:** `::test_sink_path_refusal_is_named_distinctly_from_a_write_failure` "asserts the
mirror image and that no file was created."

**Measured this session** (orchestration driven with `_authorization_with_id("AA4-BLUTO-..")`):

```
codes = ['ORCH_AUTHORIZATION_EXPIRED', 'ORCH_AUTHORIZATION_NOT_ACTIVE',
         'ORCH_SINK_PATH_REFUSED', 'ORCH_UNDERLYING_RESULT_FAILED']
ORCH_SINK_PATH_REFUSED       present: True
ORCH_AUTHORIZATION_MALFORMED present: False
derived run_id: AA4-RUN-AA4-BLUTO-..-20260829T000000
```

The property holds today. The assertion does not pin it:
`tests/test_aa4_run_orchestration.py:239` reads

```python
assert ("ORCH_SINK_PATH_REFUSED" in codes) or ("ORCH_AUTHORIZATION_MALFORMED" in codes)
```

A regression that classified `AA4-BLUTO-..` as a malformed authorization — never reaching the sink at
all — passes this test, and then `:240`'s `ORCH_SINK_WRITE_FAILED not in codes` becomes vacuously
true because no sink stop occurred. The second disjunct is pure slack. This is the phase review's
**WR-05**, also deferred.

Note that this scenario reaches `ORCH_SINK_PATH_REFUSED` through the sink's `RUN_ID_MALFORMED` branch
(mapped at `aa4_run_orchestration.py:1160–1161`), not through `PATH_OUTSIDE_ROOT` — so it does not
close T-4-19 either.

**To close:** `assert "ORCH_SINK_PATH_REFUSED" in codes` unconditionally, and pin
`"ORCH_AUTHORIZATION_MALFORMED" not in codes` alongside the existing `ORCH_SINK_WRITE_FAILED`
negative.

### T-4-45 — Spoofing — the "identical predicate" control re-implements the predicate

**Row claims:** `::test_no_committed_sealed_record_depicts_a_successful_run` runs "with a synthetic
offender control **on the same predicate**."

**Read at `tests/test_aa4_run_orchestration.py:545–578`.** The real assertion is
`assert _offending_run_records() == []` (`:561`). The control at `:565–576` does **not** call
`_offending_run_records`; it retypes the boolean expression inline:

```python
would_be_offender = (
    synthetic_record.get("execution_state") != "EXECUTION_BLOCKED"
    or synthetic_record.get("result_state") != "UNRESOLVED"
    or synthetic_record.get("aggregate_underlying_result") == "PASS"
)
assert would_be_offender is True
```

Inverting a condition inside `_offending_run_records` leaves both the real assertion and its control
green. The per-record loop at `:554–559` and the non-empty derivation at `:551` do hold and are real
— so the threat's core property is enforced — but the row's named non-vacuity control proves the
test author's arithmetic, not the predicate the assertion depends on. This is the phase review's
**WR-07**, also deferred. `:578`'s `assert synthetic_offender_dir.exists()` asserts a directory the
test already globbed and carries no information.

**To close:** give `_offending_run_records` a records parameter and call it in both places.

### T-4-66 — Repudiation — a `mitigate` row with no named enforcing check

**Row text, in full:** "Task 1 and Task 3 both scope the `_THIS_FILE_ENTRY` exclusion to the
byte-content and literal arms **only**, never to the existence, import, or call arms, and Task 3
requires the Wave-2D-result gate's narrowing to be stated in its docstring with its reasoning so a
reviewer can check the narrowing rather than take it on trust."

**No test function. No schema constraint. No runnable command with an assertion.** This row is a
description of an intention. Under `CLAUDE.md` it should not have been written as `mitigate`.

The invariant does hold today. I read all four occurrences in
`tests/test_aa4_run_orchestration_purity.py`:

| Line | Arm | Correctly scoped? |
|------|-----|-------------------|
| `:220` | byte-content (key material). Existence arm at `:216–217` has **no** exclusion | yes |
| `:566` | literal arm only. Import arm (`:552–559`) and call arm (`:560`) have **no** exclusion | yes |
| `:619` | both arms of `test_phase_four_emits_no_evaluation_result` are byte-content/AST-literal arms | yes |
| `:796` | self-reference short-circuit inside the gate-name existence check; the function is still required to be in `self_gate_names` (`:800–801`), so coverage is not excluded | yes |

`04-09-SUMMARY.md:386` records this row as `present` on the basis "confirmed by direct inspection" —
which is honest, and is exactly the admission that no executable check exists.

**To close:** either write the gate (an AST or textual assertion that `_THIS_FILE_ENTRY` appears only
inside the byte-content/literal arms of that file), or re-dispose the row to `accept` with the
rationale that the scoping is reviewer-verified rather than machine-verified. Do not leave it
`mitigate`.

> **RESOLVED 2026-08-31 — re-disposed to `accept`.** The developer was offered both routes and chose
> acceptance. Recorded as **AR-01** in § Accepted Risks Log below, with the risk stated, the reasons
> the risk is taken, and the condition that should trigger revisiting it. This threat is no longer
> open. The section above is retained unedited as the audit record of why it was raised.

---

## Accepted Risks Log

**One accepted risk, recorded 2026-08-31 on the developer's explicit instruction.**

The initial audit created no acceptance and said so: per `CLAUDE.md` an agent may not record a
ruling that was not given. The developer was presented with T-4-66's two legitimate closing routes —
write the gate, or re-dispose to `accept` with a rationale — and **chose the acceptance**. This entry
records that decision; it was not inferred, and the audit did not make it.

### AR-01 — T-4-66 — `_THIS_FILE_ENTRY` arm-scoping is reviewer-verified, not machine-verified

| Field | Value |
|---|---|
| **Threat** | T-4-66 (Repudiation), source `04-08-PLAN.md` |
| **Original disposition** | `mitigate` — with no named enforcing check, which is why it failed the audit |
| **Disposition now** | **`accept`** |
| **Accepted by** | the developer, 2026-08-31, choosing acceptance over writing the gate when both routes were offered |
| **Component** | the `_THIS_FILE_ENTRY` exclusion in `tests/test_aa4_run_orchestration_purity.py` |

**The risk being accepted, stated plainly.** `tests/test_aa4_run_orchestration_purity.py` excludes
its own path from certain arms of its sweeps, because the file necessarily contains the offender
literals it searches for. That exclusion is correctly scoped **today** — it applies to the
byte-content and AST-literal arms only, never to the existence, import, or call arms (all four sites
tabulated above). If someone later widened it to the import or call arms, this file could import or
call a promotion surface and its own gate would not report it. **Nothing in the tree would fail.**

**Why the risk is taken.** Three reasons, none of which is "it holds today":

1. **The exposure is bounded to one file.** The exclusion is per-entry and names one path. Every
   other Phase 4 file remains fully swept by all arms, and the sole-writer, import-closure, and
   promotion-surface gates over those files are unaffected and verified CLOSED in this audit.
2. **A widening is not a silent edit.** It would require changing an explicit conditional in a test
   file whose surrounding docstrings state the scoping rule and its reasoning at length. This is the
   reviewer-verifiable form the row itself describes — weaker than a gate, but not invisible.
3. **The cost/benefit favours honesty here.** The alternative was a gate written specifically to
   clear a number at the end of an audit. `CLAUDE.md` explicitly prefers `accept` with a rationale
   over a `mitigate` row whose enforcement is fictional; it does not prefer a hastily-added gate over
   a recorded acceptance.

**What would change this.** If a future phase widens the `_THIS_FILE_ENTRY` exclusion beyond the
byte-content and literal arms, or adds a second self-excluding entry, this acceptance should be
revisited and the gate written — the bounded-to-one-file premise in reason 1 would no longer hold.

**Register divergence, recorded not hidden.** `04-08-PLAN.md`'s own STRIDE row still reads
`mitigate`. It has **not** been edited: retroactively rewriting a shipped plan record is precisely
what this repository's flag-not-repair precedent forbids (plan 06-03 took the same disposition with
`01-06-SUMMARY.md`'s staleness). **The authoritative disposition for T-4-66 is this entry, not the
plan row.** A future reader parsing the plan register mechanically will get `mitigate` and should
read it against this log. That divergence is the cost of not editing history, and it is stated here
rather than left for someone to discover.

---

## D4-15 — the blocking human scope ruling

**RULING NOT PERFORMED — and, as of 2026-08-31, DECLINED.**

D4-15 is the blocking `checkpoint:human-verify` scope judgement on this phase's two new capabilities:
its file-write capability and its `PASS`-capable aggregation. It was recorded as
`RULING NOT PERFORMED` in `04-09-SUMMARY.md:437–439` (heading and marker verified byte-present and
classifier-confirmed this session: `_summary_state(04-09-SUMMARY.md) == "NOT PERFORMED"`).

It was **re-presented at Phase 6's GATE-02 on 2026-08-31 and declined** ("Decline to rule now"),
recorded as `RULING NOT PERFORMED`. That is terminal, not pending.

**This audit does not re-rule it, does not treat it as approval, and records no ruling.** The correct
record is that the judgement was declined. `04-09-SUMMARY.md` was not read as consent and was not
modified.

---

## Unregistered Flags

Only **one** of the nine SUMMARY files carries a `## Threat Flags` heading:

| SUMMARY | `## Threat Flags` |
|---------|-------------------|
| 04-07 | Present — reads "None" |
| 04-01, 04-02, 04-03, 04-04, 04-05, 04-06, 04-08, 04-09 | **Absent** |

**Assessment: template-completeness gap, not a new attack surface.** Every capability this phase
introduces is registered: the write capability (T-4-19/20/21/24/25/47/64/73), the `PASS`-capable
aggregation (T-4-08/11/29/30/48/49), the new schema (T-4-06…T-4-11, T-4-74), and the checkpoint
(T-4-67…T-4-70). I found no new network endpoint, no new auth path, no file-write sink outside
`tmp_path` or the injected root, and no schema change at a trust boundary that lacks a threat row.

`unregistered_flag` count: **0**. But the missing headings mean the executor's own flagging step
produced no record for eight of nine plans, so this conclusion rests on my direct inspection rather
than on the executor's declaration. Future phases should require the heading.

---

## Caveats and Register Hygiene

**C-1 — The phase's own mitigation-enforcement audit resolved by citation existence, not by
assertion content.** `04-09-SUMMARY.md`'s table covers all 74 rows and marks every one `present`.
Four of those (T-4-19, T-4-40, T-4-45, T-4-66) name a check whose assertion does not match the row's
claim. Citation resolution is not mitigation verification — the distinction that produced this
document's four OPEN findings.

**C-2 — T-4-02's cell cites a function its own task deleted.** The row names
`test_phase_three_check_enum_is_exactly_thirteen_values` as the object of a rewrite. That function no
longer exists as a definition anywhere in the tree (grep: two docstring mentions only, both prose
describing the rewrite). The row is **not** a dangling mitigation — its enforcing artefact is the
successor, `test_phase_one_to_three_check_names_survive_the_phase_four_widening`, which exists at
`tests/test_aa4_governed_result_schema.py:201` and asserts strictly more than the row claims (an
in-order pin on the first 13 entries plus three per-phase subset assertions). **Judgement: acceptable
as prose, but a register row that names a deleted function invites exactly the misreading my
preliminary pass made.** Prefer citing the successor. Note that T-4-71's continuous gate could not
have caught this: its extraction pattern requires a `tests/…py::test_…` form, and T-4-02 cites bare
function names.

**C-3 — T-4-14's cell describes an assertion that was measured unsatisfiable and replaced.** The row
says Task 2 "adds an assertion that at least one `*.json` under `tests/` outside both fixture
directories is still visited." That assertion is **not** in the tree, and
`tests/test_aa4_one_run_authorization_artifact.py:171–180` documents why: measured, every committed
`*.json` under `tests/` already lives inside one of the two fixture directories, so the arm has never
contributed a visited path. A different and stronger non-vacuity proof was written instead
(`:211–212`: both `_FIXTURE_DIRS` entries proved to do real skip-work). The deviation is recorded at
`04-03-SUMMARY.md:170–183` with the observed failure message. Closed on the substitute. Register
accuracy defect only.

**C-4 — `aa4_run_orchestration.py:318` states a falsehood.** The comment reads "This module itself
never imports those three modules (D4-06)", where "those three" are the modules enumerated at
`:305–307` — `aa4_github_app_launcher`, `aa4_live_runtime`, and **`aa4_real_evidence`**. Line 38 of
the same file reads `from hayes_verify.aa4_real_evidence import normalize_utc_instant`. The import is
sanctioned by D4-08, documented at `:22–25`, and gated three ways.

**No threat row rests on this false claim.** T-4-61's enforcing gate
(`test_orchestration_does_not_import_its_providers`) is stricter *and* accurate: it asserts the only
`hayes_verify` target present **is** `aa4_real_evidence` and the only name from it is
`normalize_utc_instant`. The comment is a documentation defect that a reader could mistake for a
capability claim; the check does not share the defect. Recorded, not blocking.

> **RESOLVED 2026-09-01 (Lane B, W5).** The sentence is corrected in place, and the corrected text
> now cites `test_orchestration_does_not_import_its_providers` for what is actually true. Two
> further facts were established while closing it, both of which this caveat had assumed rather than
> measured:
>
> 1. **The gate has two arms and only one of them backs the citation.** The blacklist arm
>    (`_FORBIDDEN_PROVIDER_IMPORTS`) cannot catch a first-party module nobody listed; only the
>    exact-set equality can. Measured: adding `from hayes_verify import aa4_git_object_provider` —
>    absent from the blacklist — leaves the blacklist arm green and fails the equality arm at
>    `test_aa4_run_orchestration_purity.py:359`.
> 2. **That equality arm had no non-vacuity control.** The test's existing check exercises
>    `_import_targets` on synthetic source, which does not show the equality assertion can fire.
>    `test_the_sanctioned_import_set_arm_catches_an_unlisted_first_party_import` now proves it, and
>    asserts its own synthetic import is outside the blacklist so a green result cannot come from
>    the wrong arm.

**C-5 — WR-04 (open review warning): the state-substitution guards inside `seal_blocked_run` are dead
code.** `aa4_run_orchestration.py:1086–1087` calls the guards on literals the same lines construct,
so `type(value) is ExecutionState` is unconditionally true and the refusal branches at `:1088–1091`
can never fire through the entry point. T-4-33's row says Task 3 "requires the record's two fields to
be populated **through** those guards" — they are, but the routing does no work. T-4-33 is closed on
the function-level gate, which is genuinely strong (four arms including a subclass case). The comment
at `:1084` claiming this is "D4-10's second layer doing work at runtime" is a tautology commented as
an enforcing check — the `CLAUDE.md` class, one layer down. Flagged, not counted as a fifth OPEN,
because the row's *named gate* exists and asserts its claim.

**C-6 — WR-08 / WR-14 (open review warnings) touch T-4-24 and T-4-47.**
`tests/test_aa4_run_record_sink.py:116–117` asserts `Path("pyproject.toml").is_file()` and
`Path("evidence").exists() is False` — both CWD-relative, and the second is a repository-wide
invariant asserted inside an unrelated parametrized test, so it fires seven times with a
path-escape message if `evidence/` is ever created. The arm-one emptiness check is also
order-dependent within a suite run. Live state is clean (`evidence/` absent, `git status --porcelain
-- evidence/` empty), so T-4-24 and T-4-47 close on their real gates; the fragility is recorded.

**C-7 — WR-09 (open review warning) weakens T-4-35's schema half only.**
`schemas/aa4_sealed_run_record.schema.json:70–74` gives `gate_trail` `minItems: 5` with **no
`maxItems`, no `uniqueItems`, and no per-gate-coverage requirement** — so a record with nine identical
`underlying_results` entries validates, and `sealed_at_utc` (`:30`) carries only `minLength: 20` while
`run_id` beside it carries a full pattern. T-4-35's cell claims "an incomplete trail is
schema-invalid," true only for count-incompleteness. The row closes on its **behavioural** half:
`tests/test_aa4_run_orchestration.py:1241` and `:1254` assert
`[entry["gate"] for entry in trail] == list(GATE_NAMES)` — exact ordered equality, which is what D4-11
actually requires and is stronger than any JSON Schema expression of it.

**C-8 — WR-13 (open review warning) sits just outside T-4-37's named command.** The command T-4-37
names asserts the literal `raise ` appears nowhere in `aa4_run_orchestration.py` — re-run this
session, count **0**. `aggregate_underlying_results` can still raise implicitly (`TypeError` on a
non-iterable), which the literal grep cannot see. The row's named assertion is met exactly as
written; the property "this module never raises" is slightly narrower than the command proves.

**C-9 — WR-11 (open review warning) touches T-4-55.** The Z-versus-offset test would pass with a
normalizer broken identically for both forms. The row's own named observed-failing demonstration
(raw-string-comparison substitution) is recorded in `04-07-SUMMARY.md`, so the row's claim is met;
the deeper property is not fully pinned.

**C-10 — T-4-70's drift detection is one-sided.** `_ruling_section` uses substring containment
(`RULING_HEADING in text`). Verified by driving both directions: a heading that *differs* from the
constant flips the classifier to `DEFECT` (gate goes red — the property the row needs). A heading
that *extends* the constant (`RULING_HEADING + "!"`) still contains it and classifies as
`NOT PERFORMED` — undetected. Narrow reach limit; the drift form that matters (a rewritten heading) is
caught.

**C-11 — T-4-71's continuous gate has a stated reach limit.**
`test_phase_four_gate_names_referenced_by_plan_threat_models_all_exist` extracts references matching
`tests/[A-Za-z0-9_./]+\.py::test_[A-Za-z0-9_]+`. A row citing a **bare** function name (T-4-02) or a
**non-test** artefact (an acceptance criterion, a fixture path, a shell command — T-4-14, T-4-16,
T-4-66) is invisible to it. That is why three of this audit's four OPEN findings were not caught from
inside the suite: the gate proves cited tests *exist*, never that a row *cites* a test at all, and
never that a cited test asserts what the row claims. The floor of 20 extracted references and the
empty `_DEFERRED_PLAN_AUDIT_ENTRIES` are both verified. Widening the extraction to flag `mitigate`
rows containing **no** extractable check reference would have caught T-4-66 mechanically.

**C-12 — Register scope.** The nine plans' `<threat_model>` blocks also carry carried-forward rows
outside the `T-4-NN` range: T-1-07 (×2), T-1-09 (×9), T-1-11 (×9), T-1-25 (×9), T-1-27 (×5), T-1-28
(×9), T-1-30, T-2-43, T-3-16 (×4), and the shared supply-chain row T-4-SC (×9). These are outside the
74-row register this audit was scoped to and are **not** counted in `threats_total`. Spot-checked live
as part of the environment preflight: T-1-28 (interpreter origin resolves to this repository), T-1-11
(no destructive git or ruff command run; worktree preserved), T-3-16 / config drift
(`git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exit 0). Future phases should
allocate threat IDs from a phase-wide counter and register carried-forward rows explicitly.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|------------|---------------|--------|------|--------|
| 2026-08-31 | 74 | 70 | 4 | `gsd-security-auditor` — mitigation-existence and assertion-content audit |

**Verification performed.** Full suite: **763 passed, 0 failed, 0 skipped** — matching the stated
baseline exactly. Phase 4 selection (8 files): **153 passed**. Live drives this session, each under
`./.venv/Scripts/python.exe`:

- Sink driven against a temporary root with all seven T-4-19 payloads — all seven returned
  `RUN_ID_MALFORMED`; `PATH_OUTSIDE_ROOT` unreachable (T-4-19).
- `seal_blocked_run` driven with a `..`-bearing authorization id — `ORCH_SINK_PATH_REFUSED` present,
  `ORCH_AUTHORIZATION_MALFORMED` absent (T-4-40).
- `aggregate_underlying_results` driven over all-clean, one-`FAIL`, and one-`UNRESOLVED` inputs;
  `AGGREGATE_PRECEDENCE` inspected (T-4-11, T-4-29, T-4-48).
- Tier-set completeness computed against all three upstream modules' `PRIMARY_REASON_PRECEDENCE`
  tuples — 45 declared codes, 0 uncovered, sets disjoint (T-4-28, T-4-50).
- Checkpoint classifier driven on the real `04-09-SUMMARY.md` (`NOT PERFORMED`), on synthetic
  both-markers (`DEFECT`) and partial (`PARTIAL`) inputs, and on a drifted heading (`DEFECT`)
  (T-4-67, T-4-69, T-4-70).
- `PHASE_FOUR_FILES_OWNED` inspected — 17 entries, checkpoint file present (T-4-72).
- Named forbidden-word commands re-run over the sink module, the sink test, the orchestration module,
  and the orchestration test (T-4-25, T-4-27, T-4-37, T-4-47).
- `04-09-SUMMARY.md`'s mitigation-enforcement table parsed by script — all 74 distinct `T-4-NN` ids
  present (T-4-71).
- Boundary state: `evidence/` absent; `git status --porcelain -- evidence/` empty;
  `git status --porcelain -- contracts/` empty; `git diff --quiet -- pyproject.toml
  src/hayes_verify/contracts.py` exit 0.
- Interpreter-origin preflight on every command: `hayes_verify.__file__` resolves to this
  repository's `src/hayes_verify` (T-1-28).

**Constraints honoured.** No implementation file, test file, schema, plan, or summary was modified by
this audit. The only file written is this one. Python was invoked only as
`./.venv/Scripts/python.exe`; no bare `python`. No `git clean`, `git reset`, `git stash`, or
`git checkout --`; no `git add`, no commit. No `ruff check --fix` and no repo-wide `ruff check src
tests`. All probe scripts were written to the session scratchpad, never into the worktree. Nothing
was deleted.

**Notable finding.** The failure class `CLAUDE.md` was written to stop **did recur in this phase, in
a softer form**. It did not recur as Phase 1's version — no fabricated ruling exists anywhere in
Phase 4, the checkpoint gate is a genuine four-state classifier with seven non-vacuity controls, and
`04-09-SUMMARY.md` honestly reads `RULING NOT PERFORMED`. But three rows (T-4-19, T-4-40, T-4-45)
name a check that exists and passes while asserting something weaker than the row claims, and one
row (T-4-66) names no check at all. All four were visible to the phase's own code review — three of
them are its warnings WR-06, WR-05, and WR-07 — and all were deferred, then recorded as `present` by
a self-audit that resolved citations rather than assertions. **A citation that resolves is not a
mitigation that enforces.**

---

## Sign-Off

- [x] All threats have a disposition (all 74 are `mitigate`; zero `accept`)
- [x] Accepted risks documented in Accepted Risks Log (none exist; none created by this audit)
- [ ] `threats_open: 0` confirmed — **4 open**
- [ ] `status: verified` set in frontmatter — **`issues_found`**

**Status 2026-08-31, final: `threats_open: 0`.** T-4-19, T-4-40 and T-4-45 are **CLOSED** by
remediation, each with a regression demonstrated failing against the pre-fix behaviour (see
§ Remediation 2026-08-31). **T-4-66 is ACCEPTED** — re-disposed from `mitigate` to `accept` by the
developer, recorded as AR-01 in § Accepted Risks Log with the risk stated, the reasons it is taken,
and the condition that should trigger revisiting it.

The register's final shape is **73 mitigated + 1 accepted = 74 dispositioned**, which satisfies
`CLAUDE.md`: every row now either names an enforcing check that exists and asserts what the row
claims, or carries `accept` with a rationale. Phase 4 is threat-secure. The security enforcing gate
is cleared.

**Original sign-off, retained:**

**Approval:** withheld pending closure of T-4-19, T-4-40, T-4-45, and T-4-66. Each closes either by
writing the named check or by re-disposing the row to `accept` with a rationale — a decision for the
plan author or the developer, not for this audit.

This is a mechanical verification that each `mitigate` row's named check exists and asserts its
claim. It is **not** a human checkpoint ruling, and it does not close **D4-15**, which was re-presented
at Phase 6's GATE-02 on 2026-08-31 and **declined** — recorded, terminally, as `RULING NOT PERFORMED`.
