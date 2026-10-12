---
phase: 38-closing-gate-run-request-blocking-ruling
plan: 04
subsystem: testing
tags: [gate-01, draft-amendment, not-applied, claude-md-pin]
requires: [38-03]
provides:
  - docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md
  - tests/demo3_run_request_draft.py (render_draft_amendment, bind_slots, slot_problems, applied_problems, claude_prefix_problems)
affects: [38-07, 38-08, 38-11]
key-files:
  created:
    - tests/demo3_run_request_draft.py
    - tests/test_demo3_run_request_draft.py
    - docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md
  modified:
    - tests/suite_shards.json
    - .planning/phases/38-closing-gate-run-request-blocking-ruling/38-RED-OBSERVATIONS.md
requirements: [GATE-01]
completed: 2026-10-11
---

# Phase 38 Plan 04: Draft Scope amendment Summary

A draft CLAUDE.md Scope amendment is rendered by code from the request record, headed
`AGENT DRAFT -- NOT ADOPTED`, stating it authorizes no run, with four literal slots (owner slot
unbound, no words of approval), and two named checks prove it is not applied to CLAUDE.md and that
CLAUDE.md's existing bytes are unedited.

**For the developer to see:** `test_claude_md_is_unedited_in_place` is a new standing pin on
CLAUDE.md's first 9477 bytes (sha256 615e609a...da9cb1). Bytes appended after them pass; any change
inside them, a line-ending change included, fails. An adopted amendment must therefore be appended.

## Commits
- acc85a117f feat(38-04): draft renderer, draft file, 8 tests, shard row
- 1ff4c65722 test(38-04): not-applied and unedited-in-place checks (10 tests total)
- 6703791252 docs(38-04): task 1 ledger
- e407a2d23d docs(38-04): task 2 ledger

## Measured vs pre-registered
- CLAUDE.md at HEAD: 9477 bytes, sha256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`,
  0 CR bytes, unmodified in `git status` throughout (equal to the plan).
- `CLAUDE_PREFIX_LENGTH` 9477; `CLAUDE_PREFIX_SHA256` as above.
- Draft file sha256 `031b91d33b1613bafb1bd09434951b62064c6611453c643f60111dd0ff3630ae`; it cites the
  request record digest `7571ec3cc64d0d558117f4164a2d27a130e4756f003ce778dcac3899ff2d9cf0`, equal to
  the 38-03 record.
- Draft counts read from the record: live_reachable 0 of 21 and 0 of 21; nine List B codes; four
  List A templates; six classes.

## Results (pytest's own lines)
- Task 1 verify (`-rA`): `8 passed in 0.73s`
- Task 2 verify (`-rA`): `10 passed in 0.68s`; ten PASSED lines by node id
- Pin run (draft, run_request, w1_reach, w1_request, demo1a_phase28_governance,
  suite_shard_partition, demo1b_consumption_record, lint_line_length_regression,
  demo3_fixture_run_file_hygiene): `377 passed in 511.88s (0:08:31)`
- Acceptance 1 printed `True [1, 1, 1, 1] [] 0`
- Acceptance 2 printed `[] [] 9477 True`
- `git diff --quiet 139e4e687d HEAD -- CLAUDE.md src docs/demo1a docs/demo1b ...request files`: EXIT=0
- `git diff --quiet -- CLAUDE.md`: EXIT=0; `git status --porcelain -- CLAUDE.md | wc -l`: 0
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`: EXIT=0
- ruff on the two Python files: `All checks passed!`; `_reach_offenders` on each: `{}`
- RED: three on-disk disarms (`slot_problems`, `applied_problems`, `claude_prefix_problems`), each
  `1 failed` on its named node, each restored with sha256 equal to its backup (ledger).

## Deviations from Plan
1. **Pass count.** None; the counts are exactly `8 passed` and `10 passed`.
2. **Whitespace comparison.** The plan says `applied_problems` compares the "collapsed form". I
   remove all whitespace from both sides, because a wrapper that breaks at a hyphen would turn
   `DEMO3-SCOPE-DRAFT-001` into `DEMO3- SCOPE-...` and escape a collapse-to-one-space comparison.
   Stricter; nothing loosened. The test re-wraps with the default `textwrap` settings.
3. **Test-authoring fix.** My first version of the carried-over test altered a clause by replacing the
   word "the", which the bounds clause lacks; corrected before the first commit.
4. **Ledger commits.** Task 1's ledger entry was committed alone after the feature commit as
   specified; the Task 2 ledger likewise after the pin run.
5. Every on-disk disarm was permitted by the runtime; no in-memory substitution was used.
6. The pin run used the Bash `run_in_background` option; completion was awaited through the final
   summary line and no test process was left running.

## Auth gates
None.

## Known Stubs
None. The four slots are the draft's stated unbound state, bound only after a ruling.

## Threat Flags
None. No network surface, endpoint, auth path or file-access change. The draft module imports only
`hashlib`, `pathlib`, `typing` and the 38-03 builder; `import_problems(..., strict=True)` is `[]`.
CLAUDE.md was only read; no ruling, owner text or approval wording was authored.

## Tracking state
Porcelain count is N0 (267) at HEAD after the last commit; this uncommitted SUMMARY makes it 268.

## Self-Check: PASSED
Created files exist; commits acc85a117f, 1ff4c65722, e407a2d23d (and the Task 1 ledger commit) are in
history; no test process left running.
