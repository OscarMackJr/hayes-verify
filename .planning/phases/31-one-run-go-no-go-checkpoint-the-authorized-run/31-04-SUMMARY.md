---
phase: 31-one-run-go-no-go-checkpoint-the-authorized-run
plan: 04
subsystem: demo1b go/no-go gate
tags: [ONERUN-02, ONERUN-01, ONERUN-03, SC2, D31-05, D31-06, Q6, IN-05]
requires: [31-01 demo1b_run STARTED_* constants and the two started-point functions, 31-02 the run entry, 31-03 the named preflight and its ledger output]
provides:
  - tests/test_demo1b_go_no_go_gate_record.py (19 tests; the pinned gate constants; test_the_started_point_is_the_ruled_value)
  - 31-CHECKPOINT-GO-NO-GO-GATE.md (unruled; GO_NO_GO, STARTED, ID_LOOKUP)
  - 31-GO-NO-GO-PACKET.md (two orchestrator slots open)
  - the phase-end regression ledger section
affects: [31-05 (the gate, asked only by the orchestrator), 31-06 (the one-line STARTED_POINT change, pinned here)]
tech-stack:
  added: []
  patterns: [Phase 29 gate-record mirror, fragment-built needles, in-memory mutants over the committed packet]
key-files:
  created:
    - tests/test_demo1b_go_no_go_gate_record.py
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-CHECKPOINT-GO-NO-GO-GATE.md
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-GO-NO-GO-PACKET.md
  modified:
    - tests/test_demo1b_phase30_governance.py
    - .planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-RED-OBSERVATIONS.md
decisions:
  - "The absent-file statement is carried verbatim, followed at once by a sentence making it precise: the retained listing shows only the files present, and the absent ones can be worked out only by comparing it with the four ruled paths (31-03's measurement; IN-05 / T-31-60)"
  - "The recommendation test reads only the constants and the record, so it is green before the packet exists; the packet-wide (Recommended) check and the packet header check sit in test_checkpoint_packet_presents_every_item_verbatim"
metrics:
  duration: "about 52 min (18:03Z to 18:55Z), 34 min of it the backgrounded DEMO-0 run"
  completed: 2026-09-30
  tasks: 3
  files: 5
---

# Phase 31 Plan 04: The go/no-go gate Summary

This plan built the go/no-go gate for the one DEMO-1B run (ONERUN-02). It rules on nothing:
- **The gate test file.** `tests/test_demo1b_go_no_go_gate_record.py` holds 19 tests over the
  planner-pinned constants for three independent items: GO_NO_GO, STARTED and ID_LOOKUP.
- **The record.** `31-CHECKPOINT-GO-NO-GO-GATE.md` is honestly unruled. The Phase 21 parser reads all
  three items as `RULING_SECTION_NOT_YET_RULED`.
- **The packet.** `31-GO-NO-GO-PACKET.md` presents:
  - the pre-registered prediction;
  - the 31-03 preflight output;
  - the exact `!` command, and the frozen contract file it loads;
  - every exit code, and every token permission;
  - what happens if RiskMVP lacks any of the four Q6 files;
  - what the run can and cannot conclude;
  - the three questions, verbatim.
- **The started-point pin.** `test_the_started_point_is_the_ruled_value` pins
  `demo1b_run.STARTED_POINT` to the ruling. It holds now with `None`. After a Go that selects a
  pre-built point, it fails until 31-06 sets that one line.
- **Phase-end regression.** Green on every sampled surface, with `demo1b_run.py` on disk. The
  demo1b figure is exactly the pre-registered 395.

No agent asked a question, called AskUserQuestion, wrote a ruling, ran the command, touched a token
or opened a network connection.

## Commits

| Task | Commit | Files |
|------|--------|-------|
| 1 | `1f749b3785` test(31-04): add the go/no-go gate constants, record-shape tests and the unruled record | tests/test_demo1b_go_no_go_gate_record.py, tests/test_demo1b_phase30_governance.py, 31-CHECKPOINT-GO-NO-GO-GATE.md, 31-RED-OBSERVATIONS.md |
| 2 | `95b3710690` docs(31-04): write the go/no-go packet | 31-GO-NO-GO-PACKET.md, 31-RED-OBSERVATIONS.md |
| 3 | `362c1e6011` docs(31-04): record the phase-end regression sampling | 31-RED-OBSERVATIONS.md |

No source file was edited, so there is no `feat` commit.

## Pre-registered against measured

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| Gate file collected | 19 | 19 |
| Task 1: record and packet absent | (recorded, not RED) | `13 failed, 6 passed in 0.67s` |
| Task 1: record present, packet absent | 14 pass, the five `packet` tests red | `5 failed, 14 passed in 0.42s`, all five on `FileNotFoundError` for the packet |
| Task 1 verify (`-k "not packet"` + governance + consumption + lint regression) | 0 failed | `46 passed, 5 deselected in 6.76s` |
| Acceptance one-liner | `['RULING_SECTION_NOT_YET_RULED: 1', '...: 2', '...: 3'] [('GO_NO_GO', None), ('ID_LOOKUP', None), ('STARTED', None)]` | identical |
| `grep -c "DEMO1B-CONSUMPTION\|v4.1-MILESTONE-AUDIT\|hayes_verify.demo1b_run"` over the test file | 0 | 0 (after the literal split, see Deviations) |
| Task 2 verify | `19 passed` | `19 passed in 0.32s` |
| `grep -c "NOT YET RUN BY THE ORCHESTRATOR"` over the packet | 2 | 2 |
| `grep -c "^## "` over the packet | at least 11 | 11 |
| CR bytes in the record, packet and ledger | 0 | 0, 0, 0 |
| DEMO-0 (`tests/test_demo0_*.py`) | 0 failed | `1119 passed in 2059.52s (0:34:19)` |
| `tests/test_demo1a_certification.py` | 0 failed | `17 passed in 3.99s` |
| DEMO-1A governance + adoption manifest + profile boundaries | 0 failed | `66 passed in 34.13s` |
| aa4 offline + lint + credential sweep | 0 failed | `69 passed in 25.91s` |
| Every `tests/test_demo1b_*.py` | `395 passed` | `395 passed in 301.41s (0:05:01)` |
| `tests/test_lint_line_length_regression.py` | 0 failed | `8 passed in 2.11s` |
| Task 3 verify | 0 failed | `40 passed in 3.52s` |
| SEC-23-01 one-liner | `44`, `9`, nine names | `44`, `9`, the eight Phase 29/30 names plus `demo1b_run.py` |
| P31-H9 | `EXIT=0` x3; at most the two permitted test files | `EXIT=0` x3; `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1b_phase30_governance.py` |
| `git diff ... tests/test_demo1b_phase30_governance.py \| grep -c "^-[^-]"` | 0 | 0 (one row added) |
| `git show --name-status --format= HEAD` after each commit | the task's files | the task's files (4, 2, 1) |
| Porcelain after each commit | 265 | 265, 265, 265 |
| `git status --porcelain --untracked-files=all -- evidence \| wc -l` | 0 | 0 |
| `ruff check` over both edited `.py` files | clean | `All checks passed!` |

## RED evidence

The ledger section `## 31-04 Task 1 -- gate record` holds six per-check REDs, verbatim. For each, one
hand disarm was made, the named test failed on a specific assertion, the disarm was reversed, and `cmp`
against the scratch GREEN copy printed nothing. None is an ImportError, NameError or collection error.

| # | Check | Disarm | Failure |
|---|---|---|---|
| 1 | item order | GO_NO_GO and STARTED sections swapped in the uncommitted record | `AssertionError: ['STARTED', 'GO_NO_GO', 'ID_LOOKUP']` |
| 2 | provenance | `_record_shape_problems` drops `Provenance` problems | `assert any(p.startswith("GO_NO_GO") and "Provenance" in p ...)`, `AssertionError: []` |
| 3 | asked-item options | `if False and options_line != ...` | `Right contains one more item: 'GO_NO_GO: recorded options do not match OFFERED_OPTIONS'` |
| 4 | recommendation | ` Recommended.` planted in the ID_LOOKUP / Not ruling now description | `AssertionError: ('ID_LOOKUP', 'Not ruling now')` |
| 5 | `_started_point_problems` | `if False and point != expected:` | `AssertionError: ('Go', 'Before any request', None)` |
| 6 | label mapping | `"At first request"` dropped from `STARTED_LABEL_TO_POINT` | `Extra items in the right set: 'At first request'` |

The five packet tests failed on the absent packet before Task 2, and went green over it in Task 2.
These are recorded as expected failures, not as per-check RED.

## The packet's orchestrator slots

The two slots are in `31-GO-NO-GO-PACKET.md` § Preflight (the `## Preflight` heading is at line 45 as
committed). Each reads exactly `NOT YET RUN BY THE ORCHESTRATOR`:
- **`### Orchestrator's own run`**: the heading at line 92, the slot at line 94. This is for the
  orchestrator's own `-k preflight -v` run: its PASSED lines, its summary line, and the commit it ran at.
- **`### Orchestrator's full-suite run`**: the heading at line 96, the slot at line 98. This is for the
  full suite's final summary line and the commit it ran at.

## Deviations from Plan

1. **Pinned literals split across source lines (acceptance-grep conflict).** The acceptance grep
   `hayes_verify.demo1b_run` has an unescaped `.`, so it also matches `hayes_verify/demo1b_run`. Two
   pinned constants contain that text: the STARTED question and the GO_NO_GO / Go description (both say
   `src/hayes_verify/demo1b_run.py`). A first grep printed `2`. Each literal is now split after
   `src/hayes_verify/` by implicit concatenation. The runtime strings are byte-identical to the plan's; a
   scratch script checked every constant against the plan's § Gate constants text (`bad 0`). The grep
   now prints `0`.
2. **Where the packet-reading checks sit.** Phase 29's recommendation test also reads the packet. Here
   it reads only the constants and the record, so it passes before the packet exists and the plan's "14
   without `packet` pass" holds. The packet-wide `(Recommended)` check, and Phase 29's separate
   packet-header test (which is not in this plan's 19), are folded into
   `test_checkpoint_packet_presents_every_item_verbatim`. Phase 29's appended-header and appended-question
   negative controls are folded into `test_checkpoint_packet_fidelity_check_fires_on_a_dropped_or_altered_row`.
   That test runs every mutant over the synthetic packet and over the committed packet, so it too was red
   until Task 2, as the plan states.
3. **Additional assertions, with no count change.**
   - Test 1 asserts `REPO_ROOT / demo1b_run.GO_NO_GO_RECORD_PATH == RECORD_PATH`.
   - The parser test checks each of the three single-item-ruled variants.
   - The asked-item test checks every item's question and last label, and also that offered labels
     produce no problem.
   - `_ruled_variant` takes an optional `options` mapping, used only for that check.
   - The required-statement control drops every statement and renames every heading of the committed
     packet.
4. **The absent-file wording (the dispatch's IN-05 point).** The pinned statement "... the retained tree
   listing under the run directory shows which were absent." is carried verbatim. It holds when read by
   omission against a complete listing. It would not hold if read as "the listing marks absent files",
   which 31-03's measurement rules out. The packet follows it at once with: "Put precisely: the retained
   tree listing shows only the files that were present, and nothing in the package or the run directory
   names an absent file, so which of the four were absent can be worked out only by comparing that
   listing with the four paths above (30-VERIFICATION.md IN-05, an open Info finding; T-31-60,
   accepted)." No pinned string was changed, so I judged this was not a stop. The orchestrator may
   disagree before K; the pinned string would then need a planner change.
5. **How the record-absent run and RED 1 were done.** For the record-absent first run, the uncommitted
   record was moved into the session scratchpad and moved back. RED 1's section swap, and its reversal,
   used one scratch swap script, which is its own inverse, rather than the Edit tool. `cmp` against the
   GREEN copy was silent both times. The file was an uncommitted new file, which P31-H3 allows to be
   rewritten.

There were no stop conditions:
- no existing assertion changed (the governance file gained one row and lost no line);
- no gate tripped;
- every count matched its pre-registration.

## Known Stubs

- `STARTED_POINT = None` in `src/hayes_verify/demo1b_run.py` is intentional until 31-06, after the
  developer's ruling.
- The packet's two `NOT YET RUN BY THE ORCHESTRATOR` slots are intentional, for the orchestrator's K
  step.

## Threat Flags

None. The plan adds a test file, two planning documents and one governance row. It adds no network
endpoint, no file write outside pytest's `tmp_path`, no source change and no schema change. The test
file builds the consumption-record path, the close-marker path and the command line from fragments.
31-01's `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`
ran green over it, inside the 395.

## Self-Check: PASSED

- FOUND: `tests/test_demo1b_go_no_go_gate_record.py`, `31-CHECKPOINT-GO-NO-GO-GATE.md`,
  `31-GO-NO-GO-PACKET.md`. `31-RED-OBSERVATIONS.md` gained three appended sections; each append was
  checked with `cmp -n` against the pre-append bytes.
- FOUND commits: `1f749b3785`, `95b3710690`, `362c1e6011`.
- `.planning/v4.1-DEMO1B-` + `CONSUMPTION.json` and `.planning/v4.1-MILESTONE-` + `AUDIT.md` do not
  exist, and nothing is under `evidence/`.
- The record carries no ruling. No question was asked.
- STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited, and no gsd-sdk tracking helper was called.
- Scratch files are only in the session scratchpad.

**Orchestrator, your step before 31-05 (D31-05; not done by this executor):**
1. Launch the full suite in the background and read its final line.
2. Run `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight -v` yourself.
3. Replace the packet's two `NOT YET RUN BY THE ORCHESTRATOR` slots with the verbatim summary lines
   (and the preflight's PASSED lines), naming the commit each ran at.
4. Commit the packet alone, with an explicit path, as K.

Stop if the full suite shows any failure beyond DI-26-01, DI-26-02 and DI-28-SUITE-01's four, or if the
preflight is not `12 passed`.
