---
phase: 23-supported-control-profile-its-approval-gate
plan: 09
status: complete
subsystem: demo1a-profile
tags: [profile, approval-gate, ruling, CR-01, IN-04, PROFILE-02, T-23-80, T-23-81, T-23-82, T-23-83, T-23-84, T-23-85, gap-closure]
requires:
  - src/hayes_verify/demo1a_profile_approval_gate.py (23-04/23-05: approved_profile_refusal, APPROVAL_GATE_REFUSAL_CODES, PHASE_TWENTY_THREE_RULING_RECORD_PATH, CAPABILITY_CONTROL_GATES)
  - docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json (23-08; read only, byte-unchanged)
  - .planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md (the developer's committed ruling; read only, byte-unchanged)
  - src/hayes_verify/demo1a_git_reader.py (read_commit, diff_tree_blobs, resolve_head_commit, read_blob_bytes; byte-unchanged)
  - src/hayes_verify/demo1a_profile_consumption_gate.py (Phase 21: blob_at_commit, ruling_record_problems; byte-unchanged)
provides:
  - src/hayes_verify/demo1a_profile_approval_gate.py - PROFILE_RULING_RECORD_COMMIT, PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT, _record_commit_is_the_ruled_commit; nine refusal codes; twelve capability pairs
  - tests/test_demo1a_profile_approval_gate.py - the two real-repository items closing CR-01 and the path-and-commit precedence leg (42 collected)
  - tests/test_demo1a_profile_ancestry.py - _first_ruled_version_problems with five named problem constants, its planted and load-bearing legs, and the module-sourced pin (12 collected)
affects: [24, 25, 26, 27]
tech-stack:
  added: []
  patterns:
    - "a governance pin that binds only the test tree does not bind the gate a consumer calls; move it into the module and have the test bind it back, so one pin serves both and neither can drift"
    - "a synthetic deployment rebinds the pin to its own throwaway commit, and the proof that the pin fires lives in the few items that run against the real repository -- a coverage fact worth stating, not a detail"
    - "a prose claim in a comment is replaced by the stronger executable assertion it was a proxy for, with the reason the weaker measurable one was not used instead"
    - "every declared problem constant gets a planted leg that fires it, so no constant is prose"
key-files:
  created:
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-09-SUMMARY.md
  modified:
    - src/hayes_verify/demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_approval_gate.py
    - tests/test_demo1a_profile_ancestry.py
    - .planning/phases/23-supported-control-profile-its-approval-gate/23-RED-OBSERVATIONS.md
decisions:
  - "The plan's part B enumerates 22 `_consumable_case` sites across 17 functions, which was reproduced exactly with `ast`. A twenty-third synthetic deployment builds its cases without the helper, so the first green run measured `1 failed, 41 passed` against the pre-registered 42. Recorded as measured, then closed by rebinding the pin there too, under the plan's own behavior clause. No record, profile or ruling was edited to make anything green."
  - "Part A declares five problem constants where the behavior clause names four planted legs. All five are planted: a declared constant with no leg that fires it is exactly the shape CLAUDE.md § Threat models forbids."
  - "The record's blob sha256 is deliberately not pinned beside the commit (accepted row T-23-84). A commit id already determines the blob at a path, and the commit pin fails closed under a history rewrite rather than open."
  - "The first parent and the absent-path cases are refused by Phase 21 codes, before the new Phase 23 check is reached. That is the documented precedence, not a gap -- both are still refusals."
metrics:
  started: 2026-09-20
  completed: 2026-09-20
  tasks: 2
  files: 5
---

# Phase 23 Plan 09: Pin the Ruling Record's Commit, and Assert the First-Ruled-Version Claim

`approved_profile_refusal` now binds the ruling record's **commit** as well as its path, so a
profile citing any commit but the one the developer's seven verbatim selections were recorded in
is refused `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`; and the test that pins that commit now
asserts every item ruled there, plus that no later commit changed the record.

## What CR-01 was, and what closing it changed

The gate proved that the cited ruling record was at `PHASE_TWENTY_THREE_RULING_RECORD_PATH`, and
then read what the record said **at whatever commit the profile itself named**. Nothing anywhere
constrained that commit. Because the M2 question line in the record is the only source of the ruled
controls digest, a single ordinary commit on the trusted branch editing the record -- replacing
`R1 sha256:fc4ba0cc...` with another digest -- together with a profile whose controls hash to that
digest and which cites the new commit, returned `None` and was consumed. That needs strictly less
capability than the already-disclosed T-21-98 residual.

The commit *was* pinned, but only in `tests/test_demo1a_profile_ancestry.py`, and only over this
repository's own document. Neither reached the gate a Phase 24-27 consumer calls.

The fix, in `src/hayes_verify/demo1a_profile_approval_gate.py`:

- `PROFILE_RULING_RECORD_COMMIT`, a `Final[str]`, declared beside the path pin.
- `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`, inserted into `APPROVAL_GATE_REFUSAL_CODES`
  immediately after `PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE` -- nine codes.
- `_record_commit_is_the_ruled_commit(profile)`, called from `approved_profile_refusal` immediately
  after `_record_path_is_phase_twenty_three`, reading the constant through the module's own global
  at call time so a rebinding of either is observed.
- The pair added to `CAPABILITY_CONTROL_GATES` -- twelve pairs.
- The module docstring extended with the new binding and with the reason the record's blob is
  deliberately **not** pinned as well.

`tests/test_demo1a_profile_ancestry.py` now binds `PROFILE_RULING_RECORD_COMMIT` from the module
rather than declaring a second literal, keeping the name exported so
`tests/test_demo1a_profile_checkpoint_record.py:46` imports it unchanged.

## The constraint the fix had to satisfy, measured

The already-committed profile cites the ruling commit and **still passes, unchanged**. Measured at
HEAD `f2f49cc040`, before Task 1's commit, with the bound interpreter:

    HEAD f2f49cc0409fd6641afef387f56cabd4de76e8d7
    PIN  3c8e899f0cc489028e50396e6c0dd38f7355289a
    CITED 3c8e899f0cc489028e50396e6c0dd38f7355289a
    REFUSAL None
    LOADED_EQUAL True
    CODES 9 PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT
    CAPABILITY_PAIRS 12

`EXIT=0`. `load_approved_profile` returns the document, equal to the strictly-read file on disk. No
`docs/demo1a/` record, review packet, ruling outcome or checkpoint record was edited; override 39's
`git diff --quiet` printed `EXIT=0` at both task boundaries. **The developer's ruling was read and
not re-asked, re-ruled, re-interpreted or discarded.**

## CR-01 reproduced, before and after

The same walk the orchestrator and the plan-checker ran: take the committed profile unchanged,
substitute each commit reachable from HEAD back to the ruling commit into
`approval.ruling_record.commit`, call `approved_profile_refusal` with `reachable_from` at HEAD.

| Cited commit | Before | After |
|---|---|---|
| the ruling commit `3c8e899f0c` (the real profile) | `None` -- consumed, correctly | `None` -- consumed, correctly |
| each of the **12** commits after it reachable from HEAD `f2f49cc040` | `None` -- consumed, wrongly | `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT`, 12 of 12 |
| the ruling commit's first parent `cac9dfe77f` | `PROFILE_APPROVAL_RECORD_NOT_RULED` | unchanged (a Phase 21 code, reached first) |
| a record path absent at the cited commit | a Phase 21 code | `PROFILE_APPROVAL_RECORD_NOT_AT_CITED_COMMIT` |

The orchestrator measured **11 of 11** at HEAD `59d381ec42`; one commit has landed since, so the
same walk reports **12 of 12**. The difference is the moving HEAD and nothing else. The record's
`git log` over its path still lists exactly the two commits `3c8e899f0c` and `2e3b25972e`.

The first-parent and absent-path rows are refused by **Phase 21** codes, before the new Phase 23
check is reached. That is the documented precedence -- the Phase 21 gate runs first and its code is
returned unchanged -- and both are still refusals.

## What IN-04 was, and what closing it changed

`::test_the_pinned_profile_ruling_commit_is_the_first_ruled_version_of_the_record` asserted
`any(label is not None for label in selections.values())`. One ruled item satisfied it, under a
name claiming the commit is the *first ruled version* of the record. Separately, a comment asserted
that `git log --format=%H -- <path>` "lists exactly two commits" -- prose with nothing enforcing
it, the CLAUDE.md § Threat models shape in miniature.

- `_first_ruled_version_problems`, keyword-only, pure over its arguments and performing no git
  access, with five named problem constants: `RULING_COMMIT_NOT_FULLY_RULED`,
  `PARENT_CARRIES_A_SELECTION`, `PARENT_NOT_THE_UNRULED_SKELETON`,
  `RULING_COMMIT_TOUCHES_MORE_THAN_THE_RECORD`, `RECORD_CHANGED_AFTER_THE_RULING`. The
  ruled-options check is `all`, not `any`.
- `_measured_first_ruled_version_inputs`, gathering the live measurements through the four-verb
  reader and the Phase 21 parsers alone, and additionally `blob_at_commit` for the record path at
  the pin and at HEAD.
- The real item rewritten around both, asserting an empty problem list.
- `::test_the_first_ruled_version_check_fires_on_a_planted_partial_ruling` -- five planted input
  sets, each asserting an exact one-element list, beside the real inputs reporting `[]`.
- `::test_the_first_ruled_version_check_is_load_bearing` -- `approval_gate.ruled_options` rebound
  on the real module to report one ruled item and six unruled, after which the real item's own
  computation names the partial-ruling problem. The leg asserts, in the same body, that the old
  `any(...)` still passes under that rebinding: that is what distinguishes the two.
- The unenforced comment replaced by the assertion that now carries the weight -- the record's blob
  at HEAD equals its blob at the pinned commit -- with the reason the commit **count** is not
  asserted instead: `ALLOWED_GIT_VERBS` is exactly `cat-file`, `rev-parse`, `for-each-ref` and
  `merge-base`, so no history-listing verb is available to that file, and blob equality forbids
  the edit the count was only a proxy for.

The blob equality holds today and was measured: the record's blob is
`0293498e59d755748bc465f065537315bba33a44` at the ruling commit and at HEAD.

## Every measured figure, as the runner reported it

| Figure | Pre-registered | Measured | File it came from |
|---|---|---|---|
| Task 1 RED | `2 failed, 40 passed` | `2 failed, 40 passed in 45.02s` | `tests/test_demo1a_profile_approval_gate.py` |
| Task 1 green, plan as written | `42 passed` | `1 failed, 41 passed in 43.63s` | same -- **divergence, see below** |
| Task 1 green, after the disclosed rewiring | `42 passed` | `42 passed in 47.24s` | same |
| DEMO-0 regression | `1133 passed` | `1133 passed in 1792.98s (0:29:52)` | `tests/test_demo0_*.py` + `tests/test_portfolio_enforced_claim_gate.py` |
| Task 2 RED | `2 failed, 10 passed` | `2 failed, 10 passed in 86.68s (0:01:26)` | `tests/test_demo1a_profile_ancestry.py` |
| Task 2 green | `12 passed` | `12 passed in 83.33s (0:01:23)` | same |
| the importing file | `16 passed` | `16 passed in 2.14s` | `tests/test_demo1a_profile_checkpoint_record.py` |
| plan-end glob | `1118 passed`, 30 files | `1118 passed in 1130.39s (0:18:50)`; `1118 tests collected`, 30 files | `tests/test_demo1a_*.py` |
| threat-row audit | `(6, [])` | `(6, [])`, `EXIT=0`, 6 register rows | `$S/p2309_threat_audit.py` |
| line-length gate | `1 failed, 7 passed` | `1 failed, 7 passed in 2.04s` and `in 1.47s`; `arrived:` names only `src/hayes_verify/demo1a_reconciliation.py` | `tests/test_lint_line_length_regression.py` -- carried debt, never repaired here |
| porcelain | 265 | 265 at both task boundaries, 258 untracked unchanged | `git status --porcelain` |
| `../ems` | pinned | HEAD `62a8955dc28d9458cd1167fad314926e057c31fc`, 116 lines, sha256 `cc2f26e3afde18dbedd1b73a71d99857e48daf3ac777abdcd24997a6e3accbe7` | override 27's three commands |

The DEMO-0 regression took 29:52 against the plan's "about 22 minutes". That is within the known
8.5-30 minute spread for this tree and is not a signal about the change.

## Deviations from Plan

### 1. Measured divergence: `1 failed, 41 passed` before a twenty-third rebinding (override 13)

**Found during:** Task 1, part B.

The plan's part B enumerates `_consumable_case`'s call sites as **22 calls across 17 test
functions**, with six functions already taking `monkeypatch` and eleven gaining it, and names the
two multi-call functions. Every part of that is correct and was reproduced independently with `ast`
before the run. All 22 were rewired and parts A and C applied exactly as written.

The first green run then measured, and is recorded as measured rather than fitted:

    1 failed, 41 passed in 43.63s

`::test_a_question_without_the_selected_rule_digest_is_refused` is a twenty-third synthetic
deployment that does **not** come through `_consumable_case` -- it needs a different record text
per case, so it calls `_committed_record_repo` and `_synthetic_profile` directly and then asserts
`PROFILE_CONTROLS_DIGEST_NOT_AS_RULED`. With the commit check armed against the real pin, the new
code fires first, exactly as designed:

    E           AssertionError: other_rule
    E           assert 'PROFILE_RULI..._RULED_COMMIT' == 'PROFILE_CONT..._NOT_AS_RULED'

**Resolution.** The plan's own `<behavior>` clause requires that "every synthetic case in the file
reaches the refusal it reached before, because a synthetic deployment's ruling commit is its own
throwaway commit". The pin is now rebound to each case's own throwaway commit inside that loop, by
the same `monkeypatch.setattr(..., raising=True)` mechanism `_consumable_case` uses. An `ast` sweep
confirms it was the only `_refusal` caller outside the 17 rewired functions. The same command then
reads `42 passed in 47.24s`.

**This is a widening of the rewiring and never a weakening of the check.** The three items that arm
the real pin are untouched and are the only proof the check fires. No record, profile or ruling was
edited. Recorded in `23-RED-OBSERVATIONS.md` § 23-09 Task 1.

### 2. Disclosed strengthening: five planted legs where the behavior clause names four

**Found during:** Task 2, part A.

Part A declares five problem constants; the `<behavior>` clause names four planted legs. A declared
constant with no leg that fires it is precisely the shape CLAUDE.md § Threat models forbids, so all
five are planted, each asserting an exact one-element problem list. This adds legs inside one
existing test function: no test item is added and no pre-registered count changes.

### 3. `ruff format --check` reports both approval-gate files as reformattable

**Found during:** Task 1, part D.

`ruff check` is clean on every edited file. `ruff format --check` reports both approval-gate files
as reformattable -- but it reports the same for `git show HEAD:` copies of both, so this is
pre-existing and not a regression introduced here. The lint contract is `ruff check` plus
`tests/test_lint_line_length_regression.py`, and both were run; no repo-wide lint and no
`ruff check --fix` was run (override 8, T-1-11).

### 4. The threat-audit and byte-sweep one-liners were run from scratch scripts

**Found during:** Task 2, part E.

Override 31's one-liner carries backslash-u escapes for the two Unicode separator characters,
which the shell mangled into the literal characters, so the check as typed would have swept for
the wrong bytes. It was rewritten as
`$S/p2309_bytes.py`, building both separators with `chr()`, and run over all four written files:
`[]`, `EXIT=0`. The threat-row audit was likewise written as `$S/p2309_threat_audit.py` with the
Write tool, never a shell heredoc, and it asserts the register parsed non-empty (6 rows) before
reporting, so a first-match or empty parse cannot produce a vacuous pass.

## Authentication gates

None. No network, no live access, no credential was required or used.

## Coverage fact, recorded so a later reader need not re-derive it

After Task 1 part B, the commit pin is exercised by **3 of the 42 items** in its own file:

- `::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused`
- `::test_the_ruling_commit_check_is_load_bearing`
- the path-and-commit leg of `::test_the_refusal_precedence_is_first_match_wins`

Every other item disables it through `_consumable_case` (or, in one case, through its own
per-case rebinding). That is the right trade -- a synthetic deployment's ruling commit is its own
throwaway commit, and a test asserting otherwise would be asserting a fiction -- but it is a
coverage fact and not a detail. The three armed items all run against this repository and its real
committed profile, which is what makes them proof the check fires rather than proof that a fixture
was built to fit it.

## Scope held

This plan closed exactly CR-01 and IN-04. IN-02, IN-03, IN-05 and IN-07 are recorded as information
and were deliberately not closed (override 40). No module, schema, `demo0_*` file or override-28
file outside `demo1a_profile_approval_gate.py` was touched; `STATE.md`, `ROADMAP.md` and
`REQUIREMENTS.md` are byte-unchanged and no tracking helper was called.

## Threat Flags

None. No file created or modified here introduces a network endpoint, an auth path, a file-access
pattern or a schema change at a trust boundary. Every change tightens an existing refusal or
strengthens an existing assertion. The one accepted residual, T-23-84, is recorded in the plan with
its rationale and is restated in the module docstring so a reader is not left to infer that the
omission was an oversight.

## Commits

| Commit | Subject |
|---|---|
| `3ea6b00d16` | `feat(23-09): pin the ruling record's commit in the approval gate (CR-01)` |
| `103e3b7c00` | `test(23-09): assert the first-ruled-version claim the test name makes (IN-04)` |

Each names exactly its task's files under `git show --name-status --format= HEAD`, and
`23-RED-OBSERVATIONS.md`'s numstat deleted-lines column is `0` in both (95/0 and 53/0): the file
gained two sections and lost no line.

## Self-Check: PASSED

Every file this plan names exists on disk; both commits resolve in `git log --oneline --all`;
`PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT` is present in the module, and each of the four new
test names is a real top-level `def` in its file (the threat-row audit proves this for all six
names the register cites, printing `(6, [])`). Nothing is missing.
