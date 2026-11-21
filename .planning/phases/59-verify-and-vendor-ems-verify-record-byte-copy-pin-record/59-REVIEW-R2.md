---
phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
reviewed: 2026-11-21T04:06:13Z
depth: deep
round: 2
prior_review: 59-REVIEW.md
files_reviewed: 5
files_reviewed_list:
  - tests/test_ems_v2_verify_record.py
  - tests/test_ems_v2_pin_copy.py
  - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt
  - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-COPY-PRECHECK.py.txt
  - .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-EREG-COMPARE.py.txt
findings:
  critical: 0
  warning: 5
  info: 6
  total: 11
status: issues_found
---

# Phase 59: Code Review Report, round 2 (after gap plan 59-07)

**Reviewed:** 2026-11-21T04:06:13Z
**Depth:** deep
**Files Reviewed:** 5. The scope was given explicitly; no git-diff fallback was used.
**Status:** issues_found
**HEAD:** `fc5c2441bd1a9af15cad837d1746be001224c5c4`

## Summary

This round re-checks WR59-01..09 from `59-REVIEW.md` against the 59-07 code. It also hunts for new fail-opens that
59-07 introduced. Inputs read:
- `59-07-PLAN.md`, including its threat register, T-59-100..121;
- `59-07-SUMMARY.md`;
- `59-RULINGS-EXECUTE.md` (R59E-01..03) and `59-RULINGS-PLAN.md`;
- `.planning/v6.4-DISPATCH-RULE.md` and `CLAUDE.md`.

I also traced the GSD plan discovery that D3.census is meant to mirror (`get-shit-done/bin/lib/phase.cjs`).

**Real-tree gates.** All were run read-only with `./.venv/Scripts/python.exe`, and all reproduce:

| Gate | Result |
|---|---|
| `59-DISPATCH-CHECK.py.txt` (HEAD) | `PLANS 7`, `PROBLEMS 0`, exit 0 |
| `--end 4bb17d4313...` / `--end 31f0771a67...` / `--end HEAD` | `PLANS 6 ... PROBLEMS 0` / `PLANS 6 ... PROBLEMS 0` / `PLANS 7 ... PROBLEMS 0` |
| dispatch `--self-test` | `COVERAGE OK sub-rules=58 mutated=57 unreachable=1`, `census-control OK`, `SELF-TEST 89/89`, 0 FAIL lines |
| COPY-PRECHECK `--self-test` | `COVERAGE OK sub-rules=13 mutated=13 unreachable=0`, `SELF-TEST 25/25` |
| EREG-COMPARE `--self-test` | `COVERAGE OK sub-rules=17 mutated=17 unreachable=0`, `SELF-TEST 24/24` |
| COPY-PRECHECK `--copy docs/ems_v2/ems_v2_applicability_authority_2_0_3.json --blob e8637ed0aa94f616be1edcb96edb65a4d5a6843e` | `PROBLEMS 0`, exit 0 |
| EREG baseline vs phase-end | `UNCOMPARED C PASSED=33`, `RUNS A B`, `CHANGES 0`, exit 0 |
| pytest on the two test files (process count `0` checked first; foreground) | `92 passed in 11.85s`, `PYTEST_EXIT=0` |

**Probes.** These are the round-1 probes adapted to the new code, plus new ones. All run in memory, read-only, and
live under `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\baf1efc8-30c2-4cbc-beaa-78fab4cb35c8\scratchpad\rev59r2\`:
- `probe_dispatch_r2.py`
- `probe_other_r2.py`
- `probe_tests_r2.py`
- `probe_d1rev_r2.py`

No repository file other than this review was written.

**Overall.** 59-07 closes the scenario reproduced in round 1 for seven of the nine warnings. Two are PARTIAL:
- **WR59-04.** The new `plan_like` exclusion is narrower than GSD's own plan detection.
- **WR59-08.** The run set is still not enforced.

I found five new Warnings, all reproduced, and no Critical. On today's committed state no check passes when it
should refuse. Every gap found needs a future file or record to exploit it.

## WR59-01..09 status

| Finding | Status | Evidence (this round) |
|---|---|---|
| WR59-01 (SC4/whole-tree blind spot) | **CLOSED** | D9 sees the whole tree outside `.planning/`. At HEAD `whole` = the 5 phase adds + `M tests/suite_shards.json`. In memory: `A conftest.py` gives D9.q9+D9.listed; `M examples/pilot_request.json`, `D docs/ems_v2/EMS_2_0_3_PIN_RECORD.md` and `T src/x.py` give D9.existing; `A .github/workflows/x.yml` gives D9.q9+D9.listed; unlisted `A docs/ems_v2/anything.json` gives D9.listed. D8 still only sees the 5 dirs, but every Q9 glob lies under them and D9 refuses any non-Q9 add, so the order rule covers every permitted add. Residual: WR59R2-02 (the listing can be made after the fact). |
| WR59-02 (seventh permission line) | **CLOSED** | The round-1 P1 mutant now gives `the section holds 7 non-blank lines ... [D4.extra]`. A variant with the line behind a `### extra` sub-heading gives `8 non-blank lines [D4.extra]`. |
| WR59-03 (`..` paths) | **CLOSED** | Round-1 P2: `'docs/ems_v2/../../src/hayes_verify/demo0_git_reader.py' is not a normalised repository path [D4.form]`. Load no longer probes form-failing paths. A `cat-file -e` failure other than "missing" is now a LOAD problem (IN59-09). Residual: IN59R2-02. |
| WR59-04 (inserted/odd-named plans skipped) | **PARTIAL** | `60.1-x/60.1-01-PLAN.md`, a lowercase `60-01-plan.md`, a nested `sub/60-01-PLAN.md` and a bare `PLAN.md` each give D3.census. But a GSD-canonical plan named `60-RULINGS-PLAN.md` with markdown `## Task 1`, `<TASK>` or mid-line `<task>` passes D3 with `[]`. See WR59R2-01. |
| WR59-05 (rulings unpinned; read at HEAD) | **CLOSED** | Editing the Q11 description in both the rulings and the rule now gives `the ruled section's sha256 is not the pinned 27a60895... [D1.pin]`. Load reads the rulings at `<rev>`. Residual: the D1.rev sub-rule that is supposed to guard this cannot fire (WR59R2-04). |
| WR59-06 (dispatch self-test vacuous) | **CLOSED** | Round-1 P4a-P4e now fail the self-test: q9_match->True gives `84/89`; D5 without quiet gives `88/89`; D7 without sorted/at_add/in_tree gives `85/89`; D4 without new/cite gives `87/89`; D2 reduced to stop gives `78/89`. New: D9 without listed gives `87/89`; `plan_like` forced False gives `84/89`. The same strict triple and COVERAGE exist in COPY-PRECHECK and EREG. Residual: IN59R2-01 (the legacy 18/9/6 loops are still tautological but still counted). |
| WR59-07 (pytest sub-checks without mutants) | **CLOSED** | The 27 + 29 per-sub-rule cases assert `rule(mutant) == [expected]`, the exact string. In memory: V3 cut to mode-only fails 5 cases (`V3.lines/json/object/status/deferred`), the round-1 reproduction. V8 without transcribed fails `V8.transcribed`. O3 without ordering fails `O3.record.order` and `O3.test.order`, so the O3 ordering branch is now exercised. P4 without the `ems_authority_path` check fails `P4.path`. |
| WR59-08 (EREG accepts empty/degenerate records) | **PARTIAL** | Closed for empty input, header-only input, runs with no nodes, a `# final:` that disagrees with the counts, unknown `# ` keys and `# final:` differences (FINAL leg). Still open: "Nothing requires runs A and B to exist in the baseline". A baseline cut to run A only gives `UNCOMPARED B PASSED=348`, `RUNS A`, `CHANGES 0`, exit 0. See WR59R2-03. |
| WR59-09 (later duplicate overrides) | **CLOSED** | `FAIL` then `PASS` for the same key gives `V9.duplicate`, and a second `## Results` gives `V9.headings`. Both round-1 scenarios fail. Residual: contradicting lines whose key is not *exactly* the expected key are still ignored (WR59R2-05). |

## Narrative Findings (AI reviewer)

## Warnings

### WR59R2-01: D3.census's `plan_like` exclusion is narrower than GSD's plan detection, so a `60-RULINGS-PLAN.md` that GSD runs as a plan escapes D3 and D4

**File:** `59-DISPATCH-CHECK.py.txt:94, 345-352, 442-443`

**Issue:** Any census file whose name matches `CENSUS_RULINGS_RE` (`NN[.n]-RULINGS-PLAN.md`) is dropped unless
`plan_like` is true. `plan_like` counts three things, after a BOM/CR strip:
- line 1 is `---`;
- a stripped line starts with lowercase `<task`;
- a line equals the permitted-paths heading.

GSD's own discovery is wider:
- `phase.cjs:31`, `isCanonicalPlanFile`, accepts any name ending in `-PLAN.md`, so `60-RULINGS-PLAN.md` is a plan file.
- `phase.cjs:412-414` counts tasks with `/<task[\s>]/gi`, which is case-insensitive and can occur mid-line, or with
  `/##\s*Task\s*\d+/gi`, the legacy markdown task form.

**Reproduced** (`probe_dispatch_r2.py`). With `.planning/phases/60-x/60-RULINGS-PLAN.md` added to the census, all four
bodies below give `plan_like` False and D3 `[]`, and the whole check prints `PROBLEMS 0`:
- `## Task 1: edit examples` (markdown tasks);
- `<TASK type="auto">`;
- `Tasks: <task type="auto"> ...` (mid-line);
- `##Task 1`.

GSD would index such a file as a plan with tasks, and its executor would run it. It has no permitted-paths section,
yet nothing complains. This is the WR59-04 failure ("a v6.4 plan can exist with no permitted-paths section and the
check stays green"), reopened by the 59-07 exclusion for exactly the filename the census control was written for.
T-59-103 names `plan_like` as the mitigation. D9 still refuses the commits such a plan would produce, but only after
the fact, the same backstop situation as round-1 WR59-03.

**Fix:** Make `plan_like` a superset of GSD's detection, and add one mutant per form. Keep the census control:
```python
def plan_like(text: str) -> bool:
    if text.startswith("\ufeff"):
        text = text[1:]
    t = text.replace("\r", "")
    return (t.startswith("---\n") or re.search(r"<task[\s>]", t, re.I) is not None
            or re.search(r"##\s*Task\s*\d+", t, re.I) is not None
            or any(line.strip() == HEADING for line in t.split("\n")))
```
A stricter alternative: accept a rulings record only if it has an affirmative shape, for example first line
`# Phase NN -- ... rulings` and no task marker of either GSD form.

### WR59R2-02: D9.listed compares adds with the plans at `<rev>` (or the working tree), so an unlisted add passes once a plan is edited afterwards to list it

**File:** `59-DISPATCH-CHECK.py.txt:176-198, 690-695`

**Issue:** `listed` is the union of `files_modified` over `t["plans"]`, and `t["plans"]` is the state at the end of the
checked range:
- with no `--end`, the working tree;
- with `--end`, the revision `<rev>`.

The plans are not read at the add commit. Nothing checks that a plan is unchanged after the commit that executes it:
D9 excludes `.planning/`, and D4 checks only that a plan agrees with itself and that its paths are new at BASE. So an
executor that commits an unlisted `docs/ems_v2/x.json` clears D4 and D9 by editing any v6.4 plan to name the path in
its section and in `files_modified`.

**Reproduced** (`probe_other_r2.py`):
- `A docs/ems_v2/late_listed.json` alone gives `D9.listed`.
- After the last plan's `- docs/:` line and `files_modified` name the path, with `base_exists` set to False as load's
  probe would record, D4 + D9 give `[]`.

In the default mode the mix is worse. Plans and the rule come from the working tree, while `whole`, `added` and the
rulings come from HEAD. So an *uncommitted* plan edit is enough. The dispatch rule's stop sentence ("any path a plan
does not list ... is a stop") is about the plan as dispatched, not as amended later.

**Fix:**
- For each `A` line, find the path's add commit `c` with the existing `first_add`.
- Require the path to be in the `files_modified` of some v6.4 plan read at `c^1` (`git show c^1:<plan>`). This means
  the plan listed the path before the add was committed.
- In default mode, read the plans from HEAD for D9, or refuse when a plan in the working tree differs from HEAD.
- Add a mutant whose add is listed only at `<rev>`.

### WR59R2-03: EREG-COMPARE still does not enforce the run set; a baseline missing run B, or the phase-end record passed twice, gives `CHANGES 0`

**File:** `59-EREG-COMPARE.py.txt:145-150, 207-222, 394-403`

**Issue:** FORMAT.absent refuses only baseline runs that are missing from the phase-end. The reverse is not refused:
a phase-end run that is missing from the baseline is printed as `UNCOMPARED` and is not counted. Nothing pins:
- which runs must be compared (A and B);
- which runs may be uncompared (C);
- the identity of the baseline.

**Reproduced** (`probe_other_r2.py`):
- **Baseline cut to run A** (`bt[:bt.index("# run: B")]`) against the real phase-end: `UNCOMPARED B PASSED=348`,
  `UNCOMPARED C PASSED=33`, `RUNS A`, `CHANGES 0`. `main` would exit 0. Run A's header is still well formed, so no
  FORMAT problem fires.
- **The phase-end record as both inputs:** `RUNS A B C`, `CHANGES 0`.

WR59-08 listed "Nothing requires runs A and B to exist in the baseline" and "a wrong baseline path is passed" as the
concrete risk, and T-59-107 claims "an empty or truncated EREG record compared as CHANGES 0" is mitigated. That holds
for an empty record. It does not hold for a record truncated at a run boundary. Today only a human reading `RUNS A B`
in `59-EREG-RESULT.md` stands between this and a pass.

**Fix:**
- Add `FORMAT.runset`: every phase-end run label other than an explicitly declared `--uncompared C` must be in the
  baseline. `RUNS` must equal a pre-registered list (`A B` for Phase 59).
- Refuse a baseline and phase-end that are byte-identical.
- Optionally pin the committed baseline's sha256 (or blob id) as a constant.
- Add mutants for an A-only baseline and for identical inputs.

### WR59R2-04: D1.rev can never fire on loaded facts; its mutant s9 sets the fact directly, so the WR59-05 "read at the checked revision" fix is unguarded

**File:** `59-DISPATCH-CHECK.py.txt:171-173, 365-368, 1078`

**Issue:** `load` sets `rulings_rev = rev` whatever revision the two `git show` calls actually used. So
`rulings_rev != rev` is false for every loaded fact set. D1.rev is reachable only through s9, which writes
`"0" * 40` into the fact. COVERAGE counts it as `mutated`, not `unreachable`. T-59-104 and T-59-119 cite D1.rev and s9
as part of the mitigation.

**Reproduced** (`probe_d1rev_r2.py`). I changed the two reads to `f"HEAD:{RULINGS}"` and `f"HEAD:{RULINGS_PLAN}"`,
which is exactly the round-1 WR59-05 behaviour, compiled in memory with the committed gates unchanged:
- `SELF-TEST 89/89`, exit 0;
- `--end 4bb17d43...` gives D1 `[]` and `rulings_rev` `4bb17d43...`.

Today D1.pin makes the effect harmless, because the ruled sections hash the same at HEAD and at every recorded end.
The "rulings read at `<rev>`" half of the WR59-05 fix has no check that would notice it regressing. That is the kind
of named-but-inert control that CLAUDE.md § Threat models forbids.

**Fix:** Derive `rulings_rev` from what was read, not from `rev`. For example, compare the blob id of the bytes read
(`git hash-object --stdin`, or sha1 over `blob <n>\0`) with `git rev-parse <rev>:<RULINGS>`, and record a mismatch as
`D1.rev`. Alternatively, delete D1.rev and its s9 mutant, move it to `UNREACHABLE` with a reason, and correct T-59-104
and T-59-119. Add a mutant that runs `load` with the revision swapped (in memory, as the probe does).

### WR59R2-05: the verify-record and pin-record parsers silently ignore contradicting lines whose key is not exactly the expected key

**File:** `tests/test_ems_v2_verify_record.py:73-99, 143-144, 280-285, 299-312`; `tests/test_ems_v2_pin_copy.py:54, 282-289`

**Issue:** WR59-09 is closed only for exact-key duplicates.
- `_section_lists` keeps only lines that start with `step_`/`paste_` and contain `": "`. V9 checks only the three
  expected keys.
- Any other line inside `## Results` is ignored, and so is a section whose heading is not byte-exact.
- V7 checks only that `pin: <PIN>` is present.
- The pin record's `KEY_LINE` fullmatch ignores `key : value`.

**Reproduced** (`probe_other_r2.py`, `probe_tests_r2.py`). Each of these gives `verify_record_problems == []`:
- `step_c_notice_check: PASS` followed by any of: `step_c_notice_check : FAIL`, `  step_c_notice_check: FAIL`,
  `- step_c_notice_check: FAIL`, `step_c_notice_check_rerun: FAIL`;
- a `## Results ` section (trailing space) that holds `step_a_validate_at_pin: FAIL`;
- a second line `pin: 87a46d147413bd99e931c71a1ab165eb0903f014`.

In the pin record, `git_blob : 000...0` next to the correct `git_blob:` line gives `pin_record_problems == []`.

A record that visibly says FAIL, or names a second pin, is accepted. That is the property WR59-09 set out to close.

**Fix:**
- Inside `## Results` and `## Figures`, require every non-blank, non-fenced line to fullmatch `<key>: <value>`, with
  the key in `RESULT_KEYS` / the figure keys.
- Count any line whose `.strip()` equals `## Results` or `## Figures` as such a heading.
- V7: require exactly one line starting with `pin:` (after strip).
- Pin record: any line matching `^\s*[-*]?\s*[a-z0-9_]+\s*:` must fullmatch `KEY_LINE`.
- Add one sub-case per form above.

## Info

### IN59R2-01: the legacy m-loops and the tag-level load-bearing tests still disarm the whole leg or rule, yet count toward the totals
**File:** `59-DISPATCH-CHECK.py.txt:863-890`; `59-COPY-PRECHECK.py.txt:207-226`; `59-EREG-COMPARE.py.txt:258-268`;
`tests/test_ems_v2_verify_record.py:363-417`; `tests/test_ems_v2_pin_copy.py:335-446`.

The round-1 P5 result still holds for the 18 + 9 + 6 legacy mutants. Their "disarmed" half is true by construction,
and the same is true of the 9 + 13 tag-level pytest tests. They are not a fail-open, because the strict triples and
sub-cases cover every sid. But `SELF-TEST 89/89`, `25/25` and `24/24` and the 92 nodes include 33 + 22 points that
prove only "armed". Report the strict counts separately, or reduce the legacy loops to armed-only and label them so.

### IN59R2-02: `path_form_ok` accepts `...` and trailing-dot segments; the `//`, `*` and `?` tests have no mutant
**File:** `59-DISPATCH-CHECK.py.txt:96, 328-337`.
- `path_form_ok('docs/ems_v2/...')` and `path_form_ok('docs/ems_v2/x.')` are True. On NTFS, trailing dots are
  stripped, so the file on disk is not the listed path. D9.listed would refuse the resulting add, so this fails
  closed.
- A `path_form_ok` that lets `//` and `*` through keeps `SELF-TEST 89/89` (probe P4h). Today the segment regex
  rejects them anyway.
- Reject segments that end in `.` or a space, and add s-mutants for `//`, `*` and `?`.

### IN59R2-03: the cat-file "absent" test matches English stderr text
**File:** `59-DISPATCH-CHECK.py.txt:216-222`. Under a non-English git locale, every probe becomes a LOAD problem. That
fails closed but is brittle. Set `LC_ALL=C` in `_env()`, or test absence with `git ls-tree <BASE> -- <path>` (empty
output means absent).

### IN59R2-04: COPY-PRECHECK K1 does not normalise the path
**File:** `59-COPY-PRECHECK.py.txt:95`. `startswith("docs/ems_v2/")` accepts `docs/ems_v2/../../CLAUDE.md`, the WR59-03
class in an operator-run check. Reuse a `path_form_ok`-style check.

### IN59R2-05: deleting a committed v6.4 plan is invisible
**File:** `59-DISPATCH-CHECK.py.txt:433-435, 98`. D3.min is a global `>= 6`, and D9 excludes `.planning/`. Removing a
plan file from Phase 59/60/61 passes once 7 or more remain. Combined with WR59R2-02, removing the plan that listed a
path is not seen either.

### IN59R2-06: the COVERAGE checks see only gates spelled exactly `_g(off, "...")` / `_on("...")`
**File:** `59-DISPATCH-CHECK.py.txt:1214`; `59-COPY-PRECHECK.py.txt:307`; `59-EREG-COMPARE.py.txt:370`; both tests'
coverage tests. A new check written without a gate, or with a gate spelled differently (`_g(off,"X.y")`), is outside
COVERAGE and needs no mutant. Today every check is gated. Add an AST pass that asserts every `problems.append` or
`return [...]` with a ` [<sid>]` string sits under a gate.

---

_Reviewed: 2026-11-21T04:06:13Z_
_Reviewer: Claude (gsd-code-reviewer), round 2_
_Depth: deep_
