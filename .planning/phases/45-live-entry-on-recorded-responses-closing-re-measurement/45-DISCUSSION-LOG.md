# Phase 45: Live Entry on Recorded Responses & Closing Re-measurement - Discussion Log

> **Audit trail only.** Do not use this log as input to planning, research, or execution agents.
> The decisions are captured in CONTEXT.md; this log preserves the alternatives considered.

**Date:** 2026-10-31
**Phase:** 45-live-entry-on-recorded-responses-closing-re-measurement
**Areas discussed:** Retained set (when and what); Evidence coverage and target; Module placement,
names and mode; SHARD-05 record and tool

**Relay path.**
- The developer typed `/gsd-discuss-phase 45` in the main session.
- Every question was asked through the orchestrator's own `AskUserQuestion` in the main session, one
  question per call.
- Before the area selection, the orchestrator ran one read-only codebase scout (an Explore subagent).
  It mapped the transport, the fixture run, the run service gates, the v6.0 research, the rulings and
  the SHARD-05 tooling. Its findings informed the option text only. No subagent asked or answered any
  question.
- Before the area selection, the orchestrator also listed what it was carrying forward: Q9, CLAUDE.md §
  Scope, R44-05, the 42/43 manifest-field rule, D44-10 and the existing recorder/replay machinery. None
  of these was asked again.

**How to read the selections.**
- An option marked "(Recommended)" was the orchestrator's recommendation, and selecting it is the
  developer's ruling.
- The option descriptions below are abridged from the text offered.
- There were no free-text notes. Every selection was the recommended option.

**Process note.** The workflow's incremental `45-DISCUSS-CHECKPOINT.json` was not written. The
discussion ran in one sitting and the porcelain baseline is kept by hand, so there was nothing to
resume from.

---

## Area selection

**Question:** Which areas do you want to discuss for Phase 45 (Live Entry on Recorded Responses &
Closing Re-measurement)? (multi-select)

| Option | Selected |
|--------|----------|
| Retained set: when & what | ✓ |
| Evidence coverage & target | ✓ |
| Module placement, names, mode | ✓ |
| SHARD-05 record & tool | ✓ |

---

## Retained set

### D45-01 Timing (header "Timing")
**Question:** The run manifest is write-once and published at acceptance, before CONSUMED and before
`_acquire_document`. Earlier phases said the retained-set digest goes in the manifest, and R44-05 said
the fetch goes in `_acquire_document`; those two cannot both hold. When does stage 1 run, and where is
its digest bound?

| Option | Description | Selected |
|--------|-------------|----------|
| Supplied, bound at accept (Recommended) | Stage 1 is its own step that writes a retained set before any run. The run binds the set's digest in the manifest at acceptance, and both seams run stage 2 over it. Supersedes R44-05's fetch half. | ✓ |
| Fetch after consumption | Stage 1 inside `_acquire_document` behind the counter; the digest goes in a new post-acquisition record, not the manifest. | |
| Fetch before acceptance | `run()` performs stage 1 before `submit_request`, so a read happens before consumption. | |

**Selection (verbatim):** "Supplied, bound at accept (Recommended)"

### D45-02 Digest equality (header "Digest")
**Question:** `body_sha256` hashes the raw body (base64 for blobs); demo3's `content_sha256` hashes the
decoded text. Which digests must the named test prove equal, and what happens to a blob that is not
valid UTF-8 text?

| Option | Description | Selected |
|--------|-------------|----------|
| Both, chained (Recommended) | `body_sha256` is verified against the stored body; the decoded content must hash to the record's `content_sha256`. A blob that is not UTF-8 is refused with its own code. | ✓ |
| Decoded content only | Only the decoded text is compared. | |
| Raw body only | The record cites `body_sha256` directly. | |

**Selection (verbatim):** "Both, chained (Recommended)"

### D45-03 Inner/outer (header "Inner/outer")
**Question:** How is "the inner fixture-run document is never emitted without that outer record"
enforced?

| Option | Description | Selected |
|--------|-------------|----------|
| Seal check + static gate (Recommended) | `_seal` refuses a package whose retained binding differs from the manifest's, and an AST gate makes stage 2 the only caller. A planted document without the outer record is refused. | ✓ |
| Static gate only | Ordering by construction, enforced by an AST gate. | |
| Runtime check only | The seal-time comparison only. | |

**Selection (verbatim):** "Seal check + static gate (Recommended)"

### D45-04 Manifest field (header "Field")
**Question:** How should a run with no retained set carry the field? The field takes `MANIFEST_FIELDS`
from 12 to 13 and goes into the schema and `DRIFT_BINDINGS`.

| Option | Description | Selected |
|--------|-------------|----------|
| Always present, null if none (Recommended) | One required key: a digest for a retained-replay run, null for a fixture-only run. The planner names every Phase 42-44 test this touches, and any other edit is a new stop. | ✓ |
| Present only when used | An optional key, omitted for fixture-only runs. | |
| Separate run kind | A kind/mode field plus the digest. | |

**Selection (verbatim):** "Always present, null if none (Recommended)"

**Continue check:** "Next area".

---

## Evidence coverage and target

### D45-05 Coverage (header "Coverage")
**Question:** With the allowlist unchanged, only REPOSITORY_BLOB_AT_PINNED_SHA slots (5 of 21 controls)
can be served from retained responses. In stage 2, what fills each slot?

| Option | Description | Selected |
|--------|-------------|----------|
| Mixed, origin per record (Recommended) | Blob slots are `fixture:`-aliased and bound one-to-one to retained responses; other slots keep supplied or fixture content. The outer record gives each record's true origin. The demo3 chain is unchanged and no List B path is built. | ✓ |
| Retained slots only | Every other slot is left absent, and the absence is disclosed. | |
| Retained only, else refuse | Refused for the full profile; the proof uses a reduced profile. | |

**Selection (verbatim):** "Mixed, origin per record (Recommended)"

### D45-06 Corpus (header "Corpus")
**Question:** The transport is hard-bound to RiskMVP. The existing recorded corpus has 5 URLs at
`42aa...`, and the demo3 fixture targets `owner/repo`. Which recorded responses does the proof use?

| Option | Description | Selected |
|--------|-------------|----------|
| Existing corpus, RiskMVP (Recommended) | The real corpus, used as it is. The README and ci.yml blob slots are bound to it, and the other slots stay supplied/fixture and say so. A new check requires the request target to equal the retained-set target. No recordings are fabricated. | ✓ |
| Extend with synthetic recordings | Hand-authored recordings, each labelled synthetic. | |
| Both corpora | The real corpus as primary, plus a labelled-synthetic corpus in separate tests. | |

**Selection (verbatim):** "Existing corpus, RiskMVP (Recommended)"

### D45-07 Origin map (header "Origin map")
**Question:** Where does the per-record origin list live (LIVE-03)?

| Option | Description | Selected |
|--------|-------------|----------|
| Inside the retained set (Recommended) | An index file inside the retained set, covered by `retained_set_sha256`. No second manifest field. | ✓ |
| Second manifest field | Add `evidence_origin` (13 -> 14 fields). | |
| In the sealed package | The terminal package only, bound by the seal check. | |

**Selection (verbatim):** "Inside the retained set (Recommended)"

**Continue check:** "Next area".

---

## Module placement, names and mode

### D45-08 Placement (header "Placement")
**Question:** Stage 1 can be put together from existing byte-pinned src. A `run_service_*` module that
imports the transport fails the network sweep, and the `demo1b_`/`demo2_`/`demo3_`/`aa4_` prefixes fail
the byte pins. Where do stage 1 and stage 2 live?

| Option | Description | Selected |
|--------|-------------|----------|
| No new transport importer (Recommended) | Stage 1 is driven only from tests (`RecordedOpener` under the netblock). New src is stage 2 only, as network-free `run_service_*` code, and no sweep is edited. | ✓ |
| New neutral stage-1 module | A fresh-prefix module that imports the transport, plus ARCHITECTURE's five gates. | |
| run_service_* + exemption | A ruled exemption in the network sweep. | |

**Selection (verbatim):** "No new transport importer (Recommended)"

### D45-09 Names and counts (header "Names")
**Question:** How many new modules, with which names? The names must avoid the discovery tokens.

| Option | Description | Selected |
|--------|-------------|----------|
| One: run_service_retained (Recommended) | Permitted bumps: tripwire 59 -> 60 in the module's own commit, `ENTRY_FIRST_PARTY` 7 -> 8, `MEASURED_CLOSURE` 17 -> 18, plus `MANIFEST_FIELDS` 12 -> 13. Any other count change is a new stop. | ✓ |
| Two modules | `run_service_retained` and `run_service_materialise`, with bumps of 59 -> 61, 7 -> 9 and 17 -> 19. | |
| Planner names, I approve later | Names come back as a ruling before the plan is committed. | |

**Selection (verbatim):** "One: run_service_retained (Recommended)"

### D45-10 Mode (header "Mode")
**Question:** How is a retained-replay run selected, and how is "no mode starts a live read" proven?
Research disagreement D7 was put to the developer here.

| Option | Description | Selected |
|--------|-------------|----------|
| One flag, no mode (Recommended) | One optional `--retained-set DIR` flag (seven flags -> eight) and no mode field. A test pins the closed flag set and request schema, and that no src module outside the demo1b set imports the transport. | ✓ |
| Mode enum (ARCHITECTURE) | `{FIXTURE, RETAINED_REPLAY}`, with LIVE rejected by the schema. | |
| Reserved live value (FEATURES) | `live` is always answered BLOCKED `LIVE_MODE_NOT_AUTHORIZED`. | |

**Selection (verbatim):** "One flag, no mode (Recommended)"

**Continue check:** "Next area".

---

## SHARD-05 record and tool

### D45-11 Record (header "Record")
**Question:** `measure-record` hard-codes phase "40" and refuses any failed set other than the 13
expected ids, and the Phase 40 judge pins its own path. How is the closing record written and judged?

| Option | Description | Selected |
|--------|-------------|----------|
| Add --phase, new record + judge (Recommended) | One additive tool edit, `--phase` with a default of "40", with the Phase 40 record proven to rebuild byte for byte. The new record is `SUITE-MEASURE-PHASE-45.json`, naming the frozen commit. A new judge test is committed after the measurement. | ✓ |
| Separate writer | The tool stays untouched; a new writer script plus a judge. | |
| Written record only | A markdown record with no JSON and no judge. | |

**Selection (verbatim):** "Add --phase, new record + judge (Recommended)"

### D45-12 Outcomes (header "Outcomes")
**Question:** What happens in Phase 45 if a shard reaches 3600 s or more, or an unexpected failure
appears?

| Option | Description | Selected |
|--------|-------------|----------|
| Report ceiling; stop on failure (Recommended) | No re-sharding: a ceiling hit is recorded as measured and flagged for the gate. Any failed id outside the 13, or any error, stops for a developer ruling before a record is written. | ✓ |
| Follow D40-14 re-sharding | One reassignment and a second pass. | |
| Stop on either | Both stop before any record is written. | |

**Selection (verbatim):** "Report ceiling; stop on failure (Recommended)"

---

## Close

**Question:** We've discussed all four areas. Are any gray areas still unclear?
**Selection (verbatim):** "I'm ready for context"

**Correction.** The description of that option said it would write "D45-01..D45-13". That was the
orchestrator's miscount. Twelve decisions were asked and answered, D45-01..D45-12, and no thirteenth
exists.

## Claude's Discretion
- The retained-set layout and how its digest is computed, the new refusal codes' names, the slot
  mapping for the README and ci.yml blobs, the additive crash-matrix rows, and the plan waves.

## Deferred Ideas
- List B transport paths, which would change the allowlist (a future milestone).
- A labelled-synthetic full-coverage corpus.
- A reserved `live` value or a mode enum.
