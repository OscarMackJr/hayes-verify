---
phase: 64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite
plan: 05
subsystem: planning records (WOUT-01 review packet)
tags: [review-packet, D64-04, D64-06, R64-01, R64-02, R64-03, R64-04, R64-06]
requires: [64-01, 64-02, 64-03, 64-04]
provides: [64-WOUT-PACKET.md (C64-5)]
affects: [64-06, 64-07]
tech-stack:
  added: []
  patterns: [packet rendered by script from committed records, render-equality self-check, in-memory negative controls, answered-record rehearsal of CHECK64 leg_d11]
key-files:
  created:
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-PACKET.md
    - .planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-05-SUMMARY.md
  modified: []
requirements: [WOUT-01]
decisions:
  - "Agent pick, not a ruling: the packet recommends Accept for W01..W14, Keep old for P01, and Rewrite for N01 and N06. It recommends nothing for N02..N05 (the test name still says masked) or for N07 (the miscite question belongs to the developer)."
  - "Agent pick, not a ruling: the headers (12 characters at most) and the question wording."
  - "Agent reading, not a ruling: the P01 'after' lines are rendered by code_figure_lines at 168af35e22 (this plan's PLAN_BASE)."
  - "Agent reading, not a ruling: the W01 and W02 new bytes are read from $SCRATCH/64-04-out after a sha256-and-length check against the committed table, because the table records only their digests."
metrics:
  completed: 2026-11-24
  tasks: 2
  files: 2
---

# Phase 64 Plan 05: the WOUT-01 review packet -- Summary

**Result.** The WOUT-01 review packet was rendered by script from the committed edits table, the probe record and the
E63 bytes, and committed alone as C64-5 `a3231e38235d83f86cc589409af642d21de0c6be`. It holds 22 sections in the fixed
order, each starting with its `Attribution flags:` line, and all 22 read `none`.

**Checks.**
- The renderer's `--check` printed `PACKET OK 22`.
- Its `--self-test` printed `NEGATIVE CONTROLS 3/3`.
- CHECK64 `--end HEAD` reads PROBLEMS 0.
- The in-memory answered-record rehearsal of CHECK64's full `leg_d11` gave 0 D11.question and 0 D11.label problems in
  every answered case. Its two non-vacuity mutants were each caught.

No question was asked and no answer was recorded.

## Dispatch

This is an executor plan, governed by `.planning/v6.5-DISPATCH-RULE.md`.
- P0 `065d493be482a22c505c8203153b5ad3bcedc119`; `git rev-list HEAD | grep -cx "$P0"` printed 1.
- PLAN_BASE `168af35e22cd86c750d8b46a3e9e0ac3cb39576b`. At PLAN_BASE: porcelain 268, `-uall` 292, diff sha256
  `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`. These equal the dispatch figures.
- Paths written in the tree: `64-WOUT-PACKET.md` and this SUMMARY. Nothing else.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not touched. No gsd-sdk `state.*`, `roadmap.*`, `requirements.*` or
  `phase.*` helper was called.

## The packet

`.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-PACKET.md`: 165684 B,
sha256 `ee3c9a83becf05b28dc63ab8a020f387164b7cd5739b28c3d46414a838f04e99`, UTF-8, LF only. It holds, in order:
- the status paragraph;
- `## Facts that hold for every section`;
- `## Call plan`, with six batches;
- one `## <ID> -- <path or node>` section per question.

Each section holds, in this order:
1. the flag line;
2. N07 only: the miscite finding;
3. the coupling line;
4. W01, W03 and W09 only: the R64-01 or R64-04 statement;
5. the value table;
6. the counts and the node list;
7. N sections only: the quoted probe bullets;
8. P01 only: the before/after lines;
9. W01 only: the full new JSON;
10. the full diff and its `Diff sha256:`;
11. the machine-read `- Header:`, `- Question:`, `- Option k label/description:` and `- Recommendation basis (agent,
    not a ruling):` lines.

Per question: its batch, header, `- Question: ` text length in characters, and the line after its flag line. All 22
flag lines read `Attribution flags: none`, because the committed table has 0 `unattributed` edits.

| Id | Batch | Header | Question length | Labels offered (in order) | Line after the flag line |
|---|---|---|---|---|---|
| W01 | 1 | `W01 golden` | 542 | Accept (Recommended) / Keep old / Stop | Coupling |
| W02 | 1 | `W02 terminal` | 456 | Accept (Recommended) / Keep old / Stop | Coupling |
| W03 | 1 | `W03 entry` | 556 | Accept (Recommended) / Keep old / Stop | Coupling |
| W04 | 1 | `W04 replay` | 378 | Accept (Recommended) / Keep old / Stop | Coupling |
| W05 | 2 | `W05 resume` | 346 | Accept (Recommended) / Keep old / Stop | Coupling |
| W06 | 2 | `W06 gaps` | 367 | Accept (Recommended) / Keep old / Stop | Coupling |
| W07 | 2 | `W07 crash` | 412 | Accept (Recommended) / Keep old / Stop | Coupling |
| W08 | 2 | `W08 seal` | 323 | Accept (Recommended) / Keep old / Stop | Coupling |
| W09 | 3 | `W09 command` | 436 | Accept (Recommended) / Keep old / Stop | Coupling (R64-04 bound in the section and in the question) |
| W10 | 3 | `W10 recovery` | 326 | Accept (Recommended) / Keep old / Stop | Coupling |
| W11 | 3 | `W11 r-entry` | 324 | Accept (Recommended) / Keep old / Stop | Coupling |
| W12 | 3 | `W12 dup` | 318 | Accept (Recommended) / Keep old / Stop | Coupling |
| W13 | 4 | `W13 ledger` | 314 | Accept (Recommended) / Keep old / Stop | Coupling |
| W14 | 4 | `W14 gaps-two` | 325 | Accept (Recommended) / Keep old / Stop | Coupling |
| P01 | 4 | `P01 packet` | 462 | Keep old (Recommended) / Stop | Coupling |
| N01 | 4 | `N01 clean` | 594 | Rewrite (Recommended) / Keep red / Stop | Coupling |
| N02 | 5 | `N02 platform` | 850 | Rewrite / Keep red / Stop | Coupling |
| N03 | 5 | `N03 repo` | 853 | Rewrite / Keep red / Stop | Coupling |
| N04 | 5 | `N04 first` | 845 | Rewrite / Keep red / Stop | Coupling |
| N05 | 5 | `N05 min99` | 847 | Rewrite / Keep red / Stop | Coupling |
| N06 | 6 | `N06 replay` | 600 | Rewrite (Recommended) / Keep red / Stop | Coupling |
| N07 | 6 | `N07 miscite` | 758 | Rewrite / Keep red / Stop | **the miscite finding** (64-04, not a ruling) |

Batches: B1 = W01..W04; B2 = W05..W08; B3 = W09..W12; B4 = W13, W14, P01, N01; B5 = N02..N05; B6 = N06, N07.
Shape: `[4, 4, 4, 4, 4, 2]`.

**Question length.** The longest question is 853 characters (N03). The N02..N05 questions name the full
parametrised node id, about 150 characters, as 64-05 Task 1 requires ("names the file or node"). The 50-XF packet put
questions of over 1500 characters through AskUserQuestion. The plan sets no length limit, so no split form was
invented.

**What the packet states, as the plan requires.**
- R64-01: `docs/demo3/FIXTURE_RUN_PACKAGE.json` stays byte-unchanged, and the `PACKAGE_GOLDEN_PATH` re-point is ruled
  with W03. This is stated in the Facts section and in the W01 and W03 sections and their questions.
- R64-04: the W09 section and question say "Accept admits exactly these 5 constant lines, in one apply commit; any
  other change to the file stays a stop".
- R64-03: P01 offers Keep old / Stop only, and states that Accept is not offered. It shows the closed packet lines
  `55-REVIEW-PACKET.md:28-29` (`@25030a9006`) against the `code_figure_lines` render (`@970ce0fdc8`).
- R64-06: each N `Rewrite` description quotes "the rewrite in packet section <ID>, diff sha256 <64 hex>" and states
  that the selection is the test-logic ruling for exactly that diff.
- Status: no agent rules; "(Recommended)" marks the agent's recommendation, and selecting it is the developer's act;
  the checkpoint is never auto-approvable; `workflow.auto_advance` does not apply; D64-05 pause; D64-07 one commit
  per ruling batch.
- Facts computed by the renderer, not typed:
  - only `controls` differs between the E63 package golden and the regenerated package;
  - `1544dc19` appears in neither regenerated output;
  - no edit touches `docs/demo3/`;
  - the 12 "pre-registered at planning" provenance lines at E63 in the edited files.
- Facts quoted from the probe record: the `EXPECTED_COUNTS*.json` paragraph and the probe summary lines.
- **Finding 1 (orchestrator's, attributed as such).** `tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run`
  is listed with the other clone artifacts, in Facts § Clone artifacts. It errored in both off-tree probes with the
  no-EMS-sibling `ApplicabilityPreconditionError`. The packet gives the orchestrator's real-tree measure at HEAD
  `168af35e22`, 2026-11-24 (`PASSED`, `1 passed in 37.43s`, PYTEST_EXIT=0), named as an orchestrator measure, not a
  ruling. The probe red is named a clone artifact, an off-tree measure.
- **Finding 2 (N07).** The first line after N07's flag line is the finding.
  - What it says:
    - the original miscite plant now seals SEALED on the 2.0.3 verify path, with the package equal to the golden;
    - whether a miscite sealing is acceptable is the developer's question;
    - the `one_control_missing` plant is an agent pick (64-04), not a ruling;
    - of the four unbound plants 64-04 measured, the three others all seal FAILED.
  - N07's question text says the same, in "Finding, not a ruling: ... Whether a miscite sealing is acceptable is
    yours to rule ... swaps the plant to one_control_missing (an agent pick)".
  - N07 carries no recommendation.

## Task 1 -- renderer, self-check, render

`$SCRATCH/64-05-render.py --render "$PH64/64-WOUT-PACKET.md"` printed `RENDERED ... 165684
ee3c9a83becf05b28dc63ab8a020f387164b7cd5739b28c3d46414a838f04e99`.

**Inputs.** All are read as bytes:
- `64-WOUT-EDITS.json` and `64-WOUT-PROBE.md` at HEAD, via `git cat-file`.
- The start bytes at the table's `start_commit` E63, through REGEN's `start_bytes`.
- Edits applied with REGEN's positional `apply_edits`.
- The closed packet at HEAD.
- The two whole-file outputs from `$SCRATCH/64-04-out`, each checked against the table's sha256 and length.
- The P01 render from `tests/v62_closing_packet.py::code_figure_lines`.

**Diffs.** They use 64-04's form: difflib, n=3, `a/`/`b/` headers, UTF-8. `--check` asserts that each N section's
recomputed diff sha256 equals the probe record's (`probe-sha`). So the N diff hashes are the ones 64-04 measured.

| Id | Diff sha256 |
|---|---|
| N01 | `bdf7a12ad43a02b04bf862ce50b73580f0fc44393782e7200bb5e13460502971` |
| N02 | `cc64ec1a8d580dc12c9dcb34fbfea77bfa10b4b744592864a5e18259cf6f21e9` |
| N03 | `ad685f62bbad1646794361b89bf1b8033721a3de7e0bca719ddba791a91fa703` |
| N04 | `cc6f7655d8fab34feea2110897a1937a972175e84b88ac7a129d71148d5d73dd` |
| N05 | `0f24bc10159be8f6f42531082af84491e145243e2ea4ad77c14777aebfd9c0a5` |
| N06 | `e44ff02be9761362387dc715d9f4454ac811e4cef92fa09fe3c2162b4265ad03` |
| N07 | `320119a5b6d52b9ef80ed378877d0277c0bcdd96d08fb877cc08f9c4776b1952` |

**What `--check` asserts.**
- The 22 ids appear once each, in order.
- Each section's first non-blank line is `Attribution flags: `, and its list equals, as a set, that id's `unattributed`
  edits in the committed table (`none` when empty). The Question line carries the count when it is non-zero.
- Each section has exactly one `- Header: ` of at most 12 characters and exactly one `- Question: `, with no double
  quote in it.
- Each section has 2 or 3 numbered label lines, paired with description lines. The normalised labels equal the id's
  closed set in order, and at most one label carries "(Recommended)". There is exactly one recommendation-basis line.
- Every `Diff sha256:` and fenced diff equals a recomputation.
- Each N Rewrite description quotes its section's full diff sha256.
- Each value-table row equals the row rendered from the table.
- W01 shows the full new JSON, and P01 shows both line pairs.
- The R64-01 statement is present.
- There is no CR.
- The packet equals a fresh render, byte for byte.

Problems are tagged. The self-test asserts that the specific tag fires.

**Task 1 verify**, run as written with the variables exported:

```
CHECK_EXIT=0
PACKET OK 22
SELF_CHECK_EXIT=0
NEGATIVE CONTROLS 3/3
22
22
22
NO_OUTPUT_TOUCHED
```

The three counts are: `^Attribution flags: ` lines, `^## [WPN][0-9][0-9] -- ` headings and `^- Question: ` lines.

`$SCRATCH/64-05-selfcheck.txt`:

```
BASELINE clean
NEG flag-below-coupling: REFUSED ['flag-first', 'render']
NEG unattributed-not-flagged: REFUSED ['flags', 'render', 'values']
POSITIVE flagged render: clean ['Attribution flags: tests/test_run_service_ledger.py:496']
NEG wrong-rewrite-sha: REFUSED ['render', 'rewrite-sha']
NEGATIVE CONTROLS 3/3
```

The negative controls:
- **flag-below-coupling.** W05's flag line is moved below its coupling line.
- **unattributed-not-flagged.** W13's only edit is set to `unattributed` in an in-memory copy of the table, and the
  packet is left unchanged.
- **wrong-rewrite-sha.** N03's Rewrite description quotes N02's sha256.

The positive control renders from the flagged in-memory table and passes `--check`. Its W13 flag line reads
`tests/test_run_service_ledger.py:496`. So the D64-06 flag path renders as well as refuses.

## Answered-record rehearsal (Ph 39 lesson)

`$SCRATCH/64-05-rehearse.py` runs entirely in memory:
- It loads CHECK64 by `runpy` and builds the facts with its own `load("HEAD")`.
- It replaces only the packet text (the file on disk, uncommitted at the time), the `64-WOUT-RULINGS.md` text and that
  record's single simulated touching commit, which descends from HEAD.
- It calls the full `leg_d11` with an empty `off` set and feeds each record to REGEN's `admitted_ids`.

The records are in the 64-01 § Common form: the packet's real question lines and its offered labels and descriptions,
byte-copied. It ran over the packet file that was then committed unchanged as C64-5 (sha256 `ee3c9a83...4f99`).

Output (`REH_EXIT=0`):

```
CASE a-mix: leg_d11 problems 0 (D11.question 0, D11.label 0); REGEN admitted ['N01', 'N02', 'N03', 'N04', 'N05', 'N06', 'W01', 'W03', 'W04', 'W05', 'W06', 'W07', 'W08', 'W09', 'W10', 'W11', 'W12', 'W13', 'W14']
REHEARSE OK a-mix
CASE b-first-offered: leg_d11 problems 0 (D11.question 0, D11.label 0); REGEN admitted ['N01', 'N02', 'N03', 'N04', 'N05', 'N06', 'N07', 'W01', 'W02', 'W03', 'W04', 'W05', 'W06', 'W07', 'W08', 'W09', 'W10', 'W11', 'W12', 'W13', 'W14']
REHEARSE OK b-first-offered
CASE c-second-offered: leg_d11 problems 0 (D11.question 0, D11.label 0); REGEN admitted []
REHEARSE OK c-second-offered
NEGATIVE d-question-altered: [D11.question] fired 1 CAUGHT
NEGATIVE e-label-outside: [D11.label] fired 1 CAUGHT
REHEARSALS 5/5
```

The cases:
- **a.** The 64-06 case (a) mix: W02 and P01 `Keep old`, N07 `Keep red`, the rest admitting, written as offered,
  including the " (Recommended)" suffix.
- **b.** Every id selects its first offered label.
- **c.** Every id selects its second offered label, which includes P01 `Stop`.

In all three, `leg_d11` gave 0 problems, including 0 D11.question and 0 D11.label, and REGEN's admitted set was the
expected one.

The non-vacuity mutants:
- **d.** The N07 question altered by one character: D11.question fired once.
- **e.** One `Keep old` selection changed to `Keep`: D11.label fired once.

## Task 2 -- C64-5, CHECK64, REGEN

**C64-5.** `a3231e38235d83f86cc589409af642d21de0c6be`, "docs(64-05): WOUT-01 review packet (D64-04, D64-06;
R64-01..04)". Its `git show --name-status --format= HEAD` is exactly:

```
A	.planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite/64-WOUT-PACKET.md
```

The committed blob's sha256 is `ee3c9a83becf05b28dc63ab8a020f387164b7cd5739b28c3d46414a838f04e99`, and its size is
165684 B. After the commit, `--check` over the committed packet still printed `PACKET OK 22`.

**CHECK64 `--end HEAD` after C64-5** (`$SCRATCH/64-05-end-c5.txt`), `END_EXIT=0`, last lines:

```
PLANS 28
INFO D11.complete not yet applicable
PROBLEMS 0
```

**REGEN.** `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py`
was run in the background, with no other pytest process running (`ps -W` count 0). The result was `PYTEST_EXIT=0`.
The admitted set is still empty, because no rulings record exists. The `refused: ... 64-03-refusal-probe` lines are
the expected output of `test_main_refuses_a_directory_inside_the_repository`. Tail of `$SCRATCH/64-05-regen-out.txt`:

```
refused: C:\temp\standars\hayes-verify\64-03-refusal-probe is inside the repository
refused: C:\temp\standars\hayes-verify\64-03-refusal-probe is inside the repository
=========================== short test summary info ===========================
PASSED tests/test_ems_v2_output_regen.py::test_two_regenerations_are_byte_identical
PASSED tests/test_ems_v2_output_regen.py::test_every_admitted_output_equals_a_fresh_regeneration
PASSED tests/test_ems_v2_output_regen.py::test_the_fresh_regeneration_check_is_load_bearing
PASSED tests/test_ems_v2_output_regen.py::test_the_site_check_accepts_any_subset_of_applied_edits
PASSED tests/test_ems_v2_output_regen.py::test_duplicate_site_lines_are_edited_by_position
PASSED tests/test_ems_v2_output_regen.py::test_the_admitted_set_is_read_from_an_answered_record
PASSED tests/test_ems_v2_output_regen.py::test_apply_refuses_an_edit_whose_old_line_is_not_at_its_line
PASSED tests/test_ems_v2_output_regen.py::test_the_site_table_excludes_the_same_literal_sites
PASSED tests/test_ems_v2_output_regen.py::test_the_generator_reads_no_site_constant
PASSED tests/test_ems_v2_output_regen.py::test_main_refuses_a_directory_inside_the_repository
PASSED tests/test_ems_v2_output_regen.py::test_the_generator_runs_offline_through_the_run_service
PASSED tests/test_ems_v2_output_regen.py::test_the_regeneration_does_not_depend_on_the_helper_modules_edits
12 passed in 41.97s
```

**Task 2 verify.** The one-liner reads `HEAD~1`, greps this SUMMARY for the render script's sha256 and compares the
after snapshots, so it can only run verbatim after this SUMMARY's commit. Its parts that can run before were run
above: C64-5 name-status, `END_EXIT=0`, `PROBLEMS 0` and `PYTEST_EXIT=0`. The verbatim run is reported in the
hand-off.

## Enforcing scratch scripts

`$SCRATCH/64-05-render.py` is cited by T-64-40 and T-64-43 and by the Task 2 acceptance criteria. Its sha256 is
`959c5887c24000b28d3b1252a1fdea9923ffb851623279519469700163542a7d` (43697 B). These are the bytes that rendered and
checked the committed packet:

`````python
"""Scratch (64-05): render and check the WOUT-01 review packet (D64-04, D64-06; R64-01..04, R64-06).

Usage (./.venv/Scripts/python.exe, cwd = repository root):
  64-05-render.py --render <packet>               write the packet (UTF-8, LF)
  64-05-render.py --check <packet>                the structural and recomputation checks; last line
                                                  `PACKET OK 22` or `PACKET PROBLEMS <n>`
  64-05-render.py --check <packet> --self-test    in-memory negative controls; last line
                                                  `NEGATIVE CONTROLS <k>/3`

Inputs, all read as bytes: the committed edits table and probe record at HEAD (`git show`), the start
bytes at the table's `start_commit` (E63), the closed packet `55-REVIEW-PACKET.md` at HEAD, the two
whole-file outputs from SCRATCH/64-04-out (each checked against the table's sha256 and length before
use), and the P01 render from `tests/v62_closing_packet.py::code_figure_lines(RENDER_COMMIT)`.
Edits are applied with REGEN's positional `apply_edits` (tests/test_ems_v2_output_regen.py).
Nothing is retyped: every value comes from those inputs. It rules on nothing.
"""

import copy
import difflib
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
SCRATCH = Path("C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/"
               "90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64")
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
EDITS_PATH = PH64 + "/64-WOUT-EDITS.json"
PROBE_PATH = PH64 + "/64-WOUT-PROBE.md"
CLOSED_PACKET = (".planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/"
                 "55-REVIEW-PACKET.md")
DEMO3_GOLDEN = "docs/demo3/FIXTURE_RUN_PACKAGE.json"
NEWGOLD = "docs/ems_v2/ems_v2_run_service_package_golden.json"
TERMINAL = "docs/run_service/TERMINAL_RECORD_GOLDEN.json"
OUT = SCRATCH / "64-04-out"
# The commit the P01 "after" render is taken from: 64-05's PLAN_BASE (HEAD at the start of Task 1).
RENDER_COMMIT = "168af35e22cd86c750d8b46a3e9e0ac3cb39576b"
GOLDENS_NODE = "tests/test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run"

IDS = [f"W{k:02d}" for k in range(1, 15)] + ["P01"] + [f"N{k:02d}" for k in range(1, 8)]
BATCHES = [IDS[0:4], IDS[4:8], IDS[8:12], IDS[12:16], IDS[16:20], IDS[20:22]]
CLOSED = {"file": ["Accept", "Keep old", "Stop"], "packet": ["Keep old", "Stop"],
          "node": ["Rewrite", "Keep red", "Stop"]}
REC = " (Recommended)"
HEADERS = {
    "W01": "W01 golden", "W02": "W02 terminal", "W03": "W03 entry", "W04": "W04 replay",
    "W05": "W05 resume", "W06": "W06 gaps", "W07": "W07 crash", "W08": "W08 seal",
    "W09": "W09 command", "W10": "W10 recovery", "W11": "W11 r-entry", "W12": "W12 dup",
    "W13": "W13 ledger", "W14": "W14 gaps-two", "P01": "P01 packet", "N01": "N01 clean",
    "N02": "N02 platform", "N03": "N03 repo", "N04": "N04 first", "N05": "N05 min99",
    "N06": "N06 replay", "N07": "N07 miscite",
}
# The agent's recommendation per id (an agent pick, not a ruling); None = no recommendation.
RECOMMEND = {**{q: "Accept" for q in IDS[:14]}, "P01": "Keep old", "N01": "Rewrite",
             "N02": None, "N03": None, "N04": None, "N05": None, "N06": "Rewrite", "N07": None}
R6404_BOUND = ("Accept admits exactly these 5 constant lines, in one apply commit; any other change "
               "to the file stays a stop")

# Coupling (64-RESEARCH.md § Coupling between files; 64-WOUT-PROBE.md § Coupling not measured here).
COUPLE = {
    "W01": "read only through the W03 re-point of PACKAGE_GOLDEN_PATH; W02 and W04 must match it; "
           "the W05 and W06 nodes clear only with it",
    "W02": "must match W01 and W04: test_the_terminal_golden_is_independently_consistent, green at "
           "HEAD, turns red if W02 is accepted without W01, W03 and W04",
    "W03": "its re-point makes the tests read W01; its terminal constants must match W02",
    "W04": "its constants must match W01 and W02 (the same replay test as W02)",
    "W05": "its 7 nodes clear only with W01 and the W03 re-point",
    "W06": "its fixture-only-run node clears only with W01 and the W03 re-point",
    "W07": "none across files named by research; its layer-2 values follow its layer-1 values, so "
           "the file is ruled whole",
    **{q: "none named by research" for q in ("W08", "W09", "W10", "W11", "W12", "W13", "W14")},
    "P01": "none",
    "N01": "measured only with every W applied (probe B); same file as W03, disjoint lines",
    **{q: "its negative control reads PACKAGE_GOLDEN_PATH (the W03 re-point to W01); measured only "
          "with every W applied (probe B); same function as the other three params, disjoint lines"
       for q in ("N02", "N03", "N04", "N05")},
    "N06": "measured only with every W applied (W01, W02 and W04 feed this file)",
    "N07": "turns red only with W01 and W03 accepted; measured only with every W applied (probe B)",
}
COUPLE_SOURCE = {
    **{q: " (64-RESEARCH.md § Coupling between files; partial acceptance was not measured "
          "off-tree, 64-WOUT-PROBE.md § Coupling not measured here)" for q in IDS[:6]},
    **{q: " (64-RESEARCH.md § Coupling between files)" for q in IDS[6:15]},
    **{q: " (64-WOUT-PROBE.md § Per-node table, probe A / probe B)" for q in IDS[15:]},
}

N07_FINDING = (
    "**Finding for the developer (64-04, recorded, not a ruling).** The original plant of this test "
    "(the first citation's `ems_commit` set to `\"1\"*40`, which leaves the records unbound) now "
    "seals SEALED on the 2.0.3 verify path, with the package equal to the golden. Whether a "
    "miscite sealing is acceptable is the developer's question; no agent has decided it. R48-01's "
    "FAILED outcome held at HEAD only because the v1 golden never equals the 2.0.3 rebuild. The "
    "proposed rewrite below replaces the plant with `one_control_missing`, which seals FAILED; that "
    "plant choice is an agent pick (64-04), not a ruling. 64-04 measured four unbound plants: the "
    "original miscite seals SEALED, and the three others (`one_control_missing`, `seam_stamped`, "
    "`miscited_not_applicable`) all seal FAILED `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`. The rewrite "
    "asserts nothing about the miscite plant."
)


# ---------------------------------------------------------------- inputs

def git(*args):
    done = subprocess.run(["git", f"--git-dir={ROOT / '.git'}", "--no-replace-objects", *args],
                          capture_output=True)
    return done.stdout if done.returncode == 0 else None


def blob(rev, path):
    return git("cat-file", "blob", f"{rev}:{path}")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def regen_module():
    for entry in (ROOT / "tests", ROOT / "src"):
        if str(entry) not in sys.path:
            sys.path.insert(0, str(entry))
    import aa4_suite_netblock
    aa4_suite_netblock.install_network_block()
    import hayes_verify
    where = Path(hayes_verify.__file__).resolve()
    if (ROOT / "src").resolve() not in where.parents:
        raise SystemExit(f"hayes_verify resolves outside this repository: {where}")
    import test_ems_v2_output_regen as regen
    import v62_closing_packet as v62
    return regen, v62


def load_inputs(table_override=None):
    regen, v62 = regen_module()
    raw_table = blob("HEAD", EDITS_PATH)
    probe = blob("HEAD", PROBE_PATH)
    if raw_table is None or probe is None:
        raise SystemExit("the edits table or the probe record is not committed at HEAD")
    table = json.loads(raw_table.decode("utf-8")) if table_override is None else table_override
    start = table["start_commit"]
    if start != regen.START_COMMIT:
        raise SystemExit("edits table start_commit is not REGEN's START_COMMIT")
    whole_new = {}
    for q in table["questions"]:
        w = q["whole"]
        if w is not None:
            data = (OUT / w["path"]).read_bytes()
            if (sha(data), len(data)) != (w["new_sha256"], w["new_length"]):
                raise SystemExit(f"{q['id']}: 64-04-out bytes are not the table's new bytes")
            whole_new[w["path"]] = data
    closed = blob("HEAD", CLOSED_PACKET)
    return {
        "regen": regen, "v62": v62, "table": table, "raw_table": raw_table,
        "probe": probe.decode("utf-8"), "start": start, "whole_new": whole_new,
        "closed_lines": closed.decode("utf-8").split("\n")[27:29],
        "render_lines": v62.code_figure_lines(RENDER_COMMIT)[2:4],
        "head": git("rev-parse", "HEAD").decode("utf-8").strip(),
    }


# ---------------------------------------------------------------- derived values

def udiff(path, before, after):
    """64-04's diff form (64-WOUT-PROBE.md § R64-02): difflib, n=3, a/ b/ headers, UTF-8."""
    b = [x + "\n" for x in before.decode("utf-8").split("\n")]
    a = [x + "\n" for x in after.decode("utf-8").split("\n")]
    return "".join(difflib.unified_diff(b, a, fromfile=f"a/{path}", tofile=f"b/{path}", n=3))


def diff_of(inp, q):
    """(diff text, sha256) of start bytes vs start bytes with only this id's edits; None if none."""
    regen = inp["regen"]
    w = q["whole"]
    if q["edits"]:
        paths = sorted({e["path"] for e in q["edits"]})
        if len(paths) != 1:
            raise SystemExit(f"{q['id']} edits more than one path: {paths}")
        p = paths[0]
        start = regen.start_bytes(p)
        after = regen.apply_edits(start, [dict(e) for e in q["edits"]])
        text = udiff(p, start, after)
    elif w is not None and w["old_sha256"] is not None:
        start = blob(inp["start"], w["path"])
        text = udiff(w["path"], start, inp["whole_new"][w["path"]])
    else:
        return None
    return text, sha(text.encode("utf-8"))


def unattributed(q):
    return [f"{e['path']}:{e['line']}" for e in q["edits"] if e["cause"] == "unattributed"]


def flag_line(q):
    u = unattributed(q)
    return "Attribution flags: " + (", ".join(u) if u else "none")


def flag_q(q):
    n = len(unattributed(q))
    return f"Attribution flags: {n} unattributed (top of section)" if n else "Attribution flags: none"


def cell(text):
    if "\n" in text or "`" in text:
        return f"{text.count(chr(10)) + 1} lines, sha256 {sha(text.encode('utf-8'))}"
    return "`" + text.replace("|", "\\|") + "`"


def value_rows(q):
    rows = []
    w = q["whole"]
    if w is not None:
        old = "absent" if w["old_sha256"] is None else f"{w['old_length']} B, sha256 {w['old_sha256']}"
        rows.append(f"| `{w['path']}` (whole file) | -- | {old} | {w['new_length']} B, sha256 "
                    f"{w['new_sha256']} | the clean run's output (whole file) |")
    for e in sorted(q["edits"], key=lambda x: (x["path"], x["line"])):
        rows.append(f"| `{e['path']}:{e['line']}` | `{e['constant']}` | {cell(e['old'])} | "
                    f"{cell(e['new'])} | {e['cause']} |")
    return rows


def cause_counts(q):
    c = {}
    for e in q["edits"]:
        c[e["cause"]] = c.get(e["cause"], 0) + 1
    return ", ".join(f"{k} {v}" for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0])))


def where_of(q):
    out = []
    for e in sorted(q["edits"], key=lambda x: x["line"]):
        n = e["old"].count("\n") + 1
        out.append(f":{e['line']}" if n == 1 else f":{e['line']}-{e['line'] + n - 1}")
    return ", ".join(out)


def probe_section(probe, qid):
    m = re.search(rf"^### {qid} -- .*?$(.*?)(?=^### |^## )", probe, re.M | re.S)
    if not m:
        raise SystemExit(f"probe record has no ### {qid} section")
    prose = m.group(1).split("\n```", 1)[0]  # the bullets before the fenced diff, never diff lines
    bullets = [x for x in prose.split("\n") if x.startswith("- ")]
    dsha = [re.search(r"`([0-9a-f]{64})`", x).group(1) for x in bullets
            if x.startswith("- Diff sha256: ")]
    return bullets, dsha[0] if len(dsha) == 1 else None


def probe_rows_changed(bullets):
    for x in bullets:
        m = re.match(r"^- Rows that differ from the clean run: (\d+) ", x)
        if m:
            return int(m.group(1))
    return None


def probe_value(probe, prefix):
    for x in probe.split("\n"):
        if x.startswith(prefix):
            return x
    raise SystemExit(f"probe record has no line starting {prefix!r}")


# ---------------------------------------------------------------- the options and the question

def options(inp, q, dsha):
    qid, kind = q["id"], q["kind"]
    rec = RECOMMEND[qid]
    w = q["whole"]
    if kind == "file":
        if w is not None and w["old_sha256"] is None:
            acc = (f"64-07 adds {w['path']} with exactly the bytes shown in packet section {qid} "
                   f"({w['new_length']} B, sha256 {w['new_sha256']}), in this batch's apply commit. "
                   f"{DEMO3_GOLDEN} stays byte-unchanged (R64-01).")
            keep = "The file is not added; the nodes it would clear stay red, carried and named."
        elif w is not None:
            acc = (f"64-07 writes the whole file shown in packet section {qid} ({w['new_length']} B, "
                   f"sha256 {w['new_sha256']}), in this batch's apply commit.")
            keep = ("The file stays byte-unchanged; the nodes it would clear stay red, carried and "
                    "named.")
        else:
            acc = (f"64-07 writes exactly the {plural(len(q['edits']), 'edited line')} of packet "
                   f"section {qid} "
                   f"(diff sha256 {dsha}), from the committed edits table, in this batch's apply "
                   f"commit. No other byte of the file changes.")
            if qid == "W03":
                acc += (" This includes the R64-01 re-point of PACKAGE_GOLDEN_PATH (:56) to "
                        f"{NEWGOLD}.")
            if qid == "W09":
                acc += f" {R6404_BOUND} (R64-04)."
            keep = ("The file stays byte-unchanged; the nodes it would clear stay red, carried and "
                    "named.")
        opts = [("Accept", acc), ("Keep old", keep)]
    elif kind == "packet":
        opts = [("Keep old", "Both nodes stay red, carried and named in the record. The closed packet "
                             "and the renderer stay byte-unchanged (D64-10, R64-03).")]
    else:
        rw = (f"Applies exactly the rewrite in packet section {qid}, diff sha256 {dsha}, in the apply "
              f"commit. Per R64-06 this selection is the test-logic ruling for exactly that diff; any "
              f"later change to the rewrite is a new question.")
        keep = "The test stays as written for this node; the node stays red, carried and named."
        if qid == "N07":
            rw += " It replaces the miscite plant and asserts nothing about the miscite sealing."
            keep = ("The test stays as written (the miscite plant); with W01 and W03 accepted the "
                    "node is red, carried and named.")
        opts = [("Rewrite", rw), ("Keep red", keep)]
    stop = "Pause the phase for investigation: no later batch is asked and nothing is written (D64-05)."
    if qid == "N07":
        stop = ("Pause the phase, for example to investigate the miscite sealing: no later batch is "
                "asked and nothing is written (D64-05).")
    opts.append(("Stop", stop))
    return [(label + (REC if label == rec else ""), desc) for label, desc in opts]


def plural(n, word):
    return f"{n} {word}" if n == 1 else f"{n} {word}s"


def basis(qid):
    if qid in IDS[:14]:
        text = ("every value was regenerated by REGEN from the run-service code path at E63 "
                "(D64-02), twice byte-identically (D64-03), and attributed with no unattributed "
                "value (64-04); with every W applied the section's nodes pass in off-tree probe A, "
                "which rules nothing.")
        if qid in IDS[:4]:
            text += " Accept is recommended for W01-W04 together, because of their coupling."
        return text
    if qid == "P01":
        return ("R64-03 offers Keep old or Stop only; Keep old carries the two nodes red, named, and "
                "lets the phase continue.")
    if qid == "N01":
        return ("the rewrite keeps the test's purpose (a clean run seals with 21 evaluated rows), "
                "its expected values were read from the code path in the clone, and off-tree probe "
                "B passes it.")
    if qid == "N06":
        return ("the rewrite keeps the test's purpose (the replay reports a planted detail "
                "difference), the plant index was read from the stored package in the clone, and "
                "off-tree probe B passes it.")
    if qid == "N07":
        return ("no option is recommended: whether a miscite sealing is acceptable is the "
                "developer's question (the finding at the top of this section), and the plant swap "
                "is an agent pick.")
    return ("no option is recommended: the test's name says the applicability gate masks a missing "
            "source, and the rewrite asserts the unmasked outcome without renaming the test; whether "
            "that keeps the test's purpose is the developer's judgement.")


def question(inp, q, dsha, bullets):
    qid, path, kind = q["id"], q["path"], q["kind"]
    nn, red = len(q["nodes"]), q["turns_red"]
    cq = COUPLE[qid]
    if qid == "W01":
        w = q["whole"]
        return (f"WOUT-01 W01, new file {path} (packet section W01; R64-01): the clean run's "
                f"package, {w['new_length']} B sha256 {w['new_sha256'][:8]}, added as a new file; "
                f"{DEMO3_GOLDEN} stays byte-unchanged. It clears {nn} carried nodes and, with W03, "
                f"turns N07 red (off-tree probe A). Coupling: {cq}. {flag_q(q)}. Accept (add the "
                f"file), Keep old (not added, its reds carried), or Stop?")
    if qid == "W02":
        w = q["whole"]
        return (f"WOUT-01 W02, {path} (packet section W02): the whole file, {w['old_length']} B "
                f"{w['old_sha256'][:8]} -> {w['new_length']} B {w['new_sha256'][:8]}, the clean "
                f"run's terminal record. It clears {plural(nn, 'carried node')}. Coupling: {cq}. "
                f"{flag_q(q)}. Accept the regenerated file, Keep old (file unchanged, its reds "
                f"carried), or Stop?")
    if kind == "file":
        consts = [e for e in q["edits"] if e["cause"] != "R64-01 re-point"]
        lead = (f"{len(q['edits'])} edits ({cause_counts(q)}): {len(consts)} constants and the "
                f"R64-01 re-point of PACKAGE_GOLDEN_PATH (:56) to the W01 golden, ruled here with "
                f"this file" if qid == "W03"
                else f"{plural(len(q['edits']), 'constant edit')} ({cause_counts(q)})")
        redtxt = " and, with W01, turns N07 red (off-tree probe A)" if red else ""
        bound = f" {R6404_BOUND} (R64-04)." if qid == "W09" else ""
        return (f"WOUT-01 {qid}, {path} (packet section {qid}): {lead}, regenerated from the "
                f"run-service code path. It clears {plural(nn, 'carried node')}{redtxt}.{bound} "
                f"Coupling: {cq}. {flag_q(q)}. Accept the regenerated lines, Keep old (file "
                f"unchanged, its reds carried), or Stop?")
    if kind == "packet":
        return (f"WOUT-01 P01, {path} (packet section P01; R64-03, D64-10): the R63-04 node and P1 "
                f"compare the closed packet 55-REVIEW-PACKET.md:28-29 (run_service_entry.py@25030a9006) "
                f"with the render from HEAD (@970ce0fdc8). There is no constant to change and the "
                f"closed packet is never edited, so Accept is not offered. 0 edits; {nn} nodes stay "
                f"red under Keep old. Coupling: {cq}. {flag_q(q)}. Keep old (both nodes carried red, "
                f"named) or Stop?")
    node = q["nodes"][0]
    ne = len(q["edits"])
    tail = (f"Coupling: {cq}. {flag_q(q)}. Rewrite (exactly the diff sha256 {dsha[:8]} in section "
            f"{qid}), Keep red (carried, named), or Stop?")
    if qid == "N01":
        return (f"WOUT-01 N01, {node} (packet section N01; R64-02): with every W applied it fails: "
                f"the clean run's 21 rows now reach their evaluators (6 outcome kinds, 10 PASS with "
                f"no condition), not 21 EVALUATOR_NOT_INVOKED rows. The rewrite ({ne} edit, "
                f"{where_of(q)}) asserts the measured outcome counts; off-tree probe B passes it. "
                + tail)
    if qid == "N06":
        return (f"WOUT-01 N06, {node} (packet section N06; R64-02): with every W applied it fails: "
                f"its detail_changed plant writes into the unresolved condition of controls[0], "
                f"which is now None. The rewrite ({ne} edit, {where_of(q)}) plants the same detail "
                f"into the first control whose condition is a dict (measured: index 2); off-tree "
                f"probe B passes it. " + tail)
    if qid == "N07":
        return (f"WOUT-01 N07, {node} (packet section N07; R64-02, R48-01). Finding, not a ruling: "
                f"its original miscite plant now seals SEALED on the 2.0.3 verify path, with the "
                f"package equal to the golden. Whether a miscite sealing is acceptable is yours to "
                f"rule. Green at HEAD; with W01 and W03 accepted it fails (off-tree probe A). The "
                f"rewrite ({ne} edit, {where_of(q)}) swaps the plant to one_control_missing (an "
                f"agent pick), which seals FAILED; off-tree probe B passes it. " + tail)
    k = probe_rows_changed(bullets)
    return (f"WOUT-01 {qid}, {node} (packet section {qid}; R64-02): with every W applied it fails, "
            f"because under the 2.0.3 records the gate no longer masks this plant: its rows are "
            f"evaluated ({plural(k, 'row')} {'differs' if k == 1 else 'differ'} from the clean run) "
            f"and the run seals. The "
            f"rewrite ({ne} edits, {where_of(q)}) adds a branch asserting the measured outcome "
            f"counts and the recomputed package digest; the test name still says masked; off-tree "
            f"probe B passes it. " + tail)


# ---------------------------------------------------------------- render

def provenance_lines(inp):
    out = []
    paths = sorted({e["path"] for q in inp["table"]["questions"] for e in q["edits"]})
    for p in paths:
        lines = blob(inp["start"], p).decode("utf-8").split("\n")
        for i, x in enumerate(lines, 1):
            if re.search(r"(?i)pre-registered at planning", x):
                out.append(f"`{p}:{i}`")
    return out


def facts(inp):
    t = inp["table"]
    by = {q["id"]: q for q in t["questions"]}
    old_pkg = blob(inp["start"], DEMO3_GOLDEN)
    new_pkg = inp["whole_new"][NEWGOLD]
    w02 = by["W02"]["whole"]
    a, b = json.loads(old_pkg.decode("utf-8")), json.loads(new_pkg.decode("utf-8"))
    differ = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))
    if differ != ["controls"]:
        raise SystemExit(f"STOP: the packages differ in {differ}, not only in controls")
    cites = [p for p in (NEWGOLD, TERMINAL) if b"1544dc19" in inp["whole_new"][p]]
    if cites:
        raise SystemExit(f"STOP: 1544dc19 appears in {cites}")
    touches = [e["path"] for q in t["questions"] for e in q["edits"] if e["path"].startswith("docs/demo3/")]
    if touches or any(q["whole"] and q["whole"]["path"].startswith("docs/demo3/") for q in t["questions"]):
        raise SystemExit("STOP: an edit touches docs/demo3/")
    clone_head = re.search(r"^- Clone HEAD: `([0-9a-f]{40})`", inp["probe"], re.M).group(1)
    multiset = probe_value(inp["probe"], "- Measured outcome multiset: ")
    expected = " ".join(
        inp["probe"].split("## EXPECTED_COUNTS*.json\n\n", 1)[1].split("\n\n", 1)[0].split("\n"))
    a_line = probe_value(inp["probe"], "- Probe A (all W): ")
    b_line = probe_value(inp["probe"], "- Probe B (all W + all N): ")
    out = [
        "## Facts that hold for every section",
        "",
        f"- Edits table `{EDITS_PATH}` (committed at C64-4 `b31009fc0e`): start_commit "
        f"`{t['start_commit']}` (E63, the Phase 63 close). Every diff below is the E63 bytes against "
        f"the E63 bytes with only that section's edits, applied with REGEN's positional "
        f"`apply_edits`. REGEN and the off-tree probes ran at `{clone_head}` (64-04; "
        f"`64-WOUT-PROBE.md` § Clone).",
        f"- The clean run, package: `{DEMO3_GOLDEN}` at E63 is {len(old_pkg)} B sha256 "
        f"`{sha(old_pkg)}`; the regenerated package (W01) is {len(new_pkg)} B sha256 `{sha(new_pkg)}`.",
        f"- The clean run, terminal record: `{TERMINAL}` is {w02['old_length']} B sha256 "
        f"`{w02['old_sha256']}` at E63; regenerated (W02) {w02['new_length']} B sha256 "
        f"`{w02['new_sha256']}`.",
        f"- The clean run's 21 row outcomes (64-WOUT-PROBE.md § N01, quoted): "
        f"{multiset[len('- Measured outcome multiset: '):]}",
        f"- Of the package's top-level keys, only {', '.join(f'`{k}`' for k in differ)} differs "
        f"between the E63 golden and the regenerated package (computed by this packet's renderer).",
        "- `1544dc19` (the 2.0.3 citation) appears in neither regenerated output (computed), so no "
        "value is attributed to the 2.0.3 citation directly (D64-06). The causes used are "
        "`evaluators run` (the 21 controls reaching their evaluators), `digest chain` (the digests "
        "that follow) and `R64-01 re-point`.",
        f"- `{DEMO3_GOLDEN}` stays byte-unchanged (R64-01): no edit and no whole-file entry of the "
        f"table touches `docs/demo3/` (checked by the renderer). The run-service package golden is "
        f"the new path `{NEWGOLD}` (W01), and the re-point of `PACKAGE_GOLDEN_PATH` "
        f"(`tests/test_run_service_entry.py:56`) is ruled with W03.",
        f"- `EXPECTED_COUNTS*.json` (64-WOUT-PROBE.md § EXPECTED_COUNTS*.json, quoted): {expected}",
        "- Provenance comments stay untouched. These lines at E63 in the edited files say "
        "\"pre-registered at planning\": " + ", ".join(provenance_lines(inp)) + ". Where one sits "
        "beside an edited constant, the value beside it is now regenerated, not pre-registered. Any "
        "wording change would be its own ruling; no section offers one.",
        f"- Off-tree probe summary lines (64-WOUT-PROBE.md § Summary lines, quoted): probe A "
        f"{a_line[len('- Probe A (all W): '):]}; probe B {b_line[len('- Probe B (all W + all N): '):]}. "
        "Probe results are off-tree and rule nothing; the real-tree runs of 64-07 and the full suite "
        "decide outcomes.",
        "- Clone artifacts (off-tree reds that are not outcomes): "
        "`tests/test_run_service_retained.py::test_verify_returns_the_set_view` (errored in both "
        "probes; 64-RESEARCH.md Pitfall 7); "
        "`tests/test_run_service_retained_gaps.py::test_a_retained_response_with_a_forged_method_is_refused` "
        "(Pitfall 7; not in the probe node set); and "
        f"`{GOLDENS_NODE}`, which errored in both probes with the no-EMS-sibling "
        "`ApplicabilityPreconditionError` (the Pitfall 7 class, though not on Pitfall 7's list). The "
        "orchestrator measured it in the real tree at HEAD `168af35e22`, 2026-11-24: "
        "`./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock "
        f"\"{GOLDENS_NODE}\"` -> `PASSED`, `1 passed in 37.43s`, PYTEST_EXIT=0 (an orchestrator "
        "measure, not a ruling). The probe red is therefore a clone artifact: an off-tree measure, "
        "named as such. `tests/test_ems_v2_output_regen.py::"
        "test_every_admitted_output_equals_a_fresh_regeneration` is red in both probes by "
        "construction (the clone holds edits but no rulings record).",
        "- Attribution (D64-06): the committed table has "
        f"{sum(len(unattributed(q)) for q in t['questions'])} `unattributed` edits. Each section's "
        "first line lists that section's.",
        "",
    ]
    return out


def call_plan():
    out = ["## Call plan", "",
           "Six AskUserQuestion calls by the orchestrator, in this order, each with the questions of "
           "one batch copied byte for byte from the `- Header: `, `- Question: ` and `- Option` "
           "lines below (64-01 § Common, 64-06).", ""]
    for k, ids in enumerate(BATCHES, 1):
        out.append(f"- Batch {k}: " + ", ".join(f"{q} (`{HEADERS[q]}`)" for q in ids))
    out += ["", "After each batch the answers are recorded verbatim in `64-WOUT-RULINGS.md` and "
            "committed alone; a Stop, an unanswered question or a free-text answer that selects no "
            "option pauses the phase (D64-05).", ""]
    return out


def fence(text, info):
    if "````" in text:
        raise SystemExit("content holds a four-backtick fence")
    return [f"````{info}", text.rstrip("\n"), "````"]


def section(inp, q):
    qid, kind = q["id"], q["kind"]
    d = diff_of(inp, q)
    dsha = d[1] if d else None
    bullets, probe_sha = (probe_section(inp["probe"], qid) if kind == "node" else ([], None))
    head = q["path"] if kind != "node" else q["nodes"][0]
    out = [f"## {qid} -- {head}", "", flag_line(q)]
    if qid == "N07":
        out += ["", N07_FINDING]
    out += ["", f"Coupling: {COUPLE[qid]}{COUPLE_SOURCE[qid]}.", ""]
    if qid == "W01":
        out += [f"R64-01: this new path holds the run service's package golden; `{DEMO3_GOLDEN}` "
                "stays byte-unchanged, and the re-point of `PACKAGE_GOLDEN_PATH` that makes the "
                "tests read this file is ruled with W03.", ""]
    if qid == "W03":
        out += ["R64-01: the re-point of `PACKAGE_GOLDEN_PATH` (`:56`) to the W01 golden is ruled "
                f"with this file; `{DEMO3_GOLDEN}` stays byte-unchanged.", ""]
    if qid == "W09":
        out += [f"R64-04: {R6404_BOUND}. CHECK64 D10 admits these lines only under a recorded "
                "WOUT-01 Accept for this file.", ""]
    rows = value_rows(q)
    out += ["| site | constant | old | new | cause |", "|---|---|---|---|---|"]
    out += rows if rows else ["| -- | -- | -- | -- | no edits (R64-03) |"]
    out += [""]
    red = ", ".join(f"`{n}`" for n in q["turns_red"]) or "none"
    if kind == "packet":
        clears = (f"nodes {len(q['nodes'])} (no option clears them: under Keep old they stay red, "
                  f"carried and named)")
        nodes_head = "Its nodes (the table's `nodes`; they stay red under Keep old):"
    else:
        clears = f"nodes it clears {len(q['nodes'])}"
        nodes_head = "Nodes it clears (the table's `nodes`):"
    out += [f"Counts (edits table): edits {len(q['edits'])}; whole-file entries "
            f"{0 if q['whole'] is None else 1}; {clears}; nodes it turns red "
            f"{len(q['turns_red'])} ({red}).", ""]
    out += [nodes_head, ""]
    out += [f"- `{n}`" for n in q["nodes"]] or ["- none"]
    out += [""]
    if kind == "node":
        out += [f"Measured outcome with every W applied, and the rewrite (64-WOUT-PROBE.md § {qid}, "
                "quoted):", ""]
        out += ["> " + b for b in bullets]
        out += [""]
    if kind == "packet":
        out += ["Before: the closed packet `55-REVIEW-PACKET.md:28-29` at HEAD (never edited, D64-10):",
                ""]
        out += fence("\n".join(inp["closed_lines"]), "text")
        out += ["", f"After: `tests/v62_closing_packet.py::code_figure_lines` rendered from "
                f"`{RENDER_COMMIT}` (the same two figure lines):", ""]
        out += fence("\n".join(inp["render_lines"]), "text")
        out += ["", "Accept is not offered (R64-03): there is no constant to change, the closed "
                "packet is never edited, and a renderer or test change is not offered.", ""]
    if qid == "W01":
        data = inp["whole_new"][NEWGOLD]
        out += [f"The full new file ({len(data)} B, sha256 `{sha(data)}`):", ""]
        out += fence(data.decode("utf-8"), "json")
        out += [""]
    if d:
        what = "the rewrite" if kind == "node" else "the change"
        out += [f"Full unified diff of {what} (E63 bytes vs E63 bytes with only {qid}'s edits):", ""]
        out += fence(d[0], "diff")
        out += ["", f"Diff sha256: {dsha}", ""]
    out += [f"- Header: {HEADERS[qid]}", f"- Question: {question(inp, q, dsha, bullets)}"]
    for k, (label, desc) in enumerate(options(inp, q, dsha), 1):
        out += [f"- Option {k} label: {label}", f"- Option {k} description: {desc}"]
    out += [f"- Recommendation basis (agent, not a ruling): {basis(qid)}", ""]
    return out


def render(inp):
    t = inp["table"]
    if [q["id"] for q in t["questions"]] != IDS:
        raise SystemExit("the edits table does not hold the 22 ids in order")
    out = [
        "# Phase 64 -- WOUT-01 review packet (D64-04, D64-06; R64-01..04, R64-06)",
        "",
        "Status: prepared by an agent (the plan 64-05 executor), rendered by "
        "`$SCRATCH/64-05-render.py` from the committed edits table and probe record; nothing is "
        "retyped. This packet rules on nothing and records no answer. No agent rules: it holds the "
        "exact questions the orchestrator asks the developer at plan 64-06, with its own "
        "AskUserQuestion, pasted unchanged. Any option labelled \"(Recommended)\" is the agent's "
        "recommendation, with its basis stated under the question; it is not a ruling, and selecting "
        "it is the developer's act. A question with no \"(Recommended)\" option carries no "
        "recommendation. The checkpoint is never auto-approvable, and `workflow.auto_advance` does "
        "not apply. A file left unanswered stays unchanged and the phase pauses (D64-05). Accepted "
        "files are written only after their ruling, one commit per ruling batch (D64-07).",
        "",
        "Each section starts with its `Attribution flags:` line (D64-06), then its coupling, the "
        "value table, the counts, the full diff with its sha256, and the machine-read `- Header:`, "
        "`- Question:`, `- Option` and recommendation lines. Labels come only from the closed sets "
        "of 64-01 § Common: W = Accept / Keep old / Stop; P01 = Keep old / Stop; N = Rewrite / Keep "
        "red / Stop.",
        "",
    ]
    out += facts(inp)
    out += call_plan()
    for q in t["questions"]:
        out += section(inp, q)
    return ("\n".join(out).rstrip("\n") + "\n").encode("utf-8")


# ---------------------------------------------------------------- check

def sections_of(text):
    """(id, heading, body lines) for every `## <ID> -- ` heading (CHECK64 record_sections rule)."""
    lines = text.split("\n")
    out = []
    for i, line in enumerate(lines):
        m = re.match(r"^## (\S+) -- ", line)
        if not m:
            continue
        body = []
        for nxt in lines[i + 1:]:
            if nxt.startswith("## "):
                break
            body.append(nxt)
        out.append((m.group(1), line, body))
    return out


def check(inp, raw):
    bad = []

    def b(tag, msg):
        bad.append((tag, msg))

    if b"\r" in raw:
        b("cr", "the packet holds a CR")
    text = raw.decode("utf-8")
    secs = sections_of(text)
    if [s[0] for s in secs] != IDS:
        b("order", f"section ids {[s[0] for s in secs]} are not the 22 in order")
    by = {q["id"]: q for q in inp["table"]["questions"]}
    for qid, _head, body in secs:
        q = by.get(qid)
        if q is None:
            continue
        nonblank = [x for x in body if x.strip()]
        first = nonblank[0] if nonblank else ""
        if not first.startswith("Attribution flags: "):
            b("flag-first", f"{qid}: the first line under the heading is not `Attribution flags: `")
        flags = [x for x in body if x.startswith("Attribution flags: ")]
        want = set(unattributed(q))
        if len(flags) != 1:
            b("flags", f"{qid}: {len(flags)} `Attribution flags: ` lines")
        else:
            rest = flags[0][len("Attribution flags: "):]
            have = set() if rest == "none" else set(rest.split(", "))
            if have != want or (rest == "none") != (not want):
                b("flags", f"{qid}: flag list {sorted(have)} != table unattributed {sorted(want)}")
        hdr = [x for x in body if x.startswith("- Header: ")]
        qs = [x for x in body if x.startswith("- Question: ")]
        if len(hdr) != 1 or len(hdr[0]) - len("- Header: ") > 12:
            b("header", f"{qid}: not exactly one `- Header: ` of at most 12 chars")
        if len(qs) != 1:
            b("question", f"{qid}: {len(qs)} `- Question: ` lines")
        else:
            qtext = qs[0][len("- Question: "):]
            n = len(want)
            if n and f"Attribution flags: {n} unattributed (top of section)" not in qtext:
                b("flags", f"{qid}: the Question line does not carry the flag count {n}")
            if qid == "W09" and R6404_BOUND not in qtext:
                b("bound", "W09: the Question line does not carry the R64-04 bound")
            if '"' in qtext:
                b("question", f"{qid}: the Question line holds a double quote")
        labels = []
        for x in body:
            m = re.match(r"^- Option (\d+) label: (.*)$", x)
            if m:
                labels.append((int(m.group(1)), m.group(2)))
        descs = [(int(m.group(1)), m.group(2)) for x in body
                 for m in [re.match(r"^- Option (\d+) description: (.*)$", x)] if m]
        norm = [lab[:-len(REC)] if lab.endswith(REC) else lab for _k, lab in labels]
        if [k for k, _ in labels] != list(range(1, len(labels) + 1)) or not 2 <= len(labels) <= 3:
            b("labels", f"{qid}: option numbering {[k for k, _ in labels]}")
        if norm != CLOSED[q["kind"]]:
            b("labels", f"{qid}: labels {norm} != closed set {CLOSED[q['kind']]}")
        if sum(lab.endswith(REC) for _k, lab in labels) > 1:
            b("labels", f"{qid}: more than one (Recommended)")
        if [k for k, _ in descs] != [k for k, _ in labels]:
            b("labels", f"{qid}: description lines do not pair with the label lines")
        if len([x for x in body if x.startswith("- Recommendation basis (agent, not a ruling): ")]) != 1:
            b("labels", f"{qid}: not exactly one recommendation-basis line")
        d = diff_of(inp, q)
        shas = [x[len("Diff sha256: "):] for x in body if x.startswith("Diff sha256: ")]
        if d is None:
            if shas:
                b("diff-sha", f"{qid}: a Diff sha256 line where no diff applies")
        else:
            if shas != [d[1]]:
                b("diff-sha", f"{qid}: Diff sha256 {shas} != recomputed {d[1]}")
            if d[0].rstrip("\n") not in "\n".join(body):
                b("diff-sha", f"{qid}: the fenced diff is not the recomputed diff")
        if q["kind"] == "node":
            _bul, probe_sha = probe_section(inp["probe"], qid)
            if d is None or probe_sha != d[1]:
                b("probe-sha", f"{qid}: the probe record's diff sha256 {probe_sha} != recomputed")
            rw = [x for _k, x in descs if _k == 1]
            if d is None or not rw or f"the rewrite in packet section {qid}, diff sha256 {d[1]}" not in rw[0]:
                b("rewrite-sha", f"{qid}: the Rewrite description does not quote the section's diff sha256")
        rows = [x for x in body if x.startswith("| ") and not x.startswith("| site |")]
        want_rows = value_rows(q) or ["| -- | -- | -- | -- | no edits (R64-03) |"]
        if rows != want_rows:
            b("values", f"{qid}: the value table does not equal the edits table")
        if qid == "W01":
            data = inp["whole_new"][NEWGOLD]
            if data.decode("utf-8").rstrip("\n") not in "\n".join(body):
                b("whole", "W01: the full new JSON is not shown")
        if qid == "P01" and not all(x in body for x in inp["closed_lines"] + inp["render_lines"]):
            b("p01", "P01: the closed lines or the render lines are not shown")
    if f"`{DEMO3_GOLDEN}` stays byte-unchanged (R64-01)" not in text:
        b("r6401", "the R64-01 statement is missing")
    fresh = render(inp)
    if fresh != raw:
        b("render", "the packet is not the render of the committed inputs")
    return bad


def report(bad, ok_line):
    for tag, msg in bad:
        print(f"PROBLEM [{tag}] {msg}")
    print(ok_line if not bad else f"PACKET PROBLEMS {len(bad)}")
    return 0 if not bad else 1


def self_test(inp, raw):
    text = raw.decode("utf-8")
    passed = 0
    base = check(inp, raw)
    print("BASELINE", "clean" if not base else f"{len(base)} problems")
    # 1. The flag line of W05 moved below its coupling line.
    secs = text.split("\n## W05 -- ", 1)
    head, rest = secs[0], secs[1]
    lines = rest.split("\n")
    fi = next(i for i, x in enumerate(lines) if x.startswith("Attribution flags: "))
    ci = next(i for i, x in enumerate(lines) if x.startswith("Coupling: "))
    moved = lines[:fi] + lines[fi + 1:ci + 1] + [lines[fi]] + lines[ci + 1:]
    m1 = (head + "\n## W05 -- " + "\n".join(moved)).encode("utf-8")
    tags = {t for t, _m in check(inp, m1)}
    print("NEG flag-below-coupling:", "REFUSED" if "flag-first" in tags else "ACCEPTED", sorted(tags))
    passed += "flag-first" in tags
    # 2. An unattributed edit (W13's only edit, in memory) missing from the flag line.
    t2 = copy.deepcopy(inp["table"])
    w13 = next(q for q in t2["questions"] if q["id"] == "W13")
    w13["edits"][0]["cause"] = "unattributed"
    inp2 = dict(inp, table=t2)
    tags = {t for t, _m in check(inp2, raw)}
    print("NEG unattributed-not-flagged:", "REFUSED" if "flags" in tags else "ACCEPTED", sorted(tags))
    passed += "flags" in tags
    flagged = render(inp2)
    pos = [t for t, _m in check(inp2, flagged)]
    w13_first = [s for s in sections_of(flagged.decode("utf-8")) if s[0] == "W13"][0][2]
    print("POSITIVE flagged render:", "clean" if not pos else sorted(set(pos)),
          [x for x in w13_first if x.startswith("Attribution flags: ")])
    # 3. A wrong Rewrite sha in N03 (N02's sha quoted instead).
    by = {q["id"]: q for q in inp["table"]["questions"]}
    s2, s3 = diff_of(inp, by["N02"])[1], diff_of(inp, by["N03"])[1]
    n3 = text.split("\n## N03 -- ", 1)
    n3_body, n3_rest = n3[1].split("\n## ", 1)
    m3 = (n3[0] + "\n## N03 -- " + n3_body.replace(
        f"the rewrite in packet section N03, diff sha256 {s3}",
        f"the rewrite in packet section N03, diff sha256 {s2}") + "\n## " + n3_rest).encode("utf-8")
    if m3 == raw:
        print("NEG wrong-rewrite-sha: mutant not built")
    tags = {t for t, _m in check(inp, m3)}
    print("NEG wrong-rewrite-sha:", "REFUSED" if "rewrite-sha" in tags else "ACCEPTED", sorted(tags))
    passed += "rewrite-sha" in tags and m3 != raw
    print(f"NEGATIVE CONTROLS {passed}/3")
    return 0 if passed == 3 and not base and not pos else 1


if __name__ == "__main__":
    argv = sys.argv[1:]
    if len(argv) == 2 and argv[0] == "--render":
        inp = load_inputs()
        data = render(inp)
        Path(argv[1]).write_bytes(data)
        print("RENDERED", argv[1], len(data), sha(data))
        sys.exit(0)
    if len(argv) in (2, 3) and argv[0] == "--check":
        inp = load_inputs()
        raw = Path(argv[1]).read_bytes()
        if argv[2:] == ["--self-test"]:
            sys.exit(self_test(inp, raw))
        if argv[2:]:
            print(__doc__)
            sys.exit(2)
        sys.exit(report(check(inp, raw), f"PACKET OK {len(IDS)}"))
    print(__doc__)
    sys.exit(2)
`````

`$SCRATCH/64-05-rehearse.py` is the answered-record rehearsal that the dispatch requires. Its sha256 is
`f3496638956947fc0636b9e07d6bd0ae4d5bc6600e426616ae3eef6f90d0e019` (5778 B):

`````python
"""Scratch (64-05): rehearse CHECK64's full leg_d11 over ANSWERED synthetic records built from the
packet's real question and option lines (Ph 39 lesson). In memory only: CHECK64 facts come from its
own load("HEAD"); only the packet text (not yet committed), the rulings record text and that record's
one simulated touching commit are replaced. No file in the repository is written.

Run: ./.venv/Scripts/python.exe -B <this> <packet path>   (cwd = repository root)
"""

import re
import runpy
import sys
from pathlib import Path

ROOT = Path("C:/temp/standars/hayes-verify")
PH64 = ".planning/phases/64-outcomes-per-file-rulings-on-changed-outputs-full-governed-suite"
IDS = [f"W{k:02d}" for k in range(1, 15)] + ["P01"] + [f"N{k:02d}" for k in range(1, 8)]
BATCH = {q: 1 + i // 4 for i, q in enumerate(IDS)}


def packet_sections(text):
    out = {}
    for qid, head, body in check64["record_sections"](text):
        q = [x[len("- Question: "):] for x in body if x.startswith("- Question: ")][0]
        labels = {int(m.group(1)): m.group(2) for x in body
                  for m in [re.match(r"^- Option (\d+) label: (.*)$", x)] if m}
        descs = {int(m.group(1)): m.group(2) for x in body
                 for m in [re.match(r"^- Option (\d+) description: (.*)$", x)] if m}
        out[qid] = {"heading": head, "question": q,
                    "options": [(labels[k], descs[k]) for k in sorted(labels)]}
    return out


def record(secs, pick):
    """The 64-01 § Common record form; pick(qid, labels) -> the offered label selected."""
    lines = ["# Phase 64 -- WOUT-01 rulings (SYNTHETIC REHEARSAL, never written)", ""]
    for qid in IDS:
        s = secs[qid]
        labels = [lab for lab, _d in s["options"]]
        lines += [s["heading"], "",
                  f"**Asked:** 2026-11-24, by the orchestrator's own AskUserQuestion, batch {BATCH[qid]}.",
                  "", f'**Question as asked (verbatim):** "{s["question"]}"', "",
                  "**Options offered, in order:**", ""]
        lines += [f'- `{lab}` -- "{desc}"' for lab, desc in s["options"]]
        lines += ["", f'**Option selected (verbatim):** "{pick(qid, labels)}"', "",
                  "**Free-text notes (verbatim):** none", ""]
    return "\n".join(lines)


def with_norm(labels, want):
    hit = [lab for lab in labels if check64["norm_label"](lab) == want]
    assert len(hit) == 1, (labels, want)
    return hit[0]


def mix(qid, labels):
    if qid in ("W02", "P01"):
        return with_norm(labels, "Keep old")
    if qid == "N07":
        return with_norm(labels, "Keep red")
    return with_norm(labels, "Accept" if qid.startswith("W") else "Rewrite")


def first(_qid, labels):
    return labels[0]


def second(_qid, labels):
    return labels[1]


def run_case(name, text, expect_admitted):
    t = dict(base)
    d = dict(base["d11"])
    d["packet"] = packet_text
    d["record"] = text
    d["rulings_commits"] = [["r-synthetic", text]]
    d["ancestors"] = dict(d["ancestors"], **{"r-synthetic": head_anc | {"r-synthetic"}})
    t["d11"] = d
    t["off"] = frozenset()
    problems = check64["leg_d11"](t)
    qp = [p for p in problems if "[D11.question]" in p]
    lp = [p for p in problems if "[D11.label]" in p]
    admitted = regen.admitted_ids(text)
    ok = not qp and not lp and not problems and admitted == expect_admitted
    print(f"CASE {name}: leg_d11 problems {len(problems)} (D11.question {len(qp)}, D11.label "
          f"{len(lp)}); REGEN admitted {sorted(admitted)}")
    for p in problems:
        print("   ", p)
    print("REHEARSE OK" if ok else "REHEARSE FAIL", name)
    return ok


if __name__ == "__main__":
    packet_text = Path(sys.argv[1]).read_bytes().decode("utf-8")
    check64 = runpy.run_path(str(ROOT / PH64 / "64-DISPATCH-CHECK.py.txt"), run_name="check64")
    for entry in (ROOT / "tests", ROOT / "src"):
        sys.path.insert(0, str(entry))
    import aa4_suite_netblock
    aa4_suite_netblock.install_network_block()
    import test_ems_v2_output_regen as regen
    base = check64["load"]("HEAD")
    import subprocess
    head_anc = set(subprocess.run(["git", "rev-list", "HEAD"], capture_output=True,
                                  cwd=ROOT).stdout.decode("utf-8").split())
    secs = packet_sections(packet_text)
    assert list(secs) == IDS, list(secs)
    w = {q for q in IDS if q.startswith("W")}
    n = {q for q in IDS if q.startswith("N")}
    results = [
        run_case("a-mix", record(secs, mix), (w - {"W02"}) | (n - {"N07"})),
        run_case("b-first-offered", record(secs, first), w | n),
        run_case("c-second-offered", record(secs, second), set()),
    ]
    # Non-vacuity: the same mix with one question line altered by one character, and one selected
    # label outside the closed set, must each be caught.
    mixed = record(secs, mix)
    q07 = secs["N07"]["question"]
    altered = mixed.replace(f'"{q07}"', f'"{q07[:-1]}."', 1)
    bad_label = mixed.replace('**Option selected (verbatim):** "Keep old"', '**Option selected (verbatim):** "Keep"', 1)
    for name, text, sid in (("d-question-altered", altered, "[D11.question]"),
                            ("e-label-outside", bad_label, "[D11.label]")):
        t = dict(base)
        d = dict(base["d11"], packet=packet_text, record=text, rulings_commits=[["r-synthetic", text]])
        d["ancestors"] = dict(d["ancestors"], **{"r-synthetic": head_anc | {"r-synthetic"}})
        t["d11"], t["off"] = d, frozenset()
        hits = [p for p in check64["leg_d11"](t) if sid in p]
        print(f"NEGATIVE {name}: {sid} fired {len(hits)}", "CAUGHT" if len(hits) == 1 else "MISSED")
        results.append(len(hits) == 1 and text != mixed)
    print(f"REHEARSALS {sum(results)}/{len(results)}")
    sys.exit(0 if all(results) else 1)
`````

`$SCRATCH/64-05-assemble.py` is a development aid that no threat row cites. It fills this SUMMARY's template with the
byte-exact script texts and run outputs.

## Deviations from Plan

1. **SCRATCH path in Python strings.** Inside the Python scripts, SCRATCH is written as
   `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64`,
   not as the `/c/...` form, which Windows Python cannot open. This is the substitution the dispatch requires. The
   verify one-liners use `$SCRATCH` in `/c/...` form, and Git Bash converts it for argv.
2. **W01/W02 new bytes from `$SCRATCH/64-04-out`.** The plan says the renderer reads the committed records and the
   start bytes. The table records only the whole files' sha256 and length. So the bytes are read from 64-04's REGEN
   output, and the renderer refuses unless the sha256 and length equal the committed table.
3. **No W01 `Diff sha256:` line.** W01 is a new file, and per the plan it shows "the full new JSON", with its sha256
   and length in the table and the text. P01 has no diff. The `--check` rule is "every `Diff sha256:` equals a
   recomputation", and a `Diff sha256:` line where no diff applies is itself refused.
4. **Probe-sha cross-check added.** This check is not named by the plan. `--check` also asserts that each N diff
   sha256 equals the one the committed probe record states. It also requires that the packet equals a fresh render.
5. **Extra rehearsal cases.** The dispatch requires the answered-record rehearsal. Cases b, c and the two non-vacuity
   mutants d and e were added beyond the minimum.
6. **The Task 2 verify order.** See above. It is the same situation as 64-04's deviation 7.

No STOP condition arose:
- no path outside the permitted two;
- no CHECK64 problem;
- no question outside its closed label set;
- the plan sets no length limit that any question exceeds;
- no unattributed value;
- the computed facts (only `controls` differs, `1544dc19` absent, no `docs/demo3/` edit) all held.

Each of these would otherwise have been a STOP raised by the renderer.

## Known Stubs

None.

## Threat Flags

None. The packet is a planning record. No src, schema or network surface is added.

## Self-Check: PASSED

- `64-WOUT-PACKET.md`: FOUND at C64-5 `a3231e3823` (sha256 `ee3c9a83...4f99`).
- C64-5 `a3231e38235d83f86cc589409af642d21de0c6be`: FOUND in `git log`.
- STATE.md, ROADMAP.md and REQUIREMENTS.md: not touched by this plan.
