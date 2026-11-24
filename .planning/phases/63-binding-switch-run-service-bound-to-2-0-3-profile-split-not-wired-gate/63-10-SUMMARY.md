---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
plan: 10
subsystem: run-records builder pin tests -- the ruling record read at HEAD of this repository (RV20, RV21)
tags: [WREC-01, RV20, RV21, RV22, RV23, CR63R4-WR-01, CR63R4-WR-02, CR63R4-IN-01, CR63R4-IN-02, gap-closure]
requires: [63-09]
provides:
  - _rulings_text reading 63-REVIEW-RULINGS.md with git --git-dir=<REPO_ROOT/.git> --no-replace-objects cat-file blob HEAD:<record>
  - the argv- and keyword-asserting git leg, the GIT_DIR env leg, and the _mod_text and GIT_DIR restore assertions in test_the_builder_is_pinned_by_its_bytes
affects: [64]
key-files:
  created:
    - .planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-10-SUMMARY.md
  modified:
    - tests/test_ems_v2_run_records_purity.py
decisions:
  - "Agent pick, not a ruling (pre-registered in 63-10-PLAN.md, within RV20's option text): the argv --git-dir=<path> then --no-replace-objects, no env scrubbing, the expected argv spelled literally in the test, keywords asserted"
  - "Agent pick, not a ruling (pre-registered in 63-10-PLAN.md, within RV21's option text): the _mod_text restore asserted by text, not by the parsed-code digest"
metrics:
  completed: 2026-11-24
  tasks: 2
---

# Phase 63 Plan 10: the ruling record read at HEAD of this repository, replace refs ignored (RV20, RV21) -- summary

`_rulings_text` in the purity test file now reads the ruling record with
`git --git-dir=<REPO_ROOT/.git> --no-replace-objects cat-file blob HEAD:<record>`. The git leg of
`test_the_builder_is_pinned_by_its_bytes` records the argv and keywords of each `subprocess.run` call and asserts that
both record reads ran exactly that argv with `capture_output=True` and `check=True`. A GIT_DIR env leg and the
restores of `_mod_text` and GIT_DIR are asserted, and two docstrings are corrected. Only the purity test file changed;
the builder (`bedd48b579c7ff20d7759d5a2a4f7d23e8d3568f3a79274c6cbb8250e48ce9d3`), the staged 2.0.3 records
(`f1570977fa0001bd24e4b72394d036fb712967dca34d4e3a71dc0cad7937ccc6`) and 63-REVIEW-RULINGS.md are byte-unchanged.

## Dispatch

Governed by `.planning/v6.5-DISPATCH-RULE.md`. Permitted paths (verbatim from the plan):

- src/: none
- schemas/: none
- tests/: `tests/test_ems_v2_run_records_purity.py`
- docs/: none
- scripts/: none
- .planning/ (only these): `.planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-10-SUMMARY.md`

P0 = `608dcf315c51a7bd92fe8241cb2f9c7e5157f15d` (descent check `git rev-list HEAD | grep -cx` printed 1).
PLAN_BASE = `3f31d576a9ee08e6d71f62043899ed331d3c32ae` (P0 plus one ROADMAP-only orchestrator commit).

## Commits

- **C63-10a** `631168d1a91951439896bae9f30f4c41adb1d324`
  `test(63-10): read the ruling record at HEAD with --git-dir and --no-replace-objects ...` (RV20, RV21).
  - Name-status: `M	tests/test_ems_v2_run_records_purity.py`. Its parent is PLAN_BASE.
  - numstat 50 5. Removed-line stream sha256 `7e5acfb37407b9c7d652fa3cd0437e382b57e3516761ca366e30f30984608c68`,
    added-line stream sha256 `e6e0692cf3909ff83831362cbba2268dea051204963251d7700e867d0511c9d2`, both as
    pre-registered. The five removed lines:

    ```
    -    """RV16: the committed ruling record RULINGS_RECORD, read as UTF-8 bytes."""
    -        ["git", "-C", str(REPO_ROOT), "cat-file", "blob", f"HEAD:{RULINGS_RECORD}"],
    -    """RV17: the builder's raw bytes, as the interpreter reads them."""
    -    hold again."""
    -            lambda args, **kwargs: subprocess.CompletedProcess(args, 0, committed, b""),
    ```
  - The only added def is the nested `fake_run`; no added line contains `_refusal`.
  - The purity file is now 60725 B with 0 CR and sha256
    `796f80c04ce21bcc81ff83d3740a812ccdd9991d5e96cb16dc7359323d40d778`, byte-equal to the planner's pre-registered
    candidate. It was built by `63-10-edit1.py` from the planner's `63-10-plan-edits.py` (sha256 checked) and compared
    byte for byte with `63-10-plan-candidate.py.txt` before the write.
- The SUMMARY commit (this file, alone).

## Tests

- Purity file: `60 passed in 1.61s`, so purity nodes 60 -> 60 (no new node). Both pin tests and the 63-07 capability,
  construct, bypass, hygiene and import-closure tests are PASSED.
- ruff on the edited file: `All checks passed!`.
- Line-length regression: `8 passed in 2.75s`, `PYTEST_EXIT=0`.
- Run `seam` (the 63-04 Task 3 list): `14 failed, 196 passed in 38.45s`, `PYTEST_EXIT=1`. The 14 reds are exactly the
  R63-02 carried nodes. Judge `63-10-judge.py` (sha256 `d6a5f8cfd375292da90f67de4367998710c42eb8a1ed04df4ad03430e3fdd213`,
  a three-line copy of the 63-09 judge) printed `CARRIED 98 sha 69647bf1; in this run's files 14`,
  `SEAM nodes 210 passed 196 red 14 exit PYTEST_EXIT=1`, `NEW_63_05 14 all PASSED`, `SWEEPS nodes 10 PYTEST_EXIT=0`
  and `JUDGE_OK 63-10`.
- Run `sweeps` (consumption-record sweep node, credential sweep node, line-length regression): `10 passed in 27.91s`,
  `PYTEST_EXIT=0`. The sweeps accept the committed purity file, including its `import os`, `setenv` and nested fake.

## RED proofs (`63-10-red1.txt`, in memory only, each an AssertionError at its pre-registered line)

```
RED (a) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
RED (b) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
RED (c) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
RED (d) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert _mod_text() == raw.decode("utf-8")
RED (e) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
RED (f) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
RED (g) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert seen == [(head_read, {"capture_output": True, "check": True})] * 2, seen
RED (h) AssertionError test_the_builder_is_pinned_by_its_bytes at: assert os.environ.get("GIT_DIR") == git_dir
RESTORED all pass
```

Patches, each in its own `pytest.MonkeyPatch.context() as patch`, built from the clean committed text: (a) the 63-09
argv `git -C <root>`; (b) the hardened argv without `--no-replace-objects`; (c) without `--git-dir=...`; (d) the
module's `pytest` replaced by a shim whose MonkeyPatch subclass leaks the `_mod_text` setattr (the outer context set
`_mod_text` first so its undo restores it); (e) an index read `:<record>`; (f) a working-tree read through
`subprocess.run([sys.executable, "-c", ...])`; (g) the hardened argv with `check=False`; (h) a shim whose `setenv`
writes `os.environ` without recording it, after which the runner restored GIT_DIR explicitly (popped; it was unset).
Under every reader mutant (a)-(g), `test_the_builder_is_pinned_by_its_parsed_code` still passed. Restored: both pin
tests pass, `subprocess.run` is the real one, `_mod_text` and the module's `pytest` are the originals, GIT_DIR is unset
as before. Nothing was disarmed on disk.

## Evidence lines (`63-10-evidence.txt`, 6 lines, all equal to the pre-registration)

```
HEAD_READ_EQUALS_WORKTREE True
RULED_BYTE 1
RULED_PIN 1
ENV_LEG_HARDENED_EQUALS True
ENV_LEG_OLD_READER CalledProcessError
REVIEWER_IN01_LINE_UNDER_LEAK passed
```

The last line shows the reviewer's wording of IN-01 (`assert _builder_ast_sha256() == BUILDER_AST_SHA256`) passing
under the leaking shim, so it would have been vacuous; the text comparison used here fails under it (RED (d)).

## CHECK63

After C63-10a: `PLANS 18`, `PROBLEMS 0`; `--self-test`: `COVERAGE OK sub-rules=73 mutated=72 unreachable=1`,
`SELF-TEST 93/93`. Before the SUMMARY commit: `PLANS 18`, `PROBLEMS 0` and `SELF-TEST 93/93`.

## Rulings applied

- **RV20**, option selected (verbatim): "Fix in 63-10 (Recommended)". Task 1 hardens the argv and makes the git leg
  assert it; this SUMMARY records the correction of 63-09 and the pending round-5 review.
- **RV21**, option selected (verbatim): "Fold into 63-10 if it runs (Recommended)". Task 1 asserts the `_mod_text`
  restore and corrects the two docstrings.
- **RV22**, option selected (verbatim): "Carry with RV18 (Recommended)". N1 is carried to Phase 64 as accept row
  T-63-138.
- **RV23**, option selected (verbatim): "Accept both (Recommended)". Accept rows T-63-139 and T-63-140.

## Agent picks of this plan

- **The argv form** `--git-dir=<path>` then `--no-replace-objects`, one element each (agent pick, not a ruling).
- **No env scrubbing**: measured unneeded by the planner (agent pick, not a ruling).
- **The expected argv spelled literally in the test** (`head_read`), not shared with the reader (agent pick, not a
  ruling).
- **The keywords asserted too** (`capture_output=True`, `check=True`) (agent pick, not a ruling).
- **Both record reads through the fake**, with two identical calls required (agent pick, not a ruling).
- **The GIT_DIR env leg**, its restore assertion and the `import os` it needs (agent pick, not a ruling).
- **The IN-01 restore asserted by text**, not by the reviewer's digest line (agent pick, not a ruling).
- **The docstring wording** for IN-02 (agent pick, not a ruling).
- **No new test node**; the existing git leg is extended with a nested `fake_run` (agent pick, not a ruling).
- **RED (e), (f), (g) and (h)** beyond the required (a)-(d) (agent pick, not a ruling).
- **Disposition `accept`** for T-63-147 (agent pick, not a ruling).
- **The closed-record list** used for `CLOSED_RECORD_EDITED` (agent pick, not a ruling).

## Corrections and records

Correction: 63-09-SUMMARY.md stated that both ruled-line checks read committed bytes, and 63-09-PLAN.md and 63-09-SUMMARY.md named the in-test git leg as the check enforcing T-63-105; CR63R4-WR-01 (63-REVIEW-R4.md) showed that a replace ref or a GIT_DIR naming another repository let a record never committed in this repository satisfy both checks, and CR63R4-WR-02 showed that the git leg ignored the argv, so an index read or a working-tree read through a subprocess passed it. From 63-09 until 63-10 the word committed held only absent replace refs and a foreign GIT_DIR; from 63-10 on the read names the git directory of this repository and ignores replace refs, and the git leg asserts that argv and its keywords. The round-5 re-review has not yet confirmed that.
The correction sentence above is agent-written, not ruled.
RV20: _rulings_text now runs git --git-dir=<this repository>/.git --no-replace-objects cat-file blob HEAD:<record>, and the git leg of test_the_builder_is_pinned_by_its_bytes asserts that argv and the keywords capture_output and check for both record reads; from 63-10 on T-63-105 is enforced by that assertion (row T-63-132), not by the 63-09 git leg.
RV21 (CR63R4-IN-01, CR63R4-IN-02): the restore of _mod_text is asserted by comparing its text with the raw builder bytes, the _mod_bytes docstring no longer says that the interpreter reads those bytes (the .pyc route stays RV18), and the _rulings_text docstring says at HEAD of this repository, replace refs ignored.
Evidence only, not a test: the hardened read was shown to return the real record under a GIT_DIR naming a foreign repository and under a replace ref only on scratch repositories (63-R4-repoA, 63-R4-repoB), by the reviewer and the 63-10 planner; in the test, the argv assertion and a GIT_DIR naming an absent path carry it.
N-route (found by the 63-10 planner, not planned; RV22 "Carry with RV18 (Recommended)": carried to Phase 64 with the RV18 class, row T-63-138): git is resolved through PATH, so a binary named git earlier on PATH than the real git decides the bytes the hardened read returns; same class as RV18 (control of the test environment).
round-5 re-review of the 63-10 diff pending (RV20); Phase 63 not closed until done

63-09-SUMMARY.md, 63-09-PLAN.md, every other 63-01..63-08 PLAN and SUMMARY, 63-REVIEW.md, 63-REVIEW-R2.md,
63-REVIEW-R3.md, 63-REVIEW-R4.md and 63-REVIEW-RULINGS.md were not edited.

## Threat rows of this plan and their enforcing checks

- T-63-130 (GIT_DIR redirect, CR63R4-WR-01): `_rulings_text` runs `--git-dir=<REPO_ROOT/.git>`; the SEEN assertion and
  the `patch.setenv("GIT_DIR", <absent path>)` leg in `test_the_builder_is_pinned_by_its_bytes`; RED (a) and (c); Task 1
  verify `READER_NOT_HARDENED`, `ARGV_NOT_ASSERTED`, `RED_TARGET_DIFFERS`; evidence `ENV_LEG_HARDENED_EQUALS True` and
  `ENV_LEG_OLD_READER CalledProcessError`.
- T-63-131 (replace ref, CR63R4-WR-01): `--no-replace-objects`, required by the argv assertion; RED (b); Task 1 verify
  `READER_NOT_HARDENED`, `ARGV_NOT_ASSERTED`; `REPLACE_REF_PRESENT` (0 refs in Task 1 and Task 2). That the flag defeats
  a planted replace ref is evidence only (scratch repo A), recorded above.
- T-63-132 (git leg blind to argv, CR63R4-WR-02): `assert seen == [(head_read, {...})] * 2, seen`; RED (e) and (f);
  Task 1 verify `RED_TARGET_DIFFERS`; Task 2 verify `T105_NOT_CORRECTED`.
- T-63-133 (vacuous argv assertion): literal `head_read`, whole-list equality with keywords; RED (a), (b), (c), (g);
  Task 1 verify `ARGV_NOT_ASSERTED`, `RED_PROOF_MISSING`, `RED_TARGET_DIFFERS`.
- T-63-134 (IN-01, `_mod_text` restore): `assert _mod_text() == raw.decode("utf-8")`; RED (d); evidence
  `REVIEWER_IN01_LINE_UNDER_LEAK passed`; Task 1 verify `RESTORE_NOT_ASSERTED`.
- T-63-135 (GIT_DIR left set): `assert os.environ.get("GIT_DIR") == git_dir`; RED (h); `RESTORED all pass`; Task 1
  verify `RESTORE_NOT_ASSERTED`, `RED_PROOF_MISSING`.
- T-63-136 (IN-02 docstrings): Task 1 verify `DOCSTRING_NOT_FIXED` and `EXISTING_LINES_CHANGED`.
- T-63-137 (63-09 claim uncorrected or a closed record edited): Task 2 verify `CORRECTION_NOT_RECORDED`,
  `CORRECTION_ATTRIBUTION_MISSING`, `T105_NOT_CORRECTED`, `CLOSED_RECORD_EDITED`.
- T-63-138 (N1, PATH-resolved git): accept, RV22 "Carry with RV18 (Recommended)"; carried to Phase 64 with RV18's
  class; recorded above (Task 2 verify `NROUTE_NOT_RECORDED`).
- T-63-139 (other git environment variables): accept, RV23 "Accept both (Recommended)"; measured evidence in
  `63-10-plan-measure1.txt`, no test beyond GIT_DIR.
- T-63-140 (git or the record unavailable): accept, RV23 "Accept both (Recommended)"; fails closed (`check=True`,
  pinned by the argv assertion; RED (g)); the T-63-106 class.
- T-63-141 (other purity lines or other files changed): Task 1 verify `EXISTING_LINES_CHANGED`, `PURITY_BYTES_DIFFER`,
  `BUILDER_OR_RECORDS_TOUCHED`, `BUILDER_BYTES_DIFFER`.
- T-63-142 (RV14 ignored or a new node): Task 1 verify `RV14_RULE_ADDED` and `NODE_COUNT` (`60 passed`).
- T-63-143 (monkeypatch rebinding, leaked patch, on-disk disarm): run `sweeps` consumption-record node (exit 0); Task 1
  verify `FORBIDDEN_TOKEN_ADDED`; the test's `subprocess.run is real_run` and GIT_DIR assertions; Task 2 verify
  `WORKTREE_CHANGED`.
- T-63-144 (credential-shaped literal): run `sweeps` credential sweep node (exit 0).
- T-63-145 (edit outside the permitted paths, write under .git): Task 1 verify `COMMIT_SHAPE`, `REPLACE_REF_PRESENT`;
  Task 2 verify `SURFACE_DIFFERS`, `REPLACE_REF_PRESENT`; CHECK63 `PROBLEMS 0` after C63-10a and before this commit.
- T-63-146 (scratch files escape): Task 1 verify `SNAPSHOT_DIFFERS`; Task 2 verify `WORKTREE_CHANGED` and
  `SNAPSHOT_DIFFERS`.
- T-63-147 (an agent-committed ruled line satisfies the read): accept (agent pick, not a ruling); RV16 and RV17 accept
  this residual -- the record check raises the bar for a re-pin; it does not prove that a human ruled it (T-63-104).

## Carried debt

- RV18: CR63R3-WR-01 and CR63R3-WR-02 (accept rows T-63-108, T-63-109).
- CR63R3-IN-01, CR63R3-IN-02 and CR63R3-IN-03 (RV19; T-63-119, T-63-120). CR63R3-IN-03 now also covers the module
  docstring's silence about the git subprocess (63-REVIEW-R4.md, Carried).
- RV8: CR63R2-IN-02, CR63R2-IN-03.
- RV3: CR63-IN-01..04.
- RV5: N2.
- CR63R2-IN-01 (RV7, unrealised under RV14).
- CR62-IN-01..07, CR62R2-IN-01..04, CR62R3-IN-01.
- The R63-02 98 carried nodes (sha256 `69647bf1...dfdf4`); 14 of them are in the seam files and red as carried.
- The R63-04 and P1 packet nodes.
- F2, F3 and F4, as 63-09-SUMMARY.md carries them (63-10 adds no node).
- T-63-98: 63-REVIEW-RULINGS.md is a test input read at HEAD for two ruled lines; whoever closes the milestone must keep
  it in place.
- T-63-106: git unavailable fails closed.
- New: N1 (PATH-resolved git), carried under RV22, row T-63-138.
- New: the foreign-repository and replace-ref resistance is evidence only, not a test (row T-63-131).

`tests/suite_shards.json` was not edited.

## Deviations from Plan

None. Every pre-registered figure was reproduced: candidate sha256, numstat 50 5, both line streams, the 8 RED lines,
the 6 evidence lines, 60 purity nodes, seam `14 failed, 196 passed`, sweeps exit 0, CHECK63 `PROBLEMS 0` and
`SELF-TEST 93/93`.
