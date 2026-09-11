# Phase 16 — Control Support Matrix: Decision Record

**Status:** Closed decision record. Every position below transcribes a choice already made in
`16-CONTEXT.md` (D16-01..D16-15, the "Claude's Discretion" items) or already implemented and
tested in plans `16-01` through `16-05`. This is the written-record transcription CTRL-04, CTRL-05
and CTRL-06 require ("the record says so"), following the genre `15-AUTHORITY-DECISIONS.md`
established — it does not carry an agent-prepared-recommendation banner, because no ruling is being
requested here. No checkpoint was reached or performed anywhere in Phase 16 (every plan in this
phase is `autonomous: true`), and nothing in this document records a human ruling on anything. The
CTRL-04 adequacy judgement — whether the "smaller defensible profile" position below is itself
adequate — is left entirely to `/gsd-verify-work`, as `16-VALIDATION.md`'s own manual-only item
states.

**Rule applied throughout**, per `CLAUDE.md` § Threat models: a row asserting that something is
enforced names the executable check that enforces it. Every position below either names its
enforcing test (`tests/<file>.py::<name>`) or is explicitly a measured, unenforced fact.

---

## 1. Why this document exists, and status

`16-CONTEXT.md` § Specific Ideas states the general rule this phase follows: *"where two documents
disagree, write the reconciliation down rather than silently picking."* Phase 16 reconciled several
such disagreements — the `wave2d_evaluator_registry_v1_5.json` header-versus-rows contradiction
(D16-02), CTRL-05's "tracked rules files" wording against a tree with zero tracked matches (D16-03),
a field added beyond spec section 5's nineteen (D16-08), and one token shared between two of the
seven section 12 concepts (D16-14) — and this document is where each is written down, together with
every predicate the matrix module implements and where its proof lives.

No checkpoint exists in this phase and none is performed here. `16-06-PLAN.md`'s own frontmatter
prohibition states this in full: this record must not, and does not, record any human review, final
acceptance, evidence promotion, or checkpoint ruling as performed, and does not author a ruling on
the DEMO-0 review gate or on the adequacy of § 5's smaller-defensible-profile position.

---

## 2. Recorded additions beyond section 5's nineteen fields

Spec section 5 declares nineteen row fields. `src/hayes_verify/demo0_control_support_matrix.py`'s
`RECORDED_ROW_ADDITIONS` constant names the six added beyond that set, per the D15-11
recorded-addition precedent `15-COMPONENT-INVENTORY.md` § 3 established for Phase 15's own
`UNRESOLVED` fourth classification state — an addition is written down as an addition, not silently
folded into the nineteen as if the spec had always named it:

- `eligibility_conditions` (D16-08) — the ten-key § 7 condition tri-state map. This is what makes
  CTRL-04's "derived from the rows" checkable at all: `demo_eligible` is a pure function of this
  field's ten entries (`derive_demo_eligible`), never a separately-set flag.
- `applicability_classification`, `evidence_sufficiency_state`, `machine_result_state`,
  `final_acceptance_state`, `evidence_promotion_state` (D16-15) — five of the seven section 12
  concept fields. The sixth concept, Machine Support, is carried by the already-nineteen
  `machine_support_state` field; the seventh, Human Review, is carried by the already-nineteen
  `requires_human_review` field. Neither Machine Support nor Human Review is a recorded addition —
  only the five fields above are.
- `candidate_classification` (per row) and the top-level `candidate_source_ledger` and
  `candidate_delta_summary` (D16-04) — the candidate shadow pass's own additions, every key inside
  them prefixed `candidate_` and structurally enforced by the schema's `propertyNames` pattern
  (`$defs.candidate_block`, `$defs.candidate_ledger_entry`).

---

## 3. The ten condition predicates, as implemented

Each of the ten `CONDITION_KEYS` entries below is implemented by its own `_evaluate_*` function in
`src/hayes_verify/demo0_control_support_matrix.py`, keyed `"1"`..`"10"` in that declared order
(`evaluate_conditions`, never `sorted(...)`, which would place `"10"` before `"2"`).

| # | Function | Decision(s) | Live status set (measured, § 9) |
|---|---|---|---|
| 1 | `_evaluate_identity_condition` | D16-07 | `DEMONSTRATED` only |
| 2 | `_evaluate_applicability_condition` | D16-05, D16-10 | `NOT_DEMONSTRATED` only |
| 3 | `_evaluate_evidence_condition` | D16-06 | `DEMONSTRATED`, `FAILED` |
| 4 | `_evaluate_route_condition` | D16-03 | `NOT_DEMONSTRATED` only |
| 5 | `_evaluate_evaluator_condition` | D16-01, D16-02 | `FAILED`, `NOT_DEMONSTRATED` |
| 6 | `_evaluate_target_technology_condition` | D16-09 | `NOT_DEMONSTRATED` only |
| 7-10 | `_evaluate_test_evidence_condition` | D16-11 | `NOT_DEMONSTRATED` only |

**Condition 1 (identity, D16-07).** Never reads `classification_status` (that is condition 2's
concern, D16-05). Reason codes: `IDENTITY_CONFIRMED` (`DEMONSTRATED`, catalog and scope names
agree); `IDENTITY_SOURCE_NOT_ADMITTED` (`NOT_DEMONSTRATED`, either identity source unadmitted);
`IDENTITY_NAME_ABSENT` (`NOT_DEMONSTRATED`, either name missing or blank); `IDENTITY_NAME_MISMATCH`
(`FAILED`, exact `!=` comparison, no case-folding, whitespace stripping or Unicode normalisation).
Measured 0 live mismatches — the `FAILED` arm is proved reachable only by mutation (M16-01, M16-02;
§ 8).

**Condition 2 (applicability, D16-05, D16-10).** Never returns `FAILED`. Reason codes accumulate,
never short-circuit on the first one: `APPLICABILITY_AUTHORITY_NOT_ADMITTED` /
`APPLICABILITY_AUTHORITY_ENTRY_ABSENT` (archive authority unusable);
`APPLICABILITY_CLASSIFICATION_PROVISIONAL` (the catalog's `classification_status` is not
`_SETTLED_CLASSIFICATION_STATUS`, the literal `"APPROVED"` — the only value that clears this
reason, D16-05); `APPLICABILITY_AUTHORITY_ARCHIVE_SCOPED` (the archive's `assessment_semantics`
equals `CURRENT_POLICY_AGAINST_HISTORICAL_SNAPSHOT`, D16-10); `APPLICABILITY_REQUIRES_TARGET_
CLASSIFICATION` (the archive's `classification_unknown_treatment` equals `APPLICABILITY_
UNRESOLVED`, D16-10). Any accumulated reason code yields `NOT_DEMONSTRATED`; none yields
`DEMONSTRATED`/`APPLICABILITY_RESOLVABLE`. Measured live: all 80 rows carry the last three reason
codes together (every catalog row is `PROVISIONAL`, per `16-05-SUMMARY.md`'s `Counter` measurement).

**Condition 3 (evidence authority agreement, D16-06).** `EVIDENCE_AUTHORITY_AGREED`
(`DEMONSTRATED`, catalog and scope-registry `scope`/`evidence_authority` values both usable and
equal); `EVIDENCE_AUTHORITY_SOURCE_NOT_ADMITTED` / `EVIDENCE_AUTHORITY_ABSENT`
(`NOT_DEMONSTRATED`); `EVIDENCE_AUTHORITY_SOURCES_DISAGREE` (`FAILED`, naming both sources and both
values). Measured live: the two published sources disagree on 14 of 80 controls (D16-06's own
number); the remaining 66 agree.

**Condition 4 (route, D16-03).** `ROUTE_RULES_ENTRY_PRESENT` (`DEMONSTRATED`);
`ROUTE_FAMILY_UNKNOWN` / `ROUTE_NO_ADMITTED_RULES_FILE` / `ROUTE_NO_RULES_ENTRY` /
`ROUTE_RULES_ENTRY_INCOMPLETE` (`NOT_DEMONSTRATED`); `ROUTE_RULES_ENTRY_UNSUPPORTED` (`FAILED`).
Measured live: `NOT_DEMONSTRATED`/`ROUTE_NO_ADMITTED_RULES_FILE` on every row — the published
rules-file set is empty (§ 6).

**Condition 5 (evaluator, D16-01, D16-02).** `EVALUATOR_CONFIRMED` (`DEMONSTRATED`);
`REGISTRY_DECLARES_UNSUPPORTED` (`FAILED`, `supported is not True`); everything else
(`REGISTRY_SOURCE_NOT_ADMITTED`, `REGISTRY_SOURCE_MALFORMED`, `REGISTRY_ROW_ABSENT`,
`REGISTRY_ROW_NOT_IMPLEMENTED`, `REGISTRY_HEADER_CONTRADICTS_ROWS`, `EVALUATOR_CODE_NOT_ADMITTED`,
`EVALUATOR_FAMILY_MODULE_ABSENT`) is `NOT_DEMONSTRATED`, and several of these reason codes can
accumulate on the same row. Measured live: 56 rows `FAILED`/`REGISTRY_DECLARES_UNSUPPORTED`; 24
rows `NOT_DEMONSTRATED` carrying both `REGISTRY_HEADER_CONTRADICTS_ROWS` (D16-02's computed
header/row contradiction) and `EVALUATOR_CODE_NOT_ADMITTED` (`evaluator_registry.py` is untracked,
D16-01). No row reaches `DEMONSTRATED` against published authority.

**Condition 6 (target technology, D16-09).** Unconditionally `NOT_DEMONSTRATED`/
`TARGET_CLASS_UNDEFINED` on every row, in both matrix modes. No demo target class is assumed —
Phase 17 (TGT-01) writes target criteria only.

**Conditions 7–10 (test evidence, D16-11).** `NAMED_TEST_ADMITTED` (`DEMONSTRATED`, at least one
admitted test module's own `test_*` name matches the condition's `CONDITION_TEST_NAME_PATTERNS`
entry — quoted below); `NO_ADMITTED_NAMED_TEST` (`NOT_DEMONSTRATED`) otherwise. Measured live:
`NOT_DEMONSTRATED` on every row for all four conditions — zero admitted (published) test modules
import an evaluator family module (measured in plan `16-02`). Agent code inspection never counts as
evidence for these four conditions — that would be prose asserting a control, the CLAUDE.md rule
applied at row level; only a named, committed, admitted test counts.

### Discretion choices this section names

- **`_SETTLED_CLASSIFICATION_STATUS`, `"APPROVED"`, is the only value that clears D16-05's
  `APPLICABILITY_CLASSIFICATION_PROVISIONAL` reason.** Any other `classification_status` value,
  including a future one the EMS catalog might introduce, keeps the reason attached.
- **Rules files resolve by canonical name only.** `_load_rules_files`'s `by_family` map is built
  only from paths matching `_CANONICAL_RULES_PATH_RE`
  (`^registry/([A-Za-z0-9_]+)_rules\.json$`); a `.patched` variant is classified into `on_disk` (so
  its git state is visible in the candidate ledger) but is never consulted by condition 4.
- **`CONDITION_TEST_NAME_PATTERNS`, quoted:** `{"7": r"(?:^|_)(?:fails?_closed|missing|malformed|
  absent)(?:_|$)", "8": r"(?:^|_)(?:provenance)(?:_|$)", "9": r"(?:^|_)(?:unsupported|never_pass|
  not_pass)(?:_|$)", "10": r"(?:^|_)(?:explain|explanation|rationale)(?:_|$)"}`. Its weakness is
  disclosed here rather than left implicit: a test *name* is prose about what the test does, not a
  proof that the test's body actually exercises the claimed behaviour — this is a lower bound on
  evidence strength, applied identically to both matrix modes (no mode gets a looser bar).
- **`supported_technologies` and `measure_authority_source` resolve only from a loaded, admitted
  source key** whose name contains `"technolog"` or `"measure"` respectively (case-insensitive
  substring, `build_control_row`'s `tech_candidates`/`measure_candidates` loops) — never invented.
  At this pin, no admitted source carries either key, so both fields are `NO_SOURCE` on every row.
- **`requires_runtime_evidence` is always `RUNTIME_EVIDENCE_UNDETERMINED`**, unconditionally
  (`build_control_row`, no branch), because no admitted source declares a runtime-evidence
  requirement one way or the other.
- **`v1_8` governs candidate mode as the highest non-draft version.** `CANDIDATE_REGISTRY_PATH`
  names `registry/wave2d_evaluator_registry_v1_8.json` directly; `v1_8_draft` is loaded, classified,
  and reported in `candidate_registry_comparison` but never consulted for row-building.

---

## 4. The state reducer

`select_machine_support_state` iterates `MACHINE_SUPPORT_STATE_PRECEDENCE` — quoted in full, most
fundamental gap first, never a hand-written if/elif chain:

```
(AUTHORITY_GAP, UNSUPPORTED, EVALUATOR_GAP, COLLECTOR_GAP, RUNTIME_ROUTE_GAP,
 DETECTOR_QUALITY_GAP, HUMAN_REVIEW_REQUIRED, PARTIAL, MACHINE_READY)
```

The nine arm predicates it evaluates (`human` = `requires_human_review == "HUMAN_REVIEW_REQUIRED"`;
`runtime` = `requires_runtime_evidence == "RUNTIME_EVIDENCE_REQUIRED"`; `six` = all of
`MACHINE_SIDE_CONDITION_KEYS` (`"3", "4", "5", "7", "8", "9"`) are `DEMONSTRATED`):

```
AUTHORITY_GAP:        condition 3 != DEMONSTRATED, or condition 5's reason codes intersect
                       REGISTRY_AUTHORITY_GAP_CODES
UNSUPPORTED:           condition 5 == FAILED and not human
EVALUATOR_GAP:         condition 5 == NOT_DEMONSTRATED and not human
COLLECTOR_GAP:         condition 4 != DEMONSTRATED and not runtime and not human
RUNTIME_ROUTE_GAP:     condition 4 != DEMONSTRATED and runtime and not human
DETECTOR_QUALITY_GAP:  any of conditions 7, 8, 9 == FAILED, and not human
HUMAN_REVIEW_REQUIRED: human and not six
PARTIAL:               not six
MACHINE_READY:         six
```

**Why D16-13's iff holds.** Every arm other than `MACHINE_READY` requires some member of
`MACHINE_SIDE_CONDITION_KEYS` to be not-`DEMONSTRATED`: `AUTHORITY_GAP` needs condition 3 or 5 off;
`UNSUPPORTED`/`EVALUATOR_GAP` need condition 5 off; `COLLECTOR_GAP`/`RUNTIME_ROUTE_GAP` need
condition 4 off; `DETECTOR_QUALITY_GAP` needs one of conditions 7/8/9 `FAILED` (hence not
`DEMONSTRATED`); `HUMAN_REVIEW_REQUIRED` and `PARTIAL` both require `not six` directly, which by
definition means some machine-side key is not `DEMONSTRATED`. So `MACHINE_READY` — `six` — can only
be reached when all six machine-side conditions are `DEMONSTRATED`, and is reached whenever they
are (the arm fires unconditionally on `six`, with no further gate) — the "iff" is exact, not merely
one direction, and this is the invariant `test_machine_ready_iff_six_conditions` checks exhaustively
over `3**6 = 729` status combinations crossed with both human/runtime flags (2,916 calls total).

**States the committed rows reach (measured, § 9).** Published: `AUTHORITY_GAP` (35),
`UNSUPPORTED` (41), `HUMAN_REVIEW_REQUIRED` (4); every other state 0. Candidate: `AUTHORITY_GAP`
(49), `UNSUPPORTED` (27), `HUMAN_REVIEW_REQUIRED` (4); every other state 0. `EVALUATOR_GAP`,
`COLLECTOR_GAP`, `RUNTIME_ROUTE_GAP`, `DETECTOR_QUALITY_GAP`, `PARTIAL` and `MACHINE_READY` are
reachable only through synthetic condition maps (`16-02-SUMMARY.md`'s `test_every_machine_support_
state_is_reachable`; `16-03-SUMMARY.md`'s condition-arm reachability tests) — never by the real,
unpatched evaluator against either published or candidate inputs. `RUNTIME_ROUTE_GAP`, for
instance, needs `RUNTIME_EVIDENCE_REQUIRED`, which no source emits (§ 3 above), so it can never be
reached live in either mode.

**D16-02's contradiction dominates as `AUTHORITY_GAP`, masking `EVALUATOR_GAP` on supported rows.**
Because `REGISTRY_HEADER_CONTRADICTS_ROWS` is a member of `REGISTRY_AUTHORITY_GAP_CODES`, a row
whose header/row count disagrees lands `AUTHORITY_GAP` (earlier in the precedence tuple) rather
than `EVALUATOR_GAP`, even on a row where, absent the header contradiction, only an evaluator-side
gap (`EVALUATOR_CODE_NOT_ADMITTED`) would otherwise apply. Nothing is hidden by this: every
condition's own reason codes stay visible in `eligibility_conditions` regardless of which single
state the top-level reducer selects (D16-12).

---

## 5. CTRL-04 position

A smaller defensible control profile is preferred over nominal 80-control coverage; the
demo-eligible count is an output of this reconciliation, not a target.

The measured count — `demo_eligible_count = 0`, `machine_ready_count = 0` at this EMS pin — is,
however small, a legitimate DEMO-0 result under spec sections 7 and 17: no predicate anywhere in
this module was tuned, loosened, or special-cased to move it. Every condition evaluates the same
way regardless of what the resulting count would be, and `test_no_literal_governs_eligibility`
(§ 8) proves no literal `15`/`20`/`25`/`80` — nor any integer literal other than `0`/`1` inside the
scoped eligibility-governing functions, tuple-index subscripts correctly excluded — governs the
result.

---

## 6. CTRL-05 and D16-03

The published rules-file set is derived at run time from `git ls-files`/`path_git_state`, never
asserted: `published_rules_files = {"glob": "registry/*_rules*.json", "derived_by": "per-path
path_git_state (git ls-files --error-unmatch, status --porcelain, check-ignore)",
"published_paths": []}`. Zero of the 11 on-disk `registry/*_rules*.json` files are tracked on
`planning/aa4-d8-milestone` — the same absence D16-03 recorded. The rules files themselves sit in
the D16-04 candidate delta (`candidate_source_ledger`), classified but never consulted for
published-authority eligibility.

`REQUIREMENTS.md` CTRL-05 is **not amended**. Its "tracked rules files" wording is measured as
empty at this pin, not reworded to match — per `16-CONTEXT.md` § Deferred Ideas, amending it was
offered and declined; D16-03 records the absence in the artifact instead.

---

## 7. The D16-14 shared token

`HUMAN_REVIEW_REQUIRED` is the one documented, test-pinned token present in both the
`machine_support` and `human_review` § 12 concept vocabularies — pinned by `SHARED_TOKEN_
EXCEPTIONS = frozenset({("machine_support", "human_review", "HUMAN_REVIEW_REQUIRED")})` and
enforced by `tests/test_demo0_control_support_matrix.py::test_concept_vocabularies_disjoint`, which
asserts the seven vocabularies are pairwise disjoint apart from exactly this one recorded exception,
non-vacuously (an injected overlap and an emptied exception set are both independently caught).

---

## 8. Where the proof lives

- `.planning/phases/16-control-support-matrix/16-RED-OBSERVATIONS.md` — the plan 16-01 discovery-
  token-collision fix, CTRL-03's two inversions observed RED against four named defects
  (M16-03..M16-06), and D16-04's candidate-isolation invariant observed RED against two named leak
  defects (M16-07, M16-08) — every capture verbatim.
- `.planning/phases/16-control-support-matrix/16-MUTATION-LEDGER.md` — the eight-mutant registry
  (M16-01..M16-08), pinned to the executable `_MUTANTS` table by
  `tests/test_demo0_control_support_matrix_mutation_kills.py::test_the_mutation_ledger_matches_the_registry`.
- Named tests, cited `tests/<file>.py::<name>`:
  - `tests/test_demo0_control_support_matrix.py::test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`
    (the plan 16-01 regression guard).
  - `tests/test_demo0_control_support_matrix.py::test_a_real_supported_row_is_blocked_by_header_and_code`,
    `tests/test_demo0_control_support_matrix.py::test_every_supported_row_names_the_header_contradiction`,
    `tests/test_demo0_control_support_matrix.py::test_the_registry_header_findings_are_computed_not_asserted`
    (D16-02).
  - `tests/test_demo0_control_support_matrix.py::test_evaluator_code_must_be_published_for_condition_five`,
    `tests/test_demo0_control_support_matrix.py::test_unsupported_rows_fail_condition_five`
    (D16-01).
  - `tests/test_demo0_control_support_matrix.py::test_the_published_rules_file_set_is_derived_at_run_time`
    (D16-03, § 6).
  - `tests/test_demo0_control_support_matrix.py::test_published_mode_admits_only_tracked_test_modules`
    (D16-11).
  - `tests/test_demo0_control_support_matrix.py::test_state_precedence_is_pinned`,
    `tests/test_demo0_control_support_matrix.py::test_every_machine_support_state_is_reachable`,
    `tests/test_demo0_control_support_matrix.py::test_machine_ready_iff_six_conditions`,
    `tests/test_demo0_control_support_matrix.py::test_nine_demonstrated_and_one_other_is_ineligible`,
    `tests/test_demo0_control_support_matrix.py::test_blocking_reason_order_is_numeric`,
    `tests/test_demo0_control_support_matrix.py::test_every_row_rederives_from_its_own_fields`
    (D16-12, D16-13, § 4).
  - `tests/test_demo0_control_support_matrix_mutation_kills.py::test_every_real_row_confirms_identity`
    (D16-07, § 3).
  - `tests/test_demo0_control_support_matrix_mutation_kills.py::test_machine_ready_inversion_unsupported_evaluator`,
    `tests/test_demo0_control_support_matrix_mutation_kills.py::test_eligibility_inversion_no_evidence_authority`
    (CTRL-03's two inversions, D16-13).
  - `tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_two_reaches_demonstrated_only_when_cleared`,
    `tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_four_reaches_each_status`,
    `tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_five_reaches_each_status`,
    `tests/test_demo0_control_support_matrix_mutation_kills.py::test_conditions_seven_to_ten_reach_demonstrated`,
    `tests/test_demo0_control_support_matrix_mutation_kills.py::test_condition_six_is_never_demonstrated`,
    `tests/test_demo0_control_support_matrix_mutation_kills.py::test_the_all_green_row_is_partial_without_named_tests`
    (§ 4's reachability claims).
  - `tests/test_demo0_control_support_matrix.py::test_candidate_isolation_holds`,
    `tests/test_demo0_control_support_matrix.py::test_candidate_reads_are_labelled_working_tree`,
    `tests/test_demo0_control_support_matrix.py::test_the_candidate_ledger_is_classified_by_the_shared_classifier`,
    `tests/test_demo0_control_support_matrix.py::test_candidate_field_diffs_follow_declared_field_order`
    (D16-04, § 2).
  - `tests/test_demo0_control_support_matrix.py::test_concept_vocabularies_disjoint`
    (D16-14, D16-15, § 7).
  - `tests/test_demo0_control_support_matrix.py::test_result_shaped_fields_carry_no_machine_support_state`
    (CTRL-02).
  - `tests/test_demo0_control_support_matrix.py::test_no_literal_governs_eligibility`,
    `tests/test_demo0_control_support_matrix.py::test_the_demo_eligible_count_is_derived_from_the_rows`
    (CTRL-04, § 5).
  - `tests/test_demo0_control_support_matrix_schema.py::test_a_well_formed_matrix_validates`,
    `tests/test_demo0_control_support_matrix_schema.py::test_no_field_accepts_another_concepts_values`,
    `tests/test_demo0_control_support_matrix_schema.py::test_an_unprefixed_candidate_key_is_rejected`
    (the schema's negative controls, D16-15, D16-04).
  - `tests/test_demo0_control_support_matrix.py::test_the_decision_record_states_the_required_positions`,
    `tests/test_demo0_control_support_matrix.py::test_every_test_the_decision_record_cites_exists`,
    `tests/test_demo0_control_support_matrix.py::test_no_phase_sixteen_plan_invokes_a_bare_python`
    (this plan's own three tests, § 1 and T-1-28).

---

## 9. Measured outcomes

Command:

```
./.venv/Scripts/python.exe -c "import json; m=json.load(open('generated/demo/demo_0_control_support_matrix.json',encoding='utf-8')); print(json.dumps(m['derived_counts'],indent=1)); print(json.dumps(m['candidate_delta_summary'],indent=1)); print({k: sorted({r['eligibility_conditions'][k]['status'] for r in m['rows']}) for k in [str(i) for i in range(1,11)]})"
```

Verbatim output:

```
{
 "demo_eligible_count": 0,
 "machine_ready_count": 0,
 "machine_support_state_counts": {
  "AUTHORITY_GAP": 35,
  "UNSUPPORTED": 41,
  "EVALUATOR_GAP": 0,
  "COLLECTOR_GAP": 0,
  "RUNTIME_ROUTE_GAP": 0,
  "DETECTOR_QUALITY_GAP": 0,
  "HUMAN_REVIEW_REQUIRED": 4,
  "PARTIAL": 0,
  "MACHINE_READY": 0
 },
 "demo_eligible_control_ids": []
}
{
 "candidate_registry_path": "registry/wave2d_evaluator_registry_v1_8.json",
 "candidate_demo_eligible_count": 0,
 "candidate_machine_ready_count": 0,
 "candidate_machine_support_state_counts": {
  "AUTHORITY_GAP": 49,
  "UNSUPPORTED": 27,
  "EVALUATOR_GAP": 0,
  "COLLECTOR_GAP": 0,
  "RUNTIME_ROUTE_GAP": 0,
  "DETECTOR_QUALITY_GAP": 0,
  "HUMAN_REVIEW_REQUIRED": 4,
  "PARTIAL": 0,
  "MACHINE_READY": 0
 },
 "candidate_rows_with_field_diffs": 80,
 "candidate_registry_header_findings": [
  {
   "source_path": "registry/wave2d_evaluator_registry_v1_8.json",
   "field": "implementation_state_counts.IMPLEMENTED",
   "header_value": 3,
   "row_count": 41
  },
  {
   "source_path": "registry/wave2d_evaluator_registry_v1_8.json",
   "field": "implementation_state_counts.PLANNED_AUTOMATED",
   "header_value": 44,
   "row_count": 7
  },
  {
   "source_path": "registry/wave2d_evaluator_registry_v1_8.json",
   "field": "implementation_state_counts.PLANNED_HYBRID",
   "header_value": 28,
   "row_count": 27
  }
 ],
 "candidate_registry_comparison": [
  {
   "path": "registry/wave2d_evaluator_registry_v1_5.json",
   "classification": "PUBLISHED",
   "content_declared_status": "CANDIDATE_FROZEN",
   "supported_row_count": 24
  },
  {
   "path": "registry/wave2d_evaluator_registry_v1_8.json",
   "classification": "CANDIDATE",
   "content_declared_status": "CANDIDATE_FROZEN",
   "supported_row_count": 41
  },
  {
   "path": "registry/wave2d_evaluator_registry_v1_8_draft.json",
   "classification": "CANDIDATE",
   "content_declared_status": "DRAFT_IMPLEMENTATION_UPDATE",
   "supported_row_count": 34
  }
 ]
}
{'1': ['DEMONSTRATED'], '2': ['NOT_DEMONSTRATED'], '3': ['DEMONSTRATED', 'FAILED'], '4': ['NOT_DEMONSTRATED'], '5': ['FAILED', 'NOT_DEMONSTRATED'], '6': ['NOT_DEMONSTRATED'], '7': ['NOT_DEMONSTRATED'], '8': ['NOT_DEMONSTRATED'], '9': ['NOT_DEMONSTRATED'], '10': ['NOT_DEMONSTRATED']}
```

This is the same measurement `16-01-SUMMARY.md` (published) and `16-04-SUMMARY.md` (candidate)
already recorded — reproduced fresh here, from the live committed artifact, not copied from either
summary — and it agrees byte-for-byte with both.

### CR16-01 fix — re-measured 2026-09-11 (superseding note, figures above kept for history)

`16-REVIEW.md` CR16-01 found that `_load_test_evidence` ignored the `mode` argument every sibling
loader honours, so a real untracked candidate test module could never be admitted for conditions
7-10 even under `CANDIDATE_SHADOW_MODE`. The fix (`tests/test_demo0_control_support_matrix.py::
test_cr16_01_candidate_test_evidence_loader_honours_mode`, GREEN; see `16-REVIEW-FIX.md`) was
applied and `generated/demo/demo_0_control_support_matrix.json` was regenerated through
`./.venv/Scripts/python.exe -m hayes_verify.demo0_control_support_matrix`. The published side was
compared field-by-field (every key except `candidate_*`-prefixed keys and
`hayes_verify_commit`) against the pre-fix committed artifact and is byte-for-byte identical — the
fix is candidate-only, per CTRL-05.

**Aggregate candidate figures are unchanged** — re-running this section's own measurement command
against the regenerated artifact reproduces exactly the same `derived_counts` (published, unaffected)
and the same `candidate_delta_summary` block quoted above:
`candidate_demo_eligible_count: 0`, `candidate_machine_ready_count: 0`,
`candidate_machine_support_state_counts` unchanged (`AUTHORITY_GAP: 49`, `UNSUPPORTED: 27`,
`HUMAN_REVIEW_REQUIRED: 4`, every other state `0`), `candidate_rows_with_field_diffs: 80`. No other
condition (2, 5, 6, 8, 9, 10) clears for any row at this pin, so no row's `candidate_demo_eligible`
flips from `false` to `true` -- matching CR16-01's own verdict that this was "a
correctness/measurement defect ... in the conservative direction," not a fail-open, and confirming
"if the candidate eligible count becomes non-zero, that is a legitimate measurement" does not arise
here: it stays zero, measured, not asserted.

**What did change, measured directly:** 50 of 80 rows' `candidate_classification` blocks changed.
For every row whose evaluator family now has at least one admitted-in-candidate-mode test module
(a real untracked `tests/test_*.py` file importing that family), condition evidence for 7-10 that
read `"no admitted test module imports hayes_verify.evaluator_families.<family>"` now correctly
reads `"no admitted test name matches condition <N>"` when a module is admitted but no test name
matches that condition's pattern -- the loader-ignoring-`mode` defect no longer collapses these two
distinct reasons into one. For the one row a matching test name was measured to exist,
**EMS-CTRL-022's candidate condition 7 now reads `DEMONSTRATED`**, with `reason_codes:
["NAMED_TEST_ADMITTED"]`, its evidence naming the one admitted untracked module
(`test_github_security_monitoring_family.py`, under `tests/`) and the one matching test function
name it defines (`test_security_monitoring_fail_closed_for_unregistered_control`) -- reproducing
exactly the fix CR16-01 asked for, against the real committed artifact, not merely a synthetic
case. Its `candidate_demo_eligible` stays `false`: conditions 2, 5, 6, 8, 9, 10 still block it.

---

## 10. Spec-less probe dispositions

**Table 1 — the 18 edge items** the phase's plan-level edge probe tracked, one row per
`must_haves.truths` entry tagged `(edge <requirement> <category>)` in a plan's own frontmatter (or,
for CTRL-05's parallel-writer leg, the paired `verification: backstop` entry). "Authoring plan"
names the plan whose frontmatter states the truth; "verification tier" is `explicit` (a named test
proves it), `backstop` (structurally guaranteed — `os.replace`'s atomicity — but not itself the
subject of a dedicated adversarial test), or `unclassified` (the edge probe could not place it in
any category).

| # | Requirement | Category | Authoring plan | Verification tier |
|---|---|---|---|---|
| 1 | CTRL-01 | empty | 16-01 | explicit |
| 2 | CTRL-01 | encoding | 16-01 | explicit |
| 3 | CTRL-01 | ordering | 16-01 | explicit |
| 4 | CTRL-01 | adjacency | 16-01 | explicit |
| 5 | CTRL-05 | concurrency (interrupted write) | 16-01 | explicit |
| 6 | CTRL-05 | concurrency (parallel writers) | 16-01 | backstop |
| 7 | CTRL-05 | empty | 16-02 | explicit |
| 8 | CTRL-02 | ordering | 16-02 | explicit |
| 9 | CTRL-02 | empty | 16-02 | explicit |
| 10 | CTRL-03 | adjacency | 16-02 | explicit |
| 11 | CTRL-03 | empty | 16-02 | explicit |
| 12 | CTRL-03 | encoding | 16-02 | explicit |
| 13 | CTRL-03 | ordering | 16-02 | explicit |
| 14 | CTRL-05 | adjacency / ordering | 16-04 | explicit |
| 15 | CTRL-02 | adjacency | 16-05 | explicit |
| 16 | CTRL-04 | boundary | 16-05 | explicit |
| 17 | CTRL-04 | precision | 16-05 | explicit |
| 18 | CTRL-06 | unclassified | 16-05 (flagged) | unclassified |

`16-05-PLAN.md` § "Flagged assumption (spec-less edge probe)" records item 18 in full: the edge
probe could not classify CTRL-06 into any edge category, so it stays flagged rather than
auto-resolved. The planner's reading — CTRL-06's edge cases are the D16-14 shared-token adjacency
(item 15, authored under CTRL-02) and the cross-field acceptance sweep
(`tests/test_demo0_control_support_matrix_schema.py::test_no_field_accepts_another_concepts_values`)
— is stated there as an assumption for review, not resolved here or anywhere in this phase.

**17 authored + 1 flagged = 18.**

**Table 2 — the four recalled prohibitions**, one per plan's `must_haves.prohibitions` entry.
"Descriptor-less" means these carry no `(edge ...)` category tag (prohibitions are negative
assertions, not edge-probed truths); "flagged-unverified" means no automated command in this phase
independently re-confirms each one's absence beyond the plan's own scope discipline (no test in any
of these four plans searches for a violation of its own prohibition after the fact).

| # | Authoring plan | Requirement | Category | Statement |
|---|---|---|---|---|
| 1 | 16-01 | CTRL-05 | safety | MUST NOT write anything into `../ems`, stage or commit any path under `registry/`, or modify `src/hayes_verify/evaluator_registry.py` or `src/hayes_verify/evaluator_families/` |
| 2 | 16-04 | CTRL-05 | integrity | MUST NOT let any candidate (unpublished) source raise a published eligibility, state or count, and MUST NOT adjust any predicate to move a published or candidate count toward an expected value |
| 3 | 16-05 | CTRL-02 | transparency | MUST NOT emit any machine-support state or `demo_eligible` value as an EMS control assessment, compliance or certification result |
| 4 | 16-06 | CTRL-06 | honesty | MUST NOT record any human review, final acceptance, evidence promotion or checkpoint ruling as performed, and MUST NOT author a ruling on the DEMO-0 review gate or on the adequacy of the smaller-profile statement |

---

## 11. The phase's full-suite measurement

**Step A — collection, before the run.**

Phase 16's own new-test count (the three files this phase created):

```
./.venv/Scripts/python.exe -m pytest -q --collect-only tests/test_demo0_control_support_matrix.py tests/test_demo0_control_support_matrix_schema.py tests/test_demo0_control_support_matrix_mutation_kills.py --basetemp=.pytest-temp
```

```
162 tests collected in 7.81s
```

(43 in `tests/test_demo0_control_support_matrix.py` + 106 in
`tests/test_demo0_control_support_matrix_schema.py` + 13 in
`tests/test_demo0_control_support_matrix_mutation_kills.py`.)

Whole-suite collection count:

```
./.venv/Scripts/python.exe -m pytest -q --collect-only --basetemp=.pytest-temp
```

```
1734 tests collected in 8.59s
```

**Reconciling the collected total.** `.planning/phases/15-authority-resolution-discovery/
15-27-SUMMARY.md` recorded the Phase 15 close figure as `1554 tests collected`, with
`2 failed, 1552 passed in 322.35s`. `1554 + 162 (Phase 16's own new-test count) = 1716` — but the
measured whole-suite total is `1734`, a difference of exactly `18`. Investigated, not rounded past:
`git log 44c7a936be..HEAD` (the commit range after 15-27's own full-suite commit) shows Phase 15's
own gap-closure round 3 (plans `15-28` through `15-32`) continued adding tests to pre-existing
`tests/test_demo0_*.py` files — `test_demo0_authority_record.py` (+4), `test_demo0_population_
gate.py` (+2), `test_demo0_population_gate_mutation_kills.py` (+1), `test_demo0_phase_governance.py`
(+1), `test_demo0_review_dispositions.py` (+7), `test_demo0_source_classifier.py` (+3) — a
`def test_`-count delta of exactly `18` between the blob at `44c7a936be` and the current tree, for
files Phase 16 never touches. `1554 + 162 + 18 = 1734` — the collected total reconciles exactly, and
the extra `18` is Phase 15's own later work continuing after its last budgeted full-suite run, not
a Phase 16 addition and not a shrinking total (the TEST-03 concern this plan's own action text
names).

**Step B — the run.**

```
./.venv/Scripts/python.exe -m pytest -q -rf --basetemp=.pytest-temp
```

Taken in the background, exactly once, after two zero-python-process checks
(`tasklist 2>/dev/null | grep -ic python` → `0`, immediately before collection and immediately
before launch). This is the phase's entire full-suite budget, now spent.

Verbatim final summary line:

```
2 failed, 1732 passed in 525.28s (0:08:45)
```

Verbatim `FAILED` lines:

```
FAILED tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
FAILED tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```

**Step C — reconciliation.** The accepted residual, per the developer's 2026-09-09 D2 ruling
(`.planning/phases/14-v1-0-debt-triage/deferred-items.md` D2, carried forward through
`15-AUTHORITY-DECISIONS.md` § 7 and `15-27-SUMMARY.md`), is exactly these two node IDs:

- `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
- `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

The observed `FAILED` set is **exactly** this set — no more, no fewer. Neither was re-opened,
re-ruled, or "fixed" by this plan, per this plan's own repository overrides and CLAUDE.md's
"Never re-open a genuinely-performed checkpoint" anti-pattern (the same discipline, applied to a D2
accepted-residual ruling rather than a checkpoint ruling).

**Passed-count arithmetic**, two independent paths, both holding:

- Whole-suite: `passed == collected − 2` → `1734 − 2 = 1732` — matches the observed `1732` exactly.
- Additive: `1552 (Phase 15 close passed) + 162 (Phase 16 new tests) + 18 (Phase 15's own later
  additions, § above) = 1732` — matches exactly, with **zero** unexplained drift (unlike
  `15-AUTHORITY-DECISIONS.md` § 7's own one-test discrepancy, which required a targeted fix; no such
  gap exists here).

**Observed runtime:** `525.28s` (`0:08:45`) — within the measured 8.5–30-minute range for this tree
(8.5 min = 510s; `525.28s` sits just above that floor).

**`nyquist_compliant`, stated plainly.** The qualifying run's failures are **exactly** the two
accepted residual node IDs — no new failure appeared, and the collected/passed totals both reconcile
exactly once the two independent, already-explained sources of test-count growth (Phase 16's own 162
new tests, and Phase 15's own later 18) are accounted for. `16-VALIDATION.md`'s frontmatter is
therefore set `nyquist_compliant: true`.
