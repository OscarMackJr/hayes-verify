# Phase 17: Execution Path & External Target Reconciliation - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-09-11
**Phase:** 17-Execution Path & External Target Reconciliation
**Areas discussed:** Byte-identity baseline, Evidence for the six answers, Conclusion & minimum gap,
Target criteria & no-contact

---

## Byte-identity baseline

**Baseline for the untracked registry module and families**

| Option | Description | Selected |
|--------|-------------|----------|
| Snapshot + UNRESOLVED | cli.py vs v2.1 blob; SHA-256 manifest of untracked files committed now as a forward guard; "identical to pre-milestone" recorded UNRESOLVED for them | ✓ |
| Last Wave 2D publication | Compare to ced4a65f79 (v1.10); 6 files differ immediately and that becomes the result | |
| Tracked files only | Check cli.py and tracked files; untracked modules excluded with reason | |

**Which files the check covers**

| Option | Description | Selected |
|--------|-------------|----------|
| Whole CLI import closure | The three named plus orchestration, collectors, evaluators, contracts, provenance | ✓ |
| Exactly the three named | cli.py, evaluator_registry.py, evaluator_families/*.py | |
| Closure + pilots/ | Also pilots/orchestration, github_collectors, github_evaluators | |

**Permanent test or one-time measurement**

| Option | Description | Selected |
|--------|-------------|----------|
| Split by tracked status | Permanent test pins tracked files; untracked manifest checked by named command at Phase 17 and 19 close | ✓ |
| Permanent test for all | One test pins everything; goes red on Wave 2D edits | |
| One-time command only | Named command run once, recorded | |

**Record the 6-of-10 family-file divergence from every Wave 2D publication**

| Option | Description | Selected |
|--------|-------------|----------|
| Record as a finding | Per-file match table by named command; bears on § 8 Q1 | ✓ |
| Leave it out | Wave 2D's business; say only "untracked on this branch" | |

**User's choice:** All recommended options.

---

## Evidence for the six answers

**Evidence form**

| Option | Description | Selected |
|--------|-------------|----------|
| Static + offline fixture run | AST import-closure test + fixture test driving run_evaluation against tmp_path for a v1_5-supported control | ✓ |
| Static inspection only | AST import graph + file:line; path never executed | |
| Written record only | file:line citations, no new tests | |

**Answer vocabulary**

| Option | Description | Selected |
|--------|-------------|----------|
| YES/NO/PARTIAL + cited | Closed vocabulary; check refuses uncited answers | ✓ |
| Per-question states | Six bespoke vocabularies | |
| Prose with citations | Written answers | |

**What counts as the generic path**

| Option | Description | Selected |
|--------|-------------|----------|
| `evaluate` only | pilots/ and registry recorded as adjacent-and-unreached, proven by closure test | ✓ |
| evaluate + pilots | Q1 becomes PARTIAL for 3 controls | |

**Strictness where a mechanism exists but is weak**

| Option | Description | Selected |
|--------|-------------|----------|
| Strict: kind + authority | YES only against the right authority; expected Q1 NO, Q2 YES, Q3 PARTIAL, Q4 NO, Q5 YES, Q6 NO | ✓ |
| Lenient: mechanism = PARTIAL | Q6 becomes PARTIAL because a gate exists | |

**User's choice:** All recommended options; the strict preview table was selected as shown.

---

## Conclusion & minimum gap

**Artifact location**

| Option | Description | Selected |
|--------|-------------|----------|
| Generated JSON + schema | `generated/demo/demo_0_execution_path_reconciliation.json` via new demo0_* module, schema with negative controls | ✓ |
| Written record only | Phase-directory markdown, Phase 19 transcribes | |
| JSON + short record | JSON authority plus markdown for judgements | |

**Gap basis**

| Option | Description | Selected |
|--------|-------------|----------|
| Published + candidate delta | Published gap first; separately labelled candidate delta, mirroring D16-04 | ✓ |
| Published authority only | One gap against committed objects | |

**Gap form**

| Option | Description | Selected |
|--------|-------------|----------|
| Ordered items tied to Qs | Each item names the § 8 question(s), evidence, Phase 16 condition; no design | ✓ |
| Single paragraph | One prose statement | |
| Items + rough sizing | Adds small/medium/large per item | |

**How `generic_cli_demo_ready` is produced**

| Option | Description | Selected |
|--------|-------------|----------|
| Derived from the six | Pinned predicate; mutation test on each answer flip | ✓ |
| Stated, with rationale | Written judgement citing the answers | |

**User's choice:** All recommended options.

---

## Target criteria & no-contact

**How the eight criteria are written**

| Option | Description | Selected |
|--------|-------------|----------|
| Verbatim + evidence needed | Exact § 11 text, stable IDs, evidence kind DEMO-1 would need; nothing evaluated | ✓ |
| Verbatim only | The eight lines with IDs | |
| Pass/fail predicates | Machine-checkable predicates, closer to building the filter | |

**How the four names are recorded**

| Option | Description | Selected |
|--------|-------------|----------|
| Exclusion list + test | Exactly four, cited to roadmap location; empty candidate list; test fails on any other appearance | ✓ |
| Exclusion list, no test | Written only | |

**`external_target_class` handed to Phase 19**

| Option | Description | Selected |
|--------|-------------|----------|
| BLOCKED + exact reason | No target named, approved or evaluated; consistent with D16-09 and § 17 | ✓ |
| CANDIDATE_DEFINED | "Class defined by criteria"; risks reading as a named candidate | |
| Leave it to Phase 19 | Phase 17 writes criteria only | |

**No-contact proof**

| Option | Description | Selected |
|--------|-------------|----------|
| Closure + netblock | Import-closure allowlist on new demo0_* modules + tests under `-p tests.aa4_suite_netblock` | ✓ |
| Above + git-level evidence | Also `git remote -v` / FETCH_HEAD unchanged in both repos | |
| Static scan only | No URLs/hostnames in artifacts | |

**Target criteria artifact**

| Option | Description | Selected |
|--------|-------------|----------|
| Own generated JSON | `generated/demo/demo_0_external_target_criteria.json` + schema | ✓ |
| Inside the exec-path JSON | One Phase 17 artifact carrying both | |

**User's choice:** All recommended options.

---

## Claude's Discretion

- Module split (one demo0_* module or two)
- Exact field names/tokens within D17-06's vocabulary and D17-12's predicate
- Stable-ID format for the eight criteria
- Schema placement and file names
- Form and recording location of the untracked-manifest re-check command
- Full-suite run budget (per-file runs preferred; every `tests/test_demo0_*.py` after adding a module)

## Deferred Ideas

None raised in discussion. Effort sizing of gap items was offered and declined (D17-11).
