# Phase 33: Governed Suite Runtime (Sharded Full Suite) - Research

**Researched:** 2026-10-04
**Domain:** test-suite partitioning and governed run procedure (pytest 8.4.2, Windows, protected worktree)
**Confidence:** HIGH for repository pins and guard-hook behaviour (read from source, one probe run);
MEDIUM for timing and balance (nothing is measured until D33-01 runs).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
D33-01 One run, both jobs. A single unsharded run with `--durations=0`, in the background, is both the
SUITE-03 baseline (pass count, the nine failure ids) and the per-file timing source.
D33-02 If cut off: the developer runs it. If the unsharded run is cut off at the 2-hour tool limit, the
developer runs the same command in their own terminal (no time limit) and supplies the output. This is a
stop for the developer, not a workaround.
D33-03 Exact node-id match. "The same suite" (SUITE-03) means the same set of passed node ids, the same
nine failed node ids and the same skipped id, compared as sets; counts alone are not enough.
D33-04 Sequence. Commit the partition test plus a provisional (hand-made) manifest; run the unsharded
baseline with durations at that commit; rebalance the manifest from the timings (manifest file only); then
run the shards. The record states the two commits differ only in the manifest, with a `git diff --name-only`
check proving it.
D33-05 Three shards. About 38 min each at today's 1h54m, leaving room for the tests v5.0 adds.
D33-06 60-minute ceiling. Every shard is measured under 60 minutes; when any shard passes 60 minutes,
re-sharding is due. A test reads the recorded times in the manifest.
D33-07 Script once, commit the result. A committed script assigns files longest-first to the least-loaded
shard, ties broken by path, no hashing. Its output is committed as explicit, reviewable per-shard file
lists. The manifest, not the script, is the contract.
D33-08 `tests/suite_shards.json`. Shard names, each shard's sorted file list and its measured seconds;
pinned by the partition test.
D33-09 Unassigned files fail. A new `tests/test_*.py` file that no shard lists fails the partition test;
nothing is skipped or defaulted.
D33-10 Timings committed as a record. The baseline run's per-file durations table is committed as the
source the assignment came from; a record, not a test input.
D33-11 Documented commands, no launcher. Each shard is a plain background
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>` command, run one after
another; a document gives the exact procedure. Nothing launches pytest on anyone's behalf.
D33-12 Placement by balance; checks between shards; dispatch template. Walker and known-failure tests take
no special shard (they read files from disk, not the collected set); the record states which shard each of
the nine landed in. Before each shard: no running python (`ps -W | grep -i venv | grep -ic "pytho[n]"`
prints 0) and an unchanged full porcelain count; after the last, a node-id-exact comparison with the
baseline. Phase 33 also commits a reusable executor dispatch template under `.planning/` holding the
standing executor rules, cited by later dispatches.

Fixed before discussion (not re-opened): serial shards from a committed manifest, each a separate
`-m pytest -p tests.aa4_suite_netblock` command; no `conftest.py`, no `pyproject.toml` change
(byte-pinned), no `--basetemp` override, never two pytest runs at once; no `src/`, `schemas/` or
`contracts/` change; no production behaviour change.

### Claude's Discretion
- The provisional manifest's hand split (any disjoint, complete 3-way split).
- Exact names: the partition test file and functions, the assignment script, the procedure document and
  the dispatch template (respect the research naming advice: new test modules outside the
  `test_demo1a_phase*_governance` glob families, and check the Phase 15 discovery-token rule).
- How the node-id comparison is computed from the run outputs (e.g. `-rA` or `--junitxml` to a scratchpad
  path outside the repo), so long as no pytest configuration changes.

### Deferred Ideas (OUT OF SCOPE)
- Making individual slow tests faster (the DEMO-0 sampling alone is ~56 min).
- A `-p` plugin hosting shard options (unvetted; not needed under D33-11).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| SUITE-01 | Serial shards from one committed manifest, each a separate `-m pytest -p tests.aa4_suite_netblock` command inside the 2-hour limit with measured headroom, no pytest config change | Command template (Code Examples), guard-hook check, config pins, timing method, manifest shape, 60-minute ceiling test design |
| SUITE-02 | A named test proves the manifest partitions the suite (disjoint, union = every `tests/test_*.py`, nothing unassigned, per-shard collected counts sum to the unsharded count) plus a planted negative control | Discovery-rule agreement (178 files verified), partition test design, count-sum design (recorded counts + AST floor + pre-flight `--collect-only` node-id partition) |
| SUITE-03 | Sharded run reproduces the unsharded baseline once, measured both ways: same passed count, same nine known-failure ids | Node-id-exact comparison via `-rA --no-fold-skipped` (format probed), junit for time, the nine ids, the skip candidate, pre-registered counts |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- Threat-model rule: every `mitigate` row must name an executable check that exists or that a task in the
  same plan creates; otherwise `accept` with rationale. Human checkpoints are never agent-authored.
- Interpreter: always `./.venv/Scripts/python.exe`; never bare `python` (T-1-28).
- Protected worktree: never `git clean`, `reset`, `stash`, `checkout --`, `restore`; never `ruff check
  --fix` or repo-wide `ruff check`; lint only the files a task edits (T-1-11).
- Scope: no live run, acquisition, push, merge, dispatch or promotion. Every criterion is checkable by
  fixture test, code inspection or written record.
- Anti-patterns carried: do not re-open a performed checkpoint; scope code-review explicitly; absolute
  paths in verification commands (Bash cwd persistence).
- Memory-index constraints that bind this phase: `.gitignore` is a pinned population path (never edit);
  in-repo basetemp leftovers break whole-repo walkers; a piped pytest exit code is `tail`'s; background
  every >1-minute pytest through `run_in_background` only; pre-register ground truth before dispatch;
  scratch files escape a tracked-only baseline (compare the full porcelain count after every executor).

## Summary

The suite today is 178 files, 4984 collected (4974 passed, 9 failed, 1 skipped, 6843.91 s at
`813fffd2a9`). `git diff --name-status 813fffd2a9 HEAD -- tests src schemas contracts pyproject.toml
scripts` is empty, so those figures are still the baseline for this tree. [VERIFIED: git diff, this session]
Pytest discovery is the default (`testpaths = ["tests"]`, no `python_files`, no `norecursedirs`, no
`conftest.py`, no `pytest.ini`/`tox.ini`/`setup.cfg`). All 178 collected files are top-level
`tests/test_*.py`; no `*_test.py` file and no nested `test_*.py` exists; the seven non-test `.py` helpers
under `tests/` match neither default pattern. A disk glob and pytest collection therefore agree today.
[VERIFIED: pyproject.toml read; `find`/`ls` this session]

Every flag the measurement needs is available with no configuration change and the guard hook allows all
of them. A probe run on `tests/test_contracts.py` with
`-q -rA --no-fold-skipped --durations=0 --junitxml=<scratchpad>/probe.xml -p tests.aa4_suite_netblock`
exited 0 and printed `PASSED <nodeid>` per test, a `short test summary info` block and a junit file.
[VERIFIED: probe run, this session]. `--no-fold-skipped` is what makes the skipped test appear by exact node
id (`SKIPPED <nodeid> - reason`); without it pytest prints `SKIPPED [1] file:line: reason`, which has no
node id. [VERIFIED: `_pytest/terminal.py` 8.4.2 lines 159-163, 1286-1327]

The governance sweeps that a new test module, JSON manifest, script and documents could hit are all
scoped by file name, git index or fixed prefix. A new `tests/test_suite_shard_partition.py`, a
`tests/suite_shards.json`, a `scripts/*.py` with no line over 100 columns and documents under
`.planning/suite-runtime/` trip none of them if the rules in the Pin Matrix hold. No existing file needs an
edit. The one structural trap is that the line-length gate sees only tracked files, so a new file's
compliance is judged only after it is committed.

**Primary recommendation:** Add `tests/test_suite_shard_partition.py` and `tests/suite_shards.json`
(shard files derived from a pytest-rule disk walk, never from collection), one `scripts/suite_shard_tools.py`
with pure `assign` and `compare` functions loaded by the test through `runpy.run_path` (no `importlib`), run
the baseline and shards with the same additive flags (`-q -rA --no-fold-skipped --durations=0
--junitxml=<out-of-repo>`), and compare passed/failed/skipped node-id sets with the tested `compare`
function.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Shard definition (file lists, measured seconds) | Repo data file `tests/suite_shards.json` | none | D33-08: the manifest is the contract |
| Partition and ceiling enforcement | Test module under `tests/` | none | Runs in the suite itself; reads disk and manifest, never collection |
| Assignment (longest-first, path tie-break) | `scripts/` CLI | none | D33-07: run once, output committed; script is not the contract |
| Node-id comparison | `scripts/` CLI (pure function) | test module negative controls | D33-03; a tested instrument, not ad hoc shell |
| Running shards | Developer/orchestrator shell (background) | guard hook | D33-11: no launcher; guard hook enforces one pytest at a time and bans `--basetemp` |
| Procedure, durations record, dispatch template | `.planning/suite-runtime/` documents | doc-gate test | Written record; the doc-gate test pins its command shape |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| pytest | 8.4.2 | runner; `-rA`, `--no-fold-skipped`, `--junitxml`, `--durations` | already the project runner `[VERIFIED: .venv/Lib/site-packages/pytest-8.4.2.dist-info]` |
| Python stdlib (`json`, `ast`, `os`, `pathlib`, `tomllib`, `runpy`, `xml.etree.ElementTree`, `re`) | 3.12 venv | manifest read, AST floor, config read, script load, junit parse | no new dependency |

### Supporting / Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| `-rA` ids | `--junitxml` only | junit has classname+name, not node ids; class-based and slashed param ids need reconstruction. Use junit for time and as a count cross-check, not as the id source |
| `--durations=0` per file | junit `time` per testcase | `--durations` hides entries under 0.005 s ("4 durations < 0.005s hidden" in the probe), so summed durations undercount; junit `time` is complete (call+setup+teardown). D33-01 names `--durations=0`; keep it and use junit as the authoritative per-file sum |
| `importlib` to load the script in the test | `runpy.run_path` | `runpy` is not in `_NETWORK_CAPABLE_MODULES`; `importlib` is. The new test is outside the scanned surface either way, but `runpy` avoids the question |
| nested `-m pytest --collect-only` inside a test | recorded counts + AST floor + procedure pre-flight | a nested pytest is a second pytest in one tree (basetemp collision, guard rule); do not do it |

**Installation:** none. No external package is recommended.

## Package Legitimacy Audit

No external packages are installed or recommended by this phase. slopcheck not run. Packages removed:
none. Packages flagged: none.

## Architecture Patterns

### System Architecture Diagram

```
tests/test_*.py on disk (pytest-rule walk) ----+
                                                v
 baseline: ONE unsharded run  --(-rA, junit, durations to scratchpad)--> per-file seconds
 at commit B (provisional manifest)                                       |
                                                                          v
                    scripts/suite_shard_tools.py assign  (longest-first, least-loaded, path tie-break)
                                                                          |
                                         hand-copy result into tests/suite_shards.json  (commit S: manifest only)
                                                                          v
 pre-flight per shard: ps count == 0 ; porcelain count == P ; (--collect-only node-id partition check)
                                                                          v
 shard 1 -> shard 2 -> shard 3  (serial, each: background -m pytest -q ... <files>, outputs to scratchpad)
                                                                          v
 scripts/suite_shard_tools.py compare baseline-vs-union  ->  passed-set, failed-set(9), skipped-id equal?
                                                                          v
 record commit R: manifest seconds/collected + durations record + comparison record + procedure + template
 in every full run:  tests/test_suite_shard_partition.py  reads manifest + disk  (partition, ceiling)
```

### Recommended Project Structure
```
tests/
  suite_shards.json                 # D33-08 manifest (new)
  test_suite_shard_partition.py     # SUITE-02 named tests (new)
scripts/
  suite_shard_tools.py              # assign + compare, pure functions, <=100 cols (new)
.planning/suite-runtime/
  SUITE-SHARD-PROCEDURE.md          # D33-11 exact commands (new)
  SUITE-DURATIONS-RECORD.md         # D33-10 per-file seconds (new, written after the shard runs)
  SUITE-SHARD-RUN-RECORD.md         # SUITE-03 evidence (new)
  EXECUTOR-DISPATCH-TEMPLATE.md     # D33-12 (new)
```
Naming reasons: no `aa4_`/`test_aa4_`/`demo0`/`demo1a`/`demo1b`/`portfolio`/`stream`/`d8_closure` prefix
(each prefix is a governance-sweep family), nothing under `generated/`, no tracked `.py` outside
`src/`, `tests/`, `scripts/`.

### Pattern 1: Manifest shape and the 60-minute test (D33-06 without faking numbers)
The baseline must run at a commit whose test set equals the final one (D33-04), so the ceiling test exists
at the provisional commit, when no shard time exists yet. Do not put invented seconds in the manifest. Use:
```json
{
  "manifest_version": 1,
  "measured": false,
  "shards": [
    {"name": "shard-1", "files": ["tests/test_a.py"], "collected": null, "seconds": null}
  ]
}
```
The test asserts the exact top-level and per-shard key sets; when `measured` is false, every `seconds` and
`collected` is `null`; when true, every `seconds` is a number with `0 < seconds < 3600` and `collected` is a
positive int and `sum(collected)` equals a recorded `total_collected`. In-memory controls: `measured: true`
with 3600.0 fails; `measured: true` with `null` fails; `measured: false` with a number fails. A final-task
command (not a test) asserts `measured` is true at phase close:
`./.venv/Scripts/python.exe -c "import json,sys; sys.exit(0 if json.load(open('tests/suite_shards.json'))['measured'] is True else 1)"`
exits 0. This is the honest limit: a data-driven test cannot both pass at the provisional commit and
require measurement at the final one.

### Pattern 2: Partition test derives the file set the way pytest does
Walk `tests/` with `os.walk(onerror=raise)`, prune `__pycache__` and the pytest default
`norecursedirs` names (`.*`, `build`, `dist`, `CVS`, `_darcs`, `{arch}`, `*.egg`, `venv`), match
`test_*.py` and `*_test.py`, compare to the manifest union. Also assert `pyproject.toml`'s ini options have
`testpaths == ["tests"]` and contain no `python_files` or `norecursedirs` key, so the mirrored rule is
pinned to the configuration it mirrors. Today this finds exactly 178 files; with the new test module, 179.
Assert non-empty (vacuity guard) and sortedness and uniqueness inside each shard and path existence.

### Pattern 3: Collected counts
SUITE-02 literally requires "per-shard collected counts sum to the unsharded count". In-test options are
limited: collection needs pytest, and a nested pytest is forbidden. Use three layers and state the limit:
1. In test: arithmetic, `sum(shard.collected) == total_collected`, with a negative control.
2. In test: an AST floor per shard, the count of top-level `def test_*` plus class-level `test_*` methods in
   the shard's files (the precedent is `tests/test_demo0_suite_baseline_survival.py`, which uses `ast` only
   "without collecting via pytest a second time"). Assert `collected >= floor`. A recorded count below the
   floor fails. It does not catch a stale count above the floor (parametrize) and the docs must say so.
3. In the procedure, as a recorded command (executed once at the shard-run commit): `--collect-only -q`
   for the whole tree and for each shard, then a set comparison of node ids with the `compare` function:
   shard sets pairwise disjoint, union equals whole. This is the exact SUITE-02 equality and costs only
   collection time.

### Pattern 4: Node-id-exact comparison (D33-03)
Every run (baseline and shards) uses the same additive flags. Parse the `short test summary info` block of
the captured output: lines `PASSED <nodeid>`, `FAILED <nodeid> - <msg>`, `SKIPPED <nodeid> - <reason>`,
`ERROR <nodeid>`, `XFAIL`, `XPASS`. For `FAILED`/`SKIPPED`, split at the first ` - ` after the node id;
a param id containing ` - ` is the one ambiguity, so compare the failed set to the nine known ids by
exact match and fail loudly if a line cannot be parsed to a known `tests/...py::name` shape. The last line
`N failed, M passed, K skipped in S s` must be present; the compare function refuses output lacking it
(a cut-off run). Compare sets: `passed_baseline == union(passed_shards)`, `failed_baseline ==
union(failed_shards) == NINE`, `skipped` equal, and the three sets pairwise disjoint within each run.

### Anti-Patterns to Avoid
- **Deriving the shard list from `--collect-only`:** it makes a collected-set partition a tautology and
  hides a file the glob misses. Derive from disk, check collection in the pre-flight.
- **Putting the baseline durations record in the repo before the shards run:** it adds a file to the
  working tree between baseline and shards (see Pitfall 4).
- **A launcher script that shells out to pytest:** forbidden by D33-11, would be a second pytest source and
  would need the network-capable `subprocess` import.
- **`-x`, `-k`, `--deselect`, `--lf`, `-p no:...`, `--ignore` in any shard command:** silent coverage loss.
- **Any `--basetemp`:** guard denies it, `pyproject.toml` owns it, and a non-ignored one trips the
  credential sweep.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Per-test node ids and outcomes | A custom pytest plugin/hook (`-p`) | `-rA --no-fold-skipped` summary | Plugin is a deferred, unvetted idea; the built-in summary carries exact ids |
| Per-test seconds | Own timers | junit `time` attribute | Includes setup and teardown; complete |
| Collected counts per shard | Nested pytest in a test | `--collect-only -q` in the procedure + AST floor in test | Second pytest is forbidden and shares `.pytest-temp` |
| JSON validation of the manifest | A jsonschema file | explicit key-set assertions in the test | `schemas/` is out of scope; one 4-key object needs no schema |

**Key insight:** the partition is a property of files on disk and a JSON file; every pytest-dependent
fact (counts, ids, times) is a recorded measurement with a tested comparison instrument, not a live check.

## Pin Matrix: what the new files must do

All paths below are verified by reading the named test source this session unless marked otherwise.

| # | Pin (test) | What it reads | What the new files must do |
|---|-----------|---------------|----------------------------|
| 1 | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` and `::test_the_exclusion_set_is_exactly_the_pinned_tuple` | `git ls-files` tracked union untracked-not-ignored, every UTF-8 file; patterns `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_[A-Za-z0-9_]{40,}`, PEM pair; skipped-unreadable set pinned to nine `.vs/` files; any unreadable path under `src/ tests/ schemas/ scripts/ pilots/ .planning/` is a failure | New JSON/MD/PY must be UTF-8 text. No logs, junit XML or run output in the repo (scratchpad only). No literal key-shaped strings in docs (node ids and seconds only) |
| 2 | `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined` | `src/hayes_verify` + `tests` files whose name starts `aa4_` or `test_aa4_`, or under `tests/fixtures/aa4_*`; exact dict equality to 20 sanctioned entries over `subprocess socket http urllib requests httpx ftplib telnetlib smtplib asyncio importlib` | The new test module is outside the surface (name has no `aa4_` prefix); `scripts/` is not scanned at all. Do not name anything `aa4_*`. Prefer `runpy` over `importlib` regardless. No edit to the sanctioned dict is needed or allowed |
| 3a | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` | tracked `src/*.py tests/*.py` (git index only); every line over 100 columns must be exempt; the single-unsplittable-token carve-out set is identity-pinned at 16 | New `tests/*.py` has zero lines over 100 columns, including a lone long string literal on its own line (it would add a 17th carve-out and fail). No tabs or wide characters (`test_the_swept_surfaces_contain_no_tab_or_wide_character`) |
| 3b | same file, `::test_the_gate_surface_and_the_ruff_config_reach_agree` | tracked `.py` outside `src/` and `tests/`: must all be under `scripts/`; ungated E501 pinned at exactly 345 lines in 94 files; floor 137 | The assignment/compare script lives in `scripts/`, adds zero over-length lines. No tracked `.py` anywhere else (an untracked `.planning/phases/14-.../interpreter_binding_scan.py` exists today and would fail this if ever tracked) |
| 3c | same file's tracked-surface design | sees tracked files only | A new file is invisible until committed. Run `./.venv/Scripts/python.exe -m ruff check <the two new .py files>` before commit, then run the file's tests after commit |
| 4 | Family-scoped governance rows: `test_demo1b_phase30_governance` (`demo1b_*`), `test_demo1a_phase_governance`/`phase*_governance` (own `_TEST_GLOB`), `test_portfolio_phase_governance` (`test_portfolio_*`), `test_stream_phase_governance` (`test_stream_*`), `test_aa4_suite_lint` (`aa4_*`), `test_demo0_phase_governance` (`test_demo0_*`) | name-prefix globs on `tests/` | Choose a name in none of these families: `test_suite_shard_partition.py` is. `test_governance_coverage_phase_seven_security.py` and `test_portfolio_envelope_boundary_agreement.py` glob all `tests/test_*.py` only to build stem sets for citation resolution; a new file is harmless |
| 5 | `tests/test_demo1a_adoption_manifest.py` collision scan (`ADOPTION_COLLISION_SCAN_GLOBS`: `src/hayes_verify/*.py`, `tests/test_*.py`, `schemas/*.json`) | byte-copy of an origin/main blob | A newly authored test file is not an origin blob; `tests/suite_shards.json` is outside every glob |
| 6 | Phase 15 raw-token discovery (`demo0_component_discovery`, `token_dirs=("src/hayes_verify",)`) | `src/hayes_verify` only | Phase 33 adds no `src/` module, so it is unreachable. Still avoid `demo0` in names (`test_demo0_phase_governance._TEST_GLOB = "test_demo0_*.py"`) |
| 7 | Bare-python sweeps | `06-*-PLAN.md` in `06-d8-gate-closure`; `15-*-PLAN.md`/summary notes in Phase 15's dir; nothing scans `scripts/` or new docs | No test will catch a bare interpreter in the new documents; the live enforcement is `guard.py` (denies bare `python` in Bash) and CLAUDE.md. The plan creates its own doc-gate test (Threat T-33-11/12) |
| 8 | Tests that enumerate `tests/*.json` or `scripts/*` | searched `glob/rglob/iterdir/os.walk` across `tests/` | None found. Scripts are referenced by exact name only (`test_demo1a_reconciliation.py` population rows, `test_aa4_evidence_contract.py` prose). `tests/suite_shards.json` and `scripts/suite_shard_tools.py` are new names outside the 289-path DEMO-1A population |
| 9 | `generated/` rules (`demo0_runtime_gap_matrix.derive_aa4_candidate_surface`; `test_published_candidate_separation_is_not_vacuous` walks the whole repo with `rglob("*")`; `test_demo0_report` globs `generated/demo/*.json`) | `generated/aa4/`, `*.candidate.json` under `generated/`; `ignored` outranks `not tracked` | Put nothing under `generated/`. Keep the whole-repo walkers' input stable: no dangling links or stray files in `.pytest-temp` or elsewhere |
| 10 | Config pins: `test_aa4_suite_lint.py::test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` (`testpaths == ["tests"]`, `addopts == "--basetemp=.pytest-temp"`, no `conftest.py`, no `tests/__init__.py`); `test_demo1a_phase27_governance.py::test_pyproject_toml_is_byte_identical_to_its_v3_0_blob`; `.gitignore` pinned population path (`test_demo1a_reconciliation.py`) | pyproject, tree walk | Edit none of `pyproject.toml`, `.gitignore`; create no `conftest.py`, no `tests/__init__.py`. `.pytest-temp/` is already ignored (`.gitignore:9`, checked with `git check-ignore -v`); `tests/suite_shards.json` and `scripts/suite_shard_tools.py` are not ignored |
| 11 | `tests/test_demo0_suite_baseline_survival.py` | AST survival of v2.1 node ids | Unaffected by additions. It is the precedent for AST-only counting |

Residual: the search was for file-system enumerations by glob/walk. A sweep that enumerates through some
other route (for example `git ls-files` with a different pathspec) was found only in the credential sweep
and the line-length gate, both covered above. [MEDIUM]

## Guard Hook (read from `scripts/claude_hooks/guard.py`, not invoked)

- Bash/PowerShell denials: bare `python`/`python3` (any prefix not in `[\s;&|"'(\`]`-bounded form that
  reaches `python.exe` through `./.venv/Scripts/` is fine because the path's `/` precedes `python`, which is
  not in the prefix class); bare `pytest` (the regex `(?<!-m\s)pytest` followed by whitespace, end or a
  quote); `git clean|reset|stash|push|merge`; `git checkout|restore --`; `ruff check ... --fix`;
  the substring `--basetemp`; `../ems`; tracking-helper commands; `phase.complete`.
- `"-m pytest" in cmd` plus any python.exe whose command line contains `pytest` denies the call
  ("One pytest at a time"). Fails closed on timeout.
- Allowed, confirmed by the probe run: `-q`, `-rA`, `--no-fold-skipped`, `--durations=0`,
  `--junitxml=<abs path>`, `-p tests.aa4_suite_netblock`, any number of file paths, output redirection.
- Edit/Write denials: `pyproject.toml`, `.git/logs`, `ems`, the sibling worktree. New paths are fine.
- Trap: the word `pytest` in any other position in a Bash command text (for example a log file named
  `pytest.log` preceded by whitespace, or `grep pytest`) triggers the bare-pytest denial. Name outputs
  `shard-1.txt`, and use `ps -W | grep -i venv | grep -ic "pytho[n]"` for the process check. The same
  applies to the word `--basetemp` in any command text, including `git commit` bodies that are not
  `-m "..."` (the scrub only removes `-m` message arguments and heredocs).

## Common Pitfalls

### Pitfall 1: A single file longer than the balance target
**What goes wrong:** assignment is file-level (D33-07). If one file (or the DEMO-0 files together, ~56
min per CONTEXT) dominates, a 3-way split cannot reach 38 minutes per shard and the longest-first bound is
`max(file)`.
**How to avoid:** read the per-file durations table first. If any single file exceeds 60 minutes the
D33-06 ceiling is unreachable at file granularity; that is a stop for the developer, not a reason to edit
tests or split a file inside this phase.
**Warning signs:** one file above ~35 minutes in the junit sums.

### Pitfall 2: The baseline is cut off
**What goes wrong:** 1:54:03 leaves 357 s against the 7,200,000 ms tool ceiling; `-rA`, junit and a slower
machine can use it. The summary block and junit XML are written only at session end, so a kill leaves
nothing parseable.
**How to avoid:** launch with `timeout: 7200000` (Phase 32 needed this on the relaunch). D33-02 governs a
cut-off: stop and hand the same command to the developer. The `compare` function must refuse output with
no final summary line.

### Pitfall 3: Order and shared state across shards
**What goes wrong:** sharding changes which files share a process. State leaks (module attributes,
`sys` attributes such as the netblock `_STATE_KEY`, `os.environ`) now cross different files.
**How to avoid:** keep each shard's files sorted (pytest collects a directory in name order, so a sorted
explicit list preserves relative order within the shard). A difference shows up as a changed node-id set in
the D33-03 comparison; that comparison, not intuition, is the judge.

### Pitfall 4: Working-tree drift between baseline and shards
**What goes wrong:** the whole-repo walkers and the credential sweep read the working tree, including
untracked files. A file added between baseline and shards can change a walker's result with no test edit.
**How to avoid:** at HEAD `18cf5383f6` the full porcelain count is 265 (`git status --porcelain | wc -l`).
Record the count at the baseline start and require the same count before every shard and after the last.
Write the durations record, procedure and run record only after the last shard. The two measured commits
(B and S) must differ only in `tests/suite_shards.json`:
`git diff --name-only B S` prints exactly that path. No tracking edits (STATE, ROADMAP) during a run.

### Pitfall 5: `.pytest-temp` leftovers
**What goes wrong:** with a fixed basetemp pytest does `rm_rf` then `mkdir` on first `tmp_path` use
`[VERIFIED: _pytest/tmpdir.py 8.4.2 lines 148-153]`, so shard 2 does not see shard 1's directories. The
failure mode is the Phase 31 one: a dangling Windows junction makes `rm_rf` or a walker fail. The directory
today holds pytest's own `*current` symlinks to existing `*_0` directories (not dangling).
**How to avoid:** precondition before each shard: the process count is 0 and a walk of `.pytest-temp`
finds no dangling link. Do not delete leftovers while a gate runs.

### Pitfall 6: Skipped test identity
**What goes wrong:** the skipped id is not recorded anywhere in the Phase 32 documents (grep found only the
count). D33-03 needs it by id.
**How to avoid:** `--no-fold-skipped` in every run. Likely candidate (LOW, inferred from source): the root-commit
skip in `tests/test_demo1a_run_entrypoint.py` at line 216, inside
`test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`, whose own docstring says it
skips because `cli.py`/`orchestration.py` are root-commit files. The two other conditional skips
(`test_demo1a_target_allowlist_pins.py:208`, and `pytest.skip` in the git-object-provider pair) depend on
history/environment. Do not pre-register the id from this inference; the baseline run states it.

### Pitfall 7: The "unchanged pass count" hides a changed set
**What goes wrong:** counts equal while an id moved from passed to failed and another back.
**How to avoid:** D33-03 sets comparison, with a planted-difference negative control on `compare`.

### Pitfall 8: Executor behaviours already on record
`git checkout --` reached for by an executor; scratch files at repo root; a pytest launched foreground and
killed by the 600 s silence watchdog; a `.gitignore` edit. Dispatch prompts must name the hand-revert path,
require background pytest, forbid `.gitignore` edits, and require comparing the full porcelain count after
the executor. These go in the dispatch template.

## Code Examples

### Shard command (one per shard, background, outputs outside the repo)
```bash
# SP = the session scratchpad directory (outside the repo). Files are the manifest's sorted list.
./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 \
  --junitxml="$SP/shard-1.xml" -p tests.aa4_suite_netblock \
  tests/test_a.py tests/test_b.py > "$SP/shard-1.txt" 2>&1
```
Run through the Bash tool with `run_in_background: true` and `timeout: 7200000`; read the final line from the
file, never from a piped exit code. The baseline uses the same flags and no file arguments (so
`testpaths` drives it exactly as Phase 32 did).

### Pre-shard checks (named commands with assertions)
```bash
ps -W | grep -i venv | grep -ic "pytho[n]"        # prints 0
git status --porcelain | wc -l                    # equals the recorded count P
git diff --quiet -- pyproject.toml                # exits 0
git diff --quiet -- src schemas contracts         # exits 0
```

### Per-file seconds from junit (authoritative), mapped to files
```python
import xml.etree.ElementTree as ET
from collections import defaultdict
def file_seconds(xml_path, known_stems):
    totals = defaultdict(float)
    for case in ET.parse(xml_path).getroot().iter("testcase"):
        # classname is "tests.test_x" or "tests.test_x.TestClass"
        parts = case.get("classname").split(".")
        stem = next(p for p in parts if p in known_stems)
        totals[f"tests/{stem}.py"] += float(case.get("time") or 0.0)
    return dict(totals)
```
`known_stems` is the disk-derived stem set; a testcase that maps to no stem is an error, not a skip.

### Assignment (D33-07), pure and deterministic
```python
def assign(seconds_by_file, shard_count=3):
    loads = [0.0] * shard_count
    shards = [[] for _ in range(shard_count)]
    ordered = sorted(seconds_by_file.items(), key=lambda kv: (-kv[1], kv[0]))
    for path, secs in ordered:
        i = min(range(shard_count), key=lambda k: (loads[k], k))
        shards[i].append(path)
        loads[i] += secs
    return [sorted(s) for s in shards], loads
```
Tie-break: equal seconds order by path, equal loads go to the lowest shard index. No hashing.

### Planted negative control for the partition test (in memory only)
```python
good = {"shards": [{"files": ["tests/test_a.py"]}, {"files": ["tests/test_b.py"]}]}
on_disk = {"tests/test_a.py", "tests/test_b.py", "tests/test_c.py"}   # c unassigned
assert partition_problems(good, on_disk)                               # reports c
dup = {"shards": [{"files": ["tests/test_a.py"]}, {"files": ["tests/test_a.py", "tests/test_b.py"]}]}
assert partition_problems(dup, {"tests/test_a.py", "tests/test_b.py"}) # reports a doubly assigned
```
`partition_problems` is the single predicate the real assertion also calls.

## Nine known failures and the skip

Source: `.planning/phases/32-demo-1-acceptance-certification/32-VERIFICATION.md` lines 80-88, "name for
name" the known set. [VERIFIED: file read]
1. `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`
2. `tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces`
3. `tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify`
4. `tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch`
5. `tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim`
6. `tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record`
7. `tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build`
8. `tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries`
9. `tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module`

They sit in six files. Pin the ids in `scripts/suite_shard_tools.py` or the run record as a constant tuple
that the `compare` function checks the failed set against. The skipped id is not recorded; see Pitfall 6.
Caution on test 9: the mutation harness edits and restores tracked modules in place. If a shard run is
killed mid-run, compare sha256 of the tracked modules it touches against HEAD before any further run
(memory: mutation harness killed mid-mutant leaves the mutant).

## Pre-registered Expectations (formula)

Let `K` = number of new test modules Phase 33 adds and `N` = number of test items they collect
(count each parametrize case). Let the planner fix `K` and `N` in the plan before dispatch.

| Quantity | Value |
|----------|-------|
| Test files | `178 + K` (K = 1 for `tests/test_suite_shard_partition.py` alone, giving 179) |
| Unsharded collected | `4984 + N` |
| Unsharded result | `9 failed, 4974 + N passed, 1 skipped` |
| Sharded result | per-shard `f_i failed, p_i passed, s_i skipped` with `sum(f_i)=9`, `sum(p_i)=4974+N`, `sum(s_i)=1` |
| Sets | passed ids equal, failed ids equal the nine, skipped id equal |

Basis: `4974 + 9 + 1 = 4984` at `813fffd2a9`; no `tests/ src/ schemas/ contracts/ scripts/` or `pyproject.toml`
file changed since (verified). No edit to an existing test file is planned, so existing-test counts are
unchanged. If an executor must add a row to an existing pin, that edit adds no test item, but the plan must
say so. These figures must be written into the plan before the baseline launches (pre-register; do not let
the executor derive and then confirm them).

Timing expectation (MEDIUM, not a measurement): 6843.91 s over 3 shards is about 2281 s each (38 min) if
balanced, plus about 2 extra collection start-ups. The 3600 s ceiling leaves about 37 percent headroom.
Serial total stays near 1h54m; only the per-command ceiling is relieved.

## State of the Art

| Old Approach | Current Approach | Impact |
|--------------|------------------|--------|
| one 1h54m foreground-limit-adjacent run | three serial shards from a committed manifest | each command well inside the 2 h tool ceiling |
| pass-count equality | node-id set equality | D33-03 |
| `pytest-xdist`/plugins for splitting | rejected (Fork 1; deferred) | no dependency, no config change |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `-q -rA` prints `PASSED <nodeid>` for every pass in a 5000-test run exactly as in the 2-test probe | Pattern 4 | Parser needs a fallback to junit; the Wave 0 task re-probes on a larger file set |
| A2 | The skipped test is `test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed` | Pitfall 6 | None if the baseline prints the real id; wrong only if someone pre-registers it |
| A3 | Per-file balance is feasible at 3 shards (no single file near 38 min) | Pitfall 1 | Ceiling unreachable at file granularity; stop for the developer |
| A4 | `-rA` and junit add under 1 percent to wall time | Pitfall 2 | A cut-off baseline; D33-02 handles it |
| A5 | No sweep enumerates the tests directory by a route other than the globs and `git ls-files` calls inspected | Pin Matrix | A surprise failure on first full run; mitigated by running the four named governance test files after the commit |

## Open Questions (RESOLVED)

1. **Will the baseline finish under 2 hours with the added flags?** Known: 6843.91 s last time. Unknown:
   today's machine load. Recommendation: launch with 7,200,000 ms; if cut off, D33-02. RESOLVED: D33-02 and the CUT_OFF path of 33-02 (conditional human-action Task 2).
2. **Should the baseline run use `-v` so a cut-off still leaves a node-id stream?** `-v` streams per test
   and survives a kill, but breaks the single-format parser and departs from D33-11's `-q`. Recommendation:
   keep `-q -rA` for all runs (D33-11 text) and rely on D33-02 for a cut-off; flagged for the developer only
   if the planner wants the stream. RESOLVED: `-q -rA` for every run; a cut-off goes to D33-02.
3. **Which file hosts the skipped id?** Unrecorded. Recommendation: read it from the baseline. RESOLVED: the skipped id is read from the baseline output (33-02 Task 1) and never pre-registered.
4. **Does `compare` need to accept a junit-only cross-check?** Recommendation: yes, assert
   `testcase` count equals `passed + failed + skipped` from the summary line, as a second source. RESOLVED: declined: `file_seconds_from_xml` raises on an unmapped testcase and `parse_run_output` checks counts against id sets.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12 venv (per project memory) | none needed |
| pytest | runs | yes | 8.4.2 | none |
| ruff | lint of the two new `.py` | yes (tests cite 0.16.3) | 0.16.3 [CITED: tests/test_aa4_suite_lint.py] | none |
| git, `ps -W`, `grep` (Git Bash) | pre-shard checks | yes | ps count printed 0 this session | none |
| Network | none | not needed | | |

Missing dependencies: none. Disk for outputs: scratchpad outside the repo.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (byte-pinned; do not edit) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_suite_shard_partition.py` |
| Governance regression (after commit, one file set, minutes) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py tests/test_aa4_suite_offline.py tests/test_aa4_suite_lint.py` |
| Full suite | the three shard commands from the procedure, serial, background |

### Phase Requirements to Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| SUITE-01 | manifest has 3 shards, every `seconds` under 3600 when measured; unmeasured state explicit | unit (data) | quick run, `test_every_measured_shard_is_under_the_sixty_minute_ceiling` | Wave 0 |
| SUITE-01 | no config change, no conftest | existing | `...tests/test_aa4_suite_lint.py::test_pytest_configuration_is_unmodified_and_declares_no_addopts_change`; `git diff --quiet -- pyproject.toml` | exists |
| SUITE-02 | disjoint, complete, sorted, existing, union equals disk rule | unit | `test_every_test_file_is_assigned_to_exactly_one_shard` | Wave 0 |
| SUITE-02 | planted unassigned and doubly assigned files fail | unit | `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` | Wave 0 |
| SUITE-02 | disk rule equals pytest configuration | unit | `test_the_discovery_rule_matches_the_pytest_configuration` | Wave 0 |
| SUITE-02 | counts sum and AST floor | unit | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | Wave 0 |
| SUITE-03 | comparison instrument detects a missing, extra, moved or changed id and a cut-off run | unit | `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` | Wave 0 |
| SUITE-03 | assignment is longest-first, path tie-break, deterministic | unit | `test_the_assignment_is_longest_first_with_a_path_tie_break` | Wave 0 |
| SUITE-03 | documented commands carry no deselect/skip flags and a bound interpreter | unit | `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` | Wave 0 |
| SUITE-03 | the sharded run equals the baseline | recorded measurement | `compare` output committed in the run record | Wave 0 (record) |

### Sampling Rate
- **Per task commit:** the quick run (seconds).
- **Per wave merge:** quick run plus the governance regression set, after the files are committed.
- **Phase gate:** the three serial shards green except the known nine, then `compare` equal to baseline,
  before `/gsd-verify-work`. Each full run is hours; background it; quote a 1-8 h range.

### Wave 0 Gaps
- [ ] `tests/test_suite_shard_partition.py` and `tests/suite_shards.json` (provisional, `measured: false`)
- [ ] `scripts/suite_shard_tools.py` with `assign` and `compare`
- [ ] A one-time probe of `-q -rA --no-fold-skipped --junitxml` on a few small files, including a known
      skip, before the baseline (one pytest at a time)
- [ ] Framework install: none

## Security Domain

Security enforcement is not disabled in config as far as this research saw; the surface is repo-internal
tooling with no authentication, session, network or crypto. Applicable ASVS: V5 input validation (the
manifest and the run output are parsed inputs), V14 configuration (config pins). V2/V3/V4/V6: not
applicable.

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Run output or junit with a credential-shaped string committed | Information disclosure | outputs stay in the scratchpad; records carry ids and seconds only; credential sweep named below |
| Manifest or run output parsed loosely, a malformed line silently dropped | Tampering | parser fails loudly on an unparseable summary line (named test below) |
| Shard command altered to deselect tests | Tampering | doc-gate test on the documented commands |

## Threat-Model Starter List

Each `mitigate` row names an enforcing check that exists or that a plan task must create. "Wave 0" means
the test is created by a task in the plan that carries this phase's tests.

| ID | STRIDE | Threat | Disposition | Enforcing check |
|----|--------|--------|-------------|-----------------|
| T-33-01 | Tampering | A test file is in no shard, so coverage silently drops | mitigate | `test_every_test_file_is_assigned_to_exactly_one_shard` (Wave 0) with `test_the_partition_check_fires_on_an_unassigned_and_a_doubly_assigned_file` (Wave 0) |
| T-33-02 | Tampering | Manifest lists a renamed or deleted file, or a shard repeats or mis-sorts files | mitigate | same test asserts existence, uniqueness and sortedness; control plants each |
| T-33-03 | Tampering | Disk rule is narrower than pytest's (a nested or `*_test.py` file) | mitigate | `test_the_discovery_rule_matches_the_pytest_configuration` (Wave 0): walk is recursive, matches both default patterns, and asserts the ini options carry no `python_files`/`norecursedirs` |
| T-33-04 | Denial of service | A shard exceeds 60 minutes after later phases add tests | mitigate | `test_every_measured_shard_is_under_the_sixty_minute_ceiling` (Wave 0) reads `seconds`; the phase-close command `json.load(...)['measured'] is True` exits 0. Limit stated: the ceiling is judged on the last measurement, not live |
| T-33-05 | Repudiation | Sharded run is claimed equal to baseline on counts alone | mitigate | `compare` in `scripts/suite_shard_tools.py` and `test_the_run_comparison_reports_a_missing_an_extra_and_a_moved_node_id` (Wave 0); run record carries its output |
| T-33-06 | Tampering | A cut-off or partial output is read as a result | mitigate | `compare` refuses output without the final summary line; named test includes a truncated-output case (Wave 0) |
| T-33-07 | Tampering | Recorded collected counts are stale or invented | mitigate | `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (Wave 0) for sum and floor; the procedure's `--collect-only` node-id partition check, run once, output in the run record. Limit stated: a stale count above the floor is caught only by that recorded check |
| T-33-08 | Tampering | Speed gained by editing pytest configuration | mitigate | `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` (exists); `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` (exists); `git diff --quiet -- pyproject.toml` exits 0 |
| T-33-09 | Tampering | Production code changed to pass | mitigate | `git diff --quiet -- src schemas contracts` exits 0 at phase close |
| T-33-10 | Tampering | Two pytest processes or leftovers corrupt a shard | mitigate | pre-shard command `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 (recorded in the run record per shard); `guard.py` `pytest_running` is an additional, user-level control and is not counted as a repo test |
| T-33-11 | Tampering | A documented shard command carries `-x`, `-k`, `--deselect`, `--ignore`, `--lf` or `--basetemp` | mitigate | `test_the_documented_shard_commands_use_the_bound_interpreter_and_no_selection_flags` (Wave 0) parses the procedure document's fenced commands against a flag allowlist, with a planted-offender control |
| T-33-12 | Elevation of privilege | Bare `python` in the procedure or the dispatch template (T-1-28) | mitigate | same test asserts every interpreter-as-command occurrence in both documents is `./.venv/Scripts/python.exe`, with a planted bare-`python` control |
| T-33-13 | Information disclosure | New files carry credential-shaped text or unreadable bytes | mitigate | `test_no_real_credential_or_key_material_in_the_repository` (exists), run after commit |
| T-33-14 | Tampering | New files break a governance pin (line length, network confinement) | mitigate | `test_no_tracked_python_file_carries_an_over_length_line`, `test_the_gate_surface_and_the_ruff_config_reach_agree`, `test_suite_wide_network_capable_imports_are_confined` (all exist), run after commit; `ruff check` on the two new `.py` files before commit |
| T-33-15 | Tampering | Working tree changes between baseline and shards | mitigate | `git status --porcelain | wc -l` equals the recorded count before each shard and after the last (recorded); `git diff --name-only B S` prints exactly `tests/suite_shards.json` |
| T-33-16 | Tampering | `.gitignore` or `tests/__init__.py` or `conftest.py` added by an executor | mitigate | `git diff --quiet -- .gitignore` exits 0; `test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` (exists) for conftest and `__init__`; the DEMO-1A reconciliation pin (exists) |
| T-33-17 | Repudiation | Dispatch template records or implies a developer ruling | accept | The template holds standing rules only and contains no checkpoint record; CLAUDE.md forbids agent-authored rulings and any such text would be a separate, visible defect. Residual risk accepted |
| T-33-18 | Tampering | Mutation-harness test killed mid-run leaves a mutant | mitigate | after any stop: `git diff --quiet` on the modules named by `tests/test_governance_gate_mutation_kills.py`, recorded as a command with its exit code in the run record |

T-33-10, T-33-15 and T-33-18 are named commands with assertions (CLAUDE.md accepts that form); each must be
executed and its output recorded in the run record, not merely described.

## Sources

### Primary (HIGH confidence)
- `C:\temp\standars\hayes-verify\pyproject.toml`; `tests/test_aa4_suite_lint.py`; `tests/test_aa4_suite_credential_sweep.py`;
  `tests/test_aa4_suite_offline.py`; `tests/test_lint_line_length_regression.py`; `tests/test_demo0_suite_baseline_survival.py`;
  `tests/test_demo1b_phase30_governance.py`; `tests/test_governance_coverage_phase_seven_security.py`;
  `tests/test_demo1a_adoption_manifest.py`; `tests/test_demo1a_reconciliation.py`; `tests/aa4_suite_netblock.py`;
  `tests/test_demo0_runtime_gap_matrix.py`; `src/hayes_verify/demo0_runtime_gap_matrix.py`;
  `src/hayes_verify/demo0_component_discovery.py` (read this session)
- `scripts/claude_hooks/guard.py` (read, not invoked)
- `.venv/Lib/site-packages/_pytest/terminal.py` and `tmpdir.py`, pytest 8.4.2 (read)
- `.planning/phases/32-demo-1-acceptance-certification/32-VERIFICATION.md` (nine ids, baseline line)
- Probe run of `tests/test_contracts.py` (output format confirmed)
- `git diff`, `ls`, `find`, `git check-ignore` runs this session

### Secondary / Tertiary
- None. No web or Context7 lookup was needed; the behaviour was read from the installed pytest source.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, no new dependency, version read from the venv.
- Architecture: HIGH for pins and discovery agreement; MEDIUM for balance and timing (unmeasured).
- Pitfalls: HIGH for repository-specific ones (read from source and memory notes); the skip id is LOW.

**Research date:** 2026-10-04
**Valid until:** any change to `tests/`, `pyproject.toml` or the guard hook invalidates the Pin Matrix; recheck
the file count (178) and the empty `git diff` against `813fffd2a9` at plan time.
