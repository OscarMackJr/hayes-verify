---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
plan: 09
subsystem: regen harness (DOUT-01) / generation 2 producer half
tags: [regen, DOUT-01, R67-06, D64-02, R66-D13, X67-02, X67-03, X67-07, X67-08, X67-09, X67-10]
requires: ["C67-G1 e677df2293 (67-08)", "67-PREREG.md § Derived literals", "67-PREREG-2.md § Site values"]
provides: ["DERIVED_67: 50 derived-literal sites in OUTPUTS_67, each with a `_p67_*` producer", "GEN2_CANDIDATES: identity, single_use, store_sealed, terminal (X15..X18)", "fresh[\"derived\"] in every regeneration, compared by test_two_regenerations_are_byte_identical", "1 new harness node"]
affects: [67-10, 67-11]
tech-stack:
  added: []
  patterns: ["one producer per distinct old value, returning one value per asserting scenario under that site's key", "derived sites keyed by value at START_COMMIT_67 plus 1-based position among equal lines, with an equal-line count check", "no-site-read scope as a module constant (SITE_CONSTANTS), disarmed in memory"]
key-files:
  created: []
  modified:
    - tests/test_ems_v2_output_regen.py
    - tests/suite_shards.json
decisions:
  - "No ruling was made here. The plan applied R67-06 (developer ruling) and D64-02."
requirements-completed: []
metrics:
  tasks: 2
  files: 2
  completed: 2026-11-29
---

# Phase 67 Plan 09: regen harness generation 2, producer half -- Summary

Every derived literal of 67-PREREG.md § Derived literals that the re-pin moves now has a site in
`OUTPUTS_67` and a producer that drives the asserting scenario. There are 50 sites: 9 run ids, 4
clean-manifest shas, 1 terminal unit record and 36 crash-matrix terminal digests. They are served by
20 producers (`_p67_*`). No new value is typed by hand. The table holds only the old values at
START_COMMIT_67, and the resolver checks each one against the bytes at that commit.

The four modules that hold only derived sites (identity, single_use, store_sealed and terminal) are
now candidate paths X15..X18. Their expected bytes before the Phase 67 step are their
START_COMMIT_67 bytes. All 25 harness nodes pass. Two regenerations are byte-identical, the derived
values included. No test module other than the harness was edited. One commit, C67-G2
`5eeb4bdc97671ebb4dfa792db8793cef50841512`, holds the harness and the re-recorded shard counts.

**One finding needs a decision before 67-10/67-11.** `tests/test_run_service_store_sealed.py:67`
`CLEAN_MANIFEST_LENGTH: Final[int] = 1513` moves: the clean manifest is now 1516 bytes. That line is
not in 67-PREREG.md § Derived literals, whose list holds only hex values and run ids. So it has no
site here, and `test_an_opened_run_binds_the_corpus_digest_in_its_manifest` will stay red after
67-11. See "Findings" below.

## Values and rulings

- Rule: `.planning/v6.6-DISPATCH-RULE.md`. CHECK66 after C67-G2: `PLANS 34`, `PROBLEMS 0`.
- PLAN sha256 `cecef2a8f335b7ae5920de3f1aed9827aca9769b19dafc7ab75003d9c355cde6` (measured, matched).
- P0 `bed63b0bfd852f8ff650ecaa330dcc268aa5b18d`. PLANS_COMMIT `89b2ffca2d11ae7fc6c98de17ebf10d5991eeb76`
  (`git rev-list HEAD | grep -cx` = 1). C67-G1 `e677df2293c94e3994b658967c1d1f5d183dade8`.
- START_COMMIT_67 `47de79251a061e1d98b2b797a1247b1843721f37` (the harness's line 89 binds it).
- PLAN_BASE = HEAD at dispatch = `d7e5a4009e069d571076285ad54b365b662b67be` (measured).
- Checkpoint 1 (assumed per R67-02, confirmed): `**Selected (verbatim):** "New profile file (Recommended)"`, `grep -cx` = 1.
- R67-06 (developer ruling), verbatim selection: "Generation 2 in same file (Recommended)", with its
  rule "No value is typed by hand".
- None of the 8 crash-matrix, identity, ledger, replay, resume, single_use, store_sealed or terminal
  test modules changed between P0 and START_COMMIT_67. So the 67-PREREG.md PLAN_BASE line numbers
  are START_COMMIT_67 line numbers.

## Commits

| Commit | Name-status |
|---|---|
| `5eeb4bdc97` C67-G2 `test(67-09): regen harness generation 2 producers for the derived-literal families (R67-06, D64-02)` | `M tests/suite_shards.json`, `M tests/test_ems_v2_output_regen.py` (2 paths, no deletions) |
| this SUMMARY | `.planning/phases/67-full-2-0-3-re-pin-request-profile-ruled-outputs/67-09-SUMMARY.md`, alone |

The harness at C67-G2 has sha256 `2b7e71dbed205342612db88f698493f6046e8c887927ad468be1d0f86308d91d`,
3047 lines, LF, no CR and no line over 100 columns. `tests/suite_shards.json` has sha256
`33457b78cd23b771e8f562d581a3af9a5e7aa2b1cb2f25746ea388ad7713ae73`.

## What was built

- **`Derived67` and `DERIVED_67`.** Each site gives a path, the owning constant (or test), and the
  prefix, literal and suffix of its START_COMMIT_67 line. It also gives the site's 1-based position
  among equal lines, its producer and its scenario key. The family is derived from the producer
  name.
- **`OUTPUTS_67`.** It holds the 49 generation-1 `Site67(qid, origin)` sites, followed by 50
  `Site67(qid, None, derived)` sites.
- **`resolve_derived`.** It raises SiteMismatch unless the lines equal to each old line are exactly
  as many as the sites holding it, at positions 1..n.
- **`derived_sites_67()` and `sites_67()`.** `derived_sites_67()` resolves the sites at
  START_COMMIT_67. `sites_67()` now returns the generation-1 and derived sites together, by id and
  then line.
- **`regenerate`.** It runs every producer and returns `fresh["derived"]`, one dict per derived site
  with its `new` line. `regeneration_problems` compares the derived values, and `write_out`
  records them in `regen.json`.
- **`phase_67_table`.** It emits each derived edit in its path's question, in line order together
  with the generation-1 edits.
- **Producers.**
  - `_p67_run_id_1`: the clean run's envelope `run_id`. It must equal `run_id_for(VALID_REQUEST)`,
    which is what the identity tests compute.
  - `_p67_run_id_2`: identity's own `_changed(("run_authorization_id",), "RSA-PHASE44-TEST-02")`
    request, driven through `run` with an authorization of that id. It must equal `run_id_for` of
    that request.
  - `_p67_manifest_sha_1`: the clean run's `manifest.json`. It must be byte-equal to
    `chain.record_bytes(store_sealed_tests._manifest())`.
  - `_p67_sealed_record_1`: `terminal_tests._sealed()` as canonical bytes.
  - `_p67_crash_digest_1..16`: one per distinct old crash-matrix digest. Each runs every scenario
    whose line holds that value, and returns each scenario's own envelope `terminal_record_sha256`
    under its key. The scenarios are built with the crash module's own `_seal_case`,
    `_run_sealing`, `_seal_arguments`, `_seal_key`, `crashing_seam` and `_crashed_case`, plus
    entry's `_run`. These are the generation-1 `_seal_once` and `_extra_next` patterns.
  - The scenario keys:
    - `<table>:<path>` is the sealing invocation.
    - `<table>_next:<row>` is that row's next invocation.
    - `<table>_next:<path>` is the next invocation of the path's `terminal.json` before row.
    - `crosstalk` is the HR44-01 input.
- **`GEN2_CANDIDATES`.** These are the derived paths that hold no generation-1 site, the four
  modules above. `candidate_paths` includes them, and `_path_bytes` returns their START_COMMIT_67
  bytes. `PATHS_67` grows from 14 to 18 paths (X15 identity, X16 single_use, X17 store_sealed, X18
  terminal).
- **`SITE_CONSTANTS`.** This is the no-site-read scope: every OUTPUTS and every DERIVED_67 owning
  constant, which adds 11 names. `site_constant_reads` reads it.
- **New node `test_the_no_site_read_check_covers_the_phase_67_producers`.**
  - Every `PRODUCERS_67` entry is a module-level `_p67_*` def, and the producer set equals the
    sites' producer set.
  - No `_p67_*` or `_g2_*` source reads a scoped name.
  - For each of the 11 added names, a planted producer reading it is reported.
  - An in-memory leg shows that the generation-1 scope reports none of them.
- **Asserts added to existing nodes (no new node):**
  - `test_two_regenerations_are_byte_identical`: the derived values are equal across the two
    regenerations. There are 50 of them, at 50 distinct lines, covering every p67 producer.
  - `test_the_site_table_excludes_the_same_literal_sites`: the only excluded-module derived site is
    terminal.py's SEALED_RECORD_SHA256, and no derived site is a generation-1 line.
  - `test_duplicate_site_lines_are_edited_by_position`: the four equal `fd5ab538...` lines resolve
    by position, and editing the third changes that line only. A planted position, or an extra
    equal line, is a SiteMismatch. These legs run in memory.
  - `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration`: derived sites are handled
    in the no-question loop. GEN2_CANDIDATES are X15..X18, their `pre` bytes are their
    START_COMMIT_67 bytes, and every moved derived line is an edit of the emitted table.

## Site and producer coverage against 67-PREREG.md § Derived literals

`67-09-sites.py` (sha256 `655aa0262d3c3d4dd58a8c5176a6f7c9a94631e627bdb841f32734bb22d80754`) reads
the section's 76 lines. It requires 50 of them: every DERIVED_RUN_ID, DERIVED_MANIFEST_SHA,
DERIVED_SEALED_RECORD and OTHER_TERMINAL_DIGEST line, plus the NON_DIGEST_ID line annotated "also
DERIVED_RUN_ID" (see deviation 1). It skips 26: HARNESS_SITE 12, NON_DIGEST_ID 3 (the zero hashes),
PACKAGE_SHA_UNCHANGED 10 and SYNTHETIC_ID_NO_EDIT 1. The two W02 whole-output lines are not `tests/`
lines and are covered by X02.

With `--check` the script imports the harness in memory, reads `OUTPUTS_67` (99 sites, 50 of them
derived) and resolves them at START_COMMIT_67. It reports MISSING 0, EXTRA 0 and DIFFER 0 on (path,
line, value, position, family). The families are `crash_digest` 36, `manifest_sha` 4, `run_id` 9
and `sealed_record` 1. There are 20 producers, none unregistered. Last line: **`SITES_COVERED`**.

The values come from the harness script's `regen.json` (`67-09-out`). Old values are shown by their
first 16 characters.

| X id | site | family | producer | key | old | new |
|---|---|---|---|---|---|---|
| X07 | `crash_matrix.py:52` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X07 | `crash_matrix.py:1935` | crash_digest | `p67_crash_digest_1` | `seal:input` | `30a51e6d8aed18ab` | `da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a` |
| X07 | `crash_matrix.py:1943` | crash_digest | `p67_crash_digest_2` | `seal:resume_auth` | `a0a8c3eb5e712e5c` | `66960f4fe219f54194831cf60eba220ed1bb37f219c9f6063e949cb2397d2c3f` |
| X07 | `crash_matrix.py:1951` | crash_digest | `p67_crash_digest_3` | `seal:spent` | `f25407756bbe87b8` | `51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8` |
| X07 | `crash_matrix.py:1959` | crash_digest | `p67_crash_digest_4` | `seal:race` | `df220a9b2612c93f` | `9d43d7104b8a1fbff5735bd935f6d2ac0e7e4537cec58745f1607ef24c1dbc31` |
| X07 | `crash_matrix.py:1975` | crash_digest | `p67_crash_digest_5` | `seal_next:input` | `58e289fa9478f84a` | `a5b1ccd369a72363e4fd355fd512300b884da406e28a4761c3044b3723d75fab` |
| X07 | `crash_matrix.py:1976` | crash_digest | `p67_crash_digest_6` | `seal_next:resume_auth` | `3648a05a30c75e34` | `7dd6ca3f6866027c4c97b5b2925db8f5791e5e9969a8a5c7eac096aeb24b7afe` |
| X07 | `crash_matrix.py:1977` | crash_digest | `p67_crash_digest_7` | `seal_next:spent` | `127afc8e989436a3` | `88d882b45791e3668d0ec983e5eaa9dc4b37d663a34fb5fb7f4f7d037041e324` |
| X07 | `crash_matrix.py:1978` | crash_digest | `p67_crash_digest_3` | `seal_next:race` | `f25407756bbe87b8` | `51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8` |
| X07 | `crash_matrix.py:2758` | crash_digest | `p67_crash_digest_8` | `fresh:assembly_changed` | `564eac20e4eb66ce` | `fb809aca26dfb02a96499b5524912c9becc5db7c83bd0ee317c43f22dd34c595` |
| X07 | `crash_matrix.py:2766` | crash_digest | `p67_crash_digest_9` | `fresh:assembly_refused` | `7d19b6e82a2a9219` | `4521ba7eb1b15c5bacd740afa60be89bb5c8f8acc27bcf4c54bcc236b1d6b82c` |
| X07 | `crash_matrix.py:2774` | crash_digest | `p67_crash_digest_8` | `fresh:bound_changed` | `564eac20e4eb66ce` | `fb809aca26dfb02a96499b5524912c9becc5db7c83bd0ee317c43f22dd34c595` |
| X07 | `crash_matrix.py:2782` | crash_digest | `p67_crash_digest_10` | `fresh:package_refused` | `415c3394bc5e4bb5` | `7e34ed5a35f18c7167a5ed81992559cfee3304154840edace410f08d910208bf` |
| X07 | `crash_matrix.py:2790` | crash_digest | `p67_crash_digest_11` | `fresh:raised` | `cd9b44b868696c6b` | `57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499` |
| X07 | `crash_matrix.py:2797` | crash_digest | `p67_crash_digest_12` | `fresh_next:assembly_changed` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:2798` | crash_digest | `p67_crash_digest_13` | `fresh_next:assembly_refused` | `1f660d6a705c0b3e` | `4f2509a4a98d5141426c925bc4dda6197741be1def3e5c334e682b2242493662` |
| X07 | `crash_matrix.py:2799` | crash_digest | `p67_crash_digest_12` | `fresh_next:bound_changed` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:2800` | crash_digest | `p67_crash_digest_12` | `fresh_next:package_refused` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:2801` | crash_digest | `p67_crash_digest_12` | `fresh_next:raised` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:3436` | crash_digest | `p67_crash_digest_3` | `crosstalk` | `f25407756bbe87b8` | `51d3a3c2cf70b075ede475f54b06e45a4c8d2f4d6422ae9038a3c18e13a796e8` |
| X07 | `crash_matrix.py:3895` | crash_digest | `p67_crash_digest_12` | `extra:verify_failed` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:3911` | crash_digest | `p67_crash_digest_1` | `extra:finish_blocked` | `30a51e6d8aed18ab` | `da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a` |
| X07 | `crash_matrix.py:3919` | crash_digest | `p67_crash_digest_11` | `extra:finish_failed` | `cd9b44b868696c6b` | `57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499` |
| X07 | `crash_matrix.py:3977` | crash_digest | `p67_crash_digest_12` | `extra_next:84` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:3983` | crash_digest | `p67_crash_digest_12` | `extra_next:85` | `8c190d5676455b3c` | `67d4a137a0ffc988e2ba5f9a86f1fbebf8bd32a7acf2167965feb79e751dfac0` |
| X07 | `crash_matrix.py:4004` | crash_digest | `p67_crash_digest_14` | `extra_next:88` | `fd5ab53881487f30` | `fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53` |
| X07 | `crash_matrix.py:4010` | crash_digest | `p67_crash_digest_14` | `extra_next:89` | `fd5ab53881487f30` | `fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53` |
| X07 | `crash_matrix.py:4016` | crash_digest | `p67_crash_digest_14` | `extra_next:90` | `fd5ab53881487f30` | `fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53` |
| X07 | `crash_matrix.py:4022` | crash_digest | `p67_crash_digest_14` | `extra_next:91` | `fd5ab53881487f30` | `fdb2e830bc3c314cc4006d066624a3bdab9d3be309e0794000897f33ec2ede53` |
| X07 | `crash_matrix.py:4028` | crash_digest | `p67_crash_digest_15` | `extra_next:92` | `bd423dc1aa760acd` | `93d8fc4733e41bfa5e47efeb07232242b3bd413a760f0ed8ded935a03f57474a` |
| X07 | `crash_matrix.py:4034` | crash_digest | `p67_crash_digest_15` | `extra_next:93` | `bd423dc1aa760acd` | `93d8fc4733e41bfa5e47efeb07232242b3bd413a760f0ed8ded935a03f57474a` |
| X07 | `crash_matrix.py:4040` | crash_digest | `p67_crash_digest_16` | `extra_next:94` | `383bf22fed659d90` | `7739e668a38802ffebf0138554fa019fc00caaf6ed35b38c787ca4ced1b9a8a1` |
| X07 | `crash_matrix.py:4046` | crash_digest | `p67_crash_digest_16` | `extra_next:95` | `383bf22fed659d90` | `7739e668a38802ffebf0138554fa019fc00caaf6ed35b38c787ca4ced1b9a8a1` |
| X07 | `crash_matrix.py:4082` | crash_digest | `p67_crash_digest_1` | `extra_next:101` | `30a51e6d8aed18ab` | `da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a` |
| X07 | `crash_matrix.py:4088` | crash_digest | `p67_crash_digest_1` | `extra_next:102` | `30a51e6d8aed18ab` | `da4ca27d0524bb38530e3ff0d890516773611a4a184893a87faa17f4f2b34f9a` |
| X07 | `crash_matrix.py:4094` | crash_digest | `p67_crash_digest_11` | `extra_next:103` | `cd9b44b868696c6b` | `57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499` |
| X07 | `crash_matrix.py:4100` | crash_digest | `p67_crash_digest_11` | `extra_next:104` | `cd9b44b868696c6b` | `57d96b227ecbea203b95b33e8ed2d8fcf0fdcce9337fb353ed4f8850a28a5499` |
| X15 | `identity.py:44` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X15 | `identity.py:45` | manifest_sha | `p67_manifest_sha_1` | `manifest_sha256` | `33d553febbae39c1` | `fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f` |
| X15 | `identity.py:91` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X15 | `identity.py:214` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X15 | `identity.py:217` | run_id | `p67_run_id_2` | `run_id` | `SVC-c4605e79ae3e` | `SVC-db07cf24b37c1be7276ea7ab70cdc3e0e2dc4a9cbabaf7dcd4d6f8a1b3da0280` |
| X13 | `ledger.py:63` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X13 | `ledger.py:65` | manifest_sha | `p67_manifest_sha_1` | `manifest_sha256` | `33d553febbae39c1` | `fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f` |
| X04 | `replay.py:63` | manifest_sha | `p67_manifest_sha_1` | `manifest_sha256` | `33d553febbae39c1` | `fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f` |
| X04 | `replay.py:65` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X05 | `resume.py:79` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X16 | `single_use.py:53` | run_id | `p67_run_id_1` | `run_id` | `SVC-fce1b7ea877b` | `SVC-5777b22fdd2902b1fad69181390d78cd6ff6973ed954b47358bc7fd7fdde1ab3` |
| X17 | `store_sealed.py:65` | manifest_sha | `p67_manifest_sha_1` | `manifest_sha256` | `33d553febbae39c1` | `fdbff461670f4410b603eeb705aa66cd326b9f4f8e0b3311bbc88bdcd765a48f` |
| X18 | `terminal.py:84` | sealed_record | `p67_sealed_record_1` | `terminal_sha256` | `991ca255a333bee4` | `2a8d4371f7f4f4b4a935803eddacb0b2c30396aaf992d826b9b609f7ca4308a0` |

Every derived site moves (50 of 50). The 20 distinct new values match the 20 producers. Within each
producer, every scenario returned the same value, so the old equalities hold under the re-pin. No
site depends on that, because each site takes its own scenario's value.

## RED and GREEN

- **RED by disarm** (`67-09-disarm.py`, sha256
  `c7a4b06ab72c597682c961844b06f4d14aa5f4ec7888f6e4a17a891dac092dce`, in memory). The script execs
  the harness source twice, as read and with the one `SITE_CONSTANTS` line replaced by its
  generation-1 form. It then runs the new node's body on each.
  - `control: PASSED`.
  - `disarmed: AssertionError 'BASELINE_RUN_ID'`: the planted read went unreported.
  - Last line `DISARM_OK`; ImportError/NameError/collection count 0.
  - Run after Task 1 (`67-09-disarm-task1.txt`) and again on the committed bytes (`67-09-disarm.txt`).
- **First harness run** (`67-09-regen1.txt`): `PYTEST_EXIT=1`, `1 failed, 24 passed`. The failure was
  `test_the_regeneration_does_not_depend_on_the_helper_modules_edits`: `AssertionError: e63`, child
  exit 1, `ProducerError: extra:finish_blocked: the scenario yielded no digest: None`. See deviation
  4.
- **GREEN** (`67-09-regen.txt`, final bytes): `PYTEST_EXIT=0`, `25 passed in 74.58s`, FAILED count 0.
  Mains power was on and 0 venv python processes were running before the run.
  - This includes `test_two_regenerations_are_byte_identical`, which covers the derived values.
  - It also includes the new node and the three 67-PREREG-2.md HARNESS nodes:
    `test_every_admitted_output_equals_a_fresh_regeneration`,
    `test_the_admission_chain_is_load_bearing` and
    `test_the_regeneration_does_not_depend_on_the_helper_modules_edits`.

## Two regenerations, and the generation-1 values against 67-PREREG-2.md

- In the harness run, `test_two_regenerations_are_byte_identical` PASSED. Files, sites, wholes and
  derived values were all equal.
- The harness as a script, `--work SCRATCH/67-09-work --out SCRATCH/67-09-out`, gave `EXIT=0`,
  `sites 49; whole [...]`. `main` refuses with exit 1 when its two regenerations differ.
- `67-09-prereg2.py` (sha256 `48e01b43ef22392f7b69338e20f96f963e1fbc06528135da0ecdfa62048300b2`)
  checked the regenerated values against the records:
  - 20 of 20 CHANGED sites equal 67-PREREG-2.md § Site values `new=`.
  - 29 of 29 other sites end with their 67-PREREG.md § Harness sites UNCHANGED `moved=` tail.
  - W01 and W02 equal the recorded `new_sha256` and `new_length`.
  - Last line **`PREREG2_VALUES_SAME`**. See deviation 6 for the script's first, wrong comparison.

## Candidate run and judgement (`67-09-cand.txt`, `67-09-judge.py` sha256 `5cd8b9b06c838f721b35b5ed1053cf303a3ed1193165654fc1d46c86f116609c`)

- **Run.** One background run of 436 s, under the 900 s limit (X67-03, X67-08). Mains power was on
  and 0 venv python processes were running. `PYTEST_EXIT=1`, `669 failed, 375 passed`. It covered
  19 files: 67-08's 15 plus identity, single_use, store_sealed and terminal.
- **Judgement.** `JUDGE_OK`, 1044 nodes. The judge is `67-08-judge.py` with its docstring line
  changed.

  | Class | Count |
  |---|---|
  | 67-PREREG-2.md DERIVED, red | 668 |
  | X67-07 node (DERIVED by import), red | 1 |
  | Unregistered red | 0 |
  | 67-PREREG-2.md DERIVED in these files, PASSED | 1 |

- **The one PASSED DERIVED node** is
  `tests/test_run_service_store_sealed.py::test_the_manifest_binds_the_injected_fixture_corpus_digest`.
  - It asserts manifest-schema validity and no digest literal.
  - 67-PREREG-2.md measured it red with the schemas unmoved. It passes since 67-06's schema edit.
  - 67-09 did not edit that file, and no test module imports the harness.
- **Coverage of the reds.** Every red node outside the X67-07 node is a 67-PREREG-2.md DERIVED node,
  and every derived literal behind those nodes has a site (above).
  - The one first-failing assertion that compares integers, not digests, is the store_sealed length
    (Findings).
  - Of the 416 `E assert...` lines in the run, it is the only `assert <int> == <int>`.
- **Manifest readers.** `test_suite_shard_partition.py` passed 11 of 11 in the candidate run. After
  the shard re-record, the five other readers of `tests/suite_shards.json` ran in one background
  run (`67-09-readers.txt`): `test_demo3_debt_pins.py`, `test_demo3_debt_suite_measurement.py`,
  `test_suite_shard_completeness.py`, `test_suite_shard_six_measurement.py` and
  `test_suite_shard_six_tools.py`. Result: `127 passed in 100.61s`, `PYTEST_EXIT=0`.
- **X67-07.** `test_run_service_retained_gaps.py::test_the_null_binding_set_refusal_is_load_bearing`
  is still red, as expected before 67-11. Its run id comes from `_assert_interrupted`, imported from
  `test_run_service_resume.py` (`retained_gaps.py:55-58`, `:679`), which asserts resume's `RUN_ID`.
  `resume.py:79` is a site (`p67_run_id_1`), so the producer list covers its run id.
- **X67-10.** All 25 applicability_pin DERIVED nodes are still red, including the 11 named nodes.
  `test_the_exact_type_check_is_load_bearing[*]` (10) and
  `test_the_verify_applicability_binding_check_is_load_bearing` call `_assert_interrupted` from
  resume (`applicability_pin.py:1294`, `:1317`, `:441-449`). So the same `resume.py:79` site covers
  them. Whether they heal is measurable only once 67-11 applies.
- **X67-09.** No demo0 file was in scope.

## Findings

1. **`CLEAN_MANIFEST_LENGTH` moves, and 67-PREREG.md does not list it.**
   - Measured by `67-09-lengths.py` (sha256
     `978a1c0c8c7b6c6a32bf5c44ef1e5b4b0038eba4983a90c3300cb6473f718307`): store_sealed's
     `_manifest()` canonical bytes are 1516 long. START_COMMIT_67 holds
     `CLEAN_MANIFEST_LENGTH: Final[int] = 1513`.
   - The candidate run shows the same failure: `test_an_opened_run_binds_the_corpus_digest_in_its_manifest`
     fails `assert 1516 == 1513`, at `len(data) == CLEAN_MANIFEST_LENGTH` (`store_sealed.py:220`),
     before its digest assert.
   - RESEARCH § 5.4 recorded "`CLEAN_MANIFEST_LENGTH` 1513 stays". The 67-05 rehearsal moved only
     constants, so it never saw 67-06's real manifest change.
   - The plan says the site list is 67-PREREG.md § Derived literals, so no site was added. Under
     R67-06, that node will stay red after 67-11 unless a ruling adds the site or allows the edit.
   - Agent proposal (not a ruling): add one site, `STORE_SEALED` `CLEAN_MANIFEST_LENGTH`.
     `_p67_manifest_sha_1` would return `manifest_length` from the same bytes, and the node would be
     re-recorded. This is a harness-only change, before 67-10 emits.
   - The other length beside a derived digest, `terminal.py:86` `SEALED_RECORD_LENGTH`, is
     unchanged: measured 9862, START_COMMIT_67 holds 9862.

## Collect and shard counts (R66-D13)

- One background whole-tree `--collect-only -q` (`67-09-collect.txt`): `PYTEST_EXIT=0`, 304 file
  lines, 9459 nodes, `test_ems_v2_output_regen.py: 25`.
- `67-09-shards.py` is `67-08-shards.py` with only its docstring line changed (sha256
  `646def45d058ee8820708620a21884e598bf621bfa17f906173afe6b1a1d2c3a`).
  - It wrote shard-3 1634 -> 1635 and `unsharded_collected` 9458 -> 9459.
  - The other shards are unchanged: 57 / 1534 / 1498 / 1305 / 3430.
  - The delta is +1, the new node. A re-run gave delta 0 (`SHARDCOUNT_OK`).

## Lint (`67-09-lint.txt`)

`./.venv/Scripts/python.exe -m ruff check tests/test_ems_v2_output_regen.py` (no `--fix`) gave
`All checks passed!` (`RUFF_EXIT=0`). Then `tests/test_lint_line_length_regression.py` gave
`8 passed`, `PYTEST_EXIT=0`.

## Delta checks (after C67-G2)

- PORC_SAME: 268 lines, `cmp` equal to `67-09-porc-before.txt`. This was measured before this
  SUMMARY was written and again after its commit.
- REFS_SAME: origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`, `cmp` equal.
- CHECK66: `PLANS 34`, `PROBLEMS 0`.
- `git diff --name-only HEAD -- src tests schemas docs` prints only the X67-02 path
  `tests/demo3_run_request_draft.py`, whose porcelain line is unchanged.
- 0 venv python processes remain.
- Every SCRATCH script has `grep -c '\.\./ems'` = 0: `67-09-gen-table.py` (sha256
  `74925294...6e1c12`), `67-09-probe.py` (`b821525e...cfb3ce`), `67-09-sites.py`, `67-09-disarm.py`,
  `67-09-prereg2.py`, `67-09-shards.py`, `67-09-judge.py` and `67-09-lengths.py`.
- Hand-revert backups: `$SCRATCH/67-09-test_ems_v2_output_regen.py.before.bytes` and
  `$SCRATCH/67-09-suite_shards.json.before.bytes`, each `cmp`-equal to `git show HEAD:<path>` at the
  start. They were not used.

## Deviations from Plan

1. **The crash matrix's `BASELINE_RUN_ID` (`crash_matrix.py:52`) has a site.** 67-PREREG.md classes
   it `NON_DIGEST_ID (baseline run id, also DERIVED_RUN_ID RESEARCH 5.4 row 1)`. The plan says
   "non-digest-id lines get none", but its must_haves name "the baseline run-id lines", and RESEARCH
   § 5.4 row 1 lists `:52`. 67-PREREG.md also records that re-pointing this id turns most crash-matrix
   nodes green. The three zero-hash NON_DIGEST_ID lines get no site. This is a reading of the plan,
   not a ruling. Without it the crash matrix could not heal at 67-11 without a hand edit.
2. **"One producer per distinct value" is read per distinct old value.** That gives 20 producers.
   Each runs every asserting scenario whose line holds its value and returns each scenario's own
   value under that site's key. So no site rests on an equality that might not survive the re-pin.
   Measured, every scenario within a producer returned the same value.
3. **`_p67_sealed_record_1` does not drive `run` or `main`.** test_run_service_terminal.py's
   `SEALED_RECORD_SHA256` is a unit record. It is `terminal_record_for` over the module's own
   manifest builder and `docs/demo3/FIXTURE_RUN_PACKAGE.json`, not a run's output. Its producer
   therefore uses the module's own `_sealed`, as the plan's context specifies ("gets its own producer
   from the test's own manifest builder"). Every other producer drives `run`, and three of them also
   check their value against the asserting module's own computation (`run_id_for`, store_sealed's
   `_manifest`).
4. **The W-A child stays a generation-1 check.**
   - What failed: in the first run, the child that serves the 13 helper modules at their E63 bytes
     also ran the new producers. `extra:finish_blocked` then yielded no digest: R65-01
     (`edc3132a4c`, "rows 46/47/101/102 finish with the bound set") changed `_extra_seal_set_up`
     after E63.
   - What changed: `regenerate` gained `derived: bool = True`, and the child bootstrap calls it with
     `derived=False`. The child therefore runs exactly the generation-1 producers it ran before
     67-09, and compares the same generation-1 sites and files.
   - What this means: the derived values depend on R65-01's ruled helper logic, so W-A's claim does
     not extend to them. Stability of the derived values under their own apply is still checked:
     after 67-11, `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration` requires the
     committed table to equal a fresh emit over the applied tree.
5. **Disarm placement.** The plan names one new node, so the load-bearing leg is an in-memory
   monkeypatch inside `test_the_no_site_read_check_covers_the_phase_67_producers`, plus the plan's
   `67-09-disarm.py`. It is not a separate `test_<rule>_is_load_bearing` node, which would add a
   second node against the plan's "+1 node". Nothing was written to disk.
6. **`67-09-prereg2.py` was wrong on its first run.** It compared UNCHANGED sites' `new` with their
   E63 `old` and printed `PREREG2_DIFFER` (29 "UNCHANGED site moved"). UNCHANGED means plain-equals-
   moved, against values Phase 64 already changed. The script now compares them with 67-PREREG.md
   § Harness sites `moved=` tails. The harness was unchanged in between, and the re-run printed
   `PREREG2_VALUES_SAME`. The first fix was attempted through a shell heredoc that mangled the
   escapes; the script was repaired with the Edit tool before it ran.
7. **Extra measurement.** The candidate run, the manifest-reader run and `67-09-lengths.py` are not
   in the plan. They write nothing in the repository and were run to check that nothing outside the
   harness changed outcome and to report the judgement totals.
8. **X67-02.** The pre-existing ` M tests/demo3_run_request_draft.py` is exempt, and its porcelain
   line is unchanged (PORC_SAME).
9. **Sequencing (RESEARCH § 5.3 / Pitfall 4).** The step order is unchanged. The Phase 67 step still
   runs after the chain. The four GEN2_CANDIDATES enter the expected tree at their START_COMMIT_67
   bytes and have no chain row. A ruled hand edit to any candidate path, these four included, must
   still come before the 67-11 apply or carry its own row after it, as 67-08 reported.

## Threat register (T-67-09-01..05)

- T-01: `test_the_generator_reads_no_site_constant` (scope now SITE_CONSTANTS) and
  `test_the_no_site_read_check_covers_the_phase_67_producers` PASSED; the disarm leg gives
  AssertionError (`DISARM_OK`).
- T-02: `67-09-sites.py --check` prints `SITES_COVERED`. The length finding above is a literal the
  pre-registered list does not hold, and is reported rather than added.
- T-03: `test_two_regenerations_are_byte_identical` PASSED, derived values included.
- T-04: `PREREG2_VALUES_SAME`.
- T-05: `git diff --name-only HEAD -- tests` listed only the harness, the shard manifest and the
  X67-02 path before the commit. C67-G2 holds exactly the two paths.

## Known Stubs

None.

## Self-Check: PASSED

- C67-G2 `5eeb4bdc97` is in `git log` and lists exactly the two paths.
- 20 `def _p67_` producers (`grep -c 'def _p67_'` prints 21, because a planted test string
  contains the text). The new test definition count is 1. Lines over 100 columns: 0.
- SCRATCH holds `67-09-sites.txt`, `67-09-sites-check.txt`, `67-09-disarm.txt`,
  `67-09-disarm-task1.txt`, `67-09-regen1.txt`, `67-09-regen.txt`, `67-09-regen-exit.txt`,
  `67-09-out/regen.json`, `67-09-prereg2.txt`, `67-09-cand.txt`, `67-09-judge.txt`,
  `67-09-readers.txt`, `67-09-collect.txt`, `67-09-shards.txt` and `67-09-lint.txt`.

## Addendum (X67-11)

**A pre-registration miss, closed by ruling.** 67-PREREG.md § Derived literals lists hex values and
run ids only, so it missed `tests/test_run_service_store_sealed.py:67`
`CLEAN_MANIFEST_LENGTH: Final[int] = 1513`. RESEARCH § 5.4 recorded that length as one that "stays".
It moves: the clean manifest is now 1516 bytes (Findings above). The developer ruled X67-11 in the
orchestrator's own AskUserQuestion (`67-EXECUTE-RULINGS.md`, committed alone at
`fcae0893c0709acdd936f60de2f301fde7e62947`). The selection, verbatim: "Add a site before 67-10
(Recommended)". Nothing here rules; this addendum carries out that selection.

- **Commit.** C67-G2b `17984620d323b8627262bcfa9914049e59733714` `test(67-09): regen harness
  CLEAN_MANIFEST_LENGTH derived site (X67-11, R67-06)`. Name-status: `M tests/test_ems_v2_output_regen.py`
  only, no deletions. The harness sha256 is
  `81c96e6c7421ee124b94316fe61408935d6195bf1391c0e8cae6c06a1067f032`: 3053 lines, LF, no CR, no line
  over 100 columns. `tests/suite_shards.json` is unchanged, because the harness still collects 25
  nodes.
- **Change.**
  - One `DERIVED_67` site: `STORE_SEALED`, `CLEAN_MANIFEST_LENGTH`, prefix
    `CLEAN_MANIFEST_LENGTH: Final[int] = `, old literal `1513`, position 1, producer
    `p67_manifest_sha_1`, key `manifest_length`.
  - `_p67_manifest_sha_1` also returns `str(len(data))` of the `manifest.json` it produces. That is
    the same bytes it already checks against store_sealed's own `_manifest`.
  - `_derived_value` accepts `[0-9]+` for that key.
  - The new constant name makes the added no-site-read names 12 (was 11), and the derived count 51
    (was 50).
  - No new value is typed. `1513` is the START_COMMIT_67 old value, which the resolver checks
    against the bytes.
  - The edit was made by `67-09b-edit.py` (sha256 `36137426...06fd4b`): count-checked exact
    replacements, bytes I/O.
- **Hand-revert.** Fresh HEAD bytes are in `$SCRATCH/67-09b-test_ems_v2_output_regen.py.before.bytes`
  and `$SCRATCH/67-09b-suite_shards.json.before.bytes`, each `cmp`-equal to `git show HEAD:` at the
  start. They were not used.
- **Coverage.** `67-09b-sites.py --check` (sha256 `a9f6370f...dc614`) is `67-09-sites.py` with the one
  X67-11 line added to the required list. It asserts that line's text at START_COMMIT_67.
  - REQUIRED 51; `OUTPUTS_67` 100; DERIVED 51, RESOLVED 51; MISSING 0, EXTRA 0, DIFFER 0.
  - FAMILIES: crash_digest 36, manifest_sha 5, run_id 9, sealed_record 1. Producers: 20, none
    unregistered.
  - Last line `SITES_COVERED`.
- **Produced value.** `regen.json` from the harness script (`--work`/`--out` in SCRATCH, `EXIT=0`)
  gives `X17 tests/test_run_service_store_sealed.py 67 p67_manifest_sha_1 manifest_length 1513 -> 1516`.
  The other 50 derived values are identical to the 67-09 run. `67-09-prereg2.py` still prints
  `PREREG2_VALUES_SAME`, with DERIVED 51 and DERIVED_MOVED 51.
- **Harness.** `PYTEST_EXIT=0`, `25 passed in 79.94s`, 0 FAILED. Mains power was on and 0 venv
  python processes were running. `test_two_regenerations_are_byte_identical` PASSED with 51 derived
  values.
- **Disarm.** `67-09-disarm.py` on the C67-G2b bytes: `control: PASSED`,
  `disarmed: AssertionError 'BASELINE_RUN_ID'`, `DISARM_OK`, ImportError/NameError/collection count
  0.
- **Lint.** Ruff on the harness only: `All checks passed!`. `test_lint_line_length_regression.py`:
  `8 passed`.
- **Candidate run and judge.**
  - The run used the same 19 files: 452 s, `669 failed, 375 passed`, 1044 nodes. Judge: `JUDGE_OK`,
    with RED_DERIVED 668, RED_X67_07 1, PREREG-2 DERIVED passed 1 (the same schema node as before)
    and unregistered 0.
  - Every node outcome is identical to the 67-09 run.
  - `test_an_opened_run_binds_the_corpus_digest_in_its_manifest` is still DERIVED red, on
    `assert 1516 == 1513`. Both of its literals (`:65` and `:67`) now have sites, so 67-11 can heal
    it.
- **Delta checks after the addendum commit.** PORC_SAME (268), REFS_SAME, CHECK66 `PROBLEMS 0`.
  `git diff --name-only HEAD -- src tests schemas docs` shows only the X67-02 path. 0 venv python
  processes. The new scratch scripts have 0 `../ems` tokens.
