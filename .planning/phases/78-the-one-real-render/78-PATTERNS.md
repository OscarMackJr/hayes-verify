# Phase 78: The One Real Render - Pattern Map

**Mapped:** 2026-12-08
**Files analyzed:** 6 (4 created, 2 edited bookkeeping) plus one carried-row edit
**Analogs found:** 6 / 6 (one sub-piece, the control-membership detector, has no analog)

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `scripts/demo5_real_render.py` | utility (driver) | file-I/O + transform (read, render x2, check, write once) | `scripts/suite_shard_tools.py` (script shape: `main(argv)`, `sys.exit(main())`); `tests/demo5_report_support.py` (`store_records`, `render`) for the read/render core | role-match |
| `tests/test_demo5_real_render.py` | test | request-response (skip-when-absent, pinned constants) | `tests/test_v67_outcome_record.py` (pinned paths, skip-when-absent, cited-line checks, load-bearing test); `tests/test_suite_shard_six_measurement.py:43` (`runpy.run_path` of a script) | exact (pinned paths) + role-match (runpy load) |
| `tests/suite_shards.json` | config | batch | commit `a05498dffd` diff | exact |
| `tests/suite_estimates.json` | config | batch | commit `a05498dffd` diff | exact |
| `.planning/phases/78-the-one-real-render/78-RENDER-RECORD.md` | record (doc) | transform (hashes only) | `74-OUTCOME.md` as parsed by `tests/test_v67_outcome_record.py::CITED_LINES` | role-match |
| `.planning/v7.0-CLEANUP-LIST.md` | doc | CRUD (append row) | existing CR77-WR-01..03 / VER77-W-1 rows in the same file (not re-read here) | exact |
| Control-membership detector (inside the driver) | utility | transform | none | no analog |

## Pattern Assignments

### `tests/test_demo5_real_render.py` (test, pinned paths + skip-when-absent)

**Analog:** `tests/test_v67_outcome_record.py`

**Header, imports, Final constants** (lines 8-24):
```python
from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Final

import pytest

from hayes_verify import run_service_store as store

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
RECORD_RELATIVE: Final[str] = ".planning/" + store.V67_CONSUMPTION_RECORD_NAME
```
Build the consumption path exactly this way. The `+` BinOp with an attribute does not fold, so
rule (a) of `test_no_test_writes_the_real_v67_record` stays silent. Never type the record's file name,
`CONSUMPTION.json`, `AUDIT.md` or `demo1b-riskmvp-` as a literal (RESEARCH red-tests 7 and 8).

**Skip-when-absent pattern** (lines 195-203):
```python
    store_root = package.parents[2]
    if not store_root.is_dir():
        pytest.skip(
            f"the local store root {store_root} is absent; it lives outside the repository (D74-08)"
        )
```
For Phase 78 the store root is a module constant (D78-08), not derived from a record. It reads no
environment variable. Only the store legs skip. The committed-tree legs (record cites the pin,
detector plants) must not skip.

**Cited-line parsing for the record test** (lines 42-85): `CITED_LINES` maps label to
(prefix, strict regex), and `_cited_values` enforces "exactly one of each".
```python
CITED_LINES: Final[dict[str, tuple[str, str]]] = {
    "record_sha256": (
        "**Consumption record sha256:** ",
        r"^\*\*Consumption record sha256:\*\* `([0-9a-f]{64})`$",
    ),
    ...
}
def _cited_values(outcome_text: str) -> tuple[dict[str, str], list[str]]:
    ...
        prefixed = sum(1 for line in lines if line.startswith(prefix))
        matches = re.findall(pattern, outcome_text, flags=re.MULTILINE)
        if prefixed != 1 or len(matches) != 1:
```
Copy this for `test_the_record_cites_the_pinned_render` (D78-09: the record cites
`EXPECTED_RENDER_SHA256` exactly once). The test does not parse `.planning/` for the expected value.
It reads the record and compares it to the constant.

**Load-bearing test shape** (lines 164-192): build mutated copies in memory (changed digit, removed
line, wrong id) and assert `problems != []` for each. Copy this for the membership, re-verification-line
and limitation detectors. In memory only; no on-disk disarm legs (memory: classifier denies them).

**Committed-blob check** (lines 125-131): `git cat-file blob HEAD:<rel>` through `subprocess.run`. Use
it only if the record's bytes need pinning to HEAD. Not required by the decisions.

**Loading the driver (`runpy`)**. Analog: `tests/test_suite_shard_six_measurement.py:43`.
```python
ROOT: Final[Path] = Path(__file__).resolve().parents[1]
TOOLS: Final = runpy.run_path(str(ROOT / "scripts" / "suite_shard_tools.py"))
```
Use `DRIVER = runpy.run_path(str(ROOT / "scripts" / "demo5_real_render.py"))`, then call
`DRIVER["build_render"](...)`. Constraints from RESEARCH (red tests 7 and 8):
- no `monkeypatch`, `sys.modules`, `globals`, `importlib`, and no `demo1b_run` name in this file;
- never call a function named `run`, `main`, `replay` or `publish` with `repository_root=REPO_ROOT`.
  Use `build_render`.

**Detector imports for the plants and the store leg** (never retyped). Analog:
`tests/test_demo5_report_hygiene.py:36-50`:
```python
import demo5_report_support as support
import demo5_run_fixtures as runs
from test_demo5_read_model import label_text_problems
from test_demo5_results_schema import percent_problems
from test_demo5_semantics_table import banned_word_problems

from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_report as report
```
Add `from test_demo5_report import section_problems, order_problems, empty_section_problems,
header_order_problems, limitation_problems` (defined at `tests/test_demo5_report.py:206, 229, 238, 247,
283`). Plants can reuse `support.build_fixture_renders(tmp_path)` (`demo5_report_support.py:130`) so
that the fixture renders must still pass every detector.

**Imported-not-copied guard**, analog `tests/test_demo5_report_hygiene.py:295-307`:
```python
assert percent_problems.__module__ == "test_demo5_results_schema"
...
for name in names:
    assert "def " + name + "(" not in source, (path.name, name)
for substring in patterns:
    assert substring not in source, path.name
```
Reuse this in the new test, applied to the driver and the new test file.

**Limitation sentence builder**, analog `tests/test_demo5_report.py:181-186`:
```python
def _filled_origin_sentence(name: str) -> str:
    fragments = report.LIMIT_ORIGIN_COUNT_FRAGMENTS
    values = [str(CONTROL_COUNT)] + [str(count) for count in ORIGIN_COUNTS[name]]
    return fragments[0] + "".join(
        value + fragment for value, fragment in zip(values, fragments[1:], strict=True)
    )
```
For the real run the values are the pre-registered `[21, 14, 2, 1, 4]`. Derive them from the read
model (`build_results`), never from the render.

**Pitfall 7 (hashes only).** Never put `text!r` or any diff of the render in an assertion message.
Assert `problems == []`, where `redaction_problems` already returns class names only.

---

### `scripts/demo5_real_render.py` (driver, file-I/O + transform)

**Analog A (script skeleton):** `scripts/suite_shard_tools.py`. Lines 1-20 are a module docstring
stating "Launches no test run" and "never touches the network", then stdlib imports only. Lines
953-1000 hold `main(argv=None)` using argparse, with `if __name__ == "__main__": sys.exit(main())`.
Follow that shape. Keep every line at or below 100 characters. `scripts/` is the pinned ungated E501
surface (RESEARCH red-test 5), so one 101-character multi-token line turns
`test_the_gate_surface_and_the_ruff_config_reach_agree` red.

**Analog B (read core):** `tests/demo5_report_support.py:89-112`:
```python
def store_records(store_root: Path, repository_root: Path, run_id: str) -> dict[str, bytes]:
    roots = {"run_id": run_id, "store_root": store_root, "repository_root": repository_root}
    manifest, events = store.read_run(**roots)
    package, terminal = store.read_sealed_files(**roots)
    return _map(run_id, package, manifest, terminal, tuple(events))

def render(records, consumption=None) -> str:
    return report.render_report(
        package=records.package, manifest=records.manifest, terminal=records.terminal,
        events=records.events, fixture_manifest=records.fixture_manifest,
        retained_set=records.retained, consumption=consumption,
    )
```
The driver does the same over the real store. Pass the real repo root, which must have `.git`.
Then `report.run_inputs(records)` (`src/hayes_verify/demo5_report.py:563`) returns
`{package, manifest, terminal, events}`. Splat it into `render_report` with `fixture_manifest`,
`retained_set=(materialised_manifest_bytes, retained_index_bytes)` and `consumption`.

**Real-run render call** (RESEARCH "Code Examples", lines 343-359):
```python
retained = (
    (CHILD / "materialised" / "manifest.json").read_bytes(),
    (CHILD / "retained_index.json").read_bytes(),
)
text = report.render_report(
    **inputs,
    fixture_manifest=(REPO_ROOT / "tests/demo3_run_fixtures/clean/manifest.json").read_bytes(),
    retained_set=retained,
    consumption=(REPO_ROOT / ".planning" / store.V67_CONSUMPTION_RECORD_NAME).read_bytes(),
)
```
Facts from RESEARCH that override CONTEXT:
- The retained child is `retained-parent/retained-riskmvp-42aa362c/`. Pin the child name as a
  constant and never glob for it.
- Write with `Path.write_bytes(text.encode("utf-8"))`. Never `write_text`: Windows would turn LF
  into CRLF and change the sha256.
- Render twice and assert byte-equality before the single write. Refuse if the output directory
  exists and is non-empty.
- Compute the before and after listings (`sha256  relpath`, path-sorted, LF, trailing LF) and exit
  non-zero if they differ.
- On `ReportRefused`, `ReadModelRefused` or `LabelRefused`, print `.code` only. Write nothing.
  This is the D78-06 STOP.

**Detector battery (imported lazily inside the check function)** (RESEARCH "Detectors to import"):
```python
support.redaction_problems(text, store_roots=[STORE_ROOT, RETAINED_PARENT])   # demo5_report_support.py:224
percent_problems(text)                                                        # test_demo5_results_schema.py:149
banned_word_problems({name: text})                                            # test_demo5_semantics_table
section_problems(text); order_problems(text, categories)                      # test_demo5_report.py:206, 229
empty_section_problems(text); header_order_problems(text)                     # :238, :247
limitation_problems(support.claim_values(text), sentence)                     # :283
```
Add a re-verification-line check: exactly 3 target-fetched rows contain `report.REVERIFIED` and none
contains `NOT_REVERIFIED`. This closes VER77-W-1 (A). Run `report.claim_mismatches` only as an extra
defence. Never record `== []` as assurance (CR77-WR-01).

**Import path.** No existing `scripts/*.py` imports `tests/` helpers (RESEARCH Pattern 1). Use
`sys.path.insert(0, str(REPO_ROOT / "tests"))` inside the function, which was probed working. Add a
shadow check that `hayes_verify.__file__` resolves under the repo `src/` (T-1-28).

---

### Control-membership detector (new, no analog)

**Closest conceptual neighbour:** `tests/test_demo5_report.py::dimension_problems` (:264-280) and
`support.section` (`demo5_report_support.py:184-194`). Build it from them.
```python
def section(text, heading):
    lines = text.split("\n")
    start = lines.index(heading)
    level = _level(heading)
    body = []
    for line in lines[start + 1 :]:
        if line.startswith("#") and _level(line) <= level:
            break
        body.append(line)
    return body
```
Spec (RESEARCH Pitfall 3): derive truth from `demo5_read_model.build_results` rows. Each row's control
id claim must appear exactly once inside `section(text, "## " + report.category_heading(category))`
and in no other category section. Printed category counts must equal the row counts. Define it in the
driver. The test loads it through `runpy`, because tests cannot import `scripts`. It needs its own
in-memory load-bearing test: a moved row and a control missing from every section are both reported.

---

### `tests/suite_shards.json` and `tests/suite_estimates.json` (config, batch)

**Analog:** commit `a05498dffd` (Phase 77 plan 04). Verbatim diff shape:
```diff
-  "unsharded_collected": 9931,
+  "unsharded_collected": 9942,
...
         "tests/test_demo5_read_model.py",
         "tests/test_demo5_report.py",
+        "tests/test_demo5_report_hygiene.py",
...
-      "collected": 275,
+      "collected": 286,
       "seconds": 2992.53
```
```diff
+    {
+      "path": "tests/test_demo5_report_hygiene.py",
+      "seconds": 5.69,
+      "summary_line": "11 passed in 5.69s"
+    },
```
For Phase 78, with N the new file's collected node count:
- Insert `tests/test_demo5_real_render.py` in shard-1 between `tests/test_demo5_read_model.py` and
  `tests/test_demo5_report.py`. The list must stay sorted.
- Bump shard-1 `collected` from 286 to 286+N, and `unsharded_collected` from 9942 to 9942+N.
- Leave `seconds` unchanged (2992.53).
- Add the estimate entry in sorted path position. `seconds` must equal the figure in `summary_line`.
  The line needs at least one `passed`. If the store is present, a line such as `N passed in X.XXs`
  is accepted. A skip-only run would be rejected.
- Tests that enforce this:
  `test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` and
  `::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`;
  `test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line`.
- Do not add the file to any verify set after the pinning plan (D78-10 / R75-01b).

---

### `78-RENDER-RECORD.md` (record, hashes only)

**Analog:** the cited-line form of `74-OUTCOME.md` as parsed by `tests/test_v67_outcome_record.py:42-67`.
Use one `**Label:** \`value\`` line per fact, each present exactly once, so a strict regex test can
parse it. Required content (D78-04): render sha256 and byte size; per-tree listing digests before and
after (baselines `94f2367a...707f` store, `3f836dc2...31f0` retained-parent); `retained_set_sha256`
(`aca80fe1...a3e5d`); consumption record sha256 (`4f51dab4...5477`); fixture manifest sha256
(`37ef4b68...3f31`); HEAD; porcelain before and after; and one zero-hit line per detector. It holds
no render text and no per-control values (D78-05).

Enforcing check for the threat row "store bytes in the record":
`tests/test_demo5_real_render.py::test_the_record_holds_hashes_and_counts_only`. It must be created
by the test-scaffold task. It is not in the tree yet.

---

### `.planning/v7.0-CLEANUP-LIST.md`

Append-only rows for any new carried item (for example, a STOP outcome or a deferred
membership-helper relocation). Match the existing CR77-* row format. Read the file at plan time; it
was not read for this map.

## Shared Patterns

### Imported, never retyped detectors
**Source:** `tests/demo5_report_support.py:29-31, 224-242`
**Apply to:** the driver and the new test.
```python
from test_aa4_launcher_purity import _KEY_MATERIAL_PATTERNS
from test_aa4_suite_credential_sweep import FINE_GRAINED_PATTERN, PEM_PATTERN, TOKEN_PATTERN
```
Guard with the identity assertions at `test_demo5_report_hygiene.py:295-307`.

### Consumption-record and credential sweeps (red-test avoidance)
**Source:** `tests/test_v67_outcome_record.py:24`; RESEARCH red-tests 7, 8 and 9.
**Apply to:** `tests/test_demo5_real_render.py`, and the record for the credential sweep.
- Build the consumption path from `store.V67_CONSUMPTION_RECORD_NAME`.
- Use no token-shaped literal. A 64-hex digest is fine.
- Use no `monkeypatch`, `sys.modules`, `globals` or `importlib`.
- The one absolute-path precedent in `tests/` is `tests/test_v67_outcome_record.py:106`. Pin
  `C:/temp/v67-run/...` as plain strings.

### Hashes only in diagnostics
**Source:** `redaction_problems` docstring ("names its class and pattern, never the matched text").
**Apply to:** every assertion message, STOP report, stdout line and record row. Print counts and
class names only.

### Lint
**Apply to:** both new files.
`./.venv/Scripts/python.exe -m ruff check scripts/demo5_real_render.py tests/test_demo5_real_render.py`
(explicit files, never `--fix`, never `src tests`). Then run `tests/test_lint_line_length_regression.py`
after `git add`. Create no `.py` file under `.planning/`.

### Interpreter and environment
`./.venv/Scripts/python.exe` only. Run no more than one pytest at a time. Never use `--basetemp`.
Commit with explicit paths and audit `git show --name-status`.

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| control-membership detector (in the driver) | utility | transform | No existing detector checks that each control sits in its read-model category section (VER77-W-1 B). Compose it from `support.section`, `report.category_heading` and `build_results` rows. |
| a `scripts/` file that imports `tests/` helpers | utility | file-I/O | No tracked `scripts/*.py` does this yet. Use the `sys.path.insert` pattern probed in RESEARCH. |

## Metadata

**Analog search scope:** `tests/`, `scripts/`, `src/hayes_verify/demo5_*`, commit `a05498dffd`
**Files read this session:** `78-CONTEXT.md`, `78-RESEARCH.md`, `test_v67_outcome_record.py`,
`demo5_report_support.py` (1-260), `test_demo5_report.py` (160-310), `test_demo5_report_hygiene.py`
(36-50, 290-310), `test_demo5_results_schema.py` (145-175), `demo5_report.py` (560-600),
`suite_shard_tools.py` (head, main), `test_suite_shard_six_tools.py` (estimates test), the
`a05498dffd` diff
**Pattern extraction date:** 2026-12-08
