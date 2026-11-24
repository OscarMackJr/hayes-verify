# Phase 63 -- code review rulings (63-REVIEW.md, CR63-)

Written and committed alone by the orchestrator. Each question was put to the developer on 2026-11-23 through the
orchestrator's own AskUserQuestion, in the main session. Questions and selections are copied verbatim. The
orchestrator reproduced CR63-WR-01 and WR-02 before asking: all six plants returned `[]` from every builder gate, and
the unmodified builder stayed clean. A ruling covers only the items its question named.

## RV1 -- CR63-WR-01 + CR63-WR-02

**Question as asked:** "CR63-WR-01 + WR-02 (reproduced by me): the new builder gate `_construct_problems` (D63-04, 'Fix WR in 63') still lets a writer-only capability reach shared state. Routes: a module-level list or dict (append, subscript store, setdefault), a mutable class attribute, passing `tmp.write_bytes` as an argument, or rebinding `self` so the `self.problems` exemption matches a class store. All 6 plants pass every builder gate. This is the 4th round of the same leak class (memory: denylists keep leaking). How should it be handled?"

**Options offered, in order:**

- `Gap-close in Ph 63 (Recommended)` -- "Plan a Phase 63 gap plan, test file only. Writer-only callables (write_bytes, replace, with_name, load_inputs, build_records_bytes) are refused unless they are the direct target of a call. The self exemption is dropped or pinned to the method's first parameter. Each of the 6 plants is a load-bearing case. Then re-review."
- `Carry to Phase 64` -- "Record WR-01/02 as carried debt and close Phase 63 with D63-04 only partly met. Phase 64 decides."
- `Accept as residual` -- "Accept the remaining leak class as a known limit of AST gating; no further fix rounds."

**Option selected (verbatim):** "Gap-close in Ph 63 (Recommended)"

**Free-text notes (verbatim):** none

## RV2 -- CR63-WR-03

**Question as asked:** "CR63-WR-03: the WSPLIT-01 test `test_each_pin_is_checked_in_its_own_place` (tests/test_run_service_entry_sources.py:408-454), named by the split record docs/ems_v2/ems_v2_pin_split_record.md, says the profile pin is checked only by `_ems_pin_matches`. In fact the stage-1 check `_ems_authority_path_ok` (run_service_request.py:184-186) also refuses the v2 path, and runs first. Nothing fails open; the stated property is false. How should it be handled?"

**Options offered, in order:**

- `Fix test + record wording (Recommended)` -- "In the gap plan, correct the test's claim and the record's wording to name both checks (stage 1 path, stage 2 pin), and assert both in the test. This changes the ruled record's wording, so this answer is the ruling for that change."
- `Carry to Phase 64` -- "Leave the test and record as they are; carry WR-03 as debt."
- `Accept as is` -- "Accept: the pin is checked twice and nothing fails open."

**Option selected (verbatim):** "Fix test + record wording (Recommended)"

**Free-text notes (verbatim):** none

## RV3 -- CR63-IN-01..04

**Question as asked:** "CR63-IN-01..04 (info): two stale 'the request's EMS triple' docstrings in run_service_entry.py (:26, :571); a pin test still named 'confirmed_triple' that now asserts 2.0.3, plus one duplicate test; `_citation_source_problems` misses from-import reads; two gate branches that can only fire together with another refusal. How should the info items be handled?"

**Options offered, in order:**

- `Carry to Phase 64 (Recommended)` -- "Record all four as carried info debt, as Phase 62's info items were. No Phase 63 edit."
- `Fix IN-01 docstrings too` -- "Add the two docstring corrections in run_service_entry.py (seam file, not byte-pinned) to the gap plan; carry IN-02..04."

**Option selected (verbatim):** "Carry to Phase 64 (Recommended)"

**Free-text notes (verbatim):** none
