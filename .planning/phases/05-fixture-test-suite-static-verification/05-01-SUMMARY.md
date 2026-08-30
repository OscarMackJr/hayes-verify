---
phase: 05-fixture-test-suite-static-verification
plan: 01
subsystem: test-infrastructure
tags: [pytest-plugin, network-block, import-confinement, tdd-gate, offline-proof]
dependency_graph:
  requires: []
  provides:
    - "tests/aa4_suite_netblock.py: NetworkAccessBlockedError, install_network_block, restore_network_block, pytest_configure"
    - "the named offline-proof command: ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock"
    - "tests/test_aa4_suite_offline.py's suite-wide network-capable-import confinement gate and its sanctioned-exception mapping"
  affects:
    - "every later Phase 5 plan that cites the named -p offline command"
tech_stack:
  added: []
  patterns:
    - "hook-installed pytest plugin (pytest_configure), never module-import-time patching, to keep a network block opt-in"
    - "AST-derived, non-enumerated file surface (T-2-43 shape) widened from a per-phase Gate F-2 to the whole AA4 suite"
key_files:
  created:
    - tests/aa4_suite_netblock.py
    - tests/test_aa4_suite_offline.py
  modified: []
decisions:
  - "Sanctioned network-capable-import exception mapping widened from the plan's stated three entries to eight, after actually deriving the AA4 suite surface against the live tree and finding tests/fixtures/aa4_purity/ (four violator fixtures) and tests/test_aa4_git_object_provider.py (D2-07's already-recorded exception) also match the plan's own stated derivation rule"
metrics:
  duration: "35min"
  completed: "2026-08-30"
---

# Phase 05 Plan 01: Socket-Block Plugin and Offline Proof Suite Summary

Two layered offline mechanisms for TEST-01: a `-p`-loaded pytest plugin that blocks the four
in-process socket entry points without ever rebinding `socket.socket`, and a companion test file
that proves the block fires, proves the class is never rebound, bounds the subprocess channel the
block cannot touch via a suite-wide derived import-confinement gate, and asserts both mechanisms'
limits are recorded in `__doc__`, not merely in prose a reader has to trust.

## What Was Built

**`tests/aa4_suite_netblock.py`** — the `-p`-loaded plugin. Defines `NetworkAccessBlockedError`
(an `OSError` subclass), `install_network_block()` (patches `socket.socket.connect`,
`socket.socket.connect_ex`, `socket.create_connection`, and `socket.getaddrinfo` with raising
stubs, returning the originals), `restore_network_block(originals)`, and `pytest_configure(config)`
(the pytest hook — installation happens here, never at module import time, which is what keeps the
block opt-in even after the companion test file imports this module). Imports only `socket` and
`__future__`. The module docstring states both required facts: the subprocess channel walks
straight through this block, and the guarantee holds only where
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` is actually invoked.

**`tests/test_aa4_suite_offline.py`** — four parametrized tests proving `NetworkAccessBlockedError`
fires on each of the four patched channels (D5-10's mandatory always-running control); a restore
control proving `restore_network_block` puts `socket.getaddrinfo` back to the real object; an AST
gate (`test_netblock_never_rebinds_the_socket_class`) proving no `ast.Assign` in
`tests/aa4_suite_netblock.py` targets an attribute named `socket`, with an inline synthetic
non-vacuity control proving the predicate can actually flag an offender; the suite-wide
network-capable-import confinement gate (`test_suite_wide_network_capable_imports_are_confined`),
Gate F-2 widened from a single phase's owned-file tuple to a tree-derived whole-AA4-suite surface
(38 files observed); and a docstring-attribute assertion
(`test_offline_claim_records_both_channels_and_their_limits`) that neither module's docstring can
lose the subprocess-hole or opt-in-limit sentences without this test failing.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Sanctioned network-capable-import mapping widened from three entries to eight**

- **Found during:** Task 2, while implementing `test_suite_wide_network_capable_imports_are_confined`.
- **Issue:** The plan's acceptance criteria and threat-model row T-5-01 state the offender mapping
  must equal "exactly three sanctioned entries"
  (`src/hayes_verify/aa4_git_object_provider.py`, `tests/aa4_suite_netblock.py`,
  `tests/test_aa4_suite_offline.py`). Running the plan's own stated derivation rule (filename
  starts with `aa4_`/`test_aa4_`, or the file sits under a `tests/fixtures/aa4_*/` directory)
  against the live tree found five more real offenders the plan's text does not mention:
  `tests/fixtures/aa4_purity/violator_toplevel_network.py` (`socket`),
  `tests/fixtures/aa4_purity/violator_function_local_subprocess.py` (`subprocess`),
  `tests/fixtures/aa4_purity/violator_aliased_from_import.py` (`http`),
  `tests/fixtures/aa4_purity/violator_uninstalled_package.py` (`requests`) — Phase 1's own
  deliberate purity-violator fixtures, inert text `test_aa4_launcher_purity.py`'s AST detector
  parses as a non-vacuity control, never imported as a module by anything that runs — and
  `tests/test_aa4_git_object_provider.py`, whose own docstring already records the exception
  ("no purity constraint applies to it or to this test file", D2-07), needed so it can
  monkeypatch `subprocess.run`.
- **Fix:** Kept the derivation exactly as the plan specifies (`_derive_aa4_suite_surface` in
  `tests/test_aa4_suite_offline.py`) rather than narrowing it to force the count back to three —
  narrowing the scan to hit a stale number would mean excluding real files solely to make an
  assertion pass, the grep-gate shape `CLAUDE.md` exists to forbid. Widened
  `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` to the eight entries actually found, each with a one-line
  justification in the module comment above the dict, and kept the existing-file assertion over
  all eight so an entry cannot survive its file being deleted. The gate is otherwise unchanged: a
  ninth, unlisted importer still fails it.
- **Files modified:** `tests/test_aa4_suite_offline.py`.
- **Commit:** `71f20d51c5`.

Or (no other deviations): none beyond the above.

## Verification Results (recorded per plan's `<output>` requirement)

| Measurement | Command | Observed |
|---|---|---|
| Interpreter-origin preflight (T-1-28) | `find_spec('hayes_verify').submodule_search_locations[0]` | `C:\temp\standars\hayes-verify\src\hayes_verify` — matches this repo |
| Unpatched full suite, before this plan | `./.venv/Scripts/python.exe -m pytest -q` | `554 passed` |
| Unpatched full suite, after this plan | `./.venv/Scripts/python.exe -m pytest -q` | `563 passed` (554 + 9 new) |
| Blocked-run full suite | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | `563 passed`, 0 failed, 0 errors — same count as unpatched |
| `tests/test_aa4_suite_offline.py` alone | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_offline.py` | `9 passed` |
| Three prior-phase file-surface gates | (see Task 1 `<verify>`) | `3 passed, 10 deselected` |
| Derived AA4 suite surface (Gate F-2 widened) | `_derive_aa4_suite_surface()` | `38` files |
| ruff version | `./.venv/Scripts/python.exe -m ruff --version` | `ruff 0.16.3` |
| ruff check, both new files | `./.venv/Scripts/python.exe -m ruff check tests/aa4_suite_netblock.py tests/test_aa4_suite_offline.py` | `All checks passed!` |
| Config pin | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` | exit `0` |
| `evidence/` absence | `ls evidence` | absent, both before and after both whole-suite runs |
| `git status --porcelain \| wc -l` | before plan / after plan | `256` / `256` (net zero — both new files now committed) |

No `git clean`, `git reset`, `git stash`, or `git checkout --` was run at any point. No
`ruff check --fix` and no repo-wide `ruff check src tests` was run — both lint invocations named
the two specific files this plan touched.

## Task Commits

| Task | Name | Commit | Files |
|---|---|---|---|
| 1 | Build the socket-block plugin | `4740acc4fa` | `tests/aa4_suite_netblock.py` |
| 2 | Non-vacuity control, no-rebind gate, two-limits record | `71f20d51c5` | `tests/test_aa4_suite_offline.py` |

## TDD Gate Compliance

Task 2 carries `tdd="true"`, but its `<files>` scope is a single test-only file exercising
behavior Task 1's plugin already implements in this same plan — there is no separate
implementation step to gate RED against. No `test(...)` → `feat(...)` pair applies within Task 2
itself; Task 1's `feat(05-01): build socket-block pytest plugin` commit precedes Task 2's
`test(05-01): ...` commit, and the full RED/GREEN ordering the plan's own two-task structure
implies (plugin first, then the tests proving it) is satisfied at the plan level.

## Known Stubs

None — both files are fully wired: the plugin installs real patches, and the test file makes real
calls against them.

## Threat Flags

None. No new network endpoint, auth path, file-access pattern, or schema change at a trust
boundary was introduced beyond what the plan's own `<threat_model>` already registers (T-5-01
through T-5-10, T-5-SC).

## Self-Check: PASSED

- `tests/aa4_suite_netblock.py` — FOUND
- `tests/test_aa4_suite_offline.py` — FOUND
- Commit `4740acc4fa` — FOUND in `git log --oneline --all`
- Commit `71f20d51c5` — FOUND in `git log --oneline --all`
