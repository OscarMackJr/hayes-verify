---
phase: 17-execution-path-external-target-reconciliation
verified: 2026-09-12T00:00:00Z
status: passed
score: 3/3 roadmap success criteria closed -- 2 fully verified, 1 (SC2) closed by developer ruling on the disclosed substitution
behavior_unverified: 0
overrides_applied: 0
covered_files: [".planning/REQUIREMENTS.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-01-PLAN.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-01-SUMMARY.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-02-PLAN.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-02-SUMMARY.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-03-PLAN.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-03-SUMMARY.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-04-PLAN.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-04-SUMMARY.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-05-PLAN.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-05-SUMMARY.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-06-PLAN.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-06-SUMMARY.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-MUTATION-LEDGER.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-RECONCILIATION-DECISIONS.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-RED-OBSERVATIONS.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-REVIEW.md", ".planning/phases/17-execution-path-external-target-reconciliation/17-VALIDATION.md", "generated/demo/demo_0_evaluator_code_manifest.json", "generated/demo/demo_0_execution_path_reconciliation.json", "generated/demo/demo_0_external_target_criteria.json", "schemas/demo0_execution_path_reconciliation.schema.json", "schemas/demo0_external_target_criteria.schema.json", "src/hayes_verify/demo0_execution_path_reconciliation.py", "src/hayes_verify/demo0_external_target_criteria.py", "tests/test_demo0_execution_path_reconciliation.py", "tests/test_demo0_execution_path_reconciliation_mutation_kills.py", "tests/test_demo0_execution_path_reconciliation_schema.py", "tests/test_demo0_external_target_criteria.py", "tests/test_demo0_external_target_criteria_schema.py", "tests/test_portfolio_enforced_claim_gate.py"]
covered_digest: "v1:sha256:e7761ac3abd955bf2851c2b232dde982411c1cf74ac7919a80e216ba348ffd7c"
human_verification:
  - test: "Confirm whether the D17-01 substitution for SC2's 'byte-identical to their pre-milestone state' clause (a Phase-17-start SHA-256 snapshot + pre_milestone_identity=UNRESOLVED + named --manifest-check, in place of an actual pre-milestone comparison) is an acceptable satisfaction of that roadmap success criterion for the untracked evaluator registry and family modules, given no committed pre-milestone state for those files exists anywhere in this branch's history."
    expected: "A developer ruling that either (a) accepts the Phase-17-snapshot substitution as the best achievable evidence given the untracked files' history, recorded as an override, or (b) determines SC2 requires further work (e.g., locating/reconstructing a genuine pre-milestone reference some other way) before Phase 17 can be considered to fully close SC2."
    why_human: "This is an adequacy judgment on a disclosed, structural limitation (no git history exists to check against), not a fact a test can resolve — and the phase's own closing decision record (17-RECONCILIATION-DECISIONS.md § 1, § 5) explicitly defers exactly this judgment to /gsd-verify-work rather than ruling on it itself."
  - test: "Confirm the third full-suite failure (tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository) is correctly scoped as an out-of-phase, pre-existing-directory (.pytest-temp-verifier/) artifact rather than a Phase 17 defect, and decide whether nyquist_compliant: false is an acceptable closing state for this phase."
    expected: "A developer ruling on the disposition 17-RECONCILIATION-DECISIONS.md § 12 already investigated and recorded (root cause: .pytest-temp-verifier/ predates this plan, confirmed by this verification's own directory-timestamp check, Sep 11 16:09-16:10, versus Phase 17 execution starting 2026-09-12 01:53)."
    why_human: "17-06-SUMMARY.md's own coverage table marks this item human_judgment: true with the identical rationale — no automated check settles whether this scope determination is adequate; that is deliberately left to /gsd-verify-work."
---

# Phase 17: Execution Path & External Target Reconciliation Verification Report

**Phase Goal:** The current generic Hayes execution path's demo-readiness is determined from cited
evidence without rewriting it, and the external-target eligibility criteria are written down
without naming, evaluating, or authorizing any target.
**Verified:** 2026-09-12
**Status:** passed (closed 2026-09-12 after human UAT; see § Closure below)
**Re-verification:** No — initial verification

## Closure — 2026-09-12

This report was written `human_needed` with two items routed to human judgment. Both were ruled by
the developer in `17-UAT.md` on 2026-09-12, each answered `pass` verbatim, each given directly in
the orchestrator session running `/gsd-verify-work 17` rather than relayed through a subagent
prompt, and each recorded with its provenance:

1. **SC2 adequacy** — the Phase-17-snapshot substitution (`pre_milestone_identity: UNRESOLVED` plus
   the named `--manifest-check`) is accepted as the best achievable evidence, given that no
   committed pre-milestone state exists for the eleven untracked files. `UNRESOLVED` stands as
   recorded; it is **not** rounded up to VERIFIED.
2. **Third full-suite failure** — accepted as an out-of-phase artifact of the pre-existing
   `.pytest-temp-verifier/` directory, and `nyquist_compliant: false` accepted as this phase's
   closing state. The two-part nature of this item was disclosed before the ruling was given, so
   the `pass` closes both halves.

`status` was therefore moved `human_needed` → `passed` and `score` restated. One correction on the
record: the scoping citation reads "Phase 17 execution starting 2026-09-12 01:53", but the earliest
Phase 17 commits are 2026-09-11T23:20:44 and earlier — `01:53` describes the 17-06 session, not the
phase. The conclusion is unaffected (the directory's measured mtimes, Sep 11 16:09:37–16:10:30,
predate every candidate start time including the plan files themselves), and the inaccurate figure
is recorded here rather than silently corrected above.

**Digest refresh.** Closing the phase required ticking EXEC-01, EXEC-02 and TGT-01 in
`.planning/REQUIREMENTS.md`, which is the first entry in this report's own `covered_files`. That
edit staled the report by content fingerprint (observed: `verification.status` returned `stale`
immediately after the tick). `covered_digest` was therefore recomputed over the final file set with
the sanctioned verb — `gsd_run query verification.fingerprint {phaseDir} {covered_files...}` — and
its output copied verbatim: `v1:sha256:31a0f2f7…` → `v1:sha256:e7761ac3…`. It was **not**
hand-written and the covered file set is unchanged (31 files, same list). The tick-then-refresh
order is deliberate: refreshing before the tick would have re-staled the report.

## Summary

All six plans' artifacts exist, are substantive, are wired, validate against their own schemas,
and are independently corroborated by direct inspection (not just by reading SUMMARY.md claims).
No FAILED must-have was found; no debt marker, stub, or orphaned artifact was found. Two items are
routed to human judgment rather than scored VERIFIED or FAILED, because the phase's own closing
decision record explicitly defers them to `/gsd-verify-work` and because a genuine structural
limitation (no pre-milestone git history for untracked files) makes SC2 only partially checkable
by any test that could exist.

## Goal Achievement — ROADMAP Success Criteria

### SC1 — "The report cites evidence for each of the six § 8 questions..."

**Status: ✓ VERIFIED**

Directly inspected `generated/demo/demo_0_execution_path_reconciliation.json`: it carries exactly
six answers, `Q1..Q6`, in order, each with `answer ∈ {YES, NO, PARTIAL}` and at least one citation
(a `tests/<file>.py::<test>` or `<path>:<line>` reference). Measured directly (not copied from a
SUMMARY):

```
[('Q1','NO'), ('Q2','YES'), ('Q3','PARTIAL'), ('Q4','NO'), ('Q5','YES'), ('Q6','NO')]
```

This matches every plan SUMMARY's own reported figures exactly, and matches
`17-RECONCILIATION-DECISIONS.md` § 3's D17-08 expected-vs-measured table (no divergence). The
artifact validates against `schemas/demo0_execution_path_reconciliation.schema.json` with **0
errors** (`Draft202012Validator` run directly by this verification, not merely claimed). Citation
resolution, uncited-answer refusal, and independent-evidence re-derivation
(`test_each_answer_agrees_with_its_evidence`, which never calls the module's own predicates) are
each backed by a named, collected test; a targeted run of a representative subset
(`byte_identical_to_v2_1`, `an_answer_without_a_citation_is_refused`, `phase_seventeen`) passed (5
passed) when run directly by this verification.

### SC2 — "A single explicit conclusion... a check proves cli.py, the evaluator registry module, and every evaluator family module are byte-identical to their pre-milestone state."

**Status: ⚠️ PARTIALLY VERIFIED — routed to human judgment**

**The conclusion half is fully verified.** `generic_cli_demo_ready = false` is derived (never a
literal — confirmed by regex scan finding no `"generic_cli_demo_ready": (True|False)` in the
module source) from the six answers by `derive_generic_cli_demo_ready`, and the ordered minimum
gap (`GAP-PUB, GAP-Q1, GAP-Q2, GAP-Q3, GAP-Q5, GAP-Q6`) names only absent capabilities, not code or
effort. Both are pinned by a mutation-kill test
(`test_flipping_any_single_answer_changes_the_conclusion_or_gap`) proving no answer is inert;
verified present and collected, and a targeted run of the mutation-kill subset
(`flipping_any_single_answer`, `every_declared_mutant`) passed directly under this verification.

**The tracked-file byte-identity half is fully verified — independently, not just by test.** I ran
directly:

```
git diff --quiet 85ddb92825ec5f6484c425fdd9d34ec68057b6d9 -- src/hayes_verify/cli.py \
  src/hayes_verify/orchestration.py src/hayes_verify/collectors.py src/hayes_verify/evaluators.py \
  src/hayes_verify/contracts.py src/hayes_verify/provenance.py src/hayes_verify/__init__.py
```

Exit code `0` — `cli.py` and its whole tracked closure are byte-identical to the `v2.1` tag
commit. `git rev-parse "v2.1^{commit}"` confirms `85ddb92825ec5f6484c425fdd9d34ec68057b6d9` is the
correct pin.

**The registry/family-module half cannot be literally satisfied, and the phase discloses this
rather than papering over it.** `src/hayes_verify/evaluator_registry.py` and every
`src/hayes_verify/evaluator_families/*.py` module are untracked — `git ls-files -- src/hayes_verify
/evaluator_families` and the registry path print nothing, confirmed by this verification and by
every plan's own stated measurement. There is therefore no committed "pre-milestone state" for
these files anywhere in this branch's history to check byte-identity against; SC2's literal
wording cannot be satisfied by any check, honest or otherwise, for this half. Phase 17's
substitute: a write-once SHA-256 manifest snapshotted at the phase's first commit
(`generated/demo/demo_0_evaluator_code_manifest.json`, `recorded_at_head_commit
=735d7fc77717357ac3d7ff8101e6606cbe42d7c2`), explicitly recording
`pre_milestone_identity: UNRESOLVED` with a stated reason, plus a named re-check command
(`--manifest-check`) I ran directly and confirmed reports `"status": "MATCH"`, exit `0`, against
the current working tree.

This is a well-built, honestly-labelled best-effort substitute — not a shortcut and not a false
claim — but it is not what SC2's literal text asks for, and the phase's own closing record
(`17-RECONCILIATION-DECISIONS.md` §§ 1, 5) explicitly leaves the adequacy question to
`/gsd-verify-work` rather than ruling on it. I am routing this to human verification rather than
marking it FAILED (the team did not skip or fake the check; the check that would satisfy the
literal wording cannot exist) or VERIFIED (the literal wording is not met for two of the three
named artifacts).

### SC3 — "The eight § 11 external-target eligibility criteria are written down... nothing external was contacted... Telerik, PBCONNECT, Hometown, and Bluto explicitly recorded as not authorized."

**Status: ✓ VERIFIED**

Directly inspected `generated/demo/demo_0_external_target_criteria.json`:
`criteria_evaluated: false`, exactly 8 criteria (`TGT-CRIT-01..08`), `candidates: []`,
`external_target_class: "BLOCKED"`, and `not_authorized_by_roadmap_mention` names exactly
`["Telerik", "PBCONNECT", "Hometown", "Bluto"]` in that order. Validated against
`schemas/demo0_external_target_criteria.schema.json` with **0 errors**, run directly.

**Independently re-derived the roadmap citation counts** (not trusting the artifact or the
SUMMARY): a direct `grep -noiE` over
`EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` for each of the four
names gives Telerik lines `124,126,199,203,226,359,595` (7), PBCONNECT `176,199,228` (3), Hometown
`228` (1), Bluto `66,228,371` (3) — **14 hits across exactly 11 distinct lines**, matching the
artifact's `occurrence_count` figures and `roadmap_distinct_line_count = 11` exactly.

**"Nothing external was contacted" is independently corroborated, not just test-claimed.** I
directly inspected every top-level `import`/`from` line in both new modules
(`src/hayes_verify/demo0_execution_path_reconciliation.py`,
`src/hayes_verify/demo0_external_target_criteria.py`): only stdlib (`argparse`, `ast`, `hashlib`,
`json`, `os`, `re`, `sys`, `pathlib`, `typing`), `jsonschema`, and two internal `hayes_verify`
modules (`demo0_git_reader`, `demo0_source_classifier`) — no `socket`, `urllib`, `http`,
`requests`, or `ssl` anywhere. I also directly inspected
`hayes_verify.demo0_git_reader.ALLOWED_GIT_VERBS` and confirmed it is still exactly
`{status, describe, rev-parse, cat-file, ls-files, check-ignore}` — no verb was added. A targeted
run of the confinement/BLOCKED/no-candidate test subset passed directly under this verification (3
passed).

## Artifact Verification

| Artifact | Exists | Substantive | Wired | Schema-valid | Status |
|---|---|---|---|---|---|
| `src/hayes_verify/demo0_execution_path_reconciliation.py` | ✓ | ✓ (83.6 KB, exports match plan) | ✓ (imported by its own tests, CLI entry point runs) | n/a | ✓ VERIFIED |
| `src/hayes_verify/demo0_external_target_criteria.py` | ✓ | ✓ (27.0 KB) | ✓ | n/a | ✓ VERIFIED |
| `generated/demo/demo_0_evaluator_code_manifest.json` | ✓ | ✓ (11 files, UNRESOLVED disclosed) | ✓ (read by `--manifest-check`) | n/a | ✓ VERIFIED |
| `generated/demo/demo_0_execution_path_reconciliation.json` | ✓ | ✓ | ✓ | 0 errors | ✓ VERIFIED |
| `generated/demo/demo_0_external_target_criteria.json` | ✓ | ✓ | ✓ | 0 errors | ✓ VERIFIED |
| `schemas/demo0_execution_path_reconciliation.schema.json` | ✓ | ✓ (closed, enums tied to constants) | ✓ | valid Draft 2020-12 | ✓ VERIFIED |
| `schemas/demo0_external_target_criteria.schema.json` | ✓ | ✓ | ✓ | valid Draft 2020-12 | ✓ VERIFIED |
| `tests/test_demo0_execution_path_reconciliation.py` (34 tests) | ✓ | ✓ | ✓ | n/a | ✓ VERIFIED |
| `tests/test_demo0_execution_path_reconciliation_mutation_kills.py` (9 mutants) | ✓ | ✓ | ✓ | n/a | ✓ VERIFIED |
| `tests/test_demo0_execution_path_reconciliation_schema.py` (119 tests) | ✓ | ✓ | ✓ | n/a | ✓ VERIFIED |
| `tests/test_demo0_external_target_criteria.py` (14 tests) | ✓ | ✓ | ✓ | n/a | ✓ VERIFIED |
| `tests/test_demo0_external_target_criteria_schema.py` (29 tests) | ✓ | ✓ | ✓ | n/a | ✓ VERIFIED |
| `.planning/phases/.../17-RECONCILIATION-DECISIONS.md` | ✓ | ✓ (12 sections, D17-01..D17-17, no un-authored ruling) | ✓ (citations resolve, checked by test) | n/a | ✓ VERIFIED |

Direct collection count check (not trusted from SUMMARY): `pytest --collect-only` over the five
Phase 17 test files reports **201 tests collected**, matching `17-RECONCILIATION-DECISIONS.md` §
12's stated figure exactly.

## Behavioral Spot-Checks (run directly by this verification, targeted named tests only — no full suite)

| Behavior | Command | Result | Status |
|---|---|---|---|
| Tracked closure byte-identical to v2.1 | `git diff --quiet 85ddb928...c5f6484c425fdd9d34ec68057b6d9 -- <7 paths>` | exit 0 | ✓ PASS |
| Wave 2D baseline unperturbed | porcelain `^ M` count | `7` | ✓ PASS |
| Manifest re-check | `--manifest-check` | `status: MATCH`, exit 0 | ✓ PASS |
| Byte-identity + citation-refusal tests | `pytest -k "byte_identical_to_v2_1 or an_answer_without_a_citation_is_refused or phase_seventeen"` | 5 passed | ✓ PASS |
| Mutation-kill no-inert-answer proof | `pytest -k "flipping_any_single_answer or every_declared_mutant"` | 2 passed | ✓ PASS |
| TGT-01 confinement / BLOCKED / no-candidate | `pytest -k "roadmap_name_anywhere_else or external_target_class_is_blocked or no_target_is_named"` | 3 passed | ✓ PASS |
| Both artifacts schema-valid | `Draft202012Validator(...).iter_errors(...)` | `EXEC errors 0`, `TGT errors 0` | ✓ PASS |
| Wave 2D commits and v2.1 tag exist and resolve | `git cat-file -t <4 refs>` | all `commit`/`tag` | ✓ PASS |
| v1.10 tree contents match the D17-04 "absent, not different" correction | `git ls-tree -r v1.10 -- evaluator_families/` | exactly 5 files (matches the SUMMARY's claim that 5 more are absent, not different) | ✓ PASS |
| Roadmap name-line counts | `grep -noiE <name>` over the roadmap doc | 7/3/1/3 hits, 11 distinct lines | ✓ PASS |
| No network-capable import in either new module | direct source inspection | only stdlib + jsonschema + 2 internal modules | ✓ PASS |
| Git verb allowlist unchanged | direct source inspection of `ALLOWED_GIT_VERBS` | exactly the 6 declared verbs | ✓ PASS |
| `.pytest-temp-verifier/` predates Phase 17 (third full-suite failure's claimed root cause) | `ls -la .pytest-temp-verifier` | directory timestamps Sep 11 16:09-16:10, before Phase 17's first commit (2026-09-12 01:53) | ✓ PASS |

## Requirements Coverage

| Requirement | Source Plans | Status | Evidence |
|---|---|---|---|
| EXEC-01 | 17-01, 17-02, 17-03, 17-05, 17-06 | ✓ SATISFIED | Six cited answers, D17-08 agreement, no-answer-inert mutation proof, all independently corroborated above |
| EXEC-02 | 17-01, 17-02, 17-03, 17-05, 17-06 | ⚠️ PARTIALLY SATISFIED (see SC2) | Conclusion + gap derivation fully verified; tracked byte-identity fully verified; untracked byte-identity structurally unresolvable, disclosed as UNRESOLVED with a named substitute check |
| TGT-01 | 17-01, 17-04, 17-05, 17-06 | ✓ SATISFIED | Eight criteria, empty candidates, BLOCKED class, four-name exclusion by line citation, no-contact independently corroborated above |

No orphaned requirements: REQUIREMENTS.md's traceability table maps exactly these three IDs to
Phase 17, and every plan's frontmatter `requirements:` list is drawn from this set. (The
traceability table itself still reads "Planned" rather than "Complete" for all three — this is a
bookkeeping tick the orchestrator/phase-close owns, not evidence of incompleteness; this
verification does not write to REQUIREMENTS.md.)

## Anti-Patterns Found

None. `grep -n -E "TBD|FIXME|XXX"` and a placeholder/stub-language scan over both new modules and
all five new/modified test files returned no matches. No debt-marker gate issue.

## Code Review Cross-Reference (17-REVIEW.md)

0 critical, 7 warning, 3 info findings — independently read in full. All seven warnings are the
same shape: a claim, citation, or comment that is correct **today** but has no executable check
that would catch drift (e.g. `SECTION_7_SOURCE`'s hand-typed line citation has no re-verification
against the live spec, unlike sections 8 and 11's own verbatim-refusal checks in the same modules;
two shortfall strings hardcode a fact the module computes but never cross-checks). None of the
seven is a currently-failing assertion, a stub, or a fabricated result — they are legitimate
robustness/precision gaps the reviewer correctly flagged as WARNING, not BLOCKER. They do not bear
on any of the three ROADMAP success criteria and are not reasons to withhold phase-goal
achievement, but they are worth the developer's attention as follow-up (WR-06 in particular is the
one item in this phase that comes closest to the CLAUDE.md threat-model pattern the project is
most sensitive to — an unreviewed citation with no enforcing check — and should probably get a
named test or an explicit `accept` disposition in a follow-up).

## `nyquist_compliant: false` (17-VALIDATION.md) — assessed, not re-run

The phase's one full-suite run (spent; this verification did **not** re-run it, per binding
constraints) reported `3 failed, 1936 passed in 706.00s`. Two failures match
`16-MATRIX-DECISIONS.md` § 11's accepted residual node-for-node — not reopened, correctly. The
third (`tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_
repository`) is disclosed as caused by a pre-existing, out-of-scope, untracked directory
(`.pytest-temp-verifier/`) tripping the sweep's pinned-unreadable-path allowlist — not a Phase 17
code or artifact defect. I independently confirmed `.pytest-temp-verifier/`'s file timestamps
(Sep 11 16:09-16:10) predate Phase 17's first commit (2026-09-12 01:53), which is consistent with
the SUMMARY's disposition. `17-06-SUMMARY.md`'s own coverage table already marks this item
`human_judgment: true` with the same rationale — I am not overriding that; I am corroborating the
underlying fact the human judgment will be exercised over.

## Human Verification Required

### 1. SC2 adequacy: Phase-17-snapshot substitute vs. "byte-identical to pre-milestone state"

**Test:** Review `17-RECONCILIATION-DECISIONS.md` § 5 and this report's SC2 section, and decide
whether the Phase-17-snapshot manifest + `UNRESOLVED` disclosure + named `--manifest-check` is an
acceptable way to satisfy the roadmap's SC2 clause for the untracked evaluator registry and family
modules, given that no committed pre-milestone state for those files exists anywhere in this
branch's history to check against.
**Expected:** Either an override accepting the substitution (SC2 effectively closed for the
tracked files, with the untracked-file gap formally acknowledged as structurally unresolvable), or
a determination that further work is required before Phase 17 can be considered to satisfy SC2 in
full.
**Why human:** No test can adjudicate whether a disclosed, structural limitation is an acceptable
substitute for a literal requirement — the phase's own closing record explicitly defers this
judgment rather than ruling on it.

### 2. Third full-suite failure disposition and `nyquist_compliant: false`

**Test:** Confirm the `.pytest-temp-verifier/`-rooted disposition of the third full-suite failure
is correctly scoped as out-of-phase, and decide whether `nyquist_compliant: false` (with this
recorded reason) is an acceptable phase-close state.
**Expected:** A ruling matching or superseding `17-06-SUMMARY.md`'s own `human_judgment: true`
item.
**Why human:** Same as above — explicitly flagged by the phase's own coverage record as requiring
`/gsd-verify-work`'s judgment, not an agent's.

## Gaps Summary

No gaps found. Nothing in this phase is missing, stubbed, unwired, or falsely claimed. Both items
above are disclosed limitations the phase's own artifacts already surface honestly (not concealed
defects this verification discovered) — they are routed to human judgment because the phase's own
closing decision record explicitly asks for that judgment, and because one of them (SC2's untracked
half) is a genuine historical impossibility rather than a shortcut.

---

*Verified: 2026-09-12*
*Verifier: Claude (gsd-verifier)*
