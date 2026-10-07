# Phase 36 — Planning-time rulings

Asked by the plan-phase orchestrator at its own AskUserQuestion in the main session on 2026-10-07,
after research (`36-RESEARCH.md` § Open Questions 1 and 2) surfaced two developer decisions. Selections
are recorded verbatim. The question text is the orchestrator's; nothing beyond the selected option is
inferred. These are planning rulings, not the D36-01 criteria ruling, which is still unperformed.

## R36-P1 — Where observed content comes from (reading of D36-16)

**Question:** Phase 35 observations hold only digests (`content_sha256`, kind `OPAQUE_DIGEST_REFERENCE`),
so no observed value exists for the 16 criterion controls. D36-16 says collectors read Phase 35 output
only. How should observed content reach the collectors?

**Options as offered, in order:**
1. "Injected, digest-verified (Recommended)": Collectors take an injected `observed_content` map (record
   id → slot id + bytes). The collector checks sha256(bytes) against the Phase 35 observation digest, and
   that check doubles as the tampered detector. The Phase 35 schema is unchanged. This is recorded as a
   planning ruling that reads D36-16 this way.
2. "Literal D36-16": Collectors read Phase 35 output and nothing else. No FIELD_* criterion can then be
   evaluated, so all 16 stay UNSUPPORTED whatever the checkpoint rules, and fixture-evaluable stays 0.
3. "Extend Phase 35 schema": Add a typed value channel to ACQUISITION_OUTPUT.schema.json and demo2. This
   edits Phase 35's certified contract and moves fact extraction back into acquisition.

**Selected (verbatim):** "Injected, digest-verified (Recommended)"

**Scope of this ruling:** collectors may take an injected `observed_content` input in addition to the
Phase 35 output, and must verify each injected byte string's sha256 against the Phase 35 observation
digest before use. `docs/demo3/ACQUISITION_OUTPUT.schema.json` and the demo2 modules are not edited. The
remainder of D36-16 stands: no re-acquisition, no raw fixture reads, and no parsing of the opaque
supplied-artifact bytes of 030, 052, 062 and 075.

## R36-P2 — Module split and pinned assertion edits (forced assertion change, D36-17 stop)

**Question:** New src/hayes_verify/demo3_* modules force edits to existing pinned assertions in
tests/test_demo1a_profile_boundaries.py. Which module split, and do you authorize the matching assertion
edits?

**Options as offered, in order:**
1. "3 modules: 47→50, 9→10 (Recommended)": Comparison engine, collectors and evaluators as separate
   modules. SEC-23-01 `len(outside) == 47` becomes 50, with 3 names added to `new_since_phase_23`.
   `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` gains only the evaluators module (9→10), together with its earning
   test. The comparison and collector modules stay outcome-free.
2. "1 module: 47→48, 9→10": Collectors, engine and evaluators go in one demo3 module. The assertion bumps
   are smaller, but one large module carries the outcome exemption for everything in it.
3. "Not authorized now": No pinned assertion edits. Planning stops until you rule on them.

**Selected (verbatim):** "3 modules: 47→50, 9→10 (Recommended)"

**Scope of this ruling:** only the changes it names. Exactly three new `src/hayes_verify/demo3_*`
modules (a comparison engine, collectors, and evaluators; file names fixed by the plan).
`len(outside) == 47` becomes `== 50` and the three names join `new_since_phase_23`, so the derived `== 35`
is unchanged. `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` gains the evaluators module only (9 → 10), with an
earning test. It does not authorise a fourth `src/hayes_verify` module, a routing exemption for the
comparison or collector module, or any other assertion edit. Each of those is a new stop.
