---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 05
subsystem: governance / pre-registration
tags: [pre-registration, re-pin, checkpoint-2, R67-08, DPIN-02, DOUT-01]
requires: ["C67-R2 e02f8faa8d (checkpoint 2 ruling, orchestrator)", "67-PREREG.md (C67-PR 6546d86c1c)"]
provides: ["67-PREREG-2.md: site values and red nodes with the approved digest", "67-UNCHANGED-RECORD.md: R67-08 reasons and PLAN_BASE sha256 per file"]
affects: [67-06, 67-07, 67-08, 67-09, 67-10, 67-11]
tech-stack:
  added: []
  patterns: ["method scripts extracted by sha256 from the committed record; only the placeholder line changed", "record written by code from SCRATCH outputs"]
key-files:
  created:
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-PREREG-2.md
    - .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-UNCHANGED-RECORD.md
  modified: []
decisions:
  - "No ruling was made here. Checkpoint 2 was ruled by the developer in the orchestrator's AskUserQuestion (C67-R2); this plan only checked the record"
metrics:
  tasks: 3 (Task 1 orchestrator-run)
  files: 3
  completed: 2026-11-29
---

# Phase 67 Plan 05: re-measurement with the approved digest, and the R67-08 record -- Summary

Checkpoint 2 approved the 2.0.3 profile digest `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`.
I re-ran the 67-02 measurement with the placeholder digest replaced by that approved value, and nothing else changed.
The set of moved harness sites, the red-node set, the run-id residual and every control came out equal to
67-PREREG.md. The new site values are pre-registered in 67-PREREG-2.md (C67-PR2), committed alone. The R67-08 reasons
are recorded with each file's sha256 at PLAN_BASE in 67-UNCHANGED-RECORD.md (C67-U), also committed alone. Nothing
outside `.planning/` was changed.

**No ruling was made here.** Task 1 was performed by the developer through the orchestrator's own AskUserQuestion.

## Rule citation and values

- Cited rule: `.planning/v6.6-DISPATCH-RULE.md` (sha256 `2b91fb9453675976a2c85e646e89c0b175b84b5e01e9157f966ba4b6b4664330`, matched at start)
- PLAN sha256 `913566aff875473130d27594822888f67b8268436dcd3be0ab8e73391a05dd0b` (matched dispatch)
- P0 = `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`; PLANS_COMMIT = `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76` (ancestor: `git rev-list HEAD | grep -cx` = 1)
- PLAN_BASE = `e02f8faa8d1616d067b4b0473095ef56eed930fc` (= C67-R2)
- D67-01 (67-CONTEXT.md, verbatim): "**D67-01 -- Two profile checkpoints.** Checkpoint 1, early: the file choice only (new profile file, leaving `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` and the 45 pinned src files untouched, or an edit of that profile). A plan then builds the 2.0.3 profile in the chosen form and measures its digest. Checkpoint 2: the digest approval, shown with the profile diff. No regeneration starts before checkpoint 2. [Selected: "Two checkpoints (Recommended)"]"
- D67-03 (67-CONTEXT.md, verbatim): "**D67-03 -- A rejection stops the phase.** If the digest is rejected, or an output file is ruled not accepted, that file stays unchanged, the phase pauses, and the developer is asked how to proceed; the answer routes to a gap plan. Nothing downstream of the rejected item lands. [Selected: "Stop and gap-plan (Recommended)"]"
- R67-08 selection (67-PLAN-RULINGS.md, verbatim): "3 phase26 goldens, scripts/preflight.ps1, demo3 design record + W01 ems_pin"

## Commits

| Name | Hash | Name-status |
|------|------|-------------|
| C67-R2 (orchestrator, Task 1) | `e02f8faa8d1616d067b4b0473095ef56eed930fc` | `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-CHECKPOINT-2-DIGEST.md` |
| C67-PR2 (Task 2) | `00a70c6c8b37ce4c6fd5b1d84d7262d9d354ae51` | `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-PREREG-2.md` |
| C67-U (Task 3) | `7004aa3f614bbba945cb5b05fca7a6fdf2fa3708` | `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-UNCHANGED-RECORD.md` |
| SUMMARY | this commit | `A .planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-05-SUMMARY.md` |

## Checkpoint 2 record check

- CP1 selection line: `**Selected (verbatim):** "New profile file (Recommended)"` (R67-02 assumption holds).
- C67-R2 lists only the record.
- `67-05-recordform.py check "$PH67/67-CHECKPOINT-2-DIGEST.md" "$PH67/67-CP2-PACKET.md" 2 7f1d625f...2baa9c`. The
  checker was extracted from 67-03-SUMMARY.md, sha256 `a87948e9...10f5` as recorded. Output (`67-05-check.txt`):
  `ROUTE Approve the digest (Recommended)` / `RECORD_OK`.
- `grep -cx '**Selected (verbatim):** "Approve the digest (Recommended)"'` = 1. Approval, so the plan has no D67-03 stop.

## Set equality (67-PREREG-2.md against 67-PREREG.md)

```
SITES_SAME True
REDS_SAME True
CONTROLS_SAME True
```

| Group | 67-PREREG.md | 67-05 measured | Seconds control / moved |
|-------|--------------|----------------|-------------------------|
| G1 | 52 of 205 | 52 of 205 | 32 / 25 |
| G2 | 12 of 119 | 12 of 119 | 48 / 51 |
| G3 | 42 of 92 | 42 of 92 | 48 / 38 |
| G4 (plain plugin) | 581 of 696 | 581 of 696 | 324 / 332 |
| G4 run id | 175 of 696 | 175 of 696 | - / 299 |
| G5 | 3 of 18 | 3 of 18 | 59 / 34 |
| Harness as a script, plain / wrapped | 20 CHANGED, 29 UNCHANGED, 8 modules; W02 CHANGED, W01 UNCHANGED | the same | 19 / 20 |

- Red nodes are equal by node set and by full line (BASE65 state, outcome, cause). The per-group counts equal the
  headings. The run-id residual is equal line for line. Cause totals: DERIVED 669, HARNESS 3, SCHEMA 7, SEMANTIC 11.
  There is no `UNLISTED` node.
- Controls: every control run passed in full. Each group's control outcomes equal the 67-02 control run's node for
  node. The NEW_SINCE_BASE65 set equals 67-PREREG.md § Controls. No node is GONE. The plain harness `regen.json`
  equals 67-02's byte for byte.
- All 20 CHANGED site values differ from the 67-02 placeholder run's. Every UNCHANGED site equals it.

## New digest values (approved digest, from the wrapped harness `regen.json`)

| Value | E63 (`old`) | Constants unmoved (`plain`) | Approved digest (`new`) |
|-------|-------------|-----------------------------|-------------------------|
| terminal sha256 (W03:66, W04:62, W05:82, W07:456, W07:1967, W08:58, W09:527/1226, W12:179, W13:496; W02 whole) | `991ca255...26b2eb` | `06fbadbd...a3bd` | `6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755` |
| VERIFY_TERMINAL_SHA256 (W07:1567, :3891, :4052, :4058, :4064) | `df48a55d...a9fe` | `d5724340...c1a6` | `72891ff733003475bb26710139499b91371752d1d9ad4b26860cb9960690fc96` |
| VERIFY_RESEALED_SHA256 (W07:1571, :3959, :3986, :4040, :4046) | `106ffe0c...8516` | `7cb22afc...9173` | `f83f648aee933d02063420e0955bd568200164e1545358f44ee878f91f5dbdd6` |
| W02 `docs/run_service/TERMINAL_RECORD_GOLDEN.json` | 9862 B `991ca255...` | 7374 B `06fbadbd...` | 7374 B `6a9c2aa38e3b87837e18ff3bae6dff54addca1c4101e7e6b577dcee55062a755` |
| W01 `docs/ems_v2/ems_v2_run_service_package_golden.json` | - | 28818 B `500a8e73...9704` | UNCHANGED, 28818 B `500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704` |

The full per-site lines, JSON-quoted, are in 67-PREREG-2.md § Site values with the approved digest.

67-PREREG-2.md: 168531 B, 1075 lines, sha256 `6c1340c003128aa8dc95aa1f5e333c5d9d6999794fbfb4d5b8fa0d104e9edc0a`, LF, 0 CR.

## R67-08 record (C67-U)

There are 3 `## ` sections and the selection is quoted verbatim. sha256 at PLAN_BASE, each checked by `git show` and
by length:

| Path | sha256 |
|------|--------|
| phase26-fixture-repository-run | `b31a0b1b...cc20` |
| phase26-substituted-repository-run | `1793448e...7aa8` |
| phase26-target-not-registered-refusal | `eda601d4...bba8` |
| scripts/preflight.ps1 | `c01ec08d...7a0d` |
| docs/demo3/PER_CONTROL_DESIGN_RECORD.json | `275c8f5c...8d60` |
| W01 | `500a8e73...9704` |

The preflight section cites C67-R1's selection. Its 8107 B / `347364b8...` claim was measured against the DEMO-1A
profile at PLAN_BASE.

## SCRATCH scripts

SCRATCH = `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/e7e42d13-c828-455c-87fc-77b371d941de/scratchpad/ph67`

| Script | sha256 |
|--------|--------|
| 67-05-bin/repin67_plugin.py (one line changed) | `58a19ce427fb43033f3fb2bc1dfe1d8635ebf88375f7ff8085ef9b45dbdb5a28` |
| 67-05-bin/repin67_runid_plugin.py (as recorded) | `7139416dfa8c23d9e23fa4c3f4217ba596f29424acaa7d077ba6c9c29f65e5cc` |
| 67-05-bin/67-02-run.py (as recorded) | `4a51ec781568bdf303a8465b18c2d89fc154b26b68171177e4162faa329b4425` |
| 67-05-bin/67-02-regen-wrap.py (as recorded) | `21de0e6540063acf62b6113165c99375dc00d1bbc9ed07c6a5712bad4debfa5f` |
| 67-05-recordform.py | `a87948e93ed992748310f427709a1bca65fbc739e7a2560d30537881f3bc10f5` |
| 67-05-extract.py | `a4c3fd9fae711f988a5fa5f3187c0564a5de647be562fc8c4be0e4e7932dea1a` |
| 67-05-noems.py | `2bcd5e6cc315fd799bc443a207ced03ad1e2b649668cfbdc2ae11269e79e25b8` |
| 67-05-prereg2.py | `5515f807487cabd9c87b97742250c67d0fb6bd81b9610d4b6739a83426101151` |
| 67-05-group.sh | `b172c0f3d2c55fc9ec9a8508ad573082ae6e1eb410ff87bbb7867669cc57fefe` |
| 67-05-regen.sh | `6b5d3505314c00c03b8953655ba570d108cab9c2473f39c0e1c34c0d5b3775da` |
| 67-05-all.sh | `0b0f351778264039e95a0be062d57a5f3023871da5296fb0901f081e5a93fc2e` |

`67-05-noems.txt` printed `SCANNED 13` and then `NO_EMS_TOKEN`, with 0 `HIT` lines. The scan covered
`67-05-*.py`, `repin67_*.py`, `67-05-bin/*.py` and `67-05-*.sh`. The 67-02 scripts were read or imported only, never
modified.

## Delta checks

- Every one of the 13 runs printed `PORC_RUN_SAME`. Each was at most 332 s, under the 900 s limit.
- Each run had a recorded `PowerOnline=True` (`Charging=False`, i.e. on mains).
- `ps` venv python count was 0 before each run and 0 at the end.
- Paths outside `.planning/` changed since PLANS_COMMIT: `0`.
- `UNCHANGED_NOW`.
- CHECK66 `PLANS 34` / `PROBLEMS 0`.
- `PORC_SAME` (268 lines) and `REFS_SAME` held after C67-U.
- `git diff --name-only HEAD -- src tests schemas docs` printed only `tests/demo3_run_request_draft.py` (X67-02).
- No tracked file was written. No git undo verb was used.

## Deviations from Plan (disclosed)

1. **X67-02 (919fe5cc5e).** The pre-existing ` M tests/demo3_run_request_draft.py` is the only output of the
   src/tests/schemas/docs diff check, and its porcelain line is unchanged (PORC_SAME). By X67-02 the check passes.
2. **The record was written by code.** 67-PREREG-2.md was written by `67-05-prereg2.py`, not the Write tool, so
   that 865 node lines (690 red, 175 run-id) were not hand-copied. This is the 67-02 precedent, and the script writes only after
   every comparison holds.
3. **Plugin location and docstring.** The method scripts were extracted into `SCRATCH/67-05-bin/` under their 67-02
   names, so the runner and wrapper import the edited plugin by the same module name without a further edit. The
   plugin's docstring still describes the 67-02 placeholder; only the value line changed.
4. **One chained background job.** The 13 runs went through one background job (`67-05-all.sh`). It runs one
   pytest at a time, checks for zero venv python processes before each, and stops itself on a run over 900 s.
5. **Extra fields in the site lines.** The site lines carry a `plain=` field beside `old=` and `new=`. `old` is
   regen.json's E63 value, and `plain` is the harness's value with the constants unmoved.
6. **Second scan.** The no-EMS scan was re-run after `67-05-prereg2.py` was written. The recorded output is that
   second scan.

## Known Stubs

None.

## Self-Check: PASSED

- 67-PREREG-2.md is in `00a70c6c8b` and 67-UNCHANGED-RECORD.md is in `7004aa3f61`, each the commit's only path.
- `SITES_SAME True`, `REDS_SAME True`, `CONTROLS_SAME True` and the site-values heading each count 1.
- 67-UNCHANGED-RECORD.md has 3 `## ` sections and the verbatim selection count is 1.
