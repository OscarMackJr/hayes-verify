---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 04
subsystem: planning records (WOUT-01 edits table, off-tree probe)
tags: [edits-table, off-tree-probe, D64-02, D64-06, D64-07, R64-01, R64-02, R64-03]
requires: [64-01, 64-02, 64-03]
provides: [64-WOUT-EDITS.json (C64-4), 64-WOUT-PROBE.md (C64-4)]
affects: [64-05, 64-06, 64-07]
tech-stack:
  added: []
  patterns: [positioned E63 edits copied from regen.json by script, scratch clone probe through a sys.path wrapper, values read from the code path]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-EDITS.json
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-PROBE.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-04-SUMMARY.md
  modified: []
requirements: [WOUT-01, WREG-01]
decisions:
  - "Agent reading, not a ruling: N02..N05 share one test body, and 64-01 § Common requires disjoint ranges across all questions. So each rewrite is a self-contained branch inserted after a different anchor line of the body, plus that plant's own PLANT_DIGESTS line."
  - "Agent choice, not a ruling: the N07 proposal uses the `one_control_missing` unbound set. Four unbound plants were measured; the original miscite now SEALS."
  - "Agent reading, not a ruling: W01 `nodes` come from research's package-golden list (entry :688, replay :137, the 7 resume nodes, retained_gaps :629); W02 from replay :137. W03..W14 `nodes` are the carried nodes of their own module, minus the N nodes. All are filtered to those that PASSED in probe A."
metrics:
  completed: 2026-11-24
  tasks: 3
  files: 3
---

# Phase 64 Plan 04: the WOUT edits table and the off-tree probe -- Summary

The WOUT edits table has 22 questions in the fixed order, all positioned at E63 `11d7e413cd`. It holds 49 W edits
(48 constants and the R64-01 re-point), copied from REGEN's `regen.json` by script. It also holds 2 whole-file entries,
P01 with no edits, and 11 R64-02 logic edits that propose rewrites for N01..N07. Each rewrite's values were measured
from the code path in a scratch clone.

The off-tree probes:
- **Probe A** (all W): exactly the 6 R64-02 STOP nodes red among the 98 carried nodes; N07 and both P01 nodes red.
- **Probe B** (all W + all N): all 7 N nodes pass.

Both records were committed together as C64-4 `b31009fc0e`, and CHECK64 `--end HEAD` reads PROBLEMS 0. Nothing in the
tree's outputs moved. No `unattributed` cause arose.

## Dispatch

This is an executor plan, governed by `.planning/v6.5-DISPATCH-RULE.md`.
- P0 `065d493be482a22c505c8203153b5ad3bcedc119`; `git rev-list HEAD | grep -cx "$P0"` printed 1.
- PLAN_BASE `4fa1e2df69c9d12e1e1c45edee687e5ae7cc687e`. At PLAN_BASE: porcelain 268, `-uall` 292, diff sha256
  `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`. These equal the orchestrator's dispatch figures.
- SCRATCH `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64`.
  All scratch files carry the `64-04-` prefix.
- Paths written in the tree: `64-WOUT-EDITS.json`, `64-WOUT-PROBE.md` and this SUMMARY. Nothing else. Every candidate
  and every rewrite lives only in SCRATCH and in the clone `$SCRATCH/64-04-clone`.

## Task 1 -- W candidates and the W/P draft

REGEN was run twice:
- `--work "$SCRATCH/64-04-work" --out "$SCRATCH/64-04-out"`
- the same again into `64-04-work2` and `64-04-out2`

Both runs printed `sites 49; whole ['docs/ems_v2/ems_v2_run_service_package_golden.json',
'docs/run_service/TERMINAL_RECORD_GOLDEN.json']` and exited 0, and the two trees were byte-identical (D64-03).

`$SCRATCH/64-04-build.py --draft` built `64-04-edits-draft.json` (sha256 `12f879f7ce70b9776a6fbde89deb407de3558acd463e79db02e91073726ffa9e`):
- Every W field is copied from `regen.json`: `path`, `line`, `old`, `new`, `constant`, `literal` and `cause`.
- W01 is a whole-file entry: absent, then 28818 B `500a8e73`.
- W02 is a whole-file entry: 9862 B `991ca255` to 7374 B `06fbadbd`.
- W03 also carries the `PACKAGE_GOLDEN_PATH` re-point: cause `R64-01 re-point`, literal null.
- P01 has no edits. Its nodes are the R63-04 node `test_the_committed_packet_passes_every_sweep` and P1
  `test_the_committed_packet_is_the_render_of_the_committed_inputs`.

The output was `UNATTRIBUTED 0`.

**Task 1 verify**, run as written (`$SCRATCH/64-04-t1-verify.txt`):

```
TWO_RUNS_IDENTICAL
EDITS 49 FILES 12 WHOLE 2 POSITIONS 49
CRASH_LITERALS 94826fc0 10 df48a55d 5 106ffe0c 5
NEDITS 0
UNATTRIBUTED 0
CHECK PASS
BUILD_CHECK_EXIT=0
TREE_UNCHANGED
```

## Task 2 -- the off-tree probe

**Clone.**
- Made with `git clone -q -c core.autocrlf=false --no-hardlinks /c/temp/standars/hayes-verify "$SCRATCH/64-04-clone"`
  (about 10 s).
- `git -C "$SCRATCH/64-04-clone" rev-parse HEAD` printed `4fa1e2df69c9d12e1e1c45edee687e5ae7cc687e`, which is PLAN_BASE.
- `64-04-clone.py facts` printed `CANDIDATES 15 ALL_EQUAL_E63 True`: every REGEN candidate path in the clone equals its
  E63 bytes, and NEWGOLD is absent.
- No checkout verb was used.

**State A.** `64-04-clone.py A` wrote each candidate as REGEN `apply_edits(E63 bytes, W edits)`, with W01 and W02 taken
from `64-04-out`. All 14 files then equal `64-04-out` byte for byte.

**Probe A.** The wrapper `64-04-run.py` ran with the clone as cwd. The node list `64-04-nodes.txt` (108 lines) holds:
- the 98 carried nodes, which reproduce sha256 `69647bf1...efdf4`;
- N07 and the two P01 nodes;
- the seven files `tests/test_run_service_terminal.py`, `tests/test_run_service_retained.py`,
  `tests/test_run_service_replay.py`, `tests/test_demo3_debt_pins.py`, `tests/test_demo3_run_request.py`,
  `tests/test_demo3_fixture_run_goldens.py` and `tests/test_ems_v2_output_regen.py`.

Result: `11 failed, 188 passed, 2 errors in 191.11s`, `PYTEST_EXIT=1`. Measured against the expectation:
- **Carried nodes.** 92 passed. The 6 red are exactly the research STOP nodes: N01, N02..N05 and N06.
- **N07** is red, as research predicted (green at HEAD).
- **Both P01 nodes** are red.
- **REGEN.** `test_every_admitted_output_equals_a_fresh_regeneration` is red, by construction off-tree. The other 11
  REGEN nodes passed, including `test_the_regeneration_does_not_depend_on_the_helper_modules_edits`.
- **Named clone artifact.** `tests/test_run_service_retained.py::test_verify_returns_the_set_view` errored, as Pitfall 7
  names it. The other named artifact, `test_a_retained_response_with_a_forged_method_is_refused`, is not in the node
  set because the retained_gaps file was not run whole.
- **FINDING (outside the expected set, reported, not a STOP).**
  `ERROR tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run`.
  - Its setup raises `ApplicabilityPreconditionError: ems_repository_root ...scratchpad/ph64/ems is not a confirmed git
    toplevel`. That is the same no-EMS-sibling precondition as the Pitfall 7 artifact.
  - It reproduces `docs/demo3/FIXTURE_RUN_PACKAGE.json`, which no edit touches.
  - It was not re-run in the real tree by this plan. It is recorded as off-tree only and not an outcome.
- The `11 failed` count includes N06 twice, because the replay file and its carried nodes were both named.

**Values from the code path.** `64-04-measure.py` ran with the clone as cwd, in state A, and wrote `64-04-n-values.json`.
It ran each scenario through the clone's own helpers and read the values, never from an assertion message:
- **N01.** The clean run's 21 rows are all `EVALUATED`: HRR/PRESENCE x6, PASS/None x10, CTRL_033 x1, EMS_ISSUED x1,
  OWNER_ISSUED x2, SHAPE_UNKNOWN x1. The checker gives `()`.
- **N02..N05.** For each plant, the multiset, the rows that changed against the clean run, and the package sha256. Each
  plant's corpus sha256 is unchanged from E63's `PLANT_DIGESTS`.
- **N06.** `controls[0]` has condition `None`. Dict conditions sit at indexes 2, 7, 10, 11, 13, 14 and 16..20; the first
  is EMS-CTRL-011, keys `condition_code`, `control_id`, `detail`.
- **N07.** Four unbound plants were measured over `_verify_residue` + `_next`. All four have `_applicability_bound`
  False:

  | Plant | Outcome |
  |---|---|
  | `miscited` (the original) | SEALED, package equal to the golden |
  | `one_control_missing` | FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` |
  | `seam_stamped` | FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` |
  | `miscited_not_applicable` | FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION` |

  Each run rebuilt once (`[1]`).

**The R64-02 rewrite proposals.** These are proposals for the developer, not decisions. `64-04-nbuild.py` built
`64-04-n-edits.json`, taking every value from `64-04-n-values.json`. Each edit's `old` is read from the E63 blob and
carries the cause `logic (R64-02)` and literal null. None overlaps a W range.

The diff sha256 is the sha256 of the UTF-8 unified diff (difflib, n=3, `a/`/`b/` headers) of the file's E63 bytes
against the E63 bytes with only that question's edits applied. The full diffs are in `64-WOUT-PROBE.md`.

| Id | Node | Edits (E63 lines) | Diff sha256 | Probe A | Probe B |
|---|---|---|---|---|---|
| N01 | entry `test_a_clean_run_is_sealed_with_21_evaluated_rows` | 577-580 -> the measured outcome-count dict | `bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971` | FAILED | PASSED |
| N02 | entry_sources `[drop_every_platform_record]` | branch after 213; PLANT_DIGESTS 78 | `cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9` | FAILED | PASSED |
| N03 | entry_sources `[drop_every_repository_record]` | branch after 214; PLANT_DIGESTS 74 | `ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703` | FAILED | PASSED |
| N04 | entry_sources `[drop_the_first_record]` | branch after 215; PLANT_DIGESTS 82 | `cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd` | FAILED | PASSED |
| N05 | entry_sources `[every_minimum_count_99]` | branch after 216; PLANT_DIGESTS 86 | `0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5` | FAILED | PASSED |
| N06 | replay `test_replay_reports_each_planted_difference` | 232-234 -> plant into the first dict condition | `e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03` | FAILED | PASSED |
| N07 | resume `test_verify_over_unbound_applicability_records_still_seals_failed` | 589 -> `del records[min(records)]` | `320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952` | FAILED | PASSED |

How N02..N05 are built:
- Each branch asserts the plant's measured outcome-count dict.
- It asserts `(package_sha256, corpus_sha256) == PLANT_DIGESTS[plant]`, with that plant's package line recomputed: the
  measured values `cea706bb`, `ea731681`, `aeaa1396` and `f767a3a2`.
- It asserts that the corpus sha256 equals the fixture's own.
- As the negative control, it asserts that both digests differ from the committed golden, read directly.
- `CLEAN_DIGESTS` (:91) is not edited.

Lint: `ruff check` over the four rewritten clone files printed `All checks passed!`. `ruff format --check` flags only
`tests/test_run_service_entry_sources.py:538`, which is E63 content: the E63 blob itself fails `ruff format --check`.

**FINDING for the developer (N07; recorded, not decided).** The original N07 plant is the first citation's
`ems_commit` set to `"1"*40`, which makes the records unbound. On the 2.0.3 verify path that plant now seals SEALED, with
the package equal to the golden. R48-01's FAILED held at HEAD only because the v1 golden never equals the 2.0.3 rebuild.
The proposal swaps the plant; whether a miscite sealing is acceptable is the developer's question.

**State B and probe B.**
- `64-04-clone.py B` re-wrote each candidate as `apply_edits(E63, W + N edits)`.
- Probe B used the same node list: `3 failed, 196 passed, 2 errors in 202.07s`, `PYTEST_EXIT=1`.
- Its reds are the REGEN by-construction node, the two P01 nodes, the artifact `test_verify_returns_the_set_view` and
  the same demo3 goldens FINDING.
- Every N node passed, and every other REGEN node passed.

**Task 2 verify**, run as written (`$SCRATCH/64-04-t2-verify.txt`):

```
HAYES_VERIFY_FILE C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64\64-04-clone\src\hayes_verify\__init__.py
HAYES_VERIFY_FILE C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\90c48cf3-93c1-445a-8963-9098809464c2\scratchpad\ph64\64-04-clone\src\hayes_verify\__init__.py
11 failed, 188 passed, 2 errors in 191.11s (0:03:11)
3 failed, 196 passed, 2 errors in 202.07s (0:03:22)
ERROR tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run
ERROR tests/test_run_service_retained.py::test_verify_returns_the_set_view - ...
FAILED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
FAILED tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep
TREE_UNCHANGED
```

Both probes ran on an awake machine: 191 s and 202 s, close to research's sizing. No Modern Standby check was needed.

## Task 3 -- the records, validation, C64-4

`64-04-build.py --final` wrote both records:
- `64-WOUT-EDITS.json`: 54898 B, sha256 `9a2ffda67898f292838fece74a47582e58a2dff1cf41d1db3b0c2c5981cfeb68`.
- `64-WOUT-PROBE.md`: 46175 B, sha256 `164a9ed060b94a7d035eb75754db5cc45cb519e00489b7dcc9e377bed924d7d0`.

Both are LF only.

**The edits table, per question.** No edit has cause `unattributed`.

| Id | Edits | Whole | nodes | turns_red | Causes |
|---|---|---|---|---|---|
| W01 | 0 | NEWGOLD absent -> 28818 B `500a8e73` | 10 | N07 | (whole file: clean-run output) |
| W02 | 0 | 9862 B `991ca255` -> 7374 B `06fbadbd` | 1 | -- | (whole file: clean-run output) |
| W03 | 5 | -- | 6 | N07 | digest chain 3, evaluators run 1 (`TERMINAL_LENGTH`), R64-01 re-point 1 |
| W04 | 4 | -- | 2 | -- | digest chain 3, evaluators run 1 (`TERMINAL_LENGTH`) |
| W05 | 2 | -- | 7 | -- | digest chain |
| W06 | 1 | -- | 5 | -- | digest chain |
| W07 | 22 | -- | 53 | -- | digest chain |
| W08 | 3 | -- | 8 | -- | digest chain |
| W09 | 5 | -- | 3 | -- | digest chain |
| W10 | 1 | -- | 3 | -- | digest chain |
| W11 | 2 | -- | 2 | -- | digest chain |
| W12 | 2 | -- | 1 | -- | digest chain |
| W13 | 1 | -- | 1 | -- | digest chain |
| W14 | 1 | -- | 1 | -- | digest chain |
| P01 | 0 | -- | 2 | -- | (packet, R64-03: no edits) |
| N01 | 1 | -- | 1 | -- | logic (R64-02) |
| N02..N05 | 2 each | -- | 1 each | -- | logic (R64-02) |
| N06 | 1 | -- | 1 | -- | logic (R64-02) |
| N07 | 1 | -- | 1 | -- | logic (R64-02) |

Totals:
- Constant and re-point edits: 49 (evaluators run 2, digest chain 46, R64-01 re-point 1).
- Logic edits: 11.
- `UNATTRIBUTED 0`. There is no D64-06 flag to raise; the probe record states this under "Attribution flags".

**Validation.**
- `--check-only` over the final file: `EDITS 49 FILES 12 WHOLE 2 POSITIONS 49`, `CRASH_LITERALS 94826fc0 10 df48a55d 5
  106ffe0c 5`, `NEDITS 11`, `UNATTRIBUTED 0`, `CHECK PASS`.
- `--validate`, which runs CHECK64's own `parse_table` by `runpy` over the CONTENT_PATHS E63 blobs: `CHECK64_PARSE
  TABLE FINDINGS 0`. So there is no `D11.edits_parse` finding.
- REGEN's `edits_table` + `apply_edits`, per id and per path, and with all ids together: `REGEN_APPLY per-id path
  applications 19 all-ids paths 13 problems 0`, `VALIDATE PASS`.

**C64-4.** `b31009fc0e11c385c3954fa291d207e50adda444`, "docs(64-04): WOUT edits table and off-tree probe (D64-02, D64-06,
R64-02)". Its name-status is exactly:

```
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-EDITS.json
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-PROBE.md
```

After C64-4, CHECK64 `--end HEAD` (`$SCRATCH/64-04-end-c4.txt`) gave `END_EXIT=0`, `PLANS 28`, `INFO D11.complete not
yet applicable` and `PROBLEMS 0`. D11.content and D11.edits_frozen hold.

**Task 3 verify.** Its one-liner reads `HEAD~1`, greps this SUMMARY for the script hashes, and compares the after
snapshots, so it can only run verbatim after this SUMMARY's commit. Its other steps were run before this SUMMARY:

```
EDITS_OK 22
EDITS 49 FILES 12 WHOLE 2 POSITIONS 49
CRASH_LITERALS 94826fc0 10 df48a55d 5 106ffe0c 5
NEDITS 11
UNATTRIBUTED 0
CHECK PASS
FINAL_CHECK_EXIT=0
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-EDITS.json
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-PROBE.md
END_EXIT=0
PROBLEMS 0
```

The verbatim run after the SUMMARY commit, with the after snapshots, is reported to the orchestrator in the hand-off.

## Enforcing scratch scripts

Development aids, cited by no threat row, kept in SCRATCH:

| Script | sha256 | Size | Purpose |
|---|---|---|---|
| `64-04-clone.py` | `42e62aa9606d134880bf72cf48554a26daa9a292654a5686beba151a18e67993` | 4128 B | clone facts, state A/B writer |
| `64-04-measure.py` | `ad0b8c1c97ad38a557e4b8560af6cd71c167d675f23909574e640fcdc36edb43` | 7880 B | the code-path values |
| `64-04-nbuild.py` | `0561935cf118703a1e5921458ca699ee8fb49dacbbaad770fa112e945e226cb0` | 12107 B | the N edits and diffs |

The two enforcing scripts follow, in full.

`64-04-build.py`, sha256 `db35b7a2c9df8c8f5cf4a5a657cae07706609094b814b754e33f1a02cbf76072` (26244 B):

````python
"""Scratch (64-04): build and check the WOUT edits table; write the probe record.

Usage (run by ./.venv/Scripts/python.exe from the repository root):
  64-04-build.py --draft                 write SCRATCH/64-04-edits-draft.json from 64-04-out/regen.json
  64-04-build.py --check-only <table>    the Task 1 / Task 3 assertions over a draft or final table
  64-04-build.py --final                 merge draft + 64-04-n-edits.json + probe outputs into
                                         PH64/64-WOUT-EDITS.json and PH64/64-WOUT-PROBE.md
  64-04-build.py --validate <table>      CHECK64 parse_table (runpy) + REGEN apply_edits over all ids

Every W value is copied from regen.json by this script (never retyped). Exit 1 on any finding.
"""

import hashlib
import json
import re
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/"
               "90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
E63 = "11d7e413cdd885ed86df900cbd28d2a0c5b902cb"
OUT = SCRATCH / "64-04-out"
DRAFT = SCRATCH / "64-04-edits-draft.json"
N_EDITS = SCRATCH / "64-04-n-edits.json"
PROBE_A = SCRATCH / "64-04-probeA-out.txt"
PROBE_B = SCRATCH / "64-04-probeB-out.txt"
FINAL = ROOT / PH64 / "64-WOUT-EDITS.json"
PROBE_MD = ROOT / PH64 / "64-WOUT-PROBE.md"
R6302 = ROOT / (".planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-"
                "not-wired-gate/63-04-PLAN.md")
R6302_SHA = "69647bf179bd5967c5565e4bd1384379ec8dfd47ee2244f2be4d202700eefdf4"

IDS = [f"W{k:02d}" for k in range(1, 15)] + ["P01"] + [f"N{k:02d}" for k in range(1, 8)]
KINDS = {**{q: "file" for q in IDS[:14]}, "P01": "packet", **{q: "node" for q in IDS[15:]}}
NEWGOLD = "docs/ems_v2/ems_v2_run_service_package_golden.json"
TERMINAL = "docs/run_service/TERMINAL_RECORD_GOLDEN.json"
PATHS = {
    "W01": NEWGOLD, "W02": TERMINAL,
    "W03": "tests/test_run_service_entry.py", "W04": "tests/test_run_service_replay.py",
    "W05": "tests/test_run_service_resume.py", "W06": "tests/test_run_service_retained_gaps.py",
    "W07": "tests/test_run_service_crash_matrix.py",
    "W08": "tests/test_run_service_retained_seal.py",
    "W09": "tests/test_run_service_command.py",
    "W10": "tests/test_run_service_retained_recovery.py",
    "W11": "tests/test_run_service_retained_entry.py",
    "W12": "tests/test_run_service_duplicate.py", "W13": "tests/test_run_service_ledger.py",
    "W14": "tests/test_run_service_retained_gaps_two.py",
    "P01": "tests/test_v62_closing_packet.py",
}
_MASK = ("tests/test_run_service_entry_sources.py::"
         "test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate")
N_NODES = {
    "N01": "tests/test_run_service_entry.py::test_a_clean_run_is_sealed_with_21_evaluated_rows",
    "N02": _MASK + "[drop_every_platform_record]",
    "N03": _MASK + "[drop_every_repository_record]",
    "N04": _MASK + "[drop_the_first_record]",
    "N05": _MASK + "[every_minimum_count_99]",
    "N06": "tests/test_run_service_replay.py::test_replay_reports_each_planted_difference",
    "N07": ("tests/test_run_service_resume.py::"
            "test_verify_over_unbound_applicability_records_still_seals_failed"),
}
for _q, _n in N_NODES.items():
    PATHS[_q] = _n.split("::")[0]
P01_NODES = [
    "tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep",
    "tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs",
]
# 64-RESEARCH.md § Per-file map: the package golden clears entry :688 (and the STOP :568), replay
# :137, all 7 resume nodes and retained_gaps :629; the terminal golden clears replay :137.
W01_RESEARCH = [
    "tests/test_run_service_entry.py::"
    "test_a_sealed_builder_refusal_leaves_no_package_beside_a_failed_record",
    "tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte",
    "tests/test_run_service_retained_gaps.py::"
    "test_verify_with_a_set_for_a_fixture_only_run_refuses_and_leaves_the_run_open",
]
W02_RESEARCH = ["tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte"]
# The research per-file constant counts (64-01 § Common, plan Task 1).
WANT_COUNTS = {
    "tests/test_run_service_command.py": 5, "tests/test_run_service_crash_matrix.py": 22,
    "tests/test_run_service_duplicate.py": 2, "tests/test_run_service_entry.py": 5,
    "tests/test_run_service_ledger.py": 1, "tests/test_run_service_replay.py": 4,
    "tests/test_run_service_resume.py": 2, "tests/test_run_service_retained_entry.py": 2,
    "tests/test_run_service_retained_gaps.py": 1,
    "tests/test_run_service_retained_gaps_two.py": 1,
    "tests/test_run_service_retained_recovery.py": 1,
    "tests/test_run_service_retained_seal.py": 3,
}
CRASH = "tests/test_run_service_crash_matrix.py"
WANT_CRASH_LITERALS = {"94826fc0": 10, "df48a55d": 5, "106ffe0c": 5}
FORBIDDEN = ("tests/test_run_service_retained.py", "tests/test_run_service_terminal.py",
             "tests/test_demo3_run_request.py")
CONSTANT_CAUSES = ("evaluators run", "digest chain", "R64-01 re-point")
LOGIC = "logic (R64-02)"
ALL_CAUSES = CONSTANT_CAUSES + (LOGIC, "unattributed")
N_PATHS = ("tests/test_run_service_entry.py", "tests/test_run_service_entry_sources.py",
           "tests/test_run_service_replay.py", "tests/test_run_service_resume.py")
EDIT_KEYS = ("path", "line", "old", "new", "constant", "literal", "cause")


def blob(path):
    done = subprocess.run(["git", f"--git-dir={ROOT / '.git'}", "--no-replace-objects",
                           "cat-file", "blob", f"{E63}:{path}"], capture_output=True)
    return done.stdout if done.returncode == 0 else None


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dump(obj):
    return (json.dumps(obj, indent=2, sort_keys=True) + "\n").encode("utf-8")


def carried():
    text = R6302.read_bytes().decode("utf-8")
    section = text.split("## R63-02 carried red list (98 nodes)", 1)[1].split("\n## ", 1)[0]
    nodes = [ln.strip()[3:-1] for ln in section.split("\n")
             if ln.strip().startswith("- `") and ln.strip().endswith("`")]
    joined = ("\n".join(nodes) + "\n").encode("utf-8")
    if len(nodes) != 98 or sha(joined) != R6302_SHA:
        raise SystemExit(f"R63-02 list does not reproduce: {len(nodes)} {sha(joined)}")
    return nodes


def regen():
    return json.loads((OUT / "regen.json").read_bytes().decode("utf-8"))


def draft():
    report = regen()
    if report["start_commit"] != E63:
        raise SystemExit("regen.json is not at E63")
    unattributed = []
    questions = []
    for qid in IDS:
        q = {"id": qid, "kind": KINDS[qid], "path": PATHS[qid], "nodes": [], "turns_red": [],
             "whole": None, "edits": []}
        for path, w in sorted(report["whole"].items()):
            if w["id"] == qid:
                q["whole"] = {"path": path, "old_sha256": w["old_sha256"],
                              "old_length": w["old_length"], "new_sha256": w["new_sha256"],
                              "new_length": w["new_length"]}
        for s in report["sites"]:
            if s["id"] != qid:
                continue
            edit = {k: s[k] for k in EDIT_KEYS}
            if edit["cause"] not in CONSTANT_CAUSES:
                unattributed.append(f"{qid} {s['path']}:{s['line']} cause {s['cause']!r}")
                edit["cause"] = "unattributed"
            q["edits"].append(edit)
        q["edits"].sort(key=lambda e: (e["path"], e["line"]))
        if qid == "P01":
            q["nodes"] = list(P01_NODES)
        elif KINDS[qid] == "node":
            q["nodes"] = [N_NODES[qid]]
        questions.append(q)
    DRAFT.write_bytes(dump({"version": 1, "start_commit": E63, "questions": questions}))
    print("DRAFT", DRAFT, sha(DRAFT.read_bytes()))
    print("UNATTRIBUTED", len(unattributed))
    for u in unattributed:
        print("  UNATTRIBUTED_EDIT", u)


def check(path):
    raw = Path(path).read_bytes()
    bad = []
    if b"\r" in raw:
        bad.append("CR in the table")
    doc = json.loads(raw.decode("utf-8"))
    if raw != dump(doc):
        bad.append("not in json.dumps(indent=2, sort_keys=True) + LF form")
    if doc.get("version") != 1 or doc.get("start_commit") != E63:
        bad.append("version/start_commit")
    qs = doc["questions"]
    if [q["id"] for q in qs] != IDS:
        bad.append("ids not the 22 in order")
    report = regen()
    regen_sites = {(s["path"], s["line"]): s for s in report["sites"]}
    starts = {}
    const_edits, logic_edits, unattributed, ranges = [], [], [], {}
    lit_counts = {}
    whole_n = 0
    for q in qs:
        qid = q["id"]
        if q.get("kind") != KINDS[qid]:
            bad.append(f"{qid} kind")
        for key in ("path", "nodes", "turns_red", "whole", "edits"):
            if key not in q:
                bad.append(f"{qid} lacks {key}")
        w = q["whole"]
        if w is not None:
            whole_n += 1
            start = blob(w["path"])
            want_old = (None, None) if start is None else (sha(start), len(start))
            if (w["old_sha256"], w["old_length"]) != want_old:
                bad.append(f"{qid} whole old is not E63")
            out = (OUT / w["path"]).read_bytes()
            if (w["new_sha256"], w["new_length"]) != (sha(out), len(out)):
                bad.append(f"{qid} whole new is not the regenerated file")
            if w["new_sha256"] == w["old_sha256"]:
                print(f"NOOP {qid} {w['path']}:whole")
                bad.append(f"{qid} no-op whole")
        if KINDS[qid] == "packet" and (q["edits"] or w is not None):
            bad.append("P01 carries edits")
        for e in q["edits"]:
            if sorted(e) != sorted(EDIT_KEYS):
                bad.append(f"{qid} edit keys {sorted(e)}")
                continue
            p, ln = e["path"], e["line"]
            if p.startswith("docs/demo3/") or p in FORBIDDEN:
                bad.append(f"{qid} touches forbidden {p}")
            if not (isinstance(ln, int) and not isinstance(ln, bool) and ln > 0):
                bad.append(f"{qid} line {ln!r}")
                continue
            if e["new"] == e["old"]:
                print(f"NOOP {qid} {p}:{ln}")
                bad.append(f"{qid} no-op {p}:{ln}")
            if e["cause"] not in ALL_CAUSES:
                bad.append(f"{qid} cause {e['cause']!r}")
            if e["cause"] == "unattributed":
                unattributed.append(f"{qid} {p}:{ln}")
            if p not in starts:
                starts[p] = blob(p)
            if starts[p] is None:
                bad.append(f"{qid} {p} absent at E63")
                continue
            lines = starts[p].decode("utf-8").split("\n")
            n = e["old"].count("\n") + 1
            if "\n".join(lines[ln - 1:ln - 1 + n]) != e["old"]:
                bad.append(f"{qid} {p}:{ln} old is not at its line at E63")
            ranges.setdefault(p, []).append((ln, ln + n - 1, qid))
            if e["literal"] is not None:
                lit_counts[(p, e["literal"])] = lit_counts.get((p, e["literal"]), 0) + 1
            if KINDS[qid] == "node":
                if e["cause"] != LOGIC or e["literal"] is not None or p not in N_PATHS:
                    bad.append(f"{qid} {p}:{ln} is not a logic edit on an N path")
                logic_edits.append(e)
            else:
                if e["cause"] == LOGIC:
                    bad.append(f"{qid} file edit with the logic cause")
                s = regen_sites.get((p, ln))
                if s is None or s["id"] != qid or any(s[k] != e[k] for k in
                                                     ("old", "new", "constant", "literal")):
                    bad.append(f"{qid} {p}:{ln} is not the regen.json site (copied, not typed)")
                const_edits.append(e)
    for p, rs in ranges.items():
        rs.sort()
        for (a0, a1, qa), (b0, _b1, qb) in zip(rs, rs[1:]):
            if b0 <= a1:
                bad.append(f"{p}: ranges overlap {qa} {a0}-{a1} / {qb} {b0}")
    for (p, lit), n in sorted(lit_counts.items()):
        have = starts[p].decode("utf-8").count(lit)
        if have != n:
            bad.append(f"{p} literal {lit[:8]} occurs {have} at E63, table has {n}")
    per_file = {}
    for e in const_edits:
        per_file[e["path"]] = per_file.get(e["path"], 0) + 1
    if per_file != WANT_COUNTS:
        bad.append(f"per-file counts {per_file} != research {WANT_COUNTS}")
    crash = {lit[:8]: n for (p, lit), n in lit_counts.items() if p == CRASH}
    for lit, n in WANT_CRASH_LITERALS.items():
        if crash.get(lit) != n:
            bad.append(f"crash literal {lit} count {crash.get(lit)} != {n}")
    repoints = [e for e in const_edits if e["cause"] == "R64-01 re-point"]
    if len(repoints) != 1 or repoints[0]["literal"] is not None:
        bad.append("re-point count/literal")
    if len(regen_sites) != len(const_edits):
        bad.append(f"{len(regen_sites)} regen sites, {len(const_edits)} table constant edits")
    positions = {(e["path"], e["line"]) for e in const_edits}
    print(f"EDITS {len(const_edits)} FILES {len(per_file)} WHOLE {whole_n} "
          f"POSITIONS {len(positions)}")
    print("CRASH_LITERALS", " ".join(f"{k} {crash.get(k)}" for k in WANT_CRASH_LITERALS))
    print("NEDITS", len(logic_edits))
    print("UNATTRIBUTED", len(unattributed))
    for u in unattributed:
        print("  UNATTRIBUTED_EDIT", u)
    for b in bad:
        print("PROBLEM", b)
    print("CHECK", "PASS" if not bad else "FAIL")
    return 0 if not bad else 1


def outcomes(path):
    """{node id: PASSED|FAILED|ERROR} from a `-rA` short summary."""
    found = {}
    for ln in path.read_bytes().decode("utf-8", errors="replace").split("\n"):
        m = re.match(r"^(PASSED|FAILED|ERROR) (\S+)", ln.rstrip("\r"))
        if m:
            node = m.group(2)
            if m.group(1) == "ERROR" or node not in found:
                found[node] = m.group(1)
    return found


GOLDENS_NODE = "tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run"


def hayes_line(path):
    for ln in path.read_bytes().decode("utf-8", errors="replace").split("\n"):
        if ln.startswith("HAYES_VERIFY_FILE "):
            return ln.rstrip("\r")
    return "ABSENT"


def precondition_line(path):
    text = path.read_bytes().decode("utf-8", errors="replace")
    block = text.split("ERROR at setup of test_committed_goldens_equal_a_fresh_run", 1)
    if len(block) < 2:
        return "not found"
    for ln in block[1].split("\n"):
        if ln.startswith("E   "):
            return ln[1:].strip().replace("`", "'")
    return "not found"


def summary_line(path):
    lines = [x for x in path.read_bytes().decode("utf-8", errors="replace").split("\n")
             if x.strip()]
    return lines[-1].strip()


def final():
    doc = json.loads(DRAFT.read_bytes().decode("utf-8"))
    n_doc = json.loads(N_EDITS.read_bytes().decode("utf-8"))
    a, b = outcomes(PROBE_A), outcomes(PROBE_B)
    nodes98 = carried()
    passed_a = {n for n, s in a.items() if s == "PASSED"}
    by_id = {q["id"]: q for q in doc["questions"]}
    resume = [n for n in nodes98 if n.startswith("tests/test_run_service_resume.py::")]
    for qid in IDS[:14]:
        q = by_id[qid]
        if qid == "W01":
            want = W01_RESEARCH + resume
        elif qid == "W02":
            want = W02_RESEARCH
        else:
            want = [n for n in nodes98 if n.split("::")[0] == PATHS[qid]
                    and n not in N_NODES.values()]
        q["nodes"] = sorted(n for n in want if n in passed_a)
        q["turns_red"] = [N_NODES["N07"]] if qid in ("W01", "W03") else []
    for qid in IDS[15:]:
        by_id[qid]["edits"] = sorted(n_doc[qid], key=lambda e: (e["path"], e["line"]))
    FINAL.write_bytes(dump(doc))
    print("FINAL", FINAL, len(FINAL.read_bytes()), sha(FINAL.read_bytes()))
    PROBE_MD.write_bytes(probe_md(doc, n_doc, a, b, nodes98).encode("utf-8"))
    print("PROBE", PROBE_MD, len(PROBE_MD.read_bytes()), sha(PROBE_MD.read_bytes()))


def probe_md(doc, n_doc, a, b, nodes98):
    facts = json.loads((SCRATCH / "64-04-clone-facts.json").read_bytes().decode("utf-8"))
    measured = json.loads((SCRATCH / "64-04-n-measured.json").read_bytes().decode("utf-8"))
    by_id = {q["id"]: q for q in doc["questions"]}
    clears = {}
    for q in doc["questions"]:
        for n in q["nodes"]:
            clears.setdefault(n, []).append(q["id"])
    artifacts = [
        "tests/test_run_service_retained.py::test_verify_returns_the_set_view",
        "tests/test_run_service_retained_gaps.py::"
        "test_a_retained_response_with_a_forged_method_is_refused",
    ]
    by_construction = ("tests/test_ems_v2_output_regen.py::"
                       "test_every_admitted_output_equals_a_fresh_regeneration")
    out = []
    w = out.append
    w("# Phase 64 -- WOUT off-tree probe record (64-04)")
    w("")
    w("**Status.** Agent-written by the 64-04 executor. Every figure below was measured OFF-TREE, in the scratch")
    w("clone, and this record rules on nothing: it is input for the packet (64-05) and the developer's")
    w("checkpoint (64-06). No candidate, rewrite or probe file was written into the real tree. Off-tree reds")
    w("are never classified as outcomes without a real-tree run (64-RESEARCH.md Pitfall 7); the real-tree")
    w("runs of 64-07 and the full suite decide outcomes.")
    w("")
    w("## Clone")
    w("")
    w(f"- Made with `git clone -c core.autocrlf=false --no-hardlinks <repo root> \"$SCRATCH/64-04-clone\"`.")
    w(f"- Clone HEAD: `{facts['clone_head']}` (= PLAN_BASE `{facts['plan_base']}`): {facts['clone_head'] == facts['plan_base']}.")
    w(f"- Candidate paths in the clone equal to their E63 bytes before any edit: {facts['candidates_equal_e63']}"
      f" ({facts['candidate_count']} paths).")
    w(f"- Wrapper line in probe A: `{hayes_line(PROBE_A)}`.")
    w(f"- Wrapper line in probe B: `{hayes_line(PROBE_B)}`.")
    w("- Probe A tree: every W edit of the draft applied with REGEN's `apply_edits` over the E63 bytes; W01")
    w("  and W02 written from `64-04-out`. Probe B tree: the same plus every N edit of `64-WOUT-EDITS.json`.")
    w("")
    w("## Summary lines")
    w("")
    w(f"- Probe A (all W): `{summary_line(PROBE_A)}`")
    w(f"- Probe B (all W + all N): `{summary_line(PROBE_B)}`")
    w("")
    w("## Reds")
    w("")
    for label, res in (("A", a), ("B", b)):
        reds = sorted(n for n, s in res.items() if s != "PASSED")
        w(f"Probe {label}, every red ({len(reds)}):")
        w("")
        for n in reds:
            if n in artifacts:
                tag = "clone artifact (Pitfall 7), not an outcome"
            elif n == GOLDENS_NODE:
                tag = ("FINDING: outside the expected set and not a named artifact. Its setup raises "
                       f"`{precondition_line(PROBE_A if label == 'A' else PROBE_B)}`, the same "
                       "no-EMS-sibling precondition as the Pitfall 7 artifact `test_verify_returns_"
                       "the_set_view`; it reads no W candidate (it reproduces "
                       "`docs/demo3/FIXTURE_RUN_PACKAGE.json`, which no edit touches). Off-tree only;"
                       " not re-run in the real tree by this plan, and not an outcome")
            elif n == by_construction:
                tag = "off-tree by construction (the clone holds edits but no 64-WOUT-RULINGS.md), not an outcome"
            elif n in P01_NODES:
                tag = "P01 packet node (R63-04 / P1), expected red"
            elif n in N_NODES.values():
                tag = "R64-02 node " + [q for q, x in N_NODES.items() if x == n][0]
            elif n in nodes98:
                tag = "R63-02 carried node"
            else:
                tag = "FINDING: outside the expected set"
            w(f"- `{res[n]} {n}` -- {tag}")
        w("")
    w("## REGEN nodes (`tests/test_ems_v2_output_regen.py`)")
    w("")
    w("`test_every_admitted_output_equals_a_fresh_regeneration` is red in both probes by construction: the")
    w("clone carries the edits but no `64-WOUT-RULINGS.md`, so its admitted set is empty and every edited")
    w("candidate differs from its E63 bytes. Every other REGEN node, including")
    w("`test_the_regeneration_does_not_depend_on_the_helper_modules_edits` over the edited helper modules")
    w("(its child asserts `hayes_verify` resolves under the clone's `src`), is measured here:")
    w("")
    w("| REGEN node | Probe A | Probe B |")
    w("|---|---|---|")
    for n in sorted(x for x in set(a) | set(b) if x.startswith("tests/test_ems_v2_output_regen.py::")):
        w(f"| `{n.split('::', 1)[1]}` | {a.get(n, 'NOT RUN')} | {b.get(n, 'NOT RUN')} |")
    w("")
    w("## Per-node table")
    w("")
    w("The 98 R63-02 carried nodes, the 7 R64-02 nodes and the 2 P01 nodes. \"Cleared by\" lists the questions")
    w("whose `nodes` name the node (a node cleared only by a coupled set is named under each member).")
    w("")
    w("| Node | Probe A | Probe B | Cleared by |")
    w("|---|---|---|---|")
    listed = list(nodes98) + [N_NODES["N07"]] + P01_NODES
    for n in listed:
        w(f"| `{n}` | {a.get(n, 'NOT RUN')} | {b.get(n, 'NOT RUN')} | {', '.join(clears.get(n, [])) or '--'} |")
    w("")
    w("## R64-02: measured N outcomes and the proposed rewrites")
    w("")
    w("Each rewrite is a PROPOSAL for the developer's ruling (R64-02, R64-06), not a decision. Every expected")
    w("value in a rewrite was read from the code path in the clone (scenario run, value read), never from an")
    w("assertion message. The diff sha256 is the sha256 of the UTF-8 bytes of the unified diff (difflib,")
    w("3 lines of context, `a/`/`b/` headers) of the file's E63 bytes against the E63 bytes with only that")
    w("question's edits applied: the fenced text below plus one final LF.")
    w("")
    for qid in IDS[15:]:
        m = measured[qid]
        w(f"### {qid} -- `{N_NODES[qid]}`")
        w("")
        w(f"- Probe A (all W, no rewrite): {a.get(N_NODES[qid], 'NOT RUN')}. Probe B (with the rewrite): {b.get(N_NODES[qid], 'NOT RUN')}.")
        for line in m["facts"]:
            w(f"- {line}")
        w(f"- Edits: {len(by_id[qid]['edits'])}, at lines "
          f"{', '.join(str(e['line']) for e in by_id[qid]['edits'])} of `{PATHS[qid]}` (E63).")
        w(f"- Diff sha256: `{m['diff_sha256']}` ({m['diff_length']} B).")
        w("")
        w("```diff")
        w(m["diff"].rstrip("\n"))
        w("```")
        w("")
    w("## Attribution flags (D64-06, to be put to the developer)")
    w("")
    un = [(q["id"], e) for q in doc["questions"] for e in q["edits"] if e["cause"] == "unattributed"]
    if un:
        for qid, e in un:
            w(f"- {qid} `{e['path']}:{e['line']}` ({e['constant']})")
    else:
        w("None: every constant edit's cause was assigned from regen.json (`evaluators run` 2, `digest chain`")
        w("46, `R64-01 re-point` 1); the two whole files are the clean run's outputs (`evaluators run`).")
    w("")
    w("## Coupling not measured here")
    w("")
    w("The probes apply every W edit together. Partial acceptance was not measured: per 64-RESEARCH.md §")
    w("Coupling, accepting W02 without W01/W03/W04 turns `tests/test_run_service_replay.py::")
    w("test_the_terminal_golden_is_independently_consistent` red, and the resume and retained_gaps nodes")
    w("clear only with the package golden (W01 with the W03 re-point).")
    w("")
    w("## EXPECTED_COUNTS*.json")
    w("")
    w("Measured unchanged: no carried node reads them. Research's derivation (64-RESEARCH.md § Per-file map):")
    w("the only run-service readers, `tests/test_run_service_authorization.py:76` and")
    w("`tests/test_run_service_request.py:85`, are green and read `EXPECTED_COUNTS_POST_CRITERIA.json` as an")
    w("input, not as an output of the run; REGEN produces no candidate for any `EXPECTED_*` file.")
    w("")
    return "\n".join(out)


def validate(path):
    raw = Path(path).read_bytes()
    check64 = runpy.run_path(str(ROOT / PH64 / "64-DISPATCH-CHECK.py.txt"), run_name="check64")
    e63 = {p: blob(p) for p in check64["CONTENT_PATHS"]}
    table, findings = check64["parse_table"](raw.decode("utf-8"), e63)
    print("CHECK64_PARSE", "TABLE" if table is not None else "NONE", "FINDINGS", len(findings))
    for f in findings:
        print("  D11.edits_parse", f)
    sys.path.insert(0, str(ROOT / "src"))
    sys.path.insert(0, str(ROOT / "tests"))
    import aa4_suite_netblock
    aa4_suite_netblock.install_network_block()
    import test_ems_v2_output_regen as regen_mod
    regen_table = regen_mod.edits_table(raw)
    applied = 0
    bad = []
    for qid in IDS:
        for p in sorted({e["path"] for e in regen_table[qid]["edits"]}):
            try:
                regen_mod.apply_edits(regen_mod.start_bytes(p),
                                      [e for e in regen_table[qid]["edits"] if e["path"] == p])
                applied += 1
            except regen_mod.SiteMismatch as exc:
                bad.append(f"{qid} {p}: {exc}")
    every = {}
    for qid in IDS:
        for e in regen_table[qid]["edits"]:
            every.setdefault(e["path"], []).append(e)
    for p, es in sorted(every.items()):
        try:
            regen_mod.apply_edits(regen_mod.start_bytes(p), es)
        except regen_mod.SiteMismatch as exc:
            bad.append(f"all ids {p}: {exc}")
    print("REGEN_APPLY per-id path applications", applied, "all-ids paths", len(every),
          "problems", len(bad))
    for x in bad:
        print("  ", x)
    ok = table is not None and not findings and not bad
    print("VALIDATE", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    mode = sys.argv[1:2]
    if mode == ["--draft"]:
        draft()
    elif mode == ["--check-only"]:
        sys.exit(check(sys.argv[2]))
    elif mode == ["--final"]:
        final()
    elif mode == ["--validate"]:
        sys.exit(validate(sys.argv[2]))
    else:
        print(__doc__)
        sys.exit(2)
````

`64-04-run.py`, sha256 `5da3468d8737273264ffa1d768c69fc4f4eb9ce7a36f9997af8b9b3bffbb3d7c` (1604 B):

````python
"""Scratch (64-04): off-tree pytest wrapper for the scratch clone.

Run as `./.venv/Scripts/python.exe <SCRATCH>/64-04-run.py <nodes or files>...` with the clone as
cwd. Puts the clone's `src`, root and `tests` first on sys.path, prints `HAYES_VERIFY_FILE <path>`
(refuses unless it is inside the clone), then calls pytest.main with
`-q -rA -p tests.aa4_suite_netblock` and the node list. Node arguments may also come from a file
named by `@<path>` (one node per line).
"""

import os
import sys
from pathlib import Path

CLONE = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/"
             "90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64/64-04-clone").resolve()
if Path(os.getcwd()).resolve() != CLONE:
    raise SystemExit(f"cwd {os.getcwd()} is not the clone {CLONE}")
for entry in (CLONE / "tests", CLONE, CLONE / "src"):
    sys.path.insert(0, str(entry))
for name in [m for m in sys.modules if m == "hayes_verify" or m.startswith("hayes_verify.")]:
    del sys.modules[name]
import hayes_verify  # noqa: E402

where = Path(hayes_verify.__file__).resolve()
print("HAYES_VERIFY_FILE", where, flush=True)
if CLONE not in where.parents:
    raise SystemExit("hayes_verify is not imported from the clone")
import pytest  # noqa: E402

arguments = []
for argument in sys.argv[1:]:
    if argument.startswith("@"):
        text = Path(argument[1:]).read_bytes().decode("utf-8")
        arguments.extend(x.strip() for x in text.split("\n") if x.strip())
    else:
        arguments.append(argument)
sys.exit(pytest.main(["-q", "-rA", "-p", "tests.aa4_suite_netblock", *arguments]))
````

## Deviations from Plan

1. **[Finding, reported per Task 2 acceptance; not a STOP]**
   `tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run` errors in both probes. It is
   neither of the two named clone artifacts. Its error is the same no-EMS-sibling `ApplicabilityPreconditionError`, and
   it reads no candidate. It is recorded in the probe record as off-tree only. No real-tree re-run was made, because the
   plan has none and an agent command must not name the EMS clone.
2. **[Agent design] N02..N05 anchors.** The four params share one body, and disjoint ranges are required. So each
   rewrite is a branch after its own anchor line (213/214/215/216), plus its PLANT_DIGESTS package line. Any subset
   applies, and each stands alone. The developer sees four similar blocks. That is the cost of per-param rulings over
   one function.
3. **[Agent choice] N07 plant.** `one_control_missing` is an existing `UNBOUND_SETS` member of `entry_sources`, and it
   needs no import. `seam_stamped` and `miscited_not_applicable` also measured FAILED; the probe record lists them as
   alternatives. The miscite-seals FINDING is flagged for the developer.
4. **[Agent reading] `nodes` assignment.** See the frontmatter `decisions`. `turns_red` names N07 under W01 and W03 only,
   as the plan says. Partial-acceptance coupling reds were not measured; the probe record says so.
5. **Extra scratch scripts.** The plan's file lists did not name `64-04-clone.py`, `64-04-measure.py` or
   `64-04-nbuild.py`, but the plan's actions require their work. The `64-04-` prefix is kept, and their hashes are
   above.
6. **Duplicate node runs.** The replay file and its carried nodes were both in the node list, so some replay nodes ran
   twice. That inflates `11 failed` (N06 twice) and the passed count. Outcomes are per node id.
7. **Task 3 verify order.** The one-liner needs this SUMMARY committed (it reads `HEAD~1`, the hash grep and the after
   snapshots). Its pre-SUMMARY parts are above; the verbatim run is in the hand-off.
8. **No `$SCRATCH`-in-Python substitution was needed.** No verify one-liner of this plan embeds `$SCRATCH` inside a
   Python string.

No STOP condition arose:
- no edit outside the permitted paths;
- no CHECK64 problem;
- no value the code cannot produce;
- no N node without a passing purpose-keeping rewrite;
- no N/W overlap.

## Known Stubs

None.

## Threat Flags

None. The two records are planning data. No src, schema or network surface is added.

## Self-Check: PASSED

- `64-WOUT-EDITS.json`: FOUND at C64-4 `b31009fc0e` (sha256 `9a2ffda6...feb68`).
- `64-WOUT-PROBE.md`: FOUND at C64-4 `b31009fc0e` (sha256 `164a9ed0...4d7d0`).
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched by this plan.
