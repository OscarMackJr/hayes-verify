# Phase 10 — Envelope Boundary Agreement: Decision Record

**Status:** Closed decision record. Every choice below was already made by the developer in
`10-CONTEXT.md` before this document was written — this is the transcription D10-12 requires
(BOUNDARY-01 requires "the choice stated"; ROADMAP § Phase 10 criterion 1 requires it "written
down"), not a recommendation awaiting a ruling. Each row below cites `10-CONTEXT.md` for the
decision's provenance, and no row here records a ruling that was not given.

**Genre note.** `09-CERTIFICATION-RECOMMENDATION.md` is a different genre — an agent-prepared
recommendation awaiting a human ruling, carrying its own prominent no-ruling-yet banner and a
closing section enumerating the actions the preparing agent deliberately withheld. Only its
placement and addressability convention transfers to this document (a standalone, addressable
artifact that survives plan archival, the way that document and v1.0's recommendation documents
do). This document does not carry either of those two sections, because every choice it records
was already made.

**Rule applied throughout.** Per `CLAUDE.md` § Threat models, a row asserting that something is
enforced names the executable check that enforces it. A row with no named check says so plainly.

---

## Section 1 — The four field-level divergences (BOUNDARY-01)

Provenance: `10-CONTEXT.md` § Implementation Decisions → "Divergence direction (BOUNDARY-01)",
D10-01 (strict union) and D10-02 (fold into the existing `CERTIFICATION_ENVELOPE_MALFORMED` code).
Landed by plan 10-02.

| Divergence | Direction chosen | Why | Enforcing test(s) |
|---|---|---|---|
| `identity` five-kind covering — matrix refused (`_build_column`'s `identity_presence_value = {label: presence_by_label[label] for label in IDENTITY_LABELS}` comprehension in `portfolio_coverage_matrix._build_column` raises `KeyError` on a short identity list, so the matrix cannot simply drop its own check), gate never read it | **The gate gains the check** (D10-01's strict union) | The matrix's check cannot be relaxed without emitting a degraded cell and editing `portfolio_coverage_matrix.schema.json` — an option D10-01 rejects. Folding the gate's new check into check 1 keeps D9-10's five-code vocabulary intact (D10-02) | `tests/test_portfolio_envelope_boundary_agreement.py::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[identity__absent]` / `[identity__empty]` / `[identity__wrong_typed]` / `[identity__null]` / `[identity__degenerate]`, plus `::test_the_envelope_boundary_duplicated_constants_match_across_both_modules` (cross-checks the duplicated `_identity_is_the_five_kind_covering` implementation itself, not merely the constants) |
| `citations` is a list — same direction, same reason class | **The gate gains the check**, same fold, same reason code | Same class as `identity`: the matrix's `citations`-is-a-list check has no relaxation path that preserves `_build_column`'s existing reads | `::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[citations__absent]` / `[citations__wrong_typed]` / `[citations__null]` |
| `anchor_status` member types — gate refused `CERTIFICATION_ENVELOPE_MALFORMED` on a non-`bool` member (`portfolio_certification_gate._certification_refusal_for_stream`'s anchor member-type check, as it stood before this phase), matrix coerced via `bool(anchor_status.get(..., False))` | **The matrix gains the check** | An anchor could be made to look non-durable by *deleting* two fields rather than falsifying them — the mirror image of the CR-02 defect the gate already fixed in Phase 9 (09-REVIEW.md, `5e60ddf61d`). Silent coercion to `False` is not a refusal; it is a wrong answer with no record of why | `::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[anchor_status__empty]` / `[anchor_status__degenerate]` |
| `stream_recorded_state` entry count — gate required exactly one `status`-field-path entry (`portfolio_certification_gate._certification_refusal_for_stream`'s status-entry-count check), matrix checked only "is a list" | **The matrix gains the check** | Zero or many `status` entries let the matrix report a cell it had no principled basis for; "is a list" is strictly weaker than the gate's own cardinality check and was the entry-count half of GAP-1's asymmetry table | `::test_the_envelope_boundary_predicates_agree_on_every_degradation_case[stream_recorded_state__empty]` / `[stream_recorded_state__degenerate]` |

All twelve case IDs above were independently observed **RED** before plan 10-02's fix landed (12
failed, 28 passed against the unrepaired modules — recorded verbatim in `10-01-SUMMARY.md` §
Pre-Fix RED Observation) and **GREEN** afterward (`10-02-SUMMARY.md`: "All 40 degradation cases now
pass").

---

## Section 2 — The three open questions CONTEXT.md did not anticipate

Each was settled inside its own plan's `<decisions_this_plan_settles>` block, then transcribed
here per D10-12. Provenance is the plan, not this document; no new judgement was made in writing
this section.

**D10-06's collector scope** (settled in plan 10-03). Chosen: **boundary-surface scope** — the two
boundary predicates (`_envelope_boundary_ok`, `_certification_refusal_for_stream`) plus their named
helper (`_identity_is_the_five_kind_covering`), declared explicitly via
`_BOUNDARY_SURFACE_FUNCTIONS`/`_BOUNDARY_SURFACE_CONSTANTS` in
`tests/test_portfolio_envelope_boundary_agreement.py` — not a whole-module AST walk. Reason: the
phase's own domain statement (`10-CONTEXT.md` § Phase Boundary) names exactly these two functions;
`_build_column`'s reads of `identity`/`citations`/`stream_recorded_state`/`anchor_status` happen
only *after* the boundary predicate has already accepted the envelope and were never part of the
GAP-1 divergence, so including them in the collector's surface would require an allowlist entry per
read with no corresponding boundary-agreement question to answer. Enforcing test:
`::test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules`, driven by the
six-form `_EnvelopeFieldReadVisitor` collector and its own non-vacuity control,
`::test_the_envelope_boundary_field_read_set_gate_fires_on_an_asymmetric_module_pair`.

**D10-04's fifth mutation kind** (settled in plan 10-01). Chosen: renamed **`degenerate`**,
defined per field type rather than applied mechanically — a whitespace-only string for the four
string fields (`schema_version`, `module`, `stream_id`, `read_state`), a one-element list holding a
whitespace-only string for the three list fields (`identity`, `citations`, `stream_recorded_state`),
and a dict of whitespace-only member values for `anchor_status`. Reason: D10-04's cited precedent
(06-REVIEW WR-01, the whitespace-only conflation under a schema `minLength: 1`) concerns a *string*
field and does not transfer mechanically to array or object fields; a grid that stringified
`anchor_status` to produce a "whitespace-only" case would test a mutation no real producer can ever
emit. `10-VALIDATION.md` § "Granularity decision" required this choice be written down rather than
applied silently — done here and in the new file's own module docstring. Enforcing test: every
`__degenerate` case id inside
`::test_the_envelope_boundary_predicates_agree_on_every_degradation_case`.

**Literal verdict tokens in the new test file** (settled in plan 10-01). Chosen: **permitted, no
fragment-assembly scheme required**. Reason: D9-05's verdict-token sweep globs
`src/hayes_verify/portfolio_*.py` and `schemas/portfolio_*.json` only (`_portfolio_module_files`,
`_portfolio_schema_files`, `test_portfolio_phase_governance.py::_portfolio_module_files` / `::_portfolio_schema_files`) and never reaches
`tests/`, confirmed by direct read (`10-RESEARCH.md` § D10-05 Closure-Pin Risk). The derivation is
now additionally pinned by plan 10-04's leg (b), so a future narrowing of that glob to include
`tests/` would be caught before it could silently force fragment-assembly retrofits across this
file. Enforcing test:
`::test_the_envelope_boundary_verdict_sweep_is_not_weakened`, whose leg (b) pins both file-surface
derivations by `==` against an independently-written second `glob` call.

---

## Section 3 — The deliberate, permanent asymmetry

One row. The gate reads `status_entries[0].get("value")` (`portfolio_certification_gate._certification_refusal_for_stream`'s recorded-status value read)
and the matrix does not. This is **not** a boundary/shape gap this phase closes — it is check 4's
own B.1 decision about *which recorded-status values block certification*, a decision D9-03 assigns
to the gate alone ("the matrix reports; the gate decides"). The matrix stays a reporter that
transcribes the recorded-state cell without forming a view about the value.

Allowlist constant naming this asymmetry explicitly, with its own four-part justification comment:
`::_FIELD_SET_ASYMMETRY_ALLOWLIST`, one
entry: `("status_entries[]", "value")`. Enforcing test:
`::test_the_envelope_boundary_field_read_sets_are_equal_across_both_modules`, which asserts the
symmetric difference between both modules' derived field-read sets equals exactly this allowlist's
union — not merely that the allowlist exists, but that it is the *only* asymmetry present.

**Correction, 2026-09-04 (10-REVIEW.md CR-02).** The two paragraphs above name the one
*field-read* asymmetry (`status_entries[0].get("value")`); they were silent on a larger *verdict*
asymmetry beside it. This test file's own module docstring and `_predicates_agree`'s docstring
(`tests/test_portfolio_envelope_boundary_agreement.py`) stated a wider, uncorrected claim — that
the matrix and the gate "reach the same accept/refuse verdict on every envelope field either one
reads," full stop. That claim is false, measured (10-REVIEW.md CR-02): on three legal,
schema-valid values the matrix accepts and reports while the gate refuses, because the gate's
checks 3–5 are the gate's own *decisions*, not boundary checks (the same D9-03 split Section 3's
opening paragraph already invokes for check 4 alone, here shown to hold for checks 3 and 5 too):

| Divergence | Stream(s) | Matrix | Gate | Agree |
|---|---|---|---|---|
| `read_state == "BLOCKED"` | aa4, ruby, cpp3 | accepts | `CERTIFICATION_STREAM_UNREADABLE` | No |
| non-durable anchor (`anchor_status` both members `False`) | aa4, ruby, cpp3 | accepts | `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` | No |
| recorded status `"expired"` | aa4 | accepts | `CERTIFICATION_STREAM_BLOCKED` | No |
| recorded status `"expired"` | ruby, cpp3 | accepts | none — `BLOCKING_RECORDED_STATUS` is empty (D10-09) | Yes |

BOUNDARY-01's true, narrower scope is agreement on every *shape* degradation of every field
either module reads (D10-03/D10-04's 8×5 table) — not agreement on every legal value either
module's own decision logic can produce. The module docstring and `_predicates_agree`'s own
docstring are corrected to this narrower, true claim, and the divergence table above is pinned,
not merely disclosed, by
`::test_the_envelope_boundary_predicates_diverge_only_on_the_gates_three_decision_arms`.

---

## Section 4 — What this phase did not do, and why

Three entries, each a decision rather than an omission.

1. **`BLOCKING_RECORDED_STATUS` stays `()` for ruby and cpp3 — declined, not deferred (D10-09).**
   Ruby's real recorded-status token is `CERTIFIED`; D9-05's verdict-token sweep scans
   `src/hayes_verify/portfolio_*.py` as raw text, with no docstring exclusion, for `PASS`/`FAIL`/
   `APPROVED`/`CERTIFIED` as case-sensitive contiguous substrings. Making check 4 reachable for
   ruby/cpp3 by either rejected route — assembling `CERTIFIED` from fragments inside production
   source, or relocating `BLOCKING_RECORDED_STATUS` outside the swept surface — would defeat or
   evade the sweep it is meant to satisfy, not honour it. This was a live option considered and
   explicitly declined in `10-CONTEXT.md`, not a question left open for a later phase. Enforcing
   tests: `::test_the_envelope_boundary_check_4_arm_is_structurally_unreachable_for_ruby_and_cpp3`
   (the whole `BLOCKING_RECORDED_STATUS` table pinned by `==`, plus the structural single-route
   proof that `CERTIFICATION_STREAM_BLOCKED` has exactly one guarded return site) and
   `::test_the_envelope_boundary_check_4_arm_does_not_fire_for_ruby_or_cpp3_on_any_recorded_status`
   (8 cases: both streams × all four recorded-status values verifier W-2 measured).

2. **No schema was edited (D10-15).** All three portfolio schemas stay byte-identical — no
   `schema_version` bump, no negative-control rewrite. The strict-union tightening forces none: the
   matrix still emits two anchor booleans and the same `recorded_state` cell shape. Enforcing
   check: `git diff --quiet -- schemas` exits `0`, re-asserted at this phase's own close in Task 2's
   `<verify>` block below.

3. **`cross_stream_assertions`, `reasons`, `primary_reason` and `detail` are excluded from the
   degradation sweep** because neither module reads any of the four (confirmed by grep — zero hits
   for `envelope.get("cross_stream_assertions")`, `"reasons"`, `"primary_reason"`, `"detail"` in
   either module's source, per `10-RESEARCH.md` § Field-by-Field Read Table). `cross_stream_
   assertions` specifically is GAP-2's field and is assigned to **Phase 11's CONTROL-02**
   (`10-CONTEXT.md` § Deferred Ideas), not deferred silently — named here as the phase boundary
   that decides it.

---

## Section 5 — The correction to GAP-1's evidence

Carried verbatim in substance from `v2.0-MILESTONE-AUDIT.md` § GAP-1 (`:157-176`), which itself
corrects the original checker's own reported evidence.

Corrupting `identity` or `citations` on AA4 does **not** yield `RECOMMENDATION_PREPARED` against
the real portfolio: all three streams already refuse for independent reasons unrelated to this
phase's checks, and
`tests/test_portfolio_certification_gate.py::test_the_gate_refuses_the_real_portfolio_as_measured`
pins the outcome `BLOCKED` with exactly 3 refusals. The asymmetry this phase closes is observable
**only on a synthetic, otherwise-clean stream** — a stream that would pass every other check and
differs from the real portfolio only in the one field being degraded.

**This phase closes a proven gap in a defence-in-depth boundary, not a currently-exploitable
path.** The outer decision the real portfolio already reaches (`BLOCKED`, 3 refusals) is correct
today independently of this phase's outcome; what this phase adds is that the *inner* boundary
agreement — the matrix and the gate reaching the same accept/refuse verdict field-for-field — now
holds structurally rather than only on the inputs someone happened to test.

---

## Section 6 — The D10-16 disclosure

`tests/test_portfolio_certification_gate.py`, a Phase 9 file, was touched under D10-16's explicit,
disclosed exception to D10-07's "no new tests in Phase 9 files" scope rule — a **fixture-builder
repair**, not a gate change. `10-CONTEXT.md`'s own D10-16 text names only `_clean_envelope`
(`:643-659`); research (`10-RESEARCH.md` § D10-16 Blast Radius) and the pattern mapper
independently found two further call sites that build a clean envelope by literal dict rather than
by calling `_clean_envelope`, both missing `identity`/`citations` identically. All three sites were
repaired by plan 10-02 Task 3:

1. **`_clean_envelope`** (`:643-659`, the shared helper) — one dict literal.
2. **`test_the_gate_accepts_a_synthetic_fully_clean_stream`** (originally `:234-249`) — one inline
   literal.
3. **`test_the_non_refusing_arm_is_reachable_at_all`** (originally `:524-562`) — three inline
   literals (`clean_aa4`, `clean_ruby`, `clean_cpp3`).

**Five dict literals total.** The reason for all three: the gate's two new checks (Section 1 above)
read `identity` and `citations` for the first time; every one of these five literals previously
omitted both fields and was used in a test asserting **no refusal**. Once the gate reads those
fields, an envelope missing them is malformed by the gate's own new check-1 fold, so every one of
these five literals would otherwise have turned a passing boundary control into a false refusal.

**No assertion's expected outcome changed.** Every `is None` stays `is None`;
`test_the_non_refusing_arm_is_reachable_at_all`'s `RECOMMENDATION_PREPARED`/empty-refusals
assertions are unchanged. `10-02-SUMMARY.md` records the executable proof:
`git diff -U0 -- tests/test_portfolio_certification_gate.py | grep -E "^[+-][[:space:]]*assert"`
printed nothing at the time of the edit — Task 2 of this plan re-runs that same check at phase
close (T-10-52's own enforcing check within its own plan, not merely a citation of plan 10-02's).

**Enforced going forward, not merely remembered.** The now-renamed
`::test_the_envelope_boundary_repair_covers_every_clean_envelope_literal_in_both_portfolio_test_files`
(plan 10-09; see the dated sub-heading immediately below for why it was renamed and rescoped)
AST-walks both `tests/test_portfolio_certification_gate.py` and
`tests/test_portfolio_coverage_matrix.py` for every `schema_version`-carrying dict literal,
requires each non-exempt one to carry `identity` and `citations`, and floors the non-exempt count
at 5 rather than pinning it by equality — a legitimate sixth literal no longer forces a maintainer
to edit two numbers in an unrelated file. D10-16's three repair sites
(`_clean_envelope`, `test_the_gate_accepts_a_synthetic_fully_clean_stream`,
`test_the_non_refusing_arm_is_reachable_at_all`) are now pinned by enclosing-function *name*, a
superset assertion, rather than approximated by the bare count the `== 5` pin was reaching for.

### Second Phase 9 edit, 2026-09-04 (10-REVIEW.md WR-01)

A second, disclosed edit to the same Phase 9 file, under the same D10-16 reasoning as the first: a
**fixture/mirror repair, not a gate change**. `_permissive_refusal_skipping_the_read_state_check`
(`tests/test_portfolio_certification_gate.py`) is a test-local, deliberately permissive variant of
`_certification_refusal_for_stream`, built only to prove check 3 (`read_state == "BLOCKED"`) is
what produces `CERTIFICATION_STREAM_UNREADABLE`. Its own docstring claimed "the only behavioural
difference from the real function is the one check this test deliberately removes" — Phase 10
added two checks to the real function (the `identity` five-kind-covering check and the
`citations`-is-a-list check, Section 1 above) and not, until this plan, to this mirror, so the
claim was false: the mirror accepted `identity = None` and `citations = "nope"` where the real gate
refused. It also hard-coded the required-key tuple
(`("schema_version", "stream_id", "module", "read_state")`) instead of reading
`gate_module._REQUIRED_ENVELOPE_KEYS`, a second drift channel.

Both are repaired: the required-key tuple now reads `gate_module._REQUIRED_ENVELOPE_KEYS`, and the
two checks Phase 10 added to the real function are reproduced in the mirror, in the real function's
own order, immediately before the "Check 3 deliberately skipped" comment.

**No assertion's expected outcome changed.** Same executable proof as the first edit:
`git diff -U0 -- tests/test_portfolio_certification_gate.py | grep -E "^[+-][[:space:]]*assert"`
printed nothing for this edit either (measured at plan 10-09's own commit, before either
acceptance criterion was checked).

**Enforced going forward, not merely remembered by the docstring.** The docstring no longer
asserts the one-difference claim itself; it cites the test that enforces it:
`::test_the_envelope_boundary_permissive_mirror_differs_from_the_real_gate_only_on_the_read_state_check`
(plan 10-09), which drives both the real gate and the mirror over the same 40-case degradation
table Section 1's enforcing tests use, asserts they agree on all 40, closes with a non-vacuity leg
proving the comparison can report a real divergence (a `read_state == "BLOCKED"` envelope), and
pins WR-01's own two measured rows (`identity = None`, `citations = "nope"`) as the two inputs the
unrepaired mirror was measured accepting and the repaired mirror now refuses, matching the real
gate.

---

*Phase: 10-envelope-boundary-agreement*
*Written: 2026-09-04, as part of plan 10-05*
*Section 6 extended: 2026-09-04, as part of plan 10-09*
