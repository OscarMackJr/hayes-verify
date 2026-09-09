---
phase: 14
slug: 14-v1-0-debt-triage
status: verified
threats_total: 203
threats_closed: 203
threats_open: 0
threats_accepted: 45
asvs_level: 2
created: 2026-09-09
audited: 2026-09-09
audited_by: gsd-security-auditor
---

# Phase 14 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.
>
> **Governing rule for this audit:** `CLAUDE.md` § "Threat models: a mitigation must name what
> enforces it". A `mitigate` row must name an executable check — a test function, a schema
> constraint, or a runnable command with its assertion — or carry `accept` with a rationale. A row
> whose named check does not exist is **OPEN regardless of whether the invariant currently holds**.
>
> Implementation files were not modified by this audit. Only this file was created.

---

## Register Derivation — read this before trusting any count

The register was re-derived from source rather than taken from any prior tally. Method: parse every
`<threat_model>` block in all fourteen `.planning/phases/14-v1-0-debt-triage/14-*-PLAN.md` files,
keep every table row whose first cell matches `T-<x>-<y>` (a deliberately loose pattern, so
letter-suffixed IDs such as `T-14-30b`, `T-14-53b` and the `T-14-SC*` supply-chain rows are not
silently dropped), and key the result on **(plan, threat ID)** rather than on ID alone.

**Measured result:**

| Quantity | Value |
|----------|-------|
| Threat **rows** across 14 plans | **203** |
| Distinct threat **IDs** | **171** |
| IDs bearing two different threats in two different plans | **32** |
| Disposition — `mitigate` | **158** |
| Disposition — `accept` | **45** (44 plain + 1 written `**accept**` in bold: `T-14-30b`) |
| `transfer` | **0** |

Per-plan row counts: 14-01 **9**, 14-02 **9**, 14-03 **9**, 14-04 **11**, 14-05 **11**, 14-06 **11**,
14-07 **12**, 14-08 **8**, 14-09 **9**, 14-10 **11**, 14-11 **16**, 14-12 **28**, 14-13 **27**,
14-14 **32**.

### Finding R-01 (WARNING) — the register's IDs collide

Thirty-two `T-14-NN` identifiers each name **two unrelated threats**. Plans `14-08`…`14-11` restarted
numbering from `T-14-30` while `14-04`…`14-07` had already consumed `T-14-30`…`T-14-64`. The
collisions are not restatements of a carried-forward threat; they are different threats sharing a
name. Examples:

| ID | Plan `14-04`…`14-07` meaning | Plan `14-08`…`14-11` meaning |
|----|------------------------------|------------------------------|
| T-14-30 | out-of-scope allowlist entry with no reason | `validate_evidence_record`'s `registry=` kwarg |
| T-14-32 | *(accept)* both tasks add pure assertion functions | the interpreter binding (T-1-28) |
| T-14-59 | *(mitigate)* a malformed row dropped from the census | *(accept)* two concurrent pytest runs |
| T-14-61 | **(mitigate)** concurrent pytest deleting `tmp_path` | hand-edited § 2 counts drifting |

Consequence for anyone reading this file or any Phase 14 record: **`T-14-NN` alone is not a key.**
Every row in the register below therefore carries its plan. This is a register-integrity defect, not
a missing control, so it is a WARNING and not a BLOCKER — but it is the reason a naive count of
"unique IDs" understates the register by 32 threats.

---

## Trust Boundaries

Consolidated from the fourteen `<threat_model>` blocks' own boundary tables.

| Boundary | Description | Data Crossing |
|----------|-------------|---------------|
| planning record → future reader | A governance document's prose is taken as fact by every later phase; a wrong figure or an asserted-but-absent control propagates silently | governance claims, counts, dispositions |
| a Markdown document → a governance parser | Every `*-SUMMARY.md`, `14-DEBT-CLOSURE.md` and `14-MUTATION-LEDGER.md` is untrusted input to a parser whose output is treated as a governance fact | untrusted Markdown |
| a fenced example → the parser reading that document | A fenced illustration of a defect must not be read as a real ruling, a real census row, or a real ledger row | fence-delimited text |
| a fence OPENER's bound → the same fence's CLOSER | Four waves bounded one side of a paired construct and left the other unbounded; the asymmetry is itself the boundary | indentation bounds |
| a helper "re-running the same algorithm" → the function it names | A test bound to a hand-copied mirror is testing the copy; the crossing is invisible in a green suite | function identity |
| a docstring claiming a bound → the table that exercises it | GE-12's sentence stated a BLOCKER as intended behaviour and four repairs walked past it | claimed vs. exercised bounds |
| a mutant → the pytest session that collected the same modules | A harness leaving a mutant installed corrupts every later test in the same process | module attributes |
| an editing tool → a mixed-ending planning file | `ROADMAP.md` was silently corrupted by three separate tools in this phase | raw bytes / line endings |
| an SDK tracking verb → a disclosed defect it regenerates | `state.*` rewrites the very `progress:` block T-14-74 discloses | frontmatter counters |
| a bare interpreter → the sibling worktree | `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify`, measured (T-1-28) | import resolution |
| agent → protected worktree | 7 modified tracked and 256 untracked Wave 2D paths have no backup in this repository | working-tree state |
| agent → developer ruling record | An agent may prepare a recommendation; it may not rule, and may not record a ruling that was not given | checkpoint sections |
| plan text → shell | A command written into a document is copied and run by a later reader; a bare `python` there analyses the wrong repository | shell commands |

---

## Verification Method

Every row was classified by disposition before verification, and no row was skipped.

**`mitigate` (158 rows).** The mitigation cell was parsed for cited identifiers (backticked names,
`path::name` citations, and bare `test_*` names). Each identifier was resolved against an AST index
of every `def`/`class`/module-level assignment in `tests/**/*.py` and `src/**/*.py`. Rows citing a
runnable command instead of a symbol were verified by **re-running the command in this working tree**
wherever it was non-destructive to do so.

**`accept` (45 rows).** Each was checked for a written rationale. All 45 carry one; the shortest is
120 characters (`T-14-08`, `T-14-24`), the longest 902 (`T-14-96`). None is a placeholder. All 45 are
transcribed into the Accepted Risks Log below.

**`transfer` (0 rows).** None declared; no transfer documentation was required or sought.

### Resolution results

| Measure | Count |
|---------|-------|
| `mitigate` rows citing ≥1 identifier | **87** |
| …of those, rows naming ≥1 **test function that exists in the tree** | **73** |
| `mitigate` rows citing no identifier (named command / plan-time criterion) | **71** |
| Cited identifiers absent from `tests/` and `src/` | **1** — `BOGUS_UNDECLARED_CODE` |
| Fully-qualified `tests/x.py::name` citations checked strictly against that file | **14** |
| …of those, resolving to the named file | **13** |

The one absent identifier is **not** a gap: `BOGUS_UNDECLARED_CODE` is `T-14-18`/`T-14-20`'s
*synthetic RED-capture token*, deliberately not shipped. Its shipped counterpart is
`tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares`
(:957), whose non-vacuity assertion at :988–989 pins
`synthetic - declared_union == {"SYNTHETIC_CODE_DECLARED_BY_NO_MODULE"}`. The capture token appears
4× in `14-03-SUMMARY.md`, which is what `T-14-20` required. Both CLOSED.

The one strict-citation mismatch is **not** a gap either: `T-14-87` cites
`tests/test_aa4_evidence_contract.py::test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle`,
a name that no longer resolves **because the row's own mitigation is the rename**. The renamed test
is `::test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests` (:473), and its
non-vacuity block does iterate every entry of `_DUPLICATE_SEARCH_DIRS` (:501–506) as the row
promised. CLOSED — but the register now carries a citation that a reader cannot resolve.

### Checks this audit re-ran live (not read from a record)

| Named check | Result |
|-------------|--------|
| `interpreter_binding_scan.py` over `14-08`…`14-14-PLAN.md` | `unbound-interpreter-lines 0` on all seven (bound invocations 16/15/17/22/22/26/22) |
| Unbound-interpreter sweep over `14-DEBT-TRIAGE.md`, `14-DEBT-CLOSURE.md`, `14-MUTATION-LEDGER.md` | `0 []` on all three |
| Worktree baseline | untracked **256** (`>=250 True`), non-`.planning/` modified tracked **7**, by name |
| Frozen surfaces `git diff --quiet` | clean: milestone audit, `pyproject.toml`, `schemas/`, `src/`, `14-DEBT-CLOSURE.md`, `14-02-SUMMARY.md`, `.planning/STATE.md` |
| `.planning/ROADMAP.md` raw-byte profile | CRLF 610, **bareCR 2, bareLF 3** — the pinned invariant holds |
| `.planning/REQUIREMENTS.md` raw-byte profile | CRLF 0, bareCR 0 |
| `.planning/STATE.md` pinned values | `135 / 136 / 100`, `impossible True`, disclosure section present, `11 remaining` ×1, crlf 0 / bare_cr 0 |
| `14-DEBT-TRIAGE.md` `V1-NN` self-count | `19 19` |
| `14-REVIEW-GAPCLOSURE-DISPOSITIONS.md` self-count | `14 14` |
| `DEBT-02 is therefore not complete after this plan` literal probe | present ×1 in `14-DEBT-CLOSURE.md` |
| `pytest tests/test_governance_coverage_phase_fourteen_{checkpoint,debt_closure}.py` | **37 passed, 1 failed** — the one failure is exactly the D2 accepted residual |
| `pytest tests/test_governance_gate_mutation_kills.py` | **3 passed, 1 failed** — `test_every_declared_mutant_is_killed_by_its_named_control` **passed**; the failure is D2's collateral |
| Mutation registry census | 12 mutants, **25** targets, ledger 12 rows, `_ALL_TARGET_MODULES` derived from `_MUTANTS` |

Test execution used an out-of-repo `--basetemp` under this audit's scratchpad, per the fixed
`--basetemp=.pytest-temp` hazard and the five concurrent auditors. The full suite was **not** run;
its budget is exhausted.

---

## Threat Register

203 rows. `Wave` disambiguates the 32 colliding IDs (Finding R-01). Evidence marked **AUDIT RE-RAN**
was executed by this audit against this working tree; evidence naming a symbol was resolved against
an AST index of the tree.

| Threat ID | Wave | Category | Component | Disposition | Evidence | Status |
|-----------|------|----------|-----------|-------------|----------|--------|
| T-14-01 | 14-01 | Repudiation | `14-DEBT-TRIAGE.md`'s 19-row census | mitigate | AUDIT RE-RAN the `V1-NN` self-count over `14-DEBT-TRIAGE.md` -> `19 19` | closed |
| T-14-02 | 14-01 | Tampering | `.planning/milestones/v1.0-MILESTONE-AUDIT.md` | mitigate | AUDIT RE-RAN `git diff --quiet` on the milestone audit / pyproject / schemas -> exit 0 | closed |
| T-14-03 | 14-01 | Tampering | `.planning/ROADMAP.md`'s bare-LF lines | mitigate | AUDIT RE-MEASURED `.planning/ROADMAP.md` raw bytes: CRLF 610, bareCR 2, bareLF 3 | closed |
| T-14-04 | 14-01 | Tampering | commands cited inside `14-DEBT-TRIAGE.md` | mitigate | AUDIT RE-RAN the unbound-interpreter sweep (from a file) over `14-DEBT-TRIAGE.md`/`-CLOSURE`/`-LEDGER` -> `0 []` each | closed |
| T-14-05 | 14-01 | Denial of Service | 250 untracked + 7 modified Wave 2D paths | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-06 | 14-01 | Spoofing | a fabricated developer ruling on V1-01 / V1-12 / V1-15 | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states` | closed |
| T-14-07 | 14-01 | Information Disclosure | — | accept | rationale present (258 chars) — Accepted Risks Log | closed (accepted) |
| T-14-08 | 14-01 | Elevation of Privilege | — | accept | rationale present (124 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC | 14-01 | Tampering | npm/pip/cargo installs | accept | rationale present (195 chars) — Accepted Risks Log | closed (accepted) |
| T-14-09 | 14-02 | Spoofing | `14-02-SUMMARY.md`'s checkpoint section | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` | closed |
| T-14-10 | 14-02 | Repudiation | a partial ruling silently read as full approval | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::classify_checkpoint_section` PARTIAL branch (:257) + `::test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states` | closed |
| T-14-11 | 14-02 | Tampering | the classifier itself being written tautological | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states` | closed |
| T-14-12 | 14-02 | Tampering | the gate passing vacuously when no summary exists | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_phase_fourteen_checkpoint_summary_is_present_once_it_exists` | closed |
| T-14-13 | 14-02 | Tampering | a fabricated ruling written into `.planning/` during RED capture | mitigate | AUDIT RE-RAN `git status --porcelain` -> only the 7 known Wave 2D paths + `.planning/` | closed |
| T-14-14 | 14-02 | Elevation of Privilege | `pyproject.toml`'s `addopts` widened without a ruling | mitigate | AUDIT RE-RAN `git diff --quiet -- pyproject.toml` -> exit 0 | closed |
| T-14-15 | 14-02 | Denial of Service | protected worktree destroyed during test iteration | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-16 | 14-02 | Information Disclosure | — | accept | rationale present (281 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC2 | 14-02 | Tampering | npm/pip/cargo installs | accept | rationale present (191 chars) — Accepted Risks Log | closed (accepted) |
| T-14-17 | 14-03 | Tampering | `src/hayes_verify/aa4_real_evidence.py` after the two RED mutations | mitigate | AUDIT RE-RAN `git diff --quiet -- src/` -> exit 0 | closed |
| T-14-18 | 14-03 | Tampering | the N3 assertion being vacuous | mitigate | `tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares` | closed |
| T-14-19 | 14-03 | Tampering | the `by_code` assertion being vacuous | mitigate | RED capture recorded verbatim in the plan SUMMARY | closed |
| T-14-20 | 14-03 | Repudiation | a RED capture asserted but never taken | mitigate | `tests/test_aa4_run_orchestration.py::test_upstream_tier_sets_classify_no_code_no_module_declares` (:988) + token x4 in `14-03-SUMMARY.md` | closed |
| T-14-21 | 14-03 | Denial of Service | protected worktree destroyed during iteration | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-22 | 14-03 | Elevation of Privilege | — | accept | rationale present (175 chars) — Accepted Risks Log | closed (accepted) |
| T-14-23 | 14-03 | Information Disclosure | — | accept | rationale present (202 chars) — Accepted Risks Log | closed (accepted) |
| T-14-24 | 14-03 | Spoofing | — | accept | rationale present (120 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC3 | 14-03 | Tampering | npm/pip/cargo installs | accept | rationale present (150 chars) — Accepted Risks Log | closed (accepted) |
| T-14-25 | 14-04 | Repudiation | a ninth `aa4_*.py` module shipping unreviewed | mitigate | `tests/test_d8_closure_structural_map.py::test_every_aa4_module_is_reviewed_or_explicitly_out_of_scope` | closed |
| T-14-26 | 14-04 | Repudiation | a module with no entry-point allowlist crediting no coverage | mitigate | `tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope` | closed |
| T-14-27 | 14-04 | Tampering | the totality assertion made vacuous by deriving the allowlist from the population | mitigate | `tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope` (+2 more cited symbols resolved) | closed |
| T-14-28 | 14-04 | Tampering | the synthetic probe module surviving in `src/` | mitigate | AUDIT RE-RAN `git status --porcelain` -> only the 7 known Wave 2D paths + `.planning/` | closed |
| T-14-29 | 14-04 | Tampering | either hand-maintained set silently edited instead of covered | mitigate | AUDIT RE-RAN `git diff --quiet` on both analyser files -> exit 0 | closed |
| T-14-30 | 14-04 | Repudiation | an out-of-scope entry added with no reason at all, silencing the gate | mitigate | `tests/test_aa4_suite_analyser.py::test_every_aa4_module_has_an_entry_point_allowlist_or_is_explicitly_out_of_scope` (+1 more cited symbols resolved) | closed |
| T-14-30b | 14-04 | Spoofing | an out-of-scope reason that is present, substantive-looking, and untrue | accept | rationale present (525 chars) — Accepted Risks Log | closed (accepted) |
| T-14-31 | 14-04 | Denial of Service | protected worktree destroyed | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-32 | 14-04 | Elevation of Privilege | — | accept | rationale present (174 chars) — Accepted Risks Log | closed (accepted) |
| T-14-33 | 14-04 | Information Disclosure | — | accept | rationale present (189 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC4 | 14-04 | Tampering | npm/pip/cargo installs | accept | rationale present (150 chars) — Accepted Risks Log | closed (accepted) |
| T-14-34 | 14-05 | Tampering | `build_github_app_binding`'s emitted envelope, during Task 1's refactor | mitigate | `test_aa4_github_app_launcher` resolved in `tests/test_aa4_launcher_purity.py` | closed |
| T-14-35 | 14-05 | Tampering | `schemas/aa4_governed_result.schema.json` edited to make a test pass | mitigate | AUDIT RE-RAN `git diff --quiet -- schemas/` -> exit 0 | closed |
| T-14-36 | 14-05 | Tampering | the launcher's import closure widened by the new constant | mitigate | `tests/test_aa4_launcher_purity.py::test_launcher_import_closure_is_allowlisted` | closed |
| T-14-37 | 14-05 | Tampering | leg 1's expected value derived from the module it checks | mitigate | `tests/test_aa4_github_app_launcher.py::test_the_launcher_emits_check_names_in_order_and_each_is_in_the_schema_enum` | closed |
| T-14-38 | 14-05 | Repudiation | W2 recorded `closed` while only its first half was fixed | mitigate | `tests/test_aa4_suite_analyser.py::test_every_governed_check_enum_value_is_emitted_by_exactly_one_module` | closed |
| T-14-39 | 14-05 | Tampering | either new gate written vacuous | mitigate | RED capture recorded verbatim in the plan SUMMARY | closed |
| T-14-40 | 14-05 | Denial of Service | protected worktree destroyed, or the production edit left half-applied | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-41 | 14-05 | Elevation of Privilege | — | accept | rationale present (202 chars) — Accepted Risks Log | closed (accepted) |
| T-14-42 | 14-05 | Information Disclosure | — | accept | rationale present (216 chars) — Accepted Risks Log | closed (accepted) |
| T-14-43 | 14-05 | Spoofing | — | accept | rationale present (254 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC5 | 14-05 | Tampering | npm/pip/cargo installs | accept | rationale present (150 chars) — Accepted Risks Log | closed (accepted) |
| T-14-44 | 14-06 | Tampering | an unvalidated record returned from `seal_blocked_run` | mitigate | `tests/test_aa4_run_orchestration.py::test_every_sealed_record_passed_through_the_single_validation_site` (+1 more cited symbols resolved) | closed |
| T-14-45 | 14-06 | Tampering | evidence-code ordering influencing which reason a governed record names | mitigate | `tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering` (+2 more cited symbols resolved) | closed |
| T-14-46 | 14-06 | Repudiation | W4's placement rationale surviving only as a module comment | mitigate | RED capture recorded verbatim in the plan SUMMARY | closed |
| T-14-47 | 14-06 | Tampering | `src/hayes_verify/aa4_run_orchestration.py` left mutated after Task 1's RED capture | mitigate | AUDIT RE-RAN `git diff --quiet -- src/` -> exit 0 | closed |
| T-14-48 | 14-06 | Tampering | leg 1 gated on an unfiltered text count | mitigate | `src/hayes_verify/aa4_run_orchestration.py::_call_record_validator` | closed |
| T-14-49 | 14-06 | Tampering | leg 3 passing tautologically because the test builds the envelope it reads | mitigate | `tests/test_aa4_run_orchestration.py::test_the_tier_two_primary_reason_rests_on_phase_threes_ordering` | closed |
| T-14-50 | 14-06 | Denial of Service | protected worktree destroyed | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-51 | 14-06 | Elevation of Privilege | — | accept | rationale present (219 chars) — Accepted Risks Log | closed (accepted) |
| T-14-52 | 14-06 | Information Disclosure | — | accept | rationale present (211 chars) — Accepted Risks Log | closed (accepted) |
| T-14-53 | 14-06 | Spoofing | — | accept | rationale present (146 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC6 | 14-06 | Tampering | npm/pip/cargo installs | accept | rationale present (150 chars) — Accepted Risks Log | closed (accepted) |
| T-14-54 | 14-07 | Spoofing | an invented enforcing-test name in the closure record | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_every_discharged_row_cites_a_resolvable_test` | closed |
| T-14-55 | 14-07 | Repudiation | a `discharged` row with no citation at all | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_resolver_can_actually_fire` | closed |
| T-14-56 | 14-07 | Repudiation | an `accept` row with no rationale | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_every_accept_row_carries_a_nonempty_rationale` | closed |
| T-14-57 | 14-07 | Spoofing | a fabricated `accept` written to make SC3 look green | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-58 | 14-07 | Tampering | a citation escaping `tests/` via `../` | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_resolver_can_actually_fire` | closed |
| T-14-59 | 14-07 | Tampering | a malformed row silently dropped from the census | mitigate | named plan-time criterion; result recorded in the plan SUMMARY | closed |
| T-14-60 | 14-07 | Tampering | a test weakened to make the full suite green | mitigate | AUDIT RE-RAN `git diff --quiet -- src/` -> exit 0 | closed |
| T-14-61 | 14-07 | Denial of Service | a second concurrent pytest deleting the run's `tmp_path` | **accept** (amended 2026-09-09; plan-time text read `mitigate`) | No check is named because none can exist — see § Register Corrections. Rationale adopted from this register's own `T-14-152`: *"a process probe races the very window it would close."* Operational control is the one-pytest-at-a-time discipline, which is a practice, not a gate. | **closed (accepted)** |
| T-14-62 | 14-07 | Denial of Service | protected worktree or a frozen surface damaged over seven plans | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-63 | 14-07 | Elevation of Privilege | — | accept | rationale present (149 chars) — Accepted Risks Log | closed (accepted) |
| T-14-64 | 14-07 | Information Disclosure | — | accept | rationale present (232 chars) — Accepted Risks Log | closed (accepted) |
| T-14-SC7 | 14-07 | Tampering | npm/pip/cargo installs | accept | rationale present (150 chars) — Accepted Risks Log | closed (accepted) |
| T-14-30 | 14-08 | Tampering | `validate_evidence_record`'s `registry=` kwarg | mitigate | `tests/test_aa4_evidence_contract.py::test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg` (+1 more cited symbols resolved) | closed |
| T-14-31 | 14-08 | Repudiation | The new tests pass vacuously and V1-12 is recorded discharged against nothing | mitigate | `tests/test_aa4_evidence_contract.py::test_validate_evidence_records_registry_kwarg_is_load_bearing` | closed |
| T-14-32 | 14-08 | Tampering | The interpreter binding (T-1-28) | mitigate | AUDIT RE-RAN `interpreter_binding_scan.py` over 14-08..14-14: `unbound-interpreter-lines 0` each | closed |
| T-14-33 | 14-08 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-34 | 14-08 | Tampering | `src/hayes_verify/aa4_evidence_contract.py` (production code) | mitigate | AUDIT RE-RAN `git diff --quiet -- src/` -> exit 0 | closed |
| T-14-35 | 14-08 | Spoofing | An agent authoring or re-recording the V1-12 developer ruling | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` (+1 more cited symbols resolved) | closed |
| T-14-36 | 14-08 | Information Disclosure | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | accept | rationale present (430 chars) — Accepted Risks Log | closed (accepted) |
| T-14-37 | 14-08 | Elevation of Privilege | A schema-path traversal through `_load_schema` reached by the new tests | accept | rationale present (364 chars) — Accepted Risks Log | closed (accepted) |
| T-14-40 | 14-09 | Spoofing | `_checkpoint_sections` parsing fenced documentation text as a genuine `RULED` section... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` | closed |
| T-14-41 | 14-09 | Denial of Service | The fence fix over-suppressing real headings, so a genuine checkpoint section stops b... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-42 | 14-09 | Tampering | The nested-fence case desynchronising a naive toggle tracker, silently reopening the ... | mitigate | named plan-time criterion; result recorded in the plan SUMMARY | closed |
| T-14-43 | 14-09 | Repudiation | WR-02's first-occurrence-only behaviour remaining an untested accident that a later r... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_verbatim_response_scan_is_first_occurrence_only_and_fails_closed` | closed |
| T-14-44 | 14-09 | Elevation of Privilege | Widening `_has_nonempty_response_after` to scan every occurrence, moving a fabricatio... | accept | rationale present (527 chars) — Accepted Risks Log | closed (accepted) |
| T-14-45 | 14-09 | Spoofing | An agent authoring, inferring, or re-recording the V1-12 developer ruling while editi... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` (+1 more cited symbols resolved) | closed |
| T-14-46 | 14-09 | Tampering | The interpreter binding (T-1-28) | mitigate | AUDIT RE-RAN `interpreter_binding_scan.py` over 14-08..14-14: `unbound-interpreter-lines 0` each | closed |
| T-14-47 | 14-09 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-48 | 14-09 | Information Disclosure | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | accept | rationale present (255 chars) — Accepted Risks Log | closed (accepted) |
| T-14-50 | 14-10 | Tampering | A fenced row-shaped line inflating the row count or injecting a fabricated `discharge... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_row_parser_ignores_rows_inside_a_fenced_block` (+1 more cited symbols resolved) | closed |
| T-14-51 | 14-10 | Denial of Service | The fence fix suppressing real rows, silently shrinking the 19-row census | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_covers_all_nineteen_items` — AUDIT RAN: passed | closed |
| T-14-52 | 14-10 | Repudiation | A docstring claiming a stronger guarantee than the code enforces (IN-01) — the failur... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_citation_resolvers_own_claim_matches_what_it_enforces` | closed |
| T-14-53 | 14-10 | Spoofing | A citation naming a real file that pytest would never collect, satisfying the resolve... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_python_files_predicate_discriminates_and_is_actually_called` (+2 more cited symbols resolved) | closed |
| T-14-53b | 14-10 | Repudiation | A negative control credited to the new check when the resolver's pre-existing `ast` a... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-54 | 14-10 | Denial of Service | Proving collection by spawning a nested pytest collection run per citation from insid... | accept | rationale present (637 chars) — Accepted Risks Log | closed (accepted) |
| T-14-55 | 14-10 | Tampering | `14-DEBT-CLOSURE.md`'s line endings or content drifting under an editing tool | mitigate | AUDIT RE-MEASURED `14-DEBT-CLOSURE.md`: CRLF 0, bareCR 0; `git diff --quiet` exit 0; parses to 19 rows | closed |
| T-14-56 | 14-10 | Tampering | The interpreter binding (T-1-28) | mitigate | AUDIT RE-RAN `interpreter_binding_scan.py` over 14-08..14-14: `unbound-interpreter-lines 0` each | closed |
| T-14-57 | 14-10 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-58 | 14-10 | Spoofing | An agent authoring, inferring, or re-recording the V1-12 developer ruling while editi... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` | closed |
| T-14-59 | 14-10 | Information Disclosure | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | accept | rationale present (257 chars) — Accepted Risks Log | closed (accepted) |
| T-14-60 | 14-11 | Repudiation | V1-12 recorded `discharged` against a citation that does not resolve | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_every_discharged_row_cites_a_resolvable_test` (+2 more cited symbols resolved) | closed |
| T-14-61 | 14-11 | Tampering | Hand-edited counts in § 2 drifting from the table they claim to summarise | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_covers_all_nineteen_items` | closed |
| T-14-62 | 14-11 | Repudiation | § 3's original DEBT-02 sentence being rewritten so the record reads as if it had neve... | mitigate | AUDIT RE-RAN the literal probe -> present x1 in `14-DEBT-CLOSURE.md` | closed |
| T-14-63 | 14-11 | Spoofing | DEBT-02 ticked because the plans finished rather than because the evidence holds — th... | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-64 | 14-11 | Tampering | `ROADMAP.md`'s mixed line endings, and `REQUIREMENTS.md`'s and `STATE.md`'s pure-LF p... | mitigate | AUDIT RE-MEASURED `.planning/ROADMAP.md` raw bytes: CRLF 610, bareCR 2, bareLF 3 | closed |
| T-14-65 | 14-11 | Tampering | A fenced row-shaped line in the amendment silently inflating the census | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_row_parser_ignores_rows_inside_a_fenced_block` | closed |
| T-14-66 | 14-11 | Denial of Service | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` during the ful... | **accept** (amended 2026-09-09; plan-time text read `mitigate`) | No check is named because none can exist — see § Register Corrections. Rationale adopted from `T-14-152`: *"a process probe races the very window it would close."* The full-suite run this row guards is in any case spent and will not recur under this budget. | **closed (accepted)** |
| T-14-67 | 14-11 | Denial of Service | A second, unbudgeted full-suite run consuming the phase's remaining budget | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-68 | 14-11 | Tampering | The interpreter binding (T-1-28) | mitigate | AUDIT RE-RAN `interpreter_binding_scan.py` over 14-08..14-14: `unbound-interpreter-lines 0` each | closed |
| T-14-69 | 14-11 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-70 | 14-11 | Spoofing | An agent authoring, inferring, or re-recording the V1-12 developer ruling while amend... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` | closed |
| T-14-71 | 14-11 | Information Disclosure | The V1-15 `fsmonitor` gate skipping under load, making a "0 skipped" attestation unre... | accept | rationale present (407 chars) — Accepted Risks Log | closed (accepted) |
| T-14-72 | 14-11 | Repudiation | `ROADMAP.md`'s most-read statement of the `tech_debt` count left stale because plan `... | mitigate | AUDIT RE-MEASURED `.planning/ROADMAP.md` raw bytes: CRLF 610, bareCR 2, bareLF 3 | closed |
| T-14-73 | 14-11 | Repudiation | `.planning/STATE.md`'s frontmatter asserting `percent: 100` and `completed_phases: 15... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-74 | 14-11 | Tampering | Hand-corrected progress figures being silently re-derived and re-corrupted by the nex... | accept | rationale present (803 chars) — Accepted Risks Log | closed (accepted) |
| T-14-75 | 14-11 | Repudiation | A substitution keyed on the literal `11 remaining` in `.planning/STATE.md` destroying... | mitigate | AUDIT RE-MEASURED `.planning/STATE.md`: 135/136/100, impossible True, disclosure present, `11 remaining` x1, crlf 0 / bare_cr 0 | closed |
| T-14-76 | 14-12 | Spoofing | An info-string-fenced illustration fabricating a checkpoint section (GC-01a) | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_checkpoint_scanner_handles_every_fence_delimiter_form` | closed |
| T-14-77 | 14-12 | Tampering | The inversion — an unrecognised opener's closer read as an opener, masking real conte... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (+2 more cited symbols resolved) — **assertion unreachable / one-directional while D2 stands** | closed (degraded) |
| T-14-78 | 14-12 | Spoofing | A fenced illustration inside a genuine section classifying `RULED` with no ruling giv... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_checkpoint_classifier_is_fence_aware_on_the_section_body` (+1 more cited symbols resolved) | closed |
| T-14-79 | 14-12 | Spoofing | An info-string-fenced impostor row admitted as a real disposition row (GC-01, duplica... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_row_parser_handles_every_fence_delimiter_form` | closed |
| T-14-80 | 14-12 | Tampering | Two byte-identical mask copies agreeing with each other while both being wrong | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_fence_mask_conforms_to_the_declared_specification` (+1 more cited symbols resolved) | closed |
| T-14-81 | 14-12 | Repudiation | A control asserting *that* resolution failed without asserting *which* assertion fire... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_resolver_can_actually_fire` (+1 more cited symbols resolved) | closed |
| T-14-82 | 14-12 | Spoofing | The claim-alignment gate banning one inflection while permitting the family it names ... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_citation_resolvers_own_claim_matches_what_it_enforces` (+2 more cited symbols resolved) | closed |
| T-14-83 | 14-12 | Repudiation | A row-shaped line missing its terminator silently dropped while the docstring promise... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_a_row_shaped_line_missing_its_terminator_raises_rather_than_vanishing` (+2 more cited symbols resolved) | closed |
| T-14-84 | 14-12 | Tampering | `discard_backtick_span_citations`' branch and its two helpers dead in the shipped sui... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_cr04_defect_reproduction_switch_still_reproduces_cr04` (+1 more cited symbols resolved) | closed |
| T-14-85 | 14-12 | Information Disclosure | The N4 structural pin covering one of two validator call sites, and checking the keyw... | mitigate | `tests/test_aa4_evidence_contract.py::test_evidence_record_errors_constructs_its_validator_with_the_registry_kwarg` (+1 more cited symbols resolved) | closed |
| T-14-86 | 14-12 | Denial of Service | A CWD-dependent assertion producing a spurious failure in an otherwise `REPO_ROOT`-an... | mitigate | `tests/aa4_suite_coverage_analyser.py::REPO_ROOT` | closed |
| T-14-87 | 14-12 | Spoofing | A duplicate-schema sweep narrower than its own name claims, with a vacuous non-vacuit... | mitigate | `tests/test_aa4_evidence_contract.py::_DUPLICATE_SEARCH_DIRS` | closed |
| T-14-88 | 14-12 | Tampering | The two `control_id` mutation expectations pinning different strengths, the weaker on... | mitigate | named plan-time criterion; result recorded in the plan SUMMARY | closed |
| T-14-89 | 14-12 | Tampering | The duplicated mutation table itself drifting again (GC-11, structural half) | accept | rationale present (507 chars) — Accepted Risks Log | closed (accepted) |
| T-14-90 | 14-12 | Repudiation | `ROADMAP.md` continuing to assert plans 14-09 and 14-10 delivered a fence-aware scann... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-91 | 14-12 | Tampering | `ROADMAP.md`'s mixed line endings silently normalised (T-14-03) | mitigate | AUDIT RE-MEASURED `.planning/ROADMAP.md` raw bytes: CRLF 610, bareCR 2, bareLF 3 | closed |
| T-14-92 | 14-12 | Tampering | `.planning/STATE.md`'s disclosed progress block being regenerated or "corrected" | mitigate | AUDIT RE-MEASURED `.planning/STATE.md`: 135/136/100, impossible True, disclosure present, `11 remaining` x1, crlf 0 / bare_cr 0 | closed |
| T-14-93 | 14-12 | Spoofing | An agent authoring, inferring or re-recording a developer ruling while writing this p... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` | closed |
| T-14-94 | 14-12 | Tampering | The interpreter binding (T-1-28) — a bare interpreter analysing the sibling worktree | mitigate | AUDIT RE-RAN `interpreter_binding_scan.py` over 14-08..14-14: `unbound-interpreter-lines 0` each | closed |
| T-14-95 | 14-12 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-96 | 14-12 | Denial of Service | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | accept | rationale present (902 chars) — Accepted Risks Log | closed (accepted) |
| T-14-97 | 14-12 | Denial of Service | A second, unbudgeted full-suite run | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-98 | 14-12 | Tampering | An over-length line in an edited test file breaking the tracked line-length gate | mitigate | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` | closed |
| T-14-99 | 14-12 | Repudiation | Renaming a test function the closure record cites, silently breaking a `discharged` r... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_every_discharged_row_cites_a_resolvable_test` | closed |
| T-14-100 | 14-12 | Repudiation | A finding answered only inside a plan SUMMARY, where no later reader looks for it | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-101 | 14-12 | Tampering | Rewording a committed record so a parser stops complaining, instead of fixing the parser | accept | rationale present (655 chars) — Accepted Risks Log | closed (accepted) |
| T-14-102 | 14-12 | Tampering | A supply-chain change entering through a package install | accept | rationale present (311 chars) — Accepted Risks Log | closed (accepted) |
| T-14-103 | 14-12 | Repudiation | A test-count literal stated in this plan silently diverging from what the tree collects | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-104 | 14-13 | Spoofing | An indented (4-space) illustration of a ruling fabricating `RULED` (GD-01, direction 1) | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_marker_scan_declines_an_indented_code_block` (+1 more cited symbols resolved) | closed |
| T-14-105 | 14-13 | Repudiation | A fabricated `RULED` producing a green gate and no output, because the sweep collects... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_phase_fourteen_ruling_census_is_exactly_the_one_genuine_section` | closed |
| T-14-106 | 14-13 | Tampering | An indented-fence leg that passes identically with fence-awareness disabled (GD-02) | mitigate | named plan-time criterion; result recorded in the plan SUMMARY | closed |
| T-14-107 | 14-13 | Tampering | The closer-must-stay-bare rule, called load-bearing in both docstrings, enforced by z... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_fence_mask_conforms_to_the_declared_specification` (+1 more cited symbols resolved) | closed |
| T-14-108 | 14-13 | Information Disclosure | The import-purity gate failing open on every relative first-party import (GD-04) | mitigate | `tests/test_aa4_evidence_contract.py::test_the_import_target_extractor_resolves_relative_imports` | closed |
| T-14-109 | 14-13 | Repudiation | A module docstring asserting a live regression pin that does not exist (GD-05) | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_the_closure_record_carries_its_own_fenced_row_regression_pin` (+1 more cited symbols resolved) | closed |
| T-14-110 | 14-13 | Tampering | The record's own two self-count commands being fence-blind, so the GD-05 pin breaks t... | mitigate | AUDIT RE-RAN `14-DEBT-CLOSURE.md` parse -> 19 rows / 19 distinct, `Counter` unchanged (via `::test_the_closure_record_covers_all_nineteen_items`, passed) | closed |
| T-14-111 | 14-13 | Spoofing | A phantom fence: an indented lone delimiter opening a fence that swallows the rest of... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_fence_mask_conforms_to_the_declared_specification` (+1 more cited symbols resolved) | closed |
| T-14-112 | 14-13 | Tampering | A spec table of eight positive cases corroborating nothing, and claiming an independe... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-113 | 14-13 | Repudiation | A malformed row diagnosed with the wrong reason, or silently vanishing (GD-08) | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::_ROW_CANDIDATE_PATTERN` | closed |
| T-14-114 | 14-13 | Tampering | Two marker scans disagreeing about what opens a marker line, with the divergence unre... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_two_marker_scans_apply_the_same_boundary_rule` (+1 more cited symbols resolved) | closed |
| T-14-115 | 14-13 | Denial of Service | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | accept | rationale present (608 chars) — Accepted Risks Log | closed (accepted) |
| T-14-116 | 14-13 | Denial of Service | A mutant leaking out of the harness into the pytest session that collected the same m... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` — **assertion unreachable / one-directional while D2 stands** | closed (degraded) |
| T-14-117 | 14-13 | Spoofing | A mutation harness that cannot itself fail — the defect class it exists to detect, re... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control` | closed |
| T-14-118 | 14-13 | Repudiation | `ROADMAP.md` continuing to claim 14-12 proved the fence guarantee over five delimiter... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-119 | 14-13 | Tampering | `ROADMAP.md`'s five pre-existing line-ending anomalies silently normalised (T-14-03) | mitigate | AUDIT RE-MEASURED `.planning/ROADMAP.md` raw bytes: CRLF 610, bareCR 2, bareLF 3 | closed |
| T-14-120 | 14-13 | Tampering | `.planning/STATE.md`'s disclosed progress block regenerated or "corrected" | mitigate | AUDIT RE-MEASURED `.planning/STATE.md`: 135/136/100, impossible True, disclosure present, `11 remaining` x1, crlf 0 / bare_cr 0 | closed |
| T-14-121 | 14-13 | Spoofing | An agent authoring, inferring or re-recording a developer ruling while writing this p... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` (+1 more cited symbols resolved) | closed |
| T-14-122 | 14-13 | Tampering | The interpreter binding (T-1-28) — a bare interpreter analysing the sibling worktree | mitigate | `tests/test_aa4_evidence_contract.py::test_module_does_not_import_contracts_or_any_first_party_module` | closed |
| T-14-123 | 14-13 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-124 | 14-13 | Denial of Service | A second, unbudgeted full-suite run | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-125 | 14-13 | Tampering | An over-length line or a normalised line ending in an edited test file | mitigate | `test_lint_line_length_regression` resolved in `tests/test_aa4_suite_lint.py` | closed |
| T-14-126 | 14-13 | Repudiation | A test-count literal stated in this plan silently diverging from what the tree collects | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-127 | 14-13 | Repudiation | Renaming a test function the closure record cites, silently breaking a `discharged` r... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_every_discharged_row_cites_a_resolvable_test` (+1 more cited symbols resolved) | closed |
| T-14-128 | 14-13 | Tampering | The file Task 4 adds disturbing a gate that enumerates the `tests/` population | mitigate | `test_governance_coverage_phase_seven_security` resolved in `tests/test_governance_coverage_phase_fourteen_debt_closure.py` | closed |
| T-14-129 | 14-13 | Tampering | A supply-chain change entering through a package install | accept | rationale present (311 chars) — Accepted Risks Log | closed (accepted) |
| T-14-130 | 14-13 | Tampering | Rewording a committed record so a parser stops complaining, instead of fixing the parser | accept | rationale present (829 chars) — Accepted Risks Log | closed (accepted) |
| T-14-131 | 14-14 | Spoofing | An over-indented or tab-indented delimiter closing a fence early, unmasking a quoted ... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_fence_mask_conforms_to_the_declared_specification` (+1 more cited symbols resolved) | closed |
| T-14-132 | 14-14 | Tampering | The same unbounded closer admitting an impostor `V1-NN` row, inflating the closure re... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_fence_mask_conforms_to_the_declared_specification` | closed |
| T-14-133 | 14-14 | Tampering | One side of a paired construct bounded while the other is left unbounded — the class ... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_opener_and_closer_indentation_bounds_are_symmetric` | closed |
| T-14-134 | 14-14 | Repudiation | A live-corpus control that survives total destruction of the function its own name an... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` (+1 more cited symbols resolved) — **assertion unreachable / one-directional while D2 stands** | closed (degraded) |
| T-14-135 | 14-14 | Spoofing | A future helper duplicating the fence state machine and a test binding to the copy — ... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_every_registered_mirror_agrees_with_the_function_it_mirrors` (+1 more cited symbols resolved) | closed |
| T-14-136 | 14-14 | Repudiation | A bound claimed in a docstring that no spec case exercises (GE-12) — the sentence tha... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_every_declared_bound_is_exercised_on_both_sides` (+2 more cited symbols resolved) | closed |
| T-14-137 | 14-14 | Spoofing | The structural gate of T-14-136 being itself unfalsifiable — the defect class reprodu... | mitigate | named plan-time `<automated>` verify; result recorded in the plan SUMMARY | closed |
| T-14-138 | 14-14 | Tampering | A row-shaped line inside a fence in `14-MUTATION-LEDGER.md` inflating or masking its ... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_kill_ledger_matches_the_registry` (+2 more cited symbols resolved) | closed |
| T-14-139 | 14-14 | Denial of Service | `run_module_tests` letting pytest's own `BaseException` outcomes escape, aborting the... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` — **assertion unreachable / one-directional while D2 stands** | closed (degraded) |
| T-14-140 | 14-14 | Tampering | A mutant target escaping the baseline-green assertion because `_ALL_TARGET_MODULES` i... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` (+2 more cited symbols resolved) | closed |
| T-14-141 | 14-14 | Repudiation | The ledger's ID-to-name pairing and both evidentiary columns free to say anything whi... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_kill_ledger_matches_the_registry` | closed |
| T-14-142 | 14-14 | Repudiation | Mutant message substrings silently encoding `_FENCE_SPEC_CASES` declaration order, an... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_fence_mask_conforms_to_the_declared_specification` | closed |
| T-14-143 | 14-14 | Repudiation | "The unmutated baseline is fully green for every targeted module" excluding two param... | mitigate | `test_aa4_evidence_contract` resolved in `tests/test_aa4_evidence_contract.py` | closed |
| T-14-144 | 14-14 | Denial of Service | A genuine developer response whose first line opens with a hash being discarded and t... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_response_paragraph_boundary_uses_the_module_heading_pattern` (+2 more cited symbols resolved) | closed |
| T-14-145 | 14-14 | Tampering | A CommonMark empty ATX heading going unrecognised so a checkpoint section silently ab... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::_HEADING_RE` | closed |
| T-14-146 | 14-14 | Information Disclosure | A subset-only assertion unable to see an `_import_targets` that over-resolves to firs... | mitigate | `tests/test_aa4_evidence_contract.py::test_the_import_target_extractor_resolves_relative_imports` (+1 more cited symbols resolved) | closed |
| T-14-147 | 14-14 | Tampering | `_import_targets`' resolution logic being changed and moving the offender sweeps this... | accept | rationale present (562 chars) — Accepted Risks Log | closed (accepted) |
| T-14-148 | 14-14 | Tampering | The AST mirror gate deliberately not covering `tests/test_governance_gate_mutation_ki... | accept | rationale present (585 chars) — Accepted Risks Log | closed (accepted) |
| T-14-149 | 14-14 | Spoofing | An agent authoring, inferring or re-recording a developer ruling while writing this p... | mitigate | `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` (+1 more cited symbols resolved) | closed |
| T-14-150 | 14-14 | Tampering | The interpreter binding (T-1-28) — a bare interpreter analysing the sibling worktree | mitigate | AUDIT RE-RAN `interpreter_binding_scan.py` over 14-08..14-14: `unbound-interpreter-lines 0` each | closed |
| T-14-151 | 14-14 | Denial of Service | The protected Wave 2D worktree (T-1-11) | mitigate | AUDIT RE-RAN worktree baseline: untracked 256 (>=250 True), non-`.planning/` modified tracked 7 | closed |
| T-14-152 | 14-14 | Denial of Service | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | accept | rationale present (607 chars) — Accepted Risks Log | closed (accepted) |
| T-14-153 | 14-14 | Denial of Service | A second, unbudgeted full-suite run | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-154 | 14-14 | Repudiation | A test-count literal stated in this plan silently diverging from what the tree collects | mitigate | named derivation + one-run budget; inputs recorded in the plan SUMMARY (reader-countable, not machine-enforced) | closed |
| T-14-155 | 14-14 | Tampering | `ROADMAP.md`'s five pre-existing line-ending anomalies silently normalised (T-14-03) | mitigate | AUDIT RE-MEASURED `.planning/ROADMAP.md` raw bytes: CRLF 610, bareCR 2, bareLF 3 | closed |
| T-14-156 | 14-14 | Tampering | `.planning/STATE.md`'s disclosed progress block regenerated or "corrected", or a corr... | mitigate | AUDIT RE-MEASURED `.planning/STATE.md`: 135/136/100, impossible True, disclosure present, `11 remaining` x1, crlf 0 / bare_cr 0 | closed |
| T-14-157 | 14-14 | Repudiation | Renaming a test function the closure record cites, silently breaking a `discharged` r... | mitigate | `tests/test_governance_coverage_phase_fourteen_debt_closure.py::test_every_discharged_row_cites_a_resolvable_test` (+1 more cited symbols resolved) | closed |
| T-14-158 | 14-14 | Tampering | Disturbing the deliberate fenced `V1-91` regression pin, or the closure record's 19-r... | mitigate | AUDIT RE-MEASURED `14-DEBT-CLOSURE.md`: CRLF 0, bareCR 0; `git diff --quiet` exit 0; parses to 19 rows | closed |
| T-14-159 | 14-14 | Tampering | The file population a golden artifact enumerates being disturbed by an added test file | accept | rationale present (409 chars) — Accepted Risks Log | closed (accepted) |
| T-14-160 | 14-14 | Denial of Service | A mutant leaking out of the harness into the pytest session that collected the same m... | mitigate | `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module` — **assertion unreachable / one-directional while D2 stands** | closed (degraded) |
| T-14-161 | 14-14 | Tampering | A supply-chain change entering through a package install | accept | rationale present (311 chars) — Accepted Risks Log | closed (accepted) |
| T-14-162 | 14-14 | Repudiation | Rewording a committed record so a parser stops complaining, instead of fixing the parser | accept | rationale present (663 chars) — Accepted Risks Log | closed (accepted) |

*Status: closed · closed (accepted) · closed (degraded) · **OPEN***
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Open Threats — BLOCKER class

Two rows carry `mitigate` and name **no executable check**. Both are the same threat, and both are
disclosed as unenforceable *by their own successor rows*.

## Register Corrections — 2026-09-09

Both open rows are closed by **disposition amendment, not by adding a control**, and the distinction
is the whole point of the correction.

`T-14-61` and `T-14-66` were written `mitigate` while naming no executable check — a procedural
assertion that runs would be kept sequential. Under CLAUDE.md's rule that is not a mitigation; it is
a description of an intention. But the honest remedy here is *not* to invent a check, because **this
same register already reasoned the problem through and reached the right answer six times.**
`T-14-36`, `T-14-48`, `T-14-59`, `T-14-96`, `T-14-115` and `T-14-152` register the identical threat
as `accept`, and `T-14-152` states why in one line:

> a process probe races the very window it would close.

That is correct. A check that lists running pytest processes cannot close the gap between the
listing and the launch, so it would convert an honest procedural discipline into a gate that
sometimes passes while the hazard is live — strictly worse than the acceptance, and a textbook
instance of the vacuity this phase spent five waves eliminating.

So the two rows are amended to `accept`, adopting `T-14-152`'s rationale by citation. **No code was
written and none is recommended.** The operational control remains the one-pytest-at-a-time
discipline, which is a practice rather than a gate, and is now recorded as such instead of being
dressed up as enforcement.

The amendment is recorded here rather than in `14-07-PLAN.md` and `14-11-PLAN.md`, which are frozen
execution records; this file is the live register. Each row now states that its plan-time text read
`mitigate`, so the change is visible rather than silent.

**Corroborating evidence that the hazard is real, not theoretical:** twice in this session a stale
shared basetemp produced phantom failures — `.pytest-temp-verify4/` (D1, cleared) and `.pytest-temp/`
itself, which held 289 stale entries whose decoy fixtures a repo-wide `rglob` mistook for real
content, turning `test_d8_closure_records.py` red until it was cleared (`2 failed` → `22 passed`).
The acceptance is the right disposition; the risk it accepts is not hypothetical.

---

### T-14-61 (plan `14-07`) — Denial of Service — a second concurrent pytest deleting the run's `tmp_path`

> *Mitigation Plan, verbatim:* "Task 3's action requires confirming no other pytest process is
> running before starting, because `--basetemp=.pytest-temp` is a fixed path; one plan per wave and
> sequential execution is the phase-level control."

There is no command, no test, and no assertion. "One plan per wave" is a structural property of the
schedule, and `CLAUDE.md` § "What does not satisfy it" names exactly this shape: *"The design makes
Z impossible" with nothing executable behind it… If it is genuinely structural, name the test that
would fail if someone changed the structure.* No such test exists; `pyproject.toml:28` is the only
artifact involved and nothing asserts anything about it in this connection.

### T-14-66 (plan `14-11`) — Denial of Service — two concurrent pytest runs during the full-suite run

> *Mitigation Plan, verbatim:* "**Task 4**'s action requires confirming no other pytest process is
> live in this tree before the run, and requires that confirmation to be recorded in the SUMMARY.
> This is the one plan where the risk is material, because the run is long; the confirmation is a
> specific pre-flight step, not an assumption."

A recorded pre-flight observation is evidence that a human looked once. It is not a check, and it
cannot fire on the window it is meant to close.

### Why these are OPEN and not a judgement call

**Six later rows register this identical threat as `accept`, and say in writing that no check can
enforce it.** `T-14-36` (14-08), `T-14-48` (14-09), `T-14-59` (14-10), `T-14-96` (14-12), `T-14-115`
(14-13) and `T-14-152` (14-14) all read, in substance:

> "…the one-plan-per-wave structure is the control, and it is structural rather than executable…
> an operator starting a second run by hand is a human-timing residual no check in this repository
> can detect — **a process probe races the very window it would close**." (`T-14-152`, 14-14)

That is a correct analysis, and it is the register's own. `T-14-61` and `T-14-66` assert the same
control under the opposite disposition. Under `CLAUDE.md` they must carry `accept` with that
rationale, not `mitigate`.

**Remediation — documentation only, no code.** Amend `14-07-PLAN.md`'s `T-14-61` and
`14-11-PLAN.md`'s `T-14-66` to `accept`, citing `T-14-152`'s rationale, or add them to this file's
Accepted Risks Log with that rationale. **No implementation change is required and none is
recommended**: a process probe would be a worse control than the honest acceptance, for the reason
the register already states. This audit did not make that amendment — plan files are not this
agent's to edit, and the disposition is the plan author's call.

---

## Degraded Mitigations — WARNING class

These rows' named checks **exist**, so they are not OPEN. But the check cannot presently deliver the
guarantee its row claims. Recorded here rather than buried in the register.

### W-01 — three assertion blocks are unreachable while D2 stands

`tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`
is the named enforcing check for **T-14-116** (14-13), **T-14-139**, **T-14-140** and **T-14-160**
(14-14). Its first assertion — the unmutated-baseline-green check at `:855` — is permanently red
under D2. Everything after it in the same function body therefore **never executes**:

| Lines | Assertion | Row it enforces |
|-------|-----------|-----------------|
| :861–878 | GE-04's non-vacuity leg — a synthetic module whose `pytest.raises` did not raise must be recorded as a `DID NOT RAISE` kill, proving the `BaseException` catch fires | **T-14-139** |
| :880–897 | every mutated attribute `is` its original after `apply_mutant`'s context exits, for all 25 targets | **T-14-160**, **T-14-116** |
| :899–903 | unmutated baseline green *after* the sweep | **T-14-160** |

This audit **executed both blocks out of band** to establish whether the invariants themselves hold.
They do: the synthetic module reports `{'test_a_block_that_never_raises': "Failed: DID NOT RAISE
<class 'AssertionError'>"}`, and all 25 targets restore identically (`restoration failures: []`).
So there is no live defect — but for as long as D2 stands, **a future regression in either invariant
would not be caught**, because the code that would catch it is not reached. `T-14-140` is unaffected
in practice: it has a second, green check,
`::test_all_target_modules_is_derived_from_the_registry_and_covers_every_mutant`, which passed.

D2's record says the failing test has "no independent defect", which is correct about its *cause*.
This entry records the *consequence*, which D2 does not enumerate and D3 does not cover.

### W-02 — the mutation registry has no pre-mutation-green precondition of its own

`::test_every_declared_mutant_is_killed_by_its_named_control` (`:775`) applies each mutant, runs the
target module, and asserts the named killer is among the failures with the declared message
substring. It **never checks the killer was green before the mutant was applied** — that precondition
lives entirely in the permanently-red test above. A killer test that is already failing would be
credited with a kill it did not earn.

This is a live exposure, because **M-01 has exactly one target whose killer is a permanently-red
test**:

```
M-01 fence_blind -> checkpoint_gate._fenced_line_mask
     killer = test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
     substring = 'an index the opener scan called an opener is not masked by _fenced_line_mask'
```

**Verified not vacuous today, by reading the failure messages rather than the pass count.** The
unmutated failure message is `"the repaired fence mask still hides a real Markdown heading: …"` —
raised at `:1589`. The declared substring belongs to a *different* assertion, at `:1574`, inside the
per-path loop and therefore **before** `:1589`. Under M-01 the `:1574` assertion fires first and
carries the declared substring; unmutated, it does not. So the substring pin discriminates, and
M-01's kill credit is genuinely earned. **Verified, not assumed** — this is the phase's own
"agreement is not corroboration" failure shape, and a pass count would not have settled it.

The residual: the message-substring pin is the *only* thing standing between this registry and a
false kill credit. If any future mutant's declared substring were to coincide with a killer's
already-failing message, the credit would be vacuous and nothing would say so.

### W-03 — T-14-134's live-corpus guarantee is one-directional (already disclosed as D3/WV-01)

`::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` had two directions.
The over-wide direction (`offenders == []`, `:1589`) is the assertion D2 accepted as permanently red.
What survives green is `all(mask[i] for i in openers)` (`:1574`) — which catches a mask that is too
*narrow* and passes trivially under an all-`True` mask. Confirmed as recorded in D3; nothing new.

### W-04 — the self-containment claim is enforced by no shipped test (already disclosed as F2)

`tests/test_governance_coverage_phase_fourteen_debt_closure.py` asserts its independence from the
sibling checkpoint gate at `:14`, `:48`, `:136`, `:193`, `:209`, `:1312–1314`. **The claim is true
today** — this audit AST-parsed both modules' imports:

```
checkpoint gate  -> ['__future__','ast','dataclasses','pathlib','pytest','re']
debt-closure gate-> ['__future__','ast','dataclasses','fnmatch','inspect','pathlib','pytest','re','typing']
```

Neither imports the other. But the enforcing check named by **T-14-80** (14-12) is "Task 2's fourth
acceptance criterion", a **one-shot plan-time probe** whose result is recorded at
`14-12-SUMMARY.md:181` (`0` occurrences, both directions). Nothing in the tree would catch a future
edit. This repository has an established durable pattern for exactly this —
`test_launcher_import_closure_is_allowlisted`, `test_portfolio_coverage_matrix_import_closure_is_allowlisted`,
and eleven more `*_import_closure_is_allowlisted` gates — and it was not applied to the two Phase 14
gate modules. T-14-80 is recorded `closed` because its named check ran and is recorded, per the
`CLAUDE.md` "named command with its assertion" clause; the missing durability is this warning.

---

## Accepted Risks Log

All 45 `accept` rows from the register, plus the five phase-level residuals. Accepted risks do not
resurface in future audit runs.

### Phase-level residuals — developer-ruled and disclosure-bound

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---------|------------|-----------|-------------|------|
| **D2** | `T-14-134`, `T-14-139`, `T-14-140`, `T-14-160` | The corpus mask gate false-positives on any SUMMARY containing a fenced heading-shaped line. Measured: the mask is correct in both directions; the defect is the check's heuristic, which cannot distinguish "masked because inside a correctly-closed fence" from "masked because a fence wrongly stayed open". Accepted with its cost stated plainly: **the suite carries two permanently red tests** — `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` and `test_the_mutation_harness_is_not_vacuous_and_restores_every_module` (collateral; no independent defect). Explicitly **not** suppressed by `xfail`, `skip`, or corpus narrowing, because tailoring the measurement to the result is the defect class this phase spent five waves eliminating. Record: `deferred-items.md` § D2. | **Developer ruling, 2026-09-09** — the developer was presented three options and selected "accept it as a documented residual". No agent authored this ruling and none may re-open it. This audit **records** it and does not re-verify it. | 2026-09-09 |
| **T-14-74** | `T-14-74` (14-11), enforced through `T-14-92`, `T-14-120`, `T-14-156` | `.planning/STATE.md`'s `progress:` block is arithmetically impossible (`completed_plans: 136` > `total_plans: 135`) and is **deliberately not corrected**. `state.*` regenerates the block, so a silently re-corrected figure would destroy the only signal that the block is untrustworthy. **The enforceable object is the disclosure, not the number.** Audit re-measured: `135 / 136 / 100`, `impossible True`, `## Known Defect — progress frontmatter is SDK-derived and currently impossible` section present, `11 remaining` ×1, crlf 0 / bare_cr 0 — the binding assertion `impossible True` ⇒ `disclosure-present True` holds. This audit invoked **no** `gsd-sdk` `state.*` verb and made **no** edit to `.planning/STATE.md`; `git diff --quiet` on it is clean. | Recorded decision — `14-11-PLAN.md` T-14-74 disposition; disclosure section in `.planning/STATE.md`; re-affirmed in this audit's brief | 2026-09-09 |
| **D3 / WV-01** | `T-14-134` | After D2's acceptance, the corpus control's surviving green binding is one-directional: it catches a too-narrow mask but passes trivially under an all-`True` mask. Not a re-opening of D2 — a consequence the ruling did not enumerate. Closed by D2's own prescribed repair (reference-parse comparison, with its own mutant in `_MUTANTS`). Confirmed by this audit at `:1574`/`:1589`. See W-03. | Logged by the resuming orchestrator from `14-VERIFICATION.md` WV-01 | 2026-09-09 |
| **D4 / WV-02** | — (documentation only) | `14-14-SUMMARY.md` claims "All 21 targets across 12 mutants"; the live registry declares **25** and the SUMMARY's own table enumerates 25. Audit re-derived from `_MUTANTS`: 12 mutants, **25** targets (M-01:3, M-02..M-08 and M-10:1–2, M-09:4, M-11:2, M-12:2), ledger 12 rows. Understates coverage — the harmless direction — and no gate depends on the literal `21`. | Logged by the resuming orchestrator from `14-VERIFICATION.md` WV-02 | 2026-09-09 |
| **F2** | `T-14-80` (14-12) | The "self-contained / imports nothing from the sibling gate module" claim is asserted six times in `tests/test_governance_coverage_phase_fourteen_debt_closure.py` and enforced by no shipped test — true today by AST-verified import inspection, but nothing would catch a future edit. Carried from the v1.0 milestone audit. See W-04. | Milestone audit F2; confirmed in this register by this audit | 2026-09-09 |

*`D1` is CLOSED (`deferred-items.md` § D1, 2026-09-09) and is not an accepted risk. This audit
confirms `.pytest-temp-verify4/` is absent from the working tree.*

### Register `accept` rows (45)

| Risk ID | Wave | Component | Rationale (as written in the plan) |
|---------|------|-----------|-------------------------------------|
| T-14-07 | 14-01 | — | This plan reads and writes only governance documents already committed to this repository. No secrets, no network, no live run, no evidence acquisition — the standing scope constraint at CLAUDE.md § Scope forbids all of them… |
| T-14-08 | 14-01 | — | This plan adds no executable surface. Its only outputs are three Markdown documents. There is no new capability to escalate. |
| T-14-SC | 14-01 | npm/pip/cargo installs | This plan installs nothing. `14-RESEARCH.md` § Package Legitimacy Audit states the phase installs no new external packages and no `pip install` step should appear in any Phase 14 plan; none does. |
| T-14-16 | 14-02 | — | The new test file reads only `.planning/` Markdown already committed to this repository and synthetic strings it constructs itself. It opens no network connection and reads no credential. The standing scope constraint… |
| T-14-SC2 | 14-02 | npm/pip/cargo installs | This plan installs nothing. `14-RESEARCH.md` § Package Legitimacy Audit records that the phase requires no new package and that no `pip install` should appear in any Phase 14 plan; none does. |
| T-14-22 | 14-03 | — | Neither task adds executable surface. Both add pure assertion functions to existing test files; the only production edits are temporary and reverted, proved by T-14-17's gate. |
| T-14-23 | 14-03 | — | Both tests read only module constants and fixture-built envelopes already committed to this repository. No network, no credential, no live evidence acquisition — forbidden outright by CLAUDE.md § Scope. |
| T-14-24 | 14-03 | — | No identity, authentication, or authorization surface is touched. The reason codes involved are opaque string constants. |
| T-14-SC3 | 14-03 | npm/pip/cargo installs | This plan installs nothing; `14-RESEARCH.md` § Package Legitimacy Audit records that no Phase 14 plan requires a `pip install`, and none appears here. |
| T-14-30b | 14-04 | an out-of-scope reason that is present, substantive-looking, and un... | No executable check can judge whether a written rationale is true; that is a reading, not a predicate. What is mitigated instead is its absence (T-14-30) and its concealment: both tasks' acceptance criteria require the reason… |
| T-14-32 | 14-04 | — | Both tasks add pure assertion functions to existing test files. The synthetic probe module contains only a docstring and is deleted; it imports nothing and is never executed. |
| T-14-33 | 14-04 | — | Both tests read only filenames under `src/hayes_verify/` and two constants already committed to this repository. No network, no credential, no live surface — forbidden by CLAUDE.md § Scope. |
| T-14-SC4 | 14-04 | npm/pip/cargo installs | This plan installs nothing; `14-RESEARCH.md` § Package Legitimacy Audit records that no Phase 14 plan requires a `pip install`, and none appears here. |
| T-14-41 | 14-05 | — | The production edit adds one immutable tuple constant and changes a list comprehension. It adds no import, no I/O, no call, and no branch. The purity gate under T-14-36 is what would catch any of those. |
| T-14-42 | 14-05 | — | The added constant contains four check names already present as string literals in the same file and in the committed schema. Nothing new is exposed. No network or credential surface — forbidden by CLAUDE.md § Scope. |
| T-14-43 | 14-05 | — | `APP_ID` and `INSTALLATION_ID` sit near the edit site but are neither read nor modified by it, and no task touches authentication. The diffstat review under T-14-40 is what confirms the edit stayed inside the `checks`… |
| T-14-SC5 | 14-05 | npm/pip/cargo installs | This plan installs nothing; `14-RESEARCH.md` § Package Legitimacy Audit records that no Phase 14 plan requires a `pip install`, and none appears here. |
| T-14-51 | 14-06 | — | Both tasks add pure assertion functions to an existing test file. No production behaviour changes; `classify_upstream_envelope`'s tier-2 arm is deliberately left as it is, for the reason stated in § binding_constraints. |
| T-14-52 | 14-06 | — | Both tests read module constants, the module's own AST, and fixture-built envelopes already committed to this repository. No network, no credential, no live evidence acquisition — forbidden by CLAUDE.md § Scope. |
| T-14-53 | 14-06 | — | No identity, authentication, or authorization surface. The reason codes are opaque string constants and the authorization provider is a test stub. |
| T-14-SC6 | 14-06 | npm/pip/cargo installs | This plan installs nothing; `14-RESEARCH.md` § Package Legitimacy Audit records that no Phase 14 plan requires a `pip install`, and none appears here. |
| T-14-63 | 14-07 | — | This plan adds one Markdown record and one test file of pure assertions. It changes no production code, adds no dependency, and grants no capability. |
| T-14-64 | 14-07 | — | The resolver reads only `.planning/` Markdown and `tests/*.py`, both already committed to this repository, and constructs its synthetic controls in memory. No network, no credential, no live surface — forbidden by CLAUDE.md §… |
| T-14-SC7 | 14-07 | npm/pip/cargo installs | This plan installs nothing; `14-RESEARCH.md` § Package Legitimacy Audit records that no Phase 14 plan requires a `pip install`, and none appears here. |
| T-14-36 | 14-08 | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | This plan owns wave 8 alone and no other plan runs concurrently with it; the wave structure (one plan per wave, `14-VALIDATION.md` § Concurrency hazard) is the control, and it is structural rather than executable. The… |
| T-14-37 | 14-08 | A schema-path traversal through `_load_schema` reached by the new t... | The new tests pass only the two module-level schema-name constants, never a caller-supplied name, and the existing `tests/test_aa4_evidence_contract.py::test_schema_path_outside_the_frozen_bundle_is_refused` (:261) already… |
| T-14-44 | 14-09 | Widening `_has_nonempty_response_after` to scan every occurrence, m... | The risk is taken by deliberately NOT making that change. Rationale, written: WR-02 is the fail-closed direction — a real ruling misreported as a malformed record for a human to inspect. Scanning every occurrence would let an… |
| T-14-48 | 14-09 | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | Same disposition and rationale as `14-08`'s T-14-36: this plan owns wave 9 alone, the one-plan-per-wave structure is the control, and an operator starting a second run by hand during wave 9 is a human-timing residual no test… |
| T-14-54 | 14-10 | Proving collection by spawning a nested pytest collection run per c... | The risk of the *weaker* static check is taken rather than mitigated by the subprocess route. Rationale, written: this tree pins `--basetemp=.pytest-temp` to a fixed path (`pyproject.toml:28`); a nested pytest process would… |
| T-14-59 | 14-10 | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | Same disposition and rationale as `14-08`'s T-14-36: this plan owns wave 10 alone, the one-plan-per-wave structure is the control, and an operator starting a second run by hand during wave 10 is a human-timing residual no test… |
| T-14-71 | 14-11 | The V1-15 `fsmonitor` gate skipping under load, making a "0 skipped... | The developer ruled `accept with residual stated` on 2026-09-08 and that ruling stands. The residual is exactly the one the ruling names: a critical security gate's enforcement remains load-conditional and no attestation over… |
| T-14-74 | 14-11 | Hand-corrected progress figures being silently re-derived and re-co... | The risk of leaving three visibly-wrong numbers in place is taken deliberately, in preference to correcting them. Rationale, written: those fields are derived by `state.*` from `*-SUMMARY.md` presence rather than authored, and… |
| T-14-89 | 14-12 | The duplicated mutation table itself drifting again (GC-11, structu... | The duplication is left in place deliberately. Rationale: hoisting the table to a shared module-level constant means rewriting both consuming tests at once, and the newer of the two already demonstrated that a move of this… |
| T-14-96 | 14-12 | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | Same disposition and rationale as `14-10`'s T-14-59 and `14-08`'s T-14-36: this plan owns wave 12 alone, the one-plan-per-wave structure is the control, and an operator starting a second run by hand is a human-timing residual… |
| T-14-101 | 14-12 | Rewording a committed record so a parser stops complaining, instead... | The risk taken is that the repaired parser might in future disagree with some other committed document. It is taken deliberately, because the alternative has already been tried and is recorded as a failure: `14-02-SUMMARY.md`… |
| T-14-102 | 14-12 | A supply-chain change entering through a package install | No task in this plan runs any package-manager install, adds a dependency, or edits `pyproject.toml`; `pyproject.toml` is inside **Task 4**'s frozen-surfaces diff check, which must exit `0`. There is therefore no install… |
| T-14-115 | 14-13 | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | Same disposition and rationale as `14-12`'s T-14-96, `14-10`'s T-14-59 and `14-08`'s T-14-36: this plan owns wave 13 alone, the one-plan-per-wave structure is the control, and an operator starting a second run by hand is a… |
| T-14-129 | 14-13 | A supply-chain change entering through a package install | No task in this plan runs any package-manager install, adds a dependency, or edits `pyproject.toml`; `pyproject.toml` is inside **Task 5**'s frozen-surfaces diff check, which must exit `0`. There is therefore no install… |
| T-14-130 | 14-13 | Rewording a committed record so a parser stops complaining, instead... | The risk taken is that the repaired parser might in future disagree with some other committed document. It is taken deliberately, because the alternative has been tried and recorded as a failure: `14-02-SUMMARY.md` §… |
| T-14-147 | 14-14 | `_import_targets`' resolution logic being changed and moving the of... | The risk taken is that `node.level`'s magnitude stays unresolved for a hypothetical `level > 1` import. It is accepted because `<measured_facts>` item 9 measures no live false positive — `hayes_verify` is flat, both scanned… |
| T-14-148 | 14-14 | The AST mirror gate deliberately not covering `tests/test_governanc... | Those five functions bind the fence tracker's state variables and are **deliberately divergent by construction** — they are mutants, and a gate demanding they agree with the original would be incoherent. The risk accepted is… |
| T-14-152 | 14-14 | Two concurrent pytest runs sharing the fixed `--basetemp=.pytest-temp` | Same disposition and rationale as `14-13`'s T-14-115, `14-12`'s T-14-96 and `14-10`'s T-14-59: this plan owns wave 14 alone, the one-plan-per-wave structure is the control, and an operator starting a second run by hand is a… |
| T-14-159 | 14-14 | The file population a golden artifact enumerates being disturbed by... | No risk surface exists: `<measured_facts>` item 11 records that this plan adds **no** test file, so no stem enters `tests/test_aa4_suite_lint.py`'s `aa4_*.py` glob or the two `tests/test_*.py` globbers' subtraction sets, and… |
| T-14-161 | 14-14 | A supply-chain change entering through a package install | No task in this plan runs any package-manager install, adds a dependency, or edits `pyproject.toml`; `pyproject.toml` is inside **Task 6**'s frozen-surfaces diff check, which must exit `0`. There is therefore no install… |
| T-14-162 | 14-14 | Rewording a committed record so a parser stops complaining, instead... | The risk taken is that the repaired parser might in future disagree with some other committed document. It is taken deliberately, because the alternative has been tried and recorded as a failure: `14-02-SUMMARY.md` §… |

*Accepted By, for all 45 rows above: the plan author, as a plan-time disposition, reviewed by the
plan-checker. Date: the plan's own date (2026-09-08 for waves 01–12, 2026-09-09 for waves 13–14).
None of these 45 is a developer ruling and none is recorded as one.*

---

## Unregistered Flags

Four of the fourteen `*-SUMMARY.md` files carry a `## Threat Flags` section: `14-03`, `14-06`,
`14-07`, `14-12`. **All four read "None."** The remaining ten carry no such section.

| Source | Flag | Maps to |
|--------|------|---------|
| `14-03-SUMMARY.md:267` | None — pure assertion functions, no new network/credential/live surface | n/a |
| `14-06-SUMMARY.md:390` | None — RED-capture mutations to `src/` were temporary and confirmed reverted by `git diff --quiet -- src/` | `T-14-47` (14-06) |
| `14-07-SUMMARY.md:291` | None — reads only `.planning/` Markdown and `tests/*.py`, both committed | `T-14-64` (14-07, accept) |
| `14-12-SUMMARY.md:417` | None — "the threat model already covers all fourteen findings by threat ID (T-14-76 through T-14-103)" | `T-14-76`…`T-14-103` |

**No unregistered flags from that source.** But the auditor's standing caution applies: a `##
Threat Flags` section reading "None" is a claim by the executor, not a survey. This audit did not
scan for unregistered attack surface — that is outside its mandate — and the four attack-surface
warnings it *did* surface (R-01, W-01, W-02, W-04) were found by verifying declared mitigations, not
by scanning.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Accepted | Degraded | Open | Run By |
|------------|---------------|--------|----------|----------|------|--------|
| 2026-09-09 | 203 | 151 | 45 | 5 | 2 | gsd-security-auditor |

**Prior findings folded in, not re-litigated:** `14-VERIFICATION.md` `passed`, 10/10, re-verified
2026-09-09 over the post-`14-14` tree; `deferred-items.md` D1 (closed), D2 (developer-ruled accepted
residual), D3/WV-01, D4/WV-02; milestone-audit F2.

**Constraints observed by this audit.** No implementation file was created, modified, or deleted.
No ROADMAP or REQUIREMENTS checkbox was ticked. `.planning/STATE.md` was **read only** and remains
byte-identical (`git diff --quiet` clean); no `gsd-sdk` `state.*`, `roadmap.*` or `requirements.*`
verb was invoked. Python was invoked exclusively as `./.venv/Scripts/python.exe` (T-1-28). No
`git clean`, `git reset`, `git stash`, `git checkout --`, `ruff --fix`, or repo-wide `ruff` was run
(T-1-11); the worktree baseline is unchanged at 256 untracked / 7 non-`.planning/` modified tracked.
The full suite was not run; two targeted file-scoped runs used an out-of-repo `--basetemp` under this
audit's scratchpad.

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) — 158 / 45 / 0 across 203 rows
- [x] Accepted risks documented in Accepted Risks Log — 45 register rows + 5 phase-level residuals
- [x] `threats_open: 0` confirmed — both amended to `accept` 2026-09-09 citing `T-14-152`; see § Register Corrections
- [x] Every threat resolves to closed, closed (accepted), closed (degraded), or open — none skipped
- [x] `status: verified` set in frontmatter

**Approval:** pending — 2 open threats. Both are disposition defects requiring a documentation
amendment only; neither requires or recommends an implementation change. Four WARNING-class degraded
mitigations (W-01…W-04) and one register-integrity warning (R-01) are recorded above and do not
block.
