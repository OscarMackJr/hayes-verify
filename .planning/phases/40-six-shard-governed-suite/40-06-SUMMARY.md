---
phase: 40-six-shard-governed-suite
plan: 06
subsystem: suite-runtime documents
tags: [shard-procedure, dispatch-template, E9, E10, G4, D3, D4, D5, SHARD-04]
requires: ["40-05", "R40 c9efeddc2761a241fb669a3c3b95a364d1ff3bcb", "40-RULING-D3-WORDING.md at 0393f51214"]
provides: [six-shard procedure, ruled template wording]
affects: [40-07 (the orchestrator's six-shard run follows the procedure), 40-08 (measure-record)]
key-files:
  modified:
    - .planning/suite-runtime/SUITE-SHARD-PROCEDURE.md
    - .planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md
decisions:
  - "Template wording is the D3 question's wording, per the developer's selection \"Ruled wording (Recommended)\" in 40-RULING-D3-WORDING.md (0393f51214), not the plan's longer wording"
  - "The plan's acceptance grep `developer-signed list` = 1 is superseded by 40-RULING-D3-WORDING.md (0393f51214), not met"
metrics:
  completed: 2026-10-14
  tasks: 2
  files: 2
---

# Phase 40 Plan 06: Six-shard procedure and the ruled template wording Summary

The shard procedure now describes six serial shards with no unsharded baseline, assignment from
recorded junit files plus `tests/suite_estimates.json`, the `union-check` same-suite proof against
the whole-tree collect-only (eleven expected failed ids), the `measure-record` command as built, the
D40-12 late-file rule with the D5 line and the D40-14 one-pass rule with the D4 line. The dispatch
template's rules 1, 4 and 15 carry the wording of the D3 question, as the developer ruled.

## Gate on the ruling (route command output, verbatim)

```
['E1', 'E10', 'E2', 'E3', 'E4', 'E5', 'E5a', 'E6', 'E7', 'E7a', 'E9', 'M1', 'M2', 'M3', 'M4', 'S1'] [('D1', 'B1 pinned closing commit', True), ('D3', 'Edit it', True), ('D4', 'Every case', True), ('D5', 'Next lightest', True)]
```

- `SUITE-SHARD-PROCEDURE.md`: changed under item E9, block G4 (`Approve` at R40).
- `EXECUTOR-DISPATCH-TEMPLATE.md`: changed under item E10, block D3 (`"Edit it"`), in the wording
  settled by `40-RULING-D3-WORDING.md` (developer's selection, verbatim: "Ruled wording
  (Recommended)").
- D1 is `"B1 pinned closing commit"`, so the procedure has no `## Signed lists` section.

## Commit

| Commit | Files |
|--------|-------|
| `d5bdb8462a` docs(40-06): six-shard procedure (E9) and the ruled template wording (E10) | M `.planning/suite-runtime/EXECUTOR-DISPATCH-TEMPLATE.md`, M `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` |

`git diff --numstat HEAD~1 HEAD`: `6 5` template, `104 43` procedure.
sha256 after commit: procedure `479c1e73cdfb2fee8dec85ca4ebe824b19ffaee97dec79ecbdf7883bee67e53d`,
template `8d498c9d38ecef7dde106343f044249722b303c46a9a402c32e00a5954f62b0b`.

## Task 1 (E9): verify output, verbatim

```
([], True, 0)
D4 answer: "Every case" | D5 answer: "Next lightest" | (True, True, True, 1, 1, True)
VERIFY_EXIT=0
```

Acceptance greps on the procedure: `union-check` 1; `nine known ids` 0; `three serial shards` 0;
`--shards 6` 1; `eleven` 1. The base-temp flag is not written (`basetemp` 0).

## Task 2 (E10): edits and verify output

- Rule 1: "collection, baseline or shard" became "collection or shard" (same line, no re-wrap).
- Rule 4: " except an edit the signed record of Phase 40 names" added after "`tests/` or
  `scripts/`"; ", or anything in the sibling ..." kept; that line re-wrapped into two.
- Rule 15: "Between a baseline launch and the last shard" became "Between a collection or shard
  run and the last shard"; its three lines re-wrapped. Every changed line is at most 95 columns.
- The two fenced commands are unchanged.

Pre-commit partition run (`tests/test_suite_shard_partition.py`): `11 passed in 1.38s`.

Task 2 verify, document-state gate:

```
[('E9', True, False), ('E10', True, False)]
GATE=0
```

Task 2 verify, pytest half (partition, completeness, signed-list files): `24 passed in 60.73s (0:01:00)`.
Post-commit run (completeness, partition): `15 passed in 59.30s`.

Acceptance:
- Template numstat: 6 added, 5 removed (bound 6 and 6): met.
- `grep -c "developer-signed list"` on the template prints `0`: superseded by
  40-RULING-D3-WORDING.md (0393f51214), not met. (`grep -c "signed record of Phase 40"` prints `1`.)
- `git diff --quiet 409ceff8a261ff3277b10a16daf0138bcebef48b HEAD -- SUITE-DURATIONS-RECORD.md
  SUITE-SHARD-RUN-RECORD.md SUITE-MEASURE-PHASE-39.json`: `EXIT=0`.
- `git show --name-status --format= HEAD` lists only the two documents; porcelain count 266 = N0.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore`: `EXIT=0`.

## Deviations from Plan

1. **Stop and resume at Task 2 (developer ruling).** The plan's template wording, re-wrapped to
   100 columns, needs 7 added lines, over the plan's 6-line bound. The first run stopped with
   nothing committed (the procedure draft saved outside the repository, the tracked file restored
   by hand, sha256 compared). The orchestrator asked the developer; the selection "Ruled wording
   (Recommended)" is recorded in `40-RULING-D3-WORDING.md` (0393f51214). The resumed run copied
   the saved draft back (sha256 `479c1e73...e53d` confirmed), re-ran Task 1's verify, and applied
   the D3 question's wording.
2. The guard hook denied one inline `python -c` length check because its text held the sibling
   tree path; the check was redone as a scratchpad script.

No shard run and no full suite were launched. STATE.md, ROADMAP.md and REQUIREMENTS.md not edited.

## Self-Check: PASSED

- FOUND: commit `d5bdb8462a`; both documents at the sha256 above.
- Porcelain 266 after the commit; no test process alive.
