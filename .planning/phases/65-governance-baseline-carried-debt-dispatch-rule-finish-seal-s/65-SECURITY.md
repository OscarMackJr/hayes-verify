---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
audited: 2026-11-26
audited_at_head: 567749cba5
asvs_level: not set (no <config> block was supplied)
rows_total: 37
rows_per_plan: {65-01: 8, 65-02: 5, 65-03: 7, 65-04: 9, 65-05: 8}
threats_closed: 30
threats_closed_by_ruling: 4
threats_accepted: 3
threats_open: 0
residuals_routed_to_65_1: [R65-E1 regen-pin node, CR65-W1, CR65-W2]
audit_script: 65-sec-audit.py sha256 1d98e75fab68745c9a8ce49d1d1bc1dd5bdc283aff131b418edad46d00f93b1b
---

# Phase 65 -- Security audit (threat-mitigation verification)

I checked every STRIDE row of the five Phase 65 plans with a script. I did not sample. The project rule is CLAUDE.md
§ "Threat models: a mitigation must name what enforces it". A `mitigate` row is CLOSED only when every check it
names exists in the tree (or was created by that plan's own commit) and passes when it is run again now. A
`checkpoint:human-verify` counts only if a developer performed it. An `accept` row needs a rationale.

**Result: 37 rows. 30 CLOSED, 4 CLOSED-BY-RULING, 3 ACCEPTED, 0 OPEN.**

The four CLOSED-BY-RULING rows (T-65-33, T-65-34, T-65-43, T-65-44) did not pass their literal check. The compare
printed `COMPARE_DIFFERS`, not `COMPARE_OK`, at 65-04 Task 3 and again at 65-05 Task 2. The audit re-ran the compare
on the original outputs and got the same result. Each time the only CHANGED node is
`tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration`. The developer ruled on
that node in R65-E1. These rows are not reported as passes.

## Method

- **Parsing.** Each plan's register comes from the last `<threat_model>` block in the file (`rfind`). The script
  asserts the row count for each plan (8/5/7/9/8) and a total of 37. Each plan has exactly one opening tag.
- **What the script checks.** Every `mitigate` row has an explicit list of named checks, kept in `SPEC` in the
  script. The script pulls every test-function name, scratch-script name and sub-rule id out of the Mitigation Plan
  cell. It then asserts both of these:
  - every extracted name is checked, so nothing named is skipped;
  - every checked name of those kinds appears in the cell, so nothing is invented.
  The one allowed substitute is `65-05-astdiff.py` for T-65-43. It is a byte copy of `65-04-astdiff.py`, labelled as
  such in 65-05-SUMMARY.
- **Self-satisfaction excluded.**
  - Evidence text never comes from the threat block.
  - The SUMMARY "Threat rows" self-claim bullets are cut out before any text is searched.
  - A test that a row says was "created in Task 1" must meet two conditions. Its `+def` must appear in the plan's own
    commit (C65-T1 or C65-T2). Its label (FINTEST, SUBTEST, ...) must be named in a `<task>` outside the threat block.
- **Checks re-run live at HEAD `567749cba5`.** Every run used `./.venv/Scripts/python.exe`:
  - CHECK66 default run and `--self-test`;
  - both classifier self-tests;
  - a full re-classification of the 65-03 shard outputs by CLASS65;
  - the 65-03 Task 3 SETS_EQUAL / NONODE / BAD_HEADINGS computation;
  - `65-01-verbatim.py`;
  - `65-03-rerun-check.py`, with and without `--self-test`;
  - both astdiff scripts, between the exact plan commits;
  - `65-04-compare.py` over the t1, t2 and 65-05 TARGETED outputs. EV65-N was redirected into scratch, and the
    regenerated file equals the committed one byte for byte;
  - git order, ancestry, name-status, numstat and seam checks;
  - the per-plan snapshot `cmp`.
- **Embedded scripts.** For each one, the sha256 of the code block in the SUMMARY equals the sha256 recorded there,
  and both equal the sha256 of the scratch file on disk.
- **Pytest.** Runs went through `65-sec-runpytest.py`, one at a time and never concurrently, with
  `-q -rA -p tests.aa4_suite_netblock`:

| Run | Target | Result |
|-----|--------|--------|
| pin | `tests/test_run_service_applicability_pin.py` | exit 0, `24 passed in 5.15s` |
| lint | `tests/test_lint_line_length_regression.py` | exit 0, `8 passed in 2.64s` |
| agree | `tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original` | exit 0, `1 passed` |
| swept | `tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob` | exit 0, `1 passed` |
| cm35 | the 35 node ids of `65-CRASH-MATRIX-35.txt` | exit 0, `35 passed in 35.30s` |
| regen | `tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration` | exit 1, `1 failed`; the failure text is the crash-matrix byte pin `420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b` (red by ruling R65-E1, routed to 65.1) |

The dispatch check is `.planning/v6.6-DISPATCH-CHECK.py.txt`. Its default run printed `PLANS 5` / `PROBLEMS 0`, exit
0. `--self-test` printed `COVERAGE OK` and `SELF-TEST 56/56`, with 0 FAIL lines. Plan rows that name
`.planning/v6.6-DISPATCH-CHECK.py` are read as the `.py.txt` path, per `.planning/v6.6-DISPATCH-RULE.md` § Amendment.

## Threat verification -- 65-01 (8 rows)

| Threat ID | Category | Disposition | Verdict | Evidence (live unless marked recorded) |
|-----------|----------|-------------|---------|----------------------------------------|
| T-65-01 | Tampering | mitigate | CLOSED | `"D.never"` defined and used in CHECK66. Self-test: `CASE never CLAUDE.md ok`, 16/16 `never` cases ok (9 globs + 7 exact paths), `CASE strict D.never ok`. Default run `PROBLEMS 0`. |
| T-65-02 | Elevation of privilege | mitigate | CLOSED | `D.seam`/`D.new` present. Cases ok: `out-of-seam D.seam`, `out-of-seam D.new` (run_service_store.py / run_service_new.py), `crash matrix in a Phase 66 plan -> D.seam`, `existing .planning/STATE.md -> D.seam`. |
| T-65-03 | Repudiation | mitigate | CLOSED | `NEVER_GLOBS` pins 8/19/9/2/5/24/12/6/2 present. `CASE non-vacuity on the real base ok` (seven exact paths, one absent). `CASE shape zero plans -> D.census ok`. Default run `PLANS 5`. |
| T-65-04 | Tampering | mitigate | CLOSED | `CASE base-relativity ok` (recorder asserts argv equality, no `HEAD`). `GIT_ARGV` is the single `git ls-tree -r --name-only -z fdd84a4be9...` argv. |
| T-65-05 | Tampering | mitigate | CLOSED | `R.prefix`, with `RULE_PREFIX_LENGTH 11308` / sha256 `5bfa5c85...` pinned. The rule is now 11996 B, and its first 11308 B hash to the pin. Cases ok: `strict R.prefix`, `rule changed prefix byte -> R.prefix`, `rule appended Phase 66 seam -> no problem`. |
| T-65-06 | Denial of service | mitigate | CLOSED | `tests/test_lint_line_length_regression.py` gave `8 passed` (live). `RUFF_EXIT=0` and `LONG 0` are recorded in 65-01-SUMMARY. The red that the `.py` name caused was resolved by the developer ruling "Rename to .py.txt (Recommended)", recorded in RULE66 § Amendment. |
| T-65-07 | Repudiation | mitigate | CLOSED | `65-01-verbatim.py`: block sha == recorded == disk `9dfab187...`. Re-run prints `VERBATIM_OK`. |
| T-65-08 | Tampering | mitigate | CLOSED | Snapshot `cmp` of `65-01-{porc,count,diff}-before/after`: all equal. C66-1 and the rename commit touch only `.planning/` paths. |

## Threat verification -- 65-02 (5 rows)

| Threat ID | Category | Disposition | Verdict | Evidence |
|-----------|----------|-------------|---------|----------|
| T-65-10 | Repudiation | mitigate | CLOSED | EV65-E `389f0992e1` lists exactly one `A` path. Every phase commit is an ancestor of HEAD (ANC 1). The rev-list order is P0 < C66-1 < rename < EV65-E < EV65-K < F65 < EV65-B < C65-T1 < ... (ORDER_OK). FROZEN_HEAD_OK: the windows-file F65 equals `8b725e0cc1`, and EV65-B's parent is F65. `CLASS.expected_pin` is present. The CLASS65 self-test prints `REAL-PINS OK`. EXP65 hashes to CLASS65's `EXPECTED_SHA256`. |
| T-65-11 | Tampering | mitigate | CLOSED | Recomputed `DIFF_LINES 12` (at most 14). The `BASELINE_SHA256` and `CARRIED_SHA256` lines are identical in both files. CLASS641 and CLASS65 both print `SELF-TEST 31/31`. |
| T-65-12 | Repudiation | mitigate | CLOSED | `CLASS.prior_green`, `CLASS.baselined` and `CLASS.no_baseline_red` are present. The CLASS65 self-test prints `COVERAGE OK` and `31/31`. |
| T-65-13 | Tampering | mitigate | CLOSED | `65-02-expected.py`: block sha == recorded == disk `6f4a895f...`. Its scratch output ends `EXPECTED_OK`, with 8 `ADDED`, 0 `REMOVED`, and collect `PYTEST_EXIT=0`. |
| T-65-14 | Tampering | mitigate | CLOSED | `65-02` snapshot `cmp`: all equal. EV65-E and EV65-K each list exactly one path. |

## Threat verification -- 65-03 (7 rows)

| Threat ID | Category | Disposition | Verdict | Evidence |
|-----------|----------|-------------|---------|----------|
| T-65-20 | Tampering | mitigate | CLOSED | FROZEN_HEAD_OK, ANC 1 and ORDER_OK, as for T-65-10. `CLASS.expected_pin` and `CLASS.baseline_pin` are present. The CLASS65 self-test prints `REAL-PINS OK`. |
| T-65-21 | Denial of service | mitigate | CLOSED | `65-03-rerun-check.py`: block sha == recorded == disk `c8f5b009...`. `--self-test` prints `RERUN SELF-TEST 3/3`. A re-run over the scratch shard outputs prints `RERUN_OK`, with no `KP_UNREAD`. The KP strict-read sha256 `44a09966...` is recorded. `CLASS.kp_unread`, `cut`, `rerun_unclean` and `rerun_unjustified` are present. |
| T-65-22 | Tampering | mitigate | CLOSED | `65-03-collect-check.txt` reads `whole 9395 shards [57, 1534, 1627, 1498, 1305, 3374]` / `PROBLEMS 0`, which equals EXP65 `# COLLECTED`. `CLASS.collected` and `CLASS.summary_count` are present. |
| T-65-23 | Repudiation | mitigate | CLOSED | The three sub-rules are present. Re-classifying the six scratch shard outputs with CLASS65 ends `FINDINGS 0`, the same as `65-WREG-RESULT.md` (FINDINGS_MATCH). The recomputed Task 3 verify reads `FINDING_NODES 0 RULED_NODES 0 NONODE 0` (SETS_EQUAL). |
| T-65-24 | Elevation of privilege | mitigate | CLOSED | `checkpoint:human-verify` with FINDINGS 0. The plan prescribes that nothing is asked in that case. 65-03-SUMMARY says "no question was put to the developer" and "No approval and no ruling is recorded". `65-WREG-RULINGS.md` does not exist, and no commit ever touched it. `BAD_HEADINGS 0`. The audit records no approval and treats none as given. |
| T-65-25 | Repudiation | mitigate | CLOSED | The non-planning diff V66BASE..EV65-B is empty. The first non-planning commit since V66BASE is C65-T1 `375367d930`, which comes after EV65-B. |
| T-65-26 | Information disclosure | mitigate | CLOSED | `SRCTESTS_SAME` is recorded, and the before-list is in scratch. `65-03` snapshot `cmp`: all equal. No scratch-named file (`.py`, `.ps1`, `.xml`, `.lst`, shard, kp, cmp) exists under `.planning/`. |

## Threat verification -- 65-04 (9 rows)

| Threat ID | Category | Disposition | Verdict | Evidence |
|-----------|----------|-------------|---------|----------|
| T-65-30 | Tampering | mitigate | CLOSED | FINTEST `test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms`: def is in the pin file, `+def` is in C65-T1, FINTEST is named in Task 1, and it PASSED live. Residual CR65-W1 (a raising key or `__eq__` escapes `run()` instead of exit 34; fail-closed; in-process only) is routed to 65.1 by R65-E3. |
| T-65-31 | Repudiation | mitigate | CLOSED | FINLEG `test_the_finish_seal_applicability_stop_is_load_bearing` and FINORDER `test_the_finish_seal_stop_precedes_both_arms`: both are added by C65-T1, both are named in Task 1, and both PASSED live. |
| T-65-32 | Tampering | mitigate | CLOSED | `65-04-astdiff.py`: block sha == recorded == disk `ad3872b5...`. Its `_by_name` over the plan base `5d681a0817` and C65-S1 gives `['_existing_run']`. `run_service_terminal.py` is unchanged from 5d681a0817 to HEAD (TERMINAL_SAME). |
| T-65-33 | Repudiation | mitigate | **CLOSED-BY-RULING** | `65-04-compare.py`: block sha == recorded == disk `725495e7...`. The t1 `--expect35` re-run gives `NODES_EQUAL`, and the regenerated EV65-N equals the committed file. **The Task 3 `COMPARE_OK` was NOT met.** The t2 re-run gives `COMPARE_DIFFERS`: CHANGED 1, GONE 0, and the sole CHANGED node is the R65-E1 node (PASSED -> FAILED). The row's own STOP branch fired. The developer ruled "Gap plan: admit R65-01 (Recommended)" (R65-E1, `3a830ed0b0`). The node is still red at HEAD (live) and is routed to 65.1 (R65-E2). |
| T-65-34 | Tampering | mitigate | **CLOSED-BY-RULING** | C65-M numstat on the crash matrix is `27 4`, and the file is unchanged since. The override is keyed on `row[0] in R65_01_BOUND_FINISH_ROWS` (`frozenset({46, 47})`) at 2 driver sites, plus the `finish_blocked` set-up (rows 101/102). Of BASE65's crash-matrix nodes, 696 have 0 CHANGED/GONE in t2. The 35 nodes gave `35 passed` (live). **The literal `COMPARE_OK` was not printed.** The one CHANGED node lies outside the crash matrix, and it is red only because the R65-01 edit changed the crash matrix's bytes. That consequence was ruled in R65-E1 and is routed to 65.1. |
| T-65-35 | Repudiation | mitigate | CLOSED | Same live order check as T-65-25. EV65-B is an ancestor of C65-T1, and V66BASE..EV65-B has an empty non-planning diff. |
| T-65-36 | Denial of service | mitigate | CLOSED | The t1 TARGETED run started (output mtime minus 1078 s) after the C65-S1 commit time. `test_every_swept_src_file_matches_its_head_blob` is in the crash-matrix file. It PASSED live, and it is PASSED in both t1 and t2. t1 `NODES_EQUAL`. |
| T-65-37 | Tampering | mitigate | CLOSED | FINLEG disarms through `pytest.MonkeyPatch()` and has no `write_bytes`/`write_text`. `65-04` snapshot `cmp`: all equal. The non-planning paths V66BASE..HEAD are exactly the three seam files. Every commit from P0 to HEAD touches only `.planning/` or the seam. |
| T-65-SC | Tampering | accept | ACCEPTED | Rationale: this plan installs nothing (65-RESEARCH.md § Package Legitimacy Audit). Confirmed live: no dependency manifest changed from V66BASE to HEAD. |

## Threat verification -- 65-05 (8 rows)

| Threat ID | Category | Disposition | Verdict | Evidence |
|-----------|----------|-------------|---------|----------|
| T-65-40 | Spoofing | mitigate | CLOSED | SUBTEST `test_a_dict_subclass_with_an_overridden_get_is_refused_through_run`: `+def` is in C65-T2, SUBTEST is named in Task 1, and it PASSED live. |
| T-65-41 | Tampering | mitigate | CLOSED | EXACTLEG `test_the_exact_type_check_is_load_bearing` and EXACTAST `test_applicability_bound_uses_no_isinstance_on_its_inputs`: both are added by C65-T2, both are named in Task 1, and both PASSED live. Residual CR65-W2 (the leg proves the five clauses only together; a non-`isinstance` semantic weakening can pass EXACTAST) is routed to 65.1 by R65-E3. A literal revert to `isinstance` is caught by EXACTAST. |
| T-65-42 | Repudiation | mitigate | CLOSED | LEGTEST `test_the_verify_applicability_binding_check_is_load_bearing` (existing, rewritten) PASSED. CLAUSEAST `test_the_verify_binding_clause_sits_only_in_verified_rebuild` is added by C65-T2 and PASSED. MODULE_WIDE_PATCH 0: LEGTEST's source patches `entry._verified_rebuild` only, with no `setattr(entry, "_applicability_bound", ...)`. |
| T-65-43 | Tampering | mitigate | **CLOSED-BY-RULING** | `65-05-astdiff.py` (the labelled byte copy of `65-04-astdiff.py`, both sha-matched): `_by_name` over 65-04-SUMMARY `1a20e4d540` and C65-S2 gives `['_applicability_bound']`. Nothing has changed from C65-S2 to HEAD. The agreement test PASSED live. `tests/test_run_service_entry_sources.py` is unchanged since V66BASE (SOURCES_TEST_SAME). **The TARGETED compare gives `COMPARE_DIFFERS`**, and its sole CHANGED node is the R65-E1 node. 65-05-SUMMARY calls its own "criterion met" reading an orchestrator instruction, not a ruling. The audit does not rely on that reading. It closes the row only on R65-E1, whose selected option reads "Continue with 65-05. Then plan and run a gap-closure plan ..." for this node. |
| T-65-44 | Repudiation | mitigate | **CLOSED-BY-RULING** | Same compare re-run: CHANGED 1, GONE 0, NEW exactly the seven named nodes, all PASSED, so `COMPARE_DIFFERS`. The sole CHANGED node is the R65-E1 node, with the same failure text and no crash-matrix byte changed in 65-05. It is covered by R65-E1 and routed to 65.1. Any other CHANGED node would have made this row OPEN. |
| T-65-45 | Tampering | accept | ACCEPTED | Rationale: not named by DDEBT-02 or the review, and unreachable through `main`, which passes `json.loads` output only. This is an agent pick (OQ6), not a developer ruling. CR65-IN-01 measured it reachable through in-process `run()` on every call site, which is consistent with the rationale. It is carried, recorded only, by R65-E3 ("CR65-IN-01..05 are carried"). |
| T-65-46 | Tampering | mitigate | CLOSED | EXACTLEG and LEGTEST disarm only through `pytest.MonkeyPatch()` and have no on-disk write. `65-05` snapshot `cmp`: all equal. The seam listing since V66BASE is exactly the three seam files. |
| T-65-SC | Tampering | accept | ACCEPTED | As in 65-04. No dependency manifest changed. |

## Open threats

None. `threats_open: 0`.

Two kinds of item are not open threats, but they are not plain passes either. They are listed so that no one reads
them as passes:

1. **CLOSED-BY-RULING (4).** T-65-33, T-65-34, T-65-43 and T-65-44 never printed their literal `COMPARE_OK`. They
   are closed only by the developer ruling R65-E1. If Phase 65.1 does not land the regen-pin fix, these four rows
   must be re-audited.
2. **Residuals routed to Phase 65.1 by developer ruling.** These are:
   - the R65-E1 red node (R65-E1 and R65-E2);
   - CR65-W1, against T-65-30 (R65-E3);
   - CR65-W2, against T-65-41 (R65-E3).

## Accepted risks log

| Threat ID | Plan | Risk | Rationale | Who decided |
|-----------|------|------|-----------|-------------|
| T-65-SC | 65-04 | package installs | the plan installs nothing; verified, no manifest change V66BASE..HEAD | plan text (accept) |
| T-65-SC | 65-05 | package installs | as above | plan text (accept) |
| T-65-45 | 65-05 | `str` subclass with a lying `__eq__` as a citation value | unreachable through `main`, which passes only `json.loads` output; reachable through in-process `run()` (CR65-IN-01) | agent pick OQ6; carried, recorded only, by developer ruling R65-E3 |

## Unregistered flags

- **SUMMARY `## Threat Flags`.** Only 65-01-SUMMARY has this section, and it reads "None". The other four SUMMARYs
  have no such section. No flag needs mapping.
- **CR65-W1.** This is a new raise path on FINISH_SEAL, introduced by the T-65-30 mitigation, and no row registers
  it. It maps to T-65-30 as a residual, is fail-closed, and is routed to 65.1 by R65-E3. Recorded as a WARNING, not
  a blocker.

## Observations (informational, not threat rows)

- **Uncommitted ROADMAP edit.** The current `git status --porcelain -uall` differs from the 65-05 final snapshot by
  one line: ` M .planning/ROADMAP.md`. It is an uncommitted ROADMAP edit that marks Phase 65 complete and inserts
  Phase 65.1, apparently the orchestrator's phase-close work. It falls outside every plan's before/after window, and
  every plan's own snapshots compare equal. Nothing else differs. Writing this file adds one more untracked path.
- **One helper script hash not cross-checked.** `65-01-append.py` is a helper and no row names it. Its sha256 is
  recorded in 65-01-SUMMARY, but the audit's embedded-block matcher did not pair that sha with its code block,
  because they are more than 400 characters apart. Its hash was therefore not cross-checked. It is not an enforcing
  check for any row.
- **No ASVS level given.** No `<config>` block was supplied, so no ASVS level or `block_on` policy was applied.

## Appendix A -- audit script

`65-sec-audit.py` (session scratch `ph65/`), sha256 `1d98e75fab68745c9a8ce49d1d1bc1dd5bdc283aff131b418edad46d00f93b1b`. Run from the repository root as
`./.venv/Scripts/python.exe -B <scratch>/65-sec-audit.py`; exit 0.

````python
"""65-SECURITY audit: every STRIDE row of 65-01..05, by script, not by sampling.

Run from the repository root:  ./.venv/Scripts/python.exe -B <this file>
Read-only on the repository: it runs git read commands, the dispatch check and its self-test, the
two classifier self-tests, a re-classification over the scratch shard outputs, and exec'd copies
of the plans' scratch checks with every write redirected into SCRATCH. It reads the pytest outputs
written by 65-sec-runpytest.py. Rules on nothing.

Per row: the threat block is parsed from the LAST <threat_model> of the plan; the row count per plan
is asserted. Each mitigate row has an explicit SPEC of named checks; the script asserts that every
test name, scratch-script name and sub-rule id auto-extracted from the Mitigation Plan cell is covered
by the SPEC (so no named check is skipped), and that every SPEC name of those kinds occurs in the
cell (so none is invented). Text searched for evidence never includes the threat block itself, and
SUMMARY self-claims ("Threat rows" bullets) are cut out before searching.
"""
from __future__ import annotations

import ast
import difflib
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path.cwd()
assert (ROOT / ".venv/Scripts/python.exe").exists(), "run from the repository root"
PY = str(ROOT / ".venv/Scripts/python.exe")
SCRATCH = Path(__file__).resolve().parent
PH = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
PH641 = ROOT / ".planning/phases/64.1-close-gap-wbind-01-verify-path-citation-binding"
CHECK66 = ROOT / ".planning/v6.6-DISPATCH-CHECK.py.txt"
RULE66 = ROOT / ".planning/v6.6-DISPATCH-RULE.md"
CLASS65 = PH / "65-WREG-CLASSIFY.py.txt"
CLASS641 = PH641 / "64.1-WREG-CLASSIFY.py.txt"
V66BASE = "fdd84a4be90902d9365e6bfad4857f6ca974ddb8"
SEAM = {"src/hayes_verify/run_service_entry.py", "tests/test_run_service_applicability_pin.py",
        "tests/test_run_service_crash_matrix.py"}
R65E1_NODE = "tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration"
PIN = "tests/test_run_service_applicability_pin.py::"
EXPECTED_ROWS = {"01": 8, "02": 5, "03": 7, "04": 9, "05": 8}


def rd(p: Path) -> str:
    return p.read_bytes().decode("utf-8").replace("\r\n", "\n")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git(*a: str) -> tuple[int, str]:
    r = subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", errors="replace")


def full(h: str) -> str:
    return git("rev-parse", h)[1].strip()


def runpy(*a: str) -> tuple[int, str]:
    r = subprocess.run([PY, "-B", *a], cwd=str(ROOT), capture_output=True)
    return r.returncode, r.stdout.decode("utf-8", errors="replace").replace("\r\n", "\n")


# ---------------------------------------------------------------- 1. parse every row
ROWS: list[dict] = []
PLAN_NOTHREAT: dict[str, str] = {}
for k in sorted(EXPECTED_ROWS):
    text = rd(PH / f"65-{k}-PLAN.md")
    start = text.rfind("<threat_model>")
    end = text.find("</threat_model>", start)
    assert start >= 0 and end > start, k
    block = text[start:end]
    PLAN_NOTHREAT[k] = text[:start] + text[end + len("</threat_model>"):]
    n = 0
    for line in block.split("\n"):
        if not line.startswith("| T-65-"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        assert len(cells) == 5, (k, line[:60])
        ROWS.append({"plan": k, "id": cells[0], "cat": cells[1], "comp": cells[2], "disp": cells[3],
                     "mit": cells[4]})
        n += 1
    print(f"PLAN 65-{k} opens={text.count('<threat_model>')} last_block_at={start} rows={n}")
    assert n == EXPECTED_ROWS[k], (k, n)
print(f"TOTAL_ROWS {len(ROWS)}")
assert len(ROWS) == 37

# ---------------------------------------------------------------- 2. evidence sources (no threat block)
SUMMARY: dict[str, str] = {}
for k in EXPECTED_ROWS:
    s = rd(PH / f"65-{k}-SUMMARY.md")
    s = re.sub(r"\n- \*\*Threat rows\.\*\*.*?(?=\n## |\Z)", "\n", s, flags=re.S)  # cut self-claims
    SUMMARY[k] = s
ALL_SUMMARIES = "\n".join(SUMMARY.values())

TEST_DEFS: dict[str, list[str]] = {}
for p in sorted((ROOT / "tests").rglob("*.py")):
    for m in re.finditer(r"^def (test_\w+)\(", p.read_bytes().decode("utf-8", errors="replace"), re.M):
        TEST_DEFS.setdefault(m.group(1), []).append(p.relative_to(ROOT).as_posix())

PYTEST = {}
for name in ("pin", "lint", "agree", "swept", "cm35", "regen"):
    out = rd(SCRATCH / f"65-sec-pytest-{name}.txt")
    code = rd(SCRATCH / f"65-sec-pytest-{name}-exit.txt").strip()
    summ = [x for x in out.split("\n") if re.search(r"\d+ (passed|failed)", x) and " in " in x]
    PYTEST[name] = {"out": out, "exit": code, "summary": summ[-1].strip("= ") if summ else None}
    print(f"PYTEST {name} exit={code} summary={PYTEST[name]['summary']}")


def node_passed(run: str, node: str) -> bool:
    return f"PASSED {node}" in PYTEST[run]["out"].split("--- stderr ---")[0]


# ---------------------------------------------------------------- 3. live re-executions
LIVE: dict[str, tuple[bool, str]] = {}


def live(key: str, ok: bool, detail: str) -> None:
    LIVE[key] = (bool(ok), detail)
    print(f"LIVE {key} {'OK' if ok else 'FAIL'} {detail}")


# 3a dispatch check, default and self-test
c, o = runpy(str(CHECK66))
live("check66_default", c == 0 and o.rstrip().endswith("PROBLEMS 0") and "\nPLANS 5\n" in "\n" + o,
     f"exit {c}; tail {o.strip().splitlines()[-2:]}")
c, st66 = runpy(str(CHECK66), "--self-test")
m = re.search(r"SELF-TEST (\d+)/(\d+)", st66)
fails = [x for x in st66.split("\n") if x.endswith(" FAIL")]
live("check66_selftest", c == 0 and m and m.group(1) == m.group(2) and not fails and "COVERAGE OK" in st66,
     f"exit {c}; {m.group(0) if m else None}; FAIL lines {len(fails)}")
CASES = {x[5:-3] for x in st66.split("\n") if x.startswith("CASE ") and x.endswith(" ok")}


def case_ok(name: str) -> bool:
    return name in CASES


never_cases = [x for x in CASES if x.startswith("never ")]
live("check66_never_cases", len(never_cases) == 16 and case_ok("never CLAUDE.md"),
     f"{len(never_cases)} 'never' cases ok (9 globs + 7 exact paths)")
rule = RULE66.read_bytes()
ck = rd(CHECK66)
plen = int(re.search(r"^RULE_PREFIX_LENGTH = (\d+)$", ck, re.M).group(1))
psha = re.search(r'^RULE_PREFIX_SHA256 = "([0-9a-f]{64})"$', ck, re.M).group(1)
live("rule_prefix_pin", sha(rule[:plen]) == psha and b"\r" not in rule,
     f"rule {len(rule)} B, prefix {plen} B sha matches pin: {sha(rule[:plen]) == psha}")
live("check66_never_counts", all(f'("{g}", {n})' in ck for g, n in (
    ("src/hayes_verify/aa4_*.py", 8), ("src/hayes_verify/demo1a_*.py", 19), ("src/hayes_verify/demo1b_*.py", 9),
    ("src/hayes_verify/demo2_*.py", 2), ("src/hayes_verify/demo3_*.py", 5), ("docs/demo1a/*", 24),
    ("docs/demo1b/*", 12), ("schemas/demo1a_*", 6), ("schemas/demo1b_*", 2))),
    "NEVER_GLOBS pins 8/19/9/2/5/24/12/6/2 present")
live("check66_argv_no_head", 'GIT_ARGV = ["git", "ls-tree", "-r", "--name-only", "-z", BASE]' in ck
     and f'BASE = "{V66BASE}"' in ck, "single pinned ls-tree argv at V66BASE")

# 3b classifiers
c, st65 = runpy(str(CLASS65), "--self-test")
c2, st641 = runpy(str(CLASS641), "--self-test")
m65 = re.search(r"SELF-TEST (\d+)/(\d+)", st65)
m641 = re.search(r"SELF-TEST (\d+)/(\d+)", st641)
live("class65_selftest", c == 0 and m65 and m65.group(1) == m65.group(2) and "COVERAGE OK" in st65
     and "REAL-PINS OK" in st65, f"exit {c}; {m65.group(0) if m65 else None}; COVERAGE/REAL-PINS present")
live("class_selftest_totals_equal", c2 == 0 and m641 and m65 and m641.group(0) == m65.group(0),
     f"CLASS641 {m641.group(0) if m641 else None} vs CLASS65 {m65.group(0) if m65 else None}")
a, b = rd(CLASS641).split("\n"), rd(CLASS65).split("\n")
d = [x for x in difflib.unified_diff(a, b, lineterm="", n=0) if x[:1] in "+-" and x[:3] not in ("+++", "---")]
pin_lines = [x for x in a if x.startswith(("BASELINE_SHA256 = ", "CARRIED_SHA256 = "))]
live("class_copy_diff", len(d) <= 14 and pin_lines and all(x in b for x in pin_lines),
     f"DIFF_LINES {len(d)} (<= 14); BASELINE/CARRIED pin lines identical: {all(x in b for x in pin_lines)}")
c65 = rd(CLASS65)
cmd = [str(CLASS65), "--baseline", str(PH641 / "64.1-WREG-BASELINE-F.txt"), "--expected",
       str(PH / "65-WREG-EXPECTED.txt"), "--shards", *[str(SCRATCH / f"65-03-shard-{n}.txt") for n in range(1, 7)]]
for n in range(1, 7):
    cmd += ["--shard-kp", f"{n}={SCRATCH / f'65-03-kp-{n}.txt'}"]
cmd += ["--collected", "57,1534,1627,1498,1305,3374"]
c, cls = runpy(*cmd)
last = cls.strip().split("\n")[-1]
result = rd(PH / "65-WREG-RESULT.md")
live("reclassify_findings_match", last == "FINDINGS 0" and "\nFINDINGS 0\n" in result,
     f"re-classification exit {c}, last line '{last}'; 65-WREG-RESULT.md records FINDINGS 0")

# 3c 65-03 Task 3 verify recomputed (SETS_EQUAL / NONODE / BAD_HEADINGS)
q = PH / "65-WREG-RULINGS.md"
r = rd(q) if q.exists() else ""
fl = [x for x in result.split("\n") if x.startswith("FINDING ")]
fn = {n for x in fl for n in re.findall(r"tests/\S+?\.py::\S+", x)}
nn = len([x for x in fl if not re.search(r"tests/\S+?\.py::", x)])
rn = set(re.findall(r"^\*\*Ruling for (\S+?):\*\* ", r, re.M))
bad = [x for x in r.split("\n") if x.startswith("## ") and not re.match(r"^## Q[0-9]{2} -- ", x)]
live("sets_equal", fn == rn and nn == 0, f"FINDING_NODES {len(fn)} RULED_NODES {len(rn)} NONODE {nn}")
live("bad_headings", not bad and not q.exists(), f"BAD_HEADINGS {len(bad)}; rulings file exists: {q.exists()}")
live("no_rulings_commit", git("log", "--format=%H", "--", str(q.relative_to(ROOT)))[1].strip() == "",
     "no commit ever touched 65-WREG-RULINGS.md")
live("checkpoint_no_question_recorded", "no question was put to the developer" in SUMMARY["03"]
     and "No approval and no ruling is recorded" in SUMMARY["03"], "65-03-SUMMARY FINDINGS 0 statement")

# 3d git order / frozen head / one-path commits
H = {k: full(v) for k, v in {"P0": "deabeb3f2f", "C66-1": "e9b763ae88", "RENAME": "e3a31e3737",
                             "EV65-E": "389f0992e1", "EV65-K": "29920e2f7f", "F65": "8b725e0cc1",
                             "EV65-B": "eeb7e6e813", "C65-T1": "375367d930", "C65-S1": "0192df5e88",
                             "EV65-N": "6ced16d637", "C65-M": "edc3132a4c", "R65-E1": "3a830ed0b0",
                             "S04": "1a20e4d540", "C65-T2": "77ef5316e9", "C65-S2": "fa08296818",
                             "PB04": "5d681a0817"}.items()}
revs = git("rev-list", "--reverse", "HEAD")[1].split()
pos = {k: (revs.index(v) if v in revs else -1) for k, v in H.items()}
live("anc_all", all(p >= 0 for p in pos.values()), "every phase commit is an ancestor of HEAD (ANC 1)")
order = ["P0", "C66-1", "RENAME", "EV65-E", "EV65-K", "F65", "EV65-B", "C65-T1", "C65-S1", "EV65-N", "C65-M",
         "R65-E1", "S04", "C65-T2", "C65-S2"]
live("order_ok", [pos[k] for k in order] == sorted(pos[k] for k in order),
     "rev-list order " + " < ".join(order))
win = rd(SCRATCH / "65-03-windows.txt")
f65_rec = [x for x in win.split("\n") if x.startswith("F65 ")][0].split()[1]
live("frozen_head_ok", f65_rec == H["F65"] and full(H["EV65-B"] + "^") == H["F65"],
     f"windows F65 {f65_rec[:10]} = F65; EV65-B parent = F65 (nothing committed during the run)")


def names(h: str) -> list[str]:
    return [x for x in git("show", "--name-status", "--format=", h)[1].split("\n") if x.strip()]


for key in ("EV65-E", "EV65-K"):
    ns = names(H[key])
    live(f"one_path_{key}", len(ns) == 1 and ns[0].startswith("A\t"), f"{key} name-status {ns}")
ev = names(H["EV65-B"])
live("one_set_EV65-B", len(ev) == 3 and all(x.startswith("A\t.planning/") for x in ev), f"EV65-B {len(ev)} A paths")
npd = git("diff", "--name-only", V66BASE, H["EV65-B"], "--", ".", ":!.planning")[1].split()
live("baseline_before_source", npd == [], f"non-planning diff V66BASE..EV65-B: {npd}")
first_np = git("log", "--reverse", "--format=%H", f"{V66BASE}..HEAD", "--", ".", ":!.planning")[1].split()
live("first_source_commit_is_C65-T1", first_np[:1] == [H["C65-T1"]] and pos["EV65-B"] < pos["C65-T1"],
     f"first non-planning commit since V66BASE = {first_np[0][:10] if first_np else None} (C65-T1), after EV65-B")
npall = sorted(set(git("diff", "--name-only", V66BASE, "HEAD", "--", ".", ":!.planning")[1].split()))
live("seam_exact", set(npall) == SEAM, f"non-planning paths V66BASE..HEAD = {npall}")
bad_commits = []
for h in git("rev-list", f"{H['P0']}..HEAD")[1].split():
    for x in names(h):
        p = x.split("\t")[-1]
        if not p.startswith(".planning/") and p not in SEAM:
            bad_commits.append((h[:10], x))
live("commit_name_status", not bad_commits, f"every commit P0..HEAD touches only .planning/ or the seam: {bad_commits}")
for key in ("C66-1", "RENAME"):
    ns = names(H[key])
    live(f"planning_only_{key}", all(x.split("\t")[-1].startswith(".planning/") for x in ns), f"{key} {ns}")
dep = git("diff", "--name-only", V66BASE, "HEAD", "--", "pyproject.toml", "uv.lock", "poetry.lock",
          "requirements*.txt", "setup.cfg", "setup.py")[1].split()
live("no_package_change", dep == [], f"dependency manifests changed V66BASE..HEAD: {dep}")
live("terminal_same", subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", H["PB04"], "HEAD", "--",
                                      "src/hayes_verify/run_service_terminal.py"]).returncode == 0,
     "run_service_terminal.py unchanged PLAN_BASE(65-04)..HEAD")
live("sources_test_same", subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", V66BASE, "HEAD", "--",
                                          "tests/test_run_service_entry_sources.py"]).returncode == 0,
     "tests/test_run_service_entry_sources.py unchanged V66BASE..HEAD")
nsm = git("diff", "--numstat", H["PB04"], H["C65-M"], "--", "tests/test_run_service_crash_matrix.py")[1].split()
cm_after = subprocess.run(["git", "-C", str(ROOT), "diff", "--quiet", H["C65-M"], "HEAD", "--",
                           "tests/test_run_service_crash_matrix.py"]).returncode == 0
live("crash_matrix_numstat", nsm[:2] == ["27", "4"] and cm_after,
     f"numstat {nsm[:2]} (27 4); unchanged C65-M..HEAD: {cm_after}")
cmd_m = git("show", H["C65-M"], "--", "tests/test_run_service_crash_matrix.py")[1]
live("crash_matrix_rows_bound", "frozenset({46, 47})" in cmd_m and cmd_m.count(
    'row[0] in R65_01_BOUND_FINISH_ROWS') == 2 and "finish_blocked" in cmd_m,
     "C65-M keys rows 46/47 by row[0] at 2 driver sites + finish_blocked (rows 101/102)")

# 3e embedded scripts: SUMMARY block sha == recorded sha == on-disk scratch sha
EMBED: dict[str, tuple[bool, str]] = {}
for name in ("65-01-verbatim.py", "65-01-append.py", "65-02-expected.py", "65-02-copy.py", "65-03-rerun-check.py",
             "65-03-records.py", "65-04-astdiff.py", "65-04-compare.py", "65-05-astdiff.py"):
    hits = []
    for k, s in SUMMARY.items():
        for mm in re.finditer(re.escape(name) + r"[^\n]{0,80}?sha256 `?([0-9a-f]{64})", s):
            i = s.find("```python\n", mm.end())
            j = s.find("\n```", i + 10)
            block = s[i + 10:j] + "\n" if 0 <= i - mm.end() < 400 else None
            hits.append((k, mm.group(1), block))
    disk = SCRATCH / name
    dsha = sha(disk.read_bytes()) if disk.exists() else None
    oks = [(k, rec, block is not None and sha(block.encode("utf-8")) == rec == dsha) for k, rec, block in hits]
    ok = bool(oks) and all(x[2] for x in oks)
    EMBED[name] = (ok, f"{len(hits)} embedding(s) in SUMMARY {[x[0] for x in oks]}; block sha == recorded == "
                       f"disk: {[x[2] for x in oks]}; disk {dsha[:12] if dsha else 'ABSENT'}")
    live(f"embed_{name}", *EMBED[name])

# 3f re-run the read-only scratch checks
c, o = runpy(str(SCRATCH / "65-01-verbatim.py"))
live("verbatim_rerun", c == 0 and o.strip().endswith("VERBATIM_OK"), f"exit {c}; last '{o.strip().splitlines()[-1]}'")
c, o = runpy(str(SCRATCH / "65-03-rerun-check.py"), "--self-test")
live("rerun_selftest", c == 0 and "RERUN SELF-TEST 3/3" in o, o.strip())
c, o = runpy(str(SCRATCH / "65-03-rerun-check.py"), str(SCRATCH))
live("rerun_ok", c == 0 and o.strip().endswith("RERUN_OK") and "KP_UNREAD" not in o, f"exit {c}; last "
     f"'{o.strip().splitlines()[-1]}'")
kp_sha_rec = "44a099662d56057dd93bf41516a71645fc7efef5c7575f815db4905c2e9af0f5"
live("kp_script_sha_recorded", kp_sha_rec in SUMMARY["03"], "KP strict-read script sha256 recorded in 65-03-SUMMARY")
cc = rd(SCRATCH / "65-03-collect-check.txt")
exp65 = rd(PH / "65-WREG-EXPECTED.txt")
live("collect_check", cc.strip().endswith("PROBLEMS 0") and "[57, 1534, 1627, 1498, 1305, 3374]" in cc
     and "# COLLECTED 57,1534,1627,1498,1305,3374" in exp65, "collect-check PROBLEMS 0 equal to EXP65 # COLLECTED")
eo = rd(SCRATCH / "65-02-expected-out.txt")
live("expected_out", eo.strip().endswith("EXPECTED_OK") and eo.count("\nADDED ") + eo.startswith("ADDED ") == 8
     and "REMOVED " not in eo and rd(SCRATCH / "65-02-collect-exit.txt").strip() in ("0", "PYTEST_EXIT=0"),
     f"65-02-expected-out: EXPECTED_OK, ADDED {eo.count('ADDED ')}, REMOVED {eo.count('REMOVED ')}")
live("exp65_sha", sha(exp65.encode("utf-8")) == re.search(r'^EXPECTED_SHA256 = "([0-9a-f]{64})"', c65, re.M).group(1),
     "EXP65 (CR-stripped) hashes to CLASS65's EXPECTED_SHA256")
srcb = SCRATCH / "65-03-srctests-before.txt"
live("srctests_recorded", "SRCTESTS_SAME" in SUMMARY["03"] and srcb.exists(), "SRCTESTS_SAME recorded; before-list in scratch")
inrepo = [p for p in (ROOT / ".planning").rglob("65-0*-*") if p.suffix in (".py", ".ps1", ".xml", ".lst")
          or re.search(r"65-0\d-(shard|kp|cmp|t1|t2|red|green)", p.name)]
live("no_scratch_in_repo", not inrepo, f"scratch-named files inside .planning: {inrepo}")

# 3g astdiff re-run between the exact commits (exec'd copies; reads git only)


def by_name(script: str, src: str) -> dict:
    ns: dict = {"__name__": "astdiff"}
    exec(compile((SCRATCH / script).read_bytes().decode("utf-8"), script, "exec"), ns)
    return ns["_by_name"](src)


def changed_between(script: str, a_: str, b_: str) -> list[str]:
    rel = "src/hayes_verify/run_service_entry.py"
    old = by_name(script, git("show", f"{a_}:{rel}")[1])
    new = by_name(script, git("show", f"{b_}:{rel}")[1])
    return sorted(n for n in set(old) | set(new) if old.get(n) != new.get(n))


ch4 = changed_between("65-04-astdiff.py", H["PB04"], H["C65-S1"])
live("astdiff_65_04", ch4 == ["_existing_run"], f"CHANGED_TOP_LEVEL PB04..C65-S1 {ch4}")
ch5 = changed_between("65-05-astdiff.py", H["S04"], H["C65-S2"])
live("astdiff_65_05", ch5 == ["_applicability_bound"], f"CHANGED_TOP_LEVEL S04..C65-S2 {ch5}")
chh = changed_between("65-05-astdiff.py", H["C65-S2"], "HEAD")
live("entry_unchanged_since_S2", chh == [], f"CHANGED_TOP_LEVEL C65-S2..HEAD {chh}")

# 3h compare re-run (EV65_N rebound into SCRATCH so nothing is written in the repository)


def compare(argv: list[str]) -> tuple[int, str]:
    import contextlib
    import io
    ns: dict = {"__name__": "cmp"}
    exec(compile((SCRATCH / "65-04-compare.py").read_bytes().decode("utf-8"), "65-04-compare.py", "exec"), ns)
    ns["EV65_N"] = SCRATCH / "65-sec-EV65-N.txt"
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = ns["main"](argv)
    return rc, buf.getvalue()


rc1, o1 = compare(["--expect35", str(SCRATCH / "65-04-t1-out.txt")])
same_n = (SCRATCH / "65-sec-EV65-N.txt").exists() and (SCRATCH / "65-sec-EV65-N.txt").read_bytes() == (
    PH / "65-CRASH-MATRIX-35.txt").read_bytes()
live("cmp1_nodes_equal", rc1 == 0 and o1.strip().endswith("NODES_EQUAL") and same_n,
     f"t1 --expect35 rc {rc1} '{o1.strip().splitlines()[-1]}'; regenerated EV65-N == committed: {same_n}")
NEW3 = ["test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms",
        "test_the_finish_seal_applicability_stop_is_load_bearing", "test_the_finish_seal_stop_precedes_both_arms"]
NEW7 = NEW3 + ["test_a_dict_subclass_with_an_overridden_get_is_refused_through_run",
               "test_the_exact_type_check_is_load_bearing", "test_applicability_bound_uses_no_isinstance_on_its_inputs",
               "test_the_verify_binding_clause_sits_only_in_verified_rebuild"]
CMPS = {}
for key, out, new in (("t2", "65-04-t2-out.txt", NEW3), ("t65", "65-05-t-out.txt", NEW7)):
    rc, o = compare(["--new", *new, str(SCRATCH / out)])
    chg = [x for x in o.split("\n") if x.startswith("CHANGED ")]
    gone = [x for x in o.split("\n") if x.startswith("GONE ")]
    cm_nodes = re.search(r"BASE_NODES (\d+)", o)
    CMPS[key] = {"rc": rc, "last": o.strip().splitlines()[-1], "changed": chg, "gone": gone,
                 "only_r65e1": chg == [f"CHANGED {R65E1_NODE} PASSED -> FAILED"] and not gone}
    live(f"cmp_{key}", rc == 0 and CMPS[key]["last"] == "COMPARE_OK",
         f"rc {rc} '{CMPS[key]['last']}'; CHANGED {len(chg)} GONE {len(gone)}; sole CHANGED is R65-E1 node: "
         f"{CMPS[key]['only_r65e1']}")
# crash-matrix restriction of the t2 compare (T-65-34: "all 696 crash-matrix nodes, no CHANGED")
ns_c: dict = {"__name__": "class65"}
exec(compile(c65, "65-WREG-CLASSIFY.py.txt", "exec"), ns_c)
base65 = ns_c["parse_baseline"](rd(PH / "65-WREG-BASELINE.txt"))["nodes"]
t2 = ns_c["parse_output"](rd(SCRATCH / "65-04-t2-out.txt"))["nodes"]
cmb = {n: o for n, o in base65.items() if n.startswith("tests/test_run_service_crash_matrix.py::")}
cm_changed = [n for n in cmb if t2.get(n) != cmb[n]]
live("cm696_no_changed", len(cmb) == 696 and not cm_changed,
     f"crash-matrix nodes in BASE65 {len(cmb)}; CHANGED/GONE in t2 {len(cm_changed)}")
regen_text = "420671 B sha256 3b472071a99952a5 is not 419580 B sha256 78cc8cd01e1a7c9b"
live("r65e1_node_red_same_cause", PYTEST["regen"]["exit"] == "1" and regen_text in PYTEST["regen"]["out"],
     "R65-E1 node is red at HEAD with the crash-matrix byte-pin text (ruled, routed to 65.1)")
# T-65-36 timing: t1 started after the C65-S1 commit
ct = int(git("show", "-s", "--format=%ct", H["C65-S1"])[1].strip())
t1p = SCRATCH / "65-04-t1-out.txt"
secs = float(re.search(r" in ([0-9.]+)s", ns_c["parse_output"](rd(t1p))["summary"]).group(1))
live("t1_after_S1", os.path.getmtime(t1p) - secs > ct, f"t1 start ~{int(os.path.getmtime(t1p) - secs)} > C65-S1 "
     f"commit {ct}")
swept = "tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob"
t1n = ns_c["parse_output"](rd(t1p))["nodes"]
live("swept_in_targeted", t1n.get(swept) == "PASSED" and t2.get(swept) == "PASSED",
     f"swept node t1 {t1n.get(swept)} t2 {t2.get(swept)}")

# 3i snapshots cmp (before/after per plan, plus 65-05 final)
for k in EXPECTED_ROWS:
    res = []
    for kind in ("porc", "count", "diff"):
        bf, af = SCRATCH / f"65-{k}-{kind}-before.txt", SCRATCH / f"65-{k}-{kind}-after.txt"
        res.append(bf.exists() and af.exists() and bf.read_bytes() == af.read_bytes())
    live(f"snap_{k}", all(res), f"porc/count/diff before == after: {res}")
porc_now = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "-uall"], capture_output=True).stdout
final = (SCRATCH / "65-05-porc-final.txt").read_bytes()
extra = sorted(set(porc_now.split(b"\n")) - set(final.split(b"\n")))
lost = sorted(set(final.split(b"\n")) - set(porc_now.split(b"\n")))
nl_now = porc_now.count(b"\n")
live("INFO_porc_now_vs_65-05_final", porc_now == final,
     f"informational, in no SPEC: lines now {nl_now}, added {extra}, gone {lost}")

# 3j test-file structure: created by the plan's own commit, disarm only via MonkeyPatch, no module-wide patch
pin_src = (ROOT / "tests/test_run_service_applicability_pin.py").read_bytes().decode("utf-8")
tree = ast.parse(pin_src)
FUN = {n.name: ast.get_source_segment(pin_src, n) for n in tree.body if isinstance(n, ast.FunctionDef)}
t1diff = git("show", H["C65-T1"], "--", "tests/test_run_service_applicability_pin.py")[1]
t2diff = git("show", H["C65-T2"], "--", "tests/test_run_service_applicability_pin.py")[1]


def created_in(commit_diff: str, name: str) -> bool:
    return re.search(rf"^\+def {name}\(", commit_diff, re.M) is not None


leg = FUN.get("test_the_verify_applicability_binding_check_is_load_bearing", "")
live("module_wide_patch_0", leg and not re.search(r'setattr\(\s*entry,\s*"_applicability_bound"', leg)
     and re.search(r'setattr\(\s*entry,\s*"_verified_rebuild"', leg) is not None,
     "LEGTEST patches only _verified_rebuild (MODULE_WIDE_PATCH 0)")
for fname in ("test_the_finish_seal_applicability_stop_is_load_bearing", "test_the_exact_type_check_is_load_bearing",
              "test_the_verify_applicability_binding_check_is_load_bearing"):
    body = FUN.get(fname, "")
    live(f"monkeypatch_only_{fname}", "pytest.MonkeyPatch()" in body and "write_bytes" not in body
         and "write_text" not in body, "disarm through pytest.MonkeyPatch(), no on-disk write")


# ---------------------------------------------------------------- 4. per-row SPEC
def T(name, run="pin", created=None):
    return ("test", name, run, created)


def S(name):
    return ("script", name)


def R(sid):
    return ("subrule", sid)


def L(key):
    return ("live", key)


def C(case):
    return ("case", case)


def K(token, plan):
    return ("token", token, plan)


SPEC = {
    "T-65-01": [R("D.never"), C("never CLAUDE.md"), C("strict D.never"), L("check66_never_cases"),
                L("check66_default"), L("check66_selftest")],
    "T-65-02": [R("D.seam"), R("D.new"), C("out-of-seam D.seam"), C("out-of-seam D.new"),
                C("crash matrix in a Phase 66 plan -> D.seam"), C("existing .planning/STATE.md -> D.seam"),
                L("check66_selftest")],
    "T-65-03": [R("D.census"), C("non-vacuity on the real base"), C("shape zero plans -> D.census"),
                L("check66_never_counts"), L("check66_default")],
    "T-65-04": [C("base-relativity"), L("check66_argv_no_head")],
    "T-65-05": [R("R.prefix"), C("strict R.prefix"), C("rule changed prefix byte -> R.prefix"),
                C("rule appended Phase 66 seam -> no problem"), L("rule_prefix_pin")],
    "T-65-06": [K("RUFF_EXIT=0", "01"), K("LONG 0", "01"), ("pytest", "lint", 8)],
    "T-65-07": [S("65-01-verbatim.py"), L("verbatim_rerun")],
    "T-65-08": [L("snap_01"), L("planning_only_C66-1"), L("planning_only_RENAME")],
    "T-65-10": [L("one_path_EV65-E"), L("anc_all"), L("order_ok"), L("frozen_head_ok"), R("CLASS.expected_pin"),
                L("class65_selftest"), L("exp65_sha")],
    "T-65-11": [L("class_copy_diff"), L("class_selftest_totals_equal")],
    "T-65-12": [R("CLASS.prior_green"), R("CLASS.baselined"), R("CLASS.no_baseline_red"), L("class65_selftest")],
    "T-65-13": [S("65-02-expected.py"), L("expected_out")],
    "T-65-14": [L("snap_02"), L("one_path_EV65-E"), L("one_path_EV65-K")],
    "T-65-20": [L("frozen_head_ok"), L("anc_all"), L("order_ok"), R("CLASS.expected_pin"), R("CLASS.baseline_pin"),
                L("class65_selftest")],
    "T-65-21": [L("kp_script_sha_recorded"), S("65-03-rerun-check.py"), L("rerun_selftest"), L("rerun_ok"),
                R("CLASS.kp_unread"), R("CLASS.cut"), R("CLASS.rerun_unclean"), R("CLASS.rerun_unjustified")],
    "T-65-22": [L("collect_check"), R("CLASS.collected"), R("CLASS.summary_count")],
    "T-65-23": [R("CLASS.prior_green"), R("CLASS.baselined"), R("CLASS.no_baseline_red"),
                L("reclassify_findings_match"), L("sets_equal")],
    "T-65-24": [L("checkpoint_no_question_recorded"), L("no_rulings_commit"), L("bad_headings"), L("sets_equal")],
    "T-65-25": [L("baseline_before_source"), L("first_source_commit_is_C65-T1")],
    "T-65-26": [L("srctests_recorded"), L("snap_03"), L("no_scratch_in_repo")],
    "T-65-30": [T("test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms", created="T1")],
    "T-65-31": [T("test_the_finish_seal_applicability_stop_is_load_bearing", created="T1"),
                T("test_the_finish_seal_stop_precedes_both_arms", created="T1")],
    "T-65-32": [S("65-04-astdiff.py"), L("astdiff_65_04"), L("terminal_same")],
    "T-65-33": [S("65-04-compare.py"), L("cmp1_nodes_equal"), L("cmp_t2")],
    "T-65-34": [L("crash_matrix_numstat"), L("crash_matrix_rows_bound"), L("cm696_no_changed"), L("cmp_t2"),
                ("pytest", "cm35", 35)],
    "T-65-35": [L("baseline_before_source"), L("first_source_commit_is_C65-T1")],
    "T-65-36": [L("t1_after_S1"), T("test_every_swept_src_file_matches_its_head_blob", run="swept"),
                L("swept_in_targeted"), L("cmp1_nodes_equal")],
    "T-65-37": [L("monkeypatch_only_test_the_finish_seal_applicability_stop_is_load_bearing"), L("snap_04"), L("seam_exact"),
                L("commit_name_status")],
    "T-65-40": [T("test_a_dict_subclass_with_an_overridden_get_is_refused_through_run", created="T2")],
    "T-65-41": [T("test_the_exact_type_check_is_load_bearing", created="T2"),
                T("test_applicability_bound_uses_no_isinstance_on_its_inputs", created="T2")],
    "T-65-42": [T("test_the_verify_applicability_binding_check_is_load_bearing"),
                T("test_the_verify_binding_clause_sits_only_in_verified_rebuild", created="T2"),
                L("module_wide_patch_0")],
    "T-65-43": [S("65-04-astdiff.py"), S("65-05-astdiff.py"), L("astdiff_65_05"), L("entry_unchanged_since_S2"),
                T("test_the_applicability_check_agrees_with_the_launcher_original", run="agree"),
                L("sources_test_same"), L("cmp_t65")],
    "T-65-44": [L("cmp_t65")],
    "T-65-46": [L("monkeypatch_only_test_the_exact_type_check_is_load_bearing"),
                L("monkeypatch_only_test_the_verify_applicability_binding_check_is_load_bearing"), L("snap_05"), L("seam_exact")],
}
# substitutes that the cell need not name (the executor's byte copy, D-labelled in 65-05-SUMMARY)
SUBSTITUTE = {("T-65-43", "65-05-astdiff.py")}
# a failing compare is CLOSED-BY-RULING only if its sole CHANGED node is the R65-E1 node (65-RULINGS-EXECUTE.md)
RULED = {("T-65-33", "cmp_t2"): "t2", ("T-65-34", "cmp_t2"): "t2", ("T-65-43", "cmp_t65"): "t65",
         ("T-65-44", "cmp_t65"): "t65"}

SUB_SRC = {"D": ck, "R": ck, "CLASS": c65}


def evaluate(row: dict, item: tuple) -> tuple[str, str]:
    kind = item[0]
    if kind == "test":
        _, name, run, created = item
        files = TEST_DEFS.get(name, [])
        passed = any(node_passed(run, f"{f}::{name}") for f in files)
        ok = bool(files) and passed
        det = f"def in {files}; PASSED in 65-sec-pytest-{run}: {passed}"
        if created:
            diff = t1diff if created == "T1" else t2diff
            cin = created_in(diff, name)
            # the plan's tasks name the test by the cell's label (FINTEST, SUBTEST, ...); the label must
            # occur in a task outside the threat block, and the plan's own commit must add the def
            lab = re.search(r"([A-Z]{5,})\s+`" + re.escape(name) + "`", row["mit"])
            in_task = bool(lab) and re.search(r"<task\b[^>]*>.*?\b" + lab.group(1) + r"\b.*?</task>",
                                              PLAN_NOTHREAT[row["plan"]], re.S) is not None
            ok = ok and cin and in_task
            det += f"; added by {'C65-T1' if created == 'T1' else 'C65-T2'}: {cin}; label " \
                   f"{lab.group(1) if lab else None} named in a <task> outside the threat block: {in_task}"
        return ("OK" if ok else "FAIL"), det
    if kind == "script":
        return ("OK" if EMBED[item[1]][0] else "FAIL"), EMBED[item[1]][1]
    if kind == "subrule":
        sid = item[1]
        src = SUB_SRC[sid.split(".")[0]]
        n = src.count(f'"{sid}"')
        return ("OK" if n >= 2 else "FAIL"), f'"{sid}" occurs {n}x in its check (definition + use)'
    if kind == "case":
        return ("OK" if case_ok(item[1]) else "FAIL"), f"CASE {item[1]} ok in the live self-test: {case_ok(item[1])}"
    if kind == "live":
        if item[1] not in LIVE:
            return "FAIL", f"no live key {item[1]}"
        ok, det = LIVE[item[1]]
        if not ok and (row["id"], item[1]) in RULED and CMPS[RULED[(row["id"], item[1])]]["only_r65e1"]:
            return "RULED", det + " -> sole divergence ruled R65-E1 (65-RULINGS-EXECUTE.md, 3a830ed0b0)"
        return ("OK" if ok else "FAIL"), det
    if kind == "token":
        found = item[1] in SUMMARY[item[2]]
        return ("OK" if found else "FAIL"), f"recorded token '{item[1]}' in 65-{item[2]}-SUMMARY: {found}"
    if kind == "pytest":
        p = PYTEST[item[1]]
        ok = p["exit"] == "0" and p["summary"] is not None and p["summary"].startswith(f"{item[2]} passed")
        return ("OK" if ok else "FAIL"), f"65-sec-pytest-{item[1]} exit {p['exit']} '{p['summary']}'"
    raise AssertionError(item)


TEST_RE = re.compile(r"(?<![/\w])(test_[a-z0-9_]+)(?![\w.])")
SCRIPT_RE = re.compile(r"(65-0\d-[a-z0-9-]+\.py)(?!\.txt)")
SUB_RE = re.compile(r"`((?:D|R|CLASS)\.[a-z_]+)`")
VERDICT = {}
for row in ROWS:
    rid, mit = row["id"], row["mit"]
    print(f"\nROW {rid} plan 65-{row['plan']} {row['cat']} disposition={row['disp']}")
    if row["disp"] == "accept":
        ok = len(re.sub(r"^none:?\s*", "", mit)) > 20  # a rationale beyond a bare "none"
        VERDICT[(row["plan"], rid)] = "ACCEPTED" if ok else "OPEN"
        print(f"  ACCEPT rationale present: {ok} :: {mit}")
        if rid == "T-65-SC":
            print(f"  live no_package_change {LIVE['no_package_change']}")
        continue
    assert row["disp"] == "mitigate", row
    spec = SPEC[rid]
    named = {("test", x) for x in TEST_RE.findall(mit)} | {("script", x) for x in SCRIPT_RE.findall(mit)} | \
            {("subrule", x) for x in SUB_RE.findall(mit)}
    spec_named = {(i[0], i[1]) for i in spec if i[0] in ("test", "script", "subrule")}
    missing = named - spec_named
    invented = {x for x in spec_named - named if (rid, x[1]) not in SUBSTITUTE}
    assert not missing, (rid, "named in the cell but not checked", missing)
    assert not invented, (rid, "checked but not named in the cell", invented)
    states = []
    for item in spec:
        st, det = evaluate(row, item)
        states.append(st)
        print(f"  [{st}] {item[0]} {item[1]} :: {det}")
    if all(s == "OK" for s in states):
        v = "CLOSED"
    elif all(s in ("OK", "RULED") for s in states):
        v = "CLOSED-BY-RULING"
    else:
        v = "OPEN"
    VERDICT[(row["plan"], rid)] = v
    print(f"  VERDICT {v}")

print("\nSUMMARY")
for k in sorted(EXPECTED_ROWS):
    vs = [v for (p, _), v in VERDICT.items() if p == k]
    print(f"PLAN 65-{k} rows {len(vs)} " + " ".join(f"{x}={vs.count(x)}" for x in
                                                   ("CLOSED", "CLOSED-BY-RULING", "ACCEPTED", "OPEN")))
allv = list(VERDICT.values())
print(f"TOTAL rows {len(allv)} CLOSED {allv.count('CLOSED')} CLOSED-BY-RULING {allv.count('CLOSED-BY-RULING')} "
      f"ACCEPTED {allv.count('ACCEPTED')} OPEN {allv.count('OPEN')}")
print(f"threats_open: {allv.count('OPEN')}")
for (p, rid), v in VERDICT.items():
    if v == "OPEN":
        print(f"OPEN 65-{p} {rid}")
````

## Appendix B -- pytest runner

`65-sec-runpytest.py`, sha256 `fb3a80123d2c46c9c700ef73fb61098ac0c00ebec3f2855a520e35adb0b7fc84`.

````python
"""65-SECURITY: run the load-bearing named tests one at a time (never concurrently), unpiped,
each output and exit code to its own scratch file. Read-only on the repository.
Usage (cwd = repository root): ./.venv/Scripts/python.exe -B <this file>
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent
PY = "./.venv/Scripts/python.exe"
BASE = [PY, "-m", "pytest", "-q", "-rA", "-p", "tests.aa4_suite_netblock"]
EV65N = Path(".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-CRASH-MATRIX-35.txt")

nodes35 = []
for line in EV65N.read_bytes().decode("utf-8").split("\n"):
    if line.startswith("CHANGED "):
        nodes35.append(line.split()[1])
assert len(nodes35) == 35, len(nodes35)

RUNS = [
    ("pin", ["tests/test_run_service_applicability_pin.py"]),
    ("lint", ["tests/test_lint_line_length_regression.py"]),
    ("agree", ["tests/test_run_service_entry_sources.py::test_the_applicability_check_agrees_with_the_launcher_original"]),
    ("swept", ["tests/test_run_service_crash_matrix.py::test_every_swept_src_file_matches_its_head_blob"]),
    ("cm35", nodes35),
    ("regen", ["tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration"]),
]

for name, targets in RUNS:
    print("RUN", name, flush=True)
    done = subprocess.run(BASE + targets, capture_output=True)
    (SCRATCH / f"65-sec-pytest-{name}.txt").write_bytes(done.stdout + b"\n--- stderr ---\n" + done.stderr)
    (SCRATCH / f"65-sec-pytest-{name}-exit.txt").write_text(str(done.returncode) + "\n")
    print("DONE", name, done.returncode, flush=True)
print("ALL_DONE")
````

## Appendix C -- audit output of record

`65-sec-audit-out.txt` as captured (CRLF) has sha256 `d526de4941da4a0e658590166a224dd50ea2531f743b66572045af995d0e66b1`; the block below is its CRLF -> LF form,
sha256 `c5cb8fdbc354840f81f8e736e3f55b7ce1e4ec9979bf3899185912b60854cd22`.

````text
PLAN 65-01 opens=1 last_block_at=37734 rows=8
PLAN 65-02 opens=1 last_block_at=17585 rows=5
PLAN 65-03 opens=1 last_block_at=24438 rows=7
PLAN 65-04 opens=1 last_block_at=28413 rows=9
PLAN 65-05 opens=1 last_block_at=20250 rows=8
TOTAL_ROWS 37
PYTEST pin exit=0 summary=24 passed in 5.15s
PYTEST lint exit=0 summary=8 passed in 2.64s
PYTEST agree exit=0 summary=1 passed in 0.22s
PYTEST swept exit=0 summary=1 passed in 0.41s
PYTEST cm35 exit=0 summary=35 passed in 35.30s
PYTEST regen exit=1 summary=1 failed in 16.36s
LIVE check66_default OK exit 0; tail ['PLANS 5', 'PROBLEMS 0']
LIVE check66_selftest OK exit 0; SELF-TEST 56/56; FAIL lines 0
LIVE check66_never_cases OK 16 'never' cases ok (9 globs + 7 exact paths)
LIVE rule_prefix_pin OK rule 11996 B, prefix 11308 B sha matches pin: True
LIVE check66_never_counts OK NEVER_GLOBS pins 8/19/9/2/5/24/12/6/2 present
LIVE check66_argv_no_head OK single pinned ls-tree argv at V66BASE
LIVE class65_selftest OK exit 0; SELF-TEST 31/31; COVERAGE/REAL-PINS present
LIVE class_selftest_totals_equal OK CLASS641 SELF-TEST 31/31 vs CLASS65 SELF-TEST 31/31
LIVE class_copy_diff OK DIFF_LINES 12 (<= 14); BASELINE/CARRIED pin lines identical: True
LIVE reclassify_findings_match OK re-classification exit 0, last line 'FINDINGS 0'; 65-WREG-RESULT.md records FINDINGS 0
LIVE sets_equal OK FINDING_NODES 0 RULED_NODES 0 NONODE 0
LIVE bad_headings OK BAD_HEADINGS 0; rulings file exists: False
LIVE no_rulings_commit OK no commit ever touched 65-WREG-RULINGS.md
LIVE checkpoint_no_question_recorded OK 65-03-SUMMARY FINDINGS 0 statement
LIVE anc_all OK every phase commit is an ancestor of HEAD (ANC 1)
LIVE order_ok OK rev-list order P0 < C66-1 < RENAME < EV65-E < EV65-K < F65 < EV65-B < C65-T1 < C65-S1 < EV65-N < C65-M < R65-E1 < S04 < C65-T2 < C65-S2
LIVE frozen_head_ok OK windows F65 8b725e0cc1 = F65; EV65-B parent = F65 (nothing committed during the run)
LIVE one_path_EV65-E OK EV65-E name-status ['A\t.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-EXPECTED.txt']
LIVE one_path_EV65-K OK EV65-K name-status ['A\t.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-CLASSIFY.py.txt']
LIVE one_set_EV65-B OK EV65-B 3 A paths
LIVE baseline_before_source OK non-planning diff V66BASE..EV65-B: []
LIVE first_source_commit_is_C65-T1 OK first non-planning commit since V66BASE = 375367d930 (C65-T1), after EV65-B
LIVE seam_exact OK non-planning paths V66BASE..HEAD = ['src/hayes_verify/run_service_entry.py', 'tests/test_run_service_applicability_pin.py', 'tests/test_run_service_crash_matrix.py']
LIVE commit_name_status OK every commit P0..HEAD touches only .planning/ or the seam: []
LIVE planning_only_C66-1 OK C66-1 ['A\t.planning/v6.6-DISPATCH-CHECK.py', 'A\t.planning/v6.6-DISPATCH-RULE.md']
LIVE planning_only_RENAME OK RENAME ['R100\t.planning/v6.6-DISPATCH-CHECK.py\t.planning/v6.6-DISPATCH-CHECK.py.txt', 'M\t.planning/v6.6-DISPATCH-RULE.md']
LIVE no_package_change OK dependency manifests changed V66BASE..HEAD: []
LIVE terminal_same OK run_service_terminal.py unchanged PLAN_BASE(65-04)..HEAD
LIVE sources_test_same OK tests/test_run_service_entry_sources.py unchanged V66BASE..HEAD
LIVE crash_matrix_numstat OK numstat ['27', '4'] (27 4); unchanged C65-M..HEAD: True
LIVE crash_matrix_rows_bound OK C65-M keys rows 46/47 by row[0] at 2 driver sites + finish_blocked (rows 101/102)
LIVE embed_65-01-verbatim.py OK 1 embedding(s) in SUMMARY ['01']; block sha == recorded == disk: [True]; disk 9dfab187a6e3
LIVE embed_65-01-append.py FAIL 0 embedding(s) in SUMMARY []; block sha == recorded == disk: []; disk dca31715e90e
LIVE embed_65-02-expected.py OK 1 embedding(s) in SUMMARY ['02']; block sha == recorded == disk: [True]; disk 6f4a895fe769
LIVE embed_65-02-copy.py OK 1 embedding(s) in SUMMARY ['02']; block sha == recorded == disk: [True]; disk d1b12961144e
LIVE embed_65-03-rerun-check.py OK 1 embedding(s) in SUMMARY ['03']; block sha == recorded == disk: [True]; disk c8f5b0098b45
LIVE embed_65-03-records.py OK 1 embedding(s) in SUMMARY ['03']; block sha == recorded == disk: [True]; disk cff149b998f3
LIVE embed_65-04-astdiff.py OK 1 embedding(s) in SUMMARY ['04']; block sha == recorded == disk: [True]; disk ad3872b5dbaf
LIVE embed_65-04-compare.py OK 2 embedding(s) in SUMMARY ['04', '05']; block sha == recorded == disk: [True, True]; disk 725495e7eefe
LIVE embed_65-05-astdiff.py OK 1 embedding(s) in SUMMARY ['05']; block sha == recorded == disk: [True]; disk 3c62e5e04954
LIVE verbatim_rerun OK exit 0; last 'VERBATIM_OK'
LIVE rerun_selftest OK RERUN SELF-TEST 3/3
LIVE rerun_ok OK exit 0; last 'RERUN_OK'
LIVE kp_script_sha_recorded OK KP strict-read script sha256 recorded in 65-03-SUMMARY
LIVE collect_check OK collect-check PROBLEMS 0 equal to EXP65 # COLLECTED
LIVE expected_out OK 65-02-expected-out: EXPECTED_OK, ADDED 8, REMOVED 0
LIVE exp65_sha OK EXP65 (CR-stripped) hashes to CLASS65's EXPECTED_SHA256
LIVE srctests_recorded OK SRCTESTS_SAME recorded; before-list in scratch
LIVE no_scratch_in_repo OK scratch-named files inside .planning: []
LIVE astdiff_65_04 OK CHANGED_TOP_LEVEL PB04..C65-S1 ['_existing_run']
LIVE astdiff_65_05 OK CHANGED_TOP_LEVEL S04..C65-S2 ['_applicability_bound']
LIVE entry_unchanged_since_S2 OK CHANGED_TOP_LEVEL C65-S2..HEAD []
LIVE cmp1_nodes_equal OK t1 --expect35 rc 0 'NODES_EQUAL'; regenerated EV65-N == committed: True
LIVE cmp_t2 FAIL rc 1 'COMPARE_DIFFERS'; CHANGED 1 GONE 0; sole CHANGED is R65-E1 node: True
LIVE cmp_t65 FAIL rc 1 'COMPARE_DIFFERS'; CHANGED 1 GONE 0; sole CHANGED is R65-E1 node: True
LIVE cm696_no_changed OK crash-matrix nodes in BASE65 696; CHANGED/GONE in t2 0
LIVE r65e1_node_red_same_cause OK R65-E1 node is red at HEAD with the crash-matrix byte-pin text (ruled, routed to 65.1)
LIVE t1_after_S1 OK t1 start ~1795731365 > C65-S1 commit 1795731286
LIVE swept_in_targeted OK swept node t1 PASSED t2 PASSED
LIVE snap_01 OK porc/count/diff before == after: [True, True, True]
LIVE snap_02 OK porc/count/diff before == after: [True, True, True]
LIVE snap_03 OK porc/count/diff before == after: [True, True, True]
LIVE snap_04 OK porc/count/diff before == after: [True, True, True]
LIVE snap_05 OK porc/count/diff before == after: [True, True, True]
LIVE INFO_porc_now_vs_65-05_final FAIL informational, in no SPEC: lines now 293, added [b' M .planning/ROADMAP.md'], gone []
LIVE module_wide_patch_0 OK LEGTEST patches only _verified_rebuild (MODULE_WIDE_PATCH 0)
LIVE monkeypatch_only_test_the_finish_seal_applicability_stop_is_load_bearing OK disarm through pytest.MonkeyPatch(), no on-disk write
LIVE monkeypatch_only_test_the_exact_type_check_is_load_bearing OK disarm through pytest.MonkeyPatch(), no on-disk write
LIVE monkeypatch_only_test_the_verify_applicability_binding_check_is_load_bearing OK disarm through pytest.MonkeyPatch(), no on-disk write

ROW T-65-01 plan 65-01 Tampering disposition=mitigate
  [OK] subrule D.never :: "D.never" occurs 5x in its check (definition + use)
  [OK] case never CLAUDE.md :: CASE never CLAUDE.md ok in the live self-test: True
  [OK] case strict D.never :: CASE strict D.never ok in the live self-test: True
  [OK] live check66_never_cases :: 16 'never' cases ok (9 globs + 7 exact paths)
  [OK] live check66_default :: exit 0; tail ['PLANS 5', 'PROBLEMS 0']
  [OK] live check66_selftest :: exit 0; SELF-TEST 56/56; FAIL lines 0
  VERDICT CLOSED

ROW T-65-02 plan 65-01 Elevation of privilege disposition=mitigate
  [OK] subrule D.seam :: "D.seam" occurs 7x in its check (definition + use)
  [OK] subrule D.new :: "D.new" occurs 8x in its check (definition + use)
  [OK] case out-of-seam D.seam :: CASE out-of-seam D.seam ok in the live self-test: True
  [OK] case out-of-seam D.new :: CASE out-of-seam D.new ok in the live self-test: True
  [OK] case crash matrix in a Phase 66 plan -> D.seam :: CASE crash matrix in a Phase 66 plan -> D.seam ok in the live self-test: True
  [OK] case existing .planning/STATE.md -> D.seam :: CASE existing .planning/STATE.md -> D.seam ok in the live self-test: True
  [OK] live check66_selftest :: exit 0; SELF-TEST 56/56; FAIL lines 0
  VERDICT CLOSED

ROW T-65-03 plan 65-01 Repudiation disposition=mitigate
  [OK] subrule D.census :: "D.census" occurs 9x in its check (definition + use)
  [OK] case non-vacuity on the real base :: CASE non-vacuity on the real base ok in the live self-test: True
  [OK] case shape zero plans -> D.census :: CASE shape zero plans -> D.census ok in the live self-test: True
  [OK] live check66_never_counts :: NEVER_GLOBS pins 8/19/9/2/5/24/12/6/2 present
  [OK] live check66_default :: exit 0; tail ['PLANS 5', 'PROBLEMS 0']
  VERDICT CLOSED

ROW T-65-04 plan 65-01 Tampering disposition=mitigate
  [OK] case base-relativity :: CASE base-relativity ok in the live self-test: True
  [OK] live check66_argv_no_head :: single pinned ls-tree argv at V66BASE
  VERDICT CLOSED

ROW T-65-05 plan 65-01 Tampering disposition=mitigate
  [OK] subrule R.prefix :: "R.prefix" occurs 8x in its check (definition + use)
  [OK] case strict R.prefix :: CASE strict R.prefix ok in the live self-test: True
  [OK] case rule changed prefix byte -> R.prefix :: CASE rule changed prefix byte -> R.prefix ok in the live self-test: True
  [OK] case rule appended Phase 66 seam -> no problem :: CASE rule appended Phase 66 seam -> no problem ok in the live self-test: True
  [OK] live rule_prefix_pin :: rule 11996 B, prefix 11308 B sha matches pin: True
  VERDICT CLOSED

ROW T-65-06 plan 65-01 Denial of service disposition=mitigate
  [OK] token RUFF_EXIT=0 :: recorded token 'RUFF_EXIT=0' in 65-01-SUMMARY: True
  [OK] token LONG 0 :: recorded token 'LONG 0' in 65-01-SUMMARY: True
  [OK] pytest lint :: 65-sec-pytest-lint exit 0 '8 passed in 2.64s'
  VERDICT CLOSED

ROW T-65-07 plan 65-01 Repudiation disposition=mitigate
  [OK] script 65-01-verbatim.py :: 1 embedding(s) in SUMMARY ['01']; block sha == recorded == disk: [True]; disk 9dfab187a6e3
  [OK] live verbatim_rerun :: exit 0; last 'VERBATIM_OK'
  VERDICT CLOSED

ROW T-65-08 plan 65-01 Tampering disposition=mitigate
  [OK] live snap_01 :: porc/count/diff before == after: [True, True, True]
  [OK] live planning_only_C66-1 :: C66-1 ['A\t.planning/v6.6-DISPATCH-CHECK.py', 'A\t.planning/v6.6-DISPATCH-RULE.md']
  [OK] live planning_only_RENAME :: RENAME ['R100\t.planning/v6.6-DISPATCH-CHECK.py\t.planning/v6.6-DISPATCH-CHECK.py.txt', 'M\t.planning/v6.6-DISPATCH-RULE.md']
  VERDICT CLOSED

ROW T-65-10 plan 65-02 Repudiation disposition=mitigate
  [OK] live one_path_EV65-E :: EV65-E name-status ['A\t.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-EXPECTED.txt']
  [OK] live anc_all :: every phase commit is an ancestor of HEAD (ANC 1)
  [OK] live order_ok :: rev-list order P0 < C66-1 < RENAME < EV65-E < EV65-K < F65 < EV65-B < C65-T1 < C65-S1 < EV65-N < C65-M < R65-E1 < S04 < C65-T2 < C65-S2
  [OK] live frozen_head_ok :: windows F65 8b725e0cc1 = F65; EV65-B parent = F65 (nothing committed during the run)
  [OK] subrule CLASS.expected_pin :: "CLASS.expected_pin" occurs 7x in its check (definition + use)
  [OK] live class65_selftest :: exit 0; SELF-TEST 31/31; COVERAGE/REAL-PINS present
  [OK] live exp65_sha :: EXP65 (CR-stripped) hashes to CLASS65's EXPECTED_SHA256
  VERDICT CLOSED

ROW T-65-11 plan 65-02 Tampering disposition=mitigate
  [OK] live class_copy_diff :: DIFF_LINES 12 (<= 14); BASELINE/CARRIED pin lines identical: True
  [OK] live class_selftest_totals_equal :: CLASS641 SELF-TEST 31/31 vs CLASS65 SELF-TEST 31/31
  VERDICT CLOSED

ROW T-65-12 plan 65-02 Repudiation disposition=mitigate
  [OK] subrule CLASS.prior_green :: "CLASS.prior_green" occurs 4x in its check (definition + use)
  [OK] subrule CLASS.baselined :: "CLASS.baselined" occurs 7x in its check (definition + use)
  [OK] subrule CLASS.no_baseline_red :: "CLASS.no_baseline_red" occurs 6x in its check (definition + use)
  [OK] live class65_selftest :: exit 0; SELF-TEST 31/31; COVERAGE/REAL-PINS present
  VERDICT CLOSED

ROW T-65-13 plan 65-02 Tampering disposition=mitigate
  [OK] script 65-02-expected.py :: 1 embedding(s) in SUMMARY ['02']; block sha == recorded == disk: [True]; disk 6f4a895fe769
  [OK] live expected_out :: 65-02-expected-out: EXPECTED_OK, ADDED 8, REMOVED 0
  VERDICT CLOSED

ROW T-65-14 plan 65-02 Tampering disposition=mitigate
  [OK] live snap_02 :: porc/count/diff before == after: [True, True, True]
  [OK] live one_path_EV65-E :: EV65-E name-status ['A\t.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-EXPECTED.txt']
  [OK] live one_path_EV65-K :: EV65-K name-status ['A\t.planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-CLASSIFY.py.txt']
  VERDICT CLOSED

ROW T-65-20 plan 65-03 Tampering disposition=mitigate
  [OK] live frozen_head_ok :: windows F65 8b725e0cc1 = F65; EV65-B parent = F65 (nothing committed during the run)
  [OK] live anc_all :: every phase commit is an ancestor of HEAD (ANC 1)
  [OK] live order_ok :: rev-list order P0 < C66-1 < RENAME < EV65-E < EV65-K < F65 < EV65-B < C65-T1 < C65-S1 < EV65-N < C65-M < R65-E1 < S04 < C65-T2 < C65-S2
  [OK] subrule CLASS.expected_pin :: "CLASS.expected_pin" occurs 7x in its check (definition + use)
  [OK] subrule CLASS.baseline_pin :: "CLASS.baseline_pin" occurs 5x in its check (definition + use)
  [OK] live class65_selftest :: exit 0; SELF-TEST 31/31; COVERAGE/REAL-PINS present
  VERDICT CLOSED

ROW T-65-21 plan 65-03 Denial of service disposition=mitigate
  [OK] live kp_script_sha_recorded :: KP strict-read script sha256 recorded in 65-03-SUMMARY
  [OK] script 65-03-rerun-check.py :: 1 embedding(s) in SUMMARY ['03']; block sha == recorded == disk: [True]; disk c8f5b0098b45
  [OK] live rerun_selftest :: RERUN SELF-TEST 3/3
  [OK] live rerun_ok :: exit 0; last 'RERUN_OK'
  [OK] subrule CLASS.kp_unread :: "CLASS.kp_unread" occurs 10x in its check (definition + use)
  [OK] subrule CLASS.cut :: "CLASS.cut" occurs 11x in its check (definition + use)
  [OK] subrule CLASS.rerun_unclean :: "CLASS.rerun_unclean" occurs 8x in its check (definition + use)
  [OK] subrule CLASS.rerun_unjustified :: "CLASS.rerun_unjustified" occurs 4x in its check (definition + use)
  VERDICT CLOSED

ROW T-65-22 plan 65-03 Tampering disposition=mitigate
  [OK] live collect_check :: collect-check PROBLEMS 0 equal to EXP65 # COLLECTED
  [OK] subrule CLASS.collected :: "CLASS.collected" occurs 10x in its check (definition + use)
  [OK] subrule CLASS.summary_count :: "CLASS.summary_count" occurs 5x in its check (definition + use)
  VERDICT CLOSED

ROW T-65-23 plan 65-03 Repudiation disposition=mitigate
  [OK] subrule CLASS.prior_green :: "CLASS.prior_green" occurs 4x in its check (definition + use)
  [OK] subrule CLASS.baselined :: "CLASS.baselined" occurs 7x in its check (definition + use)
  [OK] subrule CLASS.no_baseline_red :: "CLASS.no_baseline_red" occurs 6x in its check (definition + use)
  [OK] live reclassify_findings_match :: re-classification exit 0, last line 'FINDINGS 0'; 65-WREG-RESULT.md records FINDINGS 0
  [OK] live sets_equal :: FINDING_NODES 0 RULED_NODES 0 NONODE 0
  VERDICT CLOSED

ROW T-65-24 plan 65-03 Elevation of privilege disposition=mitigate
  [OK] live checkpoint_no_question_recorded :: 65-03-SUMMARY FINDINGS 0 statement
  [OK] live no_rulings_commit :: no commit ever touched 65-WREG-RULINGS.md
  [OK] live bad_headings :: BAD_HEADINGS 0; rulings file exists: False
  [OK] live sets_equal :: FINDING_NODES 0 RULED_NODES 0 NONODE 0
  VERDICT CLOSED

ROW T-65-25 plan 65-03 Repudiation disposition=mitigate
  [OK] live baseline_before_source :: non-planning diff V66BASE..EV65-B: []
  [OK] live first_source_commit_is_C65-T1 :: first non-planning commit since V66BASE = 375367d930 (C65-T1), after EV65-B
  VERDICT CLOSED

ROW T-65-26 plan 65-03 Information disclosure disposition=mitigate
  [OK] live srctests_recorded :: SRCTESTS_SAME recorded; before-list in scratch
  [OK] live snap_03 :: porc/count/diff before == after: [True, True, True]
  [OK] live no_scratch_in_repo :: scratch-named files inside .planning: []
  VERDICT CLOSED

ROW T-65-30 plan 65-04 Tampering disposition=mitigate
  [OK] test test_finish_seal_over_miscited_applicability_records_is_refused_on_both_arms :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T1: True; label FINTEST named in a <task> outside the threat block: True
  VERDICT CLOSED

ROW T-65-31 plan 65-04 Repudiation disposition=mitigate
  [OK] test test_the_finish_seal_applicability_stop_is_load_bearing :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T1: True; label FINLEG named in a <task> outside the threat block: True
  [OK] test test_the_finish_seal_stop_precedes_both_arms :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T1: True; label FINORDER named in a <task> outside the threat block: True
  VERDICT CLOSED

ROW T-65-32 plan 65-04 Tampering disposition=mitigate
  [OK] script 65-04-astdiff.py :: 1 embedding(s) in SUMMARY ['04']; block sha == recorded == disk: [True]; disk ad3872b5dbaf
  [OK] live astdiff_65_04 :: CHANGED_TOP_LEVEL PB04..C65-S1 ['_existing_run']
  [OK] live terminal_same :: run_service_terminal.py unchanged PLAN_BASE(65-04)..HEAD
  VERDICT CLOSED

ROW T-65-33 plan 65-04 Repudiation disposition=mitigate
  [OK] script 65-04-compare.py :: 2 embedding(s) in SUMMARY ['04', '05']; block sha == recorded == disk: [True, True]; disk 725495e7eefe
  [OK] live cmp1_nodes_equal :: t1 --expect35 rc 0 'NODES_EQUAL'; regenerated EV65-N == committed: True
  [RULED] live cmp_t2 :: rc 1 'COMPARE_DIFFERS'; CHANGED 1 GONE 0; sole CHANGED is R65-E1 node: True -> sole divergence ruled R65-E1 (65-RULINGS-EXECUTE.md, 3a830ed0b0)
  VERDICT CLOSED-BY-RULING

ROW T-65-34 plan 65-04 Tampering disposition=mitigate
  [OK] live crash_matrix_numstat :: numstat ['27', '4'] (27 4); unchanged C65-M..HEAD: True
  [OK] live crash_matrix_rows_bound :: C65-M keys rows 46/47 by row[0] at 2 driver sites + finish_blocked (rows 101/102)
  [OK] live cm696_no_changed :: crash-matrix nodes in BASE65 696; CHANGED/GONE in t2 0
  [RULED] live cmp_t2 :: rc 1 'COMPARE_DIFFERS'; CHANGED 1 GONE 0; sole CHANGED is R65-E1 node: True -> sole divergence ruled R65-E1 (65-RULINGS-EXECUTE.md, 3a830ed0b0)
  [OK] pytest cm35 :: 65-sec-pytest-cm35 exit 0 '35 passed in 35.30s'
  VERDICT CLOSED-BY-RULING

ROW T-65-35 plan 65-04 Repudiation disposition=mitigate
  [OK] live baseline_before_source :: non-planning diff V66BASE..EV65-B: []
  [OK] live first_source_commit_is_C65-T1 :: first non-planning commit since V66BASE = 375367d930 (C65-T1), after EV65-B
  VERDICT CLOSED

ROW T-65-36 plan 65-04 Denial of service disposition=mitigate
  [OK] live t1_after_S1 :: t1 start ~1795731365 > C65-S1 commit 1795731286
  [OK] test test_every_swept_src_file_matches_its_head_blob :: def in ['tests/test_run_service_crash_matrix.py']; PASSED in 65-sec-pytest-swept: True
  [OK] live swept_in_targeted :: swept node t1 PASSED t2 PASSED
  [OK] live cmp1_nodes_equal :: t1 --expect35 rc 0 'NODES_EQUAL'; regenerated EV65-N == committed: True
  VERDICT CLOSED

ROW T-65-37 plan 65-04 Tampering disposition=mitigate
  [OK] live monkeypatch_only_test_the_finish_seal_applicability_stop_is_load_bearing :: disarm through pytest.MonkeyPatch(), no on-disk write
  [OK] live snap_04 :: porc/count/diff before == after: [True, True, True]
  [OK] live seam_exact :: non-planning paths V66BASE..HEAD = ['src/hayes_verify/run_service_entry.py', 'tests/test_run_service_applicability_pin.py', 'tests/test_run_service_crash_matrix.py']
  [OK] live commit_name_status :: every commit P0..HEAD touches only .planning/ or the seam: []
  VERDICT CLOSED

ROW T-65-SC plan 65-04 Tampering disposition=accept
  ACCEPT rationale present: True :: none: this plan installs nothing (65-RESEARCH.md § Package Legitimacy Audit: not applicable)
  live no_package_change (True, 'dependency manifests changed V66BASE..HEAD: []')

ROW T-65-40 plan 65-05 Spoofing disposition=mitigate
  [OK] test test_a_dict_subclass_with_an_overridden_get_is_refused_through_run :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T2: True; label SUBTEST named in a <task> outside the threat block: True
  VERDICT CLOSED

ROW T-65-41 plan 65-05 Tampering disposition=mitigate
  [OK] test test_the_exact_type_check_is_load_bearing :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T2: True; label EXACTLEG named in a <task> outside the threat block: True
  [OK] test test_applicability_bound_uses_no_isinstance_on_its_inputs :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T2: True; label EXACTAST named in a <task> outside the threat block: True
  VERDICT CLOSED

ROW T-65-42 plan 65-05 Repudiation disposition=mitigate
  [OK] test test_the_verify_applicability_binding_check_is_load_bearing :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True
  [OK] test test_the_verify_binding_clause_sits_only_in_verified_rebuild :: def in ['tests/test_run_service_applicability_pin.py']; PASSED in 65-sec-pytest-pin: True; added by C65-T2: True; label CLAUSEAST named in a <task> outside the threat block: True
  [OK] live module_wide_patch_0 :: LEGTEST patches only _verified_rebuild (MODULE_WIDE_PATCH 0)
  VERDICT CLOSED

ROW T-65-43 plan 65-05 Tampering disposition=mitigate
  [OK] script 65-04-astdiff.py :: 1 embedding(s) in SUMMARY ['04']; block sha == recorded == disk: [True]; disk ad3872b5dbaf
  [OK] script 65-05-astdiff.py :: 1 embedding(s) in SUMMARY ['05']; block sha == recorded == disk: [True]; disk 3c62e5e04954
  [OK] live astdiff_65_05 :: CHANGED_TOP_LEVEL S04..C65-S2 ['_applicability_bound']
  [OK] live entry_unchanged_since_S2 :: CHANGED_TOP_LEVEL C65-S2..HEAD []
  [OK] test test_the_applicability_check_agrees_with_the_launcher_original :: def in ['tests/test_run_service_entry_sources.py']; PASSED in 65-sec-pytest-agree: True
  [OK] live sources_test_same :: tests/test_run_service_entry_sources.py unchanged V66BASE..HEAD
  [RULED] live cmp_t65 :: rc 1 'COMPARE_DIFFERS'; CHANGED 1 GONE 0; sole CHANGED is R65-E1 node: True -> sole divergence ruled R65-E1 (65-RULINGS-EXECUTE.md, 3a830ed0b0)
  VERDICT CLOSED-BY-RULING

ROW T-65-44 plan 65-05 Repudiation disposition=mitigate
  [RULED] live cmp_t65 :: rc 1 'COMPARE_DIFFERS'; CHANGED 1 GONE 0; sole CHANGED is R65-E1 node: True -> sole divergence ruled R65-E1 (65-RULINGS-EXECUTE.md, 3a830ed0b0)
  VERDICT CLOSED-BY-RULING

ROW T-65-45 plan 65-05 Tampering disposition=accept
  ACCEPT rationale present: True :: not named by DDEBT-02 or the review; unreachable through `main` (`json.loads` output only); surfaced in the SUMMARY as possible new debt (OQ6 agent pick)

ROW T-65-46 plan 65-05 Tampering disposition=mitigate
  [OK] live monkeypatch_only_test_the_exact_type_check_is_load_bearing :: disarm through pytest.MonkeyPatch(), no on-disk write
  [OK] live monkeypatch_only_test_the_verify_applicability_binding_check_is_load_bearing :: disarm through pytest.MonkeyPatch(), no on-disk write
  [OK] live snap_05 :: porc/count/diff before == after: [True, True, True]
  [OK] live seam_exact :: non-planning paths V66BASE..HEAD = ['src/hayes_verify/run_service_entry.py', 'tests/test_run_service_applicability_pin.py', 'tests/test_run_service_crash_matrix.py']
  VERDICT CLOSED

ROW T-65-SC plan 65-05 Tampering disposition=accept
  ACCEPT rationale present: True :: none: this plan installs nothing (65-RESEARCH.md § Package Legitimacy Audit: not applicable)
  live no_package_change (True, 'dependency manifests changed V66BASE..HEAD: []')

SUMMARY
PLAN 65-01 rows 8 CLOSED=8 CLOSED-BY-RULING=0 ACCEPTED=0 OPEN=0
PLAN 65-02 rows 5 CLOSED=5 CLOSED-BY-RULING=0 ACCEPTED=0 OPEN=0
PLAN 65-03 rows 7 CLOSED=7 CLOSED-BY-RULING=0 ACCEPTED=0 OPEN=0
PLAN 65-04 rows 9 CLOSED=6 CLOSED-BY-RULING=2 ACCEPTED=1 OPEN=0
PLAN 65-05 rows 8 CLOSED=4 CLOSED-BY-RULING=2 ACCEPTED=2 OPEN=0
TOTAL rows 37 CLOSED 30 CLOSED-BY-RULING 4 ACCEPTED 3 OPEN 0
threats_open: 0
````
