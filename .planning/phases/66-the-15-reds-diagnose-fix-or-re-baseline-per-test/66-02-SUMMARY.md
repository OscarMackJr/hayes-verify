---
phase: 66-the-15-reds-diagnose-fix-or-re-baseline-per-test
plan: 02
subsystem: governance / v6.6 diagnosis record (DRED-01)
tags: [diagnosis, DRED-01, D66-03, D66-04, D66-05, R66-E1, R66-E2, R66-E3, scratch-clone-rehearsal]
requires: [C66-C bd07c42720 (Phase 66 seam), PLANS_COMMIT 239aaadcb1, revised 66-02-PLAN.md 8caf9e4bf3]
provides: ["66-DIAGNOSIS.md: 15 rows, five candidate fixes as exact digest-pinned pairs, machine-read block (FIXDIGEST, COMBINED, MID23, SHARDNOTE) for 66-03"]
affects: [66-03 (fill / fillcheck / rehearse read this record)]
key-files:
  created:
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-DIAGNOSIS.md
    - .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-02-SUMMARY.md
  modified: []
decisions:
  - "No decision. 66-DIAGNOSIS.md proposes; it rules on nothing (D66-03)."
metrics:
  completed: 2026-11-28
  tasks: 3
  commits: 2
---

# Phase 66 Plan 02: diagnosis of the 15 reds, with whole-file clone rehearsals of F4a, F7a, F8a, F13a, F14a -- Summary

66-DIAGNOSIS.md records all 15 reds. Each row carries the BASE65 shard, the outcome at F, F641, BASE65 and the
research-fresh run, the four E-line digests, the verbatim BASE65 E lines, the cause class, the cause, the evidence and
a proposed disposition. It also records the five candidate fixes as exact old/new pairs against the P0 bytes, with
before, after and diff digests. Every fix was applied only inside a scratch clone of PLAN_BASE overlaid with the
working tree's developer paths (R66-05), and rehearsed against every reader of the file it edits. The 66-03 answered
forms were rehearsed against the record. **66-DIAGNOSIS.md proposes; it rules on nothing (D66-03).**

Rule cited: `.planning/v6.6-DISPATCH-RULE.md`. This plan's permitted paths are 66-DIAGNOSIS.md and this SUMMARY.

## Fixed values

- P0 = `60db307156e339c9ba4a45324dcc4c4f88be07c9`; PLANS_COMMIT = `239aaadcb1e071d0a6764bc89f98e76e0dbeba21`;
  C66-C = `bd07c42720f74e2eb6e95453926934f149398c5c`.
- PLAN_BASE = `e483914eb896b50476f0d31289e36396a99b4a3f` (HEAD when 66-02 first started; the clone's HEAD).
- Orchestrator-only `.planning` commits above PLAN_BASE during this plan (not counted; the plan counts only
  `^docs(66-02):` subjects): `3217fdfc2a` (R66-E1), `b72a93c5e7` (R66-E2), `8caf9e4bf3` (the revised plan, sha256
  `760e64e88e64e80c5d5792739ef836e67e1ecc1cc6dc39e23760eaf500481130`), `364d05d924` (R66-E3). Each touches only
  `.planning/phases/66-.../` files; `git diff --name-only PLAN_BASE HEAD -- . ':!.planning'` printed nothing.
- SCRATCH = `C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02`;
  its parent holds no `ems` entry (count 0).

## Rulings in force

- R66-01 .. R66-05 (66-PLAN-RULINGS.md). R66-04 "Keep the label (Recommended)"; R66-05 "Permit the overlay copy
  (Recommended)": the 25 `-uall` developer src/tests entries were read and copied into the clone only.
- R66-E1 "Ruled command fix, resume (Recommended)" (`3217fdfc2a`): the `-vv` measurement re-run as `-rA -vv`.
- R66-E2 "Revise 66-02, re-check, resume (Recommended)" (`b72a93c5e7`): the plan was revised (`8caf9e4bf3`).
- R66-E3 "Pin the 48 as clone artifacts (Recommended)" (`364d05d924`): see § R66-E3 substitution.

## The three stops and the resumes

1. **STOP 1 (Task 1, the `-vv` run).** The plan's `-q -rA -vv` ran at net `-v`; the list was truncated
   (`'EXTERNAL_REPOSITORIES_MODIFIED'` E-line count 0 against 2). Output `66-02-vv-out.txt`, sha256
   `539ed5aa640f2e1928f5cbe3b91d917c96f87b6be01599d709f27211f23f3338` (kept, disclosed). Ruled R66-E1; the re-run
   `-rA -vv` (`66-02-vv2-out.txt`, sha256 `8714a516ff070ed84d50a8e0357db564bac41b7ecac065280be8b946a74f4a7c`, `2
   failed in 428.36s`) is the file of record: `['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED']`,
   so MID23 = `'ems_latest_tag'`.
2. **STOP 2 (Task 1, overlay-collect).** All shard figures 0: a doubled `-q`, and the clone collect interrupted by
   `tests/test_demo0_population_gate_mutation_kills.py` (module-scope resolution of the sibling ems clone). Ruled
   R66-E2; the plan was revised.
3. **STOP 3 (Task 1, the base run).** `NODES BASE65 958 RUN 958` but `ARTIFACTS 48` (`40 failed, 906 passed, 12
   errors in 651.61s`), including 3 nodes of F14a's own file. Ruled R66-E3.

**Resume under R66-E2.** `sha256sum -c 66-02-reuse.sha` printed `OK` for all 14 files (output below), so these were
reused: the six before-snapshots (taken at PLAN_BASE), vv, vv2, clean-part, clone-out, overlay-out, and the clone
(`66-02-clone.py check` -> `CHECK_OK`). Everything else was re-run: extraction (19 digests), gate, pins, readers,
elines, the clone refusal legs, the real-tree collect and every later step.

## R66-E3 substitution (disclosed)

The base run's 48 artifact nodes are the pinned clone baseline. Pinned: `66-02-base-out.txt` sha256
`d860e5b52af2265e5ae687551378ff3c6b958aae3d57a57aee4afb9351cc9809`, `66-02-base-judge.txt` sha256
`20b515a75872acb42bebc3627cf15806c69540ce6e952993508ad37d4a4fd702`, and the 48-node list
`66-02-artifacts.txt` (node, BASE65 outcome, clone outcome), sha256
`0293180f02d05fa735ed8a2e6c237b1c060c55bd987f4647cf3b1efe99821916`, written by `66-02-artifacts.py pin`
(the list is in § Outputs). By file: `test_v6_closing_packet.py` 29, `test_demo3_fixture_run_launcher.py` 13,
`test_v62_closing_packet.py` 3, `test_demo1b_contracts.py` 2 (one renamed parametrize id: real-path id absent, clone-path
id present), `test_demo1a_phase28_governance.py` 1. Diagnosed causes (clone environment, not code): the clone has no
`.venv` (`FileNotFoundError: [WinError 2]`), no sibling ems (`ApplicabilityPreconditionError ... is not a confirmed
g...`), objects outside its cloned refs (`git show exited 128`, `cat-file blob ... failed`), and a path-bearing node id.

Places where the R66-E3 reading was applied (and only for exactly the pinned 48):
- Task 1 acceptance `NODES BASE65 958 RUN 958` then `FAITHFUL`: read as `NODES BASE65 958 RUN 958` then `ARTIFACTS 48`
  equal to the pinned list.
- Nothing else needed it. Every fix run's `66-02-judge.py delta` judges against this base run restricted to the run's
  files, so the 48 must recur unchanged by the judge's own unchanged logic (a 49th artifact or a change to one of the
  48 would be `DIFF changed` / `DIFF gone` / `DIFF new` -> `DELTA_DIFFERS`); the renamed `test_demo1b_contracts.py` id
  is matched by the same clone-path id in each run. As extra evidence each run also has a
  `66-02-artifacts.py check` output (`ARTIFACTS_SAME`). `66-02-applied.py`, `66-02-diagcheck.py`, fill, fillcheck and
  rehearse read no FAITHFUL value.

## R66-E4 and R66-E5 readings (disclosed)

- **R66-E4** (`a9584b4ac4`, "Pin as stand-in artifact (Recommended)"). In f13a and all only,
  `tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` goes FAILED with
  `untracked manifest file gained: tests/test_v66_ruled_reds.py`. This is the consequence of the uncommitted stand-in;
  no pin was edited. f13a was not re-run (judge `f26cf3e7...`, output `9776ac01...`). Evidence:
  `66-02-artifacts.py e4 f13a` -> `E4_OK` (`66-02-f13a-e4.txt`, sha256
  `d16fa3c0590dde7c04fa6a4d1c4108a1815f65725e71ad8eeb503a7c6870c7f6`). The registry plan must show the node PASSED in
  the real tree with `tests/test_v66_ruled_reds.py` and its R66-03 row in one commit, or STOP. This is written into
  row #13, `## Fix F13a`, the preface and SHARDNOTE (R66-C13's question carries `{SHARDNOTE}`, so the fill carries it).
- **R66-E5** (`d97f2e0f1b`, "Pin #14 + E-line audit (Recommended)"). In f14a and all only, #14 stays FAILED with
  `v62_closing_gate.CarryScanError: git show exited 128`. f14a was not re-run (judge `7819c67f...`, output
  `4ba8567f...`). Evidence: `66-02-artifacts.py accept f14a` -> `ACCEPT_OK` (`66-02-f14a-e5.txt`, sha256
  `6c4423a6c04a36366c55a2a57ffd3b25e1f1e00495a671047f631da9e48ae55f`); `accept all` checks R66-E4 and R66-E5 together
  -> `ACCEPT_OK` (`66-02-all-accept.txt`, sha256 `6202d6435d68a9d3fe6fd83a50107f310c14a89db6d1501306f0d815ebf6303c`).
  Negative legs (`66-02-e4neg-out.txt`, sha256 `aba7c4884b1dbfde81e97399bd9bdcadcffbd222c78a6fb5794919d3fb38b44c`):
  `accept f7a` refused, `e4 f14a` refused, `accept f14a` with a wrong NODES line refused. Row #14, `## Fix F14a` and the
  preface say the clone cannot prove F14a's fix of #14, that it is proven only by research's in-memory real-tree
  rehearsal, and that F14a's fix plan must show #14 PASSED in the real tree, or STOP.
- **Limit of the fill (disclosed, not resolved here).** R66-C14 and R66-C15 carry only the `{F14a}` placeholder, which
  `66-03-rulings.py fill` builds from FIXDIGEST lines alone. The R66-E3/E5 disclosure therefore reaches those two
  checkpoint questions only through the 66-DIAGNOSIS.md rows that 66-03 shows beside each batch, not through the filled
  question text, unless 66-03's pinned question set is changed (outside 66-02).
- `66-02-artifacts.py` final sha256: see § Scratch scripts.

## E-line audit (R66-E5; no run)

`66-02-audit.txt` sha256 `9a628b12223a1bd6414d5d76c3cbac853373b241a4462361ba95171117979a15`, written by
`66-02-audit.py` from `66-02-base-out.txt` (`d860e5b5...`) and `66-02-elines.json`:

| Red | Clone base E lines vs BASE65 | Runs that judged it |
|---|---|---|
| #4 | MATCH except the clone's root path in the `where exists` line | f4a (flipped), f4a-neg (other E line: the planted extra directory, by design) |
| #7 | MATCH | f7a, f78 (flipped) |
| #8 | MATCH | f8a, f78 (flipped) |
| #13 | MATCH | f13a (flipped) |
| #14 | DIFFERS: clone `CarryScanError: git show exited 128`; BASE65 `At index 2006 diff: b'2' != b'e'` | f14a: same clone E line (pinned, R66-E5) |
| #15 | MATCH | f14a (flipped) |

So the five DELTA_OK runs and f13a relied only on target reds whose clone cause equals the real cause (#4 up to the
root path); only #14 did not, and it is pinned by R66-E5 and disclosed in its row. The first audit script draft
mis-parsed blocks (it read a long-name header with one leading underscore and traceback separators wrongly, and
merged same-named tests of different files); it was corrected before the pinned output above, and the final
script is pinned below.

## Rehearsal matrix results (clone only)

| Run | Judge | NODES | Reading | APPLIED |
|---|---|---|---|---|
| base | ARTIFACTS 48 (R66-E3 pinned) | BASE65 958 RUN 958 | R66-E3 | -- |
| f4a | DELTA_OK | BASE 599 RUN 599 NEW 0 FLIPS 1 | -- | F4a `4432b672...` |
| f4a-neg | DELTA_OK | BASE 599 RUN 599 NEW 0 FLIPS 0 | -- | F4a `4432b672...` |
| f7a | DELTA_OK | BASE 150 RUN 150 NEW 0 FLIPS 1 | -- | F7a `69141d4f...96f1` (= the plan's pin) |
| f8a | DELTA_OK | BASE 150 RUN 150 NEW 0 FLIPS 1 | -- | F8a `76db92c6...` |
| f78 | DELTA_OK | BASE 150 RUN 150 NEW 0 FLIPS 2 | -- | F7a+F8a `c6650bc7...` (COMBINED) |
| f13a | DELTA_DIFFERS, accepted | BASE 221 RUN 235 NEW 14 FLIPS 1 | R66-E4 `E4_OK` | F13a `053e0e5b...` |
| f14a | DELTA_DIFFERS, accepted | BASE 115 RUN 115 NEW 0 FLIPS 2 | R66-E5 `ACCEPT_OK` | F14a T `3a339e82...`, M `16fdc898...` |
| all | DELTA_DIFFERS, accepted | BASE 958 RUN 972 NEW 14 FLIPS 6 | R66-E4+E5 `ACCEPT_OK` | 5 lines |

Every run: procs `0`, `ARTIFACTS_SAME` for the R66-E3 48, `RESTORE_OK`. APPLIED lines 13. overlay-collect2 is
byte-equal to overlay-collect (57/1534/1628/1498/1285/3404, 9406, `SHARDCOUNT_OK`). Lint over the four fixed `.py`
copies (`66-02-lint/G.py P.py T.py M.py`): `All checks passed!`, `RUFF_RC=0`; no `lint` name among `66-02-*.py`.

Task 2 verify under the readings: `grep -l '^DELTA_OK'` counts 5 (the plan's literal 8 is met as 5 + the three runs
accepted under R66-E4/E5); DIFF lines appear only in the f13a (1), f14a (1) and all (2) judges, each exactly a ruled
line; no `-exit.txt` lacks `PYTEST_EXIT=`; `SRCTESTS_SAME`, `SRCDIFF_SAME`; 0 `docs(66-02):` commits before C66-D.

## Task 1 results

`GATE_OK`; 19 extraction digests equal; `PINS_OK`; `READERS_OK`; elines sha256 `ef39c708...14ae`; vv2 list line
count 2; real-tree collect `PYTEST_EXIT=0`, `9426 tests collected`, `RC_WROTE_NOTHING`, count sha256 `34ce64b1...f1f3b`,
ignored-module nodes 20; `CLONE_REFUSED` 2, `NEG_NOTHING_CREATED`; `CHECK 66-02-clone HEAD
e483914eb896b50476f0d31289e36396a99b4a3f OVERLAY 25` once in each of `66-02-check-out.txt` and
`66-02-check2-out.txt`, `CHECK_OK` twice; `STRIP_OK`; clean collect 9360 (= the prediction); `OVERLAY_SAME`;
overlay-collect 9406 exactly; stand-in run directory `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/STAND_IN.txt`
in the clone, named from the clone's own consumption record (key `run_directory`); base `HAYES_VERIFY_FILE` inside the
clone; standin-collect `14 tests collected`.

## Task 3 results

- Record generator `66-02-record.py`: `RECORDCHECK_OK`. Passes: (1) without COMPUTED lines -> diagcheck printed the 7
  COMPUTED lines (`66-02-diagcheck1-out.txt`); (2) with them -> `66-02-applied.py` `COMBINED_SEEN 2`, `APPLIED_OK`;
  (3) with the applied output -> fill `FILL_OK`, fillcheck `FILLCHECK_OK` (real FILL_OK, one-line / unfenced /
  outside-section FILL_REFUSED), rehearse `REHEARSE_OK`, CR-stripped sha256
  `658db18c55d7e2f3ed10234b619c270a23d7ad87e31fdbe7b93c9190ad131727` (= `rehearse-output`); (4) final ->
  diagcheck `ROWS 15`, every ROW OK, `COMBINED OK`, `DIAG_OK`; fill over the final record `FILL_OK`, the same filled
  bytes.
- The record: 15 `## #` rows; clean-clone line count 2; SHARDNOTE `clean 9360` count 1; the pinned F7a FIXDIGEST line
  count 1; `MID23 'ems_latest_tag'` count 1; 0 CR bytes; the files with demo0 outcome lines are exactly
  `66-02-vv-out.txt 66-02-vv2-out.txt`; the `../ems` count over AUTHORED is 0.
- **C66-D** = `9155463335` (`docs(66-02): diagnosis of the 15 reds with rehearsed candidate fixes (DRED-01, D66-03,
  D66-04, D66-05)`), name-status exactly
  `A	.planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-DIAGNOSIS.md`.
- After-snapshots (porc, count, diff, srctests, srcdiff, refs) each equal their before file. The clone
  `$SCRATCH/66-02-clone` was deleted after confirming its path is under SCRATCH (`CLONE_DELETED`).

## 15-row diagnosis (proposals only)

| # | Node (short) | Cause class | Proposed disposition | Pinned files of the fix |
|---|---|---|---|---|
| 1 | source_classifier::candidate_source | ENVIRONMENTAL (A1) | Re-baseline | -- |
| 2 | demo0_summary::stale_provenance | ENVIRONMENTAL (MID23 `'ems_latest_tag'`; A6) | Re-baseline | -- |
| 3 | demo0_summary::every_provenance | ENVIRONMENTAL | Re-baseline | -- |
| 4 | cert_gate_record::replay_output | ENVIRONMENTAL | Re-baseline, as #5/#6 (F4a offered) | `tests/test_demo1a_certification_gate_record.py` (R66-P05) |
| 5 | cert_replay::each_golden | ENVIRONMENTAL | Re-baseline (blocked by the cert blob pin) | -- |
| 6 | cert_replay::shadowed | ENVIRONMENTAL | Re-baseline (blocked) | -- |
| 7 | profile_boundaries::module_scope | STALE_PIN | Fix F7a | `tests/test_demo1a_profile_boundaries.py` (R66-P02) |
| 8 | profile_boundaries::routing_exemptions | STALE_PIN | Fix F8a | same file (R66-P02) |
| 9-11 | readonly_proof (3) | ENVIRONMENTAL (A3) | Re-baseline | never-edited src/docs |
| 12 | reconciliation::fresh_build | ENVIRONMENTAL | Re-baseline | `docs/demo1a/` record (never-edited) |
| 13 | shard_partition::collected_counts | STALE_PIN | Fix F13a (R66-E4 disclosed) | `tests/suite_shards.json` (R66-P01) |
| 14 | v62_packet::render | TEST_DEFECT | Fix F14a (R66-E5: clone cannot prove it) | `tests/v62_closing_packet.py`, `tests/test_v62_closing_packet.py` (R66-P03/P04) |
| 15 | v62_packet::every_sweep | TEST_DEFECT | Fix F14a | same |

## Disclosures

- A1: #1's reason code is not measured (no agent reads the sibling clone; #1 not run). A3: the reflog truncation
  cause is recorded as Unknown. A6: EMS frozen at 2.0.3 `1544dc1`, from memory. A2 is settled by vv2.
- The ignored module `tests/test_demo0_population_gate_mutation_kills.py` (20 shard-5 nodes) in every clone collect.
- Clone ARTIFACTS (R66-E3, 48), the R66-E4 node and the R66-E5 node, as above. SHARDNOTE carries the shard figures.
- F4a's rehearsal used a one-file stand-in run directory; its fix plan must run set G in the real tree before
  committing. F14a's fix plan must run the whole of `tests/test_v62_closing_packet.py` in the real tree and show #14
  PASSED there.

## Agent picks (each "Agent pick (not a ruling)")

- Agent pick (not a ruling): the record format details beyond the plan's prefixes (preface, sources table, Rehearsals
  layout, SHARDNOTE wording).
- Agent pick (not a ruling): the fix wording of F4a, F8a, F13a and F14a (the plan's shapes); F7a is the plan's exact
  text.
- Agent pick (not a ruling): the matrix driver `66-02-runstep.sh`, `66-02-artifacts.py` (pin, check, e4, accept) and
  `66-02-audit.py` as the R66-E3/E4/E5 evidence forms.
- Agent pick (not a ruling): the stand-in forms (run directory `STAND_IN.txt`; the f4a-neg extra directory
  `evidence/demo1a_runs/EXTRA-66-02/EXTRA.txt`).
- Agent pick (not a ruling): the clone method (one `--no-hardlinks` clone of PLAN_BASE, reused across resumes).
- Agent pick (not a ruling): the `ems`-beside-SCRATCH check as `ls -A "$(dirname "$SCRATCH")" | grep -cx ems` (0),
  because the plan's `test ! -e` form names the guarded literal.

## Deviations and incidents

1. First run: a stray `cat > /dev/null` and a short heredoc script ran during the first vv pytest; the `cat` was
   killed. Since then every script was written with the Write tool.
2. f4a-neg was launched with a trailing `&` inside a foreground call instead of `run_in_background` (procs written as
   0 before launch; one pytest at a time held). Every later run used `run_in_background`.
3. Waiting used foreground `until` loops on a step/exit file (moved to the background by the harness); they ran no
   python and wrote nothing.
4. The audit script was corrected twice before its pinned output (see § E-line audit).
5. The stray `$SCRATCH/want-ext.txt` (sorted expected EXTRACTED lines) remains.
6. No guard-denied command.

66-DIAGNOSIS.md proposes; it rules on nothing (D66-03).

## Outputs (by script, CR stripped)

### 66-02-reuse-out.txt

````text
66-02-porc-before.txt: OK
66-02-count-before.txt: OK
66-02-diff-before.txt: OK
66-02-srctests-before.txt: OK
66-02-srcdiff-before.txt: OK
66-02-refs-before.txt: OK
66-02-vv-out.txt: OK
66-02-vv-exit.txt: OK
66-02-vv2-out.txt: OK
66-02-vv2-exit.txt: OK
66-02-clean-part-out.txt: OK
66-02-clean-part-exit.txt: OK
66-02-clone-out.txt: OK
66-02-overlay-out.txt: OK
````

### 66-02-extract-out.txt

````text
EXTRACTED 66-02-gate.py 06a6ee5db880d1153274016dfb44bb483ec384b3805408b7441607a72f179d7b
EXTRACTED 66-02-elines.py 13a1705d8534cc1e9e59dfa438204a096b8dd76d6382b8e93dab92e8107b8af7
EXTRACTED 66-02-pins.py 44379667bf83e06edba654238703c6d1db5491787e4ea4e8721a71f04e938a00
EXTRACTED 66-02-clone.py 8ad04c97dc461c8bb4475867b18d50397c1918eaf3f890fa750c3eea4038329e
EXTRACTED 66-02-judge.py aad45a266645dca31a065d4b1c4e0f2d930e3a7c7215eae60e769d3e5751097c
EXTRACTED 66-02-shardcount.py cc0e7a9b7b7b40c39dabdef1b53828b5d943927ae3665108a0d243edc4ea6053
EXTRACTED 66-02-standin.py 310287dd1e79b0b7610aa4a9270d2a0e6f75d422942afa7d87daccd64cfa95c4
EXTRACTED 66-02-diagcheck.py cf6eeac955368c550f266cbcb42603b00a95fe39f64f4c6114f623a0957c1146
EXTRACTED 66-02-readers.py 725ac9a2f8a729112d6bf068cf186e310ccd007ae2e760ab9f74be2cb50bb98c
EXTRACTED 66-02-applied.py 2ad26c5b4b187566ba76132ff80722c9a0d8fb0300f51979bfde06a4bf859554
EXTRACTED 66-02-recordcheck.py d373babf3dfc17311469157317f3ebde3c6f5553b96fa00eb0d2f76df12d9646
EXTRACTED 66-02-F7a-P1-old.txt e1955f3c276e0711f054999f18547d5ba160dccd3528510d79968ab4b8306fe7
EXTRACTED 66-02-F7a-P1-new.txt 5c06103cccd95f0b2fbd8d3b870cb99ec47da19f62fa198f250340806705d1b9
EXTRACTED 66-02-F7a-P2-old.txt ff39370f88f949512a62fa7f0d669932541bf14bbd5ba33262b9d1820c437f2f
EXTRACTED 66-02-F7a-P2-new.txt dc4b54399a9cbb8c498557f28c685c576ca56830edebdf745852b0068707755a
EXTRACTED 66-02-real-collect-count-want.txt 34ce64b1d80ad61b17fd1c4be6828f10d2332bcc290425ad1f36c8aed5bf1f3b
EXTRACTED 66-02-reuse.sha ba7ff839a0b08cefc3107af6276a67cbeaadf69f2090a1688bf92467484ed3b5
EXTRACTED 66-03-rulings.py 5f7b00c50b7594e23615571e33224d60666d8048882d2a391e6a46bf66879c72
EXTRACTED 66-03-questions.json 1ebcd5b79d6c433125cc69ed273db9de1cffb2214e713e3b19d83f3a53d25fce
````

### 66-02-gate-out.txt

````text
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-01-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-02-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-03-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-04-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-01-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-02-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-03-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-04-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-05-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-06-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-07-PLAN.md OK
PLAN .planning/phases/65.1-close-gap-regen-pin-and-cr65-w1-w2-inserted/65.1-08-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-01-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-02-PLAN.md OK
PLAN .planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-03-PLAN.md OK
PLANS 16
PROBLEMS 0
STDERR_BYTES 0
SELFTEST_LAST SELF-TEST 58/58
SELFTEST_SHA 7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091
SELFTEST_STDERR_BYTES 0
GATE_OK
````

### 66-02-pins-out.txt

````text
CANDIDATES 15
PIN tests/suite_shards.json regen False wout 0 cert 0 consumption 0 base True
PIN tests/test_demo1a_profile_boundaries.py regen False wout 0 cert 0 consumption 1 base True
PIN tests/test_v62_closing_packet.py regen False wout 3 cert 0 consumption 0 base True
PIN tests/v62_closing_packet.py regen False wout 0 cert 0 consumption 0 base True
PIN tests/test_demo1a_certification_gate_record.py regen False wout 0 cert 0 consumption 0 base True
PIN tests/test_v66_ruled_reds.py regen False wout 0 cert 0 consumption 0 base False
PINS_LISTED 6
PINS_OK
````

### 66-02-readers-out.txt

````text
SET G files 11 nodes 599 failed 1 :: tests/test_demo1a_certification.py tests/test_demo1a_certification_gate_record.py tests/test_demo1a_phase28_governance.py tests/test_demo1a_w1_gate_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_demo1b_consumption_record.py tests/test_demo1b_go_no_go_gate_record.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_review_gate_record.py tests/test_suite_shard_six_tools.py
SET P files 7 nodes 150 failed 2 :: tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py tests/test_demo1a_profile_boundaries.py tests/test_demo1b_consumption_record.py tests/test_demo1b_contracts.py tests/test_demo3_fixture_run_launcher.py tests/test_demo3_module_surface.py
SET V files 3 nodes 115 failed 2 :: tests/test_v61_closing_packet.py tests/test_v62_closing_packet.py tests/test_v6_closing_packet.py
SET S files 10 nodes 221 failed 3 :: tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py tests/test_suite_shard_completeness.py tests/test_suite_shard_partition.py tests/test_suite_shard_phase45_measurement.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_v62_closing_packet.py
SET ALL files 28 nodes 958 failed 6 :: tests/test_demo1a_certification.py tests/test_demo1a_certification_gate_record.py tests/test_demo1a_control_collectors.py tests/test_demo1a_control_evaluators.py tests/test_demo1a_phase28_governance.py tests/test_demo1a_profile_boundaries.py tests/test_demo1a_w1_gate_record.py tests/test_demo1b_acceptance_gate_record.py tests/test_demo1b_consumption_record.py tests/test_demo1b_contracts.py tests/test_demo1b_go_no_go_gate_record.py tests/test_demo1b_live_target_contract_schema.py tests/test_demo1b_phase30_governance.py tests/test_demo1b_review_gate_record.py tests/test_demo3_debt_pins.py tests/test_demo3_debt_suite_measurement.py tests/test_demo3_fixture_run_launcher.py tests/test_demo3_module_surface.py tests/test_lint_line_length_regression.py tests/test_suite_shard_completeness.py tests/test_suite_shard_partition.py tests/test_suite_shard_phase45_measurement.py tests/test_suite_shard_signed_list.py tests/test_suite_shard_six_measurement.py tests/test_suite_shard_six_tools.py tests/test_v61_closing_packet.py tests/test_v62_closing_packet.py tests/test_v6_closing_packet.py
READERS_OK
````

### 66-02-elines-out.txt

````text
SET F 64-09-shard-1-rerun.txt OK
SET F 64-09-shard-2.txt OK
SET F 64-09-shard-3-rerun.txt OK
SET F 64-09-shard-4.txt OK
SET F 64-09-shard-5.txt OK
SET F 64-09-shard-6.txt OK
NODE #1 F E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 F E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 F E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 F E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 F E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 F E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 F E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 F E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 F E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 F E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 F E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 F E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 F E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 F E 4 sha 1b40f11960feb0eb at tests/test_v62_closing_packet.py:1326
NODE #15 F E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
SET F641 64.1-04-shard-1.txt OK
SET F641 64.1-04-shard-2.txt OK
SET F641 64.1-04-shard-3-rerun.txt OK
SET F641 64.1-04-shard-4.txt OK
SET F641 64.1-04-shard-5.txt OK
SET F641 64.1-04-shard-6.txt OK
NODE #1 F641 E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 F641 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 F641 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 F641 E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 F641 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 F641 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 F641 E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 F641 E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 F641 E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 F641 E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 F641 E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 F641 E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 F641 E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 F641 E 4 sha 67396ba7f22a2814 at tests/test_v62_closing_packet.py:1326
NODE #15 F641 E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
SET BASE65 65-03-shard-1.txt OK
SET BASE65 65-03-shard-2.txt OK
SET BASE65 65-03-shard-3.txt OK
SET BASE65 65-03-shard-4.txt OK
SET BASE65 65-03-shard-5.txt OK
SET BASE65 65-03-shard-6.txt OK
NODE #1 BASE65 E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 BASE65 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 BASE65 E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 BASE65 E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 BASE65 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 BASE65 E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 BASE65 E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 BASE65 E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 BASE65 E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 BASE65 E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 BASE65 E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 BASE65 E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 BASE65 E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 BASE65 E 4 sha 67396ba7f22a2814 at tests/test_v62_closing_packet.py:1326
NODE #15 BASE65 E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
SET FRESH 15-out.txt OK
NODE #1 FRESH E 5 sha eb7b9a66f9269b1b at tests/test_demo0_source_classifier.py:1309
NODE #2 FRESH E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:409
NODE #3 FRESH E 4 sha 8c8b9c3429e49361 at tests/test_demo0_summary.py:404
NODE #4 FRESH E 4 sha 7d9f3a1e7e374323 at tests/test_demo1a_certification_gate_record.py:1549
NODE #5 FRESH E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:315
NODE #6 FRESH E 3 sha 5003a7d21acdf08f at tests/test_demo1a_certification_replay.py:448
NODE #7 FRESH E 2 sha 5f562526d5e868ab at tests/test_demo1a_profile_boundaries.py:1160
NODE #8 FRESH E 5 sha 1e7d25c44fb4daef at tests/test_demo1a_profile_boundaries.py:1052
NODE #9 FRESH E 2 sha 9df97ffb83228547 at tests/test_demo1a_readonly_proof.py:1151
NODE #10 FRESH E 1 sha 45a32b3a6c1ec4f9 at tests/test_demo1a_readonly_proof.py:524
NODE #11 FRESH E 1 sha 96b4444a9461a6a9 at tests/test_demo1a_readonly_proof.py:491
NODE #12 FRESH E 4 sha f2a00d7e5fd754fb at tests/test_demo1a_reconciliation.py:750
NODE #13 FRESH E 4 sha 72b545d58f77d1f8 at tests/test_suite_shard_partition.py:396
NODE #14 FRESH E 4 sha 67396ba7f22a2814 at tests/test_v62_closing_packet.py:1326
NODE #15 FRESH E 4 sha 8fe717c26926edfc at tests/test_v62_closing_packet.py:1349
AGREE #1 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #2 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #3 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #4 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #5 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #6 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #7 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #8 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #9 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #10 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #11 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #12 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #13 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
AGREE #14 with-BASE65 ['BASE65', 'F641', 'FRESH']
AGREE #15 with-BASE65 ['BASE65', 'F', 'F641', 'FRESH']
ELINES_OK
````

### 66-02-vv-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-vv2-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-real-collect-procs.txt

````text
0
````

### 66-02-real-collect-exit.txt

````text
PYTEST_EXIT=0
````

### 66-02-real-collect-count.txt

````text
SHARD shard-1 57 recorded 46
SHARD shard-2 1534 recorded 1493
SHARD shard-3 1628 recorded 1151
SHARD shard-4 1498 recorded 1497
SHARD shard-5 1305 recorded 1305
SHARD shard-6 3404 recorded 3371
TOTAL 9426 recorded 9387
COLLECTED_LINE 9426
SHARDCOUNT_OK
````

### 66-02-cloneneg-out.txt

````text
CLONE_REFUSED dest inside the repository, existing, or beside an ems entry C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\scratchpad\66-02\66-02-neg\c
CLONE_REFUSED dest inside the repository, existing, or beside an ems entry C:\temp\standars\hayes-verify\.planning\x
````

### 66-02-clone-out.txt

````text
CLONE 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f
CLONE_OK
EXIT 0
````

### 66-02-overlay-out.txt

````text
OVERLAY M tests/demo3_run_request_draft.py 124adcc7c0cf71407fab8dc1d4ab64decbb0d6ce8f7df7ac551ae9ebf11b2e05
OVERLAY ?? src/hayes_verify/evaluator_families/__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
OVERLAY ?? src/hayes_verify/evaluator_families/dependency_supply_chain.py 9b03ff59750d20f393b27e1459d51ef1d7ceffc0f38a4bc07067fa15beeac97a
OVERLAY ?? src/hayes_verify/evaluator_families/documentation_governance.py 9cb68e79f37083253eb7e79df9909605c32cca3ee5944cf500f880ec3e25c87b
OVERLAY ?? src/hayes_verify/evaluator_families/github_branch_policy.py 92572abf472ac41ed551b476e689f3b17314b786b45bf66b331eab4c608ee5b3
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_configuration.py 4e107513f0b2da4a946fa12072da713d01572293a7c60f603dad61b901bed650
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_monitoring.py 9fa3bdddeeb60c43f1dda1db96df290a829a7b91c280b4cb99fdb1c86e5e7f82
OVERLAY ?? src/hayes_verify/evaluator_families/github_workflow_ci.py bd930c539a712e1c7f4a756fd38d94443c6ae4b19b41c9f5c8aa8cba9e364110
OVERLAY ?? src/hayes_verify/evaluator_families/release_integrity.py 00fbe043ea5dde83194f1f340900f2c188f097cad77aae18d21b44e39da3f986
OVERLAY ?? src/hayes_verify/evaluator_families/repository_filesystem.py a9da11dec635a7ee0c07848d38d6d00861d5f3baf195407b9830b48dc423a803
OVERLAY ?? src/hayes_verify/evaluator_families/test_quality.py 054b6cbf020e6c6db2ddcb5eb67fc4be4652aa86d00c1aa1a2aedfb878c484b4
OVERLAY ?? src/hayes_verify/evaluator_registry.py 9fa40a8010dfccb487791e1a9759875d73fd88dd5f2a0c195a831db1f5de03d0
OVERLAY ?? tests/test_dependency_supply_chain_family.py 8d63476be46f052ed37e420e8917a5fef1578e355d854b73cd5511a256aa63cf
OVERLAY ?? tests/test_documentation_governance_family.py 3133f53aeea92862c64810b088b962da2c9a294c58e1caf8c1b3c359b3009a56
OVERLAY ?? tests/test_evaluator_registry.py a3f906298671c88b8e039f4eed35afd1e7f07fadc68066574b9d84debc56828b
OVERLAY ?? tests/test_github_branch_policy_family.py e9a38e9b1e1639342dad90b089ed0b1d72d6024e732b9c4a4558ed3f3c3e61d9
OVERLAY ?? tests/test_github_security_monitoring_family.py db50d1c9ca0eac428f076a9ff08c94c83c23c700162aeeec4e5a563599512d02
OVERLAY ?? tests/test_github_workflow_ci_ctrl030_ctrl039.py 5ee3a8fac215593946da8a7ed926bc87ab557305808ef103d05f120f90afae9e
OVERLAY ?? tests/test_github_workflow_ci_family.py 81fbf39974c6abaa8cdce48dc9fe88524c567e7c05bee045e98d5a16d05eadf0
OVERLAY ?? tests/test_release_integrity_family.py 5c1ba77cd746f2c75776224fcd3f23b93fa884f6dba9505939a12742897d74ff
OVERLAY ?? tests/test_repository_filesystem_ctrl011_ctrl017.py 6611663d2b003114e1ba67eb4f04e8dde261113da47e99f64fdd967a2579f825
OVERLAY ?? tests/test_repository_filesystem_family.py f553131b29ecd7eeaddab730080afe0e067c41d6b1fe9f53c9a4be76653a7261
OVERLAY ?? tests/test_repository_filesystem_registry_promotion.py 103d444ea1e1688cc2abb215d5ba3bade562af287b914fe17a54fa1388757a38
OVERLAY ?? tests/test_test_quality_ctrl026_ctrl032_ctrl060.py 2d628fdafc69d3043e684b147336a615a00c5794348c2778d967d3b462295241
OVERLAY ?? tests/test_test_quality_family.py e3e139bb1641e16ca8e01ea0145b1795e5b62ad751602d726360f1da70aace0d
OVERLAY 66-02-clone 25
OVERLAY_OK
````

### 66-02-check-out.txt

````text
CHECK 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f OVERLAY 25
CHECK_OK
````

### 66-02-strip-out.txt

````text
STRIP_OK
````

### 66-02-clean-collect-procs.txt

````text
0
````

### 66-02-clean-collect-exit.txt

````text
PYTEST_EXIT=0
````

### 66-02-clean-collect-count.txt

````text
SHARD shard-1 57 recorded 46
SHARD shard-2 1524 recorded 1493
SHARD shard-3 1624 recorded 1151
SHARD shard-4 1495 recorded 1497
SHARD shard-5 1273 recorded 1305
SHARD shard-6 3387 recorded 3371
TOTAL 9360 recorded 9387
COLLECTED_LINE 9360
SHARDCOUNT_OK
````

### 66-02-clean-part-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-overlay2-out.txt

````text
OVERLAY M tests/demo3_run_request_draft.py 124adcc7c0cf71407fab8dc1d4ab64decbb0d6ce8f7df7ac551ae9ebf11b2e05
OVERLAY ?? src/hayes_verify/evaluator_families/__init__.py e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
OVERLAY ?? src/hayes_verify/evaluator_families/dependency_supply_chain.py 9b03ff59750d20f393b27e1459d51ef1d7ceffc0f38a4bc07067fa15beeac97a
OVERLAY ?? src/hayes_verify/evaluator_families/documentation_governance.py 9cb68e79f37083253eb7e79df9909605c32cca3ee5944cf500f880ec3e25c87b
OVERLAY ?? src/hayes_verify/evaluator_families/github_branch_policy.py 92572abf472ac41ed551b476e689f3b17314b786b45bf66b331eab4c608ee5b3
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_configuration.py 4e107513f0b2da4a946fa12072da713d01572293a7c60f603dad61b901bed650
OVERLAY ?? src/hayes_verify/evaluator_families/github_security_monitoring.py 9fa3bdddeeb60c43f1dda1db96df290a829a7b91c280b4cb99fdb1c86e5e7f82
OVERLAY ?? src/hayes_verify/evaluator_families/github_workflow_ci.py bd930c539a712e1c7f4a756fd38d94443c6ae4b19b41c9f5c8aa8cba9e364110
OVERLAY ?? src/hayes_verify/evaluator_families/release_integrity.py 00fbe043ea5dde83194f1f340900f2c188f097cad77aae18d21b44e39da3f986
OVERLAY ?? src/hayes_verify/evaluator_families/repository_filesystem.py a9da11dec635a7ee0c07848d38d6d00861d5f3baf195407b9830b48dc423a803
OVERLAY ?? src/hayes_verify/evaluator_families/test_quality.py 054b6cbf020e6c6db2ddcb5eb67fc4be4652aa86d00c1aa1a2aedfb878c484b4
OVERLAY ?? src/hayes_verify/evaluator_registry.py 9fa40a8010dfccb487791e1a9759875d73fd88dd5f2a0c195a831db1f5de03d0
OVERLAY ?? tests/test_dependency_supply_chain_family.py 8d63476be46f052ed37e420e8917a5fef1578e355d854b73cd5511a256aa63cf
OVERLAY ?? tests/test_documentation_governance_family.py 3133f53aeea92862c64810b088b962da2c9a294c58e1caf8c1b3c359b3009a56
OVERLAY ?? tests/test_evaluator_registry.py a3f906298671c88b8e039f4eed35afd1e7f07fadc68066574b9d84debc56828b
OVERLAY ?? tests/test_github_branch_policy_family.py e9a38e9b1e1639342dad90b089ed0b1d72d6024e732b9c4a4558ed3f3c3e61d9
OVERLAY ?? tests/test_github_security_monitoring_family.py db50d1c9ca0eac428f076a9ff08c94c83c23c700162aeeec4e5a563599512d02
OVERLAY ?? tests/test_github_workflow_ci_ctrl030_ctrl039.py 5ee3a8fac215593946da8a7ed926bc87ab557305808ef103d05f120f90afae9e
OVERLAY ?? tests/test_github_workflow_ci_family.py 81fbf39974c6abaa8cdce48dc9fe88524c567e7c05bee045e98d5a16d05eadf0
OVERLAY ?? tests/test_release_integrity_family.py 5c1ba77cd746f2c75776224fcd3f23b93fa884f6dba9505939a12742897d74ff
OVERLAY ?? tests/test_repository_filesystem_ctrl011_ctrl017.py 6611663d2b003114e1ba67eb4f04e8dde261113da47e99f64fdd967a2579f825
OVERLAY ?? tests/test_repository_filesystem_family.py f553131b29ecd7eeaddab730080afe0e067c41d6b1fe9f53c9a4be76653a7261
OVERLAY ?? tests/test_repository_filesystem_registry_promotion.py 103d444ea1e1688cc2abb215d5ba3bade562af287b914fe17a54fa1388757a38
OVERLAY ?? tests/test_test_quality_ctrl026_ctrl032_ctrl060.py 2d628fdafc69d3043e684b147336a615a00c5794348c2778d967d3b462295241
OVERLAY ?? tests/test_test_quality_family.py e3e139bb1641e16ca8e01ea0145b1795e5b62ad751602d726360f1da70aace0d
OVERLAY 66-02-clone 25
OVERLAY_OK
````

### 66-02-check2-out.txt

````text
CHECK 66-02-clone HEAD e483914eb896b50476f0d31289e36396a99b4a3f OVERLAY 25
CHECK_OK
````

### 66-02-overlay-collect-procs.txt

````text
0
````

### 66-02-overlay-collect-exit.txt

````text
PYTEST_EXIT=0
````

### 66-02-overlay-collect-count.txt

````text
SHARD shard-1 57 recorded 46
SHARD shard-2 1534 recorded 1493
SHARD shard-3 1628 recorded 1151
SHARD shard-4 1498 recorded 1497
SHARD shard-5 1285 recorded 1305
SHARD shard-6 3404 recorded 3371
TOTAL 9406 recorded 9387
COLLECTED_LINE 9406
SHARDCOUNT_OK
````

### 66-02-rundir-out.txt

````text
RUNDIR_KEY run_directory evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698
RUNDIR_MADE evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/STAND_IN.txt
RUNDIR_OK
````

### 66-02-base-procs.txt

````text
0
````

### 66-02-base-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-base-judge.txt

````text
SUMMARY 66-02-base-out.txt 40 failed, 906 passed, 12 errors in 651.61s (0:10:51)
DIFF tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin BASE65 PASSED RUN FAILED
DIFF tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] BASE65 None RUN PASSED
DIFF tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] BASE65 PASSED RUN None
DIFF tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path BASE65 PASSED RUN FAILED
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else BASE65 PASSED RUN ERROR
DIFF tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing BASE65 PASSED RUN ERROR
DIFF tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet BASE65 PASSED RUN FAILED
DIFF tests/test_v62_closing_packet.py::test_the_disclosures_are_present BASE65 PASSED RUN FAILED
DIFF tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone BASE65 PASSED RUN FAILED
DIFF tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures BASE65 PASSED RUN FAILED
NODES BASE65 958 RUN 958
ARTIFACTS 48
````

### 66-02-fixesgen-out.txt

````text
PAIR F7a-P1 5c06103cccd95f0b
PAIR F7a-P2 dc4b54399a9cbb8c
PAIR F8a-P1 1cc614fd6f74943f
PAIR F8a-P2 8d5cdb31140e2a1c
PAIR F8a-P3 0c45a5bd3bafd016
PAIR F14a-T1 9f6bc6b73f53c903
PAIR F14a-M1 d880b579d5137506
PAIR F4a-G1 daefd44fa15b9838
PAIR F13a-S1 09aa18d08bf8b397
PAIR F13a-S2 fbb3afbbb33936b0
PAIR F13a-S3 48d5aac8ca263473
PAIR F13a-S4 30e6d5e4ff90fa11
PAIR F13a-S5 3775d1653dd9675c
PAIR F13a-S6 fff4291faa993061
PAIR F13a-S7 e13e08b0250642ee
FIXES 5571 0929ad49c453971582a0e396ebd1bdee16338bcdd70be65f429996290b1b41c3
FIXESGEN_OK
````

### 66-02-p0blobs-out.txt

````text
P0BLOB g tests/test_demo1a_certification_gate_record.py 229201 22330bfbe8aec2351e68763d5fd22a4b84bcb2f4565bd97895abe313dabf41b1
P0BLOB p tests/test_demo1a_profile_boundaries.py 62912 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4
P0BLOB s tests/suite_shards.json 16280 cc7296357b0968aa4516bd603f926b4b7b7852f150cd0fdf52cbbd93e8b3ffce
P0BLOB t tests/test_v62_closing_packet.py 64016 fb40391dcc97157568b37607aac70ebc5162b2e55672f1ed8acc6a97fb535d35
P0BLOB m tests/v62_closing_packet.py 79892 479519133329f3e8f21aa7a81776f540508becd6577ac94ba2e58f4cf74a18aa
P0BLOBS_OK
````

### 66-02-standin-collect-procs.txt

````text
0
````

### 66-02-standin-collect-exit.txt

````text
PYTEST_EXIT=0
````

### 66-02-standin-collect-out.txt

````text
HAYES_VERIFY_FILE C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02/66-02-clone/src/hayes_verify/__init__.py
tests/test_v66_ruled_reds.py::test_stand_in_node[0]
tests/test_v66_ruled_reds.py::test_stand_in_node[1]
tests/test_v66_ruled_reds.py::test_stand_in_node[2]
tests/test_v66_ruled_reds.py::test_stand_in_node[3]
tests/test_v66_ruled_reds.py::test_stand_in_node[4]
tests/test_v66_ruled_reds.py::test_stand_in_node[5]
tests/test_v66_ruled_reds.py::test_stand_in_node[6]
tests/test_v66_ruled_reds.py::test_stand_in_node[7]
tests/test_v66_ruled_reds.py::test_stand_in_node[8]
tests/test_v66_ruled_reds.py::test_stand_in_node[9]
tests/test_v66_ruled_reds.py::test_stand_in_node[10]
tests/test_v66_ruled_reds.py::test_stand_in_node[11]
tests/test_v66_ruled_reds.py::test_stand_in_node[12]
tests/test_v66_ruled_reds.py::test_stand_in_node[13]

14 tests collected in 0.09s
````

### 66-02-f4a-procs.txt

````text
0
````

### 66-02-f4a-apply-out.txt

````text
APPLIED F4a tests/test_demo1a_certification_gate_record.py 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7
APPLY_OK
````

### 66-02-f4a-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f4a-restrict.txt

````text
RESTRICTED 599 2 failed, 597 passed
RESTRICT_OK
````

### 66-02-f4a-judge.txt

````text
SUMMARY 66-02-f4a-base.txt 2 failed, 597 passed in 0.00s
SUMMARY 66-02-f4a-out.txt 1 failed, 598 passed in 166.85s (0:02:46)
NODES BASE 599 RUN 599 NEW 0 FLIPS 1
DELTA_OK
````

### 66-02-f4a-restore.txt

````text
RESTORED tests/test_demo1a_certification_gate_record.py SAME
RESTORE_OK
````

### 66-02-f4a-step.txt

````text
STEP f4a exit PYTEST_EXIT=1 judge DELTA_OK artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f4a-neg-procs.txt

````text
0
````

### 66-02-f4a-neg-apply-out.txt

````text
APPLIED F4a tests/test_demo1a_certification_gate_record.py 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7
APPLY_OK
````

### 66-02-f4a-neg-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f4a-neg-restrict.txt

````text
RESTRICTED 599 2 failed, 597 passed
RESTRICT_OK
````

### 66-02-f4a-neg-judge.txt

````text
SUMMARY 66-02-f4a-neg-base.txt 2 failed, 597 passed in 0.00s
SUMMARY 66-02-f4a-neg-out.txt 2 failed, 597 passed in 169.55s (0:02:49)
NODES BASE 599 RUN 599 NEW 0 FLIPS 0
DELTA_OK
````

### 66-02-f4a-neg-restore.txt

````text
RESTORED tests/test_demo1a_certification_gate_record.py SAME
RESTORE_OK
````

### 66-02-f4a-neg-step.txt

````text
STEP f4a-neg exit PYTEST_EXIT=1 judge DELTA_OK artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f7a-procs.txt

````text
0
````

### 66-02-f7a-apply-out.txt

````text
APPLIED F7a tests/test_demo1a_profile_boundaries.py 69141d4f7de7f3aa0448b7ef47fbf962cb0c8e720468ec37a4e4dddc25f796f1
APPLY_OK
````

### 66-02-f7a-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f7a-restrict.txt

````text
RESTRICTED 150 3 failed, 135 passed, 12 error
RESTRICT_OK
````

### 66-02-f7a-judge.txt

````text
SUMMARY 66-02-f7a-base.txt 3 failed, 135 passed, 12 error in 0.00s
SUMMARY 66-02-f7a-out.txt 2 failed, 136 passed, 12 errors in 56.00s
NODES BASE 150 RUN 150 NEW 0 FLIPS 1
DELTA_OK
````

### 66-02-f7a-restore.txt

````text
RESTORED tests/test_demo1a_profile_boundaries.py SAME
RESTORE_OK
````

### 66-02-f7a-step.txt

````text
STEP f7a exit PYTEST_EXIT=1 judge DELTA_OK artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f8a-procs.txt

````text
0
````

### 66-02-f8a-apply-out.txt

````text
APPLIED F8a tests/test_demo1a_profile_boundaries.py 76db92c65791ef759c0ba3a896e2af9424a4e461fb513b3c48a1b7c47736da55
APPLY_OK
````

### 66-02-f8a-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f8a-restrict.txt

````text
RESTRICTED 150 3 failed, 135 passed, 12 error
RESTRICT_OK
````

### 66-02-f8a-judge.txt

````text
SUMMARY 66-02-f8a-base.txt 3 failed, 135 passed, 12 error in 0.00s
SUMMARY 66-02-f8a-out.txt 2 failed, 136 passed, 12 errors in 54.66s
NODES BASE 150 RUN 150 NEW 0 FLIPS 1
DELTA_OK
````

### 66-02-f8a-restore.txt

````text
RESTORED tests/test_demo1a_profile_boundaries.py SAME
RESTORE_OK
````

### 66-02-f8a-step.txt

````text
STEP f8a exit PYTEST_EXIT=1 judge DELTA_OK artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f78-procs.txt

````text
0
````

### 66-02-f78-apply-out.txt

````text
APPLIED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
APPLY_OK
````

### 66-02-f78-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f78-restrict.txt

````text
RESTRICTED 150 3 failed, 135 passed, 12 error
RESTRICT_OK
````

### 66-02-f78-judge.txt

````text
SUMMARY 66-02-f78-base.txt 3 failed, 135 passed, 12 error in 0.00s
SUMMARY 66-02-f78-out.txt 1 failed, 137 passed, 12 errors in 54.59s
NODES BASE 150 RUN 150 NEW 0 FLIPS 2
DELTA_OK
````

### 66-02-f78-restore.txt

````text
RESTORED tests/test_demo1a_profile_boundaries.py SAME
RESTORE_OK
````

### 66-02-f78-step.txt

````text
STEP f78 exit PYTEST_EXIT=1 judge DELTA_OK artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f13a-procs.txt

````text
0
````

### 66-02-f13a-apply-out.txt

````text
APPLIED F13a tests/suite_shards.json 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16
APPLY_OK
````

### 66-02-f13a-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f13a-restrict.txt

````text
RESTRICTED 221 6 failed, 215 passed
RESTRICT_OK
````

### 66-02-f13a-judge.txt

````text
SUMMARY 66-02-f13a-base.txt 6 failed, 215 passed in 0.00s
SUMMARY 66-02-f13a-out.txt 6 failed, 229 passed in 358.28s (0:05:58)
DIFF changed tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned PASSED -> FAILED
NODES BASE 221 RUN 235 NEW 14 FLIPS 1
DELTA_DIFFERS
````

### 66-02-f13a-restore.txt

````text
RESTORED tests/suite_shards.json SAME
RESTORE_OK
````

### 66-02-f13a-step.txt

````text
STEP f13a exit PYTEST_EXIT=1 judge DELTA_DIFFERS artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f14a-procs.txt

````text
0
````

### 66-02-f14a-apply-out.txt

````text
APPLIED F14a tests/test_v62_closing_packet.py 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04
APPLIED F14a tests/v62_closing_packet.py 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18
APPLY_OK
````

### 66-02-f14a-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-f14a-restrict.txt

````text
RESTRICTED 115 34 failed, 81 passed
RESTRICT_OK
````

### 66-02-f14a-judge.txt

````text
SUMMARY 66-02-f14a-base.txt 34 failed, 81 passed in 0.00s
SUMMARY 66-02-f14a-out.txt 33 failed, 82 passed in 404.29s (0:06:44)
DIFF flip tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs BASE FAILED RUN FAILED
NODES BASE 115 RUN 115 NEW 0 FLIPS 2
DELTA_DIFFERS
````

### 66-02-f14a-restore.txt

````text
RESTORED tests/test_v62_closing_packet.py SAME
RESTORED tests/v62_closing_packet.py SAME
RESTORE_OK
````

### 66-02-f14a-step.txt

````text
STEP f14a exit PYTEST_EXIT=1 judge DELTA_DIFFERS artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-all-procs.txt

````text
0
````

### 66-02-all-apply-out.txt

````text
APPLIED F4a tests/test_demo1a_certification_gate_record.py 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7
APPLIED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
APPLIED F13a tests/suite_shards.json 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16
APPLIED F14a tests/test_v62_closing_packet.py 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04
APPLIED F14a tests/v62_closing_packet.py 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18
APPLY_OK
````

### 66-02-all-exit.txt

````text
PYTEST_EXIT=1
````

### 66-02-all-restrict.txt

````text
RESTRICTED 958 40 failed, 906 passed, 12 error
RESTRICT_OK
````

### 66-02-all-judge.txt

````text
SUMMARY 66-02-all-base.txt 40 failed, 906 passed, 12 error in 0.00s
SUMMARY 66-02-all-out.txt 36 failed, 924 passed, 12 errors in 658.27s (0:10:58)
DIFF flip tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs BASE FAILED RUN FAILED
DIFF changed tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned PASSED -> FAILED
NODES BASE 958 RUN 972 NEW 14 FLIPS 6
DELTA_DIFFERS
````

### 66-02-all-restore.txt

````text
RESTORED tests/suite_shards.json SAME
RESTORED tests/test_demo1a_certification_gate_record.py SAME
RESTORED tests/test_demo1a_profile_boundaries.py SAME
RESTORED tests/test_v62_closing_packet.py SAME
RESTORED tests/v62_closing_packet.py SAME
RESTORE_OK
````

### 66-02-all-step.txt

````text
STEP all exit PYTEST_EXIT=1 judge DELTA_DIFFERS artifacts ARTIFACTS_SAME restore RESTORE_OK clone-status 1
````

### 66-02-f4a-neg-neg.txt

````text
RUNDIR_NEG evidence/demo1a_runs/EXTRA-66-02
RUNDIR_OK
RUNDIR_UNNEG absent
RUNDIR_OK
````

### 66-02-ruff-out.txt

````text
All checks passed!
````

### 66-02-ruff-rc.txt

````text
RUFF_RC=0
````

### 66-02-overlay-collect2-procs.txt

````text
0
````

### 66-02-overlay-collect2-exit.txt

````text
PYTEST_EXIT=0
````

### 66-02-overlay-collect2-count.txt

````text
SHARD shard-1 57 recorded 46
SHARD shard-2 1534 recorded 1493
SHARD shard-3 1628 recorded 1151
SHARD shard-4 1498 recorded 1497
SHARD shard-5 1285 recorded 1305
SHARD shard-6 3404 recorded 3371
TOTAL 9406 recorded 9387
COLLECTED_LINE 9406
SHARDCOUNT_OK
````

### 66-02-record-out.txt

````text
RECORD 129471 167b931dd192c4d6dbf4abd4d12cfc350b36c91520f582b8370fade11820d9f8 computed 7 mid 'ems_latest_tag'
RECORD_OK
````

### 66-02-recordcheck-out.txt

````text
RECORDCHECK_OK
````

### 66-02-diagcheck1-out.txt

````text
ROWS 15
ROW #1 OK
ROW #2 OK
ROW #3 OK
ROW #4 OK
ROW #5 OK
ROW #6 OK
CLEAN #7 FAILED E 2
ROW #7 OK
ROW #8 OK
ROW #9 OK
ROW #10 OK
ROW #11 OK
ROW #12 OK
CLEAN #13 FAILED E 1
ROW #13 OK
ROW #14 OK
ROW #15 OK
COMPUTED FIXDIGEST F4a tests/test_demo1a_certification_gate_record.py 22330bfbe8aec2351e68763d5fd22a4b84bcb2f4565bd97895abe313dabf41b1 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7 1e2c44df9f2bb254f31701aad54e58398dcafe9632319e27e43f37561f93eee4
FIX F4a G pairs 1 BAD
COMPUTED FIXDIGEST F7a tests/test_demo1a_profile_boundaries.py 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4 69141d4f7de7f3aa0448b7ef47fbf962cb0c8e720468ec37a4e4dddc25f796f1 4c7451b179960e7d27a9892266a1e6afc547950cfc6a88272a8e81b4d304ee9f
FIX F7a P pairs 2 BAD
COMPUTED FIXDIGEST F8a tests/test_demo1a_profile_boundaries.py 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4 76db92c65791ef759c0ba3a896e2af9424a4e461fb513b3c48a1b7c47736da55 90005e122285043693bd680bd549b9f231fcf02e09b01b069b11813239cd7da5
FIX F8a P pairs 3 BAD
COMPUTED FIXDIGEST F13a tests/suite_shards.json cc7296357b0968aa4516bd603f926b4b7b7852f150cd0fdf52cbbd93e8b3ffce 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16 a49b87b8d5d4d9c29b9112946e97d4a635f8fbe6e1ff307d32ee9ae4078ad17d
FIX F13a S pairs 7 BAD
COMPUTED FIXDIGEST F14a tests/test_v62_closing_packet.py fb40391dcc97157568b37607aac70ebc5162b2e55672f1ed8acc6a97fb535d35 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04 cbc4ff0638c9459bd3f3ac600649237b57db0c222e0b0ee9aa86d870b669726f
FIX F14a T pairs 1 BAD
COMPUTED FIXDIGEST F14a tests/v62_closing_packet.py 479519133329f3e8f21aa7a81776f540508becd6577ac94ba2e58f4cf74a18aa 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18 c9c1094b358966716b3fa9378c948dae558ca9ecd06a4c98721582c65cee9651
FIX F14a M pairs 1 BAD
FIXSECTION F4a OK
FIXSECTION F7a OK
FIXSECTION F8a OK
FIXSECTION F13a OK
FIXSECTION F14a OK
COMPUTED COMBINED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
COMBINED BAD
PROBLEM fix F4a tests/test_demo1a_certification_gate_record.py: pairs, diff block, machine-read line or def names
PROBLEM fix F7a tests/test_demo1a_profile_boundaries.py: pairs, diff block, machine-read line or def names
PROBLEM fix F8a tests/test_demo1a_profile_boundaries.py: pairs, diff block, machine-read line or def names
PROBLEM fix F13a tests/suite_shards.json: pairs, diff block, machine-read line or def names
PROBLEM fix F14a tests/test_v62_closing_packet.py: pairs, diff block, machine-read line or def names
PROBLEM fix F14a tests/v62_closing_packet.py: pairs, diff block, machine-read line or def names
PROBLEM combined F7a+F8a digest
PROBLEM record lacks REHEARSE_OK
PROBLEM record lacks APPLIED_OK
DIAG_PROBLEMS 9
````

### 66-02-applied-out.txt

````text
MATCH 66-02-all-apply-out.txt F4a tests/test_demo1a_certification_gate_record.py OK
MATCH 66-02-all-apply-out.txt F7a+F8a tests/test_demo1a_profile_boundaries.py OK
MATCH 66-02-all-apply-out.txt F13a tests/suite_shards.json OK
MATCH 66-02-all-apply-out.txt F14a tests/test_v62_closing_packet.py OK
MATCH 66-02-all-apply-out.txt F14a tests/v62_closing_packet.py OK
MATCH 66-02-f13a-apply-out.txt F13a tests/suite_shards.json OK
MATCH 66-02-f14a-apply-out.txt F14a tests/test_v62_closing_packet.py OK
MATCH 66-02-f14a-apply-out.txt F14a tests/v62_closing_packet.py OK
MATCH 66-02-f4a-apply-out.txt F4a tests/test_demo1a_certification_gate_record.py OK
MATCH 66-02-f4a-neg-apply-out.txt F4a tests/test_demo1a_certification_gate_record.py OK
MATCH 66-02-f78-apply-out.txt F7a+F8a tests/test_demo1a_profile_boundaries.py OK
MATCH 66-02-f7a-apply-out.txt F7a tests/test_demo1a_profile_boundaries.py OK
MATCH 66-02-f8a-apply-out.txt F8a tests/test_demo1a_profile_boundaries.py OK
COMBINED_SEEN 2
APPLIED_OK
````

### 66-02-fill-out.txt

````text
FILLED 43ac7ecfb46c0de0ced5363778fd8f710e9b646714fc1c7b1a25685ad6e53ba2
FILL_OK
````

### 66-02-fillcheck-out.txt

````text
FILLCHECK real FILL_OK
FILLCHECK one-line FILL_REFUSED
FILLCHECK unfenced FILL_REFUSED
FILLCHECK outside-section FILL_REFUSED
FILLCHECK_OK
````

### 66-02-rehearse-out.txt

````text
MIX all-fix DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 6 REBASELINED 9 OTHER 0 | PHASE PROCEED | PARSE_OK
  TEST #4 R66-C04 FIX F4a
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX all-rebaseline DURABILITY R66-D13 NOT_ASKED | COUNTS FIXED 0 REBASELINED 15 OTHER 0 | PHASE PROCEED | PARSE_OK
MIX recommended DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 5 REBASELINED 10 OTHER 0 | PHASE PROCEED | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX recommended-f4a DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 6 REBASELINED 9 OTHER 0 | PHASE PROCEED | PARSE_OK
  TEST #4 R66-C04 FIX F4a
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX label-disagree DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 4 REBASELINED 10 OTHER 1 | PHASE PAUSE R66-C07 | PARSE_OK
  TEST #7 R66-C07 OTHER (not an offered label; ask again)
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX partial DURABILITY R66-D13 NOT_ASKED | COUNTS FIXED 1 REBASELINED 6 OTHER 8 | PHASE PAUSE R66-C08,R66-C09,R66-C10,R66-C11,R66-C12,R66-C13,R66-C14,R66-C15 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 UNRULED
  TEST #9 R66-C09 UNRULED
  TEST #10 R66-C10 UNRULED
  TEST #11 R66-C11 UNRULED
  TEST #12 R66-C12 UNRULED
  TEST #13 R66-C13 UNRULED
  TEST #14 R66-C14 UNRULED
  TEST #15 R66-C15 UNRULED
MIX refuse-file DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 4 REBASELINED 10 OTHER 1 | PHASE PAUSE R66-C13 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a BLOCKED R66-P01
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX pause-one DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 5 REBASELINED 9 OTHER 1 | PHASE PAUSE R66-C09 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #9 R66-C09 PAUSE
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX no-durability DURABILITY R66-D13 UNRULED | COUNTS FIXED 5 REBASELINED 10 OTHER 0 | PHASE PAUSE R66-D13 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
MIX split-f14a DURABILITY R66-D13 Standing re-record rule (Recommended) | SPLIT F14a selected for R66-C14 of R66-C14,R66-C15 | COUNTS FIXED 4 REBASELINED 11 OTHER 0 | PHASE PAUSE R66-C14,R66-C15 | PARSE_OK
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
MIX request-fix DURABILITY R66-D13 Standing re-record rule (Recommended) | COUNTS FIXED 5 REBASELINED 9 OTHER 1 | PHASE PAUSE R66-C02 | PARSE_OK
  TEST #2 R66-C02 REQUEST_FIX (pauses; a later checkpoint)
  TEST #7 R66-C07 FIX F7a
  TEST #8 R66-C08 FIX F8a
  TEST #13 R66-C13 FIX F13a
  TEST #14 R66-C14 FIX F14a
  TEST #15 R66-C15 FIX F14a
TAMPER question-edited PARSE_REFUSED R66-C01 subject, question or options differ from the question set
TAMPER cr-byte PARSE_REFUSED CR byte
TAMPER file-item-unneeded PARSE_REFUSED R66-P01 asked although no selected fix edits tests/suite_shards.json
REHEARSE_OK
````

### 66-02-diagcheck-out.txt

````text
ROWS 15
ROW #1 OK
ROW #2 OK
ROW #3 OK
ROW #4 OK
ROW #5 OK
ROW #6 OK
CLEAN #7 FAILED E 2
ROW #7 OK
ROW #8 OK
ROW #9 OK
ROW #10 OK
ROW #11 OK
ROW #12 OK
CLEAN #13 FAILED E 1
ROW #13 OK
ROW #14 OK
ROW #15 OK
COMPUTED FIXDIGEST F4a tests/test_demo1a_certification_gate_record.py 22330bfbe8aec2351e68763d5fd22a4b84bcb2f4565bd97895abe313dabf41b1 4432b672088a5491e75da0a85c8dc6dfeac6d88c0af26cdfed6db9f322f9c3c7 1e2c44df9f2bb254f31701aad54e58398dcafe9632319e27e43f37561f93eee4
FIX F4a G pairs 1 OK
COMPUTED FIXDIGEST F7a tests/test_demo1a_profile_boundaries.py 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4 69141d4f7de7f3aa0448b7ef47fbf962cb0c8e720468ec37a4e4dddc25f796f1 4c7451b179960e7d27a9892266a1e6afc547950cfc6a88272a8e81b4d304ee9f
FIX F7a P pairs 2 OK
COMPUTED FIXDIGEST F8a tests/test_demo1a_profile_boundaries.py 8722b76c4c9c211ca13511aea5e5a16d446a3e1140cc46d918c85b17f21748d4 76db92c65791ef759c0ba3a896e2af9424a4e461fb513b3c48a1b7c47736da55 90005e122285043693bd680bd549b9f231fcf02e09b01b069b11813239cd7da5
FIX F8a P pairs 3 OK
COMPUTED FIXDIGEST F13a tests/suite_shards.json cc7296357b0968aa4516bd603f926b4b7b7852f150cd0fdf52cbbd93e8b3ffce 053e0e5b1b077822a632b566e7f5b246fbeecec5bc6113a5d1412cb2ce2d0c16 a49b87b8d5d4d9c29b9112946e97d4a635f8fbe6e1ff307d32ee9ae4078ad17d
FIX F13a S pairs 7 OK
COMPUTED FIXDIGEST F14a tests/test_v62_closing_packet.py fb40391dcc97157568b37607aac70ebc5162b2e55672f1ed8acc6a97fb535d35 3a339e823d27d8466b255fa8d926713df8e879456c205b5a108fbf947f0d1d04 cbc4ff0638c9459bd3f3ac600649237b57db0c222e0b0ee9aa86d870b669726f
FIX F14a T pairs 1 OK
COMPUTED FIXDIGEST F14a tests/v62_closing_packet.py 479519133329f3e8f21aa7a81776f540508becd6577ac94ba2e58f4cf74a18aa 16fdc898e76e83cfc0dfad8fa4c16186fb7a34149911f8e1bc090a3e558b5a18 c9c1094b358966716b3fa9378c948dae558ca9ecd06a4c98721582c65cee9651
FIX F14a M pairs 1 OK
FIXSECTION F4a OK
FIXSECTION F7a OK
FIXSECTION F8a OK
FIXSECTION F13a OK
FIXSECTION F14a OK
COMPUTED COMBINED F7a+F8a tests/test_demo1a_profile_boundaries.py c6650bc76aa8e70cbac6f02cc96703fa2a3b668feeb48ff0981b88efaf9ca4cf
COMBINED OK
DIAG_OK
````

### 66-02-vv-out.txt

````text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0 -- C:\temp\standars\hayes-verify\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collecting ... collected 2 items

tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected FAILED [ 50%]
tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value FAILED [100%]

================================== FAILURES ===================================
__________________ test_a_stale_provenance_value_is_detected __________________

    def test_a_stale_provenance_value_is_detected() -> None:
        committed = _committed_summary()
>       assert _provenance_mismatches(committed) == []
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',...
E         
E         ...Full output truncated (3 lines hidden), use '-vv' to show

tests\test_demo0_summary.py:409: AssertionError
__________ test_every_provenance_entry_resolves_to_the_emitted_value __________

    def test_every_provenance_entry_resolves_to_the_emitted_value() -> None:
>       assert _provenance_mismatches(_committed_summary()) == []
E       AssertionError: assert ['ems_commit'...IES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',...
E         
E         ...Full output truncated (3 lines hidden), use '-vv' to show

tests\test_demo0_summary.py:404: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value
======================== 2 failed in 429.77s (0:07:09) ========================
````

### 66-02-vv2-out.txt

````text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-8.4.2, pluggy-1.6.0 -- C:\temp\standars\hayes-verify\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\temp\standars\hayes-verify
configfile: pyproject.toml
collecting ... collected 2 items

tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected FAILED [ 50%]
tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value FAILED [100%]

================================== FAILURES ===================================
__________________ test_a_stale_provenance_value_is_detected __________________

    def test_a_stale_provenance_value_is_detected() -> None:
        committed = _committed_summary()
>       assert _provenance_mismatches(committed) == []
E       AssertionError: assert ['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',
E         +     'ems_latest_tag',
E         +     'EXTERNAL_REPOSITORIES_MODIFIED',
E         + ]

tests\test_demo0_summary.py:409: AssertionError
__________ test_every_provenance_entry_resolves_to_the_emitted_value __________

    def test_every_provenance_entry_resolves_to_the_emitted_value() -> None:
>       assert _provenance_mismatches(_committed_summary()) == []
E       AssertionError: assert ['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED'] == []
E         
E         Left contains 3 more items, first extra item: 'ems_commit'
E         
E         Full diff:
E         - []
E         + [
E         +     'ems_commit',
E         +     'ems_latest_tag',
E         +     'EXTERNAL_REPOSITORIES_MODIFIED',
E         + ]

tests\test_demo0_summary.py:404: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected - AssertionError: assert ['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED'] == []
  
  Left contains 3 more items, first extra item: 'ems_commit'
  
  Full diff:
  - []
  + [
  +     'ems_commit',
  +     'ems_latest_tag',
  +     'EXTERNAL_REPOSITORIES_MODIFIED',
  + ]
FAILED tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value - AssertionError: assert ['ems_commit', 'ems_latest_tag', 'EXTERNAL_REPOSITORIES_MODIFIED'] == []
  
  Left contains 3 more items, first extra item: 'ems_commit'
  
  Full diff:
  - []
  + [
  +     'ems_commit',
  +     'ems_latest_tag',
  +     'EXTERNAL_REPOSITORIES_MODIFIED',
  + ]
======================== 2 failed in 428.36s (0:07:08) ========================
````

### 66-02-artifacts-pin-out.txt

````text
ARTIFACTS 48 0293180f02d05fa735ed8a2e6c237b1c060c55bd987f4647cf3b1efe99821916
ARTIFACTS_PINNED
````

### 66-02-artifacts.txt

````text
tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin	PASSED	FAILED
tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json]	None	PASSED
tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json]	PASSED	None
tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path	PASSED	FAILED
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else	PASSED	ERROR
tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing	PASSED	ERROR
tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet	PASSED	FAILED
tests/test_v62_closing_packet.py::test_the_disclosures_are_present	PASSED	FAILED
tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways	PASSED	FAILED
tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value	PASSED	FAILED
tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route	PASSED	FAILED
tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests	PASSED	FAILED
tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source	PASSED	FAILED
tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section	PASSED	FAILED
tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source	PASSED	FAILED
tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone	PASSED	FAILED
tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree	PASSED	FAILED
tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value	PASSED	FAILED
tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository	PASSED	FAILED
tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs	PASSED	FAILED
tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output	PASSED	FAILED
tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone	PASSED	FAILED
tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures	PASSED	FAILED
````

### 66-02-f13a-e4.txt

````text
E4 f13a single extra flip OK
E4 f13a NODES line OK
E4 f13a E line OK
E4 f13a artifacts OK
E4 f13a FAILED line OK
E4_OK
````

### 66-02-f14a-e5.txt

````text
ACCEPT f14a DIFF lines exactly the ruled ones OK
ACCEPT f14a NODES line OK
ACCEPT f14a artifacts OK
ACCEPT f14a E5 E line OK
ACCEPT_OK
````

### 66-02-all-accept.txt

````text
ACCEPT all DIFF lines exactly the ruled ones OK
ACCEPT all NODES line OK
ACCEPT all artifacts OK
ACCEPT all E4 E line OK
ACCEPT all E5 E line OK
ACCEPT_OK
````

### 66-02-e4neg-out.txt

````text
ACCEPT_REFUSED run f7a
E4_REFUSED run f14a is not f13a or all
ACCEPT f14a DIFF lines exactly the ruled ones OK
ACCEPT f14a NODES line BAD
ACCEPT f14a artifacts OK
ACCEPT f14a E5 E line OK
ACCEPT_REFUSED
````

### 66-02-audit-out.txt

````text
AUDIT #4 MATCH_EXCEPT_CLONE_ROOT_PATH clone-E 4 base65-E 4 runs f4a:no-failure-block f4a-neg:other
AUDIT #7 MATCH clone-E 2 base65-E 2 runs f7a:no-failure-block f78:no-failure-block
AUDIT #8 MATCH clone-E 5 base65-E 5 runs f8a:no-failure-block f78:no-failure-block
AUDIT #13 MATCH clone-E 4 base65-E 4 runs f13a:no-failure-block
AUDIT #14 DIFFERS clone-E 1 base65-E 4 runs f14a:same-as-clone-base
AUDIT #15 MATCH clone-E 4 base65-E 4 runs f14a:no-failure-block

--- #4 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
clone base E lines:
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02/66-02-clone') / 'evidence/demo1a_runs').exists
BASE65 E lines:
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence/demo1a_runs').exists
--- #7 tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
clone base E lines:
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
BASE65 E lines:
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
--- #8 tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set
clone base E lines:
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
--- #13 tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
clone base E lines:
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
--- #14 tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
clone base E lines:
E           v62_closing_gate.CarryScanError: git show exited 128
BASE65 E lines:
E       AssertionError: assert b'# Phase 55 ...N-RECORD.**\n' == b'# Phase 55 ...N-RECORD.**\n'
E         
E         At index 2006 diff: b'2' != b'e'
E         Use -v to get more diff
--- #15 tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep
clone base E lines:
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
AUDIT_SHA 9a628b12223a1bd6414d5d76c3cbac853373b241a4462361ba95171117979a15
AUDIT_DONE
````

### 66-02-audit.txt

````text
AUDIT #4 MATCH_EXCEPT_CLONE_ROOT_PATH clone-E 4 base65-E 4 runs f4a:no-failure-block f4a-neg:other
AUDIT #7 MATCH clone-E 2 base65-E 2 runs f7a:no-failure-block f78:no-failure-block
AUDIT #8 MATCH clone-E 5 base65-E 5 runs f8a:no-failure-block f78:no-failure-block
AUDIT #13 MATCH clone-E 4 base65-E 4 runs f13a:no-failure-block
AUDIT #14 DIFFERS clone-E 1 base65-E 4 runs f14a:same-as-clone-base
AUDIT #15 MATCH clone-E 4 base65-E 4 runs f14a:no-failure-block

--- #4 tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
clone base E lines:
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02/66-02-clone') / 'evidence/demo1a_runs').exists
BASE65 E lines:
E           AssertionError: evidence/demo1a_runs
E           assert not True
E            +  where True = exists()
E            +    where exists = (WindowsPath('C:/temp/standars/hayes-verify') / 'evidence/demo1a_runs').exists
--- #7 tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set
clone base E lines:
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
BASE65 E lines:
E       AssertionError: assert 62 == 60
E        +  where 62 = len({'aa4_evidence_contract.py', 'aa4_fixture_evidence_provider.py', 'aa4_git_object_provider.py', 'aa4_github_app_launcher.py', 'aa4_live_runtime.py', 'aa4_real_evidence.py', ...})
--- #8 tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set
clone base E lines:
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert {'aa4_github_...trix.py', ...} == frozenset({'a...rix.py', ...})
E         
E         Extra items in the left set:
E         'ems_v2_decision_reader.py'
E         Use -v to get more diff
--- #13 tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor
clone base E lines:
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert ['shard count...63, not 9387'] == []
E         
E         Left contains one more item: 'shard counts sum to 8863, not 9387'
E         Use -v to get more diff
--- #14 tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs
clone base E lines:
E           v62_closing_gate.CarryScanError: git show exited 128
BASE65 E lines:
E       AssertionError: assert b'# Phase 55 ...N-RECORD.**\n' == b'# Phase 55 ...N-RECORD.**\n'
E         
E         At index 2006 diff: b'2' != b'e'
E         Use -v to get more diff
--- #15 tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep
clone base E lines:
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
BASE65 E lines:
E       AssertionError: assert ['code: code ...ed from HEAD'] == []
E         
E         Left contains 2 more items, first extra item: 'code: code figure exit_codes: the packet holds 1 line(s) for it, not exactly the line computed from HEAD'
E         Use -v to get more diff
````

### 66-02-f4a-artcheck.txt

````text
ARTIFACT SAME tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin pinned FAILED run FAILED
ARTIFACTS_SAME
````

### 66-02-f4a-neg-artcheck.txt

````text
ARTIFACT SAME tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin pinned FAILED run FAILED
ARTIFACTS_SAME
````

### 66-02-f7a-artcheck.txt

````text
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACTS_SAME
````

### 66-02-f8a-artcheck.txt

````text
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACTS_SAME
````

### 66-02-f78-artcheck.txt

````text
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACTS_SAME
````

### 66-02-f13a-artcheck.txt

````text
ARTIFACT SAME tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_disclosures_are_present pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways pinned FAILED run FAILED
ARTIFACTS_SAME
````

### 66-02-f14a-artcheck.txt

````text
ARTIFACT SAME tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_disclosures_are_present pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures pinned FAILED run FAILED
ARTIFACTS_SAME
````

### 66-02-all-artcheck.txt

````text
ARTIFACT SAME tests/test_demo1a_phase28_governance.py::test_prediction_agrees_with_the_resolver_at_the_pin pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\Users\\OMack\\AppData\\Local\\Temp\\claude\\0debfb08ff384206\\d4b6a969-7d4e-4ddf-aac1-3c99d7089c67\\scratchpad\\66-02\\66-02-clone\\schemas\\demo1b_live_target_contract.schema.json] pinned PASSED run PASSED
ARTIFACT SAME tests/test_demo1b_contracts.py::test_the_loader_refuses_a_name_outside_the_demo1b_prefix[C:\\temp\\standars\\hayes-verify\\schemas\\demo1b_live_target_contract.schema.json] pinned None run None
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_forged_ems_repository_is_refused_before_the_entry_runs pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_refused_output_location_resolves_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_a_replaced_pin_over_the_genuine_blob_reproduces_the_golden pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_argument_surface_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_authority_content_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_bound_authority_blob_is_the_committed_basis pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_citation_binding_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_ems_authority_refusal_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_main_writes_the_package_into_tmp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_a_protected_tree_under_its_own_root pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_refuses_and_writes_nothing pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_launcher_stamps_ems_authority_and_changes_nothing_else pinned ERROR run ERROR
ARTIFACT SAME tests/test_demo3_fixture_run_launcher.py::test_the_stamp_is_load_bearing pinned ERROR run ERROR
ARTIFACT SAME tests/test_v62_closing_packet.py::test_every_carried_id_is_in_the_packet pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_disclosures_are_present pinned FAILED run FAILED
ARTIFACT SAME tests/test_v62_closing_packet.py::test_the_seal_and_exit_figures_equal_the_code_two_ways pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_code_edit_moves_no_k_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_a_later_value_change_moves_no_independent_route pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_each_phase_success_criterion_cites_its_tests pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_figure_traces_to_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_item_has_its_presented_in_section pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_every_quote_block_equals_its_source pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_from_k_on_the_packet_is_evaluated_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_k_values_are_bound_to_ks_own_tree pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_one_figure_command_of_each_kind_reproduces_its_value pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_are_bound_to_this_repository pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_py_and_gate_values_recompute_from_the_committed_blobs pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_review_packet_is_the_renderers_output pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_service_figures_are_derived_by_code pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_committed_packet_passes_every_sweep pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_debt_section_separates_ruled_asked_and_listed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_disclosures_are_quoted_not_assessed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_forks_ruled_are_listed_for_each_phase pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_frozen_subprocesses_load_no_network_module pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_command_route_holds_under_a_non_ascii_temp_path pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_k_route_is_load_bearing pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_carries_no_ruling_and_no_unmeasured_figure pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_opens_as_agent_prepared pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_claim_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_packet_states_the_number_sweep_limits pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_questions_appear_exactly_as_pinned pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_round_two_routes_around_the_number_sweep_are_closed pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_ruled_items_are_cited_not_asked pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_service_figures_are_read_at_k_alone pinned FAILED run FAILED
ARTIFACT SAME tests/test_v6_closing_packet.py::test_the_shard_05_record_is_cited_with_its_figures pinned FAILED run FAILED
ARTIFACTS_SAME
````

## Scratch scripts (full text and sha256; the enforcing checks the threat rows cite)

### 66-02-extract.py

sha256 `acbb5a0959d8fa0d5b17a06a7fae42cc4cf6c5024207c778d0ccb3c4cea8ecc8`

````python
"""66-02 extraction (66-01 Common additions convention): reads 66-02-PLAN.md (and, for the
rulings tool and question set, 66-03-PLAN.md) as bytes and writes each named `#### EXACT <name>`
block to this script's directory, LF only."""
import hashlib
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH66 = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test"
HERE = Path(__file__).resolve().parent
FILES = {"gate": ("66-02", "66-02-gate.py"), "elines": ("66-02", "66-02-elines.py"),
         "pins": ("66-02", "66-02-pins.py"), "clone": ("66-02", "66-02-clone.py"),
         "judge": ("66-02", "66-02-judge.py"), "shardcount": ("66-02", "66-02-shardcount.py"),
         "standin": ("66-02", "66-02-standin.py"), "diagcheck": ("66-02", "66-02-diagcheck.py"),
         "readers": ("66-02", "66-02-readers.py"), "applied": ("66-02", "66-02-applied.py"),
         "recordcheck": ("66-02", "66-02-recordcheck.py"),
         "F7a-P1-old": ("66-02", "66-02-F7a-P1-old.txt"), "F7a-P1-new": ("66-02", "66-02-F7a-P1-new.txt"),
         "F7a-P2-old": ("66-02", "66-02-F7a-P2-old.txt"), "F7a-P2-new": ("66-02", "66-02-F7a-P2-new.txt"),
         "real-collect-count": ("66-02", "66-02-real-collect-count-want.txt"),
         "reuse-sha": ("66-02", "66-02-reuse.sha"),
         "rulings": ("66-03", "66-03-rulings.py"), "questions": ("66-03", "66-03-questions.json")}


def exact(plan, name):
    lines = (PH66 / f"{plan}-PLAN.md").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


names = sys.argv[1:]
if not names or any(n not in FILES for n in names):
    print("USAGE:", " ".join(FILES))
    sys.exit(2)
for name in names:
    plan, fname = FILES[name]
    data = exact(plan, name).encode("utf-8")
    assert b"\r" not in data, name
    out = HERE / fname
    out.write_bytes(data)
    print("EXTRACTED", fname, hashlib.sha256(out.read_bytes()).hexdigest())
````

### 66-02-gate.py

sha256 `06a6ee5db880d1153274016dfb44bb483ec384b3805408b7441607a72f179d7b`

````python
"""66-02 dispatch gate: CHECK66's whole default-run stdout must equal this PLAN's `gate-output`
block and its whole --self-test stdout must have the 66-01 `selftest-after` sha256; no stderr.
Prints both outputs, then GATE_OK last only if both hold."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PLAN = ROOT / ".planning/phases/66-the-15-reds-diagnose-fix-or-re-baseline-per-test/66-02-PLAN.md"
SELFTEST_SHA = "7d023d67ba42b550502514c3d946ba9175c071a0e05fd868d11aaca9a86fc091"


def exact(name):
    lines = PLAN.read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    assert lines.count("#### EXACT " + name) == 1, name
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def check(*extra):
    proc = subprocess.run(
        [str(ROOT / ".venv/Scripts/python.exe"), "-B", ".planning/v6.6-DISPATCH-CHECK.py.txt", *extra],
        cwd=str(ROOT), capture_output=True,
    )
    return proc.stdout.decode("utf-8").replace("\r", ""), proc.stderr


got, err = check()
st, st_err = check("--self-test")
print(got, end="")
print("STDERR_BYTES", len(err))
print("SELFTEST_LAST", st.rstrip("\n").split("\n")[-1])
print("SELFTEST_SHA", hashlib.sha256(st.encode("utf-8")).hexdigest())
print("SELFTEST_STDERR_BYTES", len(st_err))
ok = got == exact("gate-output") and not err and not st_err
ok = ok and hashlib.sha256(st.encode("utf-8")).hexdigest() == SELFTEST_SHA
print("GATE_OK" if ok else "GATE_FAILED")
sys.exit(0 if ok else 1)
````

### 66-02-elines.py

sha256 `13a1705d8534cc1e9e59dfa438204a096b8dd76d6382b8e93dab92e8107b8af7`

````python
"""66-02 E-line evidence (R65.1-E3: read on E lines). Reads the retained F, F641, BASE65 and
research-fresh pytest outputs (each sha256-pinned; a missing or changed file is a STOP), takes
each of the 15 nodes' failure block, and writes its E lines and `file:line:` locations to
<out>.json. Prints one SET line per file, one NODE line per node and set, one AGREE line per
node, then ELINES_OK last. Usage: ... 66-02-elines.py <out.json>"""
import hashlib
import json
import re
import sys
from pathlib import Path

T = Path(r"C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206")
F64 = T / "90c48cf3-93c1-445a-8963-9098809464c2/scratchpad/ph64"
F641 = T / "de6f562f-d8e3-4da3-a58a-ae45b9c3a9dd/scratchpad/ph641"
B65 = T / "2dcf21e5-e760-4427-81ce-45f945872fd9/scratchpad/ph65"
FR = T / "d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-research"
SETS = {
    "F": [
        (F64 / "64-09-shard-1-rerun.txt", "13e2d463951110b3ad98b00755fcf94ce5db3676dee471829cd014717515882d"),
        (F64 / "64-09-shard-2.txt", "aec0b1262b5ac311605298d0ad9246efbdd32926a1834a3043162a59f2bab62a"),
        (F64 / "64-09-shard-3-rerun.txt", "ba1a9caafacffda22744015e608ba50ae33663baf2f1707c91e3303c1427b0ba"),
        (F64 / "64-09-shard-4.txt", "d72f7f47b43c0339f9834f7346ce91a4484735020f3de029f51dc0ad68dc70c6"),
        (F64 / "64-09-shard-5.txt", "c6f40d955790bfae5cb042a8fdeb9a64a55372204194dd9cfd3ddee0ab0abee6"),
        (F64 / "64-09-shard-6.txt", "55c17b8de0cce69839290d0b0cf3efb6d0cf0de5af10b75204b7c1cb12aef5d1"),
    ],
    "F641": [
        (F641 / "64.1-04-shard-1.txt", "1c6a1df5e4457ae48bf96921a92e4727f115181c4d8c12874ae0f38b1100d299"),
        (F641 / "64.1-04-shard-2.txt", "c6c18ac6a1eb2cf7231b18c7b2ce12db95112a3af4de5faf67b51f76f1f3b66b"),
        (F641 / "64.1-04-shard-3-rerun.txt", "00b19f2ad2a9e3f7b6fc3ca1d7bf18bebddef9101694fda920caafd7518c944c"),
        (F641 / "64.1-04-shard-4.txt", "9e77f075a80b1333db326dbb4d7fde8d794cf49123cac8726b70413e636bb4b9"),
        (F641 / "64.1-04-shard-5.txt", "c7477ae5a163fa034c4fac502d31488b44717e14ffa2e7c2ee3d3e91c5b0927d"),
        (F641 / "64.1-04-shard-6.txt", "28e0d0f1466b8b3477bd88c0b645ca8e4e173998c39affda3a0cc1cc744614a1"),
    ],
    "BASE65": [
        (B65 / "65-03-shard-1.txt", "413b213dc08510387b5e23c9f7c838ac8653863eb1c1ab70bf039e16277064c2"),
        (B65 / "65-03-shard-2.txt", "077e1ab7e1ac3df05557fc97c33d02af4284cba2e9014eaecf42e8918f350960"),
        (B65 / "65-03-shard-3.txt", "fd92ea135b0c436bb4373b6697b7efcc083935c538e9887201bfeddc4ecb4931"),
        (B65 / "65-03-shard-4.txt", "19cb333090733d1d518ca3e533c70e851c22375709cdaa15085c9a4456692169"),
        (B65 / "65-03-shard-5.txt", "38750f5f7ffbf31304c92a690e7ce95784d58066fd1648db00c9fd9528dc4968"),
        (B65 / "65-03-shard-6.txt", "2436b88271d926f027d76eb4713e3ea8016263437c5268d420c502a1d7b10649"),
    ],
    "FRESH": [
        (FR / "15-out.txt", "ad8121f14b9ec052b2d62a67ba6b9a1f7cc7e60a8bc53cbaf70ffdf45ae3baa6"),
    ],
}
NODES = [
    "tests/test_demo0_source_classifier.py::test_a_candidate_source_cannot_be_the_authority_that_raises_demo_eligible",
    "tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected",
    "tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value",
    "tests/test_demo1a_certification_gate_record.py::"
    "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest",
    "tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces",
    "tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify",
    "tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set",
    "tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set",
    "tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record",
    "tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim",
    "tests/test_demo1a_readonly_proof.py::"
    "test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch",
    "tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build",
    "tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor",
    "tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs",
    "tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep",
]
HEAD = re.compile(r"^_+ (test[^ ]+) _+$")
LOC = re.compile(r"^(tests.\S+\.py):(\d+): ")


def blocks_of(text):
    out, cur = {}, None
    for line in text.replace("\r", "").split("\n"):
        m = HEAD.match(line.strip())
        if m or line.startswith("====="):
            cur = m.group(1) if m else None
            if cur:
                out.setdefault(cur, [])
            continue
        if cur:
            out[cur].append(line)
    return out


def main(argv):
    if len(argv) != 1:
        print("USAGE: <out.json>")
        return 2
    record, ok = {}, True
    for label, files in SETS.items():
        blocks = {}
        for path, want in files:
            if not path.exists():
                print("SET", label, path.name, "MISSING")
                ok = False
                continue
            got = hashlib.sha256(path.read_bytes()).hexdigest()
            print("SET", label, path.name, "OK" if got == want else "DIGEST_DIFFERS " + got)
            ok = ok and got == want
            for k, v in blocks_of(path.read_bytes().decode("utf-8", "replace")).items():
                blocks.setdefault(k, []).extend(v)
        for n, node in enumerate(NODES, 1):
            name = node.split("::", 1)[1]
            b = blocks.get(name, [])
            e = [x for x in b if x.startswith("E ")]
            loc = [f"{m.group(1).replace(chr(92), '/')}:{m.group(2)}" for m in (LOC.match(x) for x in b) if m]
            sha = hashlib.sha256("\n".join(e).encode("utf-8")).hexdigest()
            record.setdefault(node, {})[label] = {"E": e, "where": loc[-1:] if loc else []}
            print(f"NODE #{n} {label} E {len(e)} sha {sha[:16]} at {loc[-1] if loc else '-'}")
            ok = ok and len(e) > 0
    for n, node in enumerate(NODES, 1):
        es = {k: "\n".join(v["E"]) for k, v in record[node].items()}
        same = sorted(k for k in es if es[k] == es["BASE65"])
        print(f"AGREE #{n} with-BASE65 {same}")
    Path(argv[0]).write_bytes(
        (json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
    print("ELINES_OK" if ok else "ELINES_FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-pins.py

sha256 `44379667bf83e06edba654238703c6d1db5491787e4ea4e8721a71f04e938a00`

````python
"""66-02 pinned-file check (D66-05) for every file a candidate fix touches, plus the registry test
path: regen candidate membership (imports tests/test_ems_v2_output_regen.py, nothing written),
byte counts of each path in 64-WOUT-EDITS.json, in docs/demo1a/DEMO_1A_CERTIFICATION.json and in
tests/test_demo1b_consumption_record.py, and whether the path is in the V66BASE listing. Prints
one PIN line per path and PINS_OK last only if it matches the pre-registered WANT table."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT))
import test_ems_v2_output_regen as regen  # noqa: E402

BASE = "fdd84a4be90902d9365e6bfad4857f6ca974ddb8"
PATHS = ["tests/suite_shards.json", "tests/test_demo1a_profile_boundaries.py", "tests/test_v62_closing_packet.py",
         "tests/v62_closing_packet.py", "tests/test_demo1a_certification_gate_record.py",
         "tests/test_v66_ruled_reds.py"]
WANT = [
    "PIN tests/suite_shards.json regen False wout 0 cert 0 consumption 0 base True",
    "PIN tests/test_demo1a_profile_boundaries.py regen False wout 0 cert 0 consumption 1 base True",
    "PIN tests/test_v62_closing_packet.py regen False wout 3 cert 0 consumption 0 base True",
    "PIN tests/v62_closing_packet.py regen False wout 0 cert 0 consumption 0 base True",
    "PIN tests/test_demo1a_certification_gate_record.py regen False wout 0 cert 0 consumption 0 base True",
    "PIN tests/test_v66_ruled_reds.py regen False wout 0 cert 0 consumption 0 base False",
]
cands = set(regen._WHOLE_OWNER) | set(regen.module_paths()) | {regen.ENTRY_SOURCES}
wout = list((ROOT / ".planning/phases").glob("*/64-WOUT-EDITS.json"))
assert len(wout) == 1, wout
w = wout[0].read_bytes()
cert = (ROOT / "docs/demo1a/DEMO_1A_CERTIFICATION.json").read_bytes()
cons = (ROOT / "tests/test_demo1b_consumption_record.py").read_bytes()
base = set(subprocess.run(["git", "ls-tree", "-r", "--name-only", "-z", BASE], cwd=str(ROOT),
                          capture_output=True, check=True).stdout.decode("utf-8").split("\x00"))
print("CANDIDATES", len(cands))
out = []
for p in PATHS:
    stem = p.rsplit("/", 1)[1].encode("utf-8")
    out.append(f"PIN {p} regen {p in cands} wout {w.count(p.encode('utf-8'))} "
               f"cert {cert.count(p.encode('utf-8'))} consumption {cons.count(stem)} base {p in base}")
for line in out:
    print(line)
print("PINS_LISTED", len(out))
ok = out == WANT and len(cands) == 15
print("PINS_OK" if ok else "PINS_DIFFER")
sys.exit(0 if ok else 1)
````

### 66-02-readers.py

sha256 `725ac9a2f8a729112d6bf068cf186e310ccd007ae2e760ab9f74be2cb50bb98c`

````python
"""66-02 rehearsal file sets (W1): for each fix file, every tests/*.py at P0 whose bytes name it
(git grep -F of its stem, read only), plus the fixed extras of 66-RESEARCH.md (v61/v6 packets for V,
the phase45 measurement for S, demo1b_consumption_record for G, the lint gate for ALL). Prints one
SET line per set with its files and BASE65 node / FAILED counts (CLASS65 via exec), then
READERS_OK last only if they equal the pre-registered WANT counts. Writes 66-02-set-<K>.txt (one
file per line) beside itself."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
P0 = "60db307156e339c9ba4a45324dcc4c4f88be07c9"
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102
STEMS = {"G": "test_demo1a_certification_gate_record", "P": "test_demo1a_profile_boundaries",
         "V": "v62_closing_packet", "S": "suite_shards.json"}
EXTRA = {"G": ["tests/test_demo1b_consumption_record.py"],
         "P": [],
         "V": ["tests/test_v61_closing_packet.py", "tests/test_v6_closing_packet.py"],
         "S": ["tests/test_suite_shard_phase45_measurement.py"]}
LINT = "tests/test_lint_line_length_regression.py"


def grep(stem):
    out = subprocess.run(["git", "grep", "-l", "-F", stem, P0, "--", "tests/*.py"], cwd=str(ROOT),
                         capture_output=True, check=True).stdout.decode("utf-8")
    return sorted(x.split(":", 1)[1] for x in out.split("\n") if x)


base = ns["parse_baseline"]((PH65 / "65-WREG-BASELINE.txt").read_bytes().decode("utf-8"))["nodes"]
sets = {k: sorted(set(f for f in grep(s) if Path(f).name.startswith("test_")) | set(EXTRA[k]))
        for k, s in STEMS.items()}
sets["ALL"] = sorted(set().union(*sets.values()) | {LINT})
got = {}
for k, files in sets.items():
    mine = {n: str(v) for n, v in base.items() if ns["file_of"](n) in files}
    got[k] = (len(files), len(mine), sum(1 for v in mine.values() if v == "FAILED"))
    print(f"SET {k} files {len(files)} nodes {len(mine)} failed {got[k][2]} :: {' '.join(files)}")
    (Path(__file__).resolve().parent / f"66-02-set-{k}.txt").write_bytes(("\n".join(files) + "\n").encode("utf-8"))
WANT = {"G": (11, 599, 1), "P": (7, 150, 2), "V": (3, 115, 2), "S": (10, 221, 3), "ALL": (28, 958, 6)}
ok = got == WANT
print("READERS_OK" if ok else "READERS_DIFFER")
sys.exit(0 if ok else 1)
````

### 66-02-clone.py

sha256 `8ad04c97dc461c8bb4475867b18d50397c1918eaf3f890fa750c3eea4038329e`

````python
"""66-02 scratch clones (the 64-04 clone pattern; the real tree is only read). Usage:
  clone <dest> <plan-base>   git clone -c core.autocrlf=false --no-hardlinks of the repository
      into <dest> (outside the repository, beside no ems entry); asserts HEAD == <plan-base>.
  overlay <dest>             copies the working-tree bytes of every `git status --porcelain -z
      -uall -- src tests` entry (untracked and modified: the developer/Wave 2D paths) into the
      clone, so its src/ and tests/ equal the real working tree; refuses any entry outside src/ or
      tests/ and any deletion or rename entry.
  check <dest> <overlay-out>  resume check (R66-E2): the clone's HEAD equals the overlay-out's CLONE
      line, its `git status --porcelain -uall` paths are exactly the OVERLAY paths, and each overlaid
      file's bytes equal both its OVERLAY sha256 and the real working tree's bytes today.
  strip <dest> <overlay-out>  makes the clone clean again for the clean-clone measurements: deletes
      each `??` OVERLAY path from the clone and writes each ` M` path back from the clone's own HEAD
      blob; then the clone's porcelain must be empty. Re-run `overlay` afterwards.
  run <file-or-node>...                  run from cwd = a clone: puts the clone's src, root and tests
      first on sys.path, prints HAYES_VERIFY_FILE (must be inside the clone), then
      pytest.main(["-q", "-rA", "-p", "tests.aa4_suite_netblock", ...]); exit = pytest's.
Prints CLONE_OK / OVERLAY_OK; run exits with pytest's code."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")


def git(*args, cwd=ROOT):
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, check=True).stdout


def clone(dest, plan_base):
    dest = Path(dest).resolve()
    if str(dest).lower().startswith(str(ROOT).lower()) or dest.exists() or (dest.parent / "ems").exists():
        print("CLONE_REFUSED dest inside the repository, existing, or beside an ems entry", dest)
        return 1
    git("clone", "-q", "-c", "core.autocrlf=false", "--no-hardlinks", str(ROOT), str(dest))
    head = git("rev-parse", "HEAD", cwd=dest).decode("utf-8").strip()
    if head != plan_base:
        print("CLONE_REFUSED HEAD", head, "!=", plan_base)
        return 1
    print(f"CLONE {dest.name} HEAD {head}")
    print("CLONE_OK")
    return 0


def overlay(dest):
    dest = Path(dest).resolve()
    copied = []
    raw = git("status", "--porcelain", "-z", "-uall", "--", "src", "tests").decode("utf-8")
    for entry in [e for e in raw.split("\x00") if e]:
        code, path = entry[:2], entry[3:]
        if code not in ("??", " M") or not (path.startswith("src/") or path.startswith("tests/")):
            print("CLONE_REFUSED porcelain entry", repr(entry))
            return 1
        data = (ROOT / path).read_bytes()
        (dest / path).parent.mkdir(parents=True, exist_ok=True)
        (dest / path).write_bytes(data)
        copied.append(f"OVERLAY {code.strip()} {path} {hashlib.sha256(data).hexdigest()}")
    for line in copied:
        print(line)
    print(f"OVERLAY {dest.name} {len(copied)}")
    print("OVERLAY_OK")
    return 0


def _overlay_lines(path):
    rows = [ln.split(" ") for ln in Path(path).read_bytes().decode("utf-8").replace("\r", "").split("\n")]
    return [(r[1], r[2], r[3]) for r in rows if len(r) == 4 and r[0] == "OVERLAY"]


def check(dest, overlay_out):
    dest = Path(dest).resolve()
    rows = _overlay_lines(overlay_out)
    bad = []
    porc = git("status", "--porcelain", "-z", "-uall", cwd=dest).decode("utf-8")
    paths = sorted(e[3:] for e in porc.split("\x00") if e)
    if paths != sorted(p for _, p, _ in rows):
        bad.append(f"clone porcelain {len(paths)} paths != {len(rows)} OVERLAY paths")
    for _, path, sha in rows:
        if hashlib.sha256((dest / path).read_bytes()).hexdigest() != sha:
            bad.append(f"clone bytes differ: {path}")
        if hashlib.sha256((ROOT / path).read_bytes()).hexdigest() != sha:
            bad.append(f"real working tree changed since the overlay: {path}")
    for b in bad:
        print("CHECK_DIFF", b)
    print(f"CHECK {dest.name} HEAD {git('rev-parse', 'HEAD', cwd=dest).decode('utf-8').strip()} OVERLAY {len(rows)}")
    print("CHECK_OK" if not bad else "CHECK_FAILED")
    return 0 if not bad else 1


def strip(dest, overlay_out):
    dest = Path(dest).resolve()
    for code, path, _ in _overlay_lines(overlay_out):
        if code == "??":
            (dest / path).unlink()
        elif code == "M":
            (dest / path).write_bytes(git("show", f"HEAD:{path}", cwd=dest))
        else:
            print("STRIP_REFUSED code", code, path)
            return 1
    left = git("status", "--porcelain", "-uall", cwd=dest).decode("utf-8").strip()
    for line in left.split("\n") if left else []:
        print("STRIP_LEFT", line)
    print("STRIP_OK" if not left else "STRIP_FAILED")
    return 0 if not left else 1


def run(args):
    here = Path.cwd().resolve()
    for p in (here / "tests", here, here / "src"):
        sys.path.insert(0, str(p))
    import hayes_verify
    hv = Path(hayes_verify.__file__).resolve()
    print("HAYES_VERIFY_FILE", hv.as_posix())
    if not str(hv).lower().startswith(str(here).lower()):
        print("RUN_REFUSED hayes_verify is not the clone's")
        return 1
    import pytest
    return pytest.main(["-q", "-rA", "-p", "tests.aa4_suite_netblock", *args])


def main(argv):
    if len(argv) == 3 and argv[0] == "clone":
        return clone(argv[1], argv[2])
    if len(argv) == 2 and argv[0] == "overlay":
        return overlay(argv[1])
    if len(argv) == 3 and argv[0] in ("check", "strip"):
        return (check if argv[0] == "check" else strip)(argv[1], argv[2])
    if len(argv) >= 2 and argv[0] == "run":
        return run(argv[1:])
    print("USAGE: clone <dest> <plan-base> | overlay <dest> | check|strip <dest> <overlay-out> | run <arg>...")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-judge.py

sha256 `aad45a266645dca31a065d4b1c4e0f2d930e3a7c7215eae60e769d3e5751097c`

````python
"""66-02 rehearsal judge (CLASS65 parse_output / parse_baseline / file_of via exec, never
re-implemented). Modes:
  faithful <run-out> <file>...   a run's nodes and outcomes for the files vs BASE65 restricted to them
  delta <base-out> <run-out> [--flip <node>]... [--new-file <file>]
                                 the run equals the base run except each --flip node FAILED -> PASSED;
                                 nodes of --new-file are NEW and all PASSED; nothing else differs
Prints DIFF lines, then FAITHFUL / ARTIFACTS <n> or DELTA_OK / DELTA_DIFFERS last."""
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102


def run_nodes(path):
    p = ns["parse_output"](Path(path).read_bytes().decode("utf-8", "replace"))
    if not ns["counts_agree"](p):
        print("COUNTS_DISAGREE", path, p["summary"])
        sys.exit(1)
    print("SUMMARY", Path(path).name, p["summary"])
    return p["nodes"]


def faithful(run_out, files):
    base = ns["parse_baseline"]((PH65 / "65-WREG-BASELINE.txt").read_bytes().decode("utf-8"))["nodes"]
    want = {k: str(v) for k, v in base.items() if ns["file_of"](k) in files}
    got = {k: v for k, v in run_nodes(run_out).items() if ns["file_of"](k) in files}
    diffs = []
    for node in sorted(set(want) | set(got)):
        if want.get(node) != got.get(node):
            diffs.append(f"DIFF {node} BASE65 {want.get(node)} RUN {got.get(node)}")
    for d in diffs:
        print(d)
    print(f"NODES BASE65 {len(want)} RUN {len(got)}")
    print("FAITHFUL" if not diffs else f"ARTIFACTS {len(diffs)}")
    return 0 if not diffs else 1


def delta(base_out, run_out, flips, new_files):
    base, got = run_nodes(base_out), run_nodes(run_out)
    diffs = []
    for node in flips:
        if base.get(node) != "FAILED" or got.get(node) != "PASSED":
            diffs.append(f"DIFF flip {node} BASE {base.get(node)} RUN {got.get(node)}")
    new = {k: v for k, v in got.items() if k not in base}
    for k, v in sorted(new.items()):
        if ns["file_of"](k) not in new_files or v != "PASSED":
            diffs.append(f"DIFF new {k} {v}")
    for k in sorted(base):
        if k in flips:
            continue
        if k not in got:
            diffs.append(f"DIFF gone {k} {base[k]}")
        elif got[k] != base[k]:
            diffs.append(f"DIFF changed {k} {base[k]} -> {got[k]}")
    for d in diffs:
        print(d)
    print(f"NODES BASE {len(base)} RUN {len(got)} NEW {len(new)} FLIPS {len(flips)}")
    print("DELTA_OK" if not diffs else "DELTA_DIFFERS")
    return 0 if not diffs else 1


def main(argv):
    if len(argv) >= 3 and argv[0] == "faithful":
        return faithful(argv[1], set(argv[2:]))
    if len(argv) >= 3 and argv[0] == "delta":
        flips, new_files, rest = [], set(), argv[3:]
        while rest:
            if rest[0] == "--flip" and len(rest) > 1:
                flips.append(rest[1])
            elif rest[0] == "--new-file" and len(rest) > 1:
                new_files.add(rest[1])
            else:
                print("USAGE: bad option", rest[0])
                return 2
            rest = rest[2:]
        return delta(argv[1], argv[2], flips, new_files)
    print("USAGE: faithful <run-out> <file>... | delta <base-out> <run-out> [--flip N]... [--new-file F]")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-shardcount.py

sha256 `cc0e7a9b7b7b40c39dabdef1b53828b5d943927ae3665108a0d243edc4ea6053`

````python
"""66-02 shard counts from one `pytest --collect-only -q` output and a shard manifest (CLASS65
file_of via exec). Prints SHARD <name> <collected>, TOTAL <n>, UNASSIGNED <file> lines and
SHARDCOUNT_OK last only if every collected node's file is in exactly one shard and pytest's own
`<n> tests collected` line equals the number of node-id lines (R66-E2: a doubled -q or an interrupted
collection prints no node ids and is refused).
Usage: ... 66-02-shardcount.py <collect-out> <suite_shards.json>"""
import json
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102
if len(sys.argv) != 3:
    print("USAGE: <collect-out> <suite_shards.json>")
    sys.exit(2)
nodes = [x.strip() for x in Path(sys.argv[1]).read_bytes().decode("utf-8", "replace").replace("\r", "").split("\n")
         if "::" in x and not x.startswith(" ")]
man = json.loads(Path(sys.argv[2]).read_bytes().decode("utf-8"))
owner = {}
for s in man["shards"]:
    for f in s["files"]:
        owner.setdefault(f, []).append(s["name"])
counts = {s["name"]: 0 for s in man["shards"]}
bad = set()
for n in nodes:
    f = ns["file_of"](n)
    if len(owner.get(f, [])) != 1:
        bad.add(f)
        continue
    counts[owner[f][0]] += 1
for s in man["shards"]:
    print("SHARD", s["name"], counts[s["name"]], "recorded", s["collected"])
print("TOTAL", len(nodes), "recorded", man["unsharded_collected"])
for f in sorted(bad):
    print("UNASSIGNED", f)
import re  # noqa: E402
said = re.findall(r"^(\d+) tests? collected", Path(sys.argv[1]).read_bytes().decode("utf-8", "replace")
                  .replace("\r", ""), re.M)
print("COLLECTED_LINE", said[-1] if said else "none")
ok = not bad and bool(said) and int(said[-1]) == len(nodes) and nodes
print("SHARDCOUNT_OK" if ok else ("SHARDCOUNT_UNASSIGNED" if bad else "SHARDCOUNT_NO_COLLECT"))
sys.exit(0 if ok else 1)
````

### 66-02-standin.py

sha256 `310287dd1e79b0b7610aa4a9270d2a0e6f75d422942afa7d87daccd64cfa95c4`

````python
"""Stand-in for tests/test_v66_ruled_reds.py inside the 66-02 scratch clone only (never the
repository): 14 nodes, all PASSED, so the F13a + R66-03 manifest edit can be rehearsed."""
import pytest


@pytest.mark.parametrize("k", range(14))
def test_stand_in_node(k):
    assert k >= 0
````

### 66-02-applied.py

sha256 `2ad26c5b4b187566ba76132ff80722c9a0d8fb0300f51979bfde06a4bf859554`

````python
"""66-02 binding of the rehearsed bytes to the record (B2): reads every `APPLIED <ids> <path> <sha256>`
line that 66-02-cloneapply.py printed in Task 2 (ids joined by `+`) and the record's machine-read
block. A single-fix line must carry that fix's FIXDIGEST after value for the path; a line whose ids
hold both F7a and F8a must carry COMBINED for the profile file. Every FIXDIGEST (fix, path) must be
matched at least once and COMBINED at least twice (runs f78 and all). Prints one line per APPLIED
line and APPLIED_OK last. Usage: ... 66-02-applied.py <66-DIAGNOSIS.md> <apply-out>..."""
import re
import sys
from pathlib import Path

PROFILE = "tests/test_demo1a_profile_boundaries.py"


def main(argv):
    if len(argv) < 2:
        print("USAGE: <66-DIAGNOSIS.md> <apply-out>...")
        return 2
    text = Path(argv[0]).read_bytes().decode("utf-8")
    m = re.search(r"\n## Machine-read values\n\n```text\n(.*?)\n```\n", text, re.S)
    if not m:
        print("APPLIED_REFUSED no machine-read block")
        return 1
    after, combined = {}, None
    for line in m.group(1).split("\n"):
        p = line.split(" ")
        if p[0] == "FIXDIGEST":
            after[(p[1], p[2])] = p[4]
        elif p[0] == "COMBINED":
            combined = p[3]
    seen, ncomb, bad = set(), 0, 0
    for path in argv[1:]:
        for line in Path(path).read_bytes().decode("utf-8").replace("\r", "").split("\n"):
            if not line.startswith("APPLIED "):
                continue
            _, ids, rel, sha = line.split(" ")
            fids = ids.split("+")
            if rel == PROFILE and "F7a" in fids and "F8a" in fids:
                want = combined
                ncomb += 1
            else:
                own = [f for f in fids if (f, rel) in after]
                want = after[(own[0], rel)] if len(own) == 1 else None
                seen.update((f, rel) for f in own)
            ok = want is not None and sha == want
            bad += not ok
            print(f"MATCH {Path(path).name} {ids} {rel} {'OK' if ok else 'BAD'}")
    missing = sorted(set(after) - seen)
    for k in missing:
        print("UNMATCHED", *k)
    ok = not bad and not missing and ncomb >= 2
    print(f"COMBINED_SEEN {ncomb}")
    print("APPLIED_OK" if ok else "APPLIED_DIFFERS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-recordcheck.py

sha256 `d373babf3dfc17311469157317f3ebde3c6f5553b96fa00eb0d2f76df12d9646`

````python
"""66-02 static check of the executor's record generator 66-02-record.py (AST walk, nothing run).
The generator may import only json, hashlib, re, difflib, pathlib and sys; it may not call open, exec,
eval, compile or __import__, nor name subprocess or os. It may read files only through one function
`read_input(name)` that asserts `name in INPUTS` and reads `HERE / name` with read_bytes; INPUTS is a
module-level tuple of string constants, each `66-03-questions.json`, `66-02-fixes.md` or a
`66-02-<name>.txt|.json` output of this plan. It may write only through one function
`write_record(path, data)` with one write_bytes call. Prints one line per finding and RECORDCHECK_OK last.
Usage: ... 66-02-recordcheck.py <66-02-record.py>"""
import ast
import re
import sys
from pathlib import Path

ALLOWED = {"json", "hashlib", "re", "difflib", "pathlib", "sys"}
BANNED_CALLS = {"open", "exec", "eval", "compile", "__import__"}
INPUT_RE = re.compile(r"^(66-03-questions\.json|66-02-fixes\.md|66-02-[a-z0-9-]+\.(txt|json))$")


def main(argv):
    if len(argv) != 1:
        print("USAGE: <66-02-record.py>")
        return 2
    tree = ast.parse(Path(argv[0]).read_bytes().decode("utf-8"))
    bad = []
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}
    inputs = [n for n in tree.body if isinstance(n, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == "INPUTS" for t in n.targets)]
    if len(inputs) != 1 or not isinstance(inputs[0].value, ast.Tuple):
        bad.append("INPUTS is not one module-level tuple")
    else:
        for e in inputs[0].value.elts:
            if not (isinstance(e, ast.Constant) and isinstance(e.value, str) and INPUT_RE.match(e.value)):
                bad.append(f"INPUTS entry not allowed: {ast.dump(e)[:60]}")
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            bad += [f"import {a.name}" for a in node.names if a.name.split(".")[0] not in ALLOWED]
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in ALLOWED or node.level:
                bad.append(f"from {node.module} import")
        elif isinstance(node, ast.Name) and node.id in ("subprocess", "os"):
            bad.append(f"name {node.id}")
        elif isinstance(node, ast.Call):
            f = node.func
            if isinstance(f, ast.Name) and f.id in BANNED_CALLS:
                bad.append(f"call {f.id}")
            if isinstance(f, ast.Attribute) and f.attr in ("read_text", "open", "write_text"):
                bad.append(f"call .{f.attr}")
    for fname, attr in (("read_input", "read_bytes"), ("write_record", "write_bytes")):
        holders = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                   and n.func.attr == attr]
        inside = [n for n in ast.walk(funcs[fname])] if fname in funcs else []
        if len(holders) != 1 or holders[0] not in inside:
            bad.append(f"{attr} must occur exactly once, inside {fname}")
    ri = funcs.get("read_input")
    if ri is None or not any(isinstance(n, ast.Assert) and isinstance(n.test, ast.Compare)
                             and any(isinstance(o, ast.In) for o in n.test.ops)
                             and isinstance(n.test.comparators[0], ast.Name)
                             and n.test.comparators[0].id == "INPUTS" for n in ast.walk(ri)):
        bad.append("read_input lacks `assert name in INPUTS`")
    for b in bad:
        print("FINDING", b)
    print("RECORDCHECK_OK" if not bad else f"RECORDCHECK_FINDINGS {len(bad)}")
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-diagcheck.py

sha256 `cf6eeac955368c550f266cbcb42603b00a95fe39f64f4c6114f623a0957c1146`

````python
"""66-02 record check for 66-DIAGNOSIS.md (SC1, D66-03..05). Reads the record, the E-line JSON
of 66-02-elines.py, the 66-03 question set, 65-WREG-RESULT.md and P0 blobs (git show, bytes);
writes nothing. Prints one line per check, a COMPUTED line per machine-read digest (the
executor copies those into the record by script, never by hand), and DIAG_OK last.
Usage: ... 66-02-diagcheck.py <66-DIAGNOSIS.md> <elines.json> <questions.json> <clean-part-out>
<clean-collect-count>. R66-05: rows #7 and #13 must carry the clean-clone run's E lines verbatim (or
`- Clean clone: PASSED`), and SHARDNOTE must carry the clean-clone TOTAL figure."""
import ast
import difflib
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
P0 = "60db307156e339c9ba4a45324dcc4c4f88be07c9"
RESULT = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-WREG-RESULT.md"
SHARDS = [6, 2, 2, 3, 6, 6, 5, 5, 3, 3, 3, 5, 3, 3, 3]
CLASSES = {"ENVIRONMENTAL", "STALE_PIN", "TEST_DEFECT", "CODE_DEFECT"}
FIXFILES = {"F4a": {"G": "tests/test_demo1a_certification_gate_record.py"},
            "F7a": {"P": "tests/test_demo1a_profile_boundaries.py"},
            "F8a": {"P": "tests/test_demo1a_profile_boundaries.py"},
            "F13a": {"S": "tests/suite_shards.json"},
            "F14a": {"T": "tests/test_v62_closing_packet.py", "M": "tests/v62_closing_packet.py"}}
SERVES = {"F4a": [4], "F7a": [7], "F8a": [8], "F13a": [13], "F14a": [14, 15]}
ITEMS = {"F4a": ["R66-P05"], "F7a": ["R66-P02"], "F8a": ["R66-P02"], "F13a": ["R66-P01"],
         "F14a": ["R66-P03", "R66-P04"]}
FIX_FIELDS = ["- Serves: ", "- Stops proving: ", "- Pinned-file status: ", "- Per-file item: "]
FIELDS = ["- Shard (BASE65): ", "- Cluster: ", "- Observed: ", "- E-line sha256 prefixes (F / F641 / BASE65 / fresh): ",
          "- Location: ", "- Cause class: ", "- Cause: ", "- Evidence: ", "- Proposed disposition: ",
          "- Offered options (66-03): ", "- Candidate fixes: "]


def blob(path):
    return subprocess.run(["git", "show", f"{P0}:{path}"], cwd=str(ROOT), capture_output=True,
                          check=True).stdout


def exact(lines, name):
    if lines.count("#### EXACT " + name) != 1:
        return None
    i = lines.index("#### EXACT " + name)
    if not lines[i + 1].startswith("```"):
        return None
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main(argv):
    if len(argv) != 5:
        print("USAGE: <66-DIAGNOSIS.md> <elines.json> <questions.json> <clean-part-out> <clean-collect-count>")
        return 2
    clean_text = Path(argv[3]).read_bytes().decode("utf-8", "replace").replace("\r", "")
    clean_total = next((x.split(" ")[1] for x in Path(argv[4]).read_bytes().decode("utf-8").replace("\r", "")
                        .split("\n") if x.startswith("TOTAL ")), None)
    raw = Path(argv[0]).read_bytes()
    text = raw.decode("utf-8")
    lines = text.split("\n")
    el = json.loads(Path(argv[1]).read_bytes().decode("utf-8"))
    qs = {t["n"]: t for t in json.loads(Path(argv[2]).read_bytes().decode("utf-8"))["tests"]}
    prior = re.findall(r"^- `CLASS PRIOR (\S+) FAILED ## ", RESULT.read_bytes().decode("utf-8"), re.M)
    problems = []
    if b"\r" in raw:
        problems.append("CR byte in the record")
    if len(prior) != 15:
        problems.append(f"65-WREG-RESULT.md CLASS PRIOR lines {len(prior)} != 15")
    heads = re.findall(r"^## #(\d+) -- (\S+)$", text, re.M)
    if [int(n) for n, _ in heads] != list(range(1, 16)) or sorted(x for _, x in heads) != sorted(prior):
        problems.append(f"row headings {len(heads)}: not #1..#15 over exactly the 15 PRIOR nodes")
    print("ROWS", len(heads))
    for n, node in heads:
        n = int(n)
        start = lines.index(f"## #{n} -- {node}")
        end = next((k for k in range(start + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
        row = lines[start:end]
        got = {f: next((x[len(f):] for x in row if x.startswith(f)), None) for f in FIELDS}
        miss = [f.strip("- :") for f, v in got.items() if not v]
        rec = el[node]
        prefixes = " / ".join(hashlib.sha256("\n".join(rec[s]["E"]).encode("utf-8")).hexdigest()[:16]
                              for s in ("F", "F641", "BASE65", "FRESH"))
        bad = []
        if miss:
            bad.append(f"missing {miss}")
        else:
            if got[FIELDS[0]] != str(SHARDS[n - 1]):
                bad.append("shard")
            if got[FIELDS[3]] != prefixes:
                bad.append("E prefixes")
            if got[FIELDS[4]] != rec["BASE65"]["where"][0]:
                bad.append("location")
            if got[FIELDS[5]] not in CLASSES:
                bad.append("cause class")
            if got[FIELDS[9]] != "; ".join(f"`{o['label']}`" for o in qs[n]["options"]):
                bad.append("offered options differ from the 66-03 question set")
            want_fix = [f for f, s in SERVES.items() if n in s]
            if want_fix and not all(f in got[FIELDS[10]] for f in want_fix):
                bad.append("candidate fixes")
        if n in (7, 13):
            name = node.split("::", 1)[1]
            cur, cblock = None, []
            for x in clean_text.split("\n"):
                hm = re.match(r"^_+ (test[^ ]+) _+$", x.strip())
                if hm or x.startswith("====="):
                    cur = hm.group(1) if hm else None
                    continue
                if cur == name and x.startswith("E "):
                    cblock.append(x)
            failed = any(x.startswith("FAILED " + node) for x in clean_text.split("\n"))
            if failed and not cblock:
                bad.append("clean-clone FAILED but no E lines found")
            elif failed and "E lines (clean clone, verbatim):\n\n```text\n" + "\n".join(cblock) + "\n```" \
                    not in "\n".join(row):
                bad.append("clean-clone E lines not verbatim (R66-05)")
            elif not failed and "- Clean clone: PASSED" not in row:
                bad.append("clean-clone outcome not recorded (R66-05)")
            print(f"CLEAN #{n} {'FAILED' if failed else 'PASSED'} E {len(cblock)}")
        block = "\n".join(rec["BASE65"]["E"])
        if f"```text\n{block}\n```" not in "\n".join(row):
            bad.append("BASE65 E lines not verbatim")
        print(f"ROW #{n} {'OK' if not bad else 'BAD ' + ', '.join(bad)}")
        problems += [f"#{n} {b}" for b in bad]
    m = re.search(r"\n## Machine-read values\n\n```text\n(.*?)\n```\n", text, re.S)
    mr = m.group(1).split("\n") if m else []
    if not m:
        problems.append("no machine-read block")
    for fid, keys in FIXFILES.items():
        for key, path in keys.items():
            before = blob(path)
            data = before.decode("utf-8")
            k = 1
            while exact(lines, f"{fid}-{key}{k}-old") is not None:
                old, new = exact(lines, f"{fid}-{key}{k}-old"), exact(lines, f"{fid}-{key}{k}-new")
                if new is None or data.count(old) != 1:
                    problems.append(f"{fid}-{key}{k} old count {data.count(old)} or no new text")
                    break
                data = data.replace(old, new, 1)
                k += 1
            after = data.encode("utf-8")
            diff = "".join(difflib.unified_diff(before.decode("utf-8").splitlines(True), data.splitlines(True),
                                                f"a/{path}", f"b/{path}", n=3))
            dblock = exact(lines, f"{fid}-{key}-diff")
            line = f"FIXDIGEST {fid} {path} {sha(before)} {sha(after)} {sha(diff.encode('utf-8'))}"
            print("COMPUTED", line)
            ok = k > 1 and dblock == diff and line in mr and after != before and b"\r" not in after
            if path.endswith(".py") and ok:
                ast.parse(data)
                names = set(re.findall(r"^def (test_\w+)", before.decode("utf-8"), re.M))
                ok = names == set(re.findall(r"^def (test_\w+)", data, re.M))
            print(f"FIX {fid} {key} pairs {k - 1} {'OK' if ok else 'BAD'}")
            if not ok:
                problems.append(f"fix {fid} {path}: pairs, diff block, machine-read line or def names")
    for fid in FIXFILES:
        if f"## Fix {fid}" not in lines:
            problems.append(f"no section ## Fix {fid}")
            continue
        s = lines.index(f"## Fix {fid}")
        e = next((k for k in range(s + 1, len(lines)) if lines[k].startswith("## ")), len(lines))
        sec = lines[s:e]
        got = {f: next((x[len(f):] for x in sec if x.startswith(f)), "") for f in FIX_FIELDS}
        bad = [f.strip("- :") for f, v in got.items() if not v]
        if got[FIX_FIELDS[3]] and sorted(re.findall(r"R66-P\d\d", got[FIX_FIELDS[3]])) != ITEMS[fid]:
            bad.append("per-file item ids")
        if fid == "F4a" and "stand-in" not in "\n".join(sec):
            bad.append("F4a stand-in rehearsal limit not disclosed")
        print(f"FIXSECTION {fid} {'OK' if not bad else 'BAD ' + ', '.join(bad)}")
        problems += [f"Fix {fid} section: {b}" for b in bad]
    both = blob(FIXFILES["F7a"]["P"]).decode("utf-8")
    for fid in ("F7a", "F8a"):
        k = 1
        while exact(lines, f"{fid}-P{k}-old") is not None:
            both = both.replace(exact(lines, f"{fid}-P{k}-old"), exact(lines, f"{fid}-P{k}-new"), 1)
            k += 1
    comb = f"COMBINED F7a+F8a {FIXFILES['F7a']['P']} {sha(both.encode('utf-8'))}"
    print("COMPUTED", comb)
    print("COMBINED", "OK" if comb in mr else "BAD")
    if comb not in mr:
        problems.append("combined F7a+F8a digest")
    for key in ("MID23", "SHARDNOTE"):
        if sum(1 for x in mr if x.startswith(key + " ")) != 1:
            problems.append(f"machine-read {key}")
    note = next((x for x in mr if x.startswith("SHARDNOTE ")), "")
    if clean_total is None or f"clean {clean_total}" not in note:
        problems.append(f"SHARDNOTE lacks the clean-clone total as 'clean {clean_total}' (R66-05)")
    for token in ("REHEARSE_OK", "ELINES_OK", "PINS_OK", "READERS_OK", "APPLIED_OK", "R66-01", "R66-02",
                  "R66-03", "open questions 4 and 5"):
        if token not in text:
            problems.append(f"record lacks {token}")
    for p in problems:
        print("PROBLEM", p)
    print("DIAG_OK" if not problems else f"DIAG_PROBLEMS {len(problems)}")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-cloneapply.py

sha256 `04d20328a8ad2b12000e5df551663f2bf85070887551db148861b605e61f8889`

````python
"""66-02 clone-only fix applier (bytes I/O). Usage:
  apply <fixes.md> <clone> <id>...   for every file the ids touch, first checks once that the clone's
      bytes equal `git -C <clone> show HEAD:<path>` (W4), then applies the ids' `#### EXACT
      <id>-<key><k>-old` / `-new` pairs in id order (each old text must occur exactly once), writes
      the file and prints `APPLIED <ids touching the file, joined by +> <path> <after-sha256>`.
  restore <clone> <path>...          writes back the HEAD bytes of each path and compares them.
Prints APPLY_OK / RESTORE_OK last; refuses (exit 1) on any mismatch. Never touches the repository."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
FIXFILES = {"F4a": {"G": "tests/test_demo1a_certification_gate_record.py"},
            "F7a": {"P": "tests/test_demo1a_profile_boundaries.py"},
            "F8a": {"P": "tests/test_demo1a_profile_boundaries.py"},
            "F13a": {"S": "tests/suite_shards.json"},
            "F14a": {"T": "tests/test_v62_closing_packet.py", "M": "tests/v62_closing_packet.py"}}


def exact(lines, name):
    if lines.count("#### EXACT " + name) != 1:
        return None
    i = lines.index("#### EXACT " + name)
    assert lines[i + 1].startswith("```"), lines[i + 1]
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def head_bytes(clone, path):
    return subprocess.run(["git", "-C", str(clone), "show", f"HEAD:{path}"], capture_output=True,
                          check=True).stdout


def guard(clone):
    clone = Path(clone).resolve()
    if str(clone).lower().startswith(str(ROOT).lower()):
        print("APPLY_REFUSED the target is inside the repository", clone)
        sys.exit(1)
    return clone


def apply(fixes_md, clone, ids):
    clone = guard(clone)
    lines = Path(fixes_md).read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n")
    per_file = {}
    for fid in ids:
        for key, path in FIXFILES[fid].items():
            per_file.setdefault(path, []).append((fid, key))
    for path in per_file:
        if (clone / path).read_bytes() != head_bytes(clone, path):
            print("APPLY_REFUSED not the HEAD bytes before apply:", path)
            return 1
    out = []
    for path, pairs in per_file.items():
        data = (clone / path).read_bytes().decode("utf-8")
        for fid, key in pairs:
            k = 1
            while exact(lines, f"{fid}-{key}{k}-old") is not None:
                old, new = exact(lines, f"{fid}-{key}{k}-old"), exact(lines, f"{fid}-{key}{k}-new")
                if new is None or data.count(old) != 1:
                    print(f"APPLY_REFUSED {fid}-{key}{k} old count {data.count(old)} or no new text")
                    return 1
                data = data.replace(old, new, 1)
                k += 1
            if k == 1:
                print(f"APPLY_REFUSED no pairs for {fid}-{key}")
                return 1
        raw = data.encode("utf-8")
        (clone / path).write_bytes(raw)
        out.append(f"APPLIED {'+'.join(f for f, _ in pairs)} {path} {hashlib.sha256(raw).hexdigest()}")
    for line in out:
        print(line)
    print("APPLY_OK")
    return 0


def restore(clone, paths):
    clone = guard(clone)
    for path in paths:
        want = head_bytes(clone, path)
        (clone / path).write_bytes(want)
        same = (clone / path).read_bytes() == want
        print(f"RESTORED {path} {'SAME' if same else 'DIFFERS'}")
        if not same:
            print("RESTORE_REFUSED")
            return 1
    print("RESTORE_OK")
    return 0


def main(argv):
    if len(argv) >= 4 and argv[0] == "apply" and all(i in FIXFILES for i in argv[3:]):
        return apply(argv[1], argv[2], argv[3:])
    if len(argv) >= 3 and argv[0] == "restore":
        return restore(argv[1], argv[2:])
    print("USAGE: apply <fixes.md> <clone> <id>... | restore <clone> <path>...")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-restrict.py

sha256 `fdadb049c28bfa1271becbae03742ce438033ae898fd4403567f2aa7b3151621`

````python
"""66-02 restriction of a run output to a file set (the `delta` base of each rehearsal run).
Keeps every line up to and including the last `short test summary info` header, then only the
outcome lines whose node's file is in the set, then one recomputed summary line, so CLASS65's
`counts_agree` holds. CLASS65 (`OUTCOMES`, `HEADER_RE`, `FOLDED_RE`, `node_of`, `file_of`) via exec.
Usage: ... 66-02-restrict.py <run-out> <restricted-out> <file>...   Prints RESTRICT_OK last."""
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102
WORDS = (("failed", "FAILED"), ("passed", "PASSED"), ("skipped", "SKIPPED"), ("xfailed", "XFAIL"),
         ("xpassed", "XPASS"), ("error", "ERROR"))


def main(argv):
    if len(argv) < 3:
        print("USAGE: <run-out> <restricted-out> <file>...")
        return 2
    files = set(argv[2:])
    lines = Path(argv[0]).read_bytes().decode("utf-8", "replace").replace("\r", "").split("\n")
    start = max((i for i, x in enumerate(lines) if ns["HEADER_RE"].match(x.strip())), default=None)
    if start is None:
        print("RESTRICT_REFUSED no short test summary header")
        return 1
    kept, counts = [], {}
    for x in lines[start + 1:]:
        word, _, rest = x.partition(" ")
        if word not in ns["OUTCOMES"] or not rest:
            continue
        n = 1
        m = ns["FOLDED_RE"].fullmatch(rest) if word == "SKIPPED" else None
        if m:
            n, f = int(m.group(1)), m.group(2).rsplit(":", 1)[0]
        else:
            f = ns["file_of"](ns["node_of"](rest))
        if f in files:
            kept.append(x)
            counts[word] = counts.get(word, 0) + n
    body = ", ".join(f"{counts[k]} {w}" for w, k in WORDS if counts.get(k)) or "no tests ran"
    out = lines[:start + 1] + kept + [f"{body} in 0.00s", ""]
    Path(argv[1]).write_bytes("\n".join(out).encode("utf-8"))
    print("RESTRICTED", len(kept), body)
    print("RESTRICT_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-03-rulings.py

sha256 `5f7b00c50b7594e23615571e33224d60666d8048882d2a391e6a46bf66879c72`

````python
"""66-03 rulings tool (D66-04, D66-05). Agent-prepared mechanics; it rules on nothing.
  fill <questions.json> <66-DIAGNOSIS.md> <out.json>   fill placeholders from the record's machine-read values
  synth <filled.json> <mix> <out.json>                 a synthetic answers file (rehearsal only, never a ruling)
  render <filled.json> <answers.json> <out.md>         the verbatim record from an answers file
  parse <filled.json> <record.md>                      validate the record and derive each item's disposition
  rehearse <filled.json> <workdir>                     every synthetic mix + three tampered records (no ruling)
  fillcheck <questions.json> <66-DIAGNOSIS.md> <dir>   fill over the record and three tampered binding forms
All I/O is bytes, UTF-8, LF. Each mode prints its result lines and a final *_OK or *_REFUSED line."""
import hashlib
import json
import re
import sys
from pathlib import Path

FIXES = {"F4a": ["tests/test_demo1a_certification_gate_record.py"],
         "F7a": ["tests/test_demo1a_profile_boundaries.py"],
         "F8a": ["tests/test_demo1a_profile_boundaries.py"],
         "F13a": ["tests/suite_shards.json"],
         "F14a": ["tests/test_v62_closing_packet.py", "tests/v62_closing_packet.py"]}
PERMIT = "Permit (Recommended)"
HEX = re.compile(r"^[0-9a-f]{64}$")
MIXES = ("all-fix", "all-rebaseline", "recommended", "recommended-f4a", "label-disagree", "partial",
         "refuse-file", "pause-one", "no-durability", "split-f14a", "request-fix")


def load(path):
    return json.loads(Path(path).read_bytes().decode("utf-8"))


def dump(obj, path):
    Path(path).write_bytes((json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8"))
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def binding_lines(text):
    """Presence gate only: the exact lines APPLIED_OK and DELTA_OK inside a fenced block of the record's
    `## Rehearsals` section. The binding itself is 66-02-applied.py's APPLIED_OK, asserted in 66-02 Task 3."""
    m = re.search(r"\n## Rehearsals\n(.*?)(?=\n## |\Z)", text, re.S)
    if not m:
        return False
    inside, fenced = False, set()
    for line in m.group(1).split("\n"):
        if line.startswith("```"):
            inside = not inside
            continue
        if inside:
            fenced.add(line.rstrip())
    return "APPLIED_OK" in fenced and "DELTA_OK" in fenced


def fillcheck(qpath, dpath, work):
    """fill over the record, then over three tampered copies that must be refused."""
    w = Path(work)
    w.mkdir(parents=True, exist_ok=True)
    text = Path(dpath).read_bytes().decode("utf-8")
    lines = [f"FILLCHECK real {fill(qpath, dpath, w / 'f-real.json')[-1].split(' ')[0]}"]
    sec = re.search(r"\n## Rehearsals\n(.*?)(?=\n## |\Z)", text, re.S)
    rest = text.replace("\nAPPLIED_OK\n", "\n").replace("\nDELTA_OK\n", "\n")
    tampered = {
        "one-line": rest.replace("\n## Rehearsals\n", "\n## Rehearsals\n\n```text\nAPPLIED_OK DELTA_OK\n```\n", 1),
        "unfenced": rest.replace("\n## Rehearsals\n", "\n## Rehearsals\n\nAPPLIED_OK\nDELTA_OK\n", 1),
        "outside-section": rest.replace("\n## Rehearsals\n",
                                        "\n```text\nAPPLIED_OK\nDELTA_OK\n```\n\n## Rehearsals\n", 1),
    }
    for name, data in tampered.items():
        (w / f"t-{name}.md").write_bytes(data.encode("utf-8"))
        res = fill(qpath, w / f"t-{name}.md", w / f"f-{name}.json")[-1].split(" ")[0]
        lines.append(f"FILLCHECK {name} {res}")
    ok = sec is not None and lines[0].endswith("FILL_OK") and all(x.endswith("FILL_REFUSED") for x in lines[1:])
    return lines + ["FILLCHECK_OK" if ok else "FILLCHECK_REFUSED"]


def fill(qpath, dpath, out):
    text = Path(dpath).read_bytes().decode("utf-8")
    if "\r" in text:
        return ["FILL_REFUSED CR in the diagnosis record"]
    if not binding_lines(text):
        return ["FILL_REFUSED no exact APPLIED_OK and DELTA_OK lines in a ## Rehearsals fenced block"]
    m = re.search(r"\n## Machine-read values\n\n```text\n(.*?)\n```\n", text, re.S)
    if not m:
        return ["FILL_REFUSED no machine-read block"]
    digests, values = {}, {}
    for line in m.group(1).split("\n"):
        parts = line.split(" ")
        if parts[0] == "FIXDIGEST" and len(parts) == 6 and all(HEX.match(p) for p in parts[3:]):
            digests.setdefault(parts[1], []).append(parts[2:])
        elif parts[0] in ("MID23", "SHARDNOTE") and len(parts) > 1 and parts[0] not in values:
            values[parts[0]] = line[len(parts[0]) + 1:]
        elif not (parts[0] == "COMBINED" and len(parts) == 4 and HEX.match(parts[3])):
            return [f"FILL_REFUSED bad machine-read line {line!r}"]
    for fid, paths in FIXES.items():
        if sorted(p[0] for p in digests.get(fid, [])) != sorted(paths):
            return [f"FILL_REFUSED {fid} files {sorted(p[0] for p in digests.get(fid, []))} != {sorted(paths)}"]
    if sorted(values) != ["MID23", "SHARDNOTE"]:
        return [f"FILL_REFUSED values {sorted(values)}"]
    subs = {fid: "; ".join(f"`{p}` {b[:12]} -> {a[:12]}, diff {d[:12]}" for p, b, a, d in sorted(rows))
            for fid, rows in digests.items()}
    subs.update(values)
    raw = Path(qpath).read_bytes().decode("utf-8")
    for k, v in subs.items():
        raw = raw.replace("{" + k + "}", v.replace("\\", "\\\\").replace('"', '\\"'))
    left = sorted(set(re.findall(r"\{(F4a|F7a|F8a|F13a|F14a|MID23|SHARDNOTE)\}", raw)))
    if left:
        return [f"FILL_REFUSED unfilled {left}"]
    return [f"FILLED {dump(json.loads(raw), out)}", "FILL_OK"]


def labels(item):
    return [o["label"] for o in item["options"]]


def required_files(q, fixes):
    return [f for f in q["files"] if any(x in fixes for x in f["fixes"])]


def synth(fpath, mix, out):
    q = load(fpath)
    if mix not in MIXES:
        return [f"SYNTH_REFUSED mix {mix}"]
    ans = {}
    for t in q["tests"]:
        ls = labels(t)
        rec = next(x for x in ls if x.endswith("(Recommended)"))
        fix = next((x for x in ls if x.startswith("Fix ")), None)
        rebase = next(x for x in ls if x.startswith("Re-baseline"))
        pick = {"all-fix": fix or rec, "all-rebaseline": rebase}.get(mix, rec)
        if mix == "recommended-f4a" and t["n"] == 4:
            pick = "Fix F4a"
        if mix == "label-disagree" and t["n"] == 7:
            pick = "Fix F7a, please"
        if mix == "pause-one" and t["n"] == 9:
            pick = "Leave and pause"
        if mix == "split-f14a" and t["n"] == 15:
            pick = rebase
        if mix == "request-fix" and t["n"] == 2:
            pick = "Request a pinned fix (pauses)"
        if mix == "partial" and t["n"] > 7:
            continue
        ans[t["id"]] = pick
    chosen = {a.split(" ")[1] for a in ans.values() if a.startswith("Fix ") and a.split(" ")[1] in FIXES}
    for f in required_files(q, chosen):
        ans[f["id"]] = "Refuse" if (mix == "refuse-file" and f["id"] == "R66-P01") else PERMIT
    if "F13a" in chosen and mix != "no-durability":
        ans[q["durability"]["id"]] = "Standing re-record rule (Recommended)"
    record = {"answers": ans, "date": "SYNTHETIC", "diagnosis_commit": "SYNTHETIC", "free_text": "none"}
    return [f"SYNTH {mix} {dump(record, out)}", "SYNTH_OK"]


def items(q):
    out = [(t["id"], t["node"], t) for t in q["tests"]]
    out += [(f["id"], f["path"], f) for f in q["files"]]
    out.append((q["durability"]["id"], "tests/suite_shards.json durability", q["durability"]))
    return out


def render(fpath, apath, out):
    q, a = load(fpath), load(apath)
    ans = a["answers"]
    known = {i for i, _, _ in items(q)}
    if set(ans) - known:
        return [f"RENDER_REFUSED unknown ids {sorted(set(ans) - known)}"]
    lines = ["# Phase 66 -- per-test checkpoint rulings (D66-04, D66-05)", "",
             "**Source.** The developer's selections in the orchestrator's own `AskUserQuestion` during "
             "`/gsd-execute-phase 66` (plan 66-03), " + a["date"] + ". The options were agent-prepared from "
             "`66-DIAGNOSIS.md` (C66-D `" + a["diagnosis_commit"] + "`), and \"(Recommended)\" marks the "
             "orchestrator's recommendation. Free-text notes (verbatim): " + a["free_text"] + ".", ""]
    for rid, subject, item in items(q):
        if rid not in ans:
            continue
        opts = "; ".join(f"`{x}`" for x in labels(item))
        lines += [f"## {rid} -- {subject}", "", f"**Question (verbatim):** \"{item['question']}\"", "",
                  f"**Options offered, in order:** {opts}.", "", f"**Selected (verbatim):** \"{ans[rid]}\"", ""]
    chosen = {v.split(" ")[1] for k, v in ans.items() if k.startswith("R66-C") and v.startswith("Fix ")}
    need = {f["id"] for f in required_files(q, chosen)}
    if "F13a" in chosen:
        need.add(q["durability"]["id"])
    not_asked = [f"- {f['id']} -- {f['path']}: not asked; no selected fix edits it."
                 for f in q["files"] if f["id"] not in need]
    if "F13a" not in chosen:
        not_asked.append(f"- {q['durability']['id']}: not asked; F13a was not selected.")
    unanswered = [f"- {t['id']} -- {t['node']}" for t in q["tests"] if t["id"] not in ans]
    unanswered += [f"- {i}" for i in sorted(need) if i not in ans]
    lines += ["## Not asked", ""] + (not_asked or ["- none"]) + ["", "## Unanswered", ""]
    lines += (unanswered or ["- none"]) + [""]
    Path(out).write_bytes("\n".join(lines).encode("utf-8"))
    return [f"RENDERED {hashlib.sha256(Path(out).read_bytes()).hexdigest()}", "RENDER_OK"]


SEC = re.compile(r"^## (R66-[CPD]\d\d) -- (.+)\n\n\*\*Question \(verbatim\):\*\* \"(.*)\"\n\n"
                 r"\*\*Options offered, in order:\*\* (.*)\.\n\n\*\*Selected \(verbatim\):\*\* \"(.*)\"$", re.S)


def parse(fpath, rpath):
    q = load(fpath)
    text = Path(rpath).read_bytes().decode("utf-8")
    if "\r" in text:
        return ["PARSE_REFUSED CR byte"]
    by = {i: (s, it) for i, s, it in items(q)}
    got = {}
    for chunk in text.split("\n## ")[1:]:
        chunk = "## " + chunk.rstrip("\n")
        if chunk.startswith("## Not asked") or chunk.startswith("## Unanswered"):
            continue
        m = SEC.match(chunk)
        if not m:
            return [f"PARSE_REFUSED malformed section {chunk.split(chr(10))[0]!r}"]
        rid, subject, question, opts, sel = m.groups()
        if rid not in by or rid in got:
            return [f"PARSE_REFUSED unknown or repeated id {rid}"]
        s, it = by[rid]
        if subject != s or question != it["question"] or opts != "; ".join(f"`{x}`" for x in labels(it)):
            return [f"PARSE_REFUSED {rid} subject, question or options differ from the question set"]
        got[rid] = sel
    out, paused = [], []
    fixes_sel = {}
    for t in q["tests"]:
        sel = got.get(t["id"])
        if sel is None:
            d = "UNRULED"
        elif sel not in labels(t):
            d = "OTHER (not an offered label; ask again)"
        elif sel.startswith("Fix "):
            d = "FIX " + sel.split(" ")[1]
            fixes_sel[t["id"]] = sel.split(" ")[1]
        elif sel.startswith("Re-baseline"):
            kind = sel.split(": ", 1)[1].split(",")[0].replace(" (Recommended)", "")
            d = "REBASELINE " + {"environmental": "ENVIRONMENTAL", "stale pin": "STALE_PIN",
                                 "test defect": "TEST_DEFECT"}[kind]
        elif sel.startswith("Request "):
            d = "REQUEST_FIX (pauses; a later checkpoint)"
        else:
            d = "PAUSE"
        out.append([t, d])
    file_state = {}
    for f in q["files"]:
        sel = got.get(f["id"])
        needed = any(x in fixes_sel.values() for x in f["fixes"])
        st = ("NOT_ASKED" if not needed else "UNRULED") if sel is None else \
            ("PERMIT" if sel == PERMIT else "REFUSE" if sel == "Refuse" else "OTHER")
        if sel is not None and not needed:
            return [f"PARSE_REFUSED {f['id']} asked although no selected fix edits {f['path']}"]
        file_state[f["id"]] = st
    lines = []
    for row in out:
        t, d = row
        if d.startswith("FIX "):
            fid = d.split(" ")[1]
            bad = [f["id"] for f in q["files"] if fid in f["fixes"] and file_state[f["id"]] != "PERMIT"]
            if bad:
                d += " BLOCKED " + ",".join(bad)
                row[1] = d
        if not (d.startswith("REBASELINE") or (d.startswith("FIX ") and "BLOCKED" not in d)):
            paused.append(t["id"])
        lines.append(f"TEST #{t['n']} {t['id']} {d}")
    for f in q["files"]:
        lines.append(f"FILE {f['id']} {f['path']} {file_state[f['id']]}")
    dur = q["durability"]
    dsel = got.get(dur["id"])
    if "F13a" in fixes_sel.values():
        ds = "UNRULED" if dsel is None else (dsel if dsel in labels(dur) else "OTHER")
        if ds in ("UNRULED", "OTHER"):
            paused.append(dur["id"])
    else:
        if dsel is not None:
            return ["PARSE_REFUSED R66-D13 asked although F13a was not selected"]
        ds = "NOT_ASKED"
    lines.append(f"DURABILITY {dur['id']} {ds}")
    for fid in FIXES:
        serves = [t["id"] for t in q["tests"] if f"Fix {fid}" in [x.replace(" (Recommended)", "")
                                                              for x in labels(t)]]
        picked = [i for i in serves if fixes_sel.get(i) == fid]
        if picked and picked != serves:
            lines.append(f"SPLIT {fid} selected for {','.join(picked)} of {','.join(serves)}")
            paused.extend(i for i in serves if i not in paused)
    kinds = [d.split(" ")[0] for _, d in out]
    fixed = sum(1 for _, d in out if d.startswith("FIX ") and "BLOCKED" not in d)
    lines.append(f"COUNTS FIXED {fixed} REBASELINED {kinds.count('REBASELINE')} "
                 f"OTHER {len(out) - fixed - kinds.count('REBASELINE')}")
    lines.append("PHASE PROCEED" if not paused else "PHASE PAUSE " + ",".join(paused))
    return lines + ["PARSE_OK"]


def rehearse(fpath, work):
    """Every synthetic mix rendered and parsed, plus three tampered records that must be refused."""
    w = Path(work)
    w.mkdir(parents=True, exist_ok=True)
    lines = []
    for mix in MIXES:
        synth(fpath, mix, w / f"a-{mix}.json")
        render(fpath, w / f"a-{mix}.json", w / f"r-{mix}.md")
        res = parse(fpath, w / f"r-{mix}.md")
        lines.append(f"MIX {mix} " + " | ".join(x for x in res if x.split(" ")[0] in
                                                ("SPLIT", "COUNTS", "PHASE", "DURABILITY", "PARSE_OK")))
        lines += [f"  {x}" for x in res if x.startswith("TEST ") and "REBASELINE" not in x]
    base = (w / "r-recommended.md").read_bytes()
    tampered = {
        "question-edited": base.replace(b"Fix, re-baseline, or leave and pause?", b"Fix or pause?", 1),
        "cr-byte": base.replace(b"\n", b"\r\n", 1),
        "file-item-unneeded": (w / "r-all-rebaseline.md").read_bytes().replace(
            b"## Not asked", b"## R66-P01" + base.split(b"## R66-P01", 1)[1].split(b"\n## ", 1)[0]
            + b"\n\n## Not asked", 1),
    }
    for name, data in tampered.items():
        (w / f"t-{name}.md").write_bytes(data)
        lines.append(f"TAMPER {name} {parse(fpath, w / f't-{name}.md')[-1]}")
    ok = all(x.split(" ")[-1] != "PARSE_OK" for x in lines if x.startswith("TAMPER"))
    return lines + ["REHEARSE_OK" if ok else "REHEARSE_REFUSED"]


def main(argv):
    modes = {"fill": (fill, 3), "synth": (synth, 3), "render": (render, 3), "parse": (parse, 2),
             "rehearse": (rehearse, 2), "fillcheck": (fillcheck, 3)}
    if not argv or argv[0] not in modes or len(argv) - 1 != modes[argv[0]][1]:
        print("USAGE: fill|synth|render|parse|rehearse|fillcheck ...")
        return 2
    res = modes[argv[0]][0](*argv[1:])
    for line in res:
        print(line)
    return 0 if res[-1].endswith("_OK") else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-record.py

sha256 `4c064fa0dcbd77b0ca84b8bf10a734598b88cae55d94f635f7e982cc2f391cda`

````python
"""66-02 record generator: writes 66-DIAGNOSIS.md (UTF-8, LF) from this plan's scratch outputs.
It reads only its INPUTS (through read_input, from this script's directory) and writes only the
record (through write_record). E lines, prefixes, locations, offered labels, fix pairs, diffs,
rehearsal outputs and machine-read digests are all filled from those inputs; only the cause,
evidence, disposition and stops-proving texts are literals here (agent-written from 66-RESEARCH.md
and this plan's measurements). It rules on nothing. Usage: ... 66-02-record.py <out.md>"""
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
JUDGED = ("f4a", "f4a-neg", "f7a", "f8a", "f78", "f13a", "f14a", "all")
INPUTS = (
    "66-02-elines.json", "66-02-fixes.md", "66-03-questions.json", "66-02-elines-out.txt",
    "66-02-pins-out.txt", "66-02-readers-out.txt", "66-02-gate-out.txt", "66-02-extract-out.txt",
    "66-02-cloneneg-out.txt", "66-02-clone-out.txt", "66-02-overlay-out.txt", "66-02-rundir-out.txt",
    "66-02-reuse-out.txt", "66-02-real-collect-count.txt", "66-02-check-out.txt", "66-02-strip-out.txt",
    "66-02-overlay2-out.txt", "66-02-check2-out.txt", "66-02-standin-collect-out.txt",
    "66-02-clean-collect-count.txt", "66-02-clean-part-out.txt", "66-02-overlay-collect-count.txt",
    "66-02-overlay-collect2-count.txt", "66-02-base-judge.txt", "66-02-artifacts.txt",
    "66-02-artifacts-pin-out.txt", "66-02-f4a-artcheck.txt", "66-02-f4a-neg-artcheck.txt",
    "66-02-f7a-artcheck.txt", "66-02-f8a-artcheck.txt", "66-02-f78-artcheck.txt", "66-02-f13a-artcheck.txt",
    "66-02-f14a-artcheck.txt", "66-02-all-artcheck.txt", "66-02-f13a-e4.txt", "66-02-f14a-e5.txt",
    "66-02-all-accept.txt", "66-02-e4neg-out.txt", "66-02-audit.txt",
    "66-02-f4a-judge.txt", "66-02-f4a-neg-judge.txt", "66-02-f7a-judge.txt", "66-02-f8a-judge.txt",
    "66-02-f78-judge.txt", "66-02-f13a-judge.txt", "66-02-f14a-judge.txt", "66-02-all-judge.txt",
    "66-02-f4a-apply-out.txt", "66-02-f4a-neg-apply-out.txt", "66-02-f7a-apply-out.txt",
    "66-02-f8a-apply-out.txt", "66-02-f78-apply-out.txt", "66-02-f13a-apply-out.txt",
    "66-02-f14a-apply-out.txt", "66-02-all-apply-out.txt", "66-02-ruff-out.txt", "66-02-ruff-rc.txt",
    "66-02-applied-out.txt", "66-02-fillcheck-out.txt", "66-02-rehearse-out.txt",
    "66-02-diagcheck1-out.txt", "66-02-vv-out.txt", "66-02-vv2-out.txt",
    "66-02-p0-g.txt", "66-02-p0-p.txt", "66-02-p0-s.txt", "66-02-p0-t.txt", "66-02-p0-m.txt",
)
OPTIONAL = {"66-02-applied-out.txt", "66-02-fillcheck-out.txt", "66-02-rehearse-out.txt",
            "66-02-diagcheck1-out.txt"}


def read_input(name):
    assert name in INPUTS, name
    path = HERE / name
    if not path.exists():
        assert name in OPTIONAL, f"missing input {name}"
        return None
    return path.read_bytes()


def write_record(path, data):
    assert b"\r" not in data
    Path(path).write_bytes(data)


def text_of(name):
    raw = read_input(name)
    return None if raw is None else raw.decode("utf-8", "replace").replace("\r", "")


SHARDS = [6, 2, 2, 3, 6, 6, 5, 5, 3, 3, 3, 5, 3, 3, 3]
SETS = ("F", "F641", "BASE65", "FRESH")
FIXFILES = {"F4a": [("G", "tests/test_demo1a_certification_gate_record.py", "g")],
            "F7a": [("P", "tests/test_demo1a_profile_boundaries.py", "p")],
            "F8a": [("P", "tests/test_demo1a_profile_boundaries.py", "p")],
            "F13a": [("S", "tests/suite_shards.json", "s")],
            "F14a": [("T", "tests/test_v62_closing_packet.py", "t"), ("M", "tests/v62_closing_packet.py", "m")]}
SOURCES = [
    ("F", "ph64/64-09-shard-1-rerun.txt", "13e2d463951110b3ad98b00755fcf94ce5db3676dee471829cd014717515882d"),
    ("F", "ph64/64-09-shard-2.txt", "aec0b1262b5ac311605298d0ad9246efbdd32926a1834a3043162a59f2bab62a"),
    ("F", "ph64/64-09-shard-3-rerun.txt", "ba1a9caafacffda22744015e608ba50ae33663baf2f1707c91e3303c1427b0ba"),
    ("F", "ph64/64-09-shard-4.txt", "d72f7f47b43c0339f9834f7346ce91a4484735020f3de029f51dc0ad68dc70c6"),
    ("F", "ph64/64-09-shard-5.txt", "c6f40d955790bfae5cb042a8fdeb9a64a55372204194dd9cfd3ddee0ab0abee6"),
    ("F", "ph64/64-09-shard-6.txt", "55c17b8de0cce69839290d0b0cf3efb6d0cf0de5af10b75204b7c1cb12aef5d1"),
    ("F641", "ph641/64.1-04-shard-1.txt", "1c6a1df5e4457ae48bf96921a92e4727f115181c4d8c12874ae0f38b1100d299"),
    ("F641", "ph641/64.1-04-shard-2.txt", "c6c18ac6a1eb2cf7231b18c7b2ce12db95112a3af4de5faf67b51f76f1f3b66b"),
    ("F641", "ph641/64.1-04-shard-3-rerun.txt", "00b19f2ad2a9e3f7b6fc3ca1d7bf18bebddef9101694fda920caafd7518c944c"),
    ("F641", "ph641/64.1-04-shard-4.txt", "9e77f075a80b1333db326dbb4d7fde8d794cf49123cac8726b70413e636bb4b9"),
    ("F641", "ph641/64.1-04-shard-5.txt", "c7477ae5a163fa034c4fac502d31488b44717e14ffa2e7c2ee3d3e91c5b0927d"),
    ("F641", "ph641/64.1-04-shard-6.txt", "28e0d0f1466b8b3477bd88c0b645ca8e4e173998c39affda3a0cc1cc744614a1"),
    ("BASE65", "ph65/65-03-shard-1.txt", "413b213dc08510387b5e23c9f7c838ac8653863eb1c1ab70bf039e16277064c2"),
    ("BASE65", "ph65/65-03-shard-2.txt", "077e1ab7e1ac3df05557fc97c33d02af4284cba2e9014eaecf42e8918f350960"),
    ("BASE65", "ph65/65-03-shard-3.txt", "fd92ea135b0c436bb4373b6697b7efcc083935c538e9887201bfeddc4ecb4931"),
    ("BASE65", "ph65/65-03-shard-4.txt", "19cb333090733d1d518ca3e533c70e851c22375709cdaa15085c9a4456692169"),
    ("BASE65", "ph65/65-03-shard-5.txt", "38750f5f7ffbf31304c92a690e7ce95784d58066fd1648db00c9fd9528dc4968"),
    ("BASE65", "ph65/65-03-shard-6.txt", "2436b88271d926f027d76eb4713e3ea8016263437c5268d420c502a1d7b10649"),
    ("fresh", "66-research/15-out.txt", "ad8121f14b9ec052b2d62a67ba6b9a1f7cc7e60a8bc53cbaf70ffdf45ae3baa6"),
]
E4_NOTE = (
    "R66-E4 (`a9584b4ac4`): in the clone rehearsal (runs f13a and all only) F13a also turns "
    "`tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned` FAILED with "
    "`untracked manifest file gained: tests/test_v66_ruled_reds.py`, the pinned consequence of an uncommitted "
    "stand-in registry file; no pin is edited, and the registry plan must show that node PASSED in the real tree "
    "with `tests/test_v66_ruled_reds.py` and its R66-03 row committed in one commit, or STOP")
E5_NOTE = (
    "R66-E5 (`d97f2e0f1b`): in the clone #14 fails before the comparison F14a changes "
    "(`v62_closing_gate.CarryScanError: git show exited 128` at `p.head_inputs()`: an object the scratch clone "
    "lacks), in the clone base run and in the f14a and all runs alike, so the clone cannot prove F14a's fix of "
    "#14; that fix is proven only by research's in-memory real-tree rehearsal (render bound to `packet_commit()` "
    "equals the committed packet). #14 staying FAILED with that E line is pinned as a clone artifact for f14a and "
    "all only. F14a's fix plan must show #14 PASSED in the real tree, or STOP")
OBSERVED = ("FAILED at F, F641 and BASE65, and in the research-fresh run (`15 failed in 527.16s`, HEAD "
            "`768dc3831b`)")
REFLOG_CAUSE = (
    "`.git/logs/refs/remotes/origin/main` is 0 bytes (this plan's REFS snapshot: sha256 `e3b0c442...b855`, "
    "the empty digest) while `refs/remotes/origin/main` still equals the pinned `ORIGIN_MAIN_COMMIT` "
    "`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`; the REF layer finds no newest reflog entry. The ref did "
    "not move, so this is no fetch and not the 83-commit origin/main divergence. The first truncation is "
    "recorded in `docs/demo1b/DEMO_1B_ORIGIN_MAIN_REFLOG_SUPERSESSION.json` (2026-09-27, cause \"Unknown\"); "
    "assumption A3: git auto gc / reflog expiry is likely, and the cause is recorded as Unknown.")
REFLOG_EVIDENCE = (
    "Prior rulings, quoted as evidence only (none is a DRED-01 ruling): DI-28-SUITE-01; Phase 50 \"Keep as "
    "expected (Recommended)\"; 64-WREG F04/F05/F06/F11 \"Accept\". The supersession record carries the "
    "developer instruction that no reflog line is recreated (a reconstructed entry would be fabricated "
    "evidence).")
REFLOG_DISP = (
    "Re-baseline: environmental (Recommended). No fix is offered: recreating the reflog line is fabricated "
    "evidence and an agent reflog write (D66-03); accepting REFLOG_UNAVAILABLE edits the never-edited "
    "`src/hayes_verify/demo1a_readonly_proof.py`; a test-side fixture would stop proving that no fetch "
    "happened, the tests' purpose; re-recording the committed record edits `docs/demo1a/` (never-edited, "
    "R65-02).")
EMS23_CAUSE = (
    "`m.provenance_mismatches(..., ems_repository_root=REPO_ROOT.parent / \"ems\")` "
    "(`tests/test_demo0_summary.py:41`, `:373-379`) compares the committed `generated/demo/demo_0_summary.json` "
    "(`ems_commit` `62a8955dc28d9458cd1167fad314926e057c31fc`, `ems_branch` "
    "`feature/ems-aa3-archive-applicability-authority`, `ems_latest_tag` `ems-v0.6.0-wave2c`) with the live "
    "identity of the sibling `ems` clone, whose HEAD has moved (assumption A6: EMS is frozen at 2.0.3 "
    "`1544dc1`, from memory, not re-read). The mismatch list has 3 items: `'ems_commit'`, {MID}, "
    "`'EXTERNAL_REPOSITORIES_MODIFIED'` (measured by the 66-02 `-rA -vv` run, R66-E1; assumption A2 is "
    "settled by it).")
EMS23_EVIDENCE = (
    "E lines identical at F, F641, BASE65 and fresh; both 66-02 `-vv` runs FAILED (the first, `-q -rA -vv`, "
    "ran at net `-v` and truncated the list; the R66-E1 re-run, `-rA -vv`, shows it whole). Phase 50 saw 2 "
    "items; there are now 3. Known-failed since `SUITE-MEASURE-PHASE-40.json` (2026-10-17). Prior rulings, "
    "quoted as evidence only: Phase 50 provenance cluster \"Keep as expected (Recommended)\"; R62-B1. Both "
    "ids sit in `scripts/suite_shard_tools.py` `EXPECTED_FAILED_IDS` (`scripts/` is never written).")
EMS23_DISP = (
    "Re-baseline: environmental (Recommended). No fix is offered: regenerating `demo_0_summary.json` re-pins "
    "DEMO-0 to a moved EMS through a builder that reads the sibling clone; comparing with the recorded pin "
    "would stop proving the summary is live-current (that pin-to-committed fix is reachable only as "
    "`Request a pinned fix (pauses)`).")
CERT56_CAUSE = (
    "`(REPO_ROOT / 'evidence').exists()` is asserted False; `evidence/` exists because it holds the consumed "
    "DEMO-1B package (the run directory named by `.planning/v4.1-DEMO1B-CONSUMPTION.json`, git-ignored at "
    "`.gitignore:12`, committed record `a0117dfbeb`), the one local package the CLAUDE.md v4.1 amendment "
    "permitted. Every earlier assertion of the test passes.")
CERT56_DISP = (
    "Re-baseline: environmental (Recommended). No fix is offered: `tests/test_demo1a_certification_replay.py` "
    "is blob-pinned in the `replay_proof` group of `docs/demo1a/DEMO_1A_CERTIFICATION.json` (git_blob "
    "`4f88a9c416a244d5b96a8611999c2dc8faee238b` = HEAD's blob), enforced by "
    "`tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`; any edit "
    "turns that test red, and `docs/demo1a/**` is never-edited (R65-02). Agents may not delete the package.")
CERT56_EVIDENCE = (
    "E lines identical at F, F641, BASE65 and fresh. Prior rulings, quoted as evidence only: 64-WREG "
    "F02/F09 \"Accept\"; Phase 50 \"Keep as expected (Recommended)\".")
V62_CAUSE = (
    "The test compares the closed v6.2 packet (`.planning/phases/55-*/55-REVIEW-PACKET.md`) with live HEAD "
    "code: the only difference is the Q11 code figure source at packet lines 28-29, "
    "`run_service_entry.py@25030a9006` (packet) against `@e7002ed692` (HEAD). The values are unchanged "
    "(`exit_codes = 0,30,31,32,33,34,35,36`, `exit_code_count = 8`); the short blob id moves with each entry "
    "edit, which is why #14's F block differs by one byte. A closed record judged against HEAD is the "
    "defect.")
V62_EVIDENCE = (
    "`code_figure_lines(commit)` and `packet_problems(..., commit=...)` already take a commit, and "
    "`head_inputs()` reads the carry texts at `packet_commit()` (`658444f155`). Prior rulings, quoted as "
    "evidence only: R64-03 \"Keep old / Stop only (Recommended)\" (it did not select the logic fix pinning "
    "the render to the packet's commit); D64-10 (the closed packet records under `.planning/phases/55-*` "
    "are never edited); WOUT P01 \"Keep old (Recommended)\". F14a needs a ruling that supersedes R64-03 for "
    "Phase 66.")
ROWS = {
    1: ("EMS", "ENVIRONMENTAL",
        "The test classifies two untracked onboarding files in the live sibling `ems` clone (`_EMS_ROOT`, "
        "`tests/test_demo0_source_classifier.py:38`); "
        "`registry/real_repository_onboarding_pilot_authority.json` now classifies UNRESOLVED, not CANDIDATE. "
        "UNRESOLVED with no provider error is row 2 (SOURCE_PATH_ABSENT) or row 3 (SOURCE_PATH_GITIGNORED) "
        "of `classify_source` (`src/hayes_verify/demo0_source_classifier.py:329-333`). Which one is not "
        "measured: assumption A1 (no agent reads the sibling clone, and #1 is not run in 66-02).",
        "E lines identical at F, F641, BASE65 and fresh. PASSED at `50-08-RUN-NODES.txt:932`; FAILED since the "
        "Phase 62 baseline (`62-02-SUMMARY.md:76`). Prior ruling, quoted as evidence only: R62-B1 \"Accept as "
        "reference (Recommended)\".",
        "Re-baseline: environmental (Recommended), with assumption A1 disclosed. No fix is offered: a "
        "committed git-state fixture would stop the test proving that a real untracked EMS file cannot raise "
        "DEMO-eligibility (the synthetic tests already prove the rule); restoring the two files is a "
        "developer action in the sibling clone, outside agent scope.",
        "none (no sound hayes-side fix; see Proposed disposition)"),
    2: ("EMS", "ENVIRONMENTAL", EMS23_CAUSE, EMS23_EVIDENCE, EMS23_DISP, "none (see Proposed disposition)"),
    3: ("EMS", "ENVIRONMENTAL", EMS23_CAUSE, EMS23_EVIDENCE, EMS23_DISP, "none (see Proposed disposition)"),
    4: ("EVIDENCE", "ENVIRONMENTAL",
        "The test asserts that every `replay[\"removed_paths\"]` entry of "
        "`docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` is absent; `evidence/demo1a_runs` exists because it "
        "holds the consumed DEMO-1B package (the run directory named by "
        "`.planning/v4.1-DEMO1B-CONSUMPTION.json`, 25 files, git-ignored at `.gitignore:12`, committed record "
        "`a0117dfbeb`), the one local package the CLAUDE.md v4.1 amendment permitted.",
        "E lines identical at F, F641, BASE65 and fresh. Prior rulings, quoted as evidence only: "
        "DI-31-SUITE-01 (carried); Phase 50 \"Keep as expected (Recommended)\"; 64-WREG F01 \"Accept the new "
        "outcome\". #4 shares its cause with #5/#6, whose fix is blocked (research open question 5, deferred "
        "to the 66-03 checkpoint).",
        "Re-baseline: environmental, as #5/#6 (Recommended). F4a is offered as `Fix F4a (splits the "
        "cluster)`.",
        "F4a"),
    5: ("EVIDENCE", "ENVIRONMENTAL", CERT56_CAUSE, CERT56_EVIDENCE, CERT56_DISP,
        "none (blocked by the certification blob pin)"),
    6: ("EVIDENCE", "ENVIRONMENTAL",
        CERT56_CAUSE + " The shadowed-import lead is not the cause: `:443-447` pass.",
        CERT56_EVIDENCE, CERT56_DISP, "none (blocked by the certification blob pin)"),
    7: ("PROFILE", "STALE_PIN",
        "`len(outside)` is 62 against the pin 60. The disk glob counts the 61 tracked outside-glob modules "
        "plus the untracked Wave 2D `src/hayes_verify/evaluator_registry.py`. The Phase 45 pin (59 -> 60, "
        "`894ff8cf0d`) already counted that untracked file while 59 were tracked; `ems_v2_decision_reader.py` "
        "(61-01) and `ems_v2_run_records.py` (62-03 `adcb1c1c74`) took the tracked count to 61 without a "
        "bump, so the test is red in a clean clone too (61 against 60). Stale pin plus worktree dependence.",
        "E lines identical at F, F641, BASE65 and fresh. Prior ruling, quoted as evidence only: 64-WREG F03 "
        "\"Accept: module_scope_figures\". Forward note: a new outside-glob src module (Phase 68's fetch "
        "command) moves this figure again. {CLEAN7}",
        "Fix F7a (Recommended). F7b (pin 62) is rejected: worktree-dependent, red in a clean clone.",
        "F7a"),
    8: ("PROFILE", "STALE_PIN",
        "`_assigns_an_outcome` (`:563-584`) matches a non-docstring string constant in `CONTROL_OUTCOMES`; "
        "`src/hayes_verify/ems_v2_decision_reader.py:90-96` carries NOT_APPLICABLE in `EXPECTED_RESOLUTION`, a "
        "2.0.3 applicability result that shares its name with a demo1a control outcome (the source says no "
        "result is ever built from it). A detector name collision since 61-01 `75980ad9d9`, not a code "
        "defect.",
        "E lines identical at F, F641, BASE65 and fresh. Prior ruling, quoted as evidence only: 64-WREG F10 "
        "\"Accept the new outcome\".",
        "Fix F8a (Recommended). F8b (narrowing `_assigns_an_outcome`) is not offered: the helper is imported "
        "by `test_demo1a_control_collectors.py`, `test_demo3_module_surface.py` and "
        "`test_demo3_fixture_run_launcher.py`.",
        "F8a"),
    9: ("REFLOG", "ENVIRONMENTAL", REFLOG_CAUSE + " The sweep finds no reflog line to carry an identity "
        "segment.", REFLOG_EVIDENCE, REFLOG_DISP, "none (every repair needs a never-edited file or fabricated "
        "evidence)"),
    10: ("REFLOG", "ENVIRONMENTAL", REFLOG_CAUSE + " `all_layers_hold` is False because the REF layer fails; "
         "#10 cannot go green alone (it depends on #11's REF layer).", REFLOG_EVIDENCE, REFLOG_DISP,
         "none (every repair needs a never-edited file or fabricated evidence)"),
    11: ("REFLOG", "ENVIRONMENTAL", REFLOG_CAUSE + " The `ref_value` assertion at `:488` passes; the newest "
         "reflog entry is None.", REFLOG_EVIDENCE, REFLOG_DISP,
         "none (every repair needs a never-edited file or fabricated evidence)"),
    12: ("REFLOG", "ENVIRONMENTAL", REFLOG_CAUSE + " Research's in-memory fresh build (`probe_recon.py`) "
         "differs from the committed `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (819249 against "
         "819030 bytes) only in the REF layer: `holds` true -> false, `reason` null -> REFLOG_UNAVAILABLE, "
         "`newest_reflog_entry` -> null, `all_layers_hold` true -> false. Neither `.gitignore` nor untracked "
         "files are involved.", REFLOG_EVIDENCE, REFLOG_DISP,
         "none (the committed record is under never-edited `docs/demo1a/`)"),
    13: ("SHARD", "STALE_PIN",
         "The S2 ruling \"Minimal: shard-6 and the sum\" (`64-SUITE-RULINGS.md` § S2) set shard-6 to 3371 and "
         "`unsharded_collected` to 9387 but left shards 1-5 at 46/1493/1151/1497/1305; `count_problems` reports "
         "only the sum. Every recorded count clears its AST floor (19/786/1102/897/806/1761). The developer "
         "chose Minimal knowing it left this node red.",
         "E lines identical at F, F641, BASE65 and fresh. Measured in 66-02: {SHARDS13}. Prior rulings, "
         "quoted as evidence only: Phase 63 F2 \"Carry red to Ph 64 (Recommended)\"; S2 \"Minimal\". {CLEAN13} "
         "{E4NOTE}.",
         "Fix F13a (Recommended), with the R66-03 shard-6 row in the same manifest edit; durability (research "
         "open question 4) is the separate item R66-D13 at the 66-03 checkpoint.",
         "F13a"),
    14: ("V62", "TEST_DEFECT", V62_CAUSE, V62_EVIDENCE + " At F the right byte was `b'9'` (the F block below). "
         "R66-E3: three other nodes of this file are clone artifacts, so F14a's fix plan runs the whole file in the "
         "real tree (`## Fix F14a`). E-line audit: the clone's cause DIFFERS from BASE65's. " + E5_NOTE + ".",
         "Fix F14a (Recommended). F14b (re-rendering the packet) is rejected: D64-10, and not durable.",
         "F14a"),
    15: ("V62", "TEST_DEFECT", V62_CAUSE + " The sweep reports the `exit_codes` code figure line as not the "
         "line computed from HEAD.", V62_EVIDENCE + " R66-E3: three other nodes of this file are clone artifacts, "
         "so F14a's fix plan runs the whole file in the real tree (`## Fix F14a`).",
         "Fix F14a (Recommended), the same change as #14 (ruled per test; a split leaves the phase paused).",
         "F14a"),
}
FIXTEXT = {
    "F4a": ("#4", "that every replay-removed path is absent. With F4a it proves each is absent, or holds only "
            "the run directory named by `.planning/v4.1-DEMO1B-CONSUMPTION.json` and that directory's "
            "ancestors; any other entry under a removed path (f4a-neg) still fails.", "R66-P05"),
    "F7a": ("#7", "that an untracked module under `src/hayes_verify/` moves the scope figures. The tripwire "
            "still fires on any new committed outside-glob module.", "R66-P02"),
    "F8a": ("#8", "the tripwire firing if `ems_v2_decision_reader.py` later really assigns a control "
            "outcome.", "R66-P02"),
    "F13a": ("#13", "nothing the test proved before; the recorded counts are worktree-dependent (the "
             "manifest lists 13 untracked developer test files), and every later test node added in Phases "
             "67-69 re-reds #13 unless that phase re-records (R66-D13).", "R66-P01"),
    "F14a": ("#14, #15", "that the closed v6.2 packet's Q11 code figures still describe HEAD's entry module; "
             "they are judged at the packet's own commit (`packet_commit()`). The packet itself is untouched "
             "(D64-10).", "R66-P03 (tests/test_v62_closing_packet.py) and R66-P04 (tests/v62_closing_packet.py)"),
}
NOTES = {
    "F4a": ["- Rehearsal limit: the clone's `evidence/` holds a one-file stand-in run directory "
            "(`STAND_IN.txt`, named from the clone's own `.planning/v4.1-DEMO1B-CONSUMPTION.json`), not the "
            "real 25-file package; no script opens the real tree's `evidence/`. F4a's fix plan must therefore "
            "run set G in the real tree before committing.",
            "- The record name is built from fragments, as sweep (q) of `tests/test_demo1b_consumption_record.py` "
            "requires; no name `monkeypatch`, `_state_of` or `_tree_state` is used."],
    "F7a": ["- Method: the tracked names are read from HEAD's tree through the module's already-imported "
            "read-only git reader (`reader.resolve_head_commit`, `reader.read_commit`, `reader.read_tree`), "
            "not by a `git ls-files` subprocess: the file names `demo1b_run.py`, so sweep (l) of "
            "`tests/test_demo1b_consumption_record.py` refuses a `subprocess` import or call in it. Agent pick "
            "(not a ruling)."],
    "F8a": [],
    "F13a": ["- The figures are the real-tree read-only collect-only figures (R66-E2) with the stand-in's 14 "
             "nodes (a scoped clone collect of the stand-in file alone) added to shard-6; the fix plan "
             "re-measures with a real-tree collect at the final Phase 66 tree and STOPs if its figures differ "
             "from this text. `seconds`, `measured`, `manifest_version` and every other `files` entry are "
             "unchanged.",
             "- " + E4_NOTE + ". The f13a and all judges therefore print `DELTA_DIFFERS` with that single "
             "`DIFF changed` line; `66-02-artifacts.py e4` checks the single extra flip, the exact E line, the "
             "pre-registered NODES line and ARTIFACTS_SAME, and prints `E4_OK` (outputs in § Rehearsals)."],
    "F14a": ["- Two files: the render (`tests/v62_closing_packet.py`, key M) and the sweep "
             "(`tests/test_v62_closing_packet.py`, key T); neither alone turns both #14 and #15.",
             "- Clone artifacts (R66-E3): three nodes of `tests/test_v62_closing_packet.py` are clone-environment "
             "artifacts in every clone run, unchanged by F14a: `test_every_carried_id_is_in_the_packet` "
             "(`CarryScanError: git show exited 128`), `test_the_disclosures_are_present` and "
             "`test_the_seal_and_exit_figures_equal_the_code_two_ways` (`FileNotFoundError: [WinError 2]`), all "
             "PASSED in BASE65. The clone rehearsal therefore does not show F14a against those three; F14a's fix "
             "plan must run the whole of `tests/test_v62_closing_packet.py` in the real tree before committing.",
             "- " + E5_NOTE + ". The f14a and all judges therefore print `DELTA_DIFFERS` with the single "
             "`DIFF flip` line for #14 (plus R66-E4's line in all); `66-02-artifacts.py accept` checks the exact "
             "ruled DIFF lines, the clone E line, the NODES line and ARTIFACTS_SAME, and prints `ACCEPT_OK`."],
}
RUN_OF = {"F4a": ["f4a", "f4a-neg", "all"], "F7a": ["f7a", "f78", "all"], "F8a": ["f8a", "f78", "all"],
          "F13a": ["f13a", "all"], "F14a": ["f14a", "all"]}


def exact(lines, name):
    if lines.count("#### EXACT " + name) != 1:
        return None
    i = lines.index("#### EXACT " + name)
    j = lines.index("```", i + 2)
    return "\n".join(lines[i + 2:j]) + "\n"


def fence(body, kind="text"):
    return [f"```{kind}", *body.rstrip("\n").split("\n"), "```"]


def blocks_of(text):
    out, cur = {}, None
    for line in text.split("\n"):
        m = re.match(r"^_+ (test[^ ]+) _+$", line.strip())
        if m or line.startswith("====="):
            cur = m.group(1) if m else None
            if cur:
                out.setdefault(cur, [])
            continue
        if cur:
            out[cur].append(line)
    return out


def shard_line(name):
    t = text_of(name)
    vals = [x.split(" ")[2] for x in t.split("\n") if x.startswith("SHARD ")]
    total = next(x.split(" ")[1] for x in t.split("\n") if x.startswith("TOTAL "))
    return "/".join(vals), total


def main(argv):
    if len(argv) != 1:
        print("USAGE: <out.md>")
        return 2
    el = json.loads(read_input("66-02-elines.json").decode("utf-8"))
    qs = {t["n"]: t for t in json.loads(read_input("66-03-questions.json").decode("utf-8"))["tests"]}
    fixes = text_of("66-02-fixes.md").split("\n")
    pins = {x.split(" ")[1]: x for x in text_of("66-02-pins-out.txt").split("\n") if x.startswith("PIN ")}
    vv2 = text_of("66-02-vv2-out.txt")
    items = [x.split("'")[1] for x in vv2.split("\n") if re.match(r"^E\s+\+?\s+'[A-Za-z_]+',?$", x)]
    ok3 = len(items) == 6 and items[:3] == items[3:] and items[0] == "ems_commit"
    mid = f"'{items[1]}'" if ok3 and items[2] == "EXTERNAL_REPOSITORIES_MODIFIED" else "UNMEASURED"
    clean = text_of("66-02-clean-part-out.txt")
    cblocks = blocks_of(clean)
    rc, rct = shard_line("66-02-real-collect-count.txt")
    ov, ovt = shard_line("66-02-overlay-collect-count.txt")
    cl, clt = shard_line("66-02-clean-collect-count.txt")
    sc = re.findall(r"^(\d+) tests? collected", text_of("66-02-standin-collect-out.txt"), re.M)
    stn = int(sc[-1]) if sc else 0
    rcv = [int(x) for x in rc.split("/")]
    st = "/".join(str(v + (stn if i == 5 else 0)) for i, v in enumerate(rcv))
    stt = str(int(rct) + stn)

    def clean_of(node):
        name = node.split("::", 1)[1]
        e = [x for x in cblocks.get(name, []) if x.startswith("E ")]
        failed = any(x.startswith("FAILED " + node) for x in clean.split("\n"))
        return failed, e

    f7, e7 = clean_of(qs[7]["node"])
    f13, e13 = clean_of(qs[13]["node"])
    c7 = ("Clean clone (R66-05, P0 tree without the 16 developer paths): FAILED, E lines below." if f7
          else "Clean clone (R66-05): PASSED.")
    c13 = ("Clean clone (R66-05, P0 tree without the 16 developer paths): FAILED, E lines below." if f13
           else "Clean clone (R66-05): PASSED.")
    note = (f"SHARDNOTE faithful real-tree read-only collect {rc}, total {rct} (R66-E2); clone collects ignore "
            f"tests/test_demo0_population_gate_mutation_kills.py ({int(rct) - int(ovt)} shard-5 nodes; its module "
            f"scope resolves the sibling clone, which the scratch clone sits beside none of), so the overlay clone "
            f"collects {ov}, total {ovt}; clean clone (overlay stripped, same ignore) {cl}, clean {clt}; the 13 "
            f"untracked manifest-listed developer test files carry {int(ovt) - int(clt)} nodes; F13a {st}, "
            f"total {stt} = {rct} + {stn} stand-in nodes; #7 clean clone "
            f"{'FAILED, ' + (e7[0][1:].strip() if e7 else '') if f7 else 'PASSED'}; " + E4_NOTE)
    out = ["# Phase 66 -- diagnosis of the 15 reds (DRED-01, D66-03, D66-04, D66-05)", "",
           "Written by an agent (plan 66-02) from measurement. It proposes; it rules on nothing (D66-03). "
           "\"(Recommended)\" marks an agent recommendation. Every E line, prefix, location, offered label, "
           "fix text, diff and digest below is filled by script (`66-02-record.py`) from the plan's scratch "
           "outputs, never hand-typed; causes, evidence and dispositions are agent text from 66-RESEARCH.md "
           "§ Diagnosis and this plan's measurements, with every assumption labelled (A1, A3, A6; A2 settled "
           "by the R66-E1 `-vv` re-run).", "",
           "Research open questions: Q1-Q3 are resolved by R66-01, R66-02 and R66-03 (66-PLAN-RULINGS.md); "
           "open questions 4 and 5 are deferred to the 66-03 checkpoint (R66-D13, and R66-C04's options).", "",
           "Execute ruling R66-E1 (`66-RULINGS-EXECUTE.md`, `3217fdfc2a`): the plan's `-q -rA -vv` measurement "
           "of #2/#3 ran at net `-v` and truncated the list; it was re-run as `-rA -vv` (`66-02-vv2-out.txt`, the "
           "file of record). Both outputs are kept.", "",
           "Execute ruling R66-E2 (`b72a93c5e7`; revised plan `8caf9e4bf3`): the first clone collects printed no "
           "node ids (a doubled `-q`) and were interrupted by "
           "`tests/test_demo0_population_gate_mutation_kills.py`, whose module scope resolves the sibling `ems` "
           "clone. The revision takes the whole-tree shard figures from one read-only real-tree collect-only "
           "(`-B -p no:cacheprovider`, porcelain `-uall --ignored` unchanged), uses one `-q` everywhere, and "
           "ignores that module (20 shard-5 nodes) in every clone collect; F7a takes its reader form as exact "
           "plan text.", "",
           "Execute ruling R66-E3 (`364d05d924`): the clone base run over the 28 rehearsal files was not FAITHFUL to "
           "BASE65 (`ARTIFACTS 48`: the clone has no `.venv`, no sibling ems clone, not every object of the "
           "repository, and one node id embeds its absolute path). Those 48 nodes are the pinned clone baseline "
           "(`66-02-artifacts.txt`, below); every fix run reproduces them unchanged, judged by `66-02-judge.py "
           "delta` against that base run. Three of them are in F14a's own file (see `## Fix F14a`).", "",
           "Execute ruling " + E4_NOTE + " (see row #13 and `## Fix F13a`).", "",
           "Execute ruling " + E5_NOTE + " (see row #14 and `## Fix F14a`).", "",
           "E-line audit (R66-E5, `66-02-audit.txt` in § Rehearsals): of the 6 reds the clone base run reproduced, "
           "#7, #8, #13 and #15 fail there with exactly their BASE65 E lines, #4 with its BASE65 E lines except the "
           "clone's root path, and #14 with a different cause (`CarryScanError: git show exited 128`, BASE65 "
           "`At index 2006 diff`). So every fix run judged DELTA_OK, and f13a, relied on a target red whose clone "
           "cause equals its real cause; only #14 (f14a, all) did not, and it is pinned by R66-E5.", "",
           "## Sources", "", "| Set | Retained output (scratch) | sha256 |", "|---|---|---|"]
    out += [f"| {s} | `{p}` | `{h}` |" for s, p, h in SOURCES]
    out += [""]
    for n in range(1, 16):
        t = qs[n]
        node = t["node"]
        rec = el[node]
        cluster, cls, cause, evidence, disp, cand = ROWS[n]
        cause = cause.replace("{MID}", f"`{mid}`")
        evidence = evidence.replace("{CLEAN7}", c7).replace("{CLEAN13}", c13).replace("{E4NOTE}", E4_NOTE).replace(
            "{SHARDS13}", f"real-tree read-only collect {rc} = {rct} (R66-E2); overlay clone, ems-resolving "
                          f"module ignored, {ov} = {ovt}; clean clone {cl} = {clt}; F13a's figures, the real-tree "
                          f"ones with the {stn}-node stand-in in shard-6, {st} = {stt}")
        prefixes = " / ".join(hashlib.sha256("\n".join(rec[s]["E"]).encode("utf-8")).hexdigest()[:16]
                              for s in SETS)
        observed = OBSERVED
        if n in (2, 3):
            observed += "; FAILED in both 66-02 `-vv` runs"
        if n == 7:
            observed += "; " + ("FAILED" if f7 else "PASSED") + " in the 66-02 clean clone"
        if n == 13:
            observed += "; " + ("FAILED" if f13 else "PASSED") + " in the 66-02 clean clone"
        out += [f"## #{n} -- {node}", "",
                f"- Shard (BASE65): {SHARDS[n - 1]}",
                f"- Cluster: {cluster}",
                f"- Observed: {observed}",
                f"- E-line sha256 prefixes (F / F641 / BASE65 / fresh): {prefixes}",
                f"- Location: {rec['BASE65']['where'][0]}",
                f"- Cause class: {cls}",
                f"- Cause: {cause}",
                f"- Evidence: {evidence}",
                f"- Proposed disposition: {disp}",
                "- Offered options (66-03): " + "; ".join(f"`{o['label']}`" for o in t["options"]),
                f"- Candidate fixes: {cand}", ""]
        if n in (7, 13):
            failed, e = (f7, e7) if n == 7 else (f13, e13)
            if not failed:
                out += ["- Clean clone: PASSED", ""]
        out += ["E lines (BASE65, verbatim):", "", *fence("\n".join(rec["BASE65"]["E"])), ""]
        if n == 14:
            out += ["E lines (F, verbatim):", "", *fence("\n".join(rec["F"]["E"])), ""]
        if n in (7, 13):
            failed, e = (f7, e7) if n == 7 else (f13, e13)
            if failed:
                out += ["E lines (clean clone, verbatim):", "", *fence("\n".join(e)), ""]
    # fix sections
    for fid, files in FIXFILES.items():
        serves, stops, item = FIXTEXT[fid]
        status = "; ".join(f"`{pins[path]}`" for _, path, _ in files)
        verdicts = []
        for r in RUN_OF[fid]:
            j = text_of(f"66-02-{r}-judge.txt").split("\n")
            nodes = next((x for x in j if x.startswith("NODES ")), "")
            last = [x for x in j if x.strip()][-1]
            verdicts.append(f"`{r}`: {last} ({nodes})")
        out += [f"## Fix {fid}", "", f"- Serves: {serves}", f"- Stops proving: {stops}",
                f"- Pinned-file status: {status}", f"- Per-file item: {item}",
                "- Rehearsal verdicts: " + "; ".join(verdicts), *NOTES[fid], ""]
        for key, path, b in files:
            before = read_input(f"66-02-p0-{b}.txt").decode("utf-8")
            data = before
            k = 1
            while exact(fixes, f"{fid}-{key}{k}-old") is not None:
                old, new = exact(fixes, f"{fid}-{key}{k}-old"), exact(fixes, f"{fid}-{key}{k}-new")
                assert data.count(old) == 1, (fid, key, k)
                data = data.replace(old, new, 1)
                kind = "json" if path.endswith(".json") else "python"
                out += [f"#### EXACT {fid}-{key}{k}-old", *fence(old, kind), "",
                        f"#### EXACT {fid}-{key}{k}-new", *fence(new, kind), ""]
                k += 1
            assert k > 1, (fid, key)
            diff = "".join(difflib.unified_diff(before.splitlines(True), data.splitlines(True),
                                                f"a/{path}", f"b/{path}", n=3))
            out += [f"#### EXACT {fid}-{key}-diff", *fence(diff, "diff"), ""]
    # rehearsals
    out += ["## Rehearsals", "",
            "Every output below is the whole stdout of its script or run (CR stripped), from the 66-02 scratch "
            "directory. Clone runs are in a `--no-hardlinks` scratch clone of PLAN_BASE overlaid with the "
            "working tree's 16 src/tests developer paths (R66-05); the clean-clone figures are measured before "
            "the overlay.", ""]
    shown = ["66-02-reuse-out.txt", "66-02-gate-out.txt", "66-02-extract-out.txt", "66-02-elines-out.txt",
             "66-02-pins-out.txt", "66-02-readers-out.txt", "66-02-real-collect-count.txt",
             "66-02-cloneneg-out.txt", "66-02-clone-out.txt", "66-02-overlay-out.txt", "66-02-check-out.txt",
             "66-02-strip-out.txt", "66-02-clean-collect-count.txt", "66-02-overlay2-out.txt",
             "66-02-check2-out.txt", "66-02-overlay-collect-count.txt", "66-02-rundir-out.txt",
             "66-02-base-judge.txt", "66-02-artifacts-pin-out.txt", "66-02-artifacts.txt",
             "66-02-standin-collect-out.txt"]
    for r in JUDGED:
        shown += [f"66-02-{r}-apply-out.txt", f"66-02-{r}-judge.txt", f"66-02-{r}-artcheck.txt"]
    shown += ["66-02-f13a-e4.txt", "66-02-f14a-e5.txt", "66-02-all-accept.txt", "66-02-e4neg-out.txt",
              "66-02-audit.txt",
              "66-02-overlay-collect2-count.txt", "66-02-ruff-out.txt", "66-02-ruff-rc.txt",
              "66-02-applied-out.txt", "66-02-fillcheck-out.txt", "66-02-rehearse-out.txt"]
    for name in shown:
        body = text_of(name)
        if body is None:
            continue
        out += [f"### {name}", "", *fence(body), ""]
    vvlines = [x for x in text_of("66-02-vv-out.txt").split("\n") if x.startswith("E ") or " failed" in x]
    vv2lines = [x for x in vv2.split("\n") if x.startswith("E ") or " failed" in x]
    out += ["### 66-02-vv-out.txt (E lines and summary; the plan's `-q -rA -vv`, net `-v`)", "",
            *fence("\n".join(vvlines)), "",
            "### 66-02-vv2-out.txt (E lines and summary; the R66-E1 `-rA -vv` re-run)", "",
            *fence("\n".join(vv2lines)), ""]
    # machine-read values
    dc = text_of("66-02-diagcheck1-out.txt") or ""
    computed = [x[len("COMPUTED "):] for x in dc.split("\n") if x.startswith("COMPUTED ")]
    out += ["## Machine-read values", "", "```text", *computed, f"MID23 {mid}", note, "```", ""]
    data = "\n".join(out).encode("utf-8")
    write_record(argv[0], data)
    print("RECORD", len(data), hashlib.sha256(data).hexdigest(), "computed", len(computed), "mid", mid)
    print("RECORD_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-rundir.py

sha256 `a4588e04464f3fd36594dc912328e6a93a2425094e9f4c87ab3a294177495873`

````python
"""66-02 stand-in run directory, inside the scratch clone only (never the real tree's evidence/).
Usage:
  make <clone>         reads the clone's own .planning/v4.1-DEMO1B-CONSUMPTION.json, prints its
                       `run_directory` key and value, and creates <clone>/<run_directory>/STAND_IN.txt
                       holding `stand-in\\n`.
  neg <clone>          adds the f4a-neg extra directory <clone>/evidence/demo1a_runs/EXTRA-66-02/
                       (one file EXTRA.txt) beside the stand-in.
  unneg <clone>        removes that extra directory.
Prints RUNDIR_OK last."""
import json
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")


def clone_of(arg):
    c = Path(arg).resolve()
    if str(c).lower().startswith(str(ROOT).lower()) or not (c / ".git").exists():
        print("RUNDIR_REFUSED not a scratch clone", c)
        sys.exit(1)
    return c


def main(argv):
    if len(argv) != 2 or argv[0] not in ("make", "neg", "unneg"):
        print("USAGE: make|neg|unneg <clone>")
        return 2
    c = clone_of(argv[1])
    extra = c / "evidence" / "demo1a_runs" / "EXTRA-66-02"
    if argv[0] == "make":
        record = json.loads((c / ".planning" / "v4.1-DEMO1B-CONSUMPTION.json").read_bytes().decode("utf-8"))
        name = record["run_directory"]
        print("RUNDIR_KEY run_directory", name)
        target = c / name / "STAND_IN.txt"
        target.parent.mkdir(parents=True, exist_ok=False)
        target.write_bytes(b"stand-in\n")
        print("RUNDIR_MADE", target.relative_to(c).as_posix())
    elif argv[0] == "neg":
        extra.mkdir(parents=False, exist_ok=False)
        (extra / "EXTRA.txt").write_bytes(b"extra\n")
        print("RUNDIR_NEG", extra.relative_to(c).as_posix())
    else:
        (extra / "EXTRA.txt").unlink()
        extra.rmdir()
        print("RUNDIR_UNNEG", "absent" if not extra.exists() else "PRESENT")
    print("RUNDIR_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-fixesgen.py

sha256 `37409774971011fac2361787e46a525cc76b5506e492377dcd399455df9cbf22`

````python
"""66-02 fixes.md generator (R66-E2): F7a's four texts are copied byte for byte from the extracted
66-02-F7a-P1-old.txt / -P1-new.txt / -P2-old.txt / -P2-new.txt; the F4a, F8a, F13a and F14a pairs are
literals here (the Candidate fix shapes forms, against the P0 bytes). Writes 66-02-fixes.md beside
this script and prints one PAIR line per pair and FIXESGEN_OK."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def f7a(name):
    return (HERE / f"66-02-F7a-{name}.txt").read_bytes().decode("utf-8")


F4A_OLD = '''    removed = replay["removed_paths"]
    assert len(removed) > 0
    for path in removed:
        assert not (REPO_ROOT / path).exists(), path
'''
F4A_NEW = '''    removed = replay["removed_paths"]
    assert len(removed) > 0
    # Phase 66 (66-DIAGNOSIS.md F4a): a removed path may exist only when its whole tree is the
    # run directory the DEMO-1B consumption record names (the one authorized local package) and
    # that directory's ancestors; every other replay-removed path stays absent.
    record_name = "v4.1-DEMO1B-" + "CONSUMPTION" + ".json"
    consumed = json.loads((REPO_ROOT / ".planning" / record_name).read_bytes().decode("utf-8"))
    run_directory = consumed["run_directory"]
    ancestors = {run_directory.rsplit("/", k)[0] for k in range(run_directory.count("/") + 1)}
    for path in removed:
        if not (REPO_ROOT / path).exists():
            continue
        assert run_directory.startswith(path + "/"), path
        for entry in (REPO_ROOT / path).rglob("*"):
            name = entry.relative_to(REPO_ROOT).as_posix()
            assert name in ancestors or name.startswith(run_directory + "/"), name
'''
F8A = [
    ('''# verdict the pure comparison returned. The comparison and collector modules take no exemption.
_OUTSIDE_GLOB_ROUTING_EXEMPTIONS: Final[frozenset[str]] = frozenset(
''', '''# verdict the pure comparison returned. The comparison and collector modules take no exemption.
#
# Phase 66 (66-DIAGNOSIS.md F8a): ems_v2_decision_reader.py (61-01) carries NOT_APPLICABLE in
# EXPECTED_RESOLUTION, a 2.0.3 applicability result that shares its name with a control outcome;
# the module builds no control result from it. It is admitted by name, 10 -> 11.
_OUTSIDE_GLOB_ROUTING_EXEMPTIONS: Final[frozenset[str]] = frozenset(
'''),
    ('''        "demo3_control_evaluators.py",
        "evaluators.py",
''', '''        "demo3_control_evaluators.py",
        "ems_v2_decision_reader.py",
        "evaluators.py",
'''),
    ('''    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 10
''', '''    assert len(_OUTSIDE_GLOB_ROUTING_EXEMPTIONS) == 11
'''),
]
F14A_T = [('''    assert p.packet_problems(text, inputs=inputs) == []
''', '''    assert p.packet_problems(text, inputs=inputs, commit=p.packet_commit()) == []
''')]
F14A_M = [('''        render_code_section(),
''', '''        render_code_section(packet_commit(root)),
''')]
F13A = [
    ('  "unsharded_collected": 9387,\n', '  "unsharded_collected": 9440,\n'),
    ('      "collected": 46,\n', '      "collected": 57,\n'),
    ('      "collected": 1493,\n', '      "collected": 1534,\n'),
    ('      "collected": 1151,\n', '      "collected": 1628,\n'),
    ('      "collected": 1497,\n', '      "collected": 1498,\n'),
    ('        "tests/test_v61_closing_gate.py",\n        "tests/test_v6_closing_gate.py",\n',
     '        "tests/test_v61_closing_gate.py",\n        "tests/test_v66_ruled_reds.py",\n'
     '        "tests/test_v6_closing_gate.py",\n'),
    ('      "collected": 3371,\n', '      "collected": 3418,\n'),
]
SECTIONS = [
    ("F7a", "P", "python", [(f7a("P1-old"), f7a("P1-new")), (f7a("P2-old"), f7a("P2-new"))]),
    ("F8a", "P", "python", F8A),
    ("F14a", "T", "python", F14A_T),
    ("F14a", "M", "python", F14A_M),
    ("F4a", "G", "python", [(F4A_OLD, F4A_NEW)]),
    ("F13a", "S", "json", F13A),
]


def main():
    out = ["# 66-02 candidate fixes (exact pairs against the P0 bytes; applied in the scratch clone only)", ""]
    for fid, key, kind, pairs in SECTIONS:
        for k, (old, new) in enumerate(pairs, 1):
            for side, body in (("old", old), ("new", new)):
                assert body.endswith("\n") and "\n```\n" not in "\n" + body
                out += [f"#### EXACT {fid}-{key}{k}-{side}", f"```{kind}", *body[:-1].split("\n"), "```", ""]
            print("PAIR", f"{fid}-{key}{k}", hashlib.sha256(new.encode("utf-8")).hexdigest()[:16])
    data = "\n".join(out).encode("utf-8")
    assert b"\r" not in data
    (HERE / "66-02-fixes.md").write_bytes(data)
    print("FIXES", len(data), hashlib.sha256(data).hexdigest())
    print("FIXESGEN_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
````

### 66-02-p0blobs.py

sha256 `054ae4a14e8df5bb5f14421fedbe4cb1c85737529b8a1603b91ebd0908c0ad41`

````python
"""66-02 P0 blob copies for the record generator (which may not call git): writes the bytes of
`git show P0:<path>` for each fix file to `66-02-p0-<key>.txt` beside this script (read only from
git objects; the real tree's files are not opened). Prints one line per file and P0BLOBS_OK."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
P0 = "60db307156e339c9ba4a45324dcc4c4f88be07c9"
HERE = Path(__file__).resolve().parent
FILES = {"g": "tests/test_demo1a_certification_gate_record.py", "p": "tests/test_demo1a_profile_boundaries.py",
         "s": "tests/suite_shards.json", "t": "tests/test_v62_closing_packet.py", "m": "tests/v62_closing_packet.py"}
for key, path in FILES.items():
    data = subprocess.run(["git", "show", f"{P0}:{path}"], cwd=str(ROOT), capture_output=True,
                          check=True).stdout
    (HERE / f"66-02-p0-{key}.txt").write_bytes(data)
    print("P0BLOB", key, path, len(data), hashlib.sha256(data).hexdigest())
print("P0BLOBS_OK")
sys.exit(0)
````

### 66-02-runstep.sh

sha256 `2ba52d6a1e6961525f92b2256ee649e2c4071e0a1252780b89cc6a053388d461`

````bash
#!/usr/bin/env bash
# 66-02 one rehearsal-matrix row, strictly sequential (one pytest at a time):
#   process check -> extras -> apply (clone only) -> pytest (clone) -> restrict base -> judge -> lint
#   (row "all" only) -> restore the clone. No clone command adds a second -q (R66-E2).
# Usage: 66-02-runstep.sh <R> "<fix ids>" "<set keys>" "<flip numbers>" <newfile 0|1> <extra none|neg|standin>
source /c/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/d4b6a969-7d4e-4ddf-aac1-3c99d7089c67/scratchpad/66-02-vars.sh
R=$1; IDS=$2; KEYS=$3; FLIPS=$4; NEWFILE=$5; EXTRA=$6
NEW=tests/test_v66_ruled_reds.py
declare -A NODE=(
  [4]="tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest"
  [7]="tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set"
  [8]="tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set"
  [13]="tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor"
  [14]="tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs"
  [15]="tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep"
)
declare -A FILEOF=([F4a]="tests/test_demo1a_certification_gate_record.py" [F7a]="tests/test_demo1a_profile_boundaries.py"
  [F8a]="tests/test_demo1a_profile_boundaries.py" [F13a]="tests/suite_shards.json"
  [F14a]="tests/test_v62_closing_packet.py tests/v62_closing_packet.py")
PROCS=$(ps -W | grep -i venv | grep -ic "pytho[n]")
echo "$PROCS" > "$SCRATCH/66-02-$R-procs.txt"
if [ "$PROCS" != "0" ]; then echo "STEP_REFUSED procs $PROCS"; exit 1; fi
case "$EXTRA" in
  standin) cp "$SCRATCH/66-02-standin.py" "$CLONE/$NEW" ;;
  neg) "$ROOTPY" -B "$SCRATCH/66-02-rundir.py" neg "$CLONE" > "$SCRATCH/66-02-$R-neg.txt" 2>&1 || { echo STEP_REFUSED neg; exit 1; } ;;
esac
"$ROOTPY" -B "$SCRATCH/66-02-cloneapply.py" apply "$SCRATCH/66-02-fixes.md" "$CLONE" $IDS > "$SCRATCH/66-02-$R-apply-out.txt" 2>&1
tail -n 1 "$SCRATCH/66-02-$R-apply-out.txt" | grep -qx APPLY_OK || { echo "STEP_REFUSED apply"; cat "$SCRATCH/66-02-$R-apply-out.txt"; exit 1; }
FILES=$(for k in $KEYS; do cat "$SCRATCH/66-02-set-$k.txt"; done | tr -d '\r' | sort -u)
RUNFILES=$FILES
[ "$NEWFILE" = "1" ] && RUNFILES="$FILES $NEW"
(cd "$CLONE" && "$ROOTPY" -B "$SCRATCH/66-02-clone.py" run $RUNFILES > "$SCRATCH/66-02-$R-out.txt" 2>&1; echo "PYTEST_EXIT=$?" > "$SCRATCH/66-02-$R-exit.txt")
"$ROOTPY" -B "$SCRATCH/66-02-restrict.py" "$SCRATCH/66-02-base-out.txt" "$SCRATCH/66-02-$R-base.txt" $FILES > "$SCRATCH/66-02-$R-restrict.txt" 2>&1
JARGS=()
for n in $FLIPS; do JARGS+=(--flip "${NODE[$n]}"); done
[ "$NEWFILE" = "1" ] && JARGS+=(--new-file "$NEW")
"$ROOTPY" -B "$SCRATCH/66-02-judge.py" delta "$SCRATCH/66-02-$R-base.txt" "$SCRATCH/66-02-$R-out.txt" "${JARGS[@]}" > "$SCRATCH/66-02-$R-judge.txt" 2>&1
# R66-E3: the pinned 48 clone artifacts must recur unchanged (extra evidence beside the delta judge).
"$ROOTPY" -B "$SCRATCH/66-02-artifacts.py" check "$SCRATCH/66-02-$R-out.txt" $FILES > "$SCRATCH/66-02-$R-artcheck.txt" 2>&1
if [ "$R" = "all" ]; then
  mkdir -p "$SCRATCH/66-02-lint"
  cp "$CLONE/tests/test_demo1a_certification_gate_record.py" "$SCRATCH/66-02-lint/G.py"
  cp "$CLONE/tests/test_demo1a_profile_boundaries.py" "$SCRATCH/66-02-lint/P.py"
  cp "$CLONE/tests/test_v62_closing_packet.py" "$SCRATCH/66-02-lint/T.py"
  cp "$CLONE/tests/v62_closing_packet.py" "$SCRATCH/66-02-lint/M.py"
  "$ROOTPY" -m ruff check --no-cache --config /c/temp/standars/hayes-verify/pyproject.toml "$SCRATCH"/66-02-lint/*.py > "$SCRATCH/66-02-ruff-out.txt" 2>&1; echo "RUFF_RC=$?" > "$SCRATCH/66-02-ruff-rc.txt"
fi
TOUCHED=$(for i in $IDS; do echo ${FILEOF[$i]}; done | tr ' ' '\n' | sort -u)
"$ROOTPY" -B "$SCRATCH/66-02-cloneapply.py" restore "$CLONE" $TOUCHED > "$SCRATCH/66-02-$R-restore.txt" 2>&1
case "$EXTRA" in
  standin) rm "$CLONE/$NEW" ;;
  neg) "$ROOTPY" -B "$SCRATCH/66-02-rundir.py" unneg "$CLONE" >> "$SCRATCH/66-02-$R-neg.txt" 2>&1 ;;
esac
echo "STEP $R exit $(cat "$SCRATCH/66-02-$R-exit.txt") judge $(tail -n 1 "$SCRATCH/66-02-$R-judge.txt") artifacts $(tail -n 1 "$SCRATCH/66-02-$R-artcheck.txt") restore $(tail -n 1 "$SCRATCH/66-02-$R-restore.txt") clone-status $(git -C "$CLONE" status --porcelain --untracked-files=no | wc -l)"
````

### 66-02-artifacts.py

sha256 `f133cea4c19bb2dd0e52cc908d1f0532f4e3eaa88c49a67f8540fa4015104b38`

````python
"""66-02 R66-E3 clone baseline. Modes:
  pin                writes 66-02-artifacts.txt from the base judge's DIFF lines (one line per artifact:
                     `<node>\\t<BASE65 outcome>\\t<clone outcome>`), after checking that the base output and judge
                     have the digests R66-E3 pinned and that there are exactly 48; prints ARTIFACTS_PINNED.
  check <run-out> <file>...   for every pinned artifact whose node's file is in the run's files, the run's
                     outcome must equal the pinned clone outcome (None = absent). A 49th artifact is caught by
                     the plan's own `66-02-judge.py delta` against this base run. Prints one line per artifact
                     and ARTIFACTS_SAME / ARTIFACTS_CHANGED last. CLASS65 parse_output via exec."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
BASE_OUT_SHA = "d860e5b52af2265e5ae687551378ff3c6b958aae3d57a57aee4afb9351cc9809"
BASE_JUDGE_SHA = "20b515a75872acb42bebc3627cf15806c69540ce6e952993508ad37d4a4fd702"
ns = {"__name__": "class65"}
exec(compile((PH65 / "65-WREG-CLASSIFY.py.txt").read_bytes().decode("utf-8"), "class65", "exec"), ns)  # noqa: S102


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pin():
    if sha(HERE / "66-02-base-out.txt") != BASE_OUT_SHA or sha(HERE / "66-02-base-judge.txt") != BASE_JUDGE_SHA:
        print("ARTIFACTS_REFUSED base output or judge digest differs from R66-E3's")
        return 1
    rows = []
    for line in (HERE / "66-02-base-judge.txt").read_bytes().decode("utf-8").replace("\r", "").split("\n"):
        if not line.startswith("DIFF "):
            continue
        body, _, run = line[5:].rpartition(" RUN ")
        node, _, base = body.rpartition(" BASE65 ")
        rows.append(f"{node}\t{base}\t{run}")
    if len(rows) != 48:
        print("ARTIFACTS_REFUSED count", len(rows))
        return 1
    data = ("\n".join(rows) + "\n").encode("utf-8")
    (HERE / "66-02-artifacts.txt").write_bytes(data)
    print("ARTIFACTS", len(rows), hashlib.sha256(data).hexdigest())
    print("ARTIFACTS_PINNED")
    return 0


def check(run_out, files):
    p = ns["parse_output"]((Path(run_out)).read_bytes().decode("utf-8", "replace"))
    got = p["nodes"]
    bad = 0
    for line in (HERE / "66-02-artifacts.txt").read_bytes().decode("utf-8").split("\n"):
        if not line:
            continue
        node, base, clone = line.split("\t")
        if ns["file_of"](node) not in files:
            continue
        have = str(got.get(node))
        ok = have == clone
        bad += not ok
        print(f"ARTIFACT {'SAME' if ok else 'CHANGED'} {node} pinned {clone} run {have}")
    print("ARTIFACTS_SAME" if not bad else f"ARTIFACTS_CHANGED {bad}")
    return 0 if not bad else 1


E4_NODE = "tests/test_demo3_debt_suite_measurement.py::test_the_manifest_untracked_files_are_pinned"
E4_ELINE = ("E       AssertionError: ['untracked manifest file gained: tests/test_v66_ruled_reds.py']: update "
            "PINNED_UNTRACKED_MANIFEST_FILES deliberately, in a ruled change; never commit a Wave 2D file to make "
            "this pass")
E4_RUNS = ("f13a", "all")


def e4(run, nodes_want):
    """R66-E4 reading of one judge output (runs f13a and all only): DELTA_OK-equivalent only if the judge's
    single DIFF line is `DIFF changed <E4_NODE> PASSED -> FAILED`, its NODES line is the pre-registered one,
    the run output's failure block of that node holds exactly E4_ELINE, and the run's artifact check printed
    ARTIFACTS_SAME. Prints E4 lines and E4_OK / E4_REFUSED last."""
    if run not in E4_RUNS:
        print("E4_REFUSED run", run, "is not f13a or all")
        return 1
    judge = (HERE / f"66-02-{run}-judge.txt").read_bytes().decode("utf-8").replace("\r", "").split("\n")
    diffs = [x for x in judge if x.startswith("DIFF ")]
    nodes = next((x for x in judge if x.startswith("NODES ")), "")
    art = [x for x in (HERE / f"66-02-{run}-artcheck.txt").read_bytes().decode("utf-8").replace("\r", "")
           .split("\n") if x.strip()]
    out = (HERE / f"66-02-{run}-out.txt").read_bytes().decode("utf-8", "replace").replace("\r", "")
    name = E4_NODE.split("::", 1)[1]
    block, cur = [], None
    for x in out.split("\n"):
        if x.startswith("_") and x.strip("_ ") and x.strip().startswith("_"):
            cur = x.strip().strip("_").strip()
            continue
        if x.startswith("====="):
            cur = None
            continue
        if cur == name and x.startswith("E "):
            block.append(x)
    checks = [
        ("single extra flip", diffs == [f"DIFF changed {E4_NODE} PASSED -> FAILED"]),
        ("NODES line", nodes == nodes_want),
        ("E line", E4_ELINE in block),
        ("artifacts", bool(art) and art[-1] == "ARTIFACTS_SAME"),
        ("FAILED line", any(x.startswith("FAILED " + E4_NODE) for x in out.split("\n"))),
    ]
    for label, ok in checks:
        print(f"E4 {run} {label} {'OK' if ok else 'BAD'}")
    ok = all(ok for _, ok in checks)
    print("E4_OK" if ok else "E4_REFUSED")
    return 0 if ok else 1


E5_NODE = "tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs"
E5_ELINE = "E           v62_closing_gate.CarryScanError: git show exited 128"
ACCEPT = {"f14a": ("E5",), "all": ("E4", "E5")}


def _block(out, node):
    """E lines of `node`'s failure block: from its `_+ name _+` header to the next such header or `=====`
    line, filed by the node's own file appearing in a location line inside it."""
    name, nfile = node.split("::", 1)[1], node.split("::", 1)[0]
    blocks, cur = [], None
    for x in out.split("\n"):
        s = x.strip()
        if s.startswith("_") and s.endswith("_") and s.strip("_ ").startswith("test") and " " not in s.strip("_ "):
            cur = [s.strip("_ "), []]
            blocks.append(cur)
            continue
        if x.startswith("====="):
            cur = None
            continue
        if cur:
            cur[1].append(x)
    hits = [b for n, b in blocks if n == name and any(y.replace("\\", "/").startswith(nfile + ":") for y in b)]
    return [y for b in hits for y in b if y.startswith("E ")]


def accept(run, nodes_want):
    """R66-E5 (f14a) and R66-E4 + R66-E5 (all): the judge's DIFF lines must be exactly the ruled ones, each
    with its exact clone E line; NODES equals the pre-registered line; the artifact check is ARTIFACTS_SAME.
    Prints ACCEPT lines and ACCEPT_OK / ACCEPT_REFUSED last."""
    if run not in ACCEPT:
        print("ACCEPT_REFUSED run", run)
        return 1
    judge = (HERE / f"66-02-{run}-judge.txt").read_bytes().decode("utf-8").replace("\r", "").split("\n")
    diffs = sorted(x for x in judge if x.startswith("DIFF "))
    want = {"E4": f"DIFF changed {E4_NODE} PASSED -> FAILED", "E5": f"DIFF flip {E5_NODE} BASE FAILED RUN FAILED"}
    nodes = next((x for x in judge if x.startswith("NODES ")), "")
    art = [x for x in (HERE / f"66-02-{run}-artcheck.txt").read_bytes().decode("utf-8").replace("\r", "")
           .split("\n") if x.strip()]
    out = (HERE / f"66-02-{run}-out.txt").read_bytes().decode("utf-8", "replace").replace("\r", "")
    checks = [("DIFF lines exactly the ruled ones", diffs == sorted(want[k] for k in ACCEPT[run])),
              ("NODES line", nodes == nodes_want),
              ("artifacts", bool(art) and art[-1] == "ARTIFACTS_SAME")]
    if "E4" in ACCEPT[run]:
        checks.append(("E4 E line", E4_ELINE in _block(out, E4_NODE)))
    if "E5" in ACCEPT[run]:
        checks.append(("E5 E line", _block(out, E5_NODE) == [E5_ELINE]))
    for label, ok in checks:
        print(f"ACCEPT {run} {label} {'OK' if ok else 'BAD'}")
    ok = all(ok for _, ok in checks)
    print("ACCEPT_OK" if ok else "ACCEPT_REFUSED")
    return 0 if ok else 1


def main(argv):
    if argv == ["pin"]:
        return pin()
    if len(argv) == 3 and argv[0] == "accept":
        return accept(argv[1], argv[2])
    if len(argv) >= 3 and argv[0] == "check":
        return check(argv[1], set(argv[2:]))
    if len(argv) == 3 and argv[0] == "e4":
        return e4(argv[1], argv[2])
    print("USAGE: pin | check <run-out> <file>... | e4 <f13a|all> <expected NODES line>")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 66-02-audit.py

sha256 `0d1d58bacc170eb88ca39ae492f6e46f50435383b5b14604bbef2e60a93d9e90`

````python
"""66-02 R66-E5 E-line audit (no run). For each of the 6 reds the clone base run reproduced (#4, #7, #8,
#13, #14, #15), compares the E lines of its failure block in 66-02-base-out.txt (sha256-pinned) with its
BASE65 E lines from 66-02-elines.json, and with the same node's E lines in the fix run(s) that judged it.
Writes 66-02-audit.txt (one AUDIT line per red, then the clone and BASE65 E lines) and prints it, then
AUDIT_DONE. A difference is a disclosure, not a failure (R66-E5)."""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE_OUT_SHA = "d860e5b52af2265e5ae687551378ff3c6b958aae3d57a57aee4afb9351cc9809"
REDS = {
    4: ("tests/test_demo1a_certification_gate_record.py::"
        "test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest", ["f4a", "f4a-neg"]),
    7: ("tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set",
        ["f7a", "f78"]),
    8: ("tests/test_demo1a_profile_boundaries.py::test_the_outside_glob_routing_exemptions_are_the_measured_set",
        ["f8a", "f78"]),
    13: ("tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor",
         ["f13a"]),
    14: ("tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs",
         ["f14a"]),
    15: ("tests/test_v62_closing_packet.py::test_the_committed_packet_passes_every_sweep", ["f14a"]),
}


HEAD_RE = re.compile(r"^_+ (test\S*) _+$")
LOC_RE = re.compile(r"^(tests[\\/]\S+?\.py):\d+: ")


def blocks(path):
    """Failure blocks keyed by (file, test name): a block starts at a `____ name ____` header (traceback
    separators `_ _ _` do not end it) and ends at the next header or `=====` line; it is filed under every
    `tests\\x.py:<line>: ` location file inside it (the test file and any helper), so a lookup by the node's
    own file finds it and same-named tests in different files stay apart."""
    raw, cur = [], None
    for line in path.read_bytes().decode("utf-8", "replace").replace("\r", "").split("\n"):
        m = HEAD_RE.match(line.strip())
        if m:
            cur = [m.group(1), []]
            raw.append(cur)
            continue
        if line.startswith("====="):
            cur = None
            continue
        if cur:
            cur[1].append(line)
    out = {}
    for name, body in raw:
        locs = {m.group(1).replace("\\", "/") for m in (LOC_RE.match(x) for x in body) if m}
        for f in locs or {"?"}:
            out.setdefault((f, name), []).extend(body)
    return out


def main():
    base = HERE / "66-02-base-out.txt"
    if hashlib.sha256(base.read_bytes()).hexdigest() != BASE_OUT_SHA:
        print("AUDIT_REFUSED base output digest differs")
        return 1
    el = json.loads((HERE / "66-02-elines.json").read_bytes().decode("utf-8"))
    bb = blocks(base)
    lines, detail = [], []
    for n, (node, runs) in REDS.items():
        key = tuple(node.split("::", 1))
        clone_e = [x for x in bb.get(key, []) if x.startswith("E ")]
        real_e = el[node]["BASE65"]["E"]
        same = clone_e == real_e
        clone_root = HERE.joinpath("66-02-clone").as_posix()
        norm = [x.replace(clone_root, "C:/temp/standars/hayes-verify") for x in clone_e]
        verdict = "MATCH" if same else ("MATCH_EXCEPT_CLONE_ROOT_PATH" if norm == real_e else "DIFFERS")
        run_notes = []
        for r in runs:
            rb = blocks(HERE / f"66-02-{r}-out.txt")
            re_ = [x for x in rb.get(key, []) if x.startswith("E ")]
            run_notes.append(f"{r}:{'no-failure-block' if not re_ else ('same-as-clone-base' if re_ == clone_e else 'other')}")
        lines.append(f"AUDIT #{n} {verdict} clone-E {len(clone_e)} base65-E {len(real_e)} runs {' '.join(run_notes)}")
        detail += [f"--- #{n} {node}", "clone base E lines:", *clone_e, "BASE65 E lines:", *real_e]
    text = "\n".join(lines + [""] + detail) + "\n"
    (HERE / "66-02-audit.txt").write_bytes(text.encode("utf-8"))
    print(text, end="")
    print("AUDIT_SHA", hashlib.sha256(text.encode("utf-8")).hexdigest())
    print("AUDIT_DONE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
````

### 66-02-sumgen.py

sha256 `74321831991257f50e663f52e4c4005c57ed2099eccb8f2ed88869259d922321`

````python
"""66-02 SUMMARY assembler: the agent-written body (66-02-summary-body.md) plus, by script, every
Task 1-3 output (fenced, CR stripped) and the full text and sha256 of every scratch script, so no
output or script is retyped. Writes the SUMMARY path given; prints SUMGEN_OK."""
import hashlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUTS = [
    "66-02-reuse-out.txt", "66-02-extract-out.txt", "66-02-gate-out.txt", "66-02-pins-out.txt",
    "66-02-readers-out.txt", "66-02-elines-out.txt", "66-02-vv-exit.txt", "66-02-vv2-exit.txt",
    "66-02-real-collect-procs.txt", "66-02-real-collect-exit.txt", "66-02-real-collect-count.txt",
    "66-02-cloneneg-out.txt", "66-02-clone-out.txt", "66-02-overlay-out.txt", "66-02-check-out.txt",
    "66-02-strip-out.txt", "66-02-clean-collect-procs.txt", "66-02-clean-collect-exit.txt",
    "66-02-clean-collect-count.txt", "66-02-clean-part-exit.txt", "66-02-overlay2-out.txt",
    "66-02-check2-out.txt", "66-02-overlay-collect-procs.txt", "66-02-overlay-collect-exit.txt",
    "66-02-overlay-collect-count.txt", "66-02-rundir-out.txt", "66-02-base-procs.txt", "66-02-base-exit.txt",
    "66-02-base-judge.txt", "66-02-fixesgen-out.txt", "66-02-p0blobs-out.txt", "66-02-standin-collect-procs.txt",
    "66-02-standin-collect-exit.txt", "66-02-standin-collect-out.txt",
]
for r in ("f4a", "f4a-neg", "f7a", "f8a", "f78", "f13a", "f14a", "all"):
    OUTPUTS += [f"66-02-{r}-procs.txt", f"66-02-{r}-apply-out.txt", f"66-02-{r}-exit.txt",
                f"66-02-{r}-restrict.txt", f"66-02-{r}-judge.txt", f"66-02-{r}-restore.txt", f"66-02-{r}-step.txt"]
OUTPUTS += ["66-02-f4a-neg-neg.txt", "66-02-ruff-out.txt", "66-02-ruff-rc.txt", "66-02-overlay-collect2-procs.txt",
            "66-02-overlay-collect2-exit.txt", "66-02-overlay-collect2-count.txt", "66-02-record-out.txt",
            "66-02-recordcheck-out.txt", "66-02-diagcheck1-out.txt", "66-02-applied-out.txt", "66-02-fill-out.txt",
            "66-02-fillcheck-out.txt", "66-02-rehearse-out.txt", "66-02-diagcheck-out.txt",
            "66-02-vv-out.txt", "66-02-vv2-out.txt", "66-02-artifacts-pin-out.txt", "66-02-artifacts.txt",
            "66-02-f13a-e4.txt", "66-02-f14a-e5.txt", "66-02-all-accept.txt", "66-02-e4neg-out.txt",
            "66-02-audit-out.txt", "66-02-audit.txt", "66-02-rc-porc-before.txt"]
for r in ("f4a", "f4a-neg", "f7a", "f8a", "f78", "f13a", "f14a", "all"):
    OUTPUTS.append(f"66-02-{r}-artcheck.txt")
OUTPUTS.remove("66-02-rc-porc-before.txt")
SCRIPTS = ["66-02-extract.py", "66-02-gate.py", "66-02-elines.py", "66-02-pins.py", "66-02-readers.py",
           "66-02-clone.py", "66-02-judge.py", "66-02-shardcount.py", "66-02-standin.py", "66-02-applied.py",
           "66-02-recordcheck.py", "66-02-diagcheck.py", "66-02-cloneapply.py", "66-02-restrict.py",
           "66-03-rulings.py", "66-02-record.py", "66-02-rundir.py", "66-02-fixesgen.py", "66-02-p0blobs.py",
           "66-02-runstep.sh", "66-02-artifacts.py", "66-02-audit.py", "66-02-sumgen.py"]


def fence(body, kind="text"):
    return [f"````{kind}", *body.rstrip("\n").split("\n"), "````"]


def main(argv):
    out = [(HERE / "66-02-summary-body.md").read_bytes().decode("utf-8").rstrip("\n"), "",
           "## Outputs (by script, CR stripped)", ""]
    for name in OUTPUTS:
        p = HERE / name
        if not p.exists():
            out += [f"### {name}", "", "(not produced)", ""]
            continue
        body = p.read_bytes().decode("utf-8", "replace").replace("\r", "")
        out += [f"### {name}", "", *fence(body), ""]
    out += ["## Scratch scripts (full text and sha256; the enforcing checks the threat rows cite)", ""]
    for name in SCRIPTS:
        data = (HERE / name).read_bytes()
        kind = "bash" if name.endswith(".sh") else "python"
        out += [f"### {name}", "", f"sha256 `{hashlib.sha256(data).hexdigest()}`", "",
                *fence(data.decode("utf-8").replace("\r", ""), kind), ""]
    data = ("\n".join(out) + "\n").encode("utf-8")
    assert b"\r" not in data
    Path(argv[0]).write_bytes(data)
    print("SUMMARY", len(data), hashlib.sha256(data).hexdigest())
    print("SUMGEN_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

