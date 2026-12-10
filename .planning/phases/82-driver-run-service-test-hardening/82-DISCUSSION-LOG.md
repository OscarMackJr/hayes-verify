# Phase 82: Driver & Run-Service Test Hardening - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in 82-CONTEXT.md; this log preserves the alternatives considered.

**Date:** 2026-12-10
**Phase:** 82-driver-run-service-test-hardening
**Areas discussed:** Driver exit-code order, Stale-pin updates (CLRS-03), CR72-WR-03 Wave 2D exposure, Plan split + CR81 warnings

Every answer came from the developer through the orchestrator's own AskUserQuestion. Each pick was the Recommended
option.

---

## Driver exit-code order

| Question | Options | Selected |
|---|---|---|
| CR78-WR-02 write order | Check all, then write (Recommended) / Write last, listings first | Check all, then write (Recommended) |
| CR78-WR-03 / IN-01 new failures | Count as a hit, exit 3 (Recommended) / New exit code | Count as a hit, exit 3 (Recommended) |
| CR78-WR-01 overlap exit | Reuse exit 5 (Recommended) / Checked before the shadow check | Reuse exit 5 (Recommended) |

## CR72-WR-03 Wave 2D exposure

| Options | Selected |
|---|---|
| As written, docstring caveat (Recommended) / Tracked files only / Accept instead (ruling) | As written, docstring caveat (Recommended) |

## Stale-pin updates (CLRS-03)

| Question | Options | Selected |
|---|---|---|
| R66-C07/C08 tripwire pins | Bump, pin each name (Recommended) / Re-measure the whole set | Bump, pin each name (Recommended) |
| RSG-STAGE-TWO/RSG-GATE retained import | Allow demo5_labels by name (Recommended) / Remove the import | Allow demo5_labels by name (Recommended) |

## Plan split + CR81 warnings

| Question | Options | Selected |
|---|---|---|
| Plan split | 3 plans, serial (Recommended) / 4 plans / 2 plans | 3 plans, serial (Recommended) |
| CR81-WR-01..05 | Phase 83 table (Recommended) / Fold into Phase 82 | Phase 83 table (Recommended) |
| CLDRV-02 store legs in verify set | Both, once each (Recommended) / Non-store leg only | Both, once each (Recommended) |

## Claude's Discretion

- The temp-name and replace form (D82-01).
- How CR72-IN-07 reports the undecodable file.
- The form of the CR72-IN-08 working-tree-only leg.
- The form of the CR78-IN-02 called-detector proof.

## Deferred Ideas

- CR81-WR-01..05 and CR81-IN-01..07 go to the Phase 83 disposition table.
