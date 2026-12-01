# Phase 68: Fetch Command & Offline End to End - Discussion Log

> **Audit trail only.** Do not use this file as input to planning, research or execution agents. The decisions are
> in CONTEXT.md; this log keeps the alternatives that were considered.

**Date:** 2026-12-01
**Phase:** 68-fetch-command-offline-end-to-end
**Areas discussed:** Transport reuse, Where recordings come from, 'Recorded, not live' label, Command surface.
All four were selected by the developer from the four offered.

---

## Transport reuse

| Option | Description | Selected |
|--------|-------------|----------|
| Import it unchanged (Recommended) | The new fetch module imports the transport as-is and adds only the env token read and the retained-set writer. The proven allowlist and refusal codes are reused, and demo1b stays byte-identical. | ✓ |
| Copy into the new module | Duplicate the logic so v6.6 doesn't depend on the consumed DEMO-1B module. Two allowlists then have to be kept in step. | |
| Build fresh | A new transport written from scratch. The most new code, and the most for review. | |

| Option | Description | Selected |
|--------|-------------|----------|
| STOP and ask (Recommended) | Any change to demo1b_github_transport.py is a divergence that comes to you per change. The fetch module may only narrow the allowed set, never widen it. | ✓ |
| Additive change allowed | A plan may add to the transport if the existing transport tests stay green, with no ruling needed. | |

| Option | Description | Selected |
|--------|-------------|----------|
| Only in the command's entry (Recommended) | One os.environ read in the fetch command's main(), with a named test pinning that it is the only read. The no-env gated closures and the run service never see it. | ✓ |
| You decide | The planner places it, subject to the existing no-env gates staying unchanged. | |

---

## Where recordings come from

| Option | Description | Selected |
|--------|-------------|----------|
| Derived from existing inputs (Recommended) | Build the recordings by script from the same RiskMVP-shaped inputs the existing run_service_retained tests already use. The fetch output can then be checked against a retained set those tests already accept. | ✓ |
| Hand-authored minimal set | A small, purpose-written set of recorded responses committed as fixtures. Simpler to read, but not tied to anything the run service already accepts. | |

| Option | Description | Selected |
|--------|-------------|----------|
| Built in memory by a helper (Recommended) | No new fixture files, so there is nothing to byte-pin or rule under DOUT-01. A test helper generates the opener's responses deterministically. | ✓ |
| Committed fixture files | Reviewable on disk, but every new fixture is a path the regen harness and the population pins may need to know about. | |

Refusals (multi-select): Off-allowlist request ✓, Bad or missing token ✓, Error replies ✓, Body mismatch ✓.

---

## 'Recorded, not live' label

| Option | Description | Selected |
|--------|-------------|----------|
| Existing fields + plain words (Recommended) | Use what a retained-set run already records (the retained source, its sha256). A named test asserts that the package and terminal record carry it and that nothing in them claims a live read. No schema or golden change in this phase. | ✓ |
| New explicit field value | Add an explicit 'recorded' value, e.g. a new source enum. Clearer to a reader, but it moves schemas and possibly goldens, which means a DOUT-01 per-file checkpoint inside Phase 68. | |

| Option | Description | Selected |
|--------|-------------|----------|
| Regenerate + per-file ruling (Recommended) | Per DOUT-01: regenerate by a committed script, then a blocking checkpoint with one ruling per file. Restating the requirement, nothing new. | ✓ |
| Avoid: new outputs only | The E2E test writes only to tmp and compares against values pre-registered in the plan. A golden that would move is a STOP before any regeneration. | |

---

## Command surface

| Option | Description | Selected |
|--------|-------------|----------|
| A new v6.6 name (Recommended) | e.g. HAYES_FETCH_GITHUB_TOKEN, pinned by a named test. This keeps the consumed DEMO-1B credential name separate from the v6.6 demo. | ✓ |
| Reuse the DEMO-1B name | HAYES_DEMO1B_GITHUB_TOKEN: one variable for you to set, but it blurs which authorization a token belongs to. | |

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse if it exists (Recommended) | Writes only to a new directory, via a temp sibling and rename, so a failed fetch never leaves a partial set where --retained-set would read it. | ✓ |
| Refuse unless empty | An existing empty directory is allowed. Slightly friendlier, with the same no-partial-set guarantee. | |

| Option | Description | Selected |
|--------|-------------|----------|
| Path + set sha256 (Recommended) | One line each: the retained-set directory and its retained_set_sha256. That is exactly what the Phase 69 run package needs to bind. The token never appears in output or exceptions, asserted by a named test. | ✓ |
| Path only | You compute the sha256 separately. | |

| Option | Description | Selected |
|--------|-------------|----------|
| python -m module (Recommended) | ./.venv/Scripts/python.exe -m hayes_verify.<fetch module> --out <dir>, with no console-script entry. It adds nothing to pyproject.toml, which CLAUDE.md work keeps unchanged. | ✓ |
| You decide | The planner picks the name and form, within the non-run_service_* prefix rule. | |

The closing question offered "I'm ready for context" and "Explore more gray areas" (for example, the committed
no-network check, or how the E2E test reaches the 2.0.3 profile). The developer chose "I'm ready for context".

## Claude's Discretion

These are agent picks, not rulings:
- the fetch module name (non-`run_service_*` prefix)
- the exact token variable name
- the helper's internal shape and the split of plans

## Deferred Ideas

None.
