# D7-02 — the human decision it reserved, exercised on 2026-09-07

**Status:** a new dated developer decision. D7-02 is **not** re-opened, not re-ruled, not
re-verified, and not treated as suspect. Its text is unchanged and remains exactly as recorded in
`.planning/phases/07-stream-evidence-readers/07-CONTEXT.md`.

---

## What D7-02 says

Quoted from `07-CONTEXT.md`, unedited:

> **D7-02: The Ruby and C++ objects are not reachable from any ref. Report that; never repair it.**
> [...] The layer **does not** create tags, branches, or any other ref to make the objects durable.
> Creating a ref is a repository mutation, and this layer's entire identity is that it references
> and creates nothing. Phase 7 surfaces this as a **named recommendation for a human**, in the
> prepared-recommendation form v1.0 established — it does not act on it and does not rule on it.

D7-02 therefore does two distinct things. It constrains the reader **layer** — that constraint is
untouched and still holds; nothing in `src/` was modified by the anchor-durability work, and the
layer still creates no refs. And it **reserves the durability decision for a human**, explicitly
declining to make it.

## What happened on 2026-09-07

The developer authorised making the two floating anchors durable, as a clause volunteered alongside
their CERT-03 ruling and recorded verbatim in
`.planning/phases/13-governance-coverage/13-09-SUMMARY.md`. The two annotated tags
`evidence/ruby-rb6g18-final-closure` and `evidence/cpp3-roadmap-closeout` were created under that
authorisation, and `schemas/stream_manifest.json` was migrated to `kind: "TAG"` for both streams.

That made seven tests fail — tests that pinned the pre-authorisation world, one of them
(`test_the_layer_created_no_ref_naming_any_pinned_stream_commit`) implementing D7-02 as an absolute
invariant with no channel for the human decision D7-02 itself reserved. Its own assertion message
anticipates this ambiguity: *"either the anchor situation genuinely changed or this layer created
one."*

The question was put back to the developer, at 2026-09-07T21:35Z, as a choice between affirming the
authorisation, reverting the tags, or holding with the suite red. They selected:

> Affirm: your 2026-09-07 call is the human decision D7-02 reserved — Keep the tags. Update the 7
> tests to pin the NEW reality: exactly these two authorized evidence tags exist, the layer still
> creates none, and any other ref or a missing tag turns the suite red. That is a stronger invariant
> than today's, not a weakened one. Recorded as a new dated ruling that supersedes D7-02
> prospectively without re-opening it.

**This was a selection among agent-authored options, not the developer's own free-text words**, and
is recorded as such. The option text above is quoted exactly as presented and exactly as chosen; no
agent inferred the choice, and no part of it was completed or reconstructed. This is the same form
as the 2026-09-07 scope selection recorded in plan `13-07`'s objective, and it carries the same
weight and the same limits: it settles what was put, and nothing else.

## Agent error disclosed

When this session scoped the anchor-durability work, it checked `CLAUDE.md` § Scope's list of
unauthorised operations and reported that local ref creation was not among them. **It did not check
whether a prior closed judgement governed ref creation, and it did not surface D7-02 to the
developer before the authorisation was given.** The developer's original authorisation was therefore
made without that information in front of them. The error is the session's, it is recorded here
rather than only in the transcript, and the decision above was taken with D7-02 quoted in full.

## What is superseded, and what is not

| | Status after 2026-09-07 |
|---|---|
| D7-02's constraint on the **layer** — it creates no refs | **Unchanged and still enforced.** Nothing in `src/` changed |
| D7-02's statement that **Phase 7** does not act on the recommendation | **Unchanged.** Phase 7 did not act on it |
| D7-02's reservation of the durability decision **for a human** | **Exercised.** A human decided, on 2026-09-07 |
| The measured facts D7-02 recorded (no ref contains either commit) | **Superseded prospectively by an authorised change**, disclosed in `14-ANCHOR-DURABILITY-RECORD.md`. The facts were true when measured |

D7-02 is not deleted, edited, or marked obsolete. A reader encountering it should read it together
with this record.

## Consequence

Seven tests across three files pin the pre-authorisation measured world and are now stale:

- `tests/test_stream_portfolio_reader.py` — `test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref`,
  `test_the_anchor_asymmetry_is_reported_not_flattened`,
  `test_the_layer_created_no_ref_naming_any_pinned_stream_commit`
- `tests/test_portfolio_certification_gate.py` — `test_the_gate_refuses_the_real_portfolio_as_measured`,
  `test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable`,
  `test_the_measured_anchor_durability_of_the_three_streams_is_pinned`
- `tests/test_stream_anchor_reachability_guard.py` — `test_the_aa4_stream_passes_for_a_different_measured_reason_than_ruby_and_cpp3`

They are to be updated to assert the **new** reality, and the replacement must be **stronger, not
weaker**: exactly the two authorised evidence tags exist, the layer still creates none, and any
other ref naming a pinned stream commit — or either tag going missing — turns the suite red. An
update that merely deletes an assertion, or relaxes one to accommodate whatever it finds, is not
what was chosen and must not be written.

**What no gate enforces:** that the two tags were created under a genuine developer authorisation
rather than by an agent acting on its own initiative. No test can distinguish those two histories
from the repository state alone. The enforcing controls are this record, the verbatim authorisation
in `13-09-SUMMARY.md`, and the commit history — all of them written records, none of them
executable. This is stated plainly rather than implied to be covered.
