# Phase 20: Read-Only Reconciliation of origin/main - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-15
**Phase:** 20-read-only-reconciliation-of-origin-main
**Areas discussed:** Population boundary, Classification rules, Adoption in this phase, Read-only proof

Every selection below was made by the developer at the orchestrator's own `AskUserQuestion` call. No subagent
relayed any of them. Options marked "(Recommended)" were the orchestrator's recommendations.

---

## Population boundary

**What population does the reconciliation classify?**

| Option | Description | Selected |
|--------|-------------|----------|
| Whole diff, pinned (Recommended) | All 289 paths origin/main adds or modifies since merge base c10105fd7f, enumerated and pinned ==; named groups fully classified, the rest may be not-relevant with a reason | ✓ |
| Named groups + exclusion list | Classify only the ~129 named-group paths; the other ~160 go in a written exclusion list with no rows | |
| Named groups only | RECON-01's literal wording; the rest of the diff isn't mentioned | |

**What is the unit of a classification row?**

| Option | Description | Selected |
|--------|-------------|----------|
| One row per path (Recommended) | 289 rows, each with its own commit/path/blob; group label as metadata | ✓ |
| Per path, groups for generated/ | Group rows with member lists for the 115 generated/ files | |
| Per group throughout | About 20 group rows citing trees and member blobs | |

**More questions or next area?** Next area.
**Notes:** the next-area option text also recorded a derived presence class per row (five measured classes).

---

## Classification rules

**How strict is 'reuse'?**

| Option | Description | Selected |
|--------|-------------|----------|
| D18-06 strict (Recommended) | reuse = usable byte-for-byte at a new path with no code edit; adapt / reference-only as distinct states | ✓ |
| Concept-transfer reading | reuse = the capability carries over even with edits | |

**With no BLOCKED state, how does authority status affect a row?**

| Option | Description | Selected |
|--------|-------------|----------|
| Caps at reference-only (Recommended) | Authority-bearing artifacts capped at reference-only; status recorded verbatim | |
| Add a fifth state | A blocked-pending-authority state; departs from RECON-01's four words, so REQUIREMENTS.md needs amending | ✓ |
| Status field only, no cap | Classify on technical merit; authority status as a separate field | |

**User's choice:** Add a fifth state. This overrode the orchestrator's recommendation.

**How is the fifth state defined and applied?**

| Option | Description | Selected |
|--------|-------------|----------|
| blocked-pending-authority, wins (Recommended) | Overrides reuse/adapt via a pinned precedence predicate plus mutation test; applies to any row, code or record, needing authority not held | ✓ |
| Authority records only | Same name and precedence; records only, not code | |
| Parallel flag, not override | Technical classification kept, with the flag as a second axis | |

**How is the RECON-01 vocabulary change recorded?**

| Option | Description | Selected |
|--------|-------------|----------|
| Amend REQ + dated note (Recommended) | A Phase 20 task edits RECON-01 to five states, with a dated amendment line and a raw-byte line-ending check | ✓ |
| CONTEXT.md only | Leave REQUIREMENTS.md unchanged | |

**How are technical states assigned per row?**

| Option | Description | Selected |
|--------|-------------|----------|
| Judged, rationale + cited evidence (Recommended) | Written judgement with mandatory rationale and role-typed citations; only authority precedence derived | ✓ |
| Derived from measured signals | A pinned predicate over imports, presence class and dependencies | |
| Derived floor, judged ceiling | Signals bound the most favourable state; rationale picks within it | |

**How are the 67 paths already present on this branch recorded?**

| Option | Description | Selected |
|--------|-------------|----------|
| Classify the origin/main blob only (Recommended) | Presence class and this branch's tracked blob recorded beside; untracked copies by path only, never touched | ✓ |
| Dual classification for tracked-diff | Also classify this branch's version of the 19 tracked-different rows | |

**More questions or next area?** Next area.

---

## Adoption in this phase

**Does Phase 20 actually copy any origin/main code onto this branch?**

| Option | Description | Selected |
|--------|-------------|----------|
| No copies; build the gate (Recommended) | Classify only; named provenance test proven on an empty adoption set with a RED control; Phases 22 and later adopt after contracts freeze | ✓ |
| Adopt the clear reuse rows now | Copy reuse rows now with provenance and tests | |

**When something is adopted, where does it live?**

| Option | Description | Selected |
|--------|-------------|----------|
| New demo1a_ paths (Recommended) | New names avoid the 48 untracked and 19 tracked-different collisions | ✓ |
| Original origin/main paths | Keep origin/main's path | |

**What form does the per-file source provenance take?**

| Option | Description | Selected |
|--------|-------------|----------|
| Manifest + header, test-checked (Recommended) | Tracked manifest as source of truth, plus a per-file header; the test recomputes source blobs and cross-checks | ✓ |
| Header comment only | Docstring header per file | |
| Manifest only | Tracked manifest, no in-file marker | |

**More questions or next area?** Next area.

---

## Read-only proof

**What does RECON-02's named check pin about origin/main's ref?**

| Option | Description | Selected |
|--------|-------------|----------|
| Pin ref + reflog head (Recommended) | Ref == ee9aa25545, and the newest reflog entry is still the 2026-08-27 fast-forward; red on any fetch; superseded by a dated record in v4.1 | ✓ |
| History facts only | SHA and merge base pinned; ref value recorded but not asserted | |

**What does the reconciliation builder read git through?**

| Option | Description | Selected |
|--------|-------------|----------|
| Copy-and-scope, four verbs (Recommended) | demo1a_git_reader with the allowlist pinned == {cat-file, rev-parse, for-each-ref, merge-base}; forbidden verbs raise before subprocess; import-closure test | ✓ |
| Import the existing provider | Use stream_git_object_provider directly | |
| New reader with rev-list/ls-tree | Copy-and-scope, widened by two verbs | |

**Which evidence layers go into the proof, and what is disclosed as unprovable?**

| Option | Description | Selected |
|--------|-------------|----------|
| History + ref + HEAD reflog, disclose rest (Recommended) | Commit graph, ref pin, and a HEAD reflog scan; written disclosure of a no-op fetch, operations in other clones, reflog expiry, and push | ✓ |
| Add FETCH_HEAD digest | Also pin the FETCH_HEAD digest; prone to false reds | |
| History only | Commit graph only; everything else disclosed | |

**What is RECON-04's byte-unchanged baseline for the 10 DEMO-0 artifacts?**

| Option | Description | Selected |
|--------|-------------|----------|
| v3.0 tag + literal blobs (Recommended) | File set pinned == 10; HEAD and working bytes equal both v3.0:path and literal blob ids; RED control | ✓ |
| HEAD blob vs working tree | Working files match HEAD and git status is clean | |

**Closing prompt:** "I'm ready for context." Record format and 46/34 layout were left to Claude's discretion.

---

## Claude's Discretion

- The reconciliation record's format and location (Phase 17-19 precedent: generated JSON plus schema plus
  narrative), and the side-by-side layout of 46/34 vs 0 of 80.
- Named test and module names (except `demo1a_git_reader`).
- How the reflogs are read without a `reflog` verb.
- Manifest-only provenance for adopted JSON/schema files.
- Whether ROADMAP Phase 20 criterion 1 gets the five-state amendment too.
- How the authority input resolves for records reading `PUBLISHED` on origin/main.

## Deferred Ideas

- Supersession of the ref pin when a fetch is legitimately authorized (v4.1 or later).
- Actual adoption of origin/main code (Phases 22 and later).
