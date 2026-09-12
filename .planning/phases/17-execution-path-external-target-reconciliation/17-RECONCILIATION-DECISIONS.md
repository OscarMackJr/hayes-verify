# Phase 17 — Execution Path & External Target Reconciliation: Decision Record

**Status:** Closed decision record. Every position below transcribes a choice already made in
`17-CONTEXT.md` (D17-01..D17-17) or already implemented and tested in plans `17-01` through
`17-05`, plus the Phase 17 close manifest check and the phase's single full-suite run, both
recorded by this plan's own Task 2. This is the written-record transcription this phase's own
requirements need, following the genre `16-MATRIX-DECISIONS.md` established.

**No checkpoint was reached or performed anywhere in Phase 17** (every plan in this phase is
`autonomous: true`), and nothing in this document records a human ruling on anything. Any
adequacy judgement — whether `generic_cli_demo_ready = false`, `external_target_class = BLOCKED`,
or any other conclusion here is itself adequate — is left entirely to `/gsd-verify-work`, as
`17-VALIDATION.md`'s own manual-only item states. **The Phase 19 close re-check of the untracked
evaluator-code manifest (D17-03) is not yet performed** — no such re-check occurs in this phase,
and this document does not record one as having happened.

**Rule applied throughout**, per `CLAUDE.md` § Threat models: a row asserting that something is
enforced names the executable check that enforces it. Every position below either names its
enforcing test (`tests/<file>.py::<name>`) or a named command, or is explicitly a measured,
unenforced fact.

---

## 1. Why this exists, and status

Three deliverables (EXEC-01, EXEC-02, TGT-01) are reconciled against spec §§ 8 and 11 without
changing a line of the generic execution path. Plans `17-01` through `17-05` implemented and
tested every decision below; this document is where each is written down, together with the
plan and named test(s) that implement it, following `16-CONTEXT.md`'s "where two documents
disagree, write the reconciliation down" discipline (carried into Phase 17 as D17-01's and
D17-14's own reconciliations, § 5 and § 8 below).

No checkpoint exists in this phase and none is performed. No agent rules on, or records a ruling
on, any human judgement anywhere in this document (CLAUDE.md § Human checkpoints).

---

## 2. Decisions D17-01..D17-17

One row per decision, its implementing plan, and its named test(s).

| Decision | Implementing plan | Named test(s) |
|---|---|---|
| D17-01 | 17-01 | `tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1`, `tests/test_demo0_execution_path_reconciliation.py::test_the_committed_manifest_states_pre_milestone_identity_unresolved` |
| D17-02 | 17-01 | `tests/test_demo0_execution_path_reconciliation.py::test_the_evaluate_closure_is_derived_from_cli_main_and_pinned` |
| D17-03 | 17-01 (mechanism), 17-06 (Phase 17 close run) | `tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` (permanent); named command `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` (Phase 17 close and Phase 19 close, each recorded, never a suite test) |
| D17-04 | 17-03 | `tests/test_demo0_execution_path_reconciliation.py::test_the_divergence_comparison_distinguishes_absent_from_different`, `tests/test_demo0_execution_path_reconciliation.py::test_the_reconciliation_module_can_measure_the_real_divergence` |
| D17-05 | 17-01 (closure test), 17-02 (fixture test) | `tests/test_demo0_execution_path_reconciliation.py::test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots`, `tests/test_demo0_execution_path_reconciliation.py::test_a_registry_supported_control_still_reaches_the_bootstrap_evaluator` |
| D17-06 | 17-02 | `tests/test_demo0_execution_path_reconciliation.py::test_every_answer_carries_a_resolving_citation`, `tests/test_demo0_execution_path_reconciliation.py::test_an_answer_without_a_citation_is_refused` |
| D17-07 | 17-01 / 17-02 | `tests/test_demo0_execution_path_reconciliation.py::test_the_evaluate_closure_never_reaches_the_registry_families_or_pilots` |
| D17-08 | 17-02 | `tests/test_demo0_execution_path_reconciliation.py::test_each_answer_agrees_with_its_evidence` |
| D17-09 | 17-02, 17-05 | `tests/test_demo0_execution_path_reconciliation_schema.py::test_a_well_formed_reconciliation_validates` |
| D17-10 | 17-03 | `tests/test_demo0_execution_path_reconciliation.py::test_candidate_isolation_holds_for_the_conclusion_and_gap`, `tests/test_demo0_execution_path_reconciliation.py::test_the_admission_flag_is_the_only_mode_switch` |
| D17-11 | 17-02 | `tests/test_demo0_execution_path_reconciliation.py::test_the_published_gap_starts_with_uncommitted_evaluator_code`, `tests/test_demo0_execution_path_reconciliation.py::test_the_published_gap_describes_absence_not_design` |
| D17-12 | 17-02, 17-03 | `tests/test_demo0_execution_path_reconciliation.py::test_generic_cli_demo_ready_is_derived_from_the_six_answers`, `tests/test_demo0_execution_path_reconciliation_mutation_kills.py::test_flipping_any_single_answer_changes_the_conclusion_or_gap` |
| D17-13 | 17-04 | `tests/test_demo0_external_target_criteria.py::test_the_eight_criteria_are_quoted_verbatim_from_spec_section_11`, `tests/test_demo0_external_target_criteria.py::test_each_criterion_names_evidence_and_carries_no_verdict` |
| D17-14 | 17-04 | `tests/test_demo0_external_target_criteria.py::test_the_not_authorized_list_is_exactly_the_four_roadmap_names`, `tests/test_demo0_external_target_criteria.py::test_a_roadmap_name_anywhere_else_in_the_artifact_is_refused` |
| D17-15 | 17-04 | `tests/test_demo0_external_target_criteria.py::test_the_external_target_class_is_blocked_with_an_exact_reason` |
| D17-16 | 17-01, 17-04 | `tests/test_demo0_execution_path_reconciliation.py::test_no_network_import_in_the_execution_path_reconciliation_module`, `tests/test_demo0_external_target_criteria.py::test_no_network_import_in_the_external_target_criteria_module`, `tests/test_demo0_git_reader.py::test_the_allowlist_is_exactly_the_six_declared_verbs` |
| D17-17 | 17-04, 17-05 | `tests/test_demo0_external_target_criteria_schema.py::test_a_well_formed_criteria_record_validates` |

Every Claude's-discretion choice recorded in `17-CONTEXT.md` § Claude's Discretion is transcribed
in full in § 9 below, not merely referenced.

---

## 3. Section 8 answers: expected against measured

The D17-08 expected table, beside the measured answers from the committed artifact
(`generated/demo/demo_0_execution_path_reconciliation.json`), each answer's shortfall quoted from
that artifact:

| § 8 question | Expected (D17-08) | Measured | Match | Shortfall (quoted, when not demo-ready) |
|---|---|---|---|---|
| Q1 control-specific evaluator-registry bindings | `NO` | `NO` | agree | "the closure never imports the evaluator registry or any evaluator family module, so no control-specific evaluator-registry binding exists on this path" |
| Q2 bootstrap evaluator behavior | `YES` | `YES` | agree | "the bootstrap evaluator's fixed BLOCKED result and rationale still govern every request, with no control-specific evaluation replacing it" |
| Q3 real evidence acquisition | `PARTIAL` | `PARTIAL` | agree | "reads real local bytes, but from 2 fixed candidate paths, with no revision pin and no target identity binding" |
| Q4 fixture/synthetic evidence | `NO` | `NO` | agree | (demo-ready — no shortfall) |
| Q5 incomplete repository collection | `YES` | `YES` | agree | "repository collection is limited to exactly two fixed candidate paths (README.md and .github/workflows), with no broader enumeration of repository contents" |
| Q6 current EMS applicability | `NO` | `NO` | agree | "applicability is decided from a caller-supplied request field with no verification against EMS authority, and neither *_sha256 digest field is read by the closure" |

**No difference to record.** All six measurements agree with the D17-08 expected table exactly —
`17-02-SUMMARY.md` records that this agreement held on first measurement, with no predicate,
fact extraction, or polarity adjusted toward the table at any point during implementation. Per
this plan's own instruction, had a difference appeared, the measurement would have been written
and the difference disclosed rather than smoothed over; none did, here or in any later plan.

---

## 4. Conclusion and minimum gap

`generic_cli_demo_ready = false`, computed by `derive_generic_cli_demo_ready` over the six answers
above — never asserted as a literal (`17-02-SUMMARY.md`'s own acceptance check: no
`generic_cli_demo_ready": (True|False)` literal appears anywhere in the module's source). The
conclusion is `true` only when every answer equals its `DEMO_READY_ANSWERS` polarity
(`Q1: YES, Q2: NO, Q3: YES, Q4: NO, Q5: NO, Q6: YES`); only Q4 matches, so the conclusion is
`false`.

**Published gap, in order (verbatim from the committed artifact):** `GAP-PUB`, `GAP-Q1`,
`GAP-Q2`, `GAP-Q3`, `GAP-Q5`, `GAP-Q6` (Q4 is demo-ready and contributes no gap item).

**The `GAP_ITEM_TEMPLATES` question-to-§7-condition mapping** (a discretion choice, § 9), naming
only the § 8 question each item would flip and the § 7 condition(s) it touches — no code, no
implementation plan, no effort sizing:

| Gap id | Flips question(s) | § 7 condition(s) |
|---|---|---|
| `GAP-PUB` | Q1 | 5 |
| `GAP-Q1` | Q1 | 4, 5 |
| `GAP-Q2` | Q2 | 5, 10 |
| `GAP-Q3` | Q3 | 4, 8 |
| `GAP-Q5` | Q5 | 3, 4 |
| `GAP-Q6` | Q6 | 1, 2 |

The conclusion's derivation is pinned by
`tests/test_demo0_execution_path_reconciliation_mutation_kills.py::test_flipping_any_single_answer_changes_the_conclusion_or_gap`,
which proves flipping any single answer to its demo-ready value changes the conclusion or the
gap-id list — no answer is inert.

---

## 5. Byte identity and its scope (D17-01, D17-03)

- **The tracked closure's permanent test.** Every tracked `evaluate`-closure file (`cli.py`,
  `orchestration.py`, `collectors.py`, `evaluators.py`, `contracts.py`, `provenance.py`,
  `__init__.py`) is byte-identical to its `v2.1` blob
  (`85ddb92825ec5f6484c425fdd9d34ec68057b6d9`), proven by
  `tests/test_demo0_execution_path_reconciliation.py::test_the_tracked_evaluate_closure_is_byte_identical_to_v2_1` —
  a permanent suite test, not a re-check.
- **The untracked manifest** (the SHA-256 baseline of `evaluator_registry.py` and the nine
  `evaluator_families/*.py` modules, `generated/demo/demo_0_evaluator_code_manifest.json`) proves
  only that those files are **unchanged since the Phase 17 snapshot** at commit
  `735d7fc77717357ac3d7ff8101e6606cbe42d7c2` — never "unchanged since before the milestone."
  `pre_milestone_identity` is recorded as **`UNRESOLVED`** in the committed manifest, with an
  explicit reason: the files are untracked, so no pre-milestone committed state exists for them
  to compare against. Their on-disk file mtimes (Aug 13–14, before the milestone opened) are not
  git evidence and are never cited as if they were.
- **The named command:**
  `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check`.
  Deliberately not a permanent suite test (D17-03): unrelated Wave 2D work may legitimately edit
  these files, and a DEMO-0 test must not go red on it. A reported `DIFFERENT` is recorded as
  found, never "fixed".

### Phase 17 close run

Run at Phase 17 close, 2026-09-12, at HEAD `86f238bdf95dd21fa6678d945e44d7e6b91dd969` (the
commit immediately preceding this plan's Task 2), via:

```
./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check; echo "EXIT=$?"
```

Verbatim JSON line and exit code:

```
{"added": [], "changed": [], "checked_at_head_commit": "86f238bdf95dd21fa6678d945e44d7e6b91dd969", "claim_scope": "unchanged since the Phase 17 snapshot at 735d7fc77717357ac3d7ff8101e6606cbe42d7c2; identity to pre-milestone state remains UNRESOLVED (D17-01)", "file_count_now": 11, "file_count_recorded": 11, "manifest_recorded_at_head_commit": "735d7fc77717357ac3d7ff8101e6606cbe42d7c2", "removed": [], "status": "MATCH"}
EXIT=0
```

`status: MATCH`, exit 0 — the untracked evaluator registry and family modules are unchanged since
the Phase 17 snapshot. No difference was found, so none is "fixed"; had one been found, it would
have been recorded as found, per D17-03.

**Phase 19 close re-check: not yet performed.** No Phase 19 work exists in this phase, and this
document records that fact plainly rather than fabricating or anticipating a result.

---

## 6. D17-04 divergence

The on-disk registry and family modules were compared against every Wave 2D commit that published
them (v1.8 `4c1f29a26e`, v1.9 `bb70cc1bdb`, v1.10 `ced4a65f79`), measured by
`measure_wave2d_publication_divergence`, per-file, per-commit:

| File | v1.8 | v1.9 | v1.10 |
|---|---|---|---|
| `evaluator_registry.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `__init__.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `dependency_supply_chain.py` | IDENTICAL | IDENTICAL | DIFFERENT |
| `documentation_governance.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `release_integrity.py` | IDENTICAL | IDENTICAL | IDENTICAL |
| `test_quality.py` | DIFFERENT | DIFFERENT | DIFFERENT |
| `github_branch_policy.py` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` |
| `github_security_configuration.py` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` |
| `github_security_monitoring.py` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` |
| `github_workflow_ci.py` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` |
| `repository_filesystem.py` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` | `ABSENT_AT_COMMIT` |

**The measured correction, stated plainly.** `17-CONTEXT.md`'s original D17-04 table (written
before any per-commit tree listing had been read) recorded all six non-matching family modules as
a byte difference (`≠`) at every commit. Measured directly in plan 17-03 (`git ls-tree -r
--name-only <commit> -- .../evaluator_families/` for each of v1.8/v1.9/v1.10): **five files —
`github_branch_policy.py`, `github_security_configuration.py`, `github_security_monitoring.py`,
`github_workflow_ci.py`, and `repository_filesystem.py` — are absent at every Wave 2D commit**,
never present-but-different; only `test_quality.py` is genuinely present with different bytes at
all three commits. The correction narrows a difference-count, never widens one, and does not
change which files match no publication (all six still do, for two distinct reasons: five
`ABSENT_AT_COMMIT`, one `PUBLICATION_DIFFERENT`).

**`matches_no_publication`** (measured, verbatim from the committed artifact): six files —
`github_branch_policy.py`, `github_security_configuration.py`, `github_security_monitoring.py`,
`github_workflow_ci.py`, `repository_filesystem.py`, `test_quality.py`.

**Not a Wave 2D defect report.** This finding is recorded only because it bears on § 8 Q1 (the
control-specific code on disk is not a published artifact anywhere, on any Wave 2D branch) — per
`17-03-PLAN.md`'s own prohibition, it is never framed as, and does not propose, a Wave 2D change.

---

## 7. D17-10 candidate delta

Framed against published authority first, with the candidate delta labelled separately and never
feeding the published conclusion (`candidate_delta.feeds_published_conclusion` is always `false`,
enforced by the schema's `const` pin and by
`tests/test_demo0_execution_path_reconciliation.py::test_candidate_isolation_holds_for_the_conclusion_and_gap`).

**What publishing the untracked candidate set alone would remove (verbatim,
`candidate_delta.removed_by_publication`):** `["GAP-PUB"]` — publishing the untracked evaluator
registry and family modules would remove exactly the "no published evaluator code" gap item and
nothing else.

**What would remain (verbatim, `candidate_delta.remaining_gap`):** `GAP-Q1, GAP-Q2, GAP-Q3,
GAP-Q5, GAP-Q6` — the code path itself still would not reach the registry even if it were
published (Q1's predicate depends on the closure's structural reach, which is empty regardless of
mode), so publication alone does not flip any of the five remaining questions. Measuring this
delta is the deliverable; closing it is not (`17-CONTEXT.md` § Deferred).

---

## 8. TGT-01

**The eight criteria IDs** (`TGT-CRIT-01` through `TGT-CRIT-08`, quoted verbatim from spec § 11,
no pass/fail predicates — the criteria define the filter and TGT-01 does not run it):
`TGT-CRIT-01` (outside the EMS/Hayes development baseline), `TGT-CRIT-02` (outside synthetic
certification fixtures), `TGT-CRIT-03` (immutable retrievable revision), `TGT-CRIT-04` (explicitly
approved for review), `TGT-CRIT-05` (supports read-only acquisition), `TGT-CRIT-06` (no known
restriction making the proposed evidence collection inappropriate), `TGT-CRIT-07` (represents a
useful real application), `TGT-CRIT-08` (technology overlap with the selected demo-supported
controls).

**The 11 distinct lines against 14 name hits.** `roadmap_name_citations` measured, per name,
case-insensitive per-line hits over the live, non-normative roadmap document: **Telerik 7 hits,
PBCONNECT 3 hits, Hometown 1 hit, Bluto 3 hits — 14 hits total, across 11 distinct lines**
(`roadmap_distinct_line_count = 11`). `17-CONTEXT.md`'s "11 occurrences" is the distinct-line
count; 14 is the name-hit count — both are recorded here, neither smoothed into the other.

**The Telerik spec-versus-TGT-01 reconciliation, recorded verbatim
(`TELERIK_SPEC_RECONCILIATION`):** "spec section 11 permits recording the previously reviewed
Telerik POC as a candidate if current repository evidence supports it; TGT-01 is stricter (no
target is named as a candidate); the stricter requirement governs, which narrows a spec permission
and violates no spec obligation (D17-14)." The stricter requirement governs — this narrows a spec
permission and violates no spec obligation.

**Bluto's expired authorization, recorded verbatim (`BLUTO_PRIOR_AUTHORIZATION`):** authorization
id `AA4-BLUTO-ONE-RUN-002`, status "expired unused", `transfers: false` — the one-run
authorization does not transfer to any future review.

**`external_target_class = BLOCKED`, with reason (verbatim from the committed artifact):** "no
external target is named, approved or evaluated: the eight section 11 criteria are defined as
criteria only, the candidate list is empty, and no explicit review approval for any target exists
(TGT-01; spec section 17: do not fabricate missing information to avoid BLOCKED)." The candidate
list is always empty; `derive_external_target_class` raises a refusal on any non-empty candidate
list rather than ever computing a class from one.

---

## 9. Discretion choices

Every Claude's-discretion item from `17-CONTEXT.md` § Claude's Discretion, transcribed:

- **Two modules rather than one.** `src/hayes_verify/demo0_execution_path_reconciliation.py`
  (EXEC-01/EXEC-02) and `src/hayes_verify/demo0_external_target_criteria.py` (TGT-01) were built
  as two separate modules, each producing its own artifact — TGT-01 and EXEC-01/EXEC-02 are
  different questions (D17-17), kept separate rather than folded into one module.
- **`TGT-CRIT-NN` IDs.** The eight § 11 criteria are given stable IDs of the form `TGT-CRIT-01`
  through `TGT-CRIT-08`, in the spec's own declared order.
- **Schema and file names.** Both new artifacts' schemas follow the `demo0_authority_record`
  precedent: `schemas/demo0_execution_path_reconciliation.schema.json` and
  `schemas/demo0_external_target_criteria.schema.json`, beside
  `generated/demo/demo_0_execution_path_reconciliation.json` and
  `generated/demo/demo_0_external_target_criteria.json`.
- **The manifest as a separate immutable file with `--manifest-check`.** The untracked evaluator
  code's SHA-256 baseline lives in its own committed file
  (`generated/demo/demo_0_evaluator_code_manifest.json`), write-once (a second
  `--write-manifest` refuses), with the re-check exposed as a named, non-suite CLI flag
  (`--manifest-check`) rather than folded into the main artifact or a permanent test.
- **`--basetemp=.pytest-temp-17`.** Every Phase 17 pytest invocation in this phase's plans uses
  this fixed, phase-scoped basetemp, following the Phase 15/16 precedent of never letting two
  concurrent pytest invocations collide in this tree.
- **The new first-party closure walker in `src/`, cross-checked against the shipped
  `import_closure`.** `derive_first_party_closure` is pure `Path`-based resolution (never
  `importlib`), living in `src/` (a `src/` module cannot import `tests/`), safe to run against
  synthetic trees. It is independently cross-checked against
  `test_aa4_launcher_purity.py`'s own import-based `import_closure`/`_spec_path` walker, reserved
  for the real, installed tree only — two independently-built derivations of the same closure,
  never trusting one alone.
- **`tests/test_aa4_launcher_purity.py` not edited (RESEARCH A3).** This plan's own test file
  imports `test_aa4_launcher_purity` by basename (matching `test_portfolio_purity.py`'s own
  precedent) and reuses its fixtures and walker; it never modifies that file. `_import_targets` in
  the new test file is a copy, not an import, of that file's own `_targets`, per the plan's own
  instruction that production code under `src/` must never import from `tests/`.

---

## 10. Measured outcomes

Command, run against both committed artifacts:

```
./.venv/Scripts/python.exe -c "import json; a=json.load(open('generated/demo/demo_0_execution_path_reconciliation.json',encoding='utf-8')); t=json.load(open('generated/demo/demo_0_external_target_criteria.json',encoding='utf-8')); print([(x['question_id'],x['answer']) for x in a['answers']]); print(a['generic_cli_demo_ready'], [g['gap_id'] for g in a['published_gap']]); print(a['candidate_delta']['removed_by_publication']); print(a['wave2d_publication_divergence']['matches_no_publication']); print(t['external_target_class'], [(e['name'], e['occurrence_count']) for e in t['not_authorized_by_roadmap_mention']], t['roadmap_distinct_line_count'])"
```

Verbatim output:

```
[('Q1', 'NO'), ('Q2', 'YES'), ('Q3', 'PARTIAL'), ('Q4', 'NO'), ('Q5', 'YES'), ('Q6', 'NO')]
False ['GAP-PUB', 'GAP-Q1', 'GAP-Q2', 'GAP-Q3', 'GAP-Q5', 'GAP-Q6']
['GAP-PUB']
['src/hayes_verify/evaluator_families/github_branch_policy.py', 'src/hayes_verify/evaluator_families/github_security_configuration.py', 'src/hayes_verify/evaluator_families/github_security_monitoring.py', 'src/hayes_verify/evaluator_families/github_workflow_ci.py', 'src/hayes_verify/evaluator_families/repository_filesystem.py', 'src/hayes_verify/evaluator_families/test_quality.py']
BLOCKED [('Telerik', 7), ('PBCONNECT', 3), ('Hometown', 1), ('Bluto', 3)] 11
```

This reproduces, byte-for-byte, the figures `17-02-SUMMARY.md`, `17-03-SUMMARY.md`, and
`17-04-SUMMARY.md` already recorded — measured fresh here, from the live committed artifacts, not
copied from any summary.

---

## 11. Spec-less probe dispositions

**Table 1 — the 10 spec-less probe items.**

| # | Requirement | Category | Authoring plan | Disposition |
|---|---|---|---|---|
| 1 | EXEC-01 | adjacency | 17-01 | explicit |
| 2 | EXEC-01 | empty | 17-01 | explicit |
| 3 | EXEC-01 | ordering | 17-02 | explicit |
| 4 | EXEC-02 | boundary | 17-03 | explicit |
| 5 | EXEC-02 | adjacency | 17-01 | explicit |
| 6 | EXEC-02 | empty | 17-02 | explicit |
| 7 | EXEC-02 | encoding | 17-01 | explicit |
| 8 | EXEC-02 | ordering | 17-03 | explicit |
| 9 | EXEC-02 | precision | 17-06 (flagged) | flagged — not applicable |
| 10 | TGT-01 | unclassified | 17-06 (flagged) | flagged — unresolved |

`17-06-PLAN.md` § "Flagged assumptions (spec-less probe items not authored as truths)" records
items 9 and 10 in full:

- **EXEC-02 precision (item 9)** is flagged as not applicable. Neither artifact carries a
  floating-point value, a ratio, or any rounding — only strings, booleans, integer line numbers,
  and byte sizes appear, and byte equality is exact. Flagged, not dismissed.
- **TGT-01 unclassified (item 10)** stays unresolved. The edge probe could not classify TGT-01's
  edge surface. The planner's reading — that D17-14's name-confinement mutants and D17-13's
  verbatim check cover it — is stated as an assumption for review, not resolved here or anywhere
  in this phase.

**8 authored + 2 flagged = 10.**

**Table 2 — the recalled prohibitions**, one per plan's `must_haves.prohibitions` entry named in
this plan's own action text. Each is descriptor-less (no `(edge ...)` category tag — prohibitions
are negative assertions, not edge-probed truths) and flagged-unverified (no automated command in
this phase independently re-confirms each one's absence beyond the plan's own scope discipline).

| # | Name | Authoring plan | Statement |
|---|---|---|---|
| 1 | no-CLI-rewrite | 17-02 | MUST NOT edit any evaluate-closure file, the registry module or any evaluator family module to change an answer; no CLI rewrite and no correction of any gap (spec section 8) |
| 2 | no-candidate | 17-04 | MUST NOT name, list, evaluate, approve, clone, fetch or access any external target, and MUST NOT write any evaluation of a criterion |
| 3 | no-contact | 17-01 | MUST NOT make any network call, git fetch/clone/ls-remote/pull/push, or add a git verb to `demo0_git_reader.ALLOWED_GIT_VERBS` |
| 4 | no-fabrication-to-avoid-BLOCKED | 17-04 | MUST NOT set `external_target_class` to any value other than `BLOCKED`, and MUST NOT fabricate an approval or candidate to avoid `BLOCKED` (spec section 17) |
| 5 | no-literal-`generic_cli_demo_ready` | 17-02 | MUST NOT write `generic_cli_demo_ready` as a literal anywhere in the module or artifact builder; it exists only as the return value of `derive_generic_cli_demo_ready` |

---

## 12. Full-suite measurement

**Step A — collection, before the run.**

Phase 17's own five test files:

```
./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock tests/test_demo0_execution_path_reconciliation.py tests/test_demo0_execution_path_reconciliation_mutation_kills.py tests/test_demo0_execution_path_reconciliation_schema.py tests/test_demo0_external_target_criteria.py tests/test_demo0_external_target_criteria_schema.py --basetemp=.pytest-temp-17
```

```
201 tests collected in 0.36s
```

(198 pre-existing across the five files, per the orchestrator's own pre-measured figure, plus this
plan's own 3 new tests in `tests/test_demo0_execution_path_reconciliation.py` = 201, reconciling
exactly.)

Whole-suite collection:

```
./.venv/Scripts/python.exe -m pytest -q --collect-only -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full
```

```
1939 tests collected in 10.93s
```

**Reconciling the collected total.** The orchestrator's own pre-measured figure (taken via
`--collect-only`, before this plan ran, and therefore before this plan's own Task 1 added its 3
tests) was `1936` = `1734` (Phase 16 close baseline) + `198` (Phase 17's five test files, before
this plan) + `4` (Phase 16 post-close CR fixes). This plan's Task 1 added exactly 3 new tests
(`test_the_phase_seventeen_record_states_the_required_positions`,
`test_every_test_the_phase_seventeen_record_cites_exists`,
`test_no_phase_seventeen_plan_invokes_a_bare_python`) to
`tests/test_demo0_execution_path_reconciliation.py`. `1936 + 3 = 1939` — the collected total
reconciles exactly; not a smaller total (the finding this plan's own action text names as a
concern that did not arise here).

**Step B — the run.**

```
./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-17-full
```

Taken in the background, exactly once, after confirming zero running python processes
(`tasklist | grep -ic python` → `0` immediately before launch). This is the phase's entire
full-suite budget, now spent — it is not re-run below, including after the investigation in Step
D.

Verbatim final summary line:

```
3 failed, 1936 passed in 706.00s (0:11:45)
```

Verbatim `FAILED` lines:

```
FAILED tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

**Passed-count arithmetic.** `passed == collected − failed` → `1939 − 3 = 1936` — matches the
observed `1936` exactly. Observed runtime `706.00s` (`0:11:45`), within the measured 8.5–30-minute
range for this tree.

**Step C — reconciliation.** The accepted residual, per `16-MATRIX-DECISIONS.md` § 11, is exactly
these two node IDs:

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

**The observed `FAILED` set is NOT exactly this set.** A third failure appeared:
`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`.
Per this plan's own instruction, this third failure is recorded as a finding, not smoothed into the
accepted residual, and the full suite is not re-run to make it disappear.

**Step D — investigation of the third failure (targeted per-file runs only, never a second
full-suite run).** `test_no_real_credential_or_key_material_in_the_repository` (T-5-45) asserts
that the repository-wide scan's set of unreadable paths equals a pinned allowlist
(`_PINNED_UNREADABLE_PATHS`) exactly. The failure's own assertion message named the newly-observed
unreadable paths verbatim: entries under `.pytest-temp-17/`, `.pytest-temp-17-full/`, and
`.pytest-temp-verifier/` — pytest `tmp_path`-fixture directories, not credential material.

Investigated: `.pytest-temp-17` and `.pytest-temp-17-full` did not exist in this repository at the
start of this plan's own execution (confirmed against the session's own initial `git status`
snapshot) — both were created by this plan's own, phase-prescribed pytest invocations (`17-
VALIDATION.md`'s own "Quick run command"/"Full suite command", which name exactly these
`--basetemp` values at the repository root). Removing them (plain `rm -rf .pytest-temp-17
.pytest-temp-17-full` — not `git clean`, not touching any tracked or Wave 2D untracked path) and
re-running the single affected test in isolation
(`./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository --basetemp=.pytest-temp-17-verify-fix`,
a targeted per-file run, never a second full-suite run) still failed — the remaining offending
paths are exclusively under `.pytest-temp-verifier/`, verbatim:
`.pytest-temp-verifier/test_an_interrupted_write_leavcurrent`,
`.pytest-temp-verifier/test_cr16_01_candidate_test_ev0/scratch_hayes/`,
`.pytest-temp-verifier/test_cr16_01_candidate_test_evcurrent`,
`.pytest-temp-verifier/test_population_gate_blocked_rcurrent`,
`.pytest-temp-verifier/test_the_matrix_is_reproduciblcurrent`,
`.pytest-temp-verifier/test_the_writer_refuses_a_councurrent`,
`.pytest-temp-verifier/test_the_writer_refuses_a_schecurrent`.

`.pytest-temp-verifier/` predates this plan's own execution entirely — it was already present,
untracked, at the start of this session, per CLAUDE.md's own recorded baseline of untracked paths
in this protected worktree, and it is not a path this plan's own commands ever named or wrote to.
Per this plan's scope boundary (only auto-fix issues directly caused by the current task's own
changes) and CLAUDE.md's protected-worktree constraint, this directory is left untouched — it may
belong to a different, possibly concurrent session in this same working tree, and deleting an
unknown directory outside this plan's own scope is exactly the kind of destructive action the
protected-worktree rule exists to prevent. `_PINNED_UNREADABLE_PATHS` (the credential sweep's own
security-critical allowlist) is likewise never edited to admit these paths — widening that
allowlist to quiet a leftover-litter interaction would be exactly the "loosen a gate to make a
failure disappear" pattern CLAUDE.md's threat-model rule forbids, and is not this plan's fix to
make.

**Disposition of the third failure.** Root cause: an environmental interaction between this
phase's own prescribed repository-root `--basetemp` convention (needed so concurrent pytest
invocations never collide, per Phase 15/16 precedent) and a pre-existing, out-of-scope directory
(`.pytest-temp-verifier/`) this plan did not create and does not own. This is not a defect in any
Phase 17 code, artifact, or test — it is recorded here as a finding, honestly, exactly as the
single qualifying full-suite run observed it, and is not resolved by this plan.

**`nyquist_compliant`, stated plainly.** The qualifying run's failures are **not** exactly the two
accepted residual node IDs — a third, genuine finding is present. `17-VALIDATION.md`'s frontmatter
is therefore set `nyquist_compliant: false`, with this section as the recorded reason.
