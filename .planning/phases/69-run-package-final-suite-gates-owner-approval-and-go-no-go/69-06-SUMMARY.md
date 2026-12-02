---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 06
subsystem: output-regen harness (generation 3), DOUT-01 output checkpoint
tags: [DOUT-01, DSYN-01, D69-02, R69-01, R69-03, R69-05, R69-06]
requires: [69-05, 69-14]
provides: [C69-E, 69-WOUT-EDITS.json, 69-WOUT-PACKET.md, ruled admission of Y01..Y10 for 69-07]
affects: [69-07]
key-files:
  created:
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-WOUT-EDITS.json
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-WOUT-PACKET.md
    - .planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-06-SUMMARY.md
  modified: []
decisions:
  - "Agent pick (not a ruling): the Y01 (whole-file golden) node list is the intersection nodes whose test function reads the golden (AST over START_COMMIT_69 bytes); those 2 replay nodes also sit under Y03 and both questions name the coupling"
  - "Agent pick (not a ruling): the 5 output_regen nodes of the node-source intersection are listed under no file (harness nodes, green since 69-04/69-05/69-14)"
metrics:
  completed: 2026-12-02
  tasks: 3
  files: 3
---

# Phase 69 Plan 06: DOUT-01 output table, per-file packet and ruled admission Summary

The committed harness emitted the Phase 69 edits table (Y01..Y10). The per-file packet showed every moved
file's before/after diff. All ten questions were asked by the orchestrator in its own AskUserQuestion, and
the committed record admits all ten ids with no halt. Nothing was applied in this plan; 69-07 applies.

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`
- PLAN_BASE = `00384b58e5bcbd14b0a0bb53b6deb98e985a91d3` (this PLAN at PLANS_COMMIT, sha256
  `cede01c30e188149a5d7f81b822f4e455ab4d46eb92a8fae4990898a318b32a7`, equal to the working copy)
- START_COMMIT_69 = `94b96d5f9dd040d20ccb84222dcdba66f672aeaf`; C69-G = `8d87a08394286a52272e8a5fef29c012cd9e5bd6`;
  C69-H = `6f460ef5390cb96afc7d719cac4004aa24ea8c4b` (harness sha256
  `d79e41f4fe247a77f004fdf2c5190635f6dfd4c77f8533806839bd315c3e4ffc`)
- Ancestry at start: PLANS_COMMIT, C69-G, START_COMMIT_69, C69-H and P0 each `1`. Commit window `0`. Porcelain 268.

## Commits

| Commit | Hash | Paths |
|--------|------|-------|
| C69-E (Task 1) | `2fe0b4b6bd98fe241f34bbcf54a10994afdb2963` | `A 69-WOUT-EDITS.json`, `A 69-WOUT-PACKET.md` |
| Ruling batch 1, Y01-Y04 (orchestrator) | `ba2e23f76e3b3579034903f1af14fea85b8a991e` | `A 69-WOUT-RULINGS.md` |
| Ruling batch 2, Y05-Y08 (orchestrator) | `43ef8f9c25a5523a59187b038cd235aa6073c392` | `M 69-WOUT-RULINGS.md` |
| Ruling batch 3, Y09-Y10 (orchestrator) | `e4ab4d4e1a61ab8d25f7070ab9f1fe4baea817bc` | `M 69-WOUT-RULINGS.md` |
| Summary (Task 3) | this commit | `A 69-06-SUMMARY.md` |

## Task 1: table, packet, rehearsal

- `--emit69` (background, `--work $SCRATCH/69-06-work`) exited `0` and printed
  `wrote .../69-WOUT-EDITS.json (16711 B sha256 52877447d0ee4584); questions ['Y01', ..., 'Y10']`. After it,
  porcelain differed from the before-file only by `?? .../69-WOUT-EDITS.json`.
- Table: 16711 B, sha256 `52877447d0ee45845f0164f6c5a2ef8659610dc4c9a56f30c4019f4be0c2a614`. Its 10 paths equal
  69-PREREG.md § Moved files, and its Y-id-to-path mapping equals the 69-14 authoritative after table.
- Packet: 55453 B, sha256 `231980af342c94bb931ef16e89afef86c122f1928a8d8476e1eeec6fe7413407`, UTF-8, LF, no CR.
  It was written by `$SCRATCH/69-06-packet.py`. The diffs are START_COMMIT_69 bytes against the harness's
  `question_bytes_69` afters. For Y01, the after is the bytes of a harness `--out` run (exit 0), sha256-checked
  against the table's `new_sha256`. Nothing was typed. There are 10 `**Question as asked (verbatim):**` lines
  and 10 `- After:` lines.
- **Authoritative-after check.** For every id, three values are equal: `_afters_69` over the committed table,
  the after-bytes, and the 69-14 authoritative after table (R69-05/R69-06, which replaces 69-PREREG.md's
  afters). The script printed `AUTH_EQUAL True` ten times. `packet_after_69` over the packet returns exactly
  those afters. An independent awk/`cmp` of the on-disk `- After:` lines printed `AFTERS_EQUAL_AUTH`. Every
  question line passes `_question_shows_69`.
- Rehearsal (`$SCRATCH/69-06-rehearse.txt`, sha256 `921d93c8948fa5053e94c09c1b8db09778de0350f6e0f881e66ea68d02a40aa0`;
  in memory, nothing written to the repository; question lines byte-copied from the packet):

```text
PASS ALL_ACCEPT admitted 10/10 halts_start [] halts_tree [] ruled_equal_packet True
PASS ALL_ACCEPT_CRLF admitted 10 halts []
PASS KEEP_OLD Y05 admitted_has_it False halts_unchanged_tree [] halts_changed_tree ['Keep old: Y05 tests/test_run_service_crash_matrix.py is not its START_COMMIT_69 bytes in the tree']
PASS STOP Y02 admitted_has_it False halts ['Stop']
PASS MALFORMED_HEADING halts ["malformed section heading '## Y05 - tests/test_run_service_crash_matrix.py'"] admitted_refused "malformed section heading '## Y05 - tests/test_run_service_crash_matrix.py' (CR64-01)"
PASS TAMPERED_QUESTION refusal "Y03: the ruled question does not show the packet's after-bytes"
REHEARSAL_OK
```

### Node-list source

The packet header states the source: 69-PREREG.md § Expected greens at 69-07 (64 nodes) intersected with the
R69-04 measured red set. The R69-04 set has 47 nodes; its sorted list sha256 was re-verified as
`ab0a36a3fbefef6ba3fd947899b26832adf8d143bb3e8f6a38018c40745b5e04`. The intersection has 43 nodes.

- None of the 21 crash-matrix nodes that R69-04 measured as passing is listed as turned green.
- The 5 `tests/test_ems_v2_output_regen.py` nodes in the intersection are listed under no file. This is an agent
  pick (not a ruling): they are harness nodes, green since 69-04/69-05/69-14.
- The other 38 nodes are listed under the moved file whose module holds them.
- Y01 coupling, agent pick (not a ruling): Y01 is the whole-file golden and has no test module. It lists the 2
  intersection nodes whose test function reads the golden, found by AST over the START_COMMIT_69 bytes:
  `tests/test_run_service_replay.py::test_a_sealed_run_replays_byte_for_byte` and
  `::test_the_terminal_golden_is_independently_consistent`. These two also appear under Y03, and the Y01 and Y03
  questions each name the coupling.
- Per-file counts: Y01 2, Y02 4, Y03 2, Y04 1, Y05 24, Y06 1, Y07 2, Y08 1, Y09 1, Y10 2.
- The attribution comes from code inspection. Whether each node turns green is measured only at 69-07.

## Task 2: the DOUT-01 checkpoint (orchestrator-run)

The executor neither asked nor answered any question, and wrote no part of the record. The orchestrator asked
the ten packet questions in its own AskUserQuestion, in three batches. It recorded them in `69-WOUT-RULINGS.md`
(final 13353 B, sha256 `ca4dfd3658942e5ff7e185f9762e2824ae4cb79faf5c2e2a2fce322317486989`) and committed that
path alone per batch (hashes above).

The selections below are quoted from the committed record by `grep '^\*\*Option selected'` at HEAD. They are not
restated by the agent. The record holds exactly these ten lines, one per section, Y01..Y10 in order:

```text
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
**Option selected (verbatim):** "Accept (Recommended)"
```

## Task 3: the committed record parsed by the harness

`$SCRATCH/69-06-admitted.py` read the record and the table at HEAD (`committed_69`), then applied
`admitted_ids_69`, `halt_reasons_69` over the working tree, `_kept_old_69` and `committed_ruled_69`. Output
(`$SCRATCH/69-06-admitted.txt`, sha256 `297a3fcc8acf949b03ec364d641af763878bd1d79a3a46e93929cea01d676164`):

```text
ADMITTED Y01 Y02 Y03 Y04 Y05 Y06 Y07 Y08 Y09 Y10
HALTS 0
KEEP_OLD 0
RULED_EQUAL_AUTH True
ALL_ADMITTED True
```

The admitted ids are every Y-id of the packet. There is no halt, no Keep old and no Stop. The ruled after-bytes
that the record binds (through the packet sha cited in its preamble and each question line) equal the
authoritative afters.

## Delta checks

- Commit window (`git log --format=%s "$PLANS_COMMIT..HEAD" | grep -vcE ...`): `0`. The three
  `docs(69): ruling` subjects match the pattern.
- `PORC_SAME` (268), `REFS_SAME`, `SCRIPTS_SAME` against the 69-06 before-files.
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`.
- Paths outside `.planning/` changed since PLANS_COMMIT are exactly the C69-L files
  (`schemas/run_service_terminal_record.schema.json`, `src/hayes_verify/run_service_terminal.py`) and the
  C69-F/G/H test-side files (`tests/suite_shards.json`, `tests/test_ems_v2_output_regen.py`).
- No `--apply69` was run, and no output file was written. Every scratch script prints `0` for `../ems`.

## Deviations from Plan

None in substance. The packet adds a `**Header (AskUserQuestion):**` line and a `- Coupling:` line to each
section, following the 67 form. The question line uses the `**Question as asked (verbatim):** "..."` form that
the plan's verify and the harness's `QUESTION_LINE_67` read.

## Next

69-07 may apply exactly the admitted ids Y01..Y10 with `--apply69`.

## Self-Check: PASSED

- 69-WOUT-EDITS.json, 69-WOUT-PACKET.md and 69-WOUT-RULINGS.md are present at HEAD.
- C69-E `2fe0b4b6bd` and the ruling commits `ba2e23f76e`, `43ef8f9c25` and `e4ab4d4e1a` each print `1` in
  `git rev-list HEAD`.
