---
phase: 57-nyquist-validation-of-phases-52-53-55
reviewed: 2026-11-19T00:00:00Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NA-CHECK.py.txt
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-NYQUIST-CHECK.py.txt
  - .planning/phases/57-nyquist-validation-of-phases-52-53-55/57-CHECKPOINT-NYQ-CHECK.py.txt
findings:
  critical: 1
  warning: 6
  info: 9
  total: 16
status: issues_found
---

# Phase 57: Code Review Report

**Reviewed:** 2026-11-19
**Depth:** standard (fail-open focus)
**Files Reviewed:** 3
**Status:** issues_found

## Summary

I reviewed the three committed record checks. I also read the Phase 54 helpers that `57-NYQUIST-CHECK` imports through runpy (`GitLoader`, `DictLoader`, `_header`, `def_counts`, `node_matches`).

At HEAD (f97d6bd623) all three checks print `PROBLEMS 0`. The self-tests print `10/10`, `16/16` and `15/15`. These held up:

- **Git failures.** No git failure is read as "no diff". `GitLoader.git` raises `GitFailure` on any unexpected exit, and `diff_quiet` accepts only 0 or 1. In 57-NA-CHECK, `git_ok` pushes an `L` problem, and `diff --quiet` with exit 128 is non-zero, so it is flagged.
- **Answer handling.** A typed answer is never counted as a ruling. An answer outside the offered set, or in the wrong call, is refused by `answers_problems`. A partial ruling cannot close unnamed rows, because the record must equal `render_record` byte for byte.
- **Failing nodes.** A FAILED or ERROR node listed in the transcript at EV does not map.

The fail-opens I found are below. Every Critical and Warning was reproduced, either in memory over a `DictLoader` world or with the checks' write targets pointed into the scratchpad. Nothing in the repository was written apart from this file. The reproduction scripts are at `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/baf1efc8-30c2-4cbc-beaa-78fab4cb35c8/scratchpad/review57/repro_nyq.py` and `.../review57/repro_cp.py`.

## Critical Issues

### CR57-01: 57-NYQUIST-CHECK judges the transcripts only at EV, so a FAILED line added later, or deleting the transcript, still prints PROBLEMS 0

**File:** `57-NYQUIST-CHECK.py.txt:360`, `:370-381`, `:521-528`
**Issue:** `Ctx` sets `self.ev = loader.added_by(RUN_NODES, end)`, which is the oldest commit that added the file, and `_load` reads all three transcripts with `loader.show(self.ev, path)`. Rule E checks only that `RUN_LONG` and `RECORD_RUNS` were *added* by EV. No rule compares any transcript at `--end` with its bytes at EV.

This has two consequences:

- A later commit can change `57-RUN-NODES.txt` (or the other two transcripts) to record a FAILED node. The rows still map and the check prints `PROBLEMS 0`.
- A later commit can delete a transcript. The check still prints `PROBLEMS 0`, citing evidence that no longer exists at `--end`.

`rule_M` hides this rather than catching it, because it re-renders the map from EV as well. Compare `57-CHECKPOINT-NYQ-CHECK`, which does compare its packet and record at `--end` with their adding commit (`:508`, `:814`). The map check has no equivalent.

**Reproduction** (`repro_nyq.py`, in memory). The world is the self-test world plus a map commit and a later commit:
- With `57-RUN-NODES.txt` rewritten to add `FAILED tests/test_run_service_resume.py::test_the_entry_digest_check_refuses_alone_with_the_content_check_disarmed - AssertionError`, row 53:46 stays `MAPPED` and the output is `PROBLEMS 0` (R1a).
- With `57-RUN-NODES.txt` deleted, `show(--end)` is `None` and the output is `PROBLEMS 0` (R1b).

**Fix:** Add a rule that pins each transcript at `--end` to its bytes at EV, and give it a self-test mutant:
```python
def rule_E3(ctx):
    out = []
    for path in TRANSCRIPTS:
        if ctx.loader.show(ctx.end, path) != ctx.loader.show(ctx.ev, path):
            out.append(f"E3 evidence: {path.rsplit('/', 1)[1]} at {ctx.end[:10]} differs from EV {ctx.ev[:10]} (edited or deleted)")
    return out
```
Register it in `CHECK_ORDER`, and add a mutant that edits `RUN_NODES` in a tail commit.

## Warnings

### CR57-02: The `# final:` summary is parsed but never checked, so a run whose summary reports failures still maps

**File:** `57-NYQUIST-CHECK.py.txt:312-315` (and `Ev57.finals`, `pcount`/`fcount`)
**Issue:** T3 checks only that one `# final:` line exists and comes last. Its content is stored in `ev.finals` and never read. A transcript whose final line says `7 failed, 3 passed`, but whose FAILED lines are missing (dropped while the transcript was assembled from pytest output), maps every row. Nothing reconciles the count of PASSED lines with the final summary either.

**Reproduction** (R2): replacing the final line of `57-RUN-NODES.txt` with `# final: 7 failed, 3 passed in 10.00s` still gives `ROWS 37 MAPPED 17 ... GAPS 16` and `PROBLEMS 0`.

**Fix:** In `parse_transcript`, parse the final line with `r"(?:(\d+) failed, )?(\d+) passed(?:, (\d+) skipped)?.* in [\d.]+s"`. Require `failed == len(FAILED lines)`, `passed == len(PASSED lines)` and no `error`. Raise T3 on any mismatch, and add a mutant.

### CR57-03: The `--map` overwrite guard consults only `--end`, so it rewrites the committed 57-NYQUIST-MAP.md

**File:** `57-NYQUIST-CHECK.py.txt:979-988`
**Issue:** `run_map` refuses only when the map is committed *at `--end`*. If `--end` is a commit before the map commit (for example EV 462e94c2b4), the guard passes and the committed map's working-tree file is overwritten. The docstring promises "NOTHING WRITTEN ... when ... a map is already committed". Under CLAUDE.md T-1-11 the overwrite cannot be undone with `git checkout --`.

**Reproduction** (R3): `ROOT` is redirected to the scratchpad and a sentinel file is placed at `MAP_PATH`. `run_map(GitLoader(), BASE, EV)` prints `WROTE ...57-NYQUIST-MAP.md`, exits 0, and replaces the sentinel. At the same time `GitLoader().show("HEAD", MAP_PATH)` is not None.

**Fix:** Refuse when the map is committed at HEAD or present in the working tree, whatever `--end` is:
```python
if loader.show("HEAD", MAP_PATH) is not None or (ROOT / MAP_PATH).exists():
    print("PROBLEM a map is already committed or present"); print("NOTHING WRITTEN"); return 1
```

### CR57-04: The `--render` overwrite guard consults only `--end`, and the output path is unrestricted

**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:1240-1258`
**Issue:** `run_render` refuses "when the record is already committed at --end". With `--end` set to the packet commit (2d57fe136b) and `out.md` pointing at the committed `57-CHECKPOINT-NYQ.md`, it overwrites the developer's verbatim ruling record with whatever answers file it is given. `out_path` is never checked against `RECORD_PATH`, HEAD, or existence on disk.

**Reproduction** (R5): this used a scratch copy of the committed record as `out.md` and an all-carry answers file. `run_render(GitLoader(), answers, copy, "2d57fe136b")` printed `WROTE`, exited 0, and the copy no longer equals the committed record. The record was committed at HEAD throughout.

**Fix:** Refuse when `loader.show("HEAD", RECORD_PATH) is not None`, or when `Path(out_path).exists()`. Open the file with `open(out_path, "xb")` so an existing file is never truncated.

### CR57-05: The default checkpoint check exits 0 with PROBLEMS 0 for a NOT PERFORMED record (and for a typed STOP)

**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:798-827`, `:1298-1301`
**Issue:** The exit code is driven only by `PROBLEMS`. A record that rules nothing is well-formed, so the check exits 0. Two such records:
- zero calls (`Status: NOT PERFORMED`, no Provenance line);
- all four calls made with every answer `null` (`Status: NOT PERFORMED` *with* a Provenance line).

The STOP line for a typed answer likewise exits 0. The phase-end gate in 57-06 Task 2 (`CP_EXIT=0` / `PROBLEMS 0`, and the T-57-61 row) therefore cannot tell a performed checkpoint from one that was not performed, or one stopped by a typed answer. Only the one-time Task 1 STATUS_PROV grep did. A later re-render to NOT PERFORMED would still pass the gate.

**Reproduction** (R4): through `_world` and `check_lines`, both NOT PERFORMED records give `RULED 0 CARRIED 0 NOT_RULED 16 TYPED 0` and `PROBLEMS 0`.

**Fix:** Add a mode or flag such as `--require-performed`, which exits non-zero unless the status is `PERFORMED` and `TYPED 0`. Use it in the phase-end and Phase 58 gates. At minimum, print the derived status as a `STATUS` line and make the gate assert it.

### CR57-06: The 57-NYQUIST-CHECK self-test cannot go red for rules E, L1, TOT or T5

**File:** `57-NYQUIST-CHECK.py.txt:1107-1148`, `:1231-1242`
**Issue:** No mutant targets E (evidence added by EV), L1 (the ten record legs in order), TOT (pinned totals and gap keys) or T5 (unreadable transcript lines). The baseline only asserts `problems == []`, which a disarmed rule also satisfies.

**Reproduction** (R7): with `RULES["E"]`, `RULES["L1"]`, `RULES["TOT"]` and `RULES["T5"]` replaced by `lambda ctx: []` in the module globals, `self_test()` prints `s0 baseline ok` and `SELF-TEST 16/16`.

**Fix:** Add one mutant per rule, each with its disarm/restore legs:
- E: `RECORD_RUNS` added in a commit after EV.
- L1: a RUN line dropped or reordered.
- TOT: a `ROW_DATA` class flipped via `ev_over`, so that a row becomes GAP.
- T5: an `XYZ junk` line in `RUN_NODES`.

### CR57-07: The 57-NA-CHECK self-test leaves the SC4 substance of B1, C1, A2 and A3 untested

**File:** `57-NA-CHECK.py.txt:253-256`, `:276-278`
**Issue:**
- m5 mutates `gate_end`, so B1 is caught only by its `gate_end != gate_R` leg. The PINNED line-by-line check over the blob at R (the P54_W4 / R54_01 / R54_02 lines) is never exercised.
- m7 exercises only C1's name-status leg, not the `sc4_code` leg (the SC4 no-edit diff over phases 52-54).
- m2 exercises A2's diff leg, not the log leg.
- m3 exercises A3's parent leg, not the `52-VALIDATION.md` absence leg.

**Reproduction** (R6): rules B1, A2, A3 and C1 were replaced with versions keeping only the legs the mutants touch. With the pinned-line loop, the log leg, the VALIDATION leg and the SC4 diff leg all removed, `self_test()` still prints `SELF-TEST 10/10`.

**Fix:** Add mutants on `gate_R` and `gate_end` together (line 301 changed in both, so only the pinned leg can catch it), `sc4_code = 1`, `log52 = "abc\n"`, and `validation_ls = DIR52 + "/52-VALIDATION.md\n"`. Raise the total to 14.

## Info

### IN57-01: T4 and F do not cover pyproject.toml, which holds the pytest `addopts`
**File:** `57-NYQUIST-CHECK.py.txt:72`, `:571`, `:635`. `SRC_TREES` holds only src, tests, schemas and scripts. `pyproject.toml` `[tool.pytest.ini_options]` holds `addopts`, which changes how the transcripts were produced. The C2 rule in 57-NA-CHECK covers it at the milestone level, but the run_commit-to-EV comparison does not. Add `pyproject.toml` to `SRC_TREES`.

### IN57-02: A file-level ref maps on a single PASSED node
**File:** `57-NYQUIST-CHECK.py.txt:393-401`. `file_state` accepts any one passed node with no FAILED or ERROR node. Skips and non-strict XPASS/XFAIL are counted and never gate, so a file that is mostly skipped maps. The same applies to `node_matches` (`ref[` prefix): one passing parameter maps a parametrized node even if the other parameters were never run.

### IN57-03: A collection ERROR line without `::` is not "failing" for `file_state`
**File:** `57-NYQUIST-CHECK.py.txt:327-330`, `:397`. `ERROR tests/x.py - ...` stores `tests/x.py`, but `file_state` tests `b.startswith(ref + "::")`. In practice pytest aborts on collection errors, so the row falls to "not run". The intent should still be explicit: `b == ref or b.startswith(ref + "::")`.

### IN57-04: `added_by` takes the oldest add
**File:** `57-NYQUIST-CHECK.py.txt:360`. If a transcript is deleted and re-added, EV is the first add and the new transcript is ignored. Combined with CR57-01, a superseding re-run is invisible.

### IN57-05: The dirty working tree is disclosed but never gates
**File:** `57-NYQUIST-CHECK.py.txt:719-791`. The transcripts ran against working-tree bytes of the listed dirty paths (`tests/demo3_run_request_draft.py` at the snapshot). This is by design ("rules on nothing"). Note that `PROBLEMS 0` does not attest that the runs used the committed bytes.

### IN57-06: The inline guards in `check_lines` have no self-test case
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:808-817`. There are three: the record at `--end` differs from its adding commit, the record was not committed after the packet, and the packet at `--end` differs (`:508`). They are inline, so they cannot be disarmed and have no case. They look correct on reading. I did not reproduce a failure.

### IN57-07: An answer typed under Other that equals an option label is indistinguishable from a selection
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:516-561`. The answers file has no field recording whether the answer was a selection or typed text, so typed text `Accept as ruled residual` would count as a ruling. This is inherent in the AskUserQuestion result shape. Record it as a known limit.

### IN57-08: `DATE_RE` accepts impossible dates
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:119`. `\d{4}-\d{2}-\d{2}` accepts `2026-13-45`, and nothing ties `asked_on` to a date after the packet commit. Validate with `datetime.date.fromisoformat`.

### IN57-09: Dead code
**File:** `57-CHECKPOINT-NYQ-CHECK.py.txt:918`. The local `git` in `rehearse_lines` is assigned and never used.

---

_Reviewed: 2026-11-19_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
