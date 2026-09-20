---
phase: 23-supported-control-profile-its-approval-gate
plan: 12
status: complete
subsystem: demo1a-profile
tags: [profile, approval-gate, ems-facts, WR-02, WR-03, PROFILE-02, PROFILE-03, T-23-98, T-23-99, T-23-100, T-23-101, T-23-102, T-23-103, gap-closure]
requires:
  - src/hayes_verify/demo1a_applicability_resolution.py (CONFIRMED_EMS_PIN; read only, byte-unchanged under override 28)
  - src/hayes_verify/demo0_control_support_matrix.py (PUBLISHED_EMS_SOURCE_PATHS; read only)
  - docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json (23-03; read only, byte-unchanged under override 39)
  - docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json (23-03; read only, byte-unchanged under override 39)
provides:
  - src/hayes_verify/demo1a_profile_approval_gate.py - _candidate_pin_confirmed; checked lookups throughout approved_profile_from_candidate; a corrected docstring; sixteen capability pairs
  - src/hayes_verify/demo1a_profile_conditions.py - _source_admitted, _require_admitted_sources, _classification_input_names, _require_classification_inputs, _require_rendered_facts; a refusing _classification_inputs reached by both renderers; nine capability pairs
  - tests/test_demo1a_profile_approval_gate.py - three new items (51 collected)
  - tests/test_demo1a_profile_conditions.py - three new items (43 collected)
affects: [24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a builder raises the error its own docstring documents, for every shape it can be handed, and a test asserts the bare KeyError is NOT raised -- so a later regression to blind indexing is reported rather than absorbed"
    - "a pin is checked before anything is built, not refused afterwards: containment downstream is not the same control as a precondition"
    - "one guard placed in the shared helper both renderers call, never one guard per renderer -- the second renderer is the one nobody remembers"
    - "an emptiness guard is scoped to the shapes that can be empty readings, an empty mapping and an empty list, and never to falsiness: a numeric zero can be the measured answer and the very gap being asked about"
    - "two independent refusals on one path mean a load-bearing leg must neutralise both, in order, to observe the reproduced behaviour -- and the intermediate state is itself worth asserting"
key-files:
  created:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-12-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_profile_approval_gate.py
    - src/hayes_verify/demo1a_profile_conditions.py
    - tests/test_demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_conditions.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "The `ems_commit` presence check is a separate guard from the pin comparison, so `_candidate_pin_confirmed` can be neutralised on its own and the leg still observes a projection. A single combined guard would have made the leg unobservable."
  - "`_require_rendered_facts` is scoped to an empty mapping or an empty list, never to falsiness. `catalog_per_control_version_keys` measures the integer `0` at the confirmed pin and is the very gap `EMSREQ-CONTROL-VERSION` asks about; a `if not value` guard would have refused the committed register -- a fail-closed bug introduced while fixing a fail-open one."
  - "The classification-input guard lives in `_classification_inputs`, which both `applicability_fact` and `_hayes_contract_fact` call, so one check covers both renderers of the D22-07 sentence. `_hayes_contract_fact` is the one the request register emits; a guard in `applicability_fact` alone would have closed half of WR-03."
  - "The scope document at index 1 of `PUBLISHED_EMS_SOURCE_PATHS` is deliberately NOT required by `_require_admitted_sources`, because `ems_facts` reads nothing from it. Requiring it would refuse a pin that is readable for every fact `ems_facts` states."
  - "`_parsed_controls` was left exactly as it is. With the sources required admitted at the entry, its empty return now means only 'this source names no control', which is what its docstring already claimed; the check is stated once at the boundary rather than duplicated per source. A comment records this."
  - "The fix is a refusal, not a new field. `23-REVIEW.md` offered carrying the refusal reason into the rendered text; that would have moved a sentence and a mapping quoted verbatim in committed `docs/demo1a/` records, which override 39 freezes. The rendered text is unchanged and the 'the 0 inputs ... ()' sentence is unreachable rather than reworded."
metrics:
  started: 2026-09-20
  completed: 2026-09-20
  tasks: 2
  files: 6
---

# Phase 23 Plan 12: The Builder Refuses What It Cannot Honour, and No Fact Is Written From a Source That Could Not Be Read

Two findings of the same shape, on opposite sides of the phase: an empty or absent thing that read
as nothing wrong. One in the builder that constructs a profile, one in the facts a developer
reads. Both are now refusals. No rendered character moved, no committed record moved, and the real
approved profile still passes the gate unchanged.

## WR-02 is closed

`approved_profile_from_candidate` documented `ProfileApprovalPreconditionError` and then indexed
blindly, so four malformed shapes raised a bare `KeyError` a caller's refusal handling does not
catch; and it copied the candidate's `ems_commit` into the projected `ems_pin` with no check that
it is the confirmed pin.

**The measured answer, before and after.** Every row below was reproduced against the committed
module and then re-measured against the fixed one:

| Candidate handed to the builder | Raised before | Raised now |
|---|---|---|
| record kind and the pin only | `KeyError: 'rules'` | `ProfileApprovalPreconditionError: the candidate carries no rules mapping` |
| ... with an empty `rules` mapping | `KeyError: 'R1'` | `ProfileApprovalPreconditionError: the candidate carries no entry for rule 'R1'` |
| ... with an empty `R1` entry | `KeyError: 'controls'` | `ProfileApprovalPreconditionError: rule 'R1' carries no controls list` |
| ... with `controls` a mapping, not a list | `KeyError: 'evidence_source_classes'` | `ProfileApprovalPreconditionError: rule 'R1' carries no controls list` |
| a rule entry with no `ems_commit` | `KeyError: 'ems_commit'` | `ProfileApprovalPreconditionError: the candidate carries no ems_commit` |
| well-formed, `ems_commit` forty `1`s | nothing; `ems_pin` read `{'ems_commit': '1111...1111'}` | `ProfileApprovalPreconditionError: the candidate is pinned to '1111111111111111111111111111111111111111', not the confirmed EMS pin` |

The pin check sits immediately after the record-kind and rule-id guards and before any entry is
read, so D23-01's "a non-pin commit is refused *before* anything is built" is literally what
happens. `CONFIRMED_EMS_PIN` is imported from `demo1a_applicability_resolution`, never retyped:
the acceptance `git grep` for the literal forty hex characters in the gate module prints `EXIT=1`.

The empty-controls refusal is unchanged. An empty candidate is still reported, never padded
(D23-09).

## WR-03 is closed, at both renderers

`ems_facts` returned an all-empty mapping for unadmitted sources, and `applicability_fact` then
rendered, verbatim:

> ... Resolving applicability would also need the 0 classification inputs the EMS archive
> authority names (), and the C1-approved target contract cannot carry them ...

A reader takes that as "there is nothing further needed". Three controls now stand between an
unreadable source and a sentence the developer reads:

1. **`_require_admitted_sources`**, called at the top of `ems_facts` for the catalog, the scope
   registry and the archive. It names each offending path with the source's own `refusal_reason`,
   or states "absent from the sources mapping" when the key is missing. The scope document at
   index 1 is deliberately not required: `ems_facts` reads nothing from it, which a comment and
   `::test_an_unadmitted_ems_source_refuses_the_facts_rather_than_reading_empty` both record.
2. **`_require_classification_inputs`**, called from `_classification_inputs`. Both renderers of
   the D22-07 sentence go through it -- `applicability_fact` and `_hayes_contract_fact` -- so one
   check covers both. `_hayes_contract_fact` is the one `ems_authority_requests_markdown` emits
   under `EMSREQ-APPLIC-RULES`; a guard in `applicability_fact` alone would have closed half the
   finding, and the test asserts the refusal at both call sites and at the register.
3. **`_require_rendered_facts`**, called from `ems_authority_requests_markdown` for each request's
   own `facts` tuple, before those values render. It refuses an empty mapping or an empty list, so
   `EMSREQ-CATALOG-STATUS` cannot render `{}` against `{}` as though the two sources agreed.

### The integer zero, and why the guard is not "falsy"

`catalog_per_control_version_keys` measures the integer **`0`** at the confirmed pin. It is not an
empty reading -- it is the measured answer, and it is the very gap `EMSREQ-CONTROL-VERSION` asks
about. A `if not value` guard would have refused the committed register on it: a fail-closed bug
introduced while fixing a fail-open one.

`_require_rendered_facts` is therefore scoped to an empty mapping or an empty list and to nothing
else. Every rendered fact at the pin was measured, and none is an empty collection:

| Fact | Type | Value at the pin |
|---|---|---|
| `archive_classification_prerequisites` | list | one group of 8 names |
| `archive_declared_catalog_sha256` | str | `edd9b7c346...` |
| `archive_unresolved_reason_counts` | dict | one key, value 80 |
| `catalog_blob_sha256` | str | `12bb1a9d24...` |
| `catalog_classification_status_counts` | dict | `{'PROVISIONAL': 80}` |
| **`catalog_per_control_version_keys`** | **int** | **0** |
| `catalog_version` | str | `2A-1.0` |
| `scope_registry_classification_status_counts` | dict | `{'APPROVED': 80}` |

`::test_applicability_fact_refuses_a_facts_mapping_naming_no_classification_input` asserts that
the register still renders `` `catalog_per_control_version_keys`: `0` `` and that the archive
names eight classification inputs at the pin, so neither new guard can fire on real data.

## Nothing rendered moved, and nothing committed moved

This is the check that matters most, because both fixes sit under text quoted verbatim in records
the developer read before ruling (override 39).

- `tests/test_demo1a_profile_records.py` reads **`17 passed`**. It asserts the condition map, the
  candidate, the cross-check and the request register each equal their regeneration. Every one
  still does.
- `git diff --quiet -- docs/demo1a/` prints `EXIT=0`.
- Override 39's frozen-artifact command, over `23-CHECKPOINT-PROFILE-REVIEW.md`,
  `23-REVIEW-PACKET.md`, `23-RULING-OUTCOME.md` and `docs/demo1a/`, prints `EXIT=0`.
- The already-committed approved profile is still consumed at HEAD: `approved_profile_refusal`
  prints `None` with `EXIT=0`, as it did before this plan. The committed candidate's `ems_commit`
  is the confirmed pin, so the new precondition leaves the real projection untouched.
- No `ems_facts` key and no rendered character changed. The change is a new refusal path, never a
  new field or a reworded sentence.

## Both new refusals are load-bearing, and the second leg needed both neutralisations

`::test_the_candidate_pin_precondition_is_load_bearing` rebinds `_candidate_pin_confirmed` on the
module and observes the elsewhere-pinned candidate project again with `ems_pin`
`{'ems_commit': '1111...1111'}` -- the behaviour `23-REVIEW.md` reproduced.

`::test_the_unadmitted_source_refusal_is_load_bearing` is the more interesting one. With
`_source_admitted` neutralised, `ems_facts` returns the all-empty mapping again -- but the
sentence **still refuses**, because `_require_classification_inputs` is a second, independent
control on the same path. Only when that is also neutralised does the rendered sentence read "the
0 classification inputs the EMS archive authority names ()" again. The leg asserts the
intermediate state explicitly, so the independence is recorded rather than assumed.

Each leg was observed failing under two scratch plugins (override 30), both printing their
`[p23-12] installed ...` line; `23-RED-OBSERVATIONS.md` quotes all four runs.

## Deviations from the plan

**One, and it is a naming refinement rather than a change of substance.** The plan specified
`_require_classification_inputs(facts)` called by `_classification_inputs`. Taken literally that
would recurse, since the guard needs the names to decide. The names computation was therefore
split into a non-refusing `_classification_input_names(facts)`, which both the guard and
`_classification_inputs` call. The plan's signature, name and placement are all honoured, one
private helper was added, and the guard remains neutralisable on its own -- which the leg depends
on.

Nothing else diverged. Every pre-registered figure was measured and every one matched.

## Measured figures

Every line below is the runner's own final summary line, read from a redirected file, never from
a piped exit code.

| Figure | Pre-registered | Measured |
|---|---|---|
| `tests/test_demo1a_profile_approval_gate.py` RED | `3 failed, 48 passed` | `3 failed, 48 passed in 64.72s (0:01:04)` |
| the same, green | `51 passed` | `51 passed in 61.96s (0:01:01)` |
| `tests/test_demo1a_profile_checkpoint_record.py` | `16 passed` | `16 passed in 1.07s` |
| `tests/test_demo1a_profile_conditions.py` RED | `3 failed, 40 passed` | `3 failed, 40 passed in 32.43s` |
| the same, green | `43 passed` | `43 passed in 31.81s` |
| `tests/test_demo1a_profile_records.py` | `17 passed` | `17 passed in 23.12s` |
| DEMO-0 regression, after Task 1 | `1133 passed` | `1133 passed in 1850.24s (0:30:50)` |
| DEMO-0 regression, after Task 2 | `1133 passed` | `1133 passed in 1813.77s (0:30:13)` |
| `tests/test_demo1a_*.py` glob | `1136 passed` across 30 files | `1136 passed in 1180.66s (0:19:40)`, 30 files |
| `tests/test_lint_line_length_regression.py` | `1 failed, 7 passed` (carried debt) | `1 failed, 7 passed`, `arrived:` naming only `src/hayes_verify/demo1a_reconciliation.py`, `left:` empty |
| threat-row audit | `(6, [])` | `(6, [])`, `EXIT=0` |
| porcelain at each task boundary | 265 | 265, byte-identical to the start-of-plan capture |

Override 13 had nothing to record: no measured figure diverged from its pre-registration.

## A caller sweep, not a green run

Waves 9-11's lesson, applied: an `ast` sweep over every `.py` file in `src/` and `tests/` for the
names whose behaviour changed, matching on the call node's function name so a module-qualified
call is seen. Thirteen names, forty-three call sites, all accounted for. `ems_facts` has exactly
one production call site (`condition_map_at_confirmed_pin`), fed by `_ems_sources_at_confirmed_pin`
whose four sources are asserted admitted at the pin; `applicability_fact` has one
(`candidate_record`); `approved_profile_from_candidate` has none outside the test tree, and every
test call but this plan's three synthetic ones passes the committed candidate. A `git grep`
outside `src/` and `tests/` found only planning documents.

## Threat Flags

None. This plan added no network endpoint, no auth path, no file-access pattern and no schema
change. Both changes are refusal paths inside existing pure functions, and the only new trust
boundary crossing -- the candidate record handed to the builder -- is the one the plan's threat
register already names (T-23-98, T-23-99) and the one this plan narrows.

## What this plan did not do

Under override 40 this plan closed WR-02 and WR-03 and nothing else. IN-02, IN-03, IN-05 and IN-07
remain recorded as information and deliberately unclosed. `23-CHECKPOINT-PROFILE-REVIEW.md` was
not read, not written and not re-ruled; no developer ruling was authored, inferred or recorded.
`.planning/STATE.md`, `.planning/ROADMAP.md` and `.planning/REQUIREMENTS.md` were not edited and
no tracking helper was called.
