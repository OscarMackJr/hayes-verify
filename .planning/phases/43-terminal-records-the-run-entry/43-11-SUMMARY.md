---
phase: 43-terminal-records-the-run-entry
plan: 11
subsystem: run-service entry gates and entry docstrings
tags: [gap-closure, GC43-WR-02, GC43-IN-01..IN-04, R43-23]
status: complete (after one developer stop at Task 2 step 4, ruled at the orchestrator's AskUserQuestion "43-11 stop")
requires: [43-10]
key-files:
  modified:
    - tests/test_run_service_entry_gates.py (commit A)
    - tests/suite_estimates.json (commit A)
    - src/hayes_verify/run_service_entry.py (commit B)
completed: 2026-10-23
---

# Phase 43 Plan 11: location gate counts sites (WR-02); run-entry docstrings (IN-01..04)

## Outcome

- **GC43-WR-02 is closed by commit A.** The location gate now pins the 15 re-measured
  `(module, name, line)` sites. A planted second `.absolute()` in a copy of the store is reported,
  and the gate is blind to it only while sites are collapsed to pairs in memory.
- **GC43-IN-01..IN-04 are closed by commit B.** The six exact docstring replacements are in, and
  the AST check prints `AST_UNCHANGED True`.
- **Task 2 step 4 hit one developer stop.** One pre-registered grep figure was wrong at HEAD. The
  developer ruled on it (Deviations, below), and execution resumed.
- **Both phase gates pass.** (a) reads `519 passed`. (b) reads `4 failed, 1115 passed`, with
  `UNEXPECTED []` and `ERRORS []`.

## N0 and commits

- N0: `268` (measured first, before any edit).
- Commit A: `7144b90e74`, `test(43-11): the location gate counts (module, name, line) sites and
  pins the 15 measured sites (R43-23 GC43-WR-02)`.
- Commit B: `b5a3a0dab8` (`b5a3a0dab822a8da1c9b34410eaee3b36d585c53`), `docs(43-11): correct the
  run-entry docstrings to the actual check order and reads (R43-23 GC43-IN-01..IN-04)`.

Porcelain after each commit:
- After commit A: `268`, which is N0.
- After commit B and after both gates: `269`. That is N0 plus this uncommitted SUMMARY, which the
  orchestrator named as expected.

## R43-23 as read

`43-RULINGS-REVIEW.md`, R43-23, "GC43 gaps": **Selection (verbatim):** "Plan all three fixes
(Recommended)". Option description (verbatim): "One more gap round: WR-01 by recheck + replay code
(as you just ruled), WR-02 site-counting gate, and the docstring corrections. Then re-review and
verify."

## Task 1 evidence (commit A)

Re-measured sites (`$SP/43-11/sites.py`, run with `-I`; package
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, 16 modules). They equal the plan's
table member for member:

```
SITE hayes_verify.aa4_run_record_sink __file__ 43
SITE hayes_verify.aa4_run_record_sink resolve 43
SITE hayes_verify.aa4_run_record_sink resolve 91
SITE hayes_verify.aa4_run_record_sink resolve 92
SITE hayes_verify.aa4_run_record_sink resolve 150
SITE hayes_verify.demo1a_assessment_package_writer realpath 146
SITE hayes_verify.demo1a_contracts __file__ 42
SITE hayes_verify.demo1a_contracts resolve 42
SITE hayes_verify.demo1a_contracts resolve 78
SITE hayes_verify.demo1a_contracts resolve 79
SITE hayes_verify.demo3_fixture_run absolute 590
SITE hayes_verify.demo3_fixture_run absolute 673
SITE hayes_verify.run_service_store absolute 200
SITE hayes_verify.run_service_store absolute 317
SITE hayes_verify.run_service_store realpath 167
COUNT 15 DISTINCT 15
PAIRS 8 EQUALS_MEASURED_READS True
```

Summary lines, verbatim:
- RED-1 (`43-11-red-1.txt`: the interim `== 15` against the pair gate, run by node id):
  `E       AssertionError: assert 8 == 15` at `tests\test_run_service_entry_gates.py:361`;
  `1 failed in 1.17s`.
- RED-2 (in memory). This is leg 4 of the new test, also shown by the scratch `red2.py` with a
  direct rebind and restore (`43-11-red-2.txt`):
  - `ARMED planted-only sites [('hayes_verify.run_service_store', 'absolute', 771)]`
  - `DISARMED planted == clean True`
  - `RESTORED planted != clean True`

  No file was disarmed on disk, and no `with ... as monkeypatch:` was used.
- GREEN (`43-11-green.txt`): `1 passed in 2.45s`.
- File run (`43-11-file-gates.txt`): `14 passed in 13.19s`. The estimate entry was updated to
  `13.19` / `"14 passed in 13.19s"`.
- Precommit A (`43-11-precommit-a.txt`): `44 passed in 23.45s`.
- Lint: ruff check printed "All checks passed!"; ruff format --check printed "1 file already
  formatted".
- `grep -c "^def test_"` prints 14; `grep -c "with .* as monkeypatch"` prints 0.

Removed lines in commit A, verbatim (`git diff --numstat` reads `2 2` for the estimates file and
`64 2` for the gates file):
- E1: `  calls (R43-15), are exactly the eight measured sites.`
- E4: `    assert len(module_location_reads(closure)) == 8`
- Estimates: `      "seconds": 1.96,` and `      "summary_line": "13 passed in 1.96s"`

Baseline checks after commit A:
- `git show --name-status --format= HEAD` lists `M tests/suite_estimates.json` and
  `M tests/test_run_service_entry_gates.py`.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` prints `EXIT=0`.
- The conftest/`__init__` check prints `0`.

## Task 2 evidence (commit B)

Backup: `run_service_entry.py.orig`, sha256
`fdf7a053fc6e1b7009288b0eb078a5e45adbbdf73d782eef8e0a81f8c5717a5f`. All six HEAD ranges held the
quoted text before editing.

The edit was applied once, then saved as `run_service_entry.py.edited` (sha256
`4b45389ed7335fefd8f8114fc73860278661b5d90ad2b8f3e41e218b7f49b273`). The working tree was then
hand-reverted with reverse Edits to the stop, which restored sha256 `fdf7a053...` exactly. After
the ruling, the saved copy was copied back. Both sha256 values were confirmed first, and the
committed file's sha256 is `4b45389e...b273`.

- `AST_UNCHANGED True`, from `ast_unchanged.py run_service_entry.py.orig
  src/hayes_verify/run_service_entry.py`.
- `AST_UNCHANGED False`, the negative control: `run_service_entry.py` against
  `run_service_terminal.py`.

Step-4 figures (re-run after the reapply):

| check | result |
|-------|--------|
| `exits 33, 34 and 35` | `1` |
| `opens no file` | `0` |
| `no working directory` | `1`. The only hit is line 579, `` `Path.is_absolute` is pure and reads no working directory; on Windows it is False for a``, inside the `_paths_absolute` docstring (`def` at line 576). This is the figure as corrected by the ruling. |
| `30-34` | `1` |
| `wc -l` | `953` |
| lines over 100 columns | `0` |
| CR bytes | 0 |

- ruff check printed "All checks passed!"; ruff format --check printed "1 file already
  formatted".
- Docs run (`43-11-docs.txt`): `36 passed in 8.50s`, with 0 FAILED and 0 ERROR lines.

Baseline checks after commit B:
- `git show --name-status --format= HEAD` lists `M src/hayes_verify/run_service_entry.py`.
- `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` prints `EXIT=0`.
- `git diff --quiet HEAD~2 HEAD -- docs schemas` prints `EXIT=0`.
- The conftest/`__init__` check prints `0`.
- Porcelain reads `269` (N0 plus this SUMMARY).

Removed docstring lines, verbatim (HEAD line numbers):
- 5-6: `(D43-01); this module opens no file, creates no directory and imports no filesystem module of its` / `own.`
- 17-24 (line 16 is identical in the new text, so it does not show as removed):
  `looked up by name at call time, after the run is opened and before CONSUMED: the applicability` /
  `records are bound to the request's EMS triple and are of the package kind (D43-04), the fixture` /
  `manifest is readable, and its corpus digest equals the one the manifest bound at acceptance. A` /
  `refusal seals BLOCKED at AUTHORIZED, so a refused input never spends the authorization. Once` /
  `consumed, everything from `build_document` on FAILS. No request-target versus fixture-target check` /
  `is made; the input-check list is closed at three (R43-10). The applicability check also runs as a` /
  `pre-run copy before `submit_request`, so unbound records are refused at exit 34 with nothing` /
  `written (R43-17, R43-19).`
- 56: `  at all (exits 33 and 35).`
- 66 (line 65 is identical): `clock, no module location, no working directory and no git (D43-16, SC5).`
- 78-83: `(R43-07). Before submission it reads only the pinned applicability file under the repository root` /
  `and checks it readable, its sha256 equal to `PINNED_APPLICABILITY_SHA256` and its records bound to` /
  `the confirmed EMS triple (D43-04); a refusal is exit 34 with nothing written. It then calls `run`` /
  `with an empty consumed set (D43-03) and writes one JSON envelope line to stdout for every outcome.` /
  `Each of the five path flags must be absolute and non-empty, else exit 35 with nothing read or` /
  `written (R43-15).`
- 900-903: `    Order: the arguments, the request and authorization files, the instant and the commit (each` /
  `    exit 35), the pinned applicability file (exit 34), then `run` (0, 30-33, or 35 for a fixture` /
  `    unreadable before a run, R43-03). Every root is a `Path` of the given string, never resolved.` /
  `    The arguments are refused (exit 35) when a path flag is empty or not absolute (R43-15).`

## Task 3: phase gate

Each run was started with `run_in_background`. Before each run, the venv-python process count was
`0`.

- **Gate (a)** (`43-11-gate-a.txt`, the 21 `tests/test_run_service_*.py` files plus the 43-10
  list): `519 passed in 796.44s (0:13:16)`.
- **Gate (b)** (`43-11-gate-b.txt`, the 31 `tests/test_demo0_*.py` files): started 2026-10-22
  23:31:07 UTC. Summary: `4 failed, 1115 passed in 6909.79s (1:55:09)`.
- **Checker output** (`sweep_check.py <gate-b> scripts/suite_shard_tools.py`):

  ```
  SUMMARY 4 failed, 1115 passed in 6909.79s (1:55:09)
  FAILED ['tests/test_demo0_summary.py::test_a_stale_provenance_value_is_detected', 'tests/test_demo0_summary.py::test_every_provenance_entry_resolves_to_the_emitted_value', 'tests/test_demo0_terminal_determinism.py::test_a_non_volatile_or_sibling_difference_between_builds_is_detected', 'tests/test_demo0_terminal_determinism.py::test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist']
  UNEXPECTED []
  ERRORS []
  ```

- **`pyproject.toml`:** `git diff --quiet -- pyproject.toml; echo EXIT=$?` prints `EXIT=0`.
- After the gates, `git log -1 --format=%H` is commit B, `b5a3a0dab822a8da1c9b34410eaee3b36d585c53`.
- **Kernel-Power 506/507 (System log) inside the gate-(b) window.** There are 6 events, forming
  three standby windows:

  | standby window (UTC) | 506 (enter) | 507 (exit) | length |
  |----------------------|-------------|------------|--------|
  | 1 | 2026-10-22T23:31:27Z | 2026-10-23T00:16:04Z | 44m37s |
  | 2 | 2026-10-23T00:36:33Z | 2026-10-23T00:54:29Z | 17m56s |
  | 3 | 2026-10-23T01:17:02Z | 2026-10-23T01:23:18Z | 6m16s |

  The run still produced its final summary line, so it was not cut off.

The goldens and the terminal schema were not edited. `git diff --quiet HEAD~2 HEAD -- docs schemas`
prints `EXIT=0`. Gate (a) includes the golden tests (`test_demo3_fixture_run_goldens.py` and the
run-service replay/entry/command goldens), and all of them passed.

## Deviations

1. **[Rule 3, minor] `monkeypatch` is unannotated** in `test_the_location_site_gate_is_load_bearing`.
   - The file does not import `pytest`, so `pytest.MonkeyPatch` would fail ruff F821.
   - An import line is outside the named edits E1-E4.
   - The parameter therefore carries no annotation, which matches the plan's literal signature
     `(monkeypatch, tmp_path)`. No ANN rules are selected.
2. **Developer stop at Task 2 step 4, and its ruling.**
   - **Stop.** Step 4 pre-registered `grep -c "no working directory" src/hayes_verify/run_service_entry.py`
     as `0`. After the six replacements it printed `1`.
     - The hit is HEAD line 572 (line 579 once edited), in the `_paths_absolute` docstring. It is
       outside the six ranges, and it is the same line at `13012a4f10`.
     - I did not edit it, I hand-reverted the working tree to the backup, and I reported.
   - **Ruling.** Given at the orchestrator's own AskUserQuestion, header "43-11 stop".
     - Selected, verbatim: "Correct the figure to 1 (Recommended)".
     - Option text, verbatim: "Line 572 is accurate and stays. The step-4 expectation becomes `1`,
       with that line named as the only hit. Resume the executor: reapply the six saved
       replacements (sha256 4b45389e...), commit B, then gates (a) and (b)."
   - **Applied.**
     - The saved copy's sha256 was confirmed as
       `4b45389ed7335fefd8f8114fc73860278661b5d90ad2b8f3e41e218b7f49b273`, and src was confirmed
       equal to `.orig` (`fdf7a053...`) before the copy.
     - The re-run step-4 figure is `1`. Its only hit is line 579, the `_paths_absolute` docstring.
     - Line 572/579 was not edited.
   - The ruling is recorded here only, not in `43-RULINGS-REVIEW.md`, as the orchestrator
     instructed.

## Supersedes (W4; no old file edited)

| Reference | Was | Now |
|-----------|-----|-----|
| `43-07-PLAN.md` must_haves truth | "the entry closure's location reads equal the eight measured sites exactly" | the 15 sites of `MEASURED_LOCATION_SITES`, asserted in `test_the_entry_closure_reads_no_environment_variable` |
| `43-07-PLAN.md` T-43-48 static half | "the eight-pair `MEASURED_LOCATION_READS`" | `MEASURED_LOCATION_SITES` plus `::test_the_location_site_gate_is_load_bearing` |
| `43-07-PLAN.md` T-43-57 rationale | "a new location read anywhere in the closure fails `::test_the_entry_closure_reads_no_environment_variable`" (false for a repeated pair) | now true through the site gate |
| `43-07-SUMMARY.md` | "eight measured reads pinned" | 8 pairs and 15 sites |
| `43-11-PLAN.md` Task 2 step 4 | `grep -c "no working directory" src/hayes_verify/run_service_entry.py` prints `0` | prints `1`; the only hit is line 579 (HEAD 572), the `_paths_absolute` docstring (ruling "43-11 stop", "Correct the figure to 1 (Recommended)") |

## Deferred and unruled

- GC43-IN-05, GC43-IN-06, GC43-IN-07, GC43-IN-08 (no disposition).
- CR43-07, CR43-08, CR43-09, CR43-10, CR43-11 (no disposition).

## Self-Check: PASSED

- FOUND: commit `7144b90e74`.
- FOUND: commit `b5a3a0dab8`.
- FOUND: `tests/test_run_service_entry_gates.py` (14 tests).
- FOUND: `src/hayes_verify/run_service_entry.py` (953 lines, sha256 `4b45389e...b273`).
- Gate (a) reads 519 passed. Gate (b) reads `UNEXPECTED []` and `ERRORS []`.
