# Phase 19: Outputs, Tooling Guarantees & the Terminal Gate - Research

**Researched:** 2026-09-13
**Domain:** Report/summary generation over already-closed reconciliation artifacts; deterministic,
fail-closed Python tooling; a terminal governance gate record that must not contain a ruling.
**Confidence:** HIGH for everything measured directly from the tree this session (see per-claim
tags); MEDIUM/LOW is called out explicitly where the plan will need a fresh developer decision.

Every figure below was measured this session with `./.venv/Scripts/python.exe`, `git`, or by
reading a source file in full — the command or file is named beside each figure. Nothing is
carried over from 19-CONTEXT.md without being re-checked; where re-checking confirmed
19-CONTEXT.md's numbers exactly, that is stated. Where it did not (one item), the drift is
reported as a finding, not silently reconciled.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

D19-01 through D19-39 in `19-CONTEXT.md` are all locked developer decisions. They are not
reproduced verbatim here (that would triple the length of this document with no new information);
instead this research is organized to answer, for each decision, "what does the tree actually look
like today, and what exact symbol/path/count does the planner write into a task." Read
`19-CONTEXT.md` directly for the decisions themselves — this document assumes it, and cites D19-NN
by number throughout. The headline locked shape:

- **OUT-01/D19-14/D19-16:** report at `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md`
  (spec path, no deviation note needed); `generated/demo/` carries 7 JSON files total (5 spec-named
  + 2 unnamed-by-spec, all inventoried in one report subsection).
- **OUT-02/D19-01..05:** generated skeleton + authored narrative in a separate versioned source,
  merged at build; per-claim inline citation tokens; two independent checks (claim-resolution,
  numeral-outside-generated-block); § 13 item 13 is the empty set stated plainly.
- **OUT-03/D19-19:** per-key provenance map, not a sentinel sweep — because the spec's own
  template defaults (`0`, `[]`, `false`) are legitimate measured values here.
- **OUT-04/D19-06..13, D19-30..35:** READY predicate is § 17's literal conditions only;
  inputs-complete is a load-time refusal; predicate proven non-inert by mutation kill;
  `BLOCKING_REASON` is a pinned precedence constant; the five counters use a three-rung evidence
  ladder; the gate record's no-ruling guard is structure (schema) + content (vocabulary sweep); a
  labelled `RECOMMENDATION_PREPARED` field is permitted; the summary's three list keys are **two
  disjoint partition lists plus one cross-cutting list**, not a three-way partition.
- **TEST-01/D19-22..25:** equivalence modulo a declared volatile-field allowlist (not byte
  identity); non-vacuity by both `PYTHONHASHSEED` variation and a deliberately-unsorted RED
  control; one pinned ordering rule enforced by a generic walker.
- **TEST-02/D19-26..29:** four arms × per-input, re-proven against Phase 19's own new assembler;
  every cited prior test's adequacy is separately audited in writing; RED observations go in a
  dedicated phase artifact.
- **TEST-03/D19-36..39:** baseline = passed ≥ 1305 AND failures ⊆ the two named accepted node IDs;
  Phase 17's third failure is an environment precondition, not a residual member; exactly one
  full-suite run at the gate; node-ID survival + git-diff-additions-only, both required.

### Claude's Discretion

Verbatim from `19-CONTEXT.md`:

- Module split — one module producing both summary and report, or a summary-builder and a
  report-generator as separate modules.
- Exact key names and token vocabularies, within D19-21's shape and D19-32's declared mapping.
- The provenance namespace key name (D19-21) and the claim-citation token format (D19-03).
- Schema placement and file names under `schemas/`, following the `demo0_authority_record`
  precedent.
- The narrative source file's format and location (D19-02).
- The exact ranking inside D19-09's precedence constant — that it is a single pinned, ordered
  constant is decided; its ordering is the planner's.
- Whether the state→list mapping (D19-32) lives in data or in Python source — subject to the
  discovery-token hazard (see Hazards below).
- Whether the report's `docs/demo/` directory carries anything besides the report.

### Deferred Ideas (OUT OF SCOPE)

Verbatim from `19-CONTEXT.md`:

- A nearest-miss ranking of controls (D19-05) — declined.
- A fourth summary list for machine-ready-but-ineligible controls (D19-34) — declined.
- Closing the two permanently-red tests to reach a literal 0-failed baseline (D19-36) — declined.
- Ruling on the DEMO-0 reconciliation review; closing the integration gap; correcting any runtime
  gap; publishing the untracked candidate set; sweeping v2.1's carried debt — all standing
  exclusions, restated in 19-CONTEXT.md so the planner does not drift into them.

</user_constraints>

## Project Constraints (from CLAUDE.md)

- **Threat models:** every `mitigate` row in `19-SECURITY.md` must name an executable check (test
  function, schema constraint, named command) or carry `accept` with a rationale. A gate the plan
  describes but does not create must be built by a task in the same plan, and the Mitigation Plan
  cell must say which task.
- **Human checkpoints:** never agent-authored, never auto-approvable, a partial ruling closes only
  the part ruled on. OUT-04's `NEXT_GATE` record must say "reached and not performed" — this is
  the same rule the phase's own success criteria already encode, not an additional constraint.
- **Never re-open a genuinely-performed checkpoint:** the Phase 2 `02-06-SUMMARY.md` § Task 2
  record is off-limits; Phase 19 has no reason to touch it and should not.
- **Interpreter binding:** `./.venv/Scripts/python.exe` only, verified this session
  (`./.venv/Scripts/python.exe --version` → `Python 3.12.10`). Every command in this document was
  run through it.
- **Protected worktree:** no `git clean`/`reset`/`stash`/`checkout --`/`restore`, no `ruff check
  --fix`, no repo-wide `ruff check src tests`. This research session made zero writes inside the
  repository; the one scratch artifact (a `git archive` tarball for the TEST-03 mechanism check)
  was written to the session scratchpad directory outside the repo.
- **Scope:** no live run, evidence acquisition, result persistence, GitHub App use, workflow
  dispatch, push, merge, or binding activation — unchanged, and nothing in this research required
  any of them.
- **Line-ending hazard on `.planning/ROADMAP.md` / `.planning/REQUIREMENTS.md`:** D19-18's two edits
  must be verified byte-for-byte in Python before/after, not via `awk`/`sed`/`cmp`/`git diff`.
- **Commit hygiene:** any Phase 19 commit must pass explicit `--files`, never an argument-less
  `--files` sweep.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| OUT-01 | Four artifacts exist at spec paths or documented convention paths | § "Artifact inventory," confirms 7 files exist in `generated/demo/`, `docs/demo/` absent; D19-14/16 already resolve the path question |
| OUT-02 | Report carries all 15 § 13 sections, every quantitative claim cites its source | § "Fifteen report sections mapped to sources" below gives the per-section data source and narrative-vs-generated split |
| OUT-03 | `demo_0_summary.json` carries every § 13 key from measured values, no template default survives | § "Section-13 summary key provenance map" gives, for every key, the exact artifact path + JSON pointer or command that supplies it today |
| OUT-04 | Terminal state recorded honestly; `NEXT_GATE` reached and not performed | § "The predicate, the counters, and the gate record" — re-measures all five counters and the READY/BLOCKED predicate against the live tree |
| TEST-01 | Deterministic, order-independent output | § "Determinism (TEST-01)" — reuses `test_two_builds_are_identical` precedent; names the walker pattern for D19-25 |
| TEST-02 | Fail-closed on malformed/missing inputs, each arm observed RED first | § "Reusable code" — the `...RefusedError` precedent (`ControlSupportMatrixRefusedError`, `ComponentReuseMatrixRefusedError`) Phase 19's own assembler should copy |
| TEST-03 | Nothing existing weakened; suite no smaller/less green than v2.1 baseline | § "Baseline and node-ID survival (TEST-03)" — confirms the v2.1 tag, the accepted residual, and a read-only node-ID collection mechanism |
| AUTH-01 | Both repo identities recorded, resolved from Git, EMS branch/tag/dirty-count included | § "AUTH-01 re-measurement" — live re-run of `demo0_git_reader.resolve_repository_identity` against both repos this session |

</phase_requirements>

## Summary

Phase 19 is almost entirely an **assembly and honesty-proving** phase, not a discovery phase: every
fact it needs to report already exists in six upstream JSON artifacts (Phases 15–18) plus two live
git reads (this repo, `../ems`). The phase's actual engineering content is (a) a report/summary
builder that is itself proven correct — deterministic, fail-closed, non-vacuous by mutation — and
(b) a terminal gate record proven **not** to contain an agent's ruling. Nothing computed by this
phase should be new domain logic; every number in `demo_0_summary.json` and every table cell in the
report should trace to a `read_text()`/`json.load()` of a named path or a named git command, per
D19-03's citation-token design and D19-19's per-key provenance-map test.

This session re-measured every quantitative claim 19-CONTEXT.md carried forward from 2026-09-12 and
found **all of them still correct** except one environment-state detail (see Finding 1 below,
`.pytest-temp-verifier/` no longer exists). The control-support matrix partition counts (41/35/4,
5/75, the EMS-CTRL-001 overlap), the `--manifest-check` result, the tracked-closure byte-identity
result, and the EMS sibling repository's live git state (branch, tag, dirty-path count, zero drift
from the pinned commit) were all re-derived directly and confirmed.

**Primary recommendation:** Build one (or two, per the planner's discretion on module split)
`demo0_*` module(s) that (1) load all seven upstream `generated/demo/*.json` artifacts through a
`load_*` function that raises a `...RefusedError` on any malformed/missing/schema-invalid input
(copying `ControlSupportMatrixRefusedError`'s shape exactly — this is D19-07's load-time refusal),
(2) derive every summary key and report section purely from those loaded facts plus two fresh
`demo0_git_reader` calls (this repo's HEAD/branch, `../ems`'s full identity), (3) write the report
by merging a generated skeleton with an authored narrative source (D19-01/D19-02), and (4) prove
all of the above with the same `apply_mutant`/`Mutant`-dataclass mutation-kill harness shape every
prior `demo0_*` phase has used. No new third-party package is needed.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Load & validate 7 upstream `generated/demo/*.json` artifacts | Backend / tooling (pure Python, `src/hayes_verify/demo0_*.py`) | — | Same tier every prior `demo0_*` builder occupies; no UI, no server |
| Live git identity resolution (this repo + `../ems`) | Backend / tooling, via `demo0_git_reader` | — | Sanctioned subprocess route; must not be reimplemented |
| Report generation (Markdown) | Backend / tooling (generator) + a narrative data source | — | D19-02: generator merges skeleton + narrative, writes a build output |
| Summary generation (`demo_0_summary.json`) | Backend / tooling | — | Pure derivation from loaded facts; D19-19's provenance map lives beside it |
| Determinism / fail-closed / mutation-kill tests | Test tier (`tests/test_demo0_*.py`) | — | Mirrors the existing `demo0_*` test-file naming convention |
| Terminal gate record (`NEXT_GATE`, `DEMO_0_STATUS`) | Backend / tooling, schema-constrained | Human (never performed by this phase) | D19-12: schema + content sweep is the *only* enforcement; the human act itself is out of scope |
| Node-ID survival check (TEST-03) | Test tier, read-only against a `git archive`d `v2.1` extraction | — | Must never touch the working tree; verified this session (see below) |

## Section-13 summary key provenance map (Research need #1)

Every key `demo_0_summary.json`'s § 13 template names, with the artifact + JSON pointer or command
that supplies it **today**, verified this session with `./.venv/Scripts/python.exe`. Where the spec's
template default (`""`, `0`, `[]`, `false`) coincides with the live measured value, that is called
out per D19-19 — it is not evidence of non-population, it is the honest answer.

| § 13 key | Source | Live value measured this session | Notes |
|---|---|---|---|
| `demo_profile_status` | Derived — § 17 predicate over `control_population==80` + 5 zero counters (D19-06) | `READY_FOR_SPECIFICATION` (all § 17 conditions currently hold) | Computed by Phase 19's own predicate function, never copied from an upstream field |
| `ems_commit` | `demo0_git_reader.resolve_head_commit(repository_root=Path("../ems"))` — live, re-measured at build time (D19-20) | `62a8955dc28d9458cd1167fad314926e057c31fc` | [VERIFIED: ran this session — see AUTH-01 section] |
| `hayes_verify_commit` | `demo0_git_reader.resolve_head_commit(repository_root=Path("."))` — live | `6569e67b29def0a6271e1f1f4fc26f083097c778` | [VERIFIED: ran this session]; note `demo_0_authority_record.json`'s own `hayes_verify.commit` field is stale (`f2a9d1a68401e5f8b15fa8a62d3a42082ef16566`, Phase 15 build time) — Phase 19 must re-measure, not copy that field |
| `control_population` | `generated/demo/demo_0_control_support_matrix.json#/validation/DISCOVERED_CONTROL_COUNT` | `80` | [VERIFIED: read this session] |
| `machine_ready_count` | `generated/demo/demo_0_control_support_matrix.json#/derived_counts/machine_ready_count` | `0` | [VERIFIED] |
| `demo_eligible_count` | `.../derived_counts/demo_eligible_count` | `0` | [VERIFIED] |
| `demo_eligible_control_ids` | `.../derived_counts/demo_eligible_control_ids` | `[]` | [VERIFIED] |
| `human_review_control_ids` | Derived from `.../rows[*].requires_human_review == "HUMAN_REVIEW_REQUIRED"` (D19-30 — the § 12 field, not `machine_support_state`) | 5 IDs: `EMS-CTRL-001, EMS-CTRL-007, EMS-CTRL-024, EMS-CTRL-051, EMS-CTRL-054` | [VERIFIED: re-derived this session, see partition re-measurement below] |
| `unsupported_for_demo` | Derived from `.../rows[*].machine_support_state in {UNSUPPORTED, AUTHORITY_GAP}` (D19-31) | 76 IDs (41 `UNSUPPORTED` + 35 `AUTHORITY_GAP`) | [VERIFIED: counts re-derived] |
| `reusable_aa4_components` | `generated/demo/demo_0_component_reuse_matrix.json#/components` filtered to `classification in {REUSE_AS_IS, GENERALIZE}` (a mapping the planner must declare; spec leaves the exact filter to this phase) | 5 candidates: 3 `REUSE_AS_IS` + 2 `GENERALIZE` of 14 total | [VERIFIED: counted this session]; **no existing key names this filter — the planner must pick and test it (see Open Questions)** |
| `runtime_gaps_to_close` | `generated/demo/demo_0_runtime_gap_matrix.json#/gaps` filtered to non-`RESOLVED` status | 2 of 3 gaps (`PARTIALLY_RESOLVED` × 2, `RESOLVED` × 1) | [VERIFIED: counted this session] |
| `generic_cli_demo_ready` | `generated/demo/demo_0_execution_path_reconciliation.json#/generic_cli_demo_ready` | `false` | [VERIFIED] |
| `external_target_class` | `generated/demo/demo_0_external_target_criteria.json#/external_target_class` | `BLOCKED` | [VERIFIED] |
| `next_specifications` | Static, from spec § 18's nine-item list — the spec's own text, not measured from a repository fact | The nine literal spec § 18 items | Not a "measured value" in the same sense as the others; the provenance entry should cite the spec section itself, not a repo path |

**No key has zero available source.** Every § 13 key resolves to either a live git call, a JSON
pointer into an already-closed-phase artifact, or (for `next_specifications`) the spec text itself.
The one key needing a planner-declared filter rule (`reusable_aa4_components`) is flagged above and
in Open Questions.

### The § 17 completion block and the five counters — evidence ladder (D19-10)

| Field | Rung reached | Enforcing check / command | Live value |
|---|---|---|---|
| `DEMO_0_STATUS` | 1 (derived predicate) | New Phase 19 predicate function, mutation-killed per D19-08 | `READY_FOR_SPECIFICATION` |
| `CONTROL_POPULATION` | 1 (existing test) | `demo_0_control_support_matrix.json#/validation` — already computed by Phase 16, re-validated against `schemas/demo0_control_support_matrix.schema.json` | `80_OF_80` |
| `SOURCE_CONTROL_SEMANTICS_CHANGED` | 1 (existing enforcing checks, re-run) | (a) `compare_tracked_closure_to_baseline` via `build_execution_path_reconciliation(repository_root=...)` — re-run this session, all 7 tracked files `BYTE_IDENTICAL` at current HEAD `6569e67b29`; (b) `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check` — re-run this session, `status: MATCH`, 0 added/changed/removed | `0` — [VERIFIED: both re-run this session, see below] |
| `LIVE_ASSESSMENTS_EXECUTED` | 3 (`UNRESOLVED`-class, per D15-11, unless the planner can name a rung-1/2 check) | No existing test asserts "zero assessments were executed" as a repository fact — this is an absence-of-activity claim about the whole milestone's conduct, not a property any single test checks | Candidate command: a grep-shaped absence over `generated/` for any AA4/assessment-result-shaped artifact newer than the milestone start commit — **not yet built; planner decision needed, see Open Questions** |
| `EXTERNAL_REPOSITORIES_MODIFIED` | 2 (command over repository facts) | `demo0_external_target_criteria.json#/no_contact` already carries three named check citations (`import_closure_check`, `netblock_command`, `git_verb_allowlist_check`); TGT-01's own check proves nothing external was contacted | `0` |
| `PUSHES` | 2 (command over repository facts) | `git reflog show origin/<branch> --since=<milestone-start>` or equivalent — **not yet run this session** (would require enumerating remote refs; low risk, cheap to add as a Phase 19 task) | Expected `0`; not yet measured — mark `UNRESOLVED` unless the planner adds this check |
| `MERGES` | 2 (command over repository facts) | `git log --merges <milestone-start>..HEAD -- .` — **not yet run this session** | Expected `0`; same caveat as `PUSHES` |
| `NEXT_GATE` | 1 (structural, D19-12) | Schema `additionalProperties: false` + ruling-vocabulary sweep test, both new to Phase 19 | `HUMAN_DEMO_0_RECONCILIATION_REVIEW`, recorded reached-not-performed |

**Finding.** `LIVE_ASSESSMENTS_EXECUTED`, `PUSHES`, and `MERGES` do not yet have an existing rung-1
or rung-2 check the way `SOURCE_CONTROL_SEMANTICS_CHANGED` and `EXTERNAL_REPOSITORIES_MODIFIED` do.
Per D19-10's own instruction ("failing both, record D15-11's `UNRESOLVED`"), Phase 19 should either
(a) add a cheap rung-2 command-based check for each (a `git log --merges` / `git reflog` read is
inexpensive and read-only), or (b) record `UNRESOLVED` honestly for whichever it does not build a
check for. Given the low cost of (a), the plan should build all three; leaving any at `UNRESOLVED`
when a one-line git command would supply rung 2 is avoidable debt this phase should not create.

## Fifteen § 13 report sections mapped to sources (Research need #2)

| § | Section | Data source | Generated or authored? |
|---|---|---|---|
| 1 | Repository identities | Live `demo0_git_reader` reads (both repos) | Generated |
| 2 | Authority sources | `demo_0_authority_record.json#/source_ledger`, `#/ems` | Generated |
| 3 | Current architecture | `demo_0_authority_record.json#/component_inventory` (17 components) | Generated table + a short authored orientation paragraph (no digits, per D19-01) |
| 4 | 80-control reconciliation summary | `demo_0_control_support_matrix.json#/validation`, `#/derived_counts` | Generated |
| 5 | Machine-ready/demo-eligible controls | `.../derived_counts.machine_ready_count`, `.demo_eligible_control_ids` (both `0`/`[]` today) | Generated |
| 6 | Partial/unsupported controls | `.../rows` filtered to `UNSUPPORTED` (41) / `AUTHORITY_GAP` (35), **the 41/35 split preserved per D19-31** | Generated |
| 7 | Human-review controls | `.../rows[*].requires_human_review` (5 IDs) **and** the `HUMAN_REVIEW_REQUIRED` machine-state projection (4 IDs), with the EMS-CTRL-001 discrepancy named (D19-35) | Generated |
| 8 | Runtime evidence requirements | `.../rows[*].requires_runtime_evidence` (all 80 `RUNTIME_EVIDENCE_UNDETERMINED` today) | Generated |
| 9 | Generic CLI suitability | `demo_0_execution_path_reconciliation.json#/answers`, `#/generic_cli_demo_ready` | Generated |
| 10 | AA4 reuse analysis | `demo_0_component_reuse_matrix.json#/components` (14 rows) | Generated |
| 11 | Runtime gap status | `demo_0_runtime_gap_matrix.json#/gaps` (3 rows) | Generated |
| 12 | External-target criteria | `demo_0_external_target_criteria.json#/criteria`, `#/candidates`, `#/external_target_class` | Generated |
| 13 | Recommended demo control profile | **The empty set, stated plainly** (D19-05) — no ranking, no nearest-miss list | Authored narrative block, but the *content* is dictated by D19-05 (no digits beyond "0 of 80", which is itself a generated citation) |
| 14 | Blockers | Derived from every row's `blocking_reason` plus the § 17 `BLOCKING_REASON` field if `BLOCKED` | Generated |
| 15 | Next specifications | Spec § 18's nine literal items | Authored (static spec text, not measured) — but should still carry a citation to the spec section, per D19-03's "the exact command" alternative to a JSON pointer |

Sections 1–12 and 14 are pure data-to-prose generation from the seven artifacts plus two live git
reads — no judgement content. Sections 13 and 15 are the two sections D19-01 explicitly calls out
as wanting authored judgement; D19-05 already pins section 13's content (the empty set, stated
plainly, no ranking) so even that "authored" section has almost no discretion left in it. Section 3
(current architecture) is the only place a short orientating paragraph plausibly earns its place
alongside a generated component table.

## Re-measurement of the partition facts (Research need #3)

Read this session from `generated/demo/demo_0_control_support_matrix.json` via
`./.venv/Scripts/python.exe -c "..."` (`Counter` over all 80 rows):

```
machine_support_state: UNSUPPORTED 41, AUTHORITY_GAP 35, HUMAN_REVIEW_REQUIRED 4
                       (EVALUATOR_GAP, COLLECTOR_GAP, RUNTIME_ROUTE_GAP, DETECTOR_QUALITY_GAP,
                        PARTIAL, MACHINE_READY all at 0)
requires_human_review (§ 12 field): HUMAN_REVIEW_REQUIRED 5, HUMAN_REVIEW_REQUIREMENT_UNDETERMINED 75
demo_eligible: false × 80
```

**All counts match 19-CONTEXT.md's 2026-09-12 measurement exactly — no drift.** [VERIFIED:
`generated/demo/demo_0_control_support_matrix.json`, read this session]

**The 4-vs-5 overlap, named by control ID** (re-derived this session, not merely counted): the five
rows with `requires_human_review == "HUMAN_REVIEW_REQUIRED"` are `EMS-CTRL-001`, `EMS-CTRL-007`,
`EMS-CTRL-024`, `EMS-CTRL-051`, `EMS-CTRL-054`. Of these, **`EMS-CTRL-007`, `EMS-CTRL-024`,
`EMS-CTRL-051`, `EMS-CTRL-054`** carry `machine_support_state == "HUMAN_REVIEW_REQUIRED"` (the 4),
and **`EMS-CTRL-001`** is the one that differs — its `machine_support_state` is `AUTHORITY_GAP`.
This confirms D19-35's "one control that differs" is exactly `EMS-CTRL-001`, and it should be named
in the report by ID rather than left as an abstract "1 row differs" statement.

## The predicate, the counters, and the gate record — measured today

### SOURCE_CONTROL_SEMANTICS_CHANGED, re-run this session

**Tracked-closure byte identity** (D17-02/D19-11), via
`hayes_verify.demo0_execution_path_reconciliation.build_execution_path_reconciliation(repository_root=Path("."))`
called directly in-process:

```
states seen across all 7 tracked files: {'BYTE_IDENTICAL'}
hayes_verify_commit at call time: 6569e67b29def0a6271e1f1f4fc26f083097c778
```

The 7 files compared (`src/hayes_verify/__init__.py`, `cli.py`, `collectors.py`, `contracts.py`,
`evaluators.py`, `orchestration.py`, `provenance.py`) are unchanged since the pinned baseline commit
`85ddb92825ec5f6484c425fdd9d34ec68057b6d9` — which **is the `v2.1` tag's commit** (confirmed:
`git rev-list -n1 v2.1` → the same hash; `BASELINE_COMMIT` constant at
`src/hayes_verify/demo0_execution_path_reconciliation.py:75` is literally this hash).

**`--manifest-check`, re-run this session**:

```
./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check
{"added": [], "changed": [], "checked_at_head_commit": "6569e67b29def0a6271e1f1f4fc26f083097c778",
 "file_count_now": 11, "file_count_recorded": 11, "removed": [], "status": "MATCH", ...}
```

Both checks — the two D19-11 names — agree: **0 semantic changes, both re-run and confirmed live
this session**, not merely cited from the Phase 17 build. [VERIFIED: both commands/functions run
this session against current HEAD `6569e67b29`]

### AUTH-01 re-measurement (D19-20)

Live call this session, `demo0_git_reader.resolve_repository_identity(repository_root=Path("../ems").resolve(), recorded_pin="62a8955dc28d9458cd1167fad314926e057c31fc")`:

```json
{
  "commit": "62a8955dc28d9458cd1167fad314926e057c31fc",
  "branch": "feature/ems-aa3-archive-applicability-authority",
  "latest_tag": "ems-v0.6.0-wave2c",
  "tag_command": "git describe --tags --abbrev=0",
  "dirty_path_count_raw": 116,
  "dirty_path_count_filtered": 108,
  "commit_drift_from_pin": false,
  "provider_error": null
}
```

This is **identical** to `demo_0_authority_record.json#/ems`'s Phase-15-time snapshot (same commit,
branch, tag, and both dirty-path counts) — [VERIFIED: this session's live read against `../ems`,
compared byte-for-byte against the committed artifact's `ems` block]. **No divergence to flag
today.** Hayes-side identity, also re-measured live: commit `6569e67b29def0a6271e1f1f4fc26f083097c778`,
branch `planning/aa4-d8-milestone` — matches the gitStatus snapshot the orchestrator supplied.

D19-20's "resolve, record, flag; never refuse" shape means Phase 19's builder must call
`resolve_repository_identity` fresh at its own build time (not reuse this session's numbers, which
will be stale the moment a new commit lands on either side) and record both the fresh reading and
Phase 15's pinned `authority_record.json` values side by side, flagging any difference.

### TEST-03 baseline and accepted residual — re-confirmed

- **v2.1 close baseline:** 1305 passed, 0 failed, 412.12s — `13.1-02-SUMMARY.md` [CITED: not
  re-run, per D19-17-style closed-phase-boundary discipline; this baseline is historical record].
- **Most recent full suite, gap-closure round, `18-CLOSE-MEASUREMENTS.md` § F**, commit
  `f03730b947`: `3 failed, 2129 passed in 761.23s` (`.planning/phases/18-.../18-CLOSE-MEASUREMENTS.md`,
  read this session). `.planning/STATE.md` line 46 additionally records a *later* gap-closure full
  suite, also at `f03730b947`, of `3 failed, 2155 passed` (26 more tests collected than the
  `18-CLOSE-MEASUREMENTS.md` run, from gap-closure plans 18-08/18-09 adding tests) — both are
  genuine measurements at different points in the same close, not a contradiction.
- **Two commits since** (`5cffdee4f8`, `1ce3c6fdbe`, both visible in the supplied git log) each
  added one test (GC-WR-01, GC-WR-02 fixes) per their commit messages — so the next full-suite run
  should collect at least 2157, not 2155.
- **Accepted residual, node for node — verified this session**: `16-MATRIX-DECISIONS.md` § 11
  names exactly:
  - `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
  - `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

  `18-CLOSE-MEASUREMENTS.md` § F's three `FAILED` lines are **exactly these two, plus**
  `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
  — confirmed node-for-node this session by reading both files directly. D19-36/D19-37's reading
  (two accepted, one environment-precondition) is internally consistent with both source documents.

**Finding 1 — environment-precondition drift since 19-CONTEXT.md was gathered.**
19-CONTEXT.md (2026-09-12) states `.pytest-temp-verifier/` and `.pytest-temp-18/` both currently
exist, so D19-37's precondition does not hold. **Re-measured this session** (`find . -maxdepth 1
-iname ".pytest-temp*"` from the repository root):

```
./.pytest-temp        (gitignored — .gitignore:9 — created by any run without an explicit --basetemp)
./.pytest-temp-18     (untracked, not ignored)
```

`.pytest-temp-verifier/` **no longer exists**. Only `.pytest-temp-18/` remains as a stray untracked
directory from Phase 18's own gate run. `.pytest-temp` itself is gitignored and is expected debris
from any pytest invocation that omits `--basetemp`; it is not evidence of a *concurrent* run. Zero
python processes were running at measurement time (`tasklist | grep -ic python` → `0`). **This
narrows, but does not close, D19-37's precondition**: only one stray directory (`.pytest-temp-18/`)
needs addressing before the qualifying full-suite run, not two. Removing it is still a destructive
act on a path this phase did not create and needs the same developer decision 19-CONTEXT.md already
flagged as unresolved — this research does not resolve it (see Open Questions).

### Read-only node-ID collection mechanism (Research need #6)

The `v2.1` tag exists and is annotated: `git cat-file -t v2.1` → `tag`; `git rev-list -n1 v2.1` →
`85ddb92825ec5f6484c425fdd9d34ec68057b6d9`; `git show v2.1 --no-patch --format="%H %ci %s"` →
`85ddb92825ec5f6484c425fdd9d34ec68057b6d9 2026-09-09 19:44:15 -0400 v2.1 Maintenance/Cleanup`. This
is the same commit `demo0_execution_path_reconciliation.BASELINE_COMMIT` already pins.

**Verified this session, read-only, no checkout of any kind:**

```bash
git archive v2.1 --format=tar -o <scratchpad>/v21.tar -- tests/
```

exited 0 and produced a 2.3 MB tarball containing the `tests/` tree as it existed at `v2.1`,
extracted into the session scratchpad (outside the repository) with `tar -xf`. This is a pure
`git archive` read against an annotated tag object — it does not touch the working tree, the index,
or `HEAD`, and requires no `git checkout`/`worktree add`/`stash`. **This is the mechanism to
recommend**: `git archive v2.1 -- tests/ | tar -x -C <scratch-dir>`, then run
`./.venv/Scripts/python.exe -m pytest --collect-only -q <scratch-dir>/tests` to obtain the node-ID
list, and diff it (as a set) against a fresh `--collect-only` over the live `tests/` directory,
asserting the `v2.1` set is a subset of the live set (a deleted/renamed test is caught the moment
its node ID is missing from the live collection).

**Not verified this session:** whether `--collect-only` actually succeeds against the extracted
tree (it needs to import `hayes_verify`, which will resolve to the *currently installed* editable
package, not a `v2.1`-pinned one — this is fine for node-ID collection, since collection only needs
each test module to import without error, and the currently-installed package is a superset of
`v2.1`'s public API). This session did not run that `--collect-only` step, to avoid an
uncontrolled-size pytest collection command outside the "handful of files" guidance. **The planner
should treat this as a one-task spike** (Wave 0) to confirm collection succeeds before relying on
it as TEST-03's enforcing mechanism.

## Reusable code, exact signatures (Research need #4)

All signatures below were read from source this session (`Read` tool, not `grep`).

### `demo0_git_reader.py` (`src/hayes_verify/demo0_git_reader.py`)

```python
def resolve_head_commit(*, repository_root: Path) -> dict:      # {"commit": str|None, "provider_error": str|None}
def resolve_branch(*, repository_root: Path) -> dict:            # {"branch": str|None, "provider_error": str|None}
def resolve_latest_tag(*, repository_root: Path) -> dict:        # {"latest_tag": str|None, "tag_command": str, "provider_error": str|None}
def resolve_dirty_paths(*, repository_root: Path) -> dict:       # dirty_path_count_raw/_filtered, filtered_path_patterns, ...
def resolve_repository_identity(*, repository_root: Path, recorded_pin: str | None = None) -> dict
    # composes all four above + recorded_pin + commit_drift_from_pin (None until both sides measured)
```

`ALLOWED_GIT_VERBS = frozenset({"status", "describe", "rev-parse", "cat-file", "ls-files",
"check-ignore"})` — a fixed six-verb allowlist; no `fetch`/`clone`/`ls-remote`/`pull`/`push`. Every
call forces `GIT_OPTIONAL_LOCKS=0` and `--no-optional-locks` (so even `status` cannot write
`.git/index`), rebuilds the child environment from an explicit allowlist (closing `GIT_DIR`/
`GIT_WORK_TREE` injection), and passes `GIT_CONFIG_OVERRIDES` ahead of the verb. This is **the only
sanctioned route to read `../ems`** — AUTH-01's re-measurement must go through it, never a bare
`subprocess.run(["git", ...])`.

`RECORDED_EMS_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"` — the constant used as
`recorded_pin` in this module's own tests; Phase 19's summary builder should either import this
constant or read the equivalent pin from `PROJECT.md`/`demo_0_authority_record.json` — **do not
hand-type the hex string a second time** (a transcription is exactly the class of error AUTH-01
exists to prevent).

### `demo0_execution_path_reconciliation.py`

```python
def check_evaluator_code_manifest(*, manifest_path: Path, repository_root: Path) -> dict
    # the named D17-03 command; raises EvaluatorCodeManifestRefusedError if the manifest itself
    # is untracked/modified. CLI: --manifest-check
def compare_manifest_to_tree(manifest: dict, *, repository_root: Path) -> dict
    # pure, no git calls; refuses on key-shape mismatch before comparing bytes
def compare_tracked_closure_to_baseline(paths: tuple[str, ...], *, repository_root: Path,
                                         baseline_commit: str = BASELINE_COMMIT) -> list[dict]
BASELINE_COMMIT: Final[str] = "85ddb92825ec5f6484c425fdd9d34ec68057b6d9"   # == the v2.1 tag's commit
```

Both are re-runnable today with no argument changes — confirmed this session (see above). The CLI
entry point is `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation
--manifest-check`; the Python-level function calls used above avoid a subprocess round-trip when
Phase 19's own builder wants the result in-process.

### `demo0_external_target_criteria.py`

```python
def _walk_json_strings(node: object, path: str):     # generator, yields (json_path, value) for every string leaf
def name_confinement_violations(record: dict) -> list[str]
```

This recursive walker is the direct precedent for **both** D19-12's ruling-vocabulary sweep (walk
every string in the gate record, flag any hit against `{"approved", "rejected", "accepted",
"ruled", "signed-off", ...}`) and D19-25's ordering walker (walk every array, assert sorted-by-key).
Copy the walk shape (dict/list recursion, JSON-path-string accumulation), not the specific
`name_confinement_violations` predicate.

### `...RefusedError` precedent (D19-07's load-time refusal shape)

`src/hayes_verify/demo0_control_support_matrix.py`:

```python
class ControlSupportMatrixInvalidError(ValueError): ...   # raised by write_*, schema/semantic failure
class ControlSupportMatrixRefusedError(ValueError): ...   # raised by load_*, upstream input unusable

def load_authority_population(authority_record_path: Path) -> dict:
    # raises ControlSupportMatrixRefusedError, naming the offending field, for:
    #   unreadable file, invalid JSON, non-dict root, missing/wrong-shaped population_gate_result,
    #   DEMO_0_STATUS != READY_FOR_SPECIFICATION, VALIDATED_CONTROL_IDS mismatch,
    #   missing/malformed ems.resolved_commit
```

Phase 19's own `load_*` function(s) over the 7 `generated/demo/*.json` inputs should follow this
exact shape: one `...RefusedError` subclass, one `load_*` function per input class, each branch
raising with a specific, named reason string — never a bare `except Exception: pass`.

### D16-12's precedence-constant mechanism (the D19-09 mirror)

`src/hayes_verify/demo0_population_gate.py:139-152`, read this session:

```python
# ORDER IS THE PRECEDENCE ORDER: evaluate_population iterates it top to bottom and reports the
# first arm that fires. Do not reorder without re-reading the module docstring's own table.
POPULATION_BLOCKING_REASONS: Final[tuple[str, ...]] = (
    POPULATION_CATALOG_MALFORMED,
    POPULATION_CONTROLS_KEY_ABSENT,
    POPULATION_CONTROLS_LIST_EMPTY,
    POPULATION_DUPLICATE_IDS,
    POPULATION_ENDPOINT_MISSING,
    POPULATION_SHORT,
    POPULATION_LONG,
    POPULATION_ID_SET_MISMATCH,
    POPULATION_CORROBORATOR_DISAGREEMENT,
)
```

`extract_control_ids` and the arms above are checked in exactly this order, first match wins. This
is the literal mechanism D19-09 says to mirror for Phase 19's own `BLOCKING_REASON` — a single
`Final[tuple[str, ...]]` module constant, most-severe-first, walked top to bottom by the predicate
function, with a docstring warning against silent reordering.

### Mutation-kill harness shape

Every `tests/test_demo0_*_mutation_kills.py` file (confirmed by reading
`tests/test_demo0_control_support_matrix_mutation_kills.py`'s header docstring this session) uses:
a frozen `Mutant` dataclass, an `apply_mutant` context manager that swaps one module attribute via
`setattr` for the duration of one killer call, a parsed-and-pinned Markdown ledger naming each
mutant (`M<phase>-<NN>`), and killers obtained by calling the target function *at call time*
(`m.load_matrix_sources(...)`), never bound at import time — so a swapped attribute is picked up
without re-importing. Phase 19's own mutation-kill file(s) should reproduce this shape fresh, not
import it (per that file's own stated convention: "never imported... the two module surfaces share
no code").

### Schema + negative-control precedent

`schemas/demo0_runtime_gap_matrix.schema.json` (read this session): JSON Schema draft 2020-12,
`"additionalProperties": false` at the root, an explicit `"required"` array naming every top-level
key. `tests/test_demo0_runtime_gap_matrix_schema.py` (read this session): loads the schema once at
module level, runs `Draft202012Validator.check_schema(...)` at import time (so a malformed schema
fails at collection), and mutates the **committed artifact** via `copy.deepcopy` for every negative
control — never a hand-typed fixture, so a passing test proves the schema itself rejects the
mutation. D19-12's `additionalProperties: false` guard (no field a ruling could occupy) should use
this exact test shape, with the negative control being "add a `ruling` key, assert
`ValidationError`."

## Hazards (Research need #5)

### Discovery-token collision

`src/hayes_verify/demo0_component_discovery.py` (read this session, `DECLARED_COMPONENTS` tuple,
lines 190–280) matches these exact signatures against `src/hayes_verify/**/*.py`:

| Spec item | Signature kind | Exact token/symbol | Scope |
|---|---|---|---|
| 1 (CLI) | `entry_point_script` | `hayes-verify` (pyproject.toml `[project.scripts]`), confirmed `main()` defined | — |
| 2 (orchestration) | `defines_symbol` | `run_evaluation`, `imported_by="src/hayes_verify/cli.py"` | — |
| 3 (applicability) | `source_token` | `"applicability_state"` | `token_dirs=("src/hayes_verify",)`, `exclude_paths=("src/hayes_verify/orchestration.py", "src/hayes_verify/pilots/orchestration.py")` |
| 4 (evaluator registry) | `defines_symbol` | `EvaluatorRegistry` | — |
| 6 (generic collectors) | `defines_symbol` | `collect_repository_evidence` | — |

Phase 16 already hit this exactly once: `16-01-FIX-SUMMARY.md` records that this module's own
D16-15 field name briefly collided with component 3's `applicability_state` token, silently
reclassifying it. **Any Phase 19 code that types the literal string `"applicability_state"`,
defines a top-level symbol named `run_evaluation`, `EvaluatorRegistry`, or
`collect_repository_evidence`, or adds an `entry_point_script` under `[project.scripts]` risks the
same collision.** The proven guard: every prior phase's module added its own
`test_the_<module>_module_does_not_perturb_phase_fifteen_component_discovery` test (confirmed exact
function names this session: `test_matrix_module_does_not_perturb_phase_fifteen_component_discovery`,
`test_the_reuse_matrix_module_does_not_perturb_phase_fifteen_component_discovery`,
`test_the_reconciliation_module_does_not_perturb_phase_fifteen_component_discovery`,
`test_the_criteria_module_does_not_perturb_phase_fifteen_component_discovery`,
`test_the_gap_matrix_module_does_not_perturb_phase_fifteen_component_discovery`) — each calling
`demo0_component_discovery.discover_all_components(repository_root=REPO_ROOT)` and asserting the
live result equals `demo_0_authority_record.json#/component_inventory` per spec item, both `status`
and `discovered_paths`. **Phase 19's own new module(s) must add this same test, named for
whichever module stem the planner picks** (e.g.
`test_the_summary_module_does_not_perturb_phase_fifteen_component_discovery`).

### Enforced-claim gate — current count is 18, not the docstring's historical "eight"

`tests/test_portfolio_enforced_claim_gate.py` (read this session, lines 100–230):
`_SWEPT_MODULE_STEM_GLOBS = ("portfolio_*.py", "stream_*.py", "demo0_*.py")`;
`_SWEPT_MODULE_STEMS` currently lists exactly 18 stems (8 `portfolio_*`/`stream_*` + 10 `demo0_*`,
matching the 10 files `ls src/hayes_verify/demo0_*.py` returns this session).
`test_the_swept_module_surface_equals_the_declared_eight_modules` asserts `len(discovered_files) ==
18` **exactly** (an `==`, not a floor — contrast with a separate `>=` floor test elsewhere in the
same file for a different surface). **Any new `demo0_*.py` module Phase 19 adds must be added by
hand to `_SWEPT_MODULE_STEMS`, and the `== 18` literal must move to `== 19` (or `== 20` for two new
modules) in the same commit** — the test's own docstring documents this exact widening pattern for
every prior phase (17→18 was Phase 18 plan `18-03`).

### Line-length regression gate

`tests/test_lint_line_length_regression.py` (read this session, header docstring): derives its
tracked-`.py`-file surface from `git ls-files`, not a filesystem walk, and pins an exact accepted
E501 carve-out set (twelve tracked over-length lines as of Phase 12, plus a "single unsplittable
token" exemption). A ruff-clean new Phase 19 file can still fail this test if it introduces a long
line that is not one of the pinned exemptions — run this test explicitly after `ruff check` on any
new/edited file, never rely on `ruff check` alone (this is the memory-recorded pitfall
"ruff-clean-is-not-the-lint-contract").

### `pytest`'s fixed basetemp + concurrent runs

`pyproject.toml:28`: `addopts = "--basetemp=.pytest-temp"` (a single fixed default, confirmed this
session). Every prior phase's plans instead pass an explicit `--basetemp=.pytest-temp-<phase>` (and
`-full` for the phase-gate run) to avoid two sessions colliding on the same live `tmp_path` — Phase
19's tasks should do the same (`--basetemp=.pytest-temp-19`), and the phase-gate full-suite run
should use its own distinct suffix (e.g. `.pytest-temp-19-full`).

## Standard Stack

No new third-party package is needed for this phase. Every dependency Phase 19 needs is already a
project dependency, confirmed installed this session:

| Library | Version (measured) | Purpose | Why standard here |
|---|---|---|---|
| `jsonschema` | `4.26.0` (`./.venv/Scripts/python.exe -c "import jsonschema; ..."`) | Draft 2020-12 schema validation for the two new schemas (summary + report-metadata, if the planner adds one) | Every prior `demo0_*` schema uses it; no reason to diverge |
| `pytest` | `8.4.2` | Test runner | Project standard |
| stdlib `json`, `hashlib`, `pathlib`, `argparse`, `subprocess` (via `demo0_git_reader` only) | (stdlib) | Load/parse artifacts, hash bytes for provenance digests, CLI shape, git reads | Matches every prior `demo0_*` module exactly; no new import surface |

**Installation:** none required — nothing to `pip install`.

## Package Legitimacy Audit

**Not applicable.** This phase introduces no new external package. No `npm view`/`pip index
versions` check was run because there is nothing to check; the only "install" this phase performs
is adding new first-party `src/hayes_verify/demo0_*.py` modules, which are source, not packages.

## Architecture Patterns

### System Architecture Diagram

```
                         ┌─────────────────────────────────────────────┐
                         │  7 upstream generated/demo/*.json artifacts │
                         │  (Phases 15-18, already closed, read-only)  │
                         └───────────────────┬───────────────────────┘
                                              │  load_* (raises ...RefusedError
                                              │  on malformed/missing/schema-invalid)
                                              ▼
   demo0_git_reader ──────────────►  Phase 19 assembler(s)  ◄────── narrative source
   (live: this repo HEAD/branch,      (pure functions over          (authored prose,
    ../ems full identity)              loaded facts + git reads)     no digits, D19-01/02)
                                              │
                        ┌─────────────────────┼─────────────────────┐
                        ▼                                           ▼
              demo_0_summary.json                 DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md
              (§13 keys + §17 block               (15 sections: generated skeleton
               as top-level values;                + merged narrative blocks)
               provenance/digests under
               one namespaced sub-key, D19-21)
                        │                                           │
                        └─────────────────┬─────────────────────────┘
                                          ▼
                      Determinism / fail-closed / mutation-kill /
                      no-ruling-guard test suite (tests/test_demo0_*.py)
                                          │
                                          ▼
                  NEXT_GATE = HUMAN_DEMO_0_RECONCILIATION_REVIEW
                  (recorded reached-and-not-performed; human act is
                   outside this phase entirely)
```

### Recommended Project Structure

```
src/hayes_verify/
├── demo0_summary.py                      # or demo0_summary_report.py if one module (planner's discretion)
├── demo0_report.py                       # only if the planner splits summary/report (discretion)
└── demo0_review_dispositions.py          # existing precedent, not new — cited for shape only

docs/demo/                                # new directory (D19-14)
└── DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md

generated/demo/
└── demo_0_summary.json                   # new — the 8th artifact in this directory

schemas/
└── demo0_summary.schema.json             # new, following the demo0_authority_record precedent

tests/
├── test_demo0_summary.py
├── test_demo0_summary_schema.py
├── test_demo0_summary_mutation_kills.py
├── test_demo0_report.py                  # if report generation is a separate module
└── test_demo0_terminal_gate_no_ruling.py # D19-12's two-surface guard (structure + content sweep)
```

### Pattern: load-refuse-derive-write, never load-and-hope

**What:** Every prior `demo0_*` builder follows: `load_*` (raises `...RefusedError` on any unusable
input, named reason) → pure derivation functions (no I/O) → `build_*` (assembles the record) →
`write_*` (atomic tmp-file + `os.replace`, refuses to overwrite an existing output). Phase 19's
assembler(s) over 7 upstream artifacts should follow this exactly — one `load_*` per artifact class
(or one `load_*` that loads all 7 and refuses on the first unusable one), pure derivation, one
`build_*`, one `write_*`.

**When to use:** Any time a builder reads artifacts it did not itself just produce.

**Example (from `demo0_control_support_matrix.py`, read this session):**
```python
class ControlSupportMatrixRefusedError(ValueError):
    """Raised by load_authority_population when the input is unusable."""

def load_authority_population(authority_record_path: Path) -> dict:
    try:
        text = Path(authority_record_path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ControlSupportMatrixRefusedError(f"authority_record_path is unreadable: {exc}") from exc
    try:
        record = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ControlSupportMatrixRefusedError(f"authority_record_path is not valid JSON: {exc}") from exc
    # ... further shape checks, each with its own named ControlSupportMatrixRefusedError message
```

### Anti-Patterns to Avoid

- **A bare `except Exception: return default`** anywhere in a `load_*` function — this is exactly
  the "never raises ≠ fails closed" defect D19-27 names as the standing rule. Every failure mode
  needs its own named exception message.
- **Re-deriving a closed phase's output** (e.g., rebuilding the control-support matrix from EMS/Hayes
  raw sources instead of reading `demo_0_control_support_matrix.json`) — explicitly rejected by
  D19-17; consume, do not regenerate.
- **A sentinel sweep for "was this key populated"** — rejected by D19-19 because `0`, `[]`, and
  `false` are legitimate measured values here; use the per-key provenance map instead.

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---|---|---|---|
| Git identity resolution against two repositories | A new `subprocess.run(["git", ...])` call site | `demo0_git_reader`'s existing four resolver functions | Already hardened against `GIT_DIR` injection, hook execution, and index mutation; a hand-rolled call reopens all three |
| Recursive "walk every string in this JSON" | A fresh recursive walker | `demo0_external_target_criteria._walk_json_strings`'s shape, copied | Already proven correct in three prior phases; re-implementing risks missing a container type (tuple vs list) |
| JSON Schema validation with negative controls | A hand-written `assert` per field | `jsonschema.Draft202012Validator` + the `copy.deepcopy`-and-mutate-one-field test shape | Draft-2020-12 `additionalProperties: false` is exactly the enforcement D19-12 needs; hand-written asserts would need to be re-derived per field and drift from the schema |
| Mutation-kill harness | A new `apply_mutant`/`Mutant` implementation | Reproduce the existing shape fresh (per that file's own stated convention — not imported, but the *pattern* copied) | Six prior phases already found and fixed the sharp edges (module-attribute-only mutation targets, in-test synthetic non-vacuity legs) |

**Key insight:** every "don't hand-roll" item above is not a third-party-library recommendation —
it is "don't reimplement a first-party pattern this project has already hardened five times." The
risk in this specific codebase is re-deriving something Phases 15–18 already got right, not
choosing the wrong external library (there are no new external libraries in this phase).

## Common Pitfalls

### Pitfall 1: Treating a template default as "not yet populated"

**What goes wrong:** A sentinel-sweep test flags `demo_eligible_count: 0` as an unpopulated field
because the spec's own template shows `0` as the default.
**Why it happens:** The spec's illustrative JSON (§ 13) uses the same literal values (`0`, `[]`,
`false`) that are also the current, correct, measured answer.
**How to avoid:** D19-19's per-key provenance map — every key must resolve to a live artifact
path/pointer whose *current* value equals the emitted value, regardless of whether that value
happens to equal the template default.
**Warning signs:** A test that greps the summary JSON for literal `0`/`[]`/`false` and fails the
build — this is the wrong test; the correct test resolves provenance, not literal values.

### Pitfall 2: Comparing the wrong `hayes_verify_commit`

**What goes wrong:** Copying `demo_0_authority_record.json#/hayes_verify/commit`
(`f2a9d1a68401e5f8b15fa8a62d3a42082ef16566`, Phase 15 build time) into the new summary instead of
re-measuring HEAD live.
**Why it happens:** It is the only "hayes_verify_commit"-shaped field already sitting in an
upstream artifact, and copying it is one line shorter than a fresh git call.
**How to avoid:** Always call `demo0_git_reader.resolve_head_commit(repository_root=Path("."))`
fresh — measured this session to be `6569e67b29def0a6271e1f1f4fc26f083097c778`, six commits ahead
of the stale value.
**Warning signs:** The summary's `hayes_verify_commit` does not match `git rev-parse HEAD` at build
time.

### Pitfall 3: The `_SWEPT_MODULE_STEMS == 18` gate breaking silently

**What goes wrong:** Adding a new `demo0_*.py` module without touching
`tests/test_portfolio_enforced_claim_gate.py`, so `test_the_swept_module_surface_equals_the_declared_eight_modules`
goes red on an unrelated-looking file.
**Why it happens:** The gate lives in a file whose name gives no hint it enumerates every
`demo0_*` module by hand.
**How to avoid:** Any task that adds a new `src/hayes_verify/demo0_*.py` file must, in the same
commit, add its stem to `_SWEPT_MODULE_STEMS` and bump the `== 18` literal.
**Warning signs:** `tests/test_portfolio_enforced_claim_gate.py` failing after a module add with no
apparent connection to the new file.

### Pitfall 4: Re-opening or re-computing the Phase 02 checkpoint

**What goes wrong:** An agent, while writing the "prepared recommendation" for the DEMO-0 gate,
reads `02-06-SUMMARY.md` for pattern reference and edits or "clarifies" its § Task 2 record.
**Why it happens:** It is the closest prior example of a checkpoint record in the repository.
**How to avoid:** Read it for pattern only; never edit it. CLAUDE.md's "Never re-open a
genuinely-performed checkpoint" is explicit and this phase has no legitimate reason to touch that
file at all.
**Warning signs:** Any diff touching
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md`.

## Code Examples

### Per-claim inline citation token (D19-03)

```python
# One shape, consistent across the report: repo-relative path + JSON pointer, or a command.
CITATION_ARTIFACT_POINTER = "generated/demo/demo_0_control_support_matrix.json#/validation/DISCOVERED_CONTROL_COUNT"
CITATION_COMMAND = "./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check"
```

### Claim-resolution test shape (D19-04, check 1)

```python
def resolve_citation(citation: str, *, repository_root: Path) -> object:
    """Parse 'path#/a/b/0' into (path, pointer) and resolve via json.load()[...]; or, if the
    citation names a known command string, execute it (read-only) and compare stdout."""
    ...

def test_every_report_claim_resolves_to_its_printed_value() -> None:
    for claim in extract_claims(REPORT_PATH.read_text(encoding="utf-8")):
        assert resolve_citation(claim.citation, repository_root=REPO_ROOT) == claim.printed_value
```

### Numeral-outside-generated-block test shape (D19-04, check 2)

```python
DIGIT_RE = re.compile(r"\d")

def test_no_digit_appears_outside_a_generated_block() -> None:
    narrative_blocks = load_narrative_source(NARRATIVE_PATH)
    for section_id, text in narrative_blocks.items():
        assert not DIGIT_RE.search(text), f"section {section_id} narrative contains a digit"
```

## State of the Art

Not applicable in the usual sense — this phase uses no external framework whose ecosystem has
"moved." The only "old approach vs current approach" contrast worth recording is internal to this
project:

| Old approach | Current approach | When changed | Impact |
|---|---|---|---|
| A `mitigate` row citing an intended check by prose | A `mitigate` row citing a real, resolvable `tests/<file>.py::<name>` span, checked to exist | CLAUDE.md's "Threat models" rule, written after Phase 1's three invented-mitigation findings | Phase 19's own `19-SECURITY.md` must follow this from the start — no prose-only mitigation rows |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| A1 | `reusable_aa4_components` should be filtered to `classification in {REUSE_AS_IS, GENERALIZE}` (5 of 14 components) | Section-13 summary key provenance map | No existing spec text or prior-phase artifact names this exact filter rule; if the developer intends a different filter (e.g. include `REFERENCE_PATTERN_ONLY`), the summary key's derivation function and its provenance-map test both need to change |
| A2 | `LIVE_ASSESSMENTS_EXECUTED`, `PUSHES`, `MERGES` currently have no rung-1/2 enforcing check and should get one built this phase (a `git log --merges`/`git reflog`-based check) rather than being recorded `UNRESOLVED` | The predicate, the counters, and the gate record | If the developer prefers `UNRESOLVED` for these three (matching D15-11's stated fallback) rather than building new checks, the plan should not create speculative git-log checks that were never asked for |
| A3 | The report's § 3 "current architecture" narrative paragraph and § 13's "empty set stated plainly" line are the only two places free authored prose belongs; every other section is pure generation | Fifteen § 13 report sections mapped to sources | If the developer wants more narrative latitude (e.g. in § 11 runtime gap status), the generator/narrative split changes |

## Open Questions

1. **What exact filter defines `reusable_aa4_components`?**
   - What we know: `demo_0_component_reuse_matrix.json` classifies 14 components into 4 buckets
     (`BLOCKED_PENDING_AUTHORITY` 5, `REFERENCE_PATTERN_ONLY` 4, `REUSE_AS_IS` 3, `GENERALIZE` 2).
   - What's unclear: neither the spec nor 19-CONTEXT.md names which classifications count as
     "reusable" for this summary key.
   - Recommendation: surface this as a one-question discretion item in the plan itself (or confirm
     with the developer before writing the derivation function) — `{REUSE_AS_IS, GENERALIZE}` is
     this research's best-supported reading (both mean "usable now or with generalization work"),
     but it is a genuine open call, not a measured fact.

2. **Should `LIVE_ASSESSMENTS_EXECUTED`/`PUSHES`/`MERGES` get new rung-2 checks, or record
   `UNRESOLVED`?**
   - What we know: D19-10 permits `UNRESOLVED` as the fallback when neither rung 1 nor rung 2 is
     available; a rung-2 check for each is cheap (`git log --merges`, `git reflog`) but was not
     asked for by name in any D19-NN decision the way `SOURCE_CONTROL_SEMANTICS_CHANGED`'s two
     checks were.
   - What's unclear: whether building new checks here is in-scope "reconciliation tooling" or
     scope creep into inventing evidence D19-10 did not explicitly request.
   - Recommendation: build the two cheap git-log checks (they cost one task each and remove two
     `UNRESOLVED` counters); if the developer disagrees, they are trivial to drop.

3. **Does the `.pytest-temp-verifier/`/`.pytest-temp-18/` precondition removal need a developer
   decision, given that only one of the two now exists?**
   - What we know: this session's fresh measurement shows only `.pytest-temp-18/` remains; deleting
     it is still a destructive act on a path this phase did not create.
   - What's unclear: whether the developer considers a single stray untracked directory from the
     immediately-prior phase's own gate run a routine cleanup, or wants it named explicitly before
     removal (consistent with the Protected Worktree rule's spirit even though `.gitignore` does not
     cover it).
   - Recommendation: do not delete it as part of this research; the plan should surface this as a
     `checkpoint:human-verify` or an explicit task the developer approves, per CLAUDE.md's worktree
     protections.

4. **Does `--collect-only` actually succeed against a `git archive`-extracted `v2.1` `tests/` tree?**
   - What we know: `git archive v2.1 -- tests/` extracts cleanly, read-only, this session.
   - What's unclear: whether the extracted modules import cleanly against the *currently installed*
     `hayes_verify` package (they should, since the current package is a superset, but this was not
     executed this session).
   - Recommendation: a one-task Wave 0 spike, run once, output captured verbatim.

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|---|---|---|---|---|
| `./.venv/Scripts/python.exe` | Every command in this phase | ✓ | `3.12.10` | — |
| `git` | `demo0_git_reader`, `--manifest-check`, `git archive` (TEST-03) | ✓ | (system git, confirmed working this session) | — |
| `jsonschema` | Schema validation | ✓ | `4.26.0` | — |
| `pytest` | Test execution | ✓ | `8.4.2` | — |
| `../ems` sibling repository | AUTH-01 | ✓ | resolved at `62a8955dc28d9458cd1167fad314926e057c31fc`, confirmed this session | — |
| `v2.1` git tag | TEST-03 | ✓ | annotated tag → `85ddb92825ec5f6484c425fdd9d34ec68057b6d9` | — |

**Missing dependencies with no fallback:** none.

## Validation Architecture

### Test Framework

| Property | Value |
|---|---|
| Framework | `pytest 8.4.2` |
| Config file | `pyproject.toml` (`[tool.pytest.ini_options]`: `testpaths = ["tests"]`,
  `addopts = "--basetemp=.pytest-temp"` — always override with an explicit `--basetemp=.pytest-temp-19[-N]`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_summary.py tests/test_demo0_summary_schema.py --basetemp=.pytest-temp-19` (adjust file list per task; `-p tests.aa4_suite_netblock` only needed for network-import-sensitive files) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock --basetemp=.pytest-temp-19-full` (mirrors Phase 17's exact phase-gate invocation; run once, in the background, never piped) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| OUT-01 | 4(+3)-artifact inventory subsection lists every `generated/demo/` file, status, requirement, phase | unit | `pytest -q tests/test_demo0_summary.py -k artifact_inventory` | ❌ Wave 0 |
| OUT-02 | Every claim resolves; no digit outside a generated block | unit | `pytest -q tests/test_demo0_report.py -k "claim_resolution or numeral"` | ❌ Wave 0 |
| OUT-03 | Every § 13 key has a resolvable provenance entry; no key resolves to a literal in the builder | unit | `pytest -q tests/test_demo0_summary.py -k provenance` | ❌ Wave 0 |
| OUT-04 | READY/BLOCKED predicate mutation-killed per conjunct; no-ruling guard (schema + sweep) | unit + mutation | `pytest -q tests/test_demo0_summary_mutation_kills.py`; `pytest -q tests/test_demo0_terminal_gate_no_ruling.py` | ❌ Wave 0 |
| TEST-01 | Two subprocess builds under different `PYTHONHASHSEED` compare equal modulo the allowlist; ordering walker | integration | `pytest -q tests/test_demo0_summary.py -k determinism` | ❌ Wave 0 |
| TEST-02 | Four fail-closed arms observed RED against Phase 19's own assembler | unit | `pytest -q tests/test_demo0_summary.py -k refused` | ❌ Wave 0 |
| TEST-03 | Node-ID survival (`v2.1` subset check) + git-diff-additions-only over `tests/` | integration | `pytest -q tests/test_demo0_node_id_survival.py` (new) | ❌ Wave 0 |
| AUTH-01 | Both repo identities recorded, resolved live, EMS branch/tag/dirty-count present | unit | `pytest -q tests/test_demo0_summary.py -k auth01` | ❌ Wave 0 |

### Sampling Rate

- **Per task commit:** the quick-run command above, scoped to the file(s) the task touches, plus
  every `tests/test_demo0_*.py` file after any task that adds a new `demo0_*` module (per D19-38 and
  the memory-recorded Phase 16 discovery-token regression).
- **Per wave merge:** `tests/test_portfolio_enforced_claim_gate.py` and
  `tests/test_lint_line_length_regression.py`, always, after any new/edited `src/` file.
- **Phase gate:** exactly one full-suite run (`--basetemp=.pytest-temp-19-full`), preceded by
  confirming zero running python processes and removing (with developer sign-off, per Open Question
  3) any stray `.pytest-temp-*` directory.

### Wave 0 Gaps

- [ ] `tests/test_demo0_summary.py` — covers OUT-03, part of AUTH-01
- [ ] `tests/test_demo0_summary_schema.py` — covers OUT-03 structural constraints
- [ ] `tests/test_demo0_summary_mutation_kills.py` — covers OUT-04 (predicate non-inertness)
- [ ] `tests/test_demo0_report.py` (+ schema/mutation-kill siblings if the report gets its own
      schema) — covers OUT-02
- [ ] `tests/test_demo0_terminal_gate_no_ruling.py` — covers OUT-04's D19-12 two-surface guard
- [ ] `tests/test_demo0_node_id_survival.py` — covers TEST-03
- [ ] Framework install: none — `pytest`/`jsonschema` already present

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 Authentication | No | No auth surface in this phase |
| V3 Session Management | No | — |
| V4 Access Control | No | — |
| V5 Input Validation | Yes | `jsonschema` Draft 2020-12 validation on every new artifact, `additionalProperties: false`, plus the `...RefusedError` load-time refusal shape for the 7 upstream inputs |
| V6 Cryptography | No new use | SHA-256 hashing (`hashlib`, stdlib) already used project-wide for provenance digests; no new cryptographic primitive introduced |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---|---|---|
| An agent authoring a checkpoint ruling that was never given | Repudiation / Tampering | D19-12's two-surface guard: schema `additionalProperties: false` with no ruling-shaped field, plus a content sweep for ruling vocabulary, both with a RED control |
| A cited enforcing check that does not actually exist or does not test what it claims | Tampering (of the governance record) | CLAUDE.md's "Threat models" rule — every `mitigate` row must name a real, resolvable test; D19-26 requires auditing every *prior* cited test's adequacy in writing, not merely its existence |
| A prompt-injected instruction inside an untracked/candidate JSON artifact altering the summary's derived values | Tampering / Elevation of Privilege | Every input load path goes through `...RefusedError`-shaped validation before any value is trusted; candidate-vs-published classification (AUTH-02, already enforced upstream) is re-validated, not re-derived, by Phase 19 |
| Git subprocess argument injection via an untrusted commit/path string | Tampering | `demo0_git_reader`'s `_require_object_name` regex gate and `_path_is_repository_relative` checks, already in place; Phase 19 must call these functions rather than building new subprocess call sites |

## Sources

### Primary (HIGH confidence — read/executed this session)

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CONTEXT.md` — full read
- `.planning/REQUIREMENTS.md` — full read
- `.planning/STATE.md` — targeted read (progress block, Key Decisions, Deferred Items)
- `CLAUDE.md` — full read (project instructions)
- `DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` — full read
- `generated/demo/*.json` (all 7 files) — read and measured via `./.venv/Scripts/python.exe`
- `src/hayes_verify/demo0_git_reader.py` — full read
- `src/hayes_verify/demo0_execution_path_reconciliation.py` — targeted read (manifest/byte-identity
  sections, `main()`)
- `src/hayes_verify/demo0_control_support_matrix.py` — targeted read (`load_authority_population`,
  `...RefusedError` classes)
- `src/hayes_verify/demo0_population_gate.py` — targeted read (precedence constant, refusal arms)
- `src/hayes_verify/demo0_external_target_criteria.py` — targeted read (`_walk_json_strings`,
  `name_confinement_violations`)
- `src/hayes_verify/demo0_component_discovery.py` — targeted read (`DECLARED_COMPONENTS`)
- `tests/test_portfolio_enforced_claim_gate.py` — targeted read (`_SWEPT_MODULE_STEMS`, the `== 18`
  assertion)
- `tests/test_lint_line_length_regression.py` — targeted read (header docstring)
- `tests/test_demo0_control_support_matrix_mutation_kills.py`,
  `tests/test_demo0_control_support_matrix.py`,
  `tests/test_demo0_runtime_gap_matrix_schema.py` — targeted reads (harness/test shapes)
- `.planning/phases/16-control-support-matrix/16-MATRIX-DECISIONS.md` § 11 — read (accepted residual
  node IDs)
- `.planning/phases/18-.../18-CLOSE-MEASUREMENTS.md` § F — read (full-suite failure lines)
- `pyproject.toml` — read (`[tool.pytest.ini_options]`)
- Live commands this session: `git rev-list -n1 v2.1`, `git cat-file -t v2.1`, `git show v2.1
  --no-patch`, `git archive v2.1 --format=tar -- tests/`, `git check-ignore -v`, `find . -maxdepth 1
  -iname ".pytest-temp*"`, `tasklist | grep -ic python`,
  `./.venv/Scripts/python.exe -m hayes_verify.demo0_execution_path_reconciliation --manifest-check`,
  direct in-process calls to `build_execution_path_reconciliation` and
  `demo0_git_reader.resolve_repository_identity`/`resolve_head_commit`/`resolve_branch`

### Secondary (MEDIUM confidence)

- `.planning/phases/17-execution-path-external-target-reconciliation/17-06-SUMMARY.md`,
  `17-01-PLAN.md` .. `17-04-PLAN.md` — grepped for command precedent, not fully read line-by-line
- `.planning/PROJECT.md` — grepped for Key Decisions rows, not fully read

### Tertiary (LOW confidence)

- None relied upon — every quantitative claim in this document was either read from a source file
  this session or computed live via a command this session.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new packages; every version number was measured this session
- Architecture: HIGH — every reusable pattern was read from source this session, not inferred
- Pitfalls: HIGH — each pitfall is grounded in a project-history citation (Phase 16 fix-summary,
  memory notes) or a measurement made this session
- Section-13 key provenance: HIGH for 13 of 14 keys (direct JSON-pointer or live-command
  resolution); MEDIUM for `reusable_aa4_components` (filter rule not yet developer-confirmed, see
  Assumption A1) and for `LIVE_ASSESSMENTS_EXECUTED`/`PUSHES`/`MERGES` (no existing enforcing check,
  see Assumption A2)

**Research date:** 2026-09-13
**Valid until:** This research is tied to a specific commit (`6569e67b29`) and a specific EMS
sibling state (`62a8955dc28d9458cd1167fad314926e057c31fc`, 116 dirty paths). Any new commit to
either repository, or removal of `.pytest-temp-18/`/`.pytest-temp-verifier/`, invalidates the
specific numeric snapshots above (though not the mechanisms/signatures, which are structural). Treat
as valid for planning purposes for approximately 7 days or until the next commit to either
repository, whichever comes first.
