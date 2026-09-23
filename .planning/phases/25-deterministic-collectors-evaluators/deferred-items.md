# Phase 25 deferred items (out-of-scope discoveries)

Recorded by the 25-01 executor per the SCOPE BOUNDARY rule: pre-existing failures in files this
plan did not touch are logged here, not fixed here.

## DI-25-01: two `demo_0_external_target_criteria.json` byte-unchanged failures

`tests/test_demo1a_demo0_byte_unchanged.py::test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob[generated/demo/demo_0_external_target_criteria.json]`
and its sibling
`::test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact[generated/demo/demo_0_external_target_criteria.json]`
fail on the full `tests/test_demo1a_*.py` glob run made during 25-01 Task 3.

`generated/demo/demo_0_external_target_criteria.json` was last committed at `020ee79804`
("feat(17-04): quote section 11 criteria, exclude four roadmap names, BLOCKED class"), 2026-09-12
-- Phase 17, weeks before Phase 25 began. `git status --porcelain -- generated/demo/demo_0_external_target_criteria.json`
reports no local modification. Nothing in 25-01 reads, writes, or cites this file. Not fixed here;
recorded as observed, pre-existing drift for whoever next reconciles the v3.0 byte-identity
baseline.

## DI-25-02: one `dependency_supply_chain_batch_registry.json` untracked-row hash mismatch

`tests/test_demo1a_reconciliation.py::test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row`
fails on the row for `generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json`,
expecting `UNTRACKED_DIFF` where the fixture's recorded `presence_class` reads `UNTRACKED_SAME`.

This file is unrelated Wave 2D work, tracked as dirty in this worktree since before this session
began (`git status` at session start: `M generated/wave2d/evaluator-expansion/dependency_supply_chain_batch_registry.json`).
Its content has moved since whatever `origin_blob` a fixture recorded it against. Nothing in 25-01
reads, writes, or cites this file, and CLAUDE.md's protected-worktree rule forbids touching
unrelated Wave 2D paths in this milestone. Not fixed here.

## DI-25-03: `.claude/hooks/guard.py` and `sweep.py` are ungated and outside `scripts/`

`tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree`
fails: the ungated remainder (`all_tracked - gated`) is no longer entirely under `scripts/`, naming
`.claude/hooks/guard.py` and `.claude/hooks/sweep.py`. `git log -1` on each shows they were
committed the same day as this session ("fix(hooks): ..." commits, e.g. `1703e5ac0d`), before
25-01 was dispatched, by tooling infrastructure unrelated to `hayes_verify` product code. This
plan's standing constraint records the pre-25-01 baseline as `1 failed, 7 passed`; the actual
measured pre-25-01 baseline (checked before Task 1's first commit) was already `2 failed, 6 passed`
for this same reason. Not fixed here: `12-LINT-MEASUREMENT.md`'s residual and the ruff config
surface are Phase 12 artifacts, well outside this plan's file set, and CLAUDE.md's protected
worktree constraint does not authorize editing `.claude/hooks/`. The invariant this plan owns --
the three single-token carve-out arrivals staying identical to the pre-25-01 baseline, with none in
a Phase 25 file -- continues to hold and is verified separately in 25-01-SUMMARY.md.

## Net effect on the DEMO-1A glob's pre-registered figure

25-CONTEXT.md pre-registers the post-25-01 `tests/test_demo1a_*.py` glob at **1301 passed**. The
glob genuinely collects 1301 tests (confirmed by `--collect-only`). A real, in-scope failure was
found and fixed in the same run (see 25-01-SUMMARY.md's Deviations section:
`PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` widened from 13 to 15 members). After that fix,
the two clusters above (DI-25-01, DI-25-02) are the only remaining failures, and neither is caused
by, nor fixable from within, this plan's file set. The glob's honestly reported result is
**3 failed, 1298 passed**, not the pre-registered 1301 passed. This is disclosed rather than the
pin being adjusted to fit, per this plan's own instruction: "If either run disagrees, stop and
report the runner's own summary line. Do not adjust a pin to fit."


## DI-25-04: `_usable_records` does not de-duplicate by `evidence_record_id` (review WR-02)

Raised by the phase-25 code review as a Warning, and **deferred by developer ruling 2026-09-23**
after the review could not find a live path to it.

`demo1a_control_evaluators._usable_records` does not de-duplicate by `evidence_record_id`. Two
literal-duplicate records would therefore clear `EVIDENCE_MINIMUM_RECORD_COUNT` (2) while
`evidence_citations` -- built as `sorted(set(usable_ids))` -- collapses them to a single id. The
count that decides INSUFFICIENT and the citations that justify the result would disagree.

Why it is deferred rather than fixed: the acquisition seam's own `_every_record_id_is_unique` gate
should prevent duplicate-id records from ever reaching a collector, so no reachable path was
demonstrated. This is a defence-in-depth gap, not a proven defect. Fixing it would mean editing the
evaluators' condition logic -- the most governed code in the phase -- to close a hole nobody can
currently reach.

For whoever picks this up: the fix is to de-duplicate in `_usable_records` itself, so the count and
the citations derive from the same de-duplicated population by construction. A test should assert
that a bundle of two identical records yields INSUFFICIENT, not a clean pass.

## DI-25-05: an `EVIDENCE_MISSING` result can carry non-empty `evidence_citations` (review IN-02)

Raised by the phase-25 code review as an Info item; recorded here so a later phase does not trip
over it unexamined.

When a bundle carries a mix of usable and unusable records, `_missing_evidence` fires (because
`len(usable) != len(records)`) while `_control_result_of` still cites the usable ones. The result
then reads as "evidence is missing" while simultaneously citing evidence, which is a
self-contradictory rationale even though each half is individually correct.

This is a design question rather than a defect: it may be exactly right to cite what *was* found
while reporting that something is absent. It needs a developer ruling on which reading the
rationale should carry, not a unilateral code change. Low reachability, given the upstream record
validation that makes a partially-unusable bundle unlikely.


## Ruling provenance for the deferrals above

Added 2026-09-23 in response to phase-25 verification, which returned `human_needed` on exactly
this point: the deferrals cited "developer ruling 2026-09-23" with no verbatim quote or session
reference, while D25-01..07 each quote the developer's own words. CLAUDE.md forbids an agent
recording a ruling that was not given, so an unattributed citation is a governance problem even
when the ruling behind it is real. It is recorded properly here rather than removed: the converse
CLAUDE.md rule -- never un-record a ruling that WAS given -- applies with equal force.

Both rulings were given by the developer in the orchestrator's own `AskUserQuestion` prompts during
the phase-25 execution session, and are adjudicated from that result directly. Neither was relayed
through a subagent. The developer's response in each case was the selection of a named option; the
option labels are quoted verbatim below, with the text they carried.

**Ruling 1 -- DI-25-03 (`.claude/hooks` lint-gate-surface drift). Given 2026-09-22.**

Question put: "Gating in the ruff config can't fix this. How do you want to handle the
.claude/hooks lint-gate drift (DI-25-03)?"

Selected, verbatim: **"Leave it as DI-25-03"**

That option's text: "Accept that Phase 25's final full-suite gate in plan 25-03 will read 1 failed
here, with the cause recorded and attributed. Nothing changes now; the item is triaged before
milestone close. Lowest risk to the running phase."

Note the developer's instruction was given against a stated finding that the literal request --
gating in the ruff config -- could not work, because the failing assertion derives its surface from
a git pathspec rather than from ruff configuration, and because `pyproject.toml` is out of scope
under 25-CONTEXT.md's own boundary citing D25-01/D25-07.

**Ruling 2 -- WR-02 (DI-25-04) and, by extension, IN-02 (DI-25-05). Given 2026-09-23.**

Question put: "CR-01 is fixed. How do you want the two Warnings handled before Phase 25 closes?"

Selected, verbatim: **"Fix WR-01, defer WR-02 (Recommended)"**

That option's text: "Convert the bare assert to a raise via the same _require_cardinality-style
pattern the project's IN-06 doctrine already uses, and add a standing test that no Phase 25 module
carries an ast.Assert node -- so it cannot regress. Leave WR-02 as a deferred item, since no live
path to it was found and the seam's uniqueness gate should prevent it."

Scope of what this ruling does and does not cover, stated so no later reader over-reads it:
- It covers fixing WR-01 and deferring WR-02. Both were done.
- It does **not** name IN-02. IN-02 was carried into the same deferral by the orchestrator, because
  it is an Info item of the same character -- a design question, not a defect. That is an
  **orchestrator decision under the developer's standing ruling of 2026-09-17**, not a developer
  ruling, and DI-25-05 should be read as such. A partial ruling closes only the part ruled on.
