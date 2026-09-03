---
phase: 9
slug: coverage-matrix-portfolio-certification-gate
status: verified
threats_open: 0
asvs_level: 1
created: 2026-09-03
register_authored_at_plan_time: true
threats_total: 55
threats_distinct: 26
threats_closed: 55
mitigate_rows: 47
accept_rows: 8
cited_enforcing_checks: 99
unresolved_citations: 0
audit_mode: verify-mitigations-exist
---

# Phase 9 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Audit date:** 2026-09-03
**Input state:** B — no prior SECURITY.md; register built from the seven `09-*-PLAN.md`
`<threat_model>` blocks and their SUMMARYs.
**Mode:** verify-mitigations-exist. Every one of the seven plans carries a parseable
`<threat_model>`, so `register_authored_at_plan_time` is `true` and the register is taken as
complete. This audit did not scan for new threats; it verified that each row's named control
exists.

---

## Headline

**All 99 distinct enforcing checks named across the register's 47 `mitigate` rows resolve to test
functions that exist in the tree. Zero unresolved citations.**

That is the specific thing this project has been burned by before, and the reason CLAUDE.md carries
its threat-model rule at all: Phase 1 shipped three rows whose named gates were never written
(T-1-19's grep gate, T-1-22's AST gate, T-1-07's blocking checkpoint). Phase 9 has no instance of
that failure. The verification was mechanical — every `::test_*` and `` `test_*` `` token in every
Mitigation Plan cell was extracted and matched against the 772 test functions defined under
`tests/`.

**But see Finding 1.** A register can be perfectly well-formed, and every named check can exist and
pass, while the boundary the threat names still leaks. That is what happened here.

---

## Trust Boundaries

Aggregated across the seven plans' own `## Trust Boundaries` tables.

| Boundary | Description | Data Crossing |
|---|---|---|
| adapter-built envelope → `evaluate_portfolio_certification` | **Untrusted data crosses here; no runtime schema validation exists anywhere in `src/hayes_verify/`** (plan 09-04's own words) | Three stream envelopes, built by adapters this module does not control |
| adapter-built envelope → `build_coverage_matrix` | Same untrusted input, consumed by the reporting half | Same three envelopes |
| the gate's outcome vocabulary → ROADMAP criterion 4 | An affirmative value here would be a layer-authored ruling in all but name | The two-member refusal-only outcome enum |
| the gate's reason namespace → the three streams' namespaces | A certification refusal spelled in a stream's namespace is the authority substitution IDENT-03 refuses | `CERTIFICATION_*` vs `PORT_AA4_*` / `PORT_RB_*` / `PORT_CPP3_*` |
| Phase 9's test surface → Phases 6/7/8's already-verified gates | A Phase 9 edit that widens a prior phase's gate silently re-scopes a control someone already signed off | Shared gate files and pinned counts |
| the phase's planning documents → the governance record | A document that reads as a ruling, or re-presents a closed judgement, corrupts the record | `09-CERTIFICATION-RECOMMENDATION.md`, `09-07-SUMMARY.md` |
| this repository → the interpreter | A bare `python` resolves `hayes_verify` from a sibling worktree and analyses the wrong codebase (T-1-28) | Every command in every plan |
| this phase's commits → unrelated in-flight Wave 2D work | 7 modified tracked / 249 untracked paths, unrecoverable if swept (T-1-11) | The working tree itself |

---

## Threat Register

55 rows across seven plans, resolving to 26 distinct (identifier, meaning) pairs. All 55 are
**closed**. "Plans" lists the plans whose register carries the row.

| Threat ID | Category | Component | Plans | Disposition | Enforcing control (verified present) | Status |
|---|---|---|---|---|---|---|
| T-9-a | Tampering | matrix columns; any portfolio-level row/column/key | 02, 03 | mitigate | `test_the_three_streams_asymmetry_survives_the_matrix`, `test_the_matrix_carries_no_row_or_column_that_spans_the_streams` + span-detector control | closed |
| T-9-b | Tampering | a cell acquiring a second stream's `declared_by`/`stream_id`; a value derived by averaging | 02, 03 | mitigate | schema `const` bindings + `test_every_cell_is_keyed_by_its_own_stream_and_carries_its_own_declared_by`; `test_no_portfolio_module_derives_a_value_by_arithmetic` (AST, `==` against `_ARITHMETIC_EXEMPTIONS`) | closed |
| T-9-c | Tampering | a verdict token entering a portfolio module or schema | 03, 04 | mitigate | three sweeps + `test_the_verdict_token_detector_can_actually_fire`, `test_the_matrix_key_walker_finds_a_planted_key` | closed |
| T-9-d | Elevation of Privilege | a cell value or outcome admitting a verdict | 03, 04 | mitigate | `test_the_certification_outcome_enum_admits_no_affirmative_value` (`==` pin) + schema-side `test_an_affirmative_outcome_value_is_rejected` | closed |
| T-9-e ⑴ | Spoofing | a substituted authority behind a refusal | 05 | mitigate | `test_no_certification_refusal_rests_on_another_streams_authority`, consuming the real `stream_identity_authority.evaluate_claim` | closed |
| T-9-e ⑵ | Repudiation | a false governance record traceable to no human act | 06 | mitigate | `test_the_certification_recommendation_records_no_ruling` + detector control + bounded-exclusion proof | closed |
| T-9-f | Repudiation | a ruling record in neither permissible state, undetected | 07 | mitigate | the four-state `_summary_state` classifier with seven state controls | closed |
| T-9-g | Elevation of Privilege | a write or I/O capability in the portfolio modules | 02, 04 | mitigate | closure pins (subset + exact-set) and `test_no_writer_exists_anywhere_in_the_phase_nine_source_surface` + synthetic-writer control | closed |
| T-9-h | Tampering | a prior phase's already-verified scope | 01, 03, 05, 07 | mitigate | `test_the_shipped_port_gate_is_not_widened_by_phase_nine` (pins 28 codes); `git diff --quiet` on three prior gate files — **re-run in this audit, all exit 0** | closed |
| T-9-i | Tampering | a Phase 9 file name colliding with a prior-phase marker | 01 | mitigate | `test_no_phase_nine_file_name_collides_with_a_prior_phase_marker` + synthetic-collision control | closed |
| T-9-j | Denial of Service | untrusted envelope arguments | 02, 04 | mitigate | `test_a_malformed_envelope_is_refused_rather_than_raising` (6 shapes) — **present and passing, but see Finding 1** | closed |
| T-9-k | Tampering | envelope `schema_version` drift | 02, 04 | mitigate | `test_the_gate_refuses_a_schema_version_that_has_drifted_from_1_1_0`, `test_the_certification_gate_tables_match_the_adapters` | closed |
| T-9-l | Tampering | which codebase is read (bare `python`, T-1-28) | 01–07 (all) | mitigate | `test_no_phase_nine_plan_invokes_a_bare_python` + per-file coverage + input-set non-vacuity control | closed |
| T-9-m | Tampering | unrelated in-flight Wave 2D work (T-1-11) | 01–07 (all) | **accept** | See Accepted Risks Log AR-1 | closed |
| T-9-n | Information Disclosure | the CPP3 approver identifier in any phase file | 01, 06 | mitigate | `test_no_phase_nine_file_carries_the_cpp3_approver_identifier` + fragment-assembled domain-token control | closed |
| T-9-o | Repudiation | D9-09's fixture-only arms stated as prose rather than monitored fact | 04, 05 | mitigate | `test_aa4s_recorded_status_is_a_blocking_one_today`, `test_all_three_streams_read_cleanly_today`, `test_the_measured_anchor_durability_of_the_three_streams_is_pinned` | closed |
| T-9-p | Spoofing | a certification refusal wearing a stream's authority | 04, 05 | mitigate | `test_the_certification_vocabulary_is_disjoint_from_every_streams_vocabulary` (bidirectional, derived from adapters' own constants) + deliberate-collision control | closed |
| T-9-q ⑴ | Repudiation | a reason code named but never driven | 05 | mitigate | `test_every_declared_certification_code_is_driven_by_a_positive_assertion` (`len == 5`) + polarity control | closed |
| T-9-q ⑵ | Repudiation | re-opening a genuinely-performed checkpoint (D4-15, D5-13, D7-02) | 06, 07 | mitigate | `test_the_recommendation_names_the_three_closed_judgements`, `test_the_phase_nine_documents_do_not_re_present_a_closed_judgement`, `test_the_re_presentation_needles_each_fire` | closed |
| T-9-r | Repudiation | a ruling recorded that was not given | 07 | mitigate | the blocking checkpoint itself (non-auto-approvable per CLAUDE.md) + `test_no_summary_in_the_phase_claims_a_ruling_without_the_verbatim_marker` + approval-needle control | closed |
| T-9-s | Spoofing | a gate that appears to exist but cannot fail | 01, 03, 05, 06 | mitigate | every absence gate ships a named non-vacuity control driving its detector against an in-test synthetic offender | closed |
| T-9-t | Tampering | a § 1 figure asserted with no way to re-derive it | 06 | mitigate | `test_every_section_one_row_names_the_bound_command_it_was_measured_with` + unattributed-row control | closed |
| T-9-u | Spoofing | a recommendation that reads as a decision | 06 | mitigate | `test_the_recommendation_carries_the_recommendation_only_marker` | closed |
| T-9-v | Denial of Service | a `pytest.skip` inside the classification loop (CR-06) | 07 | mitigate | **re-verified in this audit:** exactly one `pytest.skip(` in `test_portfolio_certification_record.py`, at line 969, inside a terminal `if unexecuted:` block, not lexically within any `for` | closed |
| T-9-w | Spoofing | a prose mention read as a checkpoint plan | 07 | mitigate | task-opening-tag detector + `test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan` | closed |
| T-9-x | Tampering | a § 1 figure copied from an earlier document rather than re-measured | 06 | **accept** | See Accepted Risks Log AR-2 | closed |

*Status: open · closed*
*Disposition: mitigate (implementation required) · accept (documented risk) · transfer (third-party)*

---

## Findings

### Finding 1 — T-9-j's control was present, named, passing, and scoped to the wrong failure mode

**Severity: significant. Already remediated 2026-09-03.**

Plan 09-04's own trust-boundary table names the envelope → gate boundary and says plainly:
*"Untrusted data crosses here; no runtime schema validation exists anywhere in
`src/hayes_verify/`."* The threat at that boundary, T-9-j, is dispositioned `mitigate`, and its
named control — `test_a_malformed_envelope_is_refused_rather_than_raising`, parametrised over six
malformed shapes — exists and passes.

It was still possible to walk straight through that boundary. The post-phase code review found
three fail-open paths in `_certification_refusal_for_stream`, independently reproduced against the
real envelopes: emptying `anchor_status`, setting `read_state` to an unrecognised token, and
changing AA4's recorded status produced `RECOMMENDATION_PREPARED` with **zero** refusals.

The reason the control did not catch it is worth stating exactly, because it generalises:
**"never raises" and "fails closed" are different properties, and only the first was tested.** The
six parametrised shapes were all *value*-shaped (a wrong `stream_id`, a drifted version, zero or
two status entries). None was *absence*-shaped. A gate that returns `None` on a missing field
satisfies "does not raise" perfectly while failing open.

The phase's own goal-verification gate reached the same wrong conclusion for the same reason,
returning passed 15/15.

Remediated in `5e60ddf61d` (CR-02), `9a07ef8ac2` (CR-01), `e19566e534` (CR-03), each with driving
tests observed RED against the unrepaired gate and a boundary control. The full mutation table now
refuses at every row. See `09-REVIEW.md` § Remediation Status.

**Carried forward:** T-9-j's mitigation is now genuinely sufficient for this module, but the
underlying trust-boundary statement remains true — there is still no runtime schema validation
anywhere in `src/hayes_verify/`. Every consumer of an untrusted envelope enforces its own field
discipline by hand. That is a design choice (the pure modules cannot import `jsonschema` without
breaking their import closure), not an oversight, but it means this class of defect is structurally
available to any future consumer. A future phase adding a fourth consumer should treat
field-absence testing as mandatory, not optional.

### Finding 2 — Two threat identifiers carry two different threats each

**Severity: low (register hygiene). Not remediated — recorded.**

- **T-9-e** is *"Spoofing — a substituted authority behind a refusal"* in plan 09-05, and
  *"Repudiation — a false governance record traceable to no human act"* in plan 09-06.
- **T-9-q** is *"Repudiation — a code that is named but never driven"* in plan 09-05, and
  *"Repudiation — re-opening a genuinely-performed checkpoint"* in plans 09-06 and 09-07.

Nothing is unmitigated — all four meanings have their own named, existing controls, and this audit
verified each independently. The cost is that the register cannot be indexed by identifier: a
reader who greps `T-9-q` gets two unrelated threats, and any future document citing "T-9-q" is
ambiguous. The IDs are per-plan sequences that collided when the phase's plans were authored in
parallel waves.

**Recommendation:** do not renumber retroactively — the identifiers are cited verbatim inside test
files and plan text, and renumbering would break those citations for no safety gain. Future phases
should allocate threat IDs phase-wide rather than per-plan.

### Finding 3 — Accepted risk AR-2 has materialised again, and should not be repaired

**Severity: informational.**

T-9-x accepts that a § 1 figure in `09-CERTIFICATION-RECOMMENDATION.md` may be copied rather than
re-measured. During 09-07 the full-suite row was re-measured 1155 → 1162, with the prior figure
named in the row rather than silently overwritten. Following today's CR-01/02/03 remediation the
suite is **1184 passed**, so that row is stale once more.

**It must be left stale.** That document is the artifact put to the CERT-03 blocking checkpoint on
2026-09-03. A reader of the record must be able to see what the document said at the time the
developer was asked to rule on it. Updating the figure now would silently alter a document a human
has already responded to. T-9-t's control still holds — the row names the bound command it was
measured with, so any reader can re-derive the current number.

---

## Accepted Risks Log

| Risk ID | Threat Ref | Rationale | Accepted By | Date |
|---|---|---|---|---|
| AR-1 | T-9-m (all 7 plans) | The working tree carries 7 modified tracked and 249 untracked paths of unrelated in-flight Wave 2D work, unrecoverable if swept (T-1-11). The risk is accepted rather than mitigated because the only true mitigation — isolating or committing that work — is outside this phase's authority. Contained by prohibition: no `git clean`/`reset`/`stash`/`checkout --`, no `ruff check --fix`, no repo-wide lint; commits stage explicit paths only. **Re-measured at the close of this audit: 7 modified / 249 untracked, unchanged.** | Plan-time disposition recorded in each `09-0N-PLAN.md` threat register. No separate human ruling was sought or given. | 2026-09-02 |
| AR-2 | T-9-x (plan 09-06) | A § 1 figure in the certification recommendation may be copied from an earlier document rather than re-measured. Accepted because the countervailing control (T-9-t) requires every row to name the bound command it was measured with, so any figure is re-derivable by a reader even when stale. See Finding 3 — this risk has materialised and is being deliberately left in place. | Plan-time disposition recorded in `09-06-PLAN.md` threat register. No separate human ruling was sought or given. | 2026-09-02 |

*Accepted risks do not resurface in future audit runs.*

---

## Verification Method

Read-only throughout. No implementation file was modified by this audit.

| Check | Method | Result |
|---|---|---|
| Interpreter binding | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` ✓ |
| Register completeness | Parsed `<threat_model>` from all 7 `09-*-PLAN.md` | 7/7 present → `register_authored_at_plan_time: true` |
| Citation resolution | Extracted every `::test_*` / `` `test_*` `` token from all 47 `mitigate` Mitigation Plan cells; matched against the 772 `def test_*` under `tests/` | 99 cited, **0 unresolved** |
| Prose-only rows | 3 rows cite no test by name (04 T-9-c, 07 T-9-v, 07 T-9-h) — each verified by hand against its named command or criterion | All 3 satisfied |
| Cited constants | `_ARITHMETIC_EXEMPTIONS`, `_STREAM_PHASE_DOC_DIRS`, `_summary_state` | All present |
| T-9-h non-widening | `git diff --quiet` on `test_stream_phase_governance.py`, `test_d8_closure_checkpoint_d4_15.py`, `test_d8_closure_checkpoint_d5_13.py` | All exit 0 |
| T-9-v skip discipline | Located every `pytest.skip(` in `test_portfolio_certification_record.py` | Exactly 1, line 969, in a terminal `if`, not inside a `for` |
| AR-1 containment | `git status --porcelain` counts | 7 modified / 249 untracked, unchanged |

**Not run:** the full pytest suite. It was measured green at HEAD immediately before this audit
(1184 passed, 0 failed, 0 skipped) and this tree uses a fixed pytest basetemp, so a concurrent run
would collide with another agent's. No test was executed by this audit.

---

## Security Audit Trail

| Audit Date | Threats Total | Closed | Open | Run By |
|---|---|---|---|---|
| 2026-09-03 | 55 (26 distinct) | 55 | 0 | `/gsd:secure-phase 9`, orchestrator-inline (short-circuit: `threats_open: 0` with a plan-time register, so no auditor subagent was spawned) |

---

## Sign-Off

- [x] All threats have a disposition (mitigate / accept / transfer) — 47 mitigate, 8 accept
- [x] Accepted risks documented in Accepted Risks Log — AR-1, AR-2
- [x] `threats_open: 0` confirmed
- [x] `status: verified` set in frontmatter

**Approval:** verified 2026-09-03 — mitigation *existence* verified mechanically for all 99 cited
controls. Note that this is a verification that each named control exists and is wired in, not an
independent judgement that each control is sufficient for its threat; Finding 1 is a worked example
of the difference, and is the reason that distinction is stated here rather than left implicit.
