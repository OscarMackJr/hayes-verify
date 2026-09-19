# Phase 23: Supported-Control Profile & Its Approval Gate - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-19
**Phase:** 23-supported-control-profile-its-approval-gate
**Mode:** `--auto`. No AskUserQuestion was called. Every "Selected" mark below is the **agent's**
recommended-option pick. None of them is a developer selection, and none may be cited as one. The
Phase 23 checkpoint (criterion 2) was not asked, not ruled and not pre-decided.
**Areas discussed:** condition-fact sources, candidate bounding, profile field values without an
EMS source, the approval gate, EMS requests and the `../ems` boundary, the never-inferred fallback,
phase governance

**Workflow notes.**
- `init.phase-op 23` found the phase, with no directory, CONTEXT, plans or SPEC.
- There was no `.continue-here.md`, so no blocking anti-pattern check applied.
- `todo.match-phase 23` returned 0 todos.
- `loop render-hooks discuss:pre` and `discuss:post` returned no active hooks, through the gsd-core
  shim, identity `@opengsd/gsd-core` 1.14.0.
- There were no `.planning/codebase/` maps and no USER-PROFILE, so advisor mode was off.
- These steps were **skipped by orchestrator override**: `git_commit`, `update_state`
  (`state.record-session`) and `auto_advance` (chain into plan-phase, and the config-set of
  `workflow._auto_chain_active` / `workflow.auto_advance`). No DISCUSS-CHECKPOINT.json was written
  because the pass was single and completed.

---

## A. Where each condition's facts come from

| Option | Description | Selected |
|--------|-------------|----------|
| Pin-bound, committed objects only; condition 2 from the Phase 22 resolver; Hayes side from committed Hayes objects; DEMO-0 as a cross-check only (recommended) | Closes the Phase 22 Info note (caller-side pin) with a named test. It honours D22-01's "no working tree" and ROADMAP's "the resolver feeds condition 2" | ✓ (agent) |
| Re-run DEMO-0's `evaluate_conditions` with its own loaders | Its loaders read `../ems`'s working tree and untracked Hayes files, which contradicts `21-DECISION-RECORD.md` § D1 | |
| Start from the DEMO-0 matrix and adjust | Uses DEMO-0 as authority, which criterion 1 forbids | |

**Choice:** D23-01..D23-07.
**Notes:** Condition 6 has no target class in v4.0, so its owner is the Phase 27 gate.

## B. How the candidate is bounded

| Option | Description | Selected |
|--------|-------------|----------|
| Constrain the rule (mechanical, pre-registered, no count, no DEMO-0 or origin/main input, every failing condition named). The membership is measured and ruled by the developer (recommended) | Keeps the membership outcome off the agent's desk | ✓ (agent) |
| The agent picks a named control set now | Pre-decides the checkpoint, which is forbidden | |
| Fix a target size | DEMO-0 spec § 7 forbids choosing a count in advance | |

**Choice:** D23-08..D23-10. The empty-candidate case is reported, never padded.

## C. Profile field values with no EMS source

| Option | Description | Selected |
|--------|-------------|----------|
| Record the gap as an EMS request, and put the fill rule to the developer (recommended) | `control_version` has no per-control EMS source at the pin (measured) | ✓ (agent) |
| Use the catalog's `2A-1.0` | Not a semantic version, and it is a catalog-level value | |
| Invent `1.0.0` per control | Hayes would be setting an EMS-shaped value | |

**Choice:** D23-11..D23-14. Evidence classes carry a stated source. Binding ids are forward
declarations. `when_authority_absent` defaults to UNSUPPORTED.

## D. The approval gate

| Option | Description | Selected |
|--------|-------------|----------|
| A 21-08-style blocking checkpoint, plus a new gate module that composes the unchanged Phase 21 gate and binds the ruling to the profile by digest, the pinned approving option and the pin; Phase 24+ consumption proven by an AST sweep and ancestry (recommended) | Closes T-21-18 mechanically without interpreting prose | ✓ (agent) |
| Add the new refusal codes to `demo1a_profile_consumption_gate.py` | Edits a C2-approved artifact, and D22-07's wording requires a fresh developer question for that | |
| Rely on the Phase 21 gate alone | Leaves T-21-18 open: a recorded rejection would pass | |

**Choice:** D23-15..D23-19.

## E. EMS requests and the `../ems` boundary

| Option | Description | Selected |
|--------|-------------|----------|
| A Hayes-side register (control, condition, missing authority, evidence citation), with shared request ids; an AST no-write test plus a full-porcelain digest compare (recommended) | Removes the count-only residual that 22-SECURITY recorded | ✓ (agent) |
| A count-based `../ems` check only | A known residual: it cannot see content changes | |

**Choice:** D23-20..D23-21. The condition-2 rows state the D22-07 fact in full, including the
Hayes-side target-contract half.

## F. The never-inferred fallback

| Option | Description | Selected |
|--------|-------------|----------|
| One pure fallback function, a named exhaustive test, synthetic non-vacuity, and a structural binding for later consumers (recommended) | The test is non-vacuous and later phases cannot bypass the function | ✓ (agent) |
| Rely on the schema's `unresolved_fallback_outcome` enum alone | Constrains the declared value, not the computed outcome | |

**Choice:** D23-22, with the discovery-token naming constraint.

## G. Phase governance

**Choice:** D23-23..D23-26. These cover the phase-23 governance sweep, the full-script threat-row
audit, the carried repository overrides, and no origin/main rows.

---

## Claude's Discretion

Module, file and test names. Refusal-code tuples. The exact membership-rule wording within D23-08.
The request-id scheme. The format of the cross-check artifact.

## Left for the developer (not decided)

1. The checkpoint ruling itself.
2. How `control_version` is filled.
3. What happens after an empty candidate.
4. Whether condition 6's ownership by the Phase 27 gate is acceptable.
5. Transmitting the EMS request register.
6. origin/main reuse, and retiring `RECORDED_EMS_PIN` (both carried from Phase 22).
7. Any risk acceptance rated high or above.

## Deferred Ideas

- Registering GC2-WR-01.
- The line-length carve-out debt.
- The DEMO-1B live and platform evidence classes, and the target technology class.
