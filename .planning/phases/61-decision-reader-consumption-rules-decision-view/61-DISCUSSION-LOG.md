# Phase 61: Decision Reader -- Consumption Rules & Decision View - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-11-21
**Phase:** 61-decision-reader-consumption-rules-decision-view
**Areas discussed:** UNKNOWN vs the per-control field, What the reader outputs, Reader input and refusal, Decision view format

The questions were asked through the orchestrator's own `AskUserQuestion` in the main session, with no subagent
between the questions and the answers. Every option marked "(Recommended)" is the orchestrator's recommendation.

---

## Area selection

The developer selected (multiSelect): "UNKNOWN vs the per-control field, What the reader outputs, Reader input and
refusal, Decision view format", which is all four.

## UNKNOWN vs the per-control field

| Option | Description | Selected |
|--------|-------------|----------|
| Resolution table (Recommended) | The decision state governs, as the copy's own flag says: UNKNOWN matters only for a field a published rule names. The per-control field is shown verbatim but not applied. NO_RULE_WILL_BE_PUBLISHED stays a decision. | ✓ |
| Both, stricter wins | Any UNKNOWN prerequisite makes the control APPLICABILITY_UNRESOLVED; otherwise the resolution table. This can turn a NO_RULE_WILL_BE_PUBLISHED decision into unresolved. | |
| Finding, apply neither | The reader records the tension as a finding and refuses to resolve any control that has an UNKNOWN fact. | |

**User's choice:** "Resolution table (Recommended)"

## What the reader outputs

| Option | Description | Selected |
|--------|-------------|----------|
| State and result (Recommended) | Each control shows its not_applicable_decision_state and the resolved applicability for RiskMVP (APPLICABLE, NOT_APPLICABLE or APPLICABILITY_UNRESOLVED), with the rule that produced it. Today: CTRL-030, 039, 052 become APPLICABLE. | ✓ |
| Decision state only | Each control shows only its published decision state; the Phase 60 record is read but no per-target result is shown. | |

**User's choice:** "State and result (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Name, rule, default (Recommended) | control_name, the not_applicable_rule (or none) and default_applicability_result, all copied verbatim from the copy. | ✓ |
| Name only | control_id, control_name and the decision; nothing else. | |
| You decide | The planner picks the columns, all copied verbatim from the copy. | |

**User's choice:** "Name, rule, default (Recommended)"

## Reader input and refusal

| Option | Description | Selected |
|--------|-------------|----------|
| Pure, bytes in (Recommended) | The reader is a pure function over the authority bytes and the record bytes: no git, no subprocess, no environment. A thin loader reads docs/ems_v2/, and the pin record's blob check stays in the Phase 59 tests. Tests use synthetic authority documents written to throwaway dirs (D22-08). | ✓ |
| Git reader at the pin | The reader reads the authority blob from a git repo at the pinned commit; tests build throwaway git repos. This needs subprocess. | |

**User's choice:** "Pure, bytes in (Recommended)"

| Option | Description | Selected |
|--------|-------------|----------|
| Refuse the whole read (Recommended) | The reader raises with the reason and produces no view, so no partial or guessed decision is ever shown. Each refusal has a load-bearing test. | ✓ |
| Finding row, continue | The offending control gets a finding row in the view and the rest are still resolved. | |

**User's choice:** "Refuse the whole read (Recommended)"

## Decision view format

| Option | Description | Selected |
|--------|-------------|----------|
| Markdown table + counts (Recommended) | One .md file: a header naming the copy's blob and the record, per-state counts read from the copy, then one row per control in control_id order. Matches the existing EMS_2_0_3_PIN_RECORD.md. The test regenerates it and compares bytes. | ✓ |
| JSON | One .json file, machine-readable, byte-compared on regeneration. | |
| Both | A .json and a .md generated from the same data, both byte-compared. | |

**User's choice:** "Markdown table + counts (Recommended)"

## Close

Asked "Which gray areas remain unclear?" The options were "I'm ready for context" and "Explore more gray areas". The
developer selected "I'm ready for context".

## Claude's Discretion

- The module's internal API, the test file names, the view's column order and file name, the form of the EREG-01
  written record, and the plan split. These were not asked; they are listed in CONTEXT.md.

## Deferred Ideas

- Applying `classification_unknown_treatment` to every prerequisite was declined. It would need an EMS ruling.
- Wiring the reader in is out of scope (Q8).
