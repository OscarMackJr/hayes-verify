---
phase: 85-suite-precheck-code-fixes
plan: 03
subsystem: demo5-real-render-driver
tags: [CDFIX-03, CR83-IN-02, fail-closed, exit-codes, shard-1]
requires: [85-02]
provides:
  - "scripts/demo5_real_render.py: main returns 7 (resolve), 8 (listing), 9 (build_inputs), 10 (manifest) through a _fail helper printing the _error_entry line; build_inputs_fn keyword seam"
  - "tests/test_demo5_real_render_driver.py: five fail-closed legs over fixture stores"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "per-stage try/except around each main call, returning a stage code through _fail(stage, error, code)"
    - "build_inputs_fn keyword seam on main, the D82-04 render_fn precedent"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-03-SUMMARY.md
  modified:
    - scripts/demo5_real_render.py
    - tests/test_demo5_real_render_driver.py
key-decisions:
  - "output form error <stage>: <ExcType> with no message (orchestrator agent pick 1 under v7.2 Q8, not a ruling)"
  - "code-10 route probed first; no rewritten manifest survives read_run, so the build_inputs_fn seam was added (orchestrator agent pick 2 under v7.2 Q8, not a ruling)"
requirements-completed: [CDFIX-03]
duration: 25min
completed: 2026-12-12
---

# Phase 85 Plan 03: The one-render driver fails closed with codes 7-10 Summary

`main` in `scripts/demo5_real_render.py` now returns a tested exit code, prints one `error <stage>: <ExcType>` line
and writes nothing on four kinds of failure. Before the fix each escaped as a traceback:

- a resolve failure in the shadow or overlap check returns 7;
- a listing failure, before or after the render, returns 8;
- an input-build failure returns 9;
- a manifest parse or `retained_set_sha256` read failure returns 10.

The manifest is now parsed right after `build_inputs`, so code 10 returns before the render. Codes 0 and 2-6 are
unchanged. All five new legs were RED by their own exit-code AssertionError before the fix.

## Commits

| Step | Commit | Message |
|------|--------|---------|
| Task 1 Step B (seam) | 630a9bd796 | refactor(85-03): build_inputs_fn seam on main, no behaviour change (CDFIX-03; D82-04) |
| Task 1 Step C (RED) | d2b39d587c | test(85-03): fail-closed legs for resolve, listing, build_inputs and manifest, RED (CDFIX-03; D85-05, D85-07) |
| Task 2 (fix) | 90d4285222 | fix(85-03): main fails closed with codes 7-10 on resolve, listing, build_inputs and manifest (CDFIX-03; D85-05, D85-06, D85-07) |
| SUMMARY | this commit | docs(85-03): summary |

BASE (HEAD at dispatch) = f0c64d97f2d75b362b1471285ed7d1d2c554b703 (`C:/temp/v72-p85/85-03-base.txt`). Plan file
sha256 `48e458654d28763e3b709545daaca7ec515061cfaea546de06c6c1bda26e18e1`, checked before the first edit.

## Decisions applied (verbatim)

- **D85-05. One new code per stage, 7 to 10.** A failure of `resolve()` returns 7, `listing()` returns 8,
  `build_inputs()` returns 9, and the manifest `json.loads` (with its `retained_set_sha256` read) returns 10. The
  existing codes 0 and 2-6 keep their meaning, and no existing leg's expected code changes.
- **D85-06. The output is the `_error_entry` line.** Each failure prints `error <stage> <ExcType>: <msg>` through the
  existing `_error_entry` helper, as the deliver path does: a hit, never a traceback (D82-02). Each leg asserts the
  exit code and the stage token.
- **D85-07. A per-stage guard, and nothing written.** Each call is wrapped where it stands. A failure returns before
  render or deliver. Each leg runs over a fixture store and asserts that the output directory is still empty or
  absent afterwards.

## Agent picks (orchestrator agent picks under v7.2 Q8, not developer rulings)

1. **Output form.** The printed line is exactly what `_error_entry` returns, `error <stage>: <ExcType>`. It carries
   no message, path, value or traceback. This resolves 85-RESEARCH Open Question 1. See the deviation paragraph below.
2. **Code-10 route: probe first.** Task 1 Step A built a fresh fixture case under `C:/temp/v72-p85/85-03-probe-scratch`.
   It then rewrote the stored run manifest and called `store.read_run`. Neither variant survived, so **the Step B
   seam was used**. `main` gained the keyword `build_inputs_fn=None` (None means the module's `build_inputs`; the
   D82-04 `render_fn` precedent). The manifest leg passes a stand-in that returns a copy of the fixture inputs whose
   manifest lacks `retained_set_sha256`. Probe output (`C:/temp/v72-p85/85-03-probe.txt`), verbatim:

   ```
   HAYES C:\temp\standars\hayes-verify\src\hayes_verify\run_service_store.py
   HAS_KEY True
   PROBE baseline ok
   PROBE no-key-json StoreRefusedError
   PROBE non-json StoreRefusedError
   ```

   The seam was proved behaviour-preserving before its commit. The driver file plus
   `test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist` gave `16 passed in 6.18s`, exit 0
   (`C:/temp/v72-p85/85-03-seam.txt`). That is 15 driver tests plus the allowlist node.

### Deviation from D85-06 literal <msg>

CONTEXT's D85-06 writes the line as `error <stage> <ExcType>: <msg>`. This plan prints `error <stage>: <ExcType>`
with no message. That is the resolution of 85-RESEARCH Open Question 1, an orchestrator agent pick under v7.2 Q8 and
not a developer ruling. The reason: `_error_entry` returns the step and the class name only, and D82-02 forbids any
path or value in driver output. A `FileNotFoundError` or `OSError` message names a path, and every new leg asserts
`str(tmp_path) not in` stdout and stderr. A message form would need a developer ruling.

## Implementation

- `_fail(stage, error, code)` prints `"error " + _error_entry(stage, error)` and returns `code`. It is a new
  module-level private helper next to `main`. The plan names it `_fail`, so the per-stage counts below apply as written.
- `shadow_problems` and `output_overlap_problems` are each wrapped, returning `_fail("resolve", error, 7)`. The order
  stays: shadow (6), not-empty (5), overlap (5).
- The two before-listings are wrapped together, and so are the two after-listings, each returning
  `_fail("listing", error, 8)`.
- The `build_inputs` (or `build_inputs_fn`) call is wrapped, returning `_fail("build_inputs", error, 9)`.
- `json.loads(inputs["manifest"])["retained_set_sha256"]` is parsed once, right after the build, returning
  `_fail("manifest", error, 10)`. Its value feeds `input_digests`, so the success-path lines and their order are
  unchanged.
- Each `except Exception as error:` carries `# noqa: BLE001 -- a hit, never a traceback (D82-02)`.
- The docstring of `main` gains one sentence naming codes 7-10 (D85-05).
- No import was added and no line exceeds 100 columns.

## Legs (binding names), in `tests/test_demo5_real_render_driver.py`

| Leg | Route | Expected |
|-----|-------|----------|
| `test_a_resolve_failure_exits_7_without_a_traceback` | `monkeypatch.setattr(Path, "resolve", ...)` raising `OSError(str(tmp_path))` | 7, `error resolve: OSError` |
| `test_a_listing_failure_before_render_exits_8` | `Path.rglob` raising `OSError(str(tmp_path))` | 8, `error listing: OSError` |
| `test_a_listing_failure_after_render_exits_8` | `Path.rglob` stand-in armed by an injected `render_fn`, raising only on the fixture store root or retained parent | 8, `error listing: OSError` |
| `test_a_build_inputs_failure_exits_9` | `repository_root=<empty tmp dir>`. The expected class is taken from `_outcome(DRIVER["build_inputs"], ...)` with the same arguments (`StoreRefusedError` here) | 9, `error build_inputs: StoreRefusedError` |
| `test_a_manifest_parse_failure_exits_10` | `build_inputs_fn` stand-in returning the fixture inputs with a manifest lacking `retained_set_sha256` | 10, `error manifest: KeyError` |

Each leg asserts the following, in order:

1. the outcome equals the code;
2. the single error line;
3. `_files(out) == []`, so the output directory is empty or absent;
4. `"Traceback" not in` stdout and stderr;
5. `str(tmp_path) not in` stdout and stderr.

`Path` patches use the `monkeypatch` parameter and are undone before output is read. `driver_case` is never mutated:
the manifest leg copies `case.inputs`. Every `main` call goes through `_run_main`.

## Verification

RED (`C:/temp/v72-p85/85-03-red.txt`, exit `1`), verbatim:

```
E   AssertionError: assert 'OSError' == 7
E   AssertionError: assert 'OSError' == 8
E   AssertionError: assert 'OSError' == 8
E   AssertionError: assert 'StoreRefusedError' == 9
E   AssertionError: assert 'KeyError' == 10
FAILED tests/test_demo5_real_render_driver.py::test_a_resolve_failure_exits_7_without_a_traceback
FAILED tests/test_demo5_real_render_driver.py::test_a_listing_failure_before_render_exits_8
FAILED tests/test_demo5_real_render_driver.py::test_a_listing_failure_after_render_exits_8
FAILED tests/test_demo5_real_render_driver.py::test_a_build_inputs_failure_exits_9
FAILED tests/test_demo5_real_render_driver.py::test_a_manifest_parse_failure_exits_10
5 failed, 15 deselected in 1.28s
```

The raw-exception/collection grep printed `0`, and the forbidden-form grep (`as monkeypatch|sys.modules|importlib|exec(`)
printed `0`.

- Green (`C:/temp/v72-p85/85-03-green.txt`): exit `0`, `23 passed in 9.70s`. That is the driver file (15 existing +
  5 legs) plus the allowlist, detectors-imported and detector-called nodes. Every existing leg passes with its
  expected code unchanged, including `test_main_exit_codes_and_fail_closed_order` (0, 2, 3, 4, 5, 6).
- ruff on the two edited files: `All checks passed!`.
- Light set (`C:/temp/v72-p85/85-03-light.txt`): exit `0`, `34 passed in 47.58s`.
- Walk (`C:/temp/v72-p85/85-03-walk.txt`): `DANGLING 0`.
- The real-render pin test was not run (D78-10), and the real store was not read.

## Deviations from Plan

1. **RED evidence grep, known from 85-01/85-02.** On this host pytest's short-summary `FAILED <node>` line has no
   ` - AssertionError` suffix. So the plan's `^FAILED .* - (AssertionError|assert)` grep printed `0`, and the name
   loop's third column printed `0` (each name read `<name> 1 0`). The RED evidence is the five verbatim
   `E   AssertionError: assert '<Exc>' == <code>` lines above, one per leg (`grep -c "^E   AssertionError"` = 5), the
   five bare `FAILED <node>` lines (one per binding name) and the raw-exception grep printing `0`. This is not a STOP,
   per the dispatch note.
2. **Probe file has three PROBE lines, not two.** The extra `PROBE baseline ok` is a control showing that the
   unmodified manifest is read. The two variant lines are as the plan specifies.
3. **Artifact `contains` string.** The plan's frontmatter artifact says `_error_entry("build_inputs"`, while Task 2
   names the helper `_fail` and its acceptance counts `_fail("<stage>"`. The code follows Task 2: `_error_entry` is
   called once, inside `_fail`, with the stage argument. The `_fail("<stage>"` counts are resolve 2, listing 2,
   build_inputs 1, manifest 1.
4. **Seam commit lands in Task 1.** As the plan provides (Step B), the seam took its own `refactor(85-03)` commit
   before the RED commit. So the latest commit touching the two files before the fix is the `test(85-03)` RED commit,
   as required.

## Known Stubs

None.

## Self-Check: PASSED

Commits 630a9bd796, d2b39d587c and 90d4285222 exist, and both edited files are present. Porcelain was 266 after each
task commit; it reads 267 before this commit only because of this untracked SUMMARY.
