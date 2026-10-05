# Phase 35: Acquisition for the Four Classes - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-10-05
**Phase:** 35-acquisition-for-the-four-classes
**Areas discussed:** CTRL-052 disclosure, Supplied-artifact shape, Orchestrator result model, Observations & output

All questions were asked by the orchestrator's own AskUserQuestion in the main session. "(Recommended)"
marks the orchestrator's recommendation, not the developer's. Selections are recorded verbatim.

---

## CTRL-052 disclosure

**Q: ACQ-02 and SC1 say the organizational seam 'discloses the catalog/scope evidence-authority disagreement'. At pin 62a8955d the two sources agree. How should Phase 35 meet that?**

| Option | Description | Selected |
|--------|-------------|----------|
| Disclose measured state (Recommended) | Seam output always carries catalog value, scope-registry value, AGREE/DISAGREE, plus the premise-not-reproduced code; today AGREE; class never remapped | ✓ |
| Copy row disclosure | Pass the design-record row's existing disclosure code through unchanged | |
| Stop: amend wording | Treat the requirement wording as wrong; developer decision to amend before planning | |

**Q: Where does the seam get the catalog and scope-registry values it discloses?**

| Option | Description | Selected |
|--------|-------------|----------|
| Frozen design record (Recommended) | Read `ems_facts` from PER_CONTROL_DESIGN_RECORD.json, passed in as data; seam stays pure | ✓ |
| Git read at pin | Read ../ems at CONFIRMED_EMS_PIN via demo1a_git_reader at ingest | |

**Q: How is the DISAGREE branch proven to fire, given no real disagreement exists?**

| Option | Description | Selected |
|--------|-------------|----------|
| Pure-function unit test (Recommended) | Disclosure function takes the two values as arguments; named test calls it with differing strings | ✓ |
| AGREE only | Test only the real AGREE state; record DISAGREE as untested | |

**Q: Does the computed disclosure apply only to CTRL-052, or to all four new-class seams?**

| Option | Description | Selected |
|--------|-------------|----------|
| All four seams | Every seam carries the same disclosure; reaches past ACQ-02's wording | ✓ |
| CTRL-052 only | Exactly what ACQ-02 names | |
| You decide | Planner's discretion | |

**User's choice:** "Disclose measured state (Recommended)", "Frozen design record (Recommended)", "Pure-function unit test (Recommended)", "All four seams"

---

## Supplied-artifact shape

**Q: What does a supplied-artifact seam accept as content?**

| Option | Description | Selected |
|--------|-------------|----------|
| Opaque bytes + digest (Recommended) | Never parse content; recompute sha256 and compare | ✓ |
| Minimal per-class schema | Hayes-defined content schema per class; invents a shape with no exemplar | |

**Q: What provenance must accompany each supplied artifact? A missing field is refused (SC1).**

| Option | Description | Selected |
|--------|-------------|----------|
| Six-field + issuer block (Recommended) | Frozen six-field record plus closed provenance: issuer (OWNER / EMS / FIXTURE_SYNTHETIC), supplied_by, original_locator | ✓ |
| Six-field record only | No record of who issued the artifact | |

**Q: How do 030/052/062/075 fixtures avoid fabricating an owner- or EMS-issued record?**

| Option | Description | Selected |
|--------|-------------|----------|
| Inert placeholders (Recommended) | Explicit synthetic placeholder bytes, issuer FIXTURE_SYNTHETIC, all four classes alike | ✓ |
| Plausible docs, EMS inert | Realistic samples for 030/052/062; only 075 inert | |

**Q: What does the SC2 sweep ('no fabricated EMS-issued record in any fixture') assert?**

| Option | Description | Selected |
|--------|-------------|----------|
| Issuer + marker sweep (Recommended) | No issuer EMS, every 075 fixture marked synthetic, no EMS-record-like keys; planted negative control | ✓ |
| Issuer field only | Only issuer != EMS plus negative control | |

**User's choice:** all four "(Recommended)" options

---

## Orchestrator result model

**Q: What is the granularity of the six-class orchestrator's result?**

| Option | Description | Selected |
|--------|-------------|----------|
| Per-class status map (Recommended) | Each class its own status; only run-structural failures refuse the run | ✓ |
| Per-slot status | Status per design-record slot | |
| Whole-run first-match | Copy demo1a's chain | |

**Q: Do these definitions of the three non-acquired states hold?**

| Option | Description | Selected |
|--------|-------------|----------|
| As proposed (Recommended) | SOURCE_UNAVAILABLE = seam raised/no answer; ACQUISITION_INCOMPLETE = fewer than minimum_count or unreadable declared items; EVIDENCE_MISSING = clean answer, zero artifacts | ✓ |
| Incomplete = any gap | Fold zero-answer into INCOMPLETE; MISSING only when no seam supplied | |

**Q: When a seam returns evidence stamped with the wrong class, what is refused?**

| Option | Description | Selected |
|--------|-------------|----------|
| That class (Recommended) | Class status becomes wrong-class refusal; other classes unaffected | ✓ |
| The whole run | demo1a's posture | |
| Just the record | Drop the record, keep the class, disclose the drop | |

**Q: How does the demo2 orchestrator cover the repository and platform classes?**

| Option | Description | Selected |
|--------|-------------|----------|
| Reuse providers as seams (Recommended) | Inject existing demo1a providers unchanged; demo2 owns its chain; no orchestrator import | ✓ |
| Call demo1a orchestrator | Inject acquire_repository_evidence as one seam and map its result | |

**User's choice:** all four "(Recommended)" options

---

## Observations & output

**Q: Does Phase 35 define the observations channel that Phase 36 collectors read?**

| Option | Description | Selected |
|--------|-------------|----------|
| Define it now (Recommended) | Observations beside six-field records, digest-bound; opaque references for the four new classes | ✓ |
| Records only; defer | Phase 36 designs the channel | |

**Q: How is the orchestrator's output contract fixed?**

| Option | Description | Selected |
|--------|-------------|----------|
| Closed JSON schema (Recommended) | Sibling schema under docs/demo3/, closed enums, negative controls; caps cite FIELD_LENGTH_MEASUREMENT.json | ✓ |
| Typed Python only | NamedTuple/Final, no JSON schema until Phase 37 | |

**Q: The carried debt CR34-05 says 'Phase 35 adds a sweep over every demo3_* module' for network-capable imports. How far does it go?**

| Option | Description | Selected |
|--------|-------------|----------|
| All demo2_* + demo3_* (Recommended) | Transitive closure sweep with planted negative control; closes SC4 and CR34-05 | ✓ |
| demo2 layer only | Leave CR34-05 open | |

**Q: What is the run mode for Phase 35, which has no blocking gate?**

| Option | Description | Selected |
|--------|-------------|----------|
| Unattended to close (Recommended) | Per 2026-09-17 standing ruling; developer-decision stops still stop | ✓ |
| Stop after planning | Pause for plan review | |

**User's choice:** all four "(Recommended)" options

---

## Closing

**Q: We've covered CTRL-052 disclosure, supplied-artifact shape, the orchestrator result model, and observations & output. Are any gray areas still unclear?** — "I'm ready for context"

## Claude's Discretion

Module, schema, test and fixture names; constant spellings; the full issuer enum (must include
OWNER, EMS, FIXTURE_SYNTHETIC); the EMS-record-like key list; check order within a class chain; whether
the four seams share one implementation.

## Deferred Ideas

None.
