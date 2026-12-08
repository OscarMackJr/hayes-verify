# Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-12-08
**Phase:** 77-markdown-report-citations-limitations-redaction-determinism
**Areas discussed:** Citation target, Limitations wording, Report layout, Carried debt

Every question was asked by the orchestrator's own AskUserQuestion. The developer selected all four offered areas.
The Limitations wording answers are the developer's wording ruling (D77-05..09); any later change goes back to the
developer.

---

## Citation target

| Option | Description | Selected |
|--------|-------------|----------|
| Store record (Recommended) | Store-relative path + JSON pointer into the run record the read model read; checker resolves against a supplied store root | ✓ |
| Results JSON | Cite into the canonical results JSON written beside the report | |
| Both | Print both citations; checker requires agreement | |

**User's choice:** Store record (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Named derivation (Recommended) | Derived values cite a named derivation; the checker re-runs the 76 read model over the cited store and compares | ✓ |
| Itemised | Print counts with the control ids they cover, each cited; checker recounts | |
| Uncited | Only store-field values carry citations | |

**User's choice:** Named derivation (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse + state (Recommended) | Mismatch refuses the render; passing records show 're-verified against the retained set'; without the set 'not re-verified: retained set not supplied' | ✓ |
| Refuse only | Mismatch refuses; nothing printed about verification | |
| Print, don't refuse | Render anyway and mark 'digest mismatch' | |

**User's choice:** Refuse + state (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Inline (Recommended) | demo0_report's `**value** (source: `citation`)` form, reused | ✓ |
| Footnotes | Footnote markers, citations per section end | |
| Appendix table | Short ids, one citation table at the end | |

**User's choice:** Inline (Recommended). Then: "Next area".

---

## Limitations wording

| Option | Description | Selected |
|--------|-------------|----------|
| Full (Recommended) | "This report is not promoted evidence. Its run package stays outside this repository, and nothing it states has been entered as evidence of record." | ✓ |
| Short | "Not promoted: this report and its run package are not evidence of record." | |
| Field form | "Promoted: no" | |

**User's choice:** Full (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Plain (Recommended) | "The run's event chain is tamper-evident, not tamper-proof: it carries no key, so anyone who controls the run files can recompute every digest." | ✓ |
| Code-source | Quote run_service_terminal.py: "the chain carries no key, so a writer who controls the files can recompute every digest." | |
| Short | "The event chain is keyless: it shows tampering by a reader, not by someone who controls the files." | |

**User's choice:** Plain (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| All four (Recommended) | "Of N controls, a rest only on synthetic fixture evidence, b on evidence fetched from the target, c on mixed evidence, and d are supplied placeholders." All four origins always stated, zeros included | ✓ |
| Synthetic only | "a of N controls rest only on synthetic fixture evidence; d are supplied placeholders." | |
| Non-zero only | As 'All four', zero-count origins left out | |

**User's choice:** All four (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Yes, verbatim (Recommended) | A 'From the run record' subsection quotes fixture_statement and known_limitations verbatim, each cited | ✓ |
| No | Only the four required statements | |
| Elsewhere | Quote them in the run header | |

**User's choice:** Yes, verbatim (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Phrase + reason (Recommended) | "Artifact presence is not operating effectiveness: a PASS here means the cited artifact matched its criterion, not that the control operates." | ✓ |
| Phrase alone | "Artifact presence is not operating effectiveness." | |

**User's choice:** Phrase + reason (Recommended). Then: "Next area".

---

## Report layout

| Option | Description | Selected |
|--------|-------------|----------|
| Ruled table order (Recommended) | unassessed, unsupported, unresolved, blocked, failed, criterion matched, read from SEMANTICS_TABLE.json | ✓ |
| Worst first | failed, blocked, unresolved, unsupported, unassessed, criterion matched | |

**User's choice:** Ruled table order (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Always present (Recommended) | Every category gets its section; 'No controls in this category.' when empty | ✓ |
| Omit empty | Only categories with controls get a section; summary lists every count | |

**User's choice:** Always present (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Own section (Recommended) | A seventh 'No category' section after the six | ✓ |
| Refuse | The render refuses on a 'no category' control | |
| Summary note only | Counted in the summary and listed in control detail, no section | |

**User's choice:** Own section (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Separate section (Recommended) | Category sections list controls; one 'Control detail' section in manifest.control_ids order | ✓ |
| Inside categories | Full detail under each control in its category section | |

**User's choice:** Separate section (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Render, state up top (Recommended) | Same structure for every accepted terminal state; header states terminal state, reason code, stopped_at, each cited | ✓ |
| SEALED only | Refuse any run that did not seal | |
| Short form | Header-only report for non-SEALED runs | |

**User's choice:** Render, state up top (Recommended). Then: "Next area".

---

## Carried debt

| Option | Description | Selected |
|--------|-------------|----------|
| Q4 list + fold breakers (Recommended) | Record on a v7.0 cleanup list; fix only an item a Phase 77 requirement would turn into a break, named in its plan | ✓ |
| Fix all first | A first plan 77-01 closes every carried item (D76-02 precedent) | |
| Fix exceptions only | Fix GI-01/IN-02 in 77-01; the rest to the cleanup list | |

**User's choice:** Q4 list + fold breakers (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Cleanup list (Recommended) | Record the demo0 batched-walk fix with its measured cause; subset check keeps tolerating the two ids | ✓ |
| Plan in 77 | A Phase 77 plan batches the git walk | |
| Inserted phase | A decimal phase 77.1 for it | |

**User's choice:** Cleanup list (Recommended)

| Option | Description | Selected |
|--------|-------------|----------|
| Milestone file (Recommended) | `.planning/v7.0-CLEANUP-LIST.md`, created by 77's first plan, appended by later phases | ✓ |
| Phase file | `77-CLEANUP-LIST.md` per phase | |

**User's choice:** Milestone file (Recommended)

Closing question: "I'm ready for context".

---

## Claude's Discretion

Stated to the developer before area selection, not asked:
- Refuse, don't mask, on a forbidden shape.
- Token patterns imported from the existing sweep.
- The renderer is a pure function returning text, with fixtures in tmp_path.
- Module, test and shard names.

The rest are listed in CONTEXT.md § Claude's Discretion.

## Deferred Ideas

- Carried 76 findings and the demo0 batched walk: the v7.0 cleanup list.
- The one real render: Phase 78.
- Review supplements: DEMO-7.
