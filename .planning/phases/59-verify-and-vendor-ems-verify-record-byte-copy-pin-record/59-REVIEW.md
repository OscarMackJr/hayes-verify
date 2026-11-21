---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
reviewed: 2026-11-20T00:00:00Z
depth: deep
files_reviewed: 5
files_reviewed_list:
  - tests/test_ems_v2_verify_record.py
  - tests/test_ems_v2_pin_copy.py
  - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt
  - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-COPY-PRECHECK.py.txt
  - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-COMPARE.py.txt
findings:
  critical: 0
  warning: 9
  info: 10
  total: 19
status: issues_found
---

# Phase 59: Code Review Report

**Reviewed:** 2026-11-20
**Depth:** deep
**Files Reviewed:** 5 (scope given explicitly; no git-diff fallback used)
**Status:** issues_found

## Summary

I reviewed the two new pytest modules and the three committed `.py.txt` record checks against 59-CONTEXT,
59-RULINGS-PLAN (R59-01..03), 59-01..06-PLAN, the EVER-01 record, the pin record, the v6.4 dispatch rule and
EGOV-01/EVER-01/EPIN-01/EREG-01. I traced into `hayes_verify.demo1a_git_reader` and
`demo1a_profile_consumption_gate.blob_at_commit`.

What I ran (all read-only, `./.venv/Scripts/python.exe`):
- `59-DISPATCH-CHECK.py.txt`: `PLANS 6`, `PROBLEMS 0`; `--self-test`: `SELF-TEST 18/18`.
- `59-COPY-PRECHECK.py.txt --self-test`: `SELF-TEST 9/9`.
- `59-EREG-COMPARE.py.txt` over the two committed records: `UNCOMPARED C PASSED=33`, `RUNS A B`, `CHANGES 0`.
- pytest on the two test files (process count checked as 0 first): 33 passed, exit 0.
- In-memory probes, under `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\baf1efc8-30c2-4cbc-beaa-78fab4cb35c8\scratchpad\rev59\`
  (`probe_dispatch.py`, `probe_ereg.py`, `probe_tests.py`). They reproduce every fail-open listed below. No
  repository file was edited.

The behaviours the focus list asked about hold at HEAD:
- **Verify-first order.** Verify record `42d8dc050d` comes before verify test `b550b89523`, which comes before
  copy, sidecar and pin record (`544f011779`), which come before the pin-copy test (`dc362449fb`). Both D8 and
  O1-O3 enforce this.
- **Reads of `../ems`.** The pin-copy tests read `../ems` at `1544dc19ba235d732c832d1651895550ed5a265d` only
  through `demo1a_git_reader` (via `blob_at_commit`, `read_blob_bytes` and `read_commit`).
- **A missing object fails, never skips.** If the pin object is absent, `blob_at_commit` returns `None` (a C4
  problem), `read_blob_bytes` raises `GitReadError`, which becomes `None` (a C5 problem), and `read_commit`
  raises outright. There is no skip token and no conftest hook.
- **The R59-01/R59-03 manifest row.** The manifest diff since the base is exactly two added lines in shard-3,
  and no existing line changed. D7 checks this correctly.

No Critical finding: I found no path where a check passes on the committed state when it should refuse.

The Warnings fall into three groups:
- **Gaps in the dispatch check.** The SC4 and dispatch-rule scope is narrower than the rule's own wording. D4
  reads only six lines of the section and does not normalise paths. Inserted phase directories are skipped
  without notice. D1 is anchored to rulings files that nothing pins.
- **The armed/disarmed/restored triple proves less than it claims.** In all five artefacts the disarm half
  cannot fail, by construction. Many sub-rules have no mutant, so they could be deleted with every self-test
  and load-bearing test still green. I reproduced this.
- **Parser looseness.** EREG-COMPARE accepts empty input. The verify-record parser lets a later duplicate line
  win.

## Warnings

### WR59-01: D5 (SC4) only sees five directories; files added or edited elsewhere, or added without being listed in any plan, pass

**File:** `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt:72-74, 160-170, 380-390`
**Issue:**
- `added` comes from `git diff --diff-filter=A BASE rev -- src schemas tests scripts docs`, and `mdrt` comes
  from the same five paths plus `.gitignore`. Any other path is never loaded as a fact, so it is never seen.
  Examples: a root `conftest.py` (it would change collection for every test), `examples/pilot_request.json`,
  `generated/...`, `.github/...`, or any of the many untracked root `persist_*.py` / `build_*.py` files
  committed by mistake.
- The dispatch rule says "The only paths a v6.4 plan may create outside `.planning/` are new paths matching
  ...". Its stop sentence also covers "any path a plan does not list". D5 enforces neither outside those five
  directories.
- D5 also never compares added paths with the union of the plans' `files_modified`. So an unlisted
  `docs/ems_v2/anything` passes.
- D8 inherits the same blind spot: the baseline-first order is checked only against adds under those five
  directories.
- The scope matches SC4 as literally worded. It does not match the rule the check is said to enforce (EGOV-01).

**Failure scenario:** a Phase 60 executor commits `conftest.py` at the root, or edits `examples/pilot_request.json`.
`59-DISPATCH-CHECK --end <rev>` still prints `PROBLEMS 0`.

**Fix:**
- Diff the whole tree, `git diff --name-status BASE rev -- . ':!.planning/'`.
- Flag every non-`A` line other than `M\ttests/suite_shards.json`.
- Flag every added path that matches no Q9 glob or is absent from every plan's `files_modified`.
- Keep the SC4 five-directory diff as a separate, additional leg.
- Add mutants for a root-level add and for an unlisted `docs/ems_v2/` add.

### WR59-02: D4 reads only the first six non-blank lines after the heading; extra permission lines are silently ignored

**File:** `59-DISPATCH-CHECK.py.txt:324` (`rest = [...][:6]`)
**Issue:** The rule requires "exactly six lines". The check takes the first six non-blank lines and never looks
at what follows before the next `## `. A seventh line such as ``- examples/: `examples/pilot_request.json` ``
passes D4. The executor reads the section as its dispatch contract, so it would treat that path as permitted.
Reproduced in memory: plan 59-01 with that line appended gives D4 problems `[]`.

**Fix:** Take `section(text, HEADING)`, drop blank lines, and require exactly six, with nothing else up to the next
heading. Add a mutant that appends a seventh bullet.

### WR59-03: D4 accepts non-normalised paths (`..`), so a plan can "permit" an existing src file under a Q9 glob

**File:** `59-DISPATCH-CHECK.py.txt:54-61, 155-158, 343-359`
**Issue:**
- The Q9 globs `^docs/ems_v2/.+` and `^tests/fixtures/ems_v2/.+` accept any characters, including `..`.
- For such a path, `git cat-file -e BASE:docs/ems_v2/../../CLAUDE.md` exits 128. git does not normalise `..`
  inside a tree path, and I measured the exit code. The path is therefore recorded as absent, that is, "new".

**Failure scenario:** a plan lists `docs/ems_v2/../../src/hayes_verify/demo0_git_reader.py` on the docs line and
in `files_modified`. D4 passes; reproduced in memory, with `base_exists` False and D4 `[]`. D5 would catch the
resulting commit as `M src/...`, but only after the edit has been made. The plan gate itself does not hold.

**Fix:**
- Reject any listed path containing `..`, `./`, `\`, `*`, `?`, a leading `/`, or a doubled `/`.
- Tighten the globs to `[A-Za-z0-9_.-]+` segments.
- Treat a non-128 `cat-file -e` failure, or any error other than "does not exist", as a load problem.

### WR59-04: PLAN_RE silently excludes inserted/decimal phase directories and non-`NN-NN` plan names

**File:** `59-DISPATCH-CHECK.py.txt:51, 137-140, 143-146`
**Issue:**
- `^\.planning/phases/(59|60|61)-[^/]*/[0-9]{2}-[0-9]{2}-PLAN\.md$` filters the glob. A GSD inserted phase
  (`60.1-.../60.1-01-PLAN.md`) is dropped without an INFO line, and so is any plan file named differently.
  None of these get D4.
- D3's `>= 6` census still passes, because Phase 59 alone has six plans.
- The result is that a v6.4 plan can exist with no permitted-paths section and the check stays green.

**Fix:** Report every `*-PLAN.md` under a 59/60/61-prefixed directory (including `NN.M-`) that PLAN_RE does not
match, as a D4 problem, not a silent skip. Pin the expected plan census per phase rather than a global minimum.

### WR59-05: D1 proves rule == rulings file, but nothing pins the rulings files; with `--end`, the rulings come from HEAD, not `<rev>`

**File:** `59-DISPATCH-CHECK.py.txt:127-128, 256-284`
**Issue:**
- D1 reads `v6.4-MILESTONE-START-RULINGS.md` and `59-RULINGS-PLAN.md` from `HEAD` and checks that the rule
  quotes them. Neither file is pinned by sha or blob id in this check or in any test (`grep` over `tests/` and
  `src/` finds no reference).
- D5 does not cover `.planning/`.
- An edit that changes a ruled option description in both the rulings file and the rule keeps D1 green. That is
  exactly the tamper T-59-01 names.
- With `--end <rev>`, the rule and plans are read at `<rev>` but the rulings at HEAD. That mixed snapshot means
  `--end` is not a reproducible historical check.

**Fix:**
- Pin the blob ids of both rulings files, or the sha256 of each ruled section, as constants in the check, and
  add a mutant that edits the rulings fact.
- Read the rulings at `<rev>` when `--end` is given, or at a fixed ruling commit.

### WR59-06: The dispatch-check self-test's "disarmed" half cannot fail, and most sub-rules have no mutant; removing them keeps 18/18

**File:** `59-DISPATCH-CHECK.py.txt:637-667` (also D2 `287-307`, D4 `317-370`, D5 `380-390`, D7 `397-455`)
**Issue:**
- **The disarm half is vacuous.** Disarm replaces the whole leg with `lambda _t: []`. Every problem carries its
  own leg's tag, so after the swap no problem can carry that tag. "disarmed" is therefore true by construction,
  and I verified this for all eight tags. "restored" is a deterministic re-run of "armed". The triple, which is
  the T-59-06 mitigation, reduces to "armed".
- **Most sub-rules have no mutant.** "armed" only asks whether any problem has the leg's tag, and several
  mutants (m7, m9) trip three sub-rules at once. Measured in memory:
  - D5 without the quiet-diff rule: 18/18.
  - D7 without the sorted-position, at-add and in-tree rules: 18/18.
  - D4 without the not-new and cites-RULE rules: 18/18.
  - D2 reduced to the stop-sentence check alone: 18/18.
- The R59-03 sorted-position rule and the same-commit at-add rule are therefore not proven load-bearing.

**Fix:**
- Disarm at sub-rule granularity, or assert the exact expected problem string per mutant, not just the tag.
- Add mutants for:
  - D2: each glob, the base sha and the RULE path;
  - D4: a listed path existing at BASE, and a missing RULE citation;
  - D5: `quiet_code=1`;
  - D7: the row out of sorted order, the row at the list end (no comma), `at_add=False`, `in_tree=False`,
    `add_commit=None`.

### WR59-07: Same pattern in both pytest modules: load-bearing legs exercise one sub-check per rule; the others can be deleted with the suite green

**File:** `tests/test_ems_v2_verify_record.py:301-355`; `tests/test_ems_v2_pin_copy.py:274-385`
**Issue:**
- `_assert_load_bearing` swaps the whole rule for a no-op, so its "disarmed" assertion is tautological. Each
  rule is then exercised by one mutant only. Sub-checks with no mutant:
  - **Verify-record test:**
    - V1: the `paste_bytes` figure (the mutant is the same length);
    - V3: `status != PASS` and the deferred check;
    - V5: the "HEAD is now at 87a46d1" and `RECORD_COMMIT` checks;
    - V6: the branch-switch check;
    - V8: the transcribed-through-model-text disclosure;
    - V9: `step_a` and `step_b`.
  - **Pin-copy test:**
    - P2: the `v1_chain_pin` value and the `CONFIRMED_EMS_PIN` / `RECORDED_EMS_PIN` names;
    - P4: `vendored_copy` and `ems_authority_path`;
    - P5: three of its four keys;
    - O3: only the "no first-add" branch (the mutant sets None); the ordering comparison of the pin record is
      never exercised.
- Reproduced: V3 cut down to the mode check alone still arms on its leg's mutant.
- Today `test_the_record_has_no_problems` and `test_the_pin_record_declares_...` still enforce these checks
  against the real records. The failure is that a later weakening of a sub-check goes unnoticed. That is the
  property the D59-04 load-bearing legs exist to prove.

**Fix:** Add one load-bearing test per sub-check, for example V3 `"status": "PASS"` changed to `"FAIL"`, V8 with the
second disclosure removed, P4 with `ems_authority_path:` changed, and O3 with `PIN_RECORD_PATH: "c1"`. Have
`_assert_load_bearing` assert the exact problem string, not just the tag.

### WR59-08: EREG-COMPARE returns `CHANGES 0` (exit 0) for empty records, header-only records, or runs with zero nodes; `# final:` is never compared

**File:** `.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-COMPARE.py.txt:25-74, 77-80, 117-130`
**Issue:**
- `compare("", "")`, header-only inputs, and a run with `# final: 1089 passed` but no node lines all give
  `CHANGES 0`. All three reproduced.
- Nothing requires runs A and B to exist in the baseline. Nothing requires a run to have at least one node.
  Nothing cross-checks the `# final:` totals against the parsed node and skip counts.
- A `# final:` difference, such as `1 passed` against `1 passed, 1 error`, is not reported.
- Any `# `-prefixed line inside a run is silently dropped (lines 53-54).
- The concrete risk: the record writer, which "is written by code from pytest's own output", drops node lines
  in both runs, or a wrong baseline path is passed. The node-by-node comparison Q11 requires then degrades
  silently to a pass.

**Fix:**
- Make it a FORMAT problem when there are no runs, when a run has no nodes, or when the parsed per-outcome
  counts disagree with the `# final:` totals.
- Compare `final` minus the timing text.
- Accept only the known `# ` header keys inside a run.
- Add self-test mutants for empty input and for a final/count mismatch.

### WR59-09: The verify-record parser lets a later duplicate `step_*` / `paste_*` line or a second `## Results` section override the first

**File:** `tests/test_ems_v2_verify_record.py:72-83`
**Issue:** `_section_values` uses a dict, so the last value wins, and `inside` is re-entered for every `## Results`
heading. Reproduced: `step_c_notice_check: FAIL` followed by `step_c_notice_check: PASS` gives no problem. So does
a first `## Results` section with `step_a...: FAIL` followed by a second `## Results` with PASS. A record that says
FAIL is accepted. The pin-copy test's `key_values` / `_single` already does this strictly; this parser should
match it.

**Fix:** Collect values as lists and require exactly one occurrence of each key. Require exactly one `## Results` and
one `## Figures` heading. Add a mutant that inserts a contradicting duplicate.

## Info

### IN59-01: Unreachable branch in D4 for the manifest
**File:** `59-DISPATCH-CHECK.py.txt:350-353`. `p == MANIFEST` can hold only after `p.startswith(d)` has passed, so
`d` is always `tests/` there, and the "allowed only on the tests line" problem can never fire. Remove it, or
check MANIFEST before the directory test.

### IN59-02: V4's pin-abbreviation check is a tautology over two constants
**File:** `tests/test_ems_v2_verify_record.py:192-193`. `PIN.startswith("1544dc1")` can never fail at run
time. Tie the abbreviation to the paste instead: extract the hex after "Previous HEAD position was " and assert
that `PIN.startswith(it)`.

### IN59-03: The `paste_lines` figure is never checked
**File:** `tests/test_ems_v2_verify_record.py:140-149`. A record with `paste_lines: 99` passes (reproduced).
Compare it with `len(fence lines)`.

### IN59-04: The sidecar is outside the O-rules; O3's ordering branch has no mutant
**File:** `tests/test_ems_v2_pin_copy.py:178-189, 448-454`. `SIDECAR_PATH` is part of "the copy with its git blob
id" but has no order rule. D8 of the dispatch check covers it, but the pytest does not. Add an O-rule for the
sidecar.

### IN59-05: The EMS root is never confirmed to be `../ems`
**File:** `tests/test_ems_v2_pin_copy.py:33, 388-423`. `git -C <EMS_ROOT>` discovers upward if `../ems` is
missing or is not a repository. `demo1a_git_reader.repository_root_confirmed` exists but is not called. This is
not a fail-open, because the recorded blob and PIN must still resolve. Asserting
`repository_root_confirmed(repository_root=EMS_ROOT)` would make "reads ../ems" a checked fact.

### IN59-06: EREG skip map ignores skip reasons
**File:** `59-EREG-COMPARE.py.txt:22, 55-58`. A skip at the same `path:line` whose reason changes (for example to
"EMS clone absent") with an equal count is not a change (reproduced). Key on `(location, reason)`.

### IN59-07: COPY-PRECHECK details
**File:** `59-COPY-PRECHECK.py.txt:52-53, 69-73, 159-169`.
- `_git` passes the full environment (the `GIT_*` variables are not stripped, unlike the dispatch check).
- K5 decodes the bytes without the newline translation that the real sweep's `read_text` applies.
- The self-test covers only K7's `check_attr`. The `check_ignore` and `autocrlf` sub-checks have no mutant.

### IN59-08: D2 is presence-only
**File:** `59-DISPATCH-CHECK.py.txt:287-307`. D2 confirms that the five globs appear. It does not confirm that the
rule states exactly those paths and no others, which EGOV-01 requires ("the exact permitted paths"). An extra
permitted path added to `## The v6.4 rule` keeps D2 green.

### IN59-09: A `cat-file -e` error is read as "absent at base"
**File:** `59-DISPATCH-CHECK.py.txt:157-158`. Any non-zero exit, including a bad object or a corrupt repository,
marks a path as new. The `git_ok` calls on BASE would usually record a LOAD problem anyway. Distinguish "does
not exist" from other errors.

### IN59-10: D7 checks the manifest's final state, not each commit
**File:** `59-DISPATCH-CHECK.py.txt:442-454`. R59-01 says the row is added "in the same commit as the file, with
no other byte changed". D7 checks only that the row is present at the add commit and absent at its parent. An
intermediate commit that changes `seconds` and a later one that reverts it pass. Also, the check is a `.py.txt`
run only by hand and is in no pytest suite, so its enforcement in Phases 60-61 depends on the orchestrator
running it.

---

_Reviewed: 2026-11-20_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
