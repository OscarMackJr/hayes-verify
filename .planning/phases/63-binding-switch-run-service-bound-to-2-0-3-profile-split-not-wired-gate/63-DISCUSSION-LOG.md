# Phase 63: Binding Switch -- Run Service Bound to 2.0.3, Profile Split & Not-Wired Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-11-23
**Phase:** 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
**Areas discussed:** Where each pin lives, v1 negative control, Golden drift at the swap, Carried review debt (plus a
follow-up on the not-wired gate scope)

**Provenance:** every question below was asked through the orchestrator's own `AskUserQuestion` in the main session
on 2026-11-23, with `multiSelect` false except the area selection. No subagent relayed any question or answer. The
four area questions went in one call; the gate-scope question and the closing question went in a second call. Free-text
notes: none.

**Area selection:** the developer was offered "Where each pin lives", "v1 negative control", "Golden drift at the swap"
and "Carried review debt" (multiSelect), and selected all four.

---

## Where each pin lives (D63-01)

**Question as asked:** Phase 63, pin split (Q4). Today the request/manifest carry a single ems_authority_pin. Both schemas fix it to 62a8955 / v1 path / 26197f68, run_service_chain.py:370 builds it, and two checks use it: _ems_pin_matches (the profile check) and _applicability_bound (the citation every record must carry). The schemas and run_service_chain.py are outside the v6.5 seam. How is the split made?

| Option | Description | Selected |
|--------|-------------|----------|
| Pin stays profile; 2.0.3 as constants (Recommended) | ems_authority_pin keeps 62a8955 and means the profile's ems_pin; the schemas, chain and request field are untouched. New 2.0.3 constants (1544dc1, v2 path, e8637ed0aa) go in run_service_request.py. _applicability_bound and _pinned_records_bound compare record citations to those constants, not to the manifest pin. Downside: the manifest does not record the 2.0.3 authority (the records sha pin covers it). | ✓ |
| Add a second pin field | Add an applicability_authority_pin to the request and manifest. Both schemas and run_service_chain.py are outside the seam, so the seam must be extended, and the manifest shape change cascades into goldens. | |
| Repoint the pin to 2.0.3 | ems_authority_pin becomes the 2.0.3 triple. The profile's 62a8955 is then checked against a constant only. This changes the schema consts (outside the seam) and the meaning of an existing field. | |

**User's choice (verbatim):** "Pin stays profile; 2.0.3 as constants (Recommended)"

---

## v1 negative control (D63-02)

**Question as asked:** Phase 63, v1 negative control (WBIND-01: 'a records file citing 62a8955 or blob 26197f68 is refused'). Run as a whole, a v1 file fails the sha pin before the citation is ever read. What should the committed negative control be?

| Option | Description | Selected |
|--------|-------------|----------|
| Both legs, existing stop code (Recommended) | Leg 1: the real v1 bytes (sha 149c4187) are refused by the sha pin. Leg 2: the staged 2.0.3 records with the citation swapped to the measured v1 triple, sha monkeypatched to match, are refused by the citation check. Both use the existing SVC_BOUND_FILES_NOT_PINNED / SVC_APPLICABILITY_NOT_BOUND codes, so the refusal-code lists don't move. Each leg is load-bearing (disarmed and restored in memory). | ✓ |
| New named stop code | Add a distinct code, e.g. SVC_APPLICABILITY_AUTHORITY_V1, for a v1-citing file. The refusal is clearer, but the code tuples and any test or golden that enumerates terminal codes would change. | |
| Citation leg only | Only the citation-swapped synthetic leg; the sha-pin refusal of the real v1 bytes is treated as already covered by existing sha-pin tests. | |

**User's choice (verbatim):** "Both legs, existing stop code (Recommended)"

---

## Golden drift at the swap (D63-03)

**Question as asked:** Phase 63, golden drift. Installing the 2.0.3 records makes all 21 controls APPLICABLE, so tests comparing against goldens (e.g. test_run_service_replay vs TERMINAL_RECORD_GOLDEN.json) may go red in 63. Goldens are accepted only at the Phase 64 per-file checkpoint (Q6), and D62-03 said every phase end stays green. How should 63 handle it?

| Option | Description | Selected |
|--------|-------------|----------|
| Measure first, then ask per test (Recommended) | Before planning, the researcher measures which tests the swap turns red, by applying the swap in an in-memory or scratch copy, never in the tree. Each red test is named in the plan and put to you per test (SC5): carry it red to the Phase 64 checkpoint, or something else. D62-03's 'green' is then read as 'green except the reds you ruled'. | ✓ |
| Carry reds to 64 by rule | Rule now: any golden-comparison test turned red by the swap is named in a Phase 63 plan and carried red to Phase 64, with no per-test question. D62-03's 'stays green' is amended for Phase 63. | |
| Pull those goldens into 63 | Any golden the swap breaks is regenerated in 63 and ruled at a blocking per-file checkpoint in 63 (Q6's mechanism, moved earlier), so 63 ends green. Phase 64 keeps the remaining outputs and the full suite. | |

**User's choice (verbatim):** "Measure first, then ask per test (Recommended)"

---

## Carried review debt (D63-04)

**Question as asked:** Phase 63, carried Phase 62 review debt: CR62R3-WR-01..03 (the builder's scope gate: match/case class patterns, global/attribute-assignment export, weak disjointness test; the builder itself uses none of these constructs) plus Info CR62-IN-01..07, CR62R2-IN-01..04 and CR62R3-IN-01. How should Phase 63 handle it?

| Option | Description | Selected |
|--------|-------------|----------|
| Fix WR in 63, carry Info (Recommended) | One plan in 63 applies the suggested node-type allowlist (refuse Match, Global/Nonlocal, attribute stores) and pins the nine writer-only names in the disjointness test. Only ems_v2_ files change. All Info findings carry to 64 or the milestone audit. | ✓ |
| Fix WR + all Info in 63 | Same plan, plus the 12 Info findings (untested refusal branches, docstrings, hygiene). A larger plan in a phase that already has the binding switch. | |
| Carry all to the audit | No debt work in 63. Everything is recorded as known tech debt at the v6.5 audit. Each review round so far has found a new escape class. | |

**User's choice (verbatim):** "Fix WR in 63, carry Info (Recommended)"

---

## Not-wired gate scope (D63-05, follow-up)

**Question as asked:** Phase 63, not-wired gate (WGATE-01). tests/test_ems_v2_decision_reader_purity.py must admit 'ems_v2_run_records.py and its tests' as the only names of ems_v2_decision_reader. How is that admitted set written?

| Option | Description | Selected |
|--------|-------------|----------|
| Exact path allowlist (Recommended) | A frozen set of exact paths: src/hayes_verify/ems_v2_run_records.py and the named builder test files that exist today. A new file naming the reader goes red until a plan adds it, with the load-bearing leg proving a planted extra module is refused. This matches the lesson that denylists and prefixes leak. | ✓ |
| Prefix rule | Admit src/hayes_verify/ems_v2_run_records.py plus any tests/test_ems_v2_run_records*.py. Adding builder tests is easier, but the set is wider. | |

**User's choice (verbatim):** "Exact path allowlist (Recommended)"

---

## Closing

**Question as asked:** Phase 63 decisions so far: the pin stays the profile's and the 2.0.3 triple goes in as constants; the v1 control has both legs and uses the existing codes; golden drift is measured first and then put to you per test; the WR debt is fixed in 63 and the Info debt carried. Anything else unclear, or write CONTEXT.md?

| Option | Description | Selected |
|--------|-------------|----------|
| I'm ready for context | Write 63-CONTEXT.md and 63-DISCUSSION-LOG.md and commit them, with explicit paths only. | ✓ |
| Explore more gray areas | Identify further gray areas before writing. | |

**User's choice (verbatim):** "I'm ready for context"

## Claude's Discretion

- The names of the new 2.0.3 constants, the location of the WSPLIT-01 record, and how the tests are split across
  files (see CONTEXT.md).

## Deferred Ideas

- A second manifest pin field for the 2.0.3 authority (rejected for v6.5 by D63-01).
- Info review debt goes to Phase 64 or the audit. Golden regeneration goes to Phase 64.
