# Phase 37 — Planning-time rulings

Asked by the plan-phase orchestrator at its own AskUserQuestion in the main session on 2026-10-09,
after research (`37-RESEARCH.md` § Open Questions and Developer Stops, items 1 to 4) surfaced four
developer decisions. Selections are recorded verbatim. The question text is the orchestrator's; nothing
beyond the selected option is inferred. Every selection was the option marked "(Recommended)". These are
planning rulings. They are not the DESIGN-03 rulings or the D36-01 criteria rulings, and they re-rule
neither.

## R37-P1 — Two new src modules and the pinned assertion edit (forced assertion change, D37-17 stop)

**Question:** A src entry (D37-02) plus a launcher outside the demo3_* closure (the only additive route
for D37-12) are two new non-demo1a_ src modules. Each forces an edit to the existing assertion
`assert len(outside) == 50` and the `new_since_phase_23` set in
tests/test_demo1a_profile_boundaries.py:1097-1120. Pre-register both, 50 -> 52, each bump in the same
commit as its module?

**Options as offered, in order:**
1. "Pre-register 2, 50 -> 52 (Recommended)": Entry module and launcher module. Same form as the R35-P1
   and R36-P2 selections. No sweep is loosened; the count and the named set grow by exactly the two
   modules.
2. "Entry only, 50 -> 51": No launcher. The -m command then cannot supply real EMS applicability without
   breaking the D35-15 subprocess sweep, so D37-12 would need re-deciding before planning.
3. "No assertion edit": No new src module is possible. The entry would have to live under tests/, which
   contradicts D37-02. Planning stops here for a re-discussion.

**Selected (verbatim):** "Pre-register 2, 50 -> 52 (Recommended)"

**Scope of this ruling:** only the changes it names. Exactly two new `src/hayes_verify` modules: one
`demo3_*` entry module and one launcher module outside the `demo3_*` closure (file names fixed by the
plan). `len(outside) == 50` becomes `== 52` and the two names join `new_since_phase_23`, so the derived
`== 35` is unchanged. Each bump lands in the same commit as its module. It does not authorise a third
`src/hayes_verify` module, any addition to `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS`, or any other assertion
edit. Each of those is a new stop.

## R37-P2 — What the D37-07 opening plan does

**Question:** D37-07 says an opening plan closes CR36-W1..W4 RED-first. They are already closed by plan
36-19 (commits 1b279feabe, 05b4132c1d, 2911ef2171, c1bd7f87d1; I confirmed the four commits exist and
docs/demo3 and src are clean against HEAD). What should the opening plan do?

**Options as offered, in order:**
1. "Read-only confirmation (Recommended)": The opening plan runs the four named 36-19 tests, records
   their pass lines and the unchanged record digests, and edits nothing. D37-07 is recorded as met by
   36-19.
2. "Drop the opening plan": Cite 36-19 in the plans' context and do no confirmation step. D37-07 is
   recorded as already met before this phase.
3. "Stop and re-discuss": Planning pauses so D37-07 can be rewritten in CONTEXT before any plan is
   drafted.

**Selected (verbatim):** "Read-only confirmation (Recommended)"

**Scope of this ruling:** the opening plan confirms and records; it fixes nothing and edits no source,
test, schema or record. `37-CONTEXT.md` D37-07 is not rewritten; this ruling states how it is met.

## R37-P3 — Reading of D37-05's evidence references under real authority

**Question:** D37-05: the package holds 'the ids and digests of the evidence records it cites'. Under
real EMS authority all 21 results are refused at applicability and cite nothing, so read literally every
citation list in the package is empty. Which reading should the package schema take?

**Options as offered, in order:**
1. "Empty citation lists (Recommended)": The package records exactly what each result cites: nothing,
   for all 21. Cited ids and digests appear only in the seam artifact. A named test pins that the 21
   lists are empty under real authority.
2. "Also carry acquired record ids": Beside the empty citations, each control carries the ids and
   digests of the evidence records acquired for it. More binding, but it is a second field D37-05 did
   not name, and it needs field caps and tests.

**Selected (verbatim):** "Empty citation lists (Recommended)"

**Scope of this ruling:** the package carries per-control citation lists as the results give them, and
no separate acquired-records field. A named test pins the 21 empty lists under real authority.

## R37-P4 — How the new on-disk clean fixture is authored for controls 013 and 042

**Question:** Under the ruled criteria record, the existing Phase 36 clean content gives 9 PASS, 5
HUMAN_REVIEW_REQUIRED, 2 FAIL (013, 042), 5 UNSUPPORTED, not the 10/6/0/5 CONTEXT expects.
fixture_evaluable is 16 and there are 0 per-control differences from the post-criteria pre-registration
either way (researcher's measurement; I will re-measure before execution). How should the new on-disk
clean fixture be authored?

**Options as offered, in order:**
1. "Match ruled values, disclose (Recommended)": 013 and 042 content is written to the ruled values (tag
   include refs/tags/*, pattern checkov), giving 10/6/0/5. A fourth pinned limitation code states the
   clean fixture was authored to the ruled values. FAIL is shown by the separate mismatch fixture, as
   D37-04 says.
2. "Keep Phase 36 content as is": The compared run reads 9/5/2/5. Nothing is shaped to the ruling, and
   the counts still agree with the pre-registration, but the 'clean' fixture fails two controls and
   CONTEXT's expected split is superseded.
3. "Stop and re-discuss": Planning pauses so D37-04 and the expected figures can be revisited in
   CONTEXT.

**Selected (verbatim):** "Match ruled values, disclose (Recommended)"

**Scope of this ruling:** the new clean fixture's content for controls 013 and 042 is written to the
ruled criteria values, and the D37-16 limitation list gains a fourth pinned code saying so. The figures
in the question are the researcher's measurement and are not established by this ruling; the
orchestrator re-measures them before execution. No existing Phase 36 fixture, helper or record is
edited.

## Not asked

`37-RESEARCH.md` § Open Questions items 5 and 6 were not put to the developer. Item 5 (byte goldens
depend on a checkout that does not convert line endings; `.gitattributes` is pinned) is left to the
plans as a disclosed limitation or an `accept` row. Item 6 (the 3600 s re-sharding threshold) stays open
with the developer, as `37-CONTEXT.md` § Deferred already records.
