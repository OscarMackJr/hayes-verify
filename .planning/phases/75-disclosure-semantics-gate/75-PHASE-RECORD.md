# Phase 75 -- phase record (D5DIS-01, D5SEM-01, D5SEM-02)

Written at the close of plan 75-04, Task 3. PHASE_BASE, the HEAD before 75-01's first commit, is
`caa2fcbca3ee4121fc37dd71d64883ec4f6c659f`.

## Phase 75 commits

From `git log --format='%H %s' caa2fcbca3..HEAD` at writing time, oldest first. This record's own
commit (`docs(75): phase record`) and the 75-04 summary commit (`docs(75-04): summary`) follow
them.

| Commit | Subject |
|--------|---------|
| `b86df7507a1862af10048a48b7ab32ed73f05181` | test(75-01): v6.7 evidence-origin disclosure record and its derivation test (D5DIS-01, D75-01..03, Q7, Q11; R75-01a) |
| `406b58abd8724f9354807d2b8cf764aadc0bbf93` | docs(75-01): summary |
| `697db716708f84ed510ffe1a2c0df02198515cfa` | test(75-02): drafted semantics table (agent draft, not a ruling) and its completeness test (D5SEM-01, D75-04..10) |
| `bea7679acae21065ebf2cd32ed59b5cd93473ca9` | docs(75-02): summary |
| `9d19f4b10b2937ec56b945f00932e117895760f0` | test(75-03): semantics checkpoint questions, recorder and record rules, rehearsed over answered forms (D5SEM-02, D75-10..12) |
| `c5e672e9bb1bdfe5ceb04784c6f8a9f907dd47b8` | docs(75-03): summary |
| `2e09c94b37fa16cdb2e71fae1c76edb3ae0ff334` | docs(75): ruling -- semantics sitting 1 (D5SEM-02) |
| `4070ad5ef9ac5b8ae880753fa2cb0570637c42d4` | test(75-04): bind semantics sitting 1 (D5SEM-02) |
| `c66763ec5130b8d79d19134a652819b4146bea15` | test(75-04): every semantics row is ruled in the committed sittings (D5SEM-02, D75-12) |

## Sittings

One sitting was held.

| Sitting | Record | Committed at | Unruled line, quoted from the record |
|---------|--------|--------------|---------------------------------------|
| 1 | `.planning/phases/75-disclosure-semantics-gate/75-CHECKPOINT-SEMANTICS-S1.md` | `2e09c94b37fa16cdb2e71fae1c76edb3ae0ff334` | `**Unruled after this sitting:** none` |

## Final draft

- Path: `.planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json` (with its
  Markdown rendering `75-DRAFT-semantics-table.md`).
- Final draft commit: `697db716708f84ed510ffe1a2c0df02198515cfa`.
- draft_version: 1. No redraft was committed.
- Rows R001-R068 (68 rows) and exclusions X01-X08.

**Ruled table for Phase 76 (D5SEM-03).** The ruled table that Phase 76 consumes is the final draft
at commit `697db716708f84ed510ffe1a2c0df02198515cfa`, as ruled in the sitting listed above.
`tests/test_demo5_semantics_checkpoint.py::test_every_draft_row_is_ruled_in_the_committed_sittings`
asserts that `ruled_rows` over the committed sitting records leaves no row and no exclusion id
unruled. The draft file's `status` field still reads as written when it was drafted; the ruling
lives in the sitting record, not in the draft file.

## Phase-end runs and checks

| Check | Command | Result |
|-------|---------|--------|
| Run A | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_disclosure_record.py tests/test_demo5_semantics_draft.py tests/test_demo5_semantics_checkpoint.py tests/test_suite_shard_partition.py tests/test_suite_shard_six_tools.py tests/test_lint_line_length_regression.py` | exit 0, `109 passed in 22.72s` |
| Run B | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_v67_consumption_record.py tests/test_demo1b_consumption_record.py tests/test_v67_gate_records.py tests/test_run_service_pins.py` | exit 0, `135 passed in 65.94s (0:01:05)` |
| Frozen paths | `git diff --quiet caa2fcbca3ee4121fc37dd71d64883ec4f6c659f HEAD -- src schemas docs .gitignore pyproject.toml` | `frozen_exit=0` |
| No demo5 module | `ls src/hayes_verify \| grep -c "^demo5_"` | `0` |
| No demo5 docs | `ls docs/demo5` | `No such file or directory` |
| Interpreter binding | `hayes_verify.__file__` under `c:\temp\standars\hayes-verify\src` | `interp_exit=0` |

Run B leaves out `tests/test_v67_outcome_record.py` under the developer's ruling R75-01b ("Drop it
from verify sets"). T-75-31 stays covered by Run A's
`tests/test_demo5_disclosure_record.py::test_the_v67_records_are_byte_unchanged`, which
byte-checks 74-OUTCOME.md, and by the two consumption sweeps in Run B. None of the four Run B files
reads the v6.7 run store; `tests/test_v67_consumption_record.py` builds its store under `tmp_path`.
