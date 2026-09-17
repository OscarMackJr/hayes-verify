---
phase: 20-read-only-reconciliation-of-origin-main
verified: 2026-09-16T00:00:00Z
status: human_needed
score: 4/4 must-haves verified
covered_files: [".planning/REQUIREMENTS.md", ".planning/ROADMAP.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-01-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-01-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-02-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-02-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-03-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-03-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-04-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-04-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-05-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-05-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-06-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-06-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-07-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-07-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-08-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-08-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-09-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-09-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-10-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-10-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-11-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-11-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-12-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-12-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-13-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-13-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-14-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-14-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-15-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-15-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-16-PLAN.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-16-SUMMARY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-CLOSE-MEASUREMENTS.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-CONTEXT.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-DISCUSSION-LOG.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-MUTATION-LEDGER.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-PATTERNS.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-RED-OBSERVATIONS.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-RESEARCH.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-REVIEW.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-SECURITY.md", ".planning/phases/20-read-only-reconciliation-of-origin-main/20-VALIDATION.md", "docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json", "docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json", "schemas/demo1a_adoption_manifest.schema.json", "schemas/demo1a_reconciliation_record.schema.json", "src/hayes_verify/demo1a_adoption_manifest.py", "src/hayes_verify/demo1a_git_reader.py", "src/hayes_verify/demo1a_readonly_proof.py", "src/hayes_verify/demo1a_reconciliation.py", "tests/test_demo1a_adoption_manifest.py", "tests/test_demo1a_capability_figures.py", "tests/test_demo1a_demo0_byte_unchanged.py", "tests/test_demo1a_git_reader.py", "tests/test_demo1a_phase_governance.py", "tests/test_demo1a_readonly_proof.py", "tests/test_demo1a_reconciliation.py", "tests/test_demo1a_reconciliation_markdown.py", "tests/test_demo1a_reconciliation_mutation_kills.py", "tests/test_demo1a_reconciliation_schema.py"]
covered_digest: "v1:sha256:9d465d06e51f273fb6bb553230f8fed7eef2d55b70a1ade38c869dce343f1e0f"
behavior_unverified: 0
overrides_applied: 0
human_verification:
  - test: "Read the 289 judgements in docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md § 7 (or the JSON) against .planning/v4.0-MILESTONE-START-RULINGS.md and confirm each technical-state judgement (reuse/adapt/reference-only/not-relevant/blocked-pending-authority) is substantively right for the DEMO-1 charter, not merely well-formed."
    expected: "The developer either approves the judgements as written, or flags specific rows for correction, at Phase 21's blocking contracts review (ROADMAP Phase 21 criterion 5)."
    why_human: "CLAUDE.md § Human checkpoints and D20-07 both hold that whether a judgement is right against the charter is a judgement no test can settle. The record itself is honest about this: `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` is a schema `const`, and no test in the tree checks or could check substantive correctness. This is not a gap in Phase 20 -- it is explicitly deferred by design to Phase 21 -- but it is real human-judgment work that has not yet happened and must not be inferred as complete from Phase 20's green tests."
  - test: "Decide whether the 289 judgements should have gone through a Phase-20-local `checkpoint:human-verify` before being treated as the closed input Phase 21 depends on, and separately, decide whether D20-20's widening cost (158 additionally-scanned files, 4,171,765 bytes hashed per build, 9 of them untracked non-population files) is the right trade for closing T-20-38, versus a narrower alternative."
    expected: "A developer ruling on each of these two open questions, recorded verbatim."
    why_human: "Neither question has been put to or ruled on by the developer. `20-12-SUMMARY.md` coverage item D7 explicitly records the cost/benefit question as open ('Neither this executor nor the planner is positioned to rule on that'). The checkpoint-scope question appears only as a research question in `20-RESEARCH.md:759` and is not resolved anywhere in the phase's closing documents. Neither question blocks RECON-01..04 as scoped, but both should not be silently treated as settled when Phase 21 begins."
---

# Phase 20: Read-Only Reconciliation of origin/main Verification Report

**Phase Goal:** Every charter-relevant `origin/main` (`ee9aa25545`) artifact — the WS1-WS10
onboarding modules, their tests and schemas, the evaluator registry and families,
`aa4_live_evaluator.py`, and the AA4 authority records — is classified for reuse against the
DEMO-1 charter by reading committed objects only, before any DEMO-1A contract is frozen.

**Verified:** 2026-09-16
**Status:** human_needed
**Re-verification:** No — initial verification

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | A written reconciliation record classifies every charter-relevant `origin/main` artifact as one of five states (reuse, adapt, reference-only, not-relevant, blocked-pending-authority), each row citing commit, path and blob | ✓ VERIFIED | `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` independently read: `population_count` 289, `judged_count` 289, `record_status` COMPLETE, `unjudged_paths` empty, `final_state_counts` `{reuse:0, adapt:41, reference-only:225, not-relevant:11, blocked-pending-authority:12}` sums to 289. Population is pinned to the correct set: `git diff --name-status c10105fd7f..ee9aa25545` independently counted at exactly **289** files, matching the record's own population and the pinned merge-base. Schema `additionalProperties: false` and a `const` on `judgement_review_state` confirmed present in `schemas/demo1a_reconciliation_record.schema.json:145`. Cited enforcing tests (`test_the_population_is_the_pinned_net_diff`, `test_the_committed_record_is_complete_with_every_population_path_judged`, `test_the_completion_check_fires_on_a_removed_judgement`, `test_every_citation_resolves_to_its_recorded_blob`, `test_every_judgement_cites_its_own_origin_blob`, `test_the_final_state_counts_are_the_pinned_measurement`, `every_row_rationale_problems`) all resolve to real `def`s in `tests/test_demo1a_reconciliation.py`, confirmed by direct grep. `every_row_rationale_problems` reads via `_judged_rows`, which filters only on `isinstance(row.get("judgement"), dict)` — no group filter — confirming the T-20-95/T-20-87 closure actually reaches all 289 rows, not just the 101 `NAMED_GROUPS` rows the earlier version reached. |
| 2 | A named check proves the reconciliation read committed objects only — no merge, checkout, fetch, cherry-pick or push occurred, and this branch's history contains no `origin/main`-only commit | ✓ VERIFIED | Independently re-measured, not merely read from the record: `git rev-parse refs/remotes/origin/main` → `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` (matches the pin). `git merge-base HEAD refs/remotes/origin/main` → `c10105fd7f86c09882089fe1b98e28a910d6f544` (matches the record's `merge_base_of_head_and_origin`). Independent rev-list check (`git rev-list HEAD` intersected with commits reachable from origin/main but not the merge-base) returned **0** origin-only commits reachable from HEAD, matching the record's `origin_only_commits_reachable_from_head: 0`. `git reflog show HEAD` inspected directly: no entry names `origin/main` or an origin-only commit; the oldest entry is a legitimate `pull --ff-only origin main: Fast-forward` at exactly the pinned merge-base commit `c10105fd7f`. `git reflog show refs/remotes/origin/main` confirms the newest entry is a fast-forward fetch matching the record's `newest_reflog_entry` exactly (old `19e7188c12dd888fa7646d6032abdf4e2bd20620`, new `ee9aa25545...`). The reader's verb allowlist (`ALLOWED_GIT_VERBS` in `src/hayes_verify/demo1a_git_reader.py:102-104`) is confirmed to be exactly `{cat-file, rev-parse, for-each-ref, merge-base}` — no write-capable verb. `repository_root_confirmed` confirmed called first (before any tree walk or git read) in both `build_record` (`demo1a_reconciliation.py:1329`) and `write_record` (`:1780`), closing the CR-01/U-01 gap plan 20-13 claims to close. |
| 3 | Anything adopted from `origin/main` lands as new files with provenance and its own test; the 46/34 capability figures are recorded as non-authoritative, beside DEMO-0's 0 of 80, never as a correction of it | ✓ VERIFIED | `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` read directly: `entries: []` — the adoption limb is honestly vacuous (0 entries), exactly as REQUIREMENTS.md's RECON-03 tick discloses ("Met... vacuously on the adoption limb and substantively on the provenance gate"). The gate that would enforce a real adoption exists and is wired: `ADOPTION_SCAN_GLOBS` and the wider `ADOPTION_COLLISION_SCAN_GLOBS` (`src/hayes_verify/demo1a_adoption_manifest.py:113-131`) confirmed in source, widened past the four `demo1a_` namespaces to `src/hayes_verify/*.py`, `tests/test_*.py`, `schemas/*.json` per the T-20-38 closure. `capability_figures` block read directly from the record: `onboarding.authority: NON_AUTHORITATIVE`, `registry_status_fields: {status: DRAFT, registry_state: CANDIDATE_FROZEN}`, `relationship: RECORDED_SIDE_BY_SIDE_NEVER_A_CORRECTION`, and the record's own `statement` field explicitly reads "...non-authoritative..." and "...recorded side by side, each under the definition that produced it, and neither is read in place of the other." No wording anywhere claims a correction of DEMO-0's 0-of-80 figure. |
| 4 | The reconciliation record discloses DEMO-0's single-branch scope limitation, and every committed DEMO-0 artifact under `generated/demo/` and `docs/demo/` is byte-unchanged | ✓ VERIFIED | Independently verified byte-for-byte, not read from the record: all ten pinned DEMO-0 paths hashed with `git hash-object` and compared against `v3.0:<path>` — all ten produced **identical blob IDs**, matching the pins in `20-CLOSE-MEASUREMENTS.md` § D exactly (e.g. `demo_0_summary.json` → `6c4c2632006453179efa759059e4c3ffc5946275` on both sides). `git status --porcelain -- generated/demo docs/demo` returns empty — no addition, deletion or modification. `v3.0^{commit}` resolves to `c197a6f3f288d17aa81dc7649fb1790e396f25f1`, matching the pinned tag commit. The `demo0_scope_limitation` block read directly from the record: `describes: THIS_BRANCH_TREE_ONLY`, `acceptance_reopened: false`, with both named component statuses (`folded-into-sibling`, `absent`) carrying origin/main counterparts with their own citations — a disclosure, not a silent re-opening. |

**Score:** 4/4 truths verified (0 present, behavior-unverified)

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` | 289-row reconciliation record, five states, COMPLETE | ✓ VERIFIED | 819KB, independently parsed; matches all pinned root fields |
| `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` | Rendered narrative form of the record | ✓ VERIFIED | 309KB, present; claimed byte-equal to a fresh render by `test_the_committed_markdown_equals_a_fresh_render` (not re-executed here — pytest was not run per the run constraint) |
| `docs/demo1a/DEMO_1A_ADOPTION_MANIFEST.json` | Adoption manifest, 0 entries, enforced empty | ✓ VERIFIED | Read directly: `entries: []`, schema-versioned |
| `src/hayes_verify/demo1a_git_reader.py` | Four-verb read-only git reader | ✓ VERIFIED | 644 lines, substantive; `ALLOWED_GIT_VERBS` confirmed exactly 4 verbs; `repository_root_confirmed` present and wired |
| `src/hayes_verify/demo1a_reconciliation.py` | Record builder, writer, citation/consistency checks | ✓ VERIFIED | 2196 lines, substantive; `build_record`/`write_record` both confirmed to call `repository_root_confirmed` first; `ruling_claim_hits` confirmed to sweep all five narrative/row locations |
| `src/hayes_verify/demo1a_readonly_proof.py` | Three-layer read-only evidence (STRONG/REF/MODERATE) | ✓ VERIFIED | 578 lines, substantive; layer facts independently cross-checked against live git state |
| `src/hayes_verify/demo1a_adoption_manifest.py` | Adoption gate and byte-copy/header scan | ✓ VERIFIED | 500 lines, substantive; widened scan globs confirmed present |
| Ten `tests/test_demo1a_*.py` files | Test coverage for all four RECON requirements | ✓ VERIFIED | All ten present; sampled cited test names all resolve to real `def`s |
| Two `schemas/demo1a_*.schema.json` files | Structural constraints (record, adoption manifest) | ✓ VERIFIED | Present; `additionalProperties`, `const` and other constraints confirmed by direct grep |

No debt markers (`TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER`) found in any of the 14 source/test files scanned. No stub-return patterns found in the four `src/hayes_verify/demo1a_*.py` modules.

### Key Link Verification

| From | To | Via | Status | Details |
|------|----|----|--------|---------|
| `demo1a_reconciliation.build_record` | `demo1a_git_reader.repository_root_confirmed` | Called before any tree walk or git read | ✓ WIRED | Confirmed at `demo1a_reconciliation.py:1329`, comment cites CR-01/U-01 |
| `demo1a_reconciliation.write_record` | `demo1a_git_reader.repository_root_confirmed` | Called before `_check_record` | ✓ WIRED | Confirmed at `demo1a_reconciliation.py:1780` |
| `demo1a_reconciliation.ruling_claim_hits` | `NARRATIVE_STATEMENT_LOCATIONS` (3 blocks) + row `RULING_CLAIM_FIELDS` (2 fields) | Second sweep loop added by plan 20-11 | ✓ WIRED | Confirmed at `demo1a_reconciliation.py:1579-1584`; five total swept locations |
| `demo1a_adoption_manifest._scan_problems` | `ADOPTION_COLLISION_SCAN_GLOBS` | Widened scan, population-path exemption | ✓ WIRED | Confirmed globs at `demo1a_adoption_manifest.py:129-132`; exemption documented and code-present |
| Reconciliation record's population | `git diff --name-status <merge-base>..<origin/main>` | Population is pinned to the correct 289-file set | ✓ WIRED | Independently re-run: 289 files, exact match |

### Data-Flow Trace (Level 4)

| Artifact | Data Variable | Source | Produces Real Data | Status |
|----------|---------------|--------|---------------------|--------|
| `DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` | `rows[].origin_blob`, `rows[].judgement` | `git cat-file` reads at the pinned commit, via `demo1a_git_reader` | Yes — independently spot-checked (population count, final-state tally, merge-base, ref value) against live git state, not merely re-read from the record | ✓ FLOWING |
| `capability_figures.onboarding_figures` | `supported_control_count`/`unsupported_control_count` | `inventory_citation`/`registry_citation` name the origin commit/path/blob read | Yes — the citation block itself carries the commit `ee9aa25545`, path and blob | ✓ FLOWING |
| `demo0_scope_limitation.demo0_figures` | `control_population`, `demo_eligible_count` | `citation` names `generated/demo/demo_0_summary.json` at its blob, confirmed byte-identical to the working tree | Yes | ✓ FLOWING |

### Behavioral Spot-Checks

Pytest execution was explicitly forbidden by the dispatch constraints (one-process-at-a-time; already run once by the orchestrator this session: 371 passed in 394.60s across all ten `tests/test_demo1a_*.py`, 2026-09-16). In place of running tests, this verification independently reproduced the underlying git-level facts each test asserts, without invoking pytest:

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Population is the pinned net diff | `git diff --name-status c10105fd7f..ee9aa25545 \| wc -l` | 289 | ✓ PASS |
| origin/main ref is unmoved at the pin | `git rev-parse refs/remotes/origin/main` | `ee9aa255451591e1e64c611b2ffbcb6e60e43ede` | ✓ PASS |
| Merge-base is the pinned commit | `git merge-base HEAD refs/remotes/origin/main` | `c10105fd7f86c09882089fe1b98e28a910d6f544` | ✓ PASS |
| No origin-only commit reachable from HEAD | rev-list intersection | 0 | ✓ PASS |
| No HEAD reflog entry names origin/main or an origin-only commit | `git reflog show HEAD \| grep -i origin` | Only commit-message text (e.g. "read origin/main through..."), no reflog identity hit | ✓ PASS |
| All ten DEMO-0 artifacts byte-unchanged vs v3.0 | `git hash-object` vs `git rev-parse v3.0:<path>` for all 10 | 10/10 match | ✓ PASS |
| Worktree unchanged under `generated/demo`, `docs/demo` | `git status --porcelain -- generated/demo docs/demo` | empty | ✓ PASS |
| `judgement_review_state` is a schema `const`, not a free field | grep of schema | `"const": "AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER"` at line 145 | ✓ PASS |
| Reader verb allowlist is exactly four verbs | grep of source | `{"cat-file", "rev-parse", "for-each-ref", "merge-base"}` | ✓ PASS |
| `every_row_rationale_problems` reaches all judged rows, no group filter | read of function body | `_judged_rows` filters only on `isinstance(judgement, dict)` | ✓ PASS |

### Probe Execution

Not applicable — this phase declares no `scripts/*/tests/probe-*.sh` convention; verification was fixture/inspection-based per the milestone's Authority domain constraint (no live acquisition).

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| RECON-01 | 20-01, 20-02, 20-05..20-16 | Five-state classification of every charter-relevant artifact, citing commit/path/blob | ✓ SATISFIED | Truth 1 above; independent population/count/schema checks |
| RECON-02 | 20-01, 20-03, 20-13 | Read-only proof: no merge/checkout/fetch/cherry-pick/push; no origin-only commit in history | ✓ SATISFIED | Truth 2 above; independently re-measured against live git state |
| RECON-03 | 20-04, 20-12 | Adoption carries provenance/test; 46/34 recorded non-authoritative, never a correction | ✓ SATISFIED | Truth 3 above; honestly vacuous on adoption (0 entries), substantive on the gate and the wording |
| RECON-04 | 20-05 | DEMO-0 scope disclosure; byte-unchanged proof | ✓ SATISFIED | Truth 4 above; independently hashed and matched |

No orphaned requirements: REQUIREMENTS.md's Phase 20 section maps exactly RECON-01..04, and all four are claimed by at least one plan's `requirements-completed` frontmatter, cross-checked above.

**On the REQUIREMENTS.md ticks themselves:** all four `[x]` ticks and their derivation paragraphs were read in full and independently spot-checked (not merely trusted): the cited `population_count`/`judged_count`/`final_state_counts`/`presence_class_counts` figures match the committed record exactly; the cited `merge_base`/`ref_value`/verb-allowlist figures match live git state exactly; the cited adoption-manifest entry count (0) and capability-figures wording match the committed artifacts exactly. The REQUIREMENTS.md derivation for RECON-01 explicitly states "**Not claimed:** that the 289 judgements are substantively right" — this qualifier is accurate and is carried into this report's human-verification section rather than silently dropped.

### Anti-Patterns Found

None blocking. No `TBD`/`FIXME`/`XXX`/`TODO`/`HACK`/`PLACEHOLDER` in any of the fourteen source/test files created or modified by this phase. No empty-return stubs, no console-log-only handlers, no hardcoded-empty data flowing to output.

**Documentation-completeness gap (info, not blocking):** `## Threat Flags` is missing from five of the six gap-closure SUMMARYs (20-12 through 20-16). `20-SECURITY.md`'s own re-audit already flags this as a process finding, not a security gap — the auditor traced every new production symbol in those plans' diffs back to a threat row and found no unmapped surface. Carried forward here per the disclosure-preservation instruction rather than re-adjudicated.

## Disclosures Carried Forward

Per the phase brief's disclosure-preservation instruction, the following disclosures from this phase's own records are preserved here rather than silently dropped by this re-reading:

1. **`gsd_run check tdd-red-evidence` has no verdict for any of the 16 plans.** It parses `node --test` TAP output; pytest never emits TAP, so every valid pytest RED classifies `INVALID_RED`. No TAP was ever synthesized — hand-writing a `not ok` line would fabricate the exact artifact the gate exists to verify. This is a tooling mismatch, not a RED defect and not a passed gate. (`20-CLOSE-MEASUREMENTS.md` § H.1, `20-VALIDATION.md` F-9)
2. **`judgement_consistency_refusals` has zero live subjects** because `reuse` is 0 in the final state counts — the check fires only on `.py` + `reuse`. Manufacturing a `reuse` judgement to give the check a subject would corrupt the record to exercise a test, so this is correctly left as a standing limitation rather than closed. (`20-VALIDATION.md` F-8)
3. **The full suite carries 4 red of 2787** at the milestone level, per this task's own brief — two wall-clock timeout artifacts that pass in isolation, and two pre-existing Phase 14 fence-mask failures accepted as residual by the developer (`deferred-items.md` D2). This is not specific to Phase 20's own test files (all ten `tests/test_demo1a_*.py` plus the DEMO-0 regression and portfolio gate were reported green in `20-CLOSE-MEASUREMENTS.md` § E and the orchestrator's own 371-passed re-run), but is preserved here since it bears on whether "the suite" as a whole is green.
4. **`## Threat Flags` is missing from five of the six gap-closure SUMMARYs** (20-12..20-16) — see Anti-Patterns above.
5. **The mutation ledger's "sixteen mutants" claim is qualified**: 11 of 16 are genuine kills (M20-06..M20-16); M20-01..M20-05 are `kind: input` and both sides of their assertion draw from the same `_MUTANTS` tuple, so they are not kills. `20-MUTATION-LEDGER.md` states this plainly and it was independently confirmed by grepping the `kind` column.

## Human Verification Required

The two items below are recorded in this report's frontmatter (`human_verification`) and are the reason this phase's status is `human_needed` rather than `passed`. Neither is a gap in what Phase 20 was scoped to deliver — both are explicitly and honestly deferred by the phase's own records — but neither should be silently treated as resolved when Phase 21 begins.

### 1. Substantive correctness of the 289 judgements

**Test:** Read the 289 judgements in `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` § 7 (or the JSON) against `.planning/v4.0-MILESTONE-START-RULINGS.md` and confirm each technical-state judgement is substantively right for the DEMO-1 charter.

**Expected:** Developer approval or correction at Phase 21's blocking contracts review (ROADMAP Phase 21 criterion 5).

**Why human:** No test in the tree checks or could check whether a judgement is *right*, only whether it is well-formed, internally consistent, and honestly labeled as unreviewed. `judgement_review_state: AGENT_AUTHORED_NOT_REVIEWED_BY_DEVELOPER` is a schema `const`. This is correctly disclosed everywhere in the phase's own documents and is not misrepresented as done — but it is real outstanding work.

### 2. Two specific open questions that must not be inferred as settled

**Test:** (a) Was a Phase-20-local `checkpoint:human-verify` on the 289 judgements needed before this record became an input Phase 21 depends on? (b) Is D20-20's widening cost (158 additionally-scanned files, ~4.17MB hashed per build) the right trade for closing T-20-38, versus the narrower alternative that was also on the table?

**Expected:** A developer ruling on each question, recorded verbatim, or an explicit decision that neither blocks Phase 21.

**Why human:** Question (a) appears only as a research question in `20-RESEARCH.md:759` and is never answered in any closing document. Question (b) is explicitly recorded as open in `20-12-SUMMARY.md` coverage item D7: "Neither this executor nor the planner is positioned to rule on that." Both are honestly left open by the phase's own records — this verification is not the first to notice them — but as an escalation gate, this report is the place to make sure they are surfaced rather than lost between phases.

## Gaps Summary

No gaps found. All four success criteria (RECON-01 through RECON-04) are independently verified against the actual codebase — not merely against SUMMARY.md claims — using direct git commands, byte-for-byte hash comparisons, and source-code reads of the cited enforcing tests and production functions. The two items above are routed to human verification rather than treated as gaps because the phase's own records already, correctly, treat them as deferred/open rather than resolved; the risk this report guards against is Phase 21 silently assuming they were settled.

---

*Verified: 2026-09-16*
*Verifier: Claude (gsd-verifier)*
