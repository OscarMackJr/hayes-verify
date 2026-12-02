---
phase: 69-run-package-final-suite-gates-owner-approval-and-go-no-go
plan: 08
subsystem: run-package
tags: [DPKG-01, DSYN-01, D69-01, R69-01, run-package, synthetic-label]
requires: [69-07]
provides: [docs/v66_run_package (five drafts), tests/test_v66_run_package.py (SC1, SC2 checks)]
affects: [tests/suite_shards.json]
key-files:
  created:
    - docs/v66_run_package/RUN_REQUEST_DRAFT.json
    - docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json
    - docs/v66_run_package/RUN_PACKAGE.md
    - docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md
    - docs/v66_run_package/WALKTHROUGH.md
    - tests/test_v66_run_package.py
  modified:
    - tests/suite_shards.json
decisions:
  - "Agent pick (not a ruling): RSA id RSA-V66-RISKMVP-42AA362C, package location docs/v66_run_package/, file names as the ruled seam lists them, a nine-step walkthrough, and the amendment wording"
metrics:
  completed: 2026-12-02
  tasks: 3
  files: 8
---

# Phase 69 Plan 08: Run package drafted, nothing applied (DPKG-01, DSYN-01) Summary

The run package for one later run of RiskMVP at 42aa362c is drafted under `docs/v66_run_package/`, and
nothing in it is applied. Both JSON drafts are built from the module constants. The authorization
draft has no window and is invalid under the unchanged schema (D69-01). The two `!` command lines
parse under the real parsers. The DSYN-01 label is carried verbatim in the run package and the
walkthrough. Nine named tests check all of this, and the new test file is in shard-6.

## Fixed values

- P0 = `dfa8c9f310c532a2a9a57a08f8d0cd2007057e61`
- PLANS_COMMIT = `31ebd7586039d989c4fc22150be1a9bc2d353d2d`. Ancestry `git rev-list HEAD | grep -cx` = 1.
- PLAN_BASE = `8d81b4380a66c8b07ea22163fb4927e7f65534d6` (69-07 SUMMARY)
- The PLAN file's sha256 is `2907b9360423c4b51e9be32e6662f9022f175c034ff4cdbd642af67d639f5b07`, equal to the dispatched value.

## Commits

| Commit | Hash | Name-status |
|--------|------|-------------|
| C69-P `docs(69-08): draft the run package; nothing applied (DPKG-01, DSYN-01, R69-01)` | `ce9ea1516883216bd19b906cba074ae352deb469` | `A` x5: `docs/v66_run_package/{CLAUDE_MD_AMENDMENT_DRAFT.md, RUN_AUTHORIZATION_DRAFT.json, RUN_PACKAGE.md, RUN_REQUEST_DRAFT.json, WALKTHROUGH.md}` |
| C69-T `test(69-08): named run-package and synthetic-label checks (DPKG-01, DSYN-01)` | `ee72c4e29490165da79778d3d52a30c08e512336` | `M tests/suite_shards.json`, `A tests/test_v66_run_package.py` |
| this SUMMARY `docs(69-08): summary` | (the commit that adds this file) | `A` this file only |

## sha256 of the six new files

| File | Bytes | sha256 |
|------|-------|--------|
| docs/v66_run_package/RUN_REQUEST_DRAFT.json | 959 | `2d4f1b93ee86e2afa09f3a6b65171ca5259d3f91f7266d0da363cdd4e8349835` |
| docs/v66_run_package/RUN_AUTHORIZATION_DRAFT.json | 339 | `4f1ec74b61e6cf3c48ad3293e2b626fc93b58e36773d3a85c786dc1d14192956` |
| docs/v66_run_package/RUN_PACKAGE.md | 3427 | `fd75ff872172ae292f6942feacd6e9fed1875940ef5420e5bb7c227bef487399` |
| docs/v66_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md | 1832 | `91b9661f6e5bcb475d2a436ead53fd459b35c5c3c1f9db737e099160353b8331` |
| docs/v66_run_package/WALKTHROUGH.md | 2594 | `c4e6e30b694c4a69eb1942d0d1176a1f5dd07fda5815508df891712ae49ddd09` |
| tests/test_v66_run_package.py | 12419 | `43ee40eb3ce49e67c7874f53d8a2789741108f52d4ab2a3e9f9927e0601f1907` |

`tests/suite_shards.json` changed from `0918f3df4fb9f1b5d23083369a65abc5634c68298723b502353ff297c4f5aa7b` to `4b5bfef9372512af8bb243d2f10a57101aa909c32a9d120a79e99810d14df46b`. Its PLAN_BASE bytes are kept at `$SCRATCH/69-08-suite_shards.json.before.bytes`.

## Test results and figures

- SCRATCH probe `69-08-probe.py`: `DRAFTS_OK`, `COMMANDS_OK`, `LABELS_OK`, `CREDENTIALS_OK`, `PROBE_OK`. The request is valid under the unchanged request schema, and `check_request` and `check_profile_and_control_set` both return None. The authorization is invalid under the original schema and valid under the derived one. Both lines parse. The label is byte-equal in both Markdown copies. The three credential regexes find nothing in the five files.
- Task 1 verify: the amendment's first line is `**AGENT DRAFT -- NOT ADOPTED.**`. There are 2 command lines. The window-name count in the authorization draft is 0. `UNCHANGED` holds for CLAUDE.md and both run-service schemas since P0.
- `tests/test_v66_run_package.py`: `9 passed in 0.29s`, `PYTEST_EXIT=0`. `def test_` count is 9.
- Load-bearing legs, run in memory only (`69-08-loadbearing.py`, last line `LOAD_BEARING_OK`):
  - A window key added gives `window key present: window_start_utc`. Both keys added also gives `valid under the original schema`.
  - A third required name dropped gives `dropped required names are ['scope', 'window_end_utc', 'window_start_utc']`. `additionalProperties` loosened gives `derived schema differs outside required`.
  - An unknown flag gives `does not parse: <module>` for both the fetch and the run line.
- Whole-tree `--collect-only` (background, `PYTEST_EXIT=0`): `9528 tests collected`, across 306 files, 9 of them from the new file. Every collected file is in a shard.
  - Before: shards 57/1534/1656/1498/1305/3469, `unsharded_collected` 9519.
  - After: shards 57/1534/1656/1498/1305/3478, `unsharded_collected` 9528.
  - Shard-6 `seconds` is unchanged at 2923.06. It is re-measured at the final run (D69-04).
- Lint: `ruff check tests/test_v66_run_package.py` passed with all checks.
- One background run of `test_suite_shard_partition.py`, `test_aa4_suite_credential_sweep.py`, `test_demo1b_consumption_record.py` and `test_lint_line_length_regression.py`: `73 passed in 119.15s`, `PYTEST_EXIT=0`, no `failed`.

## Delta checks (69 § Common)

- `PORC_SAME` (porcelain 268 before and after), `REFS_SAME` (origin/main `ee9aa255451591e1e64c611b2ffbcb6e60e43ede`), `SCRIPTS_SAME`.
- `git diff --name-only HEAD -- src tests schemas docs` prints only `tests/demo3_run_request_draft.py`.
- `git diff --quiet P0 HEAD` exits 0 over these paths: CLAUDE.md, `.gitignore`, `pyproject.toml`, `scripts`, both run-service schemas, `docs/demo3`, the v4.1 consumption record and the audit marker. Since P0 the only other changed pinned-area paths are the seam edits of earlier Phase 69 plans (the terminal schema, module and golden). This plan touched none of them.
- The commit window has 0 foreign commits after PLANS_COMMIT. Every SCRATCH script returns 0 matches for `grep -c '\.\./ems'`.

## R69-01

The assessment package (package.json) built by the run stays unlabelled. The label is carried by the run
package (RUN_PACKAGE.md § Synthetic controls (DSYN-01)), the terminal record (`synthetic_controls_label`
in the ruled golden and in `terminal_record_for` output) and the walkthrough. RUN_PACKAGE.md states
this in the R69-01 sentence, and `test_the_run_package_states_the_assessment_package_stays_unlabelled` asserts it.

## Agent picks (not rulings)

- Agent pick (not a ruling): RSA id `RSA-V66-RISKMVP-42AA362C`. The plan fixed it as an X66-U1 agent pick.
- Agent pick (not a ruling): the package lives at `docs/v66_run_package/`, with the file names the ruled seam lists.
- Agent pick (not a ruling): the walkthrough has nine steps, and step 3 states that the window must contain the `--now` instant.
- Agent pick (not a ruling): the amendment wording follows the v4.1 shape, with expiry stated as "the close of the milestone that adopts this amendment". The owner-approval and run-authorization quotations stay unbound slots.
- Agent pick (not a ruling): the samples substituted for placeholders in the parser test are `C:/sample/v66-run-store`, `C:/sample/v66-run-inputs`, `2027-01-01T00:00:00Z` and `0`x40.

## Deviations from Plan

**1. [Rule 3 - Blocking] Two extra imports in the test file.** The plan's import list did not include `hayes_verify.run_service_chain` or `hayes_verify.run_service_lifecycle`. `terminal_record_for` requires a well-formed manifest, which comes from `chain.manifest_for`, and a final state from lifecycle, so the test imports both. The manifest is built from the two drafts with a sha1 stand-in Hayes commit and a sha256 stand-in corpus digest, as a BLOCKED record. Both modules are pure. Neither is a forbidden import, and `evaluate_request` is never called.

**2. Helper signature.** `label_problems(name, text, label=SYNTHETIC_CONTROLS_LABEL)` takes the label as an optional third argument. This lets the load-bearing twin check a label that lacks one id. Its two-argument form is the plan's signature.

Nothing else differs. No command was run, there was no network call and no token was involved. STATE.md, ROADMAP.md, REQUIREMENTS.md and CLAUDE.md were not written, and no tracking helper was called.

## Threat Flags

None. The new surface is documentation and a pure test, as the plan's register covers.

## Self-Check: PASSED

All six new files exist, and commits `ce9ea15168` and `ee72c4e294` are in `git log`.
