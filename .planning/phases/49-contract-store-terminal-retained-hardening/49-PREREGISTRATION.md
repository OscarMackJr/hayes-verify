# Phase 49 -- pre-registered ground truth

Written by the planner on 2026-11-05, before any `src/`, `schemas/` or `tests/` edit of Phase 49,
and committed with the plan files. Every figure below was first measured by the read-only research
(`49-RESEARCH.md` § Measured Pins and Baselines, at HEAD `86fd130466`) and then re-measured by the
planner at HEAD `b91e3db34c`, using `./.venv/Scripts/python.exe` and the research's measuring
scripts. Between those two commits `git diff --quiet 86fd130466 b91e3db34c -- src schemas tests`
exits 0, and both measurements agree on every figure.

This record rules on nothing. An executor re-measures the figures its plan names. A figure that
differs from this record is a stop, which is reported to the orchestrator and never absorbed.

## Worktree

- Porcelain: `git status --porcelain | wc -l` prints `268` before the plan files are committed.
- `sha256sum CLAUDE.md` prints `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- `git status --porcelain -- CLAUDE.md tests/demo3_run_request_draft.py` shows both paths as ` M`.
- `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` prints
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## A. Fixture run ids (HCON-01, ROADMAP criterion 1, "before")

| Request | Run id |
|---|---|
| `VALID_REQUEST` of `tests/test_run_service_authorization.py` | `SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09` |
| the same request with `run_authorization_id` `RSA-PHASE44-TEST-02` | `SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb` |

The first id is the one pinned literal in the seven files that D49-01 names (consumption,
crash_matrix, identity, ledger, replay, resume and single_use). The second is derived in tests and
pinned nowhere. No fixture target ends in `.git`.

## B. The D49-01 target rule (rehearsed in memory)

The code pattern gains the prefix `(?!.*\.git$)`. Each schema pattern gains `(?!.*\.git$)` after
its existing `^(?!.*\n)`. Code and all three schemas agree on all eleven probes:

| Target | HEAD | After |
|---|---|---|
| `https://github.com/oscarmackjr-twg/RiskMVP` | accept | accept |
| `https://github.com/oscarmackjr-twg/RiskMVP.git` | accept | refuse |
| `https://github.com/oscarmackjr-twg/RiskMVP.git.git` | accept | refuse |
| `https://github.com/oscarmackjr-twg/a.git` | accept | refuse |
| `https://github.com/oscarmackjr-twg/RiskMVP.GIT` | accept | accept |
| `https://github.com/oscarmackjr-twg/RiskMVP.gitx` | accept | accept |
| `https://github.com/OSCARMACKJR-TWG/riskmvp` | accept | accept |
| `https://github.com/oscar.git/RiskMVP` | accept | accept |
| `https://github.com/oscarmackjr-twg/.git` | refuse | refuse |
| `https://github.com/oscarmackjr-twg/RiskMVP.git` followed by `\n` | refuse | refuse |
| `https://github.com/oscarmackjr-twg/RiskMVP` followed by `\n` | refuse | refuse |

The three schema files are LF. The schema edits are line-neutral.

## C. Store line pins (T-49-15)

`src/hayes_verify/run_service_store.py` is 881 lines. `MEASURED_LOCATION_SITES` pins it at line
167 (`realpath`) and lines 200 and 317 (`absolute`). At HEAD: `_manifest_bytes` is at 451,
`read_journal` at 629, `_publish_run_file` at 637 and `publish_package` at 653. Every store edit
goes at line 318 or later, and the module docstring is not edited.

## D. Location-gate hits at HEAD (D49-08 B-01, read "by name" per R49-02)

Over the entry's 17-module closure:

- `ast.ImportFrom` aliases whose `name` is in `LOCATION_NAMES`: **0**.
- `getattr` / `__import__` calls whose string argument, constant-folded across `+`, names a
  `LOCATION_NAMES` member: **0**.
- `getattr` / `__import__` calls with any string argument: 3 (`st_reparse_tag` twice and `winerror`
  once). Under R49-02 these are not hits.

`MEASURED_LOCATION_READS` holds 8 `(module, name)` pairs over 5 modules, and
`MEASURED_LOCATION_SITES` holds 15 sites. Both are unchanged by Phase 49.

## E. Fixture sources (D49-10)

`tests/demo3_run_fixtures/clean/manifest.json` and `tests/demo3_run_fixtures/mismatch/manifest.json`
hold **24** distinct `fixture:` sources. **0** of them fail
`fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*` or have a segment equal to `retained` once lowercased
and stripped of `.`, `_` and `-`.

## F. Provenance method (D49-09)

All **12** files `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/retained_responses/*.json`
carry `"method": "GET"`.

## G. Shard floor

`tests/suite_shards.json` records shard-6 `collected = 1735`. The shard-6 AST floor is **1630**,
so the headroom is **105** new test-function definitions for the whole phase.

## H. Code and count figures at HEAD

- `SEAL_FINDING_CODES` has 13 entries, the last `TERMINAL_PACKAGE_PRESENCE_MISMATCH`. Its readers
  are `run_service_terminal.py`, `tests/test_run_service_terminal.py` (`11 + 6 + 13`, and
  `SEAL_FINDING_CODES[-1]`), `tests/test_v6_closing_packet.py` (`"seal_finding_codes": 13`, which
  is read against freeze commit K and is **not** edited) and `tests/v6_closing_packet.py`.
- `HAND_STRICTER` in `tests/test_run_service_terminal.py` has 5 labels, and
  `test_the_builder_agrees_with_the_schema` asserts 46 mutations with 46 distinct labels.
- `is_legal(["RECEIVED"], "VALIDATED")` raises `TypeError`. `is_legal(None, "VALIDATED")` returns
  `False`.
- `retained._READ_ERRORS` has 6 entries and does not include `RecursionError`.
- `retained.decode_base64` returns `b'A'` for `"QQ=="`, `"QQ=\n="`, `"\nQQ=="`, `"Q\nQ=="` and
  `"QQ==\n"`, and `b''` for `"\n\n\n"`.
- `schemas/run_service_manifest.schema.json` root `required` has 13 entries and is not sorted. Its
  only misplaced entry is `retained_set_sha256`, which is last. Every other `required` list in the
  three schemas is sorted.
- The leg-6 loop of `test_a_bound_file_change_that_makes_demo3_refuse_seals_changed_during_run`
  (`tests/test_run_service_replay.py`) iterates `residuals[0]` and `residuals[3]` of 5 residuals.
- Phase 49's only new code is `TERMINAL_PACKAGE_CONTENT_MISMATCH` (33 characters). It is not
  success-shaped, collides with no existing code and contains no `DISCOVERY_TOKENS` entry.

## I. The D49-12 gate (R49-03)

The gate passes when every failure is exactly one of these two nodes, recorded verbatim with the
EMS HEAD observed at the run:

- `tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value`
- `tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected`

Any other failure or error fails the gate.
