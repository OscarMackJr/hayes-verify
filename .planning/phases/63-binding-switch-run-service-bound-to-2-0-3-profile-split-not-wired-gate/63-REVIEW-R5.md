---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
round: 5
scope: gap plan 63-10 (diff 3f31d576a9..631168d1a9; C63-10a 631168d1a9, numstat 50 5)
reviewed: 2026-11-24T00:00:00Z
depth: standard
files_reviewed: 1
files_reviewed_list:
  - tests/test_ems_v2_run_records_purity.py
findings:
  critical: 0
  warning: 2
  info: 1
  total: 3
status: issues_found
---

# Phase 63: Code Review Report, Round 5 (gap plan 63-10)

**Reviewed:** 2026-11-24
**Depth:** standard. The whole current purity file was read against the diff `3f31d576a9..631168d1a9`.
Read-only cross-reads: `src/hayes_verify/ems_v2_run_records.py`, 63-10-PLAN.md (threat rows
T-63-130..T-63-147), 63-10-SUMMARY.md, 63-REVIEW-RULINGS.md § RV17-RV23, 63-REVIEW-R4.md,
63-09-SUMMARY.md, and the planner's `63-10-plan-measure1.py` and its output.
**Files Reviewed:** 1
**Status:** issues_found

## Summary

All measurements used `./.venv/Scripts/python.exe`. Every environment variable was set only in a
child process's `env`. Scratch files live in the session scratchpad `p63/`, under the prefix
`63-R5-`: probes `63-R5-probe1.py` to `63-R5-probe3.py`, their `.txt` outputs, the scratch object
stores and common dirs, and `63-R5-repoB-copy`.

Nothing in the repository was written except this file. After all probes:
- the builder was still `bedd48b5...ce9d3`;
- the ruling record was still `c0ecf1ef...2ff6`;
- the purity file was still `796f80c0...d778`, which is the SUMMARY's value;
- `git status --porcelain -uall` still counted 292 lines;
- there were still 0 `refs/replace` refs.

The purity file was run once, by the exact command, after the process check printed 0. The result
was `60 passed in 1.62s`, exit 0. `ruff check` on the one file printed "All checks passed!", and no
line is longer than 100 characters.

**What 63-10 closes.** The hardened argv resists the two routes it was written for, as measured
in P3:
- **`GIT_DIR`:** under `GIT_DIR` set to repoA, to repoB, or to an absent path, the read returns this
  repository's HEAD record.
- **Replace refs:** `--no-replace-objects` stays in force under `GIT_NO_REPLACE_OBJECTS=0`, under
  `GIT_CONFIG_COUNT` setting `core.useReplaceRefs=true`, and under `GIT_CONFIG_GLOBAL` or
  `GIT_CONFIG_SYSTEM` pulling that setting in through `include.path`.
- **The argv and keywords:** the assertion pins them. It is a whole-list equality, its dict of
  keywords is exact, and it requires exactly two calls.
- **The restores:** the GIT_DIR restore and the `_mod_text` restore are genuine.

CR63R4-WR-01's two routes, CR63R4-WR-02, CR63R4-IN-01 and CR63R4-IN-02 are therefore closed as
reported.

**What it does not close.** The read still does not mean "this repository's committed record".
Two routes reach a record that was never committed here:
- `GIT_OBJECT_DIRECTORY` or `GIT_COMMON_DIR`, each set to a scratch store that holds one forged
  loose object (CR63R5-WR-01). RV23 accepted both variables on the premise that they were
  "measured ... to make it fail closed". That premise is wrong: the planner's configuration lacked
  the objects HEAD needs, so it failed for that reason and not because the read resists the
  variables. With a configuration that has them, the test module's own `_ruled_byte_lines` and
  `_ruled_pin_lines` return 0 for the real pins and 1 for a fabricated digest.
- Overwriting the loose blob of the record inside `.git/objects` (CR63R5-WR-02). This route touches
  no ref, makes no commit and leaves the porcelain unchanged.

## Findings by question

1. **CR63R4-WR-01 / WR-02.**
   - **GIT_DIR redirection and replace refs:** confirmed resisted (P3).
   - **The argv assertion:** confirmed genuine. It is equality of `[(head_read, {"capture_output":
     True, "check": True})] * 2`. Each of these fails it: another argv, an added `env=`, an
     index read, a working-tree read through a subprocess, `check=False`, and a `run` bound at
     import. A reader that issues the right call and then also reads the working tree fails the
     adjacent `== 0` count. SUMMARY RED (a)-(g) agree.
   - **New routes:**
     - `GIT_OBJECT_DIRECTORY` and `GIT_COMMON_DIR` redirect the read. **Confirmed**,
       CR63R5-WR-01. This overturns the measurement behind RV23.
     - An in-repo loose-object overwrite. **Confirmed**, CR63R5-WR-02.
     - `GIT_ALTERNATE_OBJECT_DIRECTORIES` holding a forged blob has no effect, because the primary
       store wins (P1c). Refuted.
     - A HEAD that is a symbolic ref to another branch is the normal state here (`ref:
       refs/heads/planning/aa4-d8-milestone`). Re-pointing it needs a new commit object, which
       is the T-63-147 class, and the index then differs from HEAD, which `git status` shows.
       Refuted as new.
     - A relative `--git-dir`: `REPO_ROOT` is `Path(__file__).resolve().parents[1]`, which is
       absolute. Refuted.
     - A junction: `resolve()` follows it, and `MOD_PATH` and `.git` then derive from the same
       resolved root. That is consistent, so refuted.
     - Config `include`, `core.useReplaceRefs`, `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_SYSTEM` and
       `GIT_CONFIG_COUNT`: no effect under `--no-replace-objects` (P3). Refuted.
     - `safe.directory`: an explicit `--git-dir` skips discovery and so skips the ownership
       check. Nothing is redirected, so refuted.
2. **The GIT_DIR env leg on Windows.** It works. `patch.setenv` reaches the child through the
   inherited `os.environ`. The restore is asserted at `:1401`, and SUMMARY RED (h) shows the
   assertion firing. Confirmed genuine.
   - Scope limit: the leg only covers `GIT_DIR`. It cannot detect CR63R5-WR-01.
3. **IN-01.** `assert _mod_text() == raw.decode("utf-8")` (`:1403`) is genuine. The last patched
   `_mod_text` returned the commented variant, whose text differs from `raw`.
   - The SUMMARY's point holds: the reviewer's suggested digest line would have been vacuous,
     because both the smuggle variant and the comment variant hash to `BUILDER_AST_SHA256`.
     Confirmed.
4. **IN-02 docstrings.**
   - `_mod_bytes` (`:1270-1271`) is accurate.
   - `_rulings_text` (`:1175-1176`), "at HEAD of this repository", and the comment at
     `:1180-1182`, "neither a foreign repository nor a replace ref supplies the record", over-state
     the read, per CR63R5-WR-01. This is folded into that finding.
5. **Records.**
   - The correction is attributed as agent-written (`63-10-SUMMARY.md:157`).
   - The evidence-only boundary is stated honestly (`:160`, `:224`).
   - Two claims are refuted by measurement and folded into CR63R5-WR-01:
     - "No env scrubbing: measured unneeded by the planner" (`:141`).
     - Row T-63-139's "each returns the real record or fails closed" (63-10-PLAN.md:661, carried
       into `:189-190`).
6. **Lint.** Clean. The only remark is CR63R5-IN-01, which is not a lint issue.

## Warnings

### CR63R5-WR-01: `GIT_OBJECT_DIRECTORY` or `GIT_COMMON_DIR` makes the hardened read return a forged, never-committed record; RV23's "measured to fail closed" premise is false

**File:** `tests/test_ems_v2_run_records_purity.py:1174-1195` (`_rulings_text`, the comment at
`:1180-1182`); records `63-10-PLAN.md:661` (T-63-139), `63-10-SUMMARY.md:141`, `:189-190`; the RV23
question text.

**Issue:**
- `--git-dir` fixes only the git directory. Git still takes the object database from
  `GIT_OBJECT_DIRECTORY`, and takes refs and objects from `GIT_COMMON_DIR`.
- The planner's measurement failed closed because its scratch store (repoB objects) and common dir
  (repoC) did not contain HEAD's commit and trees. It does not show that the read resists the
  variables.
- With a store whose `info/alternates` names this repository's objects, plus one loose object named
  after the HEAD record blob (`3abce050...`) but holding forged bytes, the read returns the forged
  bytes. That object holds the blob's name but not its hash.
- In this repository the record blob is loose (`.git/objects/3a/bce050...`), and loose objects are
  searched in the primary store first.

Measured:
- **P1, git directly against this repository:**
  - `GIT_OBJECT_DIRECTORY` set to the scratch store: `forged=True`.
  - The control, the same store without the forged object: `equal_head=True`.
  - `GIT_COMMON_DIR` set to a scratch dir with this branch's ref pointing at this HEAD and the same
    objects: `forged=True`.
- **P2, the committed test module imported in a child process with only the variable set:**
  - `_ruled_byte_lines(BUILDER_BYTE_SHA256)` = 0 and `_ruled_pin_lines(BUILDER_AST_SHA256)` = 0.
  - For a fabricated `ffff...` digest, both return 1.
  - So a re-pin to any digest needs no commit. It needs one environment variable and one scratch
    file, and leaves no trace in the tree or the refs.

This is the same class, and the same severity, as the `GIT_DIR` route CR63R4-WR-01 reported. The
developer accepted these variables under RV23 after being told they fail closed. That ruling covers
only what its question stated, so this needs a new question, not the existing accept.

**Fix:** scrub `GIT_*` from the child's environment. Measured in P2: under both routes the
scrubbed read equals the record, with 0 forged lines.

```python
env = {k: v for k, v in os.environ.items() if not k.upper().startswith("GIT_")}
blob = subprocess.run(
    ["git", f"--git-dir={REPO_ROOT / '.git'}", "--no-replace-objects",
     "cat-file", "blob", f"HEAD:{RULINGS_RECORD}"],
    capture_output=True, check=True, env=env,
).stdout
```

Then:
- In the git leg, assert the `env` keyword, namely that no key starts with `GIT_`.
- Extend the env leg with `GIT_OBJECT_DIRECTORY` and `GIT_COMMON_DIR`, each set to an absent path.
  The current reader raises under both (planner P-measure), so these legs are load-bearing.
- Correct the comment at `:1180-1182`, `SUMMARY:141` and row T-63-139.
- Put the corrected measurement to the developer as a new question. Do not treat RV23 as
  covering it.

### CR63R5-WR-02: overwriting the record's loose blob inside `.git/objects` changes what the read returns, with no ref, no commit and no porcelain change

**File:** `tests/test_ems_v2_run_records_purity.py:1183-1195`

**Issue:** `git cat-file blob` does not check that a loose object's content hashes to its name.

P3 used a scratch copy of repoB:
- The record blob there is loose.
- Replacing that one file with a zlib-compressed forged blob made the hardened argv return the
  forged bytes (`forged=True`).
- `rev-parse HEAD:<record>` was unchanged.
- `refs/replace` was empty.
- Only `git fsck` reported a "hash-path mismatch".

In this repository HEAD's record blob is loose, so the same single-file write under `.git` would
satisfy both ruled-line checks for any digest. Like the replace ref that CR63R4-WR-01 closed, this
route leaves no trace in `git status`, the T-63-115 snapshot or the numstat. `--no-replace-objects`
does not touch it.

It is not in the carried classes:
- RV18 covers a planted `.pyc` and import-time rebinding.
- RV22 covers PATH.
- RV23 covers environment variables.

Its nature is the git-object analog of RV18's planted `.pyc`: a cache file trusted without
verifying its hash.

**Fix:** this needs a ruling. Either option is defensible:

- **(a) Carry it with RV18** as "control of git objects", as RV20's second option already framed
  that class.
- **(b) Verify the chain in the test.**
  1. Read the HEAD commit, each tree on the record's path, and the blob through
     `git cat-file --batch`.
  2. Recompute each object id with
     `hashlib.sha1(b"%s %d\0" % (type, len(body)) + body)`.
  3. Check that each id equals the name the parent references, starting from the commit id that
     `rev-parse HEAD` printed.

  Checking only the blob against `rev-parse HEAD:<record>` is not enough, because this repository's
  HEAD commit (`50a6a955`) and trees are loose too, and can be forged the same way.

## Info

### CR63R5-IN-01: `head_read` is built from the same `REPO_ROOT` expression as the reader

**File:** `tests/test_ems_v2_run_records_purity.py:1377-1384`

**Issue:** The literal spelling (an agent pick) pins the argv shape. However, `--git-dir={REPO_ROOT /
'.git'}` in the test and in the reader share `REPO_ROOT`, so the assertion cannot catch a wrong
`REPO_ROOT`. No such defect exists today: `REPO_ROOT` resolves to this checkout, and `MOD_PATH`
derives from it.

**Fix (optional):** also assert
`Path(git rev-parse --absolute-git-dir) == (REPO_ROOT / ".git").resolve()`, run with a `GIT_*`-free
env.

## Carried, not re-reported

- RV18: the `.pyc` and import-time rebinding routes, rows T-63-108 and T-63-109.
- RV22: PATH-resolved git, row T-63-138. It is unchanged by the diff.
- RV23: the variables in T-63-139 that were genuinely measured to have no effect. These are
  GIT_WORK_TREE, GIT_INDEX_FILE, GIT_NAMESPACE, GIT_REPLACE_REF_BASE,
  GIT_ALTERNATE_OBJECT_DIRECTORIES (P1c) and GIT_CONFIG_PARAMETERS. GIT_OBJECT_DIRECTORY and
  GIT_COMMON_DIR are excepted; see CR63R5-WR-01. T-63-140 is unchanged.
- T-63-147 and the RV16 residual: an agent-committed ruled line satisfies the read.
- CR63R3-IN-01..03, including the module docstring's silence about the git subprocess.

## Probes

| Probe | What it did | Result |
|---|---|---|
| pytest | the exact command, after the process check printed 0 | `60 passed in 1.62s`, exit 0 |
| ruff | `ruff check` on the one file; line-length scan | "All checks passed!"; 0 lines over 100 |
| P1 (`63-R5-probe1.py`) | hardened argv against this repo, with `GIT_OBJECT_DIRECTORY` set to a scratch store (alternates to this repo plus a forged loose `3abce050...`) | control `equal_head=True`; with the forged blob `forged=True` |
| P1c | `GIT_ALTERNATE_OBJECT_DIRECTORIES` set to a store holding the forged blob | `equal_head=True` (no effect) |
| P2 in P1 | `GIT_COMMON_DIR` set to a scratch dir (branch ref to this HEAD, the forged store) | `forged=True` |
| P3 in P1 | scratch copy of repoB, its loose record blob overwritten | `forged=True`; rev-parse unchanged; 0 replace refs; the forged bytes' hash-object differs from the tree entry |
| P2 (`63-R5-probe2.py`) | the committed module's own counters in a child process, env set per child | clean 1/1; under either variable: real pins 0/0, the `ffff...` digest 1/1; the `GIT_*`-scrubbed read equals the record under both |
| P3 (`63-R5-probe3.py`) | hardened argv with `GIT_DIR` set to repoA, repoB or an absent path; repoA with `--no-replace-objects` plus `GIT_NO_REPLACE_OBJECTS=0`, `GIT_CONFIG_COUNT`, or `GIT_CONFIG_GLOBAL`/`GIT_CONFIG_SYSTEM` with `include` | the HEAD record in all three; the replacement is ignored in all four (ruled=0) |
| integrity | the sha256 of the builder, the record and the purity file; porcelain count; replace refs; the shell's `GIT_*` | unchanged; 292; 0; only the pre-existing `GIT_EDITOR` |

---

_Reviewed: 2026-11-24T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer), round 5_
_Depth: standard_
