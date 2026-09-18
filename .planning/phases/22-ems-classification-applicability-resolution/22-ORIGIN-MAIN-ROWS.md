# Phase 22 -- the origin/main rows considered, and why none was drawn on (D22-05)

**What this document is.** D22-05's record: every `origin/main` row this phase considered for
repository classification and effective applicability, and why none of them was drawn on. A
decision to draw on no row is only auditable if the rows considered are written down; otherwise it
is indistinguishable from not having looked.

**Where the dispositions come from.** Every technical and final state below is read from Phase 20's
own committed table, `.planning/phases/20-read-only-reconciliation-of-origin-main/20-06-SUMMARY.md`,
from the rows whose clause column begins `classification-and-applicability /`. Those rows are
spread across two of that document's tables: the module rows (whose paths are under
`src/hayes_verify/`) and the tests-schemas-and-fixtures rows. The path column below is copied
exactly as Phase 20's path column spells it. The set of paths recorded here is asserted equal to
the family parsed from that table by
`tests/test_demo1a_applicability_resolution.py::test_the_origin_main_record_names_every_classification_and_applicability_row`.

**A row's disposition is its final state, never its technical state.** The two columns are
carried side by side so a reader can check that. `onboarding_applicability.py` is the worked
example: its technical state is adapt, and its final state is blocked-pending-authority. Reading
the technical column would silently convert a blocked row into an adoptable one.

**Whose decision this is.** Drawing on no row is the orchestrator's agent decision D22-05 in
`22-CONTEXT.md`. It is explicitly *not* an extension of the developer's D6 ruling, which was asked
about the contracts. If a later phase wants to draw on an `origin/main` row, that is a fresh
question for the developer, and this record does not settle it.

**What "drawn on" means in code.** No shipped `src/hayes_verify/demo1a_*.py` module names any of
the paths below or their module basenames, asserted by
`tests/test_demo1a_applicability_resolution.py::test_no_shipped_demo1a_module_draws_on_an_origin_main_row`.

## The rows

| Path | Technical | Final | Why it was not drawn on |
|---|---|---|---|
| `onboarding_classification.py` | adapt | adapt | Phase 20's deciding fact: its attribute vocabulary lives in module-level frozensets (`BOOLEAN_ATTRIBUTES`, `NON_BOOLEAN_ATTRIBUTES`, `HUMAN_CONFIRMATION_REQUIRED`), and DEMO-1A resolves that vocabulary from an EMS commit. This phase now does exactly that: the resolver reads EMS's own declared classification vocabulary at the confirmed pin (22-02) and refuses a document whose vocabulary it does not recognise, so a Hayes-side hardcoded vocabulary would substitute a second source for EMS's. Its Phase 21 disposition in `21-DECISION-RECORD.md`, verbatim: "No -- implements one of WS1-WS10's own onboarding-orchestration steps; the DEMO-1A contracts model three sealed artifacts (CONTRACT-01..03), not a multi-step onboarding workflow object." |
| `onboarding_applicability.py` | adapt | blocked-pending-authority | Its final state is blocked-pending-authority because, in Phase 20's own words, "origin's own gap matrix marks new-target effective applicability `GOVERNANCE_BLOCKED`". A blocked row is ineligible whatever its substance, and `21-DECISION-RECORD.md` lists it among the twelve ineligible paths (D21-15). That origin's own work stopped at the same point is recorded here as **corroboration** of the developer's D22-07 ruling, from a body of work DEMO-1A has never drawn on -- corroboration, never authority. It also carries a first-party import of `onboarding_classification`, so it could not be taken without the row above. |
| `tests/test_onboarding_classification.py` | adapt | adapt | It tests `onboarding_classification`, which is not drawn on (the first row above), and every one of those test files carries a first-party import, so reuse was mechanically unavailable (D20-11). Phase 20's deciding fact is that it states the tri-state discipline as cases -- unknown retained, a missing boolean not defaulting false, the string `'false'` refused where a boolean belongs; this phase states the unknown-and-absent half of that discipline against its own resolver in `test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable`, reading classification facts through EMS's declared vocabulary rather than through that module's frozensets. Its Phase 21 disposition, verbatim: "No -- tests one of the onboarding modules above, none of which the contracts draw on." |
| `tests/test_onboarding_applicability.py` | adapt | adapt | It tests `onboarding_applicability`, which is not drawn on (the second row above), and every one of those test files carries a first-party import, so reuse was mechanically unavailable (D20-11). Its fixtures are literal policy dicts, while this phase's D22-08 fixture is a throwaway git repository read at a commit through `demo1a_git_reader` -- a different input surface. The discipline it states (unknown never collapses to not-applicable) is stated against this phase's own resolver by `test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable`. Its Phase 21 disposition, verbatim: "No -- tests one of the onboarding modules above, none of which the contracts draw on." |
| `schemas/classification_snapshot.schema.json` | reference-only | reference-only | Its final state is reference-only, so it was never adoptable. Phase 20's deciding fact: `attributes` and `classification_completeness` are bare object types, so the tri-state rule is outside what it can reject and an empty attributes object validates. It has no row in `21-DECISION-RECORD.md`'s adapt table, because that table carries only final-state adapt rows. |
| `schemas/effective_applicability_snapshot.schema.json` | adapt | adapt | Its Phase 21 disposition in `21-DECISION-RECORD.md`, verbatim: "No -- models an EMS-authority applicability snapshot per control (with a `policy_sha256` and `authority` field); DEMO-1A's applicability resolution is Phase 22's, and D21-02 already decides `NOT_APPLICABLE` cites an EMS applicability rule source directly rather than nesting a snapshot object like this one." Separately, its payload enum field is named with the exact discovery token override 7 bans from every `src/hayes_verify/demo1a_*.py`, so adopting its vocabulary would have tripped the Phase 15 component-discovery collision. |

## Correction, measured 2026-09-18

`22-CONTEXT.md` D22-05 cites `schemas/effective_applicability_snapshot.schema.json` as having been
judged reference-only in Phase 20. Measured from Phase 20's own committed table in
`20-06-SUMMARY.md`, that row's technical and final states are **adapt** and **adapt**. The
reference-only row in this family is `schemas/classification_snapshot.schema.json`. The decision
D22-05 reaches is unaffected and is not re-opened: it rests on the two grounds recorded in the
table above, which hold independently. This paragraph exists because override 13 requires a figure
that disagrees with a pre-registered one to be written down as measured. `22-CONTEXT.md` itself
already carries the orchestrator's own appended correction to the same effect.
