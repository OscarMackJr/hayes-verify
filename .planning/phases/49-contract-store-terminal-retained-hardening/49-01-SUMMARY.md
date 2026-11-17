---
phase: 49-contract-store-terminal-retained-hardening
plan: 01
subsystem: run-service request contract, lifecycle, schemas
tags: [D49-01, D49-02, D49-11-I5, HCON-01, HCON-02, HRET-03, WR41-02, IN41]
requires: []
provides:
  - "TARGET_REPOSITORY_PATTERN and all three schema target patterns refuse a trailing lowercase .git"
  - "is_legal total over non-str states (IN41-03)"
  - "manifest schema root required list sorted (I5)"
affects: [src/hayes_verify/run_service_chain.py (follows the constant; not edited)]
tech-stack:
  added: []
  patterns: ["in-memory load-bearing legs via pytest.MonkeyPatch() undone in finally"]
key-files:
  created: []
  modified:
    - src/hayes_verify/run_service_request.py
    - src/hayes_verify/run_service_lifecycle.py
    - schemas/run_service_request.schema.json
    - schemas/run_service_authorization.schema.json
    - schemas/run_service_manifest.schema.json
    - tests/test_run_service_request.py
    - tests/test_run_service_authorization.py
    - tests/test_run_service_identity.py
    - tests/test_run_service_lifecycle.py
    - tests/test_run_service_retained_gates.py
decisions: []
metrics:
  completed: 2026-11-05
  tasks: 3
  files: 10
requirements-completed: [HCON-01, HCON-02]
---

# Phase 49 Plan 01: Request contract and schema hardening Summary

A trailing lowercase `.git` is now refused by stage 1 (`SVC_TARGET_REPOSITORY_INVALID`), by the
authorization scope (`SVC_AUTHORIZATION_MALFORMED`) and by the target pattern of all three schemas,
using only the existing codes. `is_legal` is now total over non-str states. The manifest `required`
list is sorted. The IN41-01/02/04/06/07 items are recorded as comments and docstrings only. Both
fixture run ids were measured before and after the change and did not move.

**No stop occurred.** Every measured figure equals 49-PREREGISTRATION.md and this plan's
pre-registered figures. F-items made: none (R49-01). No assertion, count or code change outside
D49-01, D49-02 and D49-11 I5.

## Baseline

- `P0` = `e5c4bc5691` (full `e5c4bc56914938a6f0da26f11903dcd02046b54f`), equal to the dispatch.
- `N0` = `268` (`git status --porcelain | wc -l`), equal to the dispatch. Venv python processes
  before start: `0`.
- `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` printed
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` (T-49-19 / T-1-28).

## Commits

| Task | Commit | Message | Files (`git show --name-status --format= HEAD`) |
|---|---|---|---|
| 1 | `e4f54e6ec2` | fix(49-01): refuse a trailing .git on every target surface, make is_legal total, sort the manifest required list (D49-01, D49-02, D49-11 I5) | M the 3 schemas, M `run_service_lifecycle.py`, M `run_service_request.py` |
| 2 | `735b3848e0` | test(49-01): pin the .git rule on every target surface, the case accept row and the fixture run ids (D49-01, HCON-01) | M `tests/test_run_service_authorization.py`, `..._identity.py`, `..._request.py` |
| 3 | `bc59b038ee` | test(49-01): pin the total is_legal, the three-schema .git leg and sorted required lists (D49-02, D49-11 I5) | M `tests/test_run_service_lifecycle.py`, `..._retained_gates.py` |

These checks held after each of the three commits:
- the porcelain count was `268`;
- `git diff --quiet HEAD -- .planning/STATE.md` gave `EXIT=0` before each commit;
- template rule 9: `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave
  `EXIT=0`, and the `ls conftest.py tests/conftest.py tests/__init__.py | grep -vc "No such file"`
  check printed `0`;
- S7: `sha256sum CLAUDE.md` printed `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`,
  and both `CLAUDE.md` and `tests/demo3_run_request_draft.py` showed ` M`.

Neither of the S7 files was ever staged.
- `git diff --quiet P0 HEAD -- src/hayes_verify/run_service_chain.py pyproject.toml .gitignore`: `EXIT=0`
  (after Task 1). `git diff --quiet P0 HEAD -- pyproject.toml .gitignore tests/suite_shards.json
  tests/v6_closing_packet.py tests/test_v6_closing_packet.py src/hayes_verify/run_service_chain.py`:
  `EXIT=0` (after Task 3).
- `git diff -U0 P0 HEAD -- <the five test files> | grep -c '^-[^-]'`: `0` (no existing test line
  removed or changed). `git grep -n "as monkeypatch"` over the five test files: no output.
- `git diff --stat P0 HEAD`: 10 files, 250 insertions, 11 deletions. All 11 deletions are in
  `src/` and `schemas/`: the replaced pattern lines, the `is_legal` return, the 4 one-line
  docstrings that became multi-line, and the 2 reordered `required` lines.

## Run ids (ROADMAP Phase 49 criterion 1)

Run ids before the change (`$SP/p49-01-before.txt`, at P0):
- `A run id VALID_REQUEST: SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09`
- `A run id RSA-PHASE44-TEST-02: SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb`

Run ids after the change (`$SP/p49-01-after-final.txt`, the `--after` re-run on the committed tree
at `bc59b038ee`):
- `OK  A run id VALID_REQUEST: measured='SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09' expected='SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09'`
- `OK  A run id RSA-PHASE44-TEST-02: measured='SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb' expected='SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb'`

Both are unchanged, and byte-identical to section A. They are also pinned by
`tests/test_run_service_identity.py::test_fixture_run_ids_do_not_move_under_the_target_rule`.

## Task 1 measurements

`$SP` = `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\f94c4009-e147-462f-8f4a-cafd953e9b5c\scratchpad\49-01`.

**Before** (`$SP/p49-01-before.txt`, exit 0, PROBLEMS 0). Every line below is `OK`, meaning the
measured value equals the pre-registered literal:
- hayes_verify resolves to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.
- Both run ids are as above.
- The module pattern and all three schema patterns equal the P0 forms.
- On all eleven section B probes, the HEAD code pattern (`re.fullmatch`) and the HEAD request-schema
  pattern (`re.search`) both give section B's HEAD column: accept for the first 8 probes, refuse for
  `/.git` and the two `\n` probes.
- `is_legal(["RECEIVED"], "VALIDATED")` raised `TypeError`. `is_legal(None, "VALIDATED")` returned
  `False`.
- 6 `required` lists were found. All are sorted except `manifest/required` (13 entries), which is
  unsorted.
- The shard-6 floor is `1630`.

**After** (`$SP/p49-01-after.txt`, exit 0, PROBLEMS 0, 98 `OK` lines and 0 `BAD` lines):
- The module pattern is `(?!.*\.git$)https://github\.com/...`.
- Each schema pattern is `^(?!.*\n)(?!.*\.git$)https://github\.com/...$`.
- All eleven probes match section B's After column under five checks: the new code pattern, stage-1
  `check_request`, and `Draft202012Validator` over each of the three schemas' `target_repository`
  sub-schemas. The results are:
  - accept: `RiskMVP`, `RiskMVP.GIT`, `RiskMVP.gitx`, `OSCARMACKJR-TWG/riskmvp` and
    `oscar.git/RiskMVP`;
  - refuse: `RiskMVP.git`, `RiskMVP.git.git`, `a.git`, `/.git`, `RiskMVP.git\n` and `RiskMVP\n`.
- Both run ids are unchanged. `is_legal(["RECEIVED"], "VALIDATED")` returns `False`.
- All 6 `required` lists are sorted, and `check_schema` passes for all three schemas. The floor is
  `1630`.

The after re-run at plan end (`$SP/p49-01-after-final.txt`, run with `--after --floor 1640`) is
identical except for the floor line, which reads `1640`.

The other Task 1 checks:
- `grep -c 'git\$)'` printed `1` for `run_service_request.py` and `1` for each of the three
  schemas.
- Schema line counts equal their backups: request 85/85, authorization 72/72, manifest 172/172.
- All five files are LF with 0 tabs and no non-ASCII bytes, and all three schemas still equal
  `canonical_text(json.loads(text))`.
- The longest line in `run_service_request.py` is 100 columns. It is the pre-existing WR41-01
  comment (line 202 at P0, 207 now).
- `ruff check` on the two src files reported `All checks passed!`.
- The S11 pin grep (`$SP/pin-grep.py`, output `$SP/pin-grep-t1.txt`) checked 13 needles over
  `tests/`. Every edited docstring, comment and pattern text had 0 hits. `"retained_set_sha256"`
  had 9 hits, all of them field-name uses, not order pins. There were no raw-string pattern pins
  and no line-number pins on either src file.

The measuring script `$SP/p49-01-measure.py`, in full:

```python
"""Plan 49-01 measurement: before (HEAD P0) and --after (the D49-01/02/11-I5 edits).

Asserts each measured figure against the literals of 49-PREREGISTRATION.md sections A, B, G, H and
exits non-zero on any mismatch. Usage:
    ./.venv/Scripts/python.exe p49-01-measure.py [--after] [--floor N]
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

REPO = Path(r"C:\temp\standars\hayes-verify")
os.chdir(REPO)
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "tests"))

AFTER = "--after" in sys.argv
EXPECTED_FLOOR = 1630
if "--floor" in sys.argv:
    EXPECTED_FLOOR = int(sys.argv[sys.argv.index("--floor") + 1])

PROBLEMS: list[str] = []


def check(label: str, measured: object, expected: object) -> None:
    ok = measured == expected
    print(f"{'OK ' if ok else 'BAD'} {label}: measured={measured!r} expected={expected!r}")
    if not ok:
        PROBLEMS.append(label)


import hayes_verify  # noqa: E402

pkg = Path(hayes_verify.__file__).resolve()
check("hayes_verify resolves under this repo's src", str(pkg),
      str((REPO / "src" / "hayes_verify" / "__init__.py").resolve()))

import hayes_verify.run_service_lifecycle as lifecycle  # noqa: E402
import hayes_verify.run_service_request as request_module  # noqa: E402
from jsonschema import Draft202012Validator  # noqa: E402

from tests.test_run_service_authorization import VALID_REQUEST  # noqa: E402

# --- A. fixture run ids ---------------------------------------------------------------------
RUN_ID_1 = "SVC-fce1b7ea877b8a0f9f90912472bd3577917fc22fd0aea9122f1e105307443a09"
RUN_ID_2 = "SVC-c4605e79ae3e44c7541e31f9aa053af6d7d39da5d08fc8cf758c122c6bf29fdb"
second = dict(VALID_REQUEST)
second["run_authorization_id"] = "RSA-PHASE44-TEST-02"
check("A run id VALID_REQUEST", request_module.run_id_for(VALID_REQUEST), RUN_ID_1)
check("A run id RSA-PHASE44-TEST-02", request_module.run_id_for(second), RUN_ID_2)

# --- B. eleven probes -----------------------------------------------------------------------
BASE = "https://github.com/oscarmackjr-twg/"
PROBES = (  # (target, HEAD accepts, After accepts)
    (BASE + "RiskMVP", True, True),
    (BASE + "RiskMVP.git", True, False),
    (BASE + "RiskMVP.git.git", True, False),
    (BASE + "a.git", True, False),
    (BASE + "RiskMVP.GIT", True, True),
    (BASE + "RiskMVP.gitx", True, True),
    ("https://github.com/OSCARMACKJR-TWG/riskmvp", True, True),
    ("https://github.com/oscar.git/RiskMVP", True, True),
    (BASE + ".git", False, False),
    (BASE + "RiskMVP.git\n", False, False),
    (BASE + "RiskMVP\n", False, False),
)
HEAD_CODE = "https://github\\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*"
HEAD_SCHEMA = (
    "^(?!.*\\n)https://github\\.com/[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$"
)
NEW_CODE = "(?!.*\\.git$)" + HEAD_CODE
NEW_SCHEMA = "^(?!.*\\n)(?!.*\\.git$)" + HEAD_SCHEMA[len("^(?!.*\\n)"):]

SCHEMA_FILES = {
    "request": ("schemas/run_service_request.schema.json", ("properties",)),
    "authorization": (
        "schemas/run_service_authorization.schema.json",
        ("properties", "scope", "properties"),
    ),
    "manifest": ("schemas/run_service_manifest.schema.json", ("properties",)),
}
schemas: dict[str, dict] = {}
target_schemas: dict[str, dict] = {}
for name, (path, route) in SCHEMA_FILES.items():
    doc = json.loads((REPO / path).read_text(encoding="utf-8"))
    schemas[name] = doc
    node = doc
    for key in route:
        node = node[key]
    target_schemas[name] = node["target_repository"]

check("module TARGET_REPOSITORY_PATTERN", request_module.TARGET_REPOSITORY_PATTERN,
      NEW_CODE if AFTER else HEAD_CODE)
for name in SCHEMA_FILES:
    check(f"{name} schema target pattern", target_schemas[name]["pattern"],
          NEW_SCHEMA if AFTER else HEAD_SCHEMA)

for target, head_ok, after_ok in PROBES:
    shown = target.replace("\n", "\\n")
    check(f"B HEAD code   {shown}", re.fullmatch(HEAD_CODE, target) is not None, head_ok)
    check(f"B HEAD schema {shown}", re.search(HEAD_SCHEMA, target) is not None, head_ok)
    if AFTER:
        check(f"B new code    {shown}", re.fullmatch(NEW_CODE, target) is not None, after_ok)
        probe = dict(VALID_REQUEST)
        probe["target_repository"] = target
        check(f"B stage1 code {shown}", request_module.check_request(probe) is None, after_ok)
        for name in SCHEMA_FILES:
            ok = Draft202012Validator(target_schemas[name]).is_valid(target)
            check(f"B {name:13} {shown}", ok, after_ok)

# --- H. is_legal ----------------------------------------------------------------------------
try:
    result: object = lifecycle.is_legal(["RECEIVED"], "VALIDATED")
except Exception as error:  # noqa: BLE001
    result = type(error).__name__
check('H is_legal(["RECEIVED"], "VALIDATED")', result, False if AFTER else "TypeError")
check('H is_legal(None, "VALIDATED")', lifecycle.is_legal(None, "VALIDATED"), False)


# --- H. required lists ----------------------------------------------------------------------
def required_lists(node: object, pointer: str, out: list) -> None:
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "required" and isinstance(value, list):
                out.append((pointer + "/required", value))
            else:
                required_lists(value, pointer + "/" + key, out)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            required_lists(value, f"{pointer}/{index}", out)


found: list = []
for name in SCHEMA_FILES:
    lists: list = []
    required_lists(schemas[name], name, lists)
    found.extend(lists)
check("H number of required lists", len(found), 6)
for pointer, value in found:
    expected_sorted = AFTER or pointer != "manifest/required"
    check(f"H sorted {pointer} ({len(value)})", value == sorted(value), expected_sorted)
check("H manifest root required length",
      len(schemas["manifest"]["required"]), 13)

if AFTER:
    for name in SCHEMA_FILES:
        Draft202012Validator.check_schema(schemas[name])
        print(f"OK  check_schema {name}")

# --- G. shard-6 floor -----------------------------------------------------------------------
from tests.test_suite_shard_partition import _load_manifest, ast_floor  # noqa: E402

shard = [x for x in _load_manifest()["shards"] if x["name"] == "shard-6"][0]
check("G shard-6 floor", ast_floor(shard["files"], Path(".")), EXPECTED_FLOOR)

print(f"PROBLEMS {len(PROBLEMS)}: {PROBLEMS}")
sys.exit(1 if PROBLEMS else 0)
```

## IN41 and D49-01 edit sites at HEAD (`bc59b038ee`)

| Item | file:line |
|---|---|
| D49-01 code pattern | `src/hayes_verify/run_service_request.py:57` |
| D49-01 schema patterns | `schemas/run_service_request.schema.json:71`, `schemas/run_service_authorization.schema.json:37`, `schemas/run_service_manifest.schema.json:151` |
| I5 sorted `required` | `schemas/run_service_manifest.schema.json:166` (`"retained_set_sha256"` moved; root list 155-169) |
| IN41-01 comment | `src/hayes_verify/run_service_request.py:201-202` (above the return at :203) |
| IN41-02 docstring sentence | `src/hayes_verify/run_service_request.py:12-13` |
| IN41-03 type guard | `src/hayes_verify/run_service_lifecycle.py:68-72` (docstring sentence :66) |
| IN41-04 docstring sentence | `src/hayes_verify/run_service_lifecycle.py:80` |
| IN41-06 comment | `tests/test_run_service_request.py:387-388` |
| IN41-07 docstring sentences | `src/hayes_verify/run_service_request.py:285-286` (`identity_of`), `:309-310` (`request_digest`), `:318-319` (`run_id_for`) |

## New test functions (10, shard-6)

- `tests/test_run_service_request.py`:
  - `:850` `test_a_dot_git_target_is_refused_by_every_target_surface`. Both halves of this test
    are in the request file. The authorization is built inline by `_authorization_for`, in the same
    way the authorization tests build theirs, and is called through
    `request_module.check_authorization`, so the import block is unchanged.
  - `:863` `test_the_dot_git_rule_is_load_bearing`. This is an in-memory leg: it rebinds
    `TARGET_REPOSITORY_PATTERN` to the P0 literal through `pytest.MonkeyPatch()` and undoes it in
    `finally`.
  - `:876` `test_a_case_variant_target_gets_its_own_identity`.
  - Seven `.git` agreement cases were appended to `_agreement_cases`, with the labels named in the
    plan.
- `tests/test_run_service_authorization.py`:
  - `:842` `test_a_case_variant_target_fails_the_authorization_scope_match`. Its docstring cites
    D49-01, T-49-02 (accept) and the two single-use tests.
  - `:859` `test_a_dot_git_scope_target_is_malformed`.
- `tests/test_run_service_identity.py`:
  - `:207` `test_fixture_run_ids_do_not_move_under_the_target_rule`.
- `tests/test_run_service_lifecycle.py`:
  - `:245` `test_is_legal_is_false_for_non_str_states`.
  - `:253` `test_the_is_legal_type_guard_is_load_bearing`. This is an in-memory leg through
    `pytest.MonkeyPatch()`.
- `tests/test_run_service_retained_gates.py`:
  - `:451` `test_a_dot_git_target_is_refused_by_all_three_schema_patterns`.
  - `:486` `test_every_schema_required_list_is_sorted`. It asserts that exactly 6 lists are found,
    and it includes a planted control.
  - Both functions use the new helpers `_run_service_schemas` and `required_lists`.
  - `import re` was added as a new line, since the module did not import it.

RED evidence: RED is the behaviour at P0, recorded in `$SP/p49-01-before.txt`. At P0 a `.git` target
was accepted on every surface, `is_legal(["RECEIVED"], ...)` raised `TypeError`, and the manifest
`required` list was unsorted. Each load-bearing leg also re-creates that RED in memory, inside its
own test.

## Runs (pytest's final summary lines, verbatim)

| Run | Output file | Final line | Failed / errors |
|---|---|---|---|
| Task 1 (D) predicted red set: the 12 files the plan names (request, authorization, identity, lifecycle, retained_gates, chain, consumption, crash_matrix, ledger, replay, resume, single_use) | `$SP/r49-01-red.txt` | `912 passed in 403.62s (0:06:43)` | 0 / 0. The predicted red set was empty, and the measured red set is empty. |
| S8 after Task 1: `tests/test_lint_line_length_regression.py` | `$SP/r49-01-t1-lint.txt` | `8 passed in 3.25s` | 0 / 0 |
| Task 2: request, authorization, identity, single_use | `$SP/r49-01-t2.txt` | `94 passed in 16.33s` | 0 / 0. All 9 named nodes PASSED. |
| S8 after Task 2 | `$SP/r49-01-t2-lint.txt` | `8 passed in 4.19s` | 0 / 0 |
| Task 3: lifecycle, retained_gates | `$SP/r49-01-t3.txt` | `22 passed in 15.39s` | 0 / 0. All 5 named nodes PASSED. |
| Plan-end 1: every `tests/test_run_service_*.py` (39 files), `-rA` | `$SP/r49-01-all.txt` | `1387 passed in 826.20s (0:13:46)` | 0 / 0. Both pin nodes PASSED. |
| Plan-end 2: the shard partition AST-floor node and `tests/test_lint_line_length_regression.py` | `$SP/r49-01-floor.txt` | `9 passed in 6.07s` | 0 / 0. This run is also the S8 run after Task 3. |

The two pin nodes in plan-end run 1 are
`tests/test_run_service_pins.py::test_every_pinned_file_has_its_blob_at_the_v6_opening_commit` and
`tests/test_run_service_retained_gates.py::test_the_transport_is_byte_unchanged`.

Before every launch, `ps -W | grep -i venv | grep -ic "pytho[n]"` printed `0`. Every run used
`-p tests.aa4_suite_netblock`, none used `--basetemp`, and none was cut off. One helper wait script,
`$SP/wait-for-summary.py`, ran once as a venv python process alongside the Task 1 (D) run. It only
reads the output file and is not a test process.

## Floor (S13)

The shard-6 AST floor was `1630` before the change and after Task 1. At plan end it is `1640`,
which is 1630 + 10, at most 1735, and equal to the plan.

## Deviations from Plan

None that change scope. The plan left two choices open, and these were taken:
1. The authorization half of `test_a_dot_git_target_is_refused_by_every_target_surface` stays in
   the request file. It uses an authorization built inline (`_authorization_for`) and reaches
   `check_authorization` / `SVC_AUTHORIZATION_MALFORMED` through the already-imported
   `request_module`, so no import line was added.
2. `tests/test_run_service_retained_gates.py` gained the stdlib line `import re`. It is needed for
   the `re.search` the plan specifies, and it is an added line, not a changed one.

## Known Stubs

None.

## Threat Flags

None. No new surface. T-49-01, -02, -14, -16, -17, -18, -19, -20 and -21 are each enforced by the
named test or command recorded above.

## Self-Check: PASSED

- Commits `e4f54e6ec2`, `735b3848e0` and `bc59b038ee` exist on `planning/aa4-d8-milestone`.
- All 10 modified files exist, and the 10 new test functions are at the lines listed.
- The scratchpad outputs cited above exist under `$SP`.
- The porcelain count is `268`, plus this uncommitted SUMMARY.md, which the orchestrator commits.
- No python process is running.
