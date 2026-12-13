# Phase 85: Suite Precheck & Code Fixes - Research

**Researched:** 2026-12-12
**Domain:** test/tooling hardening in a protected Python repository (stdlib + pytest 8 + ruff only; no new dependency)
**Confidence:** HIGH for locations, current behaviour and invariants (each probed at HEAD 2d989b2279 in this session);
MEDIUM for fixture routes to the driver's manifest-parse leg and for the `ps -W` port (see Open Questions).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

Copied from `85-CONTEXT.md` § Implementation Decisions. On 2026-12-12 the orchestrator asked every question below
through its own `AskUserQuestion` in the main session. Every answer was the Recommended option, and none was free text.

#### Carried Phase 84 findings (CDFIX-04)
- **D85-01. Fix all 18, RED first.** Each of the 18 findings gets a fix plus a named in-memory plant that is RED
  before the fix and GREEN after it. This is the 84-05/84-06 pattern. There is no sitting, and no finding is accepted
  without a ruling. If a planner or executor finds that a finding cannot be fixed additively, or that the fix needs an
  existing assertion changed, that is a STOP for a developer ruling, never an agent pick. T-84-58 still applies: an
  assertion change needs a ruling.
- **D85-02. The checker findings are fixed in place in Phase 85.** Seven findings are in the checkers
  `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` (DEBT72) and
  `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt` (SIT84): WR-03..07,
  IN-03 and IN-05. Each is fixed additively in its own file, and each fix adds a plant to that file's `--self-test`
  that is RED before the fix. Fixing them in place, rather than in Phase 86 or as successors, is ruled. After the
  edits, `--check-record` over the unchanged ruled records must still print `PROBLEMS 0`. That is
  `.planning/v7.2-RECORD-DEBT-RULINGS.md`, and `84-SITTING-RULINGS.md` with `84-SITTING-PACKET.md`. Git history keeps
  the bytes Phase 84 was judged by (93e438c85c and earlier). The new self-test totals (above 24 and 39) are
  pre-registered in each plan.
- **D85-03. A new requirement CDFIX-04 tracks the 18.** It is added by hand to `.planning/REQUIREMENTS.md` (§ CDFIX
  and the traceability table, Phase 85, Pending) and to ROADMAP § Phase 85 (the Requirements line and a fifth success
  criterion), listing the 18 ids. A SUMMARY that fixes some of them uses `requirements-completed: [CDFIX-04]` only in
  the plan that finishes the last one. Earlier plans use `requirements-contributed: [CDFIX-04]` (D84-01).
- **D85-04. The Phase 86 disposition table holds 50 rows (32 + 18).** It follows Q6 ("every item disposed"). The
  ROADMAP Phase 86 SC3 figure `ROWS 32` and CDEND-03's wording become `ROWS 50`, by hand, at the same time as D85-03.
  Phase 86 plans the table rows; Phase 85 only records each finding's fixing commit and named plant in its SUMMARYs.

#### Driver exit codes (CDFIX-03)
- **D85-05. One new code per stage, 7 to 10.** A failure of `resolve()` returns 7, `listing()` returns 8,
  `build_inputs()` returns 9, and the manifest `json.loads` (with its `retained_set_sha256` read) returns 10. The
  existing codes 0 and 2-6 keep their meaning, and no existing leg's expected code changes.
- **D85-06. The output is the `_error_entry` line.** Each failure prints `error <stage> <ExcType>: <msg>` through the
  existing `_error_entry` helper, as the deliver path does: a hit, never a traceback (D82-02). Each leg asserts the
  exit code and the stage token.
- **D85-07. A per-stage guard, and nothing written.** Each call is wrapped where it stands. A failure returns before
  render or deliver. Each leg runs over a fixture store and asserts that the output directory is still empty or absent
  afterwards.

#### Read-model refusals (CDFIX-02)
- **D85-08. Reuse `READ_RECORDS_UNREADABLE`.** The missing-key checks extend `_records_shape_problem`, and each
  missing key gets its own fixed detail with no path in the message (CR81/GI-01 pattern). No new refusal code enters
  the vocabulary.
- **D85-09. Deep nesting in the consumption record is treated like non-JSON bytes.** `_parse_consumption` catches
  `(ValueError, RecursionError)` and passes the bytes on, so deep nesting gives the same "case b" outcome as unreadable
  bytes. This mirrors `_loads` (CR81-WR-01).
- **D85-10. Five plants, in memory.** The plants are `manifest_sha256`, `package_sha256`, `terminal_state`,
  `control_id` and deep nesting. `control_id` has two legs, the accounting row and the package row, in one
  parametrised test. All are built from the existing fixture builders in memory, and each is RED first by its own
  assertion, never by ImportError or KeyError collection. `tests/test_demo5_purity.py` stays green.

#### AUD71-5 and the scripts (CDFIX-01)
- **D85-11. Unlink in a `finally`.** The AUD71-5 test keeps every existing assertion and removes each link it made in
  a try/finally, so no link dangles even when an assertion fails. A new named test fails if a dangling link remains
  under that test's `tmp_path` after it runs. It is RED first against the unfixed test. Any `.unlink()` form must pass
  the consumption-record sweep (`tests/test_demo1b_consumption_record.py`).
- **D85-12. Port both scripts to Python.** `scripts/` gains a dangling walk that prints `DANGLING <n>`, and a shard
  precheck that takes the frozen sha and N0 as arguments, prints the `CHECK ...` lines and ends `PRECHECK_OK` or
  `PRECHECK_FAIL <what>`. The precheck runs from the repository root, with no hard-coded `cd`. Both run via
  `./.venv/Scripts/python.exe`, are ruff-clean, and stay inside the line-length regression gate. The suggested names
  `scripts/suite_dangling_walk.py` and `scripts/suite_precheck.py` are not binding. Phase 86's end suite uses them.
- **D85-13. Both scripts are tested over fixture trees.** One test file, assigned to a shard, contains both. The walk
  is shown to count a planted dangling link. The precheck is shown failing on a wrong-head and a porcelain-mismatch
  fixture through an injected runner, with no real git mutation and no real process kill.

### Claude's Discretion
- Plan order and wave shape. A suggestion: CDFIX-01 first, because it unblocks Phase 86's precheck; then CDFIX-02 and
  CDFIX-03; then CDFIX-04, grouped by file (the recurrence test, DEBT72, SIT84).
- The exact fixed detail strings, test names and script names.
- How the precheck counts venv Python processes in a way that can be tested (an injected runner).

### Deferred Ideas (OUT OF SCOPE)
None. The discussion stayed within the phase scope. The changes to ROWS 50 (D85-04) and to CDFIX-04 (D85-03) were
ruled here and are applied by hand at this context commit.

Not in this phase (CONTEXT § Phase Boundary): the CHECK83 and ENDCHK successors (Phase 86); any governed suite run
(v7.2 Q5: the end suite only, in Phase 86); the real-render pin
`tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` (only the end suite confirms it,
D78-10); any edit to `CLAUDE.md`, `.gitignore` or `pyproject.toml`, and any new or renamed `run_service_*` module
(ROADMAP SC4); any edit to a Phase 84 record (SUMMARY, VALIDATION, VERIFICATION, REVIEW, sitting record, packet, REC72
or the rulings files). Only the two checkers DEBT72 and SIT84 are edited, under D85-02.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CDFIX-01 | AUD71-5 test stops leaving dangling links; the dangling walk and the shard precheck become committed scripts under `scripts/` | § CDFIX-01: exact test lines (`tests/test_v67_consumption_record.py:143-176`), the two scratch originals read in full, the sweep rules that bind the `.unlink()` form, the venv-launcher self-count trap in the `ps -W` port, shard-1 assignment recipe |
| CDFIX-02 | Read model refuses a terminal missing `manifest_sha256`/`package_sha256`/`terminal_state` and a row missing `control_id` with a coded refusal; consumption nested past recursion limit does not escape | § CDFIX-02: all six failures reproduced in this session (5 x `KeyError`, 2 x `RecursionError`); fix shape in `_records_shape_problem` and `_parse_consumption`; the `_source_strings()` literal-detail trap |
| CDFIX-03 | `main` in `scripts/demo5_real_render.py` returns a tested exit code on resolve, listing, input-build and manifest-parse errors | § CDFIX-03: every unguarded call site with line numbers, the codes 7-10 map, fixture routes per leg, the `_error_entry` `<msg>` conflict |
| CDFIX-04 | The 18 carried Phase 84 review findings are fixed, each with a named in-memory plant RED first; DEBT72 and SIT84 `--check-record` still `PROBLEMS 0` | § CDFIX-04: one row per finding with current line, behaviour, RED plant, fix shape, regression risk; baselines measured (SIT84 39/39, DEBT72 24/24, both `PROBLEMS 0`) |
</phase_requirements>

## Summary

Phase 85 is four independent, file-disjoint pieces of hardening work, and nothing in it needs a new package. Every
location and every "current behaviour" claim below was read or reproduced at HEAD 2d989b2279 in this session. The
read-model plants were reproduced against real fixture runs (`terminal` minus each of the three keys, an accounting
row and a package row minus `control_id`: all five give an uncoded `KeyError`; a 200000-deep and a 100000-deep closed
consumption record give an uncoded `RecursionError`). The two checkers were run at HEAD: SIT84 `--self-test`
`39/39`, `--check-record` `PROBLEMS 0`; DEBT72 `--self-test` `24/24`, `--check-record` `PROBLEMS 0`.

Three things decide whether the plan succeeds. First, **RED must be an assertion**, and several of the 18 findings
(IN-01, CR84G2-WR-01, WR-07, IN-05, IN-04, CR84G2-WR-03) name a helper that does not exist yet, so a naive "write the
test first" gives an AttributeError, which D85 forbids as RED. The fix is the extract-then-plant order (behaviour-
preserving seam first, plant second, fix third) described in Architecture Patterns. Second, **the precheck port has a
self-count trap**: the venv `python.exe` is a launcher whose command line contains `venv`, so a Python process running
the precheck is itself matched by the `ps -W | grep venv | grep python` rule and would fail its own `CHECK venv 0`;
the port must exclude `os.getppid()` (verified: the launcher WINPID equals `os.getppid()` and the interpreter's own
`os.getpid()` is the base-Python child, which does not match). Third, **the recurrence test judges Phase 85's own
records at HEAD**, so any rule tightened by WR-02 (no `partial` / `not complete` / extra `requirements*` keys in
SUMMARY frontmatter) constrains how every Phase 85 SUMMARY is written, including ones committed before the rule lands.

**Primary recommendation:** run the phase as seven sequential-by-pytest plans (one pytest process at a time is
enforced): 85-01 CDFIX-01, 85-02 CDFIX-02, 85-03 CDFIX-03, 85-04 DEBT72 and 85-05 SIT84 (parallel, no pytest), 85-06
and 85-07 the recurrence test (same file, sequential), 85-08 shard bookkeeping; each plan commits explicit paths only,
and only the plan that finishes the last of the 18 findings writes `requirements-completed: [CDFIX-04]`.

## Project Constraints (from ./CLAUDE.md)

- **Threat models name their enforcement.** Every `mitigate` row in a plan's `<threat_model>` names an executable
  check (test function name, schema constraint, or a command with its assertion) that already exists or that a task
  in the same plan creates (and the cell says which task); otherwise the row is `accept` with a rationale. A
  `checkpoint:human-verify` is never agent-authored and never auto-approvable. The plan-checker treats a `mitigate`
  row with no named check as an issue and must audit every row, not a sample (project memory: threat audits parse the
  LAST `<threat_model>` block and exclude the block from its own scan).
- **Interpreter binding (T-1-28).** Always `./.venv/Scripts/python.exe`; never bare `python`, `pytest` or `ruff`. A
  PreToolUse guard denies it (it also fired in this session on a one-liner containing the bare word). Substitute the
  bound interpreter in any command the workflow hands over.
- **Protected worktree (T-1-11).** Never `git clean`, `git reset`, `git stash`, `git checkout --`; never
  `ruff check --fix` or repo-wide `ruff check src tests`. Lint only the files a task edits. Commit explicit paths only.
- **Scope.** No live run, evidence acquisition, persistence, GitHub App use, dispatch, push, merge or activation. All
  success criteria are checkable by fixture test, code inspection or written record. (The v7.1/v7.2 amendments in
  CLAUDE.md bind nothing in this phase beyond "fixture-only".)
- **Phase-specific (CONTEXT/ROADMAP SC4):** no `CLAUDE.md`, `.gitignore` or `pyproject.toml` edit; no new or renamed
  `run_service_*` module; every new test file assigned to a shard; no `--basetemp` flag (pyproject owns it).
- **Workflow guard (from the orchestrator brief).** A hook denies Bash text containing `gsd-sdk`/`gsd-tools` with
  `state.`/`roadmap.`/`requirements.`/`phase` verbs; planning files are read with Read/Grep and tracking files
  (ROADMAP CRLF, REQUIREMENTS and STATE LF) are edited by hand with byte-safe scripts by the orchestrator, never by a
  plan task.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Dangling-link cleanup in the AUD71-5 test | Test layer (`tests/test_v67_consumption_record.py`) | pytest basetemp (`.pytest-temp`, pyproject-owned) | Config cannot fix it (`--basetemp` pinned, `git diff --quiet -- pyproject.toml` is part of the precheck); the test owns the links it makes |
| Dangling walk and shard precheck | Operator scripts (`scripts/`) | Test layer proves them over fixture trees | Phase 86 runs them from the repo root through the bound interpreter; tests inject a runner so no git mutation or process kill occurs |
| Coded refusals for malformed run records | Library (`src/hayes_verify/demo5_read_model.py`) | Test layer (`tests/test_demo5_read_model.py`) | Pure function of bytes; no new import (purity pins) and no new refusal code |
| Fail-closed exit codes | Operator script (`scripts/demo5_real_render.py` `main`) | Test layer over fixture stores | The driver is the only caller of `resolve`, `listing`, `build_inputs`, manifest parse |
| Record-rule recurrence check | Test layer (`tests/test_planning_record_frontmatter.py`) | Git history (committed blobs only) | Judges committed history at HEAD, never the working tree |
| Record checkers | Planning-side `.py.txt` scripts (DEBT72, SIT84) | Their own `--self-test` | `.py` under `.planning/` breaks the lint gate; checkers stay `.py.txt` and are run as scripts |
| Shard bookkeeping | `tests/suite_shards.json`, `tests/suite_estimates.json` | `test_suite_shard_partition.py` | New test files must be assigned; counts must stay at or above the AST floor |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python (venv) | 3.12.10 [VERIFIED: `./.venv/Scripts/python.exe --version`] | Interpreter for scripts, tests, checkers | Repo-bound interpreter (T-1-28); `os.path.isjunction` exists in 3.12 |
| pytest | `>=8,<9` [CITED: pyproject.toml:18] | Test runner | Existing; `addopts = "--basetemp=.pytest-temp"` [CITED: pyproject.toml:28] |
| ruff | repo-configured, `line-length = 100`, `extend-select = ["E501"]` [CITED: pyproject.toml:30-33] | Lint of the files a task edits | Lint contract is ruff plus the line-length regression gate |
| stdlib only: `os`, `subprocess`, `json`, `re`, `datetime`, `pathlib`, `runpy`, `argparse` | 3.12 | Scripts and checkers | Checkers are "Standard library only"; scripts must not widen the driver import allowlist |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `jsonschema` | already in `demo5_read_model` closure [VERIFIED: demo5_read_model.py:101] | Results schema | Unchanged; no new import may enter `demo5_read_model` (CLOSURE_PINS in `tests/test_demo5_purity.py:107`) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Shell `ps -W` for the venv-process count | PowerShell `Get-CimInstance Win32_Process` | CONTEXT D85-12 says "port"; project memory records `ps -W` as the working form. WMI route avoids needing MSYS `ps` on PATH but is a new mechanism; keep `ps -W`, fail closed when `ps` is missing |
| New refusal code for the missing keys | Reuse `READ_RECORDS_UNREADABLE` | Locked by D85-08 |

**Installation:** none. **Version verification:** no package is added; the Python and pytest pins above are read from
the repository.

## Package Legitimacy Audit

No external package is installed or recommended by this phase (stdlib, pytest, ruff and jsonschema are existing
repository dependencies). slopcheck was not run because there is nothing to check.

| Package | Registry | Age | Downloads | Source Repo | slopcheck | Disposition |
|---------|----------|-----|-----------|-------------|-----------|-------------|
| (none) | - | - | - | - | n/a | No install |

**Packages removed due to slopcheck [SLOP] verdict:** none
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
                     Phase 85 (file-disjoint work, serialised by the one-pytest rule)

 CDFIX-01  tests/test_v67_consumption_record.py::AUD71-5 test ──try/finally unlink──> no dangling link in tmp_path
              │  new named test calls the AUD71-5 test over tmp_path/inner, walks inner, asserts 0
              │  (walk = runpy of scripts/suite_dangling_walk.py, the same code Phase 86 runs)
              └─> scripts/suite_dangling_walk.py  -> prints "DANGLING <n>"
              └─> scripts/suite_precheck.py <frozen sha> <N0>
                       runner(git rev-parse HEAD) -> CHECK head
                       runner(ps -W) minus own pids -> CHECK venv
                       runner(git status --porcelain) -> CHECK porcelain
                       runner(git diff --quiet ...) -> CHECK diff
                       Path.exists x3 -> CHECK conftest
                       walk(.pytest-temp) -> CHECK dangling DANGLING <n>
                       -> PRECHECK_OK | PRECHECK_FAIL <what>     (stops at the first failure)
              new test file (shard-1) drives both with fixture trees + an injected runner

 CDFIX-02  build_results(bytes...) -> _loads (already RecursionError-safe)
                                   -> _parse_consumption  [add RecursionError -> case b]
                                   -> _records_shape_problem [add 5 fixed details] -> ReadModelRefused(READ_RECORDS_UNREADABLE)
                                   -> _check_binding (now cannot KeyError on those keys)

 CDFIX-03  main(): shadow_problems / output_overlap_problems (resolve) -> 7
                   listing() x4                                        -> 8
                   build_inputs()                                      -> 9
                   json.loads(manifest)["retained_set_sha256"]         -> 10
                   (then render_checked -> summary -> deliver, unchanged, codes 0,2-6)
                   each failure: print("error " + _error_entry(stage, exc)); return before render/deliver

 CDFIX-04  committed blobs -> tests/test_planning_record_frontmatter.py (11 findings: rules + floor test)
           DEBT72 .py.txt (WR-05,06,07 + IN-05 half)     SIT84 .py.txt (WR-03,04, IN-03 + IN-05 half)
           each checker gains self-test plants; --check-record over the unchanged ruled records stays PROBLEMS 0
```

### Recommended Project Structure
```
scripts/
├── suite_dangling_walk.py      # new: prints DANGLING <n>; function dangling_count(root) for tests
└── suite_precheck.py           # new: main(argv, runner=..., own_pids=...) -> PRECHECK_OK | PRECHECK_FAIL <what>
tests/
├── test_suite_precheck_scripts.py   # new (name not binding), assigned to shard-1; both scripts over fixture trees
├── test_v67_consumption_record.py   # edited: AUD71-5 try/finally + one new named test (shard-6, already assigned)
├── test_demo5_read_model.py         # edited: new plants (shard-1)
├── test_demo5_real_render_driver.py # edited: four new legs (shard-1)
├── test_planning_record_frontmatter.py  # edited: 11 findings (shard-1)
├── suite_shards.json / suite_estimates.json  # edited by ONE plan each wave (see waves)
src/hayes_verify/demo5_read_model.py       # edited: _records_shape_problem, _parse_consumption
scripts/demo5_real_render.py               # edited: main
.planning/v7.2-RECORD-DEBT-CHECK.py.txt    # edited in place (D85-02)
.planning/phases/84-.../84-SITTING-CHECK.py.txt  # edited in place (D85-02)
```

### Pattern 1: RED by assertion, never by a missing name (extract-then-plant)
**What:** A RED is the plant's own `AssertionError` (or, for the `.py.txt` checkers, a `FAIL <case>: got [...] want
[...]` line with zero tracebacks), recorded verbatim. If the plant needs a helper that does not exist yet, the
helper's call would fail with `AttributeError`/`ImportError`/`NameError`, which D85 and T-84-60 forbid as RED.
**When to use:** IN-01, CR84G2-WR-01 (a shared `_parse` seam), CR84G2-WR-03 (`floor_counts`), IN-04
(`coarse_scope_counts(paths)`), WR-07 (a `v71_files(head)` seam), CR84G-IN-01.
**Order inside one plan:** (1) behaviour-preserving extraction commit (the helper exists and returns exactly what the
old inline code did; the whole file stays green); (2) add the plants, run, record the RED (AssertionError listing the
missed plants), commit the RED evidence in the SUMMARY; (3) the fix; (4) rerun, record GREEN. Where the plant can call
only existing entry points (`judge`, `rule_*`, `record_problems`, `compare`, `main`), skip step 1.
**For a plant that makes today's code raise** (IN-01 `ValueError`, CR84G2-WR-01 `OverflowError`): wrap the call in
the plant loop (`try: ... except (ValueError, OverflowError) as exc: missed.append(f"{label}: {type(exc).__name__}")`)
so the RED surfaces as `assert missed == []` failing with the label, not as a raw exception.
**For a test-gap finding** (CR84G2-WR-02, CR84G2-WR-03, CR84G-IN-01): there is no defect in code to be RED against;
the RED is a **mutant that the new plant must catch**. Inject the mutant in memory through a parameter, never through
monkeypatch of module globals or any on-disk change (see Pattern 2). State this explicitly in the plan so the
verifier reads "mutant survives without the plant, dies with it" as the RED and not as a missing RED.

### Pattern 2: in-memory disarm legs by parameter injection
**What:** The recurrence test already passes rules as a tuple (`judge(..., rules=...)`, `_without(rules, id)`) so a
leg drops or swaps one rule without patching anything. Extend the same idea: give `rule_inst_a` a keyword
`midnight=is_midnight` and run the mutant as `("inst_a", functools.partial(rule_inst_a, midnight=utc_only))`.
**Why:** CONTEXT: no `monkeypatch`, `sys.modules`, `importlib` or `exec` in a test file's text, and the classifier
denies on-disk disarm legs. (Files that already take the `monkeypatch` fixture as a *parameter*,
`test_demo5_read_model.py` and `test_demo5_real_render_driver.py`, may keep using it as a parameter; rule (u) in
`tests/test_demo1b_consumption_record.py:924-925` bans only rebinding `monkeypatch` by any other means, so
`with pytest.MonkeyPatch.context() as monkeypatch:` is a red.)

### Pattern 3: checker RED via the existing entry points
The `.py.txt` checkers print `FAIL <name>: got ... want ...` per case and `SELF-TEST n/m`. A RED is a new case whose
`got` differs from `want` against the unfixed code, with `grep -c Traceback` = 0 on the RED output (the T-84-60
verify). Call only existing functions (`record_problems`, `packet_problems`, `compare`, `measure`, `main`). `main`
is a stable seam for IN-05: against the unfixed checker `main([... "--rev", sha])` prints the usage line and returns
2, which is a clean value mismatch, not a traceback.

### Anti-Patterns to Avoid
- **Substituting an ImportError, NameError, AttributeError or KeyError for RED.** Executors have done this before
  (project memory). The plan must make "RED is the plant's AssertionError, recorded verbatim" a hard acceptance line.
- **On-disk disarm legs** (editing a source file to break it, then restoring). The classifier denies them; also a
  killed run leaves the mutant behind (project memory: mutation harness).
- **Editing an existing assertion** (T-84-58): needs a ruling. Verify with
  `git diff -U0 <BASE> HEAD -- <file> | grep -cE '^-\s*assert'` printing `0`.
- **Fixing a Phase 84 record.** SUMMARY, VALIDATION, VERIFICATION, REVIEW, sitting record, packet, REC72 and the
  rulings files are frozen; verify `git diff --quiet <BASE> HEAD -- <those paths>` exits 0.
- **Running pytest concurrently** (guard enforces one; fixed basetemp collides across sessions) or the full suite.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Finding dangling links | A second walk inside the test | `scripts/suite_dangling_walk.py` loaded with `runpy.run_path` (the pattern `tests/test_demo5_real_render_driver.py:43` uses) | One definition of "dangling" for the test, the precheck and Phase 86; `os.path.islink`/`isjunction` plus `not os.path.exists`, `followlinks=False` |
| Shard assignment of the new test file | A re-shard or `assign` run | Insert into shard-1's sorted `files` list by hand, add an estimates row from the file's own single-file run | SUITE-SHARD-PROCEDURE.md "A new test file between measurements": lowest recorded seconds wins (shard-1 545.67 s vs 923-3585 s elsewhere) and shard-1 has room (recorded 321 vs AST floor 262). A re-shard without a measurement turns the suite red (research trap 5) |
| Refusal vocabulary | A new code for missing keys | `READ_RECORDS_UNREADABLE` with literal fixed details | D85-08; vocabulary is pinned |
| JSON depth handling | Manual depth counter | `except (ValueError, RecursionError)` | Mirrors `_loads` (CR81-WR-01) |
| Path-safe error text | Formatting `str(exc)` | `_error_entry(stage, exc)` (step + class name only) | D82-02: stdout carries step and class names, never a path or value |
| Overflow-safe UTC-midnight test | `moment.astimezone(UTC)` | `(moment - EPOCH) % timedelta(days=1) == timedelta(0)` on aware datetimes | Aware subtraction does not build a UTC datetime, so year 1 and year 9999 values cannot overflow (CR84G2-WR-01 fix as reviewed) |
| Reading a record at a commit in the checkers | A new git wrapper | The checkers' existing `git(...)`/`blobs(...)` helpers (`git cat-file --batch`) | DEBT72 `blobs()` already returns text at `(rev, path)`; SIT84 can use `git cat-file blob rev:path` through its own subprocess call |

**Key insight:** every fix here is a seam plus a plant; none needs a new mechanism. The risk is not the fix, it is the
invariants around it (sweeps, pins, byte-equality of the ruled records, the one-pytest rule).

## CDFIX-01: AUD71-5, the walk and the precheck

### Current behaviour
`tests/test_v67_consumption_record.py:143-176` (function
`test_the_close_marker_and_record_checks_see_files_and_dangling_links(tmp_path)`) builds three repositories
`link0..link2` under `tmp_path`, and in each calls `path.symlink_to(nowhere)` where `nowhere = tmp_path / "nowhere"`
never exists. `len(MARKER_RELATIVE_PATHS) == 2` plus the record path give **3 dangling links** that are never
removed. On `OSError` the test `pytest.skip`s (`:171-174`), so on a machine that cannot symlink there is nothing to
leave. The links persist under `.pytest-temp` (pyproject `addopts = "--basetemp=.pytest-temp"`, gitignored by
`.gitignore:9`); the shard procedure (`SUITE-SHARD-PROCEDURE.md:44`) and research trap 10 show configuration cannot
fix this. HEAD state now: the committed-scratch walk prints `DANGLING 0` (measured), so there is no residue today.

### Fix shape (D85-11)
Keep every existing assertion and its order. Collect each created link in a list and `unlink()` it in a `finally`
wrapped around the loop body that created it, so an assertion failure still cleans up. Do not rename the function
(`tests/test_suite_shard_completeness.py` has a standing `removed_tests` check over every `.py` under `tests/` and
`scripts/` against the opening commit: a removed top-level `def test_*` is red).

**Sweep compatibility (verified by reading the rules):** the demo1b sweep
(`tests/test_demo1b_consumption_record.py:1197` `test_no_test_writes_the_real_consumption_record`, rules (a)-(x))
fires on `.unlink()` only where the receiver derives from a `demo1b_run` real-path attribute (rules (e), (f), (j),
(o), (p), (s), (x) at `:1230-1555`); a local `path.unlink()` on a `tmp_path`-built path matches none. It also bans
rebinding `_state_of`/`_tree_state`/`monkeypatch` (`:924-925`), a string constant containing the run module's name
outside its five home files (`_MODULE_NAME_HOMES`, `:913`), and any record/marker fragment string at large (`(x)`).
The v67 sweep in the same file skips its own home (`SWEEP_HOME`, `:566`, `:718`), so it does not see this edit, but
`test_no_test_writes_the_real_consumption_record` does. It is in the verify set by ROADMAP SC1.

### The new named test (D85-11) and its RED
Name suggestion: `test_the_aud71_5_test_leaves_no_dangling_link` in the same file.
```
def test_the_aud71_5_test_leaves_no_dangling_link(tmp_path):
    walk = runpy.run_path(str(SCRIPTS / "suite_dangling_walk.py"))["dangling_count"]
    inner = tmp_path / "aud71-5"
    inner.mkdir()
    try:
        test_the_close_marker_and_record_checks_see_files_and_dangling_links(inner)   # direct call
        assert walk(inner) == 0
    finally:
        <unlink every dangling link found under inner>   # so a RED run does not pollute .pytest-temp
```
- Against the unfixed test this asserts `3 == 0` (an AssertionError, a value mismatch). The `finally` is mandatory:
  without it the RED run itself leaves three dangling links in `.pytest-temp`, which fails the next session's
  precheck and, per project memory, breaks whole-repo walkers (six tests failed once from a dangling `.pytest-temp`
  junction). There is no sanctioned deletion path otherwise (`git clean` is banned and the walk "deletes nothing").
- A `pytest.skip` from the inner call (no symlink privilege) skips the new test too; that is correct and consistent.
- Order inside the plan: (1) scripts + their fixture-tree tests (GREEN), (2) the new named test, run once, record the
  RED, (3) the try/finally fix, rerun GREEN, (4) the walk after the run prints `DANGLING 0`.

### The two scripts (read from the scratch originals)
`C:/temp/v71-p83/83-dangling.py`: `os.walk(".pytest-temp")` when the root `lexists`; counts every entry of
`dirs + files` for which `islink or isjunction` and `not exists`; also counts the root itself when it is a dangling
link/junction; prints `DANGLING <n>`; deletes nothing. Port with a function `dangling_count(root) -> int` and a
`main` taking an optional root, defaulting to `<repo root>/.pytest-temp` where repo root is derived from `__file__`
(`Path(__file__).resolve().parents[1]`), never from the process cwd.

`C:/temp/v71-p83/83-precheck.sh <FROZEN sha> <N0>`, stop at the first failure, in this order, printing these exact
lines (keep them byte-identical: Phase 86's pre-registration checker may read them):

| # | Output line | Pass condition | Fail text |
|---|-------------|----------------|-----------|
| 1 | `CHECK head <sha>` | `git rev-parse HEAD` == FROZEN | `PRECHECK_FAIL head` |
| 2 | `CHECK venv <n>` | count of `ps -W` lines containing `venv` and `python` (case-insensitive) == 0 | `PRECHECK_FAIL venv` |
| 3 | `CHECK porcelain <n>` | line count of `git status --porcelain` == N0 | `PRECHECK_FAIL porcelain` |
| 4 | `CHECK diff <rc>` | `git diff --quiet -- pyproject.toml src schemas contracts .gitignore .planning/STATE.md` exits 0 | `PRECHECK_FAIL diff` |
| 5 | `CHECK conftest <n>` | none of `conftest.py`, `tests/conftest.py`, `tests/__init__.py` exists | `PRECHECK_FAIL conftest` |
| 6 | `CHECK dangling DANGLING <n>` | walk prints `DANGLING 0` | `PRECHECK_FAIL dangling` |
| end | `PRECHECK_OK` | all six passed | exit 0 (fail: exit 1) |

Note the scratch pathspec in #4 includes `.planning/STATE.md`; `SUITE-SHARD-PROCEDURE.md:36-44` lists the same
command without it. The original is the committed Phase 83 form, so port the scratch list verbatim (see Open
Question 3).

### The venv-launcher self-count trap (verified in this session)
Probe: `./.venv/Scripts/python.exe` printed `os.getpid()=11216`, `os.getppid()=84004`,
`sys.executable=...\.venv\Scripts\python.exe`, `sys.base_prefix=...\Python312`. `ps -W` listed exactly one line
matching `venv`+`python`, with **WINPID 84004**, i.e. the venv launcher (the parent), not the interpreter (the base
Python child, 11216, whose path contains no `venv`). `ps -W` columns are `PID PPID PGID WINPID TTY UID STIME COMMAND`.
So a Python precheck run through `./.venv/Scripts/python.exe` would see `CHECK venv 1` and print
`PRECHECK_FAIL venv` on every run. The port must drop lines whose WINPID is in `{os.getpid(), os.getppid()}`, take
those pids as an injectable argument (`own_pids=`), and be tested with canned `ps -W` text containing a foreign venv
python line (count 1, fail) and only the own launcher line (count 0, pass). The shell original did not have the
problem because its own process was not a venv python.
If `ps` is not on PATH (for example launched from PowerShell without Git's `usr/bin`), `subprocess` raises
`FileNotFoundError`: catch it and print `PRECHECK_FAIL venv` rather than crashing (fail closed).

### Injected runner shape (D85-13)
`run(argv: Sequence[str]) -> tuple[int, str]` (return code, stdout), default `subprocess.run(argv, cwd=REPO_ROOT,
capture_output=True, text=True, check=False)`, argument list only (no shell). Tests pass a dict-backed fake keyed on
`argv[:2]`. Wrong-head fixture: fake `rev-parse` returns a different sha, assert output ends `PRECHECK_FAIL head`
and that the fake saw no `git status` call (stops at first failure). Porcelain-mismatch fixture: head matches,
`venv` clean, porcelain count != N0, assert `PRECHECK_FAIL porcelain`. Also: clean path ends `PRECHECK_OK` over a
fixture tree with no `.pytest-temp` dangling links; a planted dangling link under a fixture `.pytest-temp` gives
`PRECHECK_FAIL dangling`. The walk test plants a link with `Path.symlink_to` and must `pytest.skip` on `OSError`
exactly as the AUD71-5 test does.

### Shard and gate bookkeeping for the new files
- New test file goes to **shard-1**: insert its path in sorted position in `tests/suite_shards.json` shard-1
  `files`, add its n to shard-1 `collected` and to `unsharded_collected`, and add an estimates row
  `{path, seconds, summary_line: "<n> passed in <s>s"}` from one single-file run (the summary line must end
  ` in <seconds>s` with the same number and no `(0:00:12)` clock suffix: `tests/test_suite_shard_six_tools.py:355-369`).
  Precedent commits: `30a6c959fa`, `7a62d306bf`. Shard-1 recorded 321 vs AST floor 262 (59 spare), so the floor holds.
- `tests/test_suite_shard_partition.py` discovers test files **from disk**, so a new test file must be assigned in the
  same commit that introduces it or that test is red in between.
- The line-length gate `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree`
  counts E501 over **tracked** `scripts/*.py` and pins the total; a committed new script with a line over 100 columns
  (other than a single unsplittable token) turns it red. New `tests/*.py` fall under the gated surface instead. Run
  `./.venv/Scripts/python.exe -m ruff check <only the edited files>` and then the gate after the files are tracked.
- Run the D5GOV-01 four after adding the files: `test_suite_shard_partition.py`, `test_run_service_pins.py`,
  `test_run_service_crash_matrix.py` (264 s: background it, once), `test_demo0_component_discovery.py` (a new
  `scripts/` module could in principle reclassify discovery tokens, project memory "Phase 15 collision"; neither
  `test_demo1a_profile_boundaries.py` nor the discovery test names `scripts/` today, so the risk is low).

## CDFIX-02: coded refusals in `demo5_read_model`

### Current behaviour (reproduced at HEAD with a real `plain_run`/`retained_run`)
| Plant | Where it raises | Observed |
|-------|-----------------|----------|
| terminal minus `manifest_sha256` | `_check_binding` `demo5_read_model.py:258` | `KeyError: 'manifest_sha256'` |
| terminal minus `package_sha256` | `:263` | `KeyError: 'package_sha256'` |
| terminal minus `terminal_state` | `:267` | `KeyError: 'terminal_state'` |
| an accounting row minus `control_id` | `:276` (also `:543`, `:551`) | `KeyError: 'control_id'` |
| a package control minus `control_id` (SEALED run) | `:278`, `:285` (also `:547`) | `KeyError: 'control_id'` |
| consumption `b"["*200000` and `b"["*100000+b"]"*100000` | `_parse_consumption` `:230` (catches only `ValueError`) | `RecursionError: maximum recursion depth exceeded while decoding a JSON array` |

### Fix shape
1. In `_records_shape_problem` (`:178-208`), after the existing terminal check (`:191-196`), add one `if` per missing
   key returning a **distinct literal** detail, for example `"the terminal record lacks manifest_sha256"`,
   `"... package_sha256"`, `"... terminal_state"`, and for `control_id`: `"an accounting row lacks control_id"` and
   `"a package control lacks control_id"` (the package leg only when `package is not None`). It runs before
   `_check_binding`, so the KeyErrors become unreachable.
2. `_parse_consumption` (`:225-232`): `except (ValueError, RecursionError): return consumption`.
3. No import, no new constant, no new code. `CLOSURE_PINS` (`tests/test_demo5_purity.py:107`) stays green;
   `tests/test_demo1a_profile_boundaries.py` names the module only in a file-name list (`:588-602`, `:1536-1577`),
   not its content, so it is unaffected unless a file is added under `src/`.

### Plants (D85-10), in `tests/test_demo5_read_model.py`
Use the existing builders: `plain`/`retained_replay` fixtures, `_dumps`, `_rebound`, `_build`, `_raised_by`,
`_code_of`. One new parametrised test (five ids; `control_id` as two legs) shaped like `:1481-1491`
(`test_malformed_inputs_refuse_with_a_code`): `assert type(raised) is read_model.ReadModelRefused, (plant,
repr(raised))` makes the RED an AssertionError carrying `KeyError(...)` in its message, `raised.code ==
"READ_RECORDS_UNREADABLE"`, and `str(raised)[len(UNREADABLE_PREFIX):] in _source_strings()`. **That last assertion is a
trap: `_source_strings()` (`:1434`) is the set of `ast.Constant` strings in the read-model source, so each detail must
be a literal string constant (adjacent literals concatenate into one Constant; an f-string is a `JoinedStr` and fails).**
Deep nesting is its own test: build `retained_replay` with `consumption=b"[" * 200000`, use a non-raising
`_outcome`-style helper (not `_raised_by`, which fails with "DID NOT RAISE" after the fix) and assert it is not an
exception and its `run["run_label"] == outputs["retained"]["run"]["run_label"]` (case b, `RUN_CASE_UNMATCHED`). Add
an in-memory disarm leg in the existing style (`test_a_deeply_nested_run_record_is_refused_unreadable`
`:1656-1673`): with `_parse_consumption` swapped for the old `except ValueError` form the outcome is `RecursionError`,
restored it is the unmatched label. Each key plant also gets a disarm leg by swapping `_records_shape_problem` for a
no-op stand-in expecting `KeyError` (the `no_shape_problem` shape at `:1500`).

### Other uncoded KeyErrors that remain (not in scope)
`terminal["reason_code"]`, `["stopped_at"]`, `["cause_code"]`, `["known_limitations"]`, an accounting row's
`accounting_state`/`outcome`/`unresolved_condition`/`reason_code`, a package control's `evaluator_output` and
`cited_records`, and `package["fixture_statement"]` still raise uncoded `KeyError`. CDFIX-02 names only four keys; do
not widen it (D85 is binding), but record the residue in the SUMMARY so Phase 86's disposition does not claim the read
model is fully shape-checked.

### Real-render pin
New checks test presence of keys the real records carry, so the real render's bytes cannot change; only the end
suite confirms it (D78-10, and `test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` stays out
of every Phase 85 verify set).

## CDFIX-03: fail-closed `main` in `scripts/demo5_real_render.py`

### Current unguarded call sites (`main`, `:518-584`)
| Stage | Call | Lines | Raises today |
|-------|------|-------|--------------|
| resolve | `shadow_problems(module_file, REPO_ROOT)` (calls `Path.resolve`, `:455-456`) and `output_overlap_problems(output_dir, roots)` (calls `Path.resolve`, `:470-471`) | `:538`, `:545` | `OSError`/`RuntimeError`: traceback |
| listing | `listing(store_root)`, `listing(retained_parent)` before; the same two after | `:550-551`, `:560-561` (4 calls; `listing` does `rglob` + `read_bytes`, `:431-439`) | `OSError`: traceback |
| build_inputs | `build_inputs(...)` (`store.read_run`, `read_sealed_files`, three `read_bytes`) | `:553-558` | `StoreRefusedError`/`FileNotFoundError`: traceback |
| manifest | `json.loads(inputs["manifest"])["retained_set_sha256"]` | `:565` | `ValueError`/`KeyError`: traceback, after the render has run |

Existing guarded steps (`deliver` -> 5 at `:577-581`, `render_checked` internal `_errored`) stay as they are.

### Fix shape (D85-05..07)
- Codes: resolve 7, listing 8, build_inputs 9, manifest 10. Existing 0, 2, 3, 4, 5, 6 unchanged.
- One small helper keeps the guards short and identical, for example
  `def _fail(stage, error, code): print("error " + _error_entry(stage, error)); return code`.
- Wrap `shadow_problems` and `output_overlap_problems` **each** in its own `try/except Exception` returning 7
  while keeping the order and semantics of the 6 and 5 refusals (shadow first, `OUTPUT_DIR_NOT_EMPTY`, then
  overlap). If only the overlap call is wrapped, a patched `Path.resolve` raises first inside `shadow_problems` and
  the resolve leg never reaches code 7.
- Wrap the before-listing pair, `build_inputs`, and the after-listing pair separately (stage `listing` for both pairs).
- Parse the manifest right after `build_inputs` succeeds and keep the value for `input_digests`, so code 10 returns
  **before render**, matching D85-07 "returns before render or deliver". The printed lines and their order are
  unchanged.
- Output form: **`error <stage>: <ExcType>`** via `_error_entry` (`:221-223`, returns `step + ": " + type(error).__name__`).
  CONTEXT D85-06 writes `error <stage> <ExcType>: <msg>`, but `_error_entry` has no message and the module contract
  (docstring `:14-17`, D82-02, D78-05) is "step and class name only, never a traceback, a path or a value"; a message
  would leak a path (`FileNotFoundError` text names it), and `tests/test_demo5_real_render_driver.py` asserts
  `str(tmp_path) not in text` for the existing error legs. Follow the helper (see Open Question 1).
- No new import: `tests/test_demo5_real_render.py::test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist`
  runs `import_problems(source)` over the driver; `json` is already imported.
- Do not add a line over 100 columns: the driver is tracked under `scripts/`, and the E501 count there is pinned.

### Legs, in `tests/test_demo5_real_render_driver.py` (all over fixture stores; the module already guards that no
`main` call reads the real store and that no module-constant root is read, `:534-571`)
Reuse `_run_main(output_dir, case, **keywords)`, `_error_lines`, `_files`, `capsys`, `driver_case` (module-scope, do
not mutate it) and `_outcome`. The driver is loaded with `runpy.run_path`, which returns a **copy** of the module
globals, so patching `DRIVER[...]` entries does not affect `main`; and `__globals__`/`__defaults__`/`__kwdefaults__`
attribute access is itself banned by `module_root_reads` (`DEFAULTS_ATTRIBUTES`). Inject through real failures or the
`Path` class instead (the file already does `monkeypatch.setattr(Path, "replace", ...)` at `:606`):

| Leg | Fixture route | Expected | RED today |
|-----|---------------|----------|-----------|
| resolve (7) | `monkeypatch.setattr(Path, "resolve", raiser)` raising `OSError("<tmp_path>")`, restored after | `rc == 7`, `_error_lines(out) == ["error resolve: OSError"]`, `_files(out_dir) == []`, no `Traceback`, `str(tmp_path) not in out/err` | `_outcome` returns `"OSError"` (an exception escapes), so `== 7` fails by assertion |
| listing before (8) | `Path.rglob` stub that raises once armed; armed from the start | `rc == 8`, `error listing: OSError` | same |
| listing after (8) | same stub, armed by an injected `render_fn` (the existing seam, `render_fn=`) so only the third and fourth listing fail | `rc == 8` | same |
| build_inputs (9) | pass `repository_root=<empty tmp dir>` (keyword injection, D82-04) so the fixture manifest/record read fails | `rc == 9`, `error build_inputs: <StoreRefusedError or FileNotFoundError>` (assert the stage token and a class name from the closed set, whichever the store raises first) | same |
| manifest (10) | a fresh case copy (`_driver_case(tmp_path / "m")`) whose stored run manifest is rewritten to be valid for the store but without `retained_set_sha256` (or non-JSON) | `rc == 10`, `error manifest: KeyError|JSONDecodeError`, output dir empty | `_outcome` returns `"KeyError"`/`"JSONDecodeError"` |

The manifest leg is the least certain (Open Question 2): `store.read_run` calls `_manifest_names_run(manifest,
run_id)` (`run_service_store.py:630`), which must still accept the planted bytes. If no manifest rewrite survives
`read_run`, the leg will exit 9, which the assertion catches; the fallback that needs no ruling is a keyword seam on
`main` (the D82-04 pattern: `render_fn` already exists) such as `build_inputs_fn=None`. Existing legs
(`test_main_exit_codes_and_fail_closed_order`, `:353-402`) keep their expected codes 0, 2, 3, 4, 5, 6.

## CDFIX-04: the 18 findings

Line numbers below are **HEAD** lines of the files as read in this session; the reviews cite older lines.
Recurrence test = `tests/test_planning_record_frontmatter.py` (808 lines at HEAD, shard-1, 12.47 s for 10 tests).
Baselines measured: SIT84 `--self-test` `39/39`, `--check-record` over the committed record `ITEMS 16 ACCEPT 16
DECLINE 0 UNRULED 0 PROBLEMS 0`; DEBT72 `--self-test` `24/24`, `--check-record` `RETIRED 4 OPEN 0 ITEMS 4 PROBLEMS 0`;
`--check-packet` over the packet `PROBLEMS 0`.

### Group A: recurrence test (11 findings, one file, sequential)

| Finding | Where (HEAD) | Current behaviour | RED plant (in memory) | Fix shape | Regression risk |
|---------|--------------|-------------------|-----------------------|-----------|-----------------|
| **WR-01** secondary file with both keys judged on the first | `View.inst_files` `:276-298`, the `for other in ("verified","reviewed"): ... break` loop | A non-primary file with `verified:` and `reviewed:` is judged on `verified` only | Overlay `82-REVIEW-GAPS.md` at PINNED/79: add `verified: 2026-12-12T12:00:00Z` before the existing placeholder `reviewed: 2026-12-10T00:00:00Z`; `judge(..., rules=only_a)`; assert `gaps in problem_files(found, "inst_a")` (placeholder reviewed line still reported). Fails today: the reviewed line is never judged | Return every present key as `(key, values)` pairs; the three `rule_inst_*` and `judge` iterate the pairs. Keep per-file counts (`inst_judged = len(inst) - len(unjudged)`) so the existing PINNED legs hold (`judged[rule_id] == 10`, `unjudged == [83-REVIEW-RULINGS.md]`) | Medium: `inst_files` feeds `judge`, `rule_inst_a/b/c`; run the T-84-59 rehearsal: 0 new problems at HEAD/84 and PINNED/79, `problem_files` sets of `test_r_inst_is_load_bearing` unchanged |
| **WR-02** R-SUM misses dropped/partial requirements without "contribut" | `_sum_messages` `:313-378`; early `if not every: return messages` at `:354-355` | `requirements-completed: []` with plan ids: 0 problems (early return); `requirements-partial: [X]`, `requirements_status: ... not complete`, legacy `requirements: [...]`: 0 problems | `planted(...)` in `test_r_sum_is_load_bearing` over 83-06 (plan `requirements: [CLEND-01]` at PINNED): (a) `("requirements-completed: []",)` -> expect `uncovered:`; (b) `requirements-partial: [CLEND-01]`; (c) `requirements_status: CLEND-01 partly done; not complete`; (d) legacy `requirements: [CLEND-01]`; each expects a `form:`/`uncovered:` message | Add: refuse any front key starting `requirements` other than `requirements-completed`/`requirements-contributed` (keep the existing `requirements_note`/`requirements_completed` branch and its `form: forbidden key line` text, the existing plant needs the substring `form: forbid`); refuse `(?i)not complete\|partial`; report plan ids in neither list as `uncovered: <id>`, and move the plan lookup ahead of the early return | **High for Phase 85's own SUMMARYs.** HEAD judges all of them: no `partial`/`not complete` anywhere in SUMMARY frontmatter, no extra `requirements*` key, and each plan id must appear in completed or contributed. Verified now: all six 84 SUMMARYs are clean and fully covered (84-02/03 `completed: []` plus `contributed` covers every plan id). Existing control `planted("requirements-completed: [CLEND-01]") == []` holds (plan 83-06 lists only `CLEND-01`). Consider scoping the regex to `requirements*`/`status` key lines to avoid false positives on prose (see Open Question 4) |
| **IN-01** impossible date raises | `parse_instant` `:203-206`, `is_midnight` `:209-217` | `2026-02-30T10:00:00Z` matches `INSTANT`; `datetime.fromisoformat` raises `ValueError`, `judge` errors out | `review_as("2026-02-30T10:00:00Z")` over the 82-REVIEW overlay; wrapped plant loop; assert the review file is in `problem_files(found,"inst_a")` with an `(a)` message | One `_parse(value) -> datetime \| None` with `try/except ValueError`; both functions use it | Low. Both functions must be fixed, `rule_inst_a` calls `parse_instant` first, `rule_inst_b/c` also call it |
| **IN-02** (c) misses 7-9 hex and uppercase | `CITED_TOKEN` `:77` (`{10,40}` lowercase); `rule_inst_c` `:471-488` | A body citing `a9caac1` (git's default abbreviation) escapes (c) | At PINNED/79 overlay `82-REVIEW.md` (clean, `reviewed: 2026-12-10T20:02:02Z`) body with `PINNED[:7]` (a later commit): expect `inst_c` problem; second plant: the same prefix uppercased | `[0-9a-fA-F]{7,40}`, lower-case the token before resolving; `resolve_cited` already ignores non-commit or ambiguous tokens, so false hits are limited to real commit prefixes | D85-01 forbids accepting the limit, so fix both lengths and case. **Do not touch DEBT72's own `CITED_TOKEN` (`:52`, `{10,40}`): its `FIGURE INST ... CITED n m k` lines are recorded in the ruled record and a change turns `D.figure` red.** Rehearse: HEAD/84 stays at 0 problems (words made only of a-f letters such as `defaced` resolve to no commit) |
| **IN-04** scope regexes blind to lowercase and nested paths | `PHASE_PATH` `:63`; floor test loops `:629-646` (`len(parts) != 4`, case-sensitive `endswith`); `coarse_verification` `:565-595` (`len(parts) != 4`) | `84-01-summary.md`, `84-review.md`, `.../84-x/sub/84-01-SUMMARY.md` are invisible to the rules and to the coarse floor count | Extract-then-plant: `coarse_scope_counts(paths)` over a synthetic path list including those three shapes plus a control; assert each is counted | Coarse counts case-insensitive and recursive under each phase directory; the existing `assert judged["sum"] == coarse_summaries` lines stay (they then fail closed on a blind-spot file) | At HEAD no such file exists (measured: no lowercase/nested path under phases >= 84), so the counts still agree. An edit to the loop lines is not an assertion removal |
| **CR84G-IN-01** `PLACEHOLDER_SUFFIXES` dead weight | constant `:71`; used `rule_inst_a` `:429` | `value.endswith(PLACEHOLDER_SUFFIXES)` is true only when `is_midnight(value)` is also true | Guard test: every `"2026-12-10" + suffix` is `is_midnight` (true today, keeps the subsumption proven) **and** an AST check that `rule_inst_a`'s source no longer references `PLACEHOLDER_SUFFIXES` (RED today) | Drop the `endswith` test (keep the constant only if the subsumption guard uses it) | Low. This is a no-op removal; the AST assertion is the RED |
| **CR84G2-WR-01** `is_midnight` raises `OverflowError` | `is_midnight` `:209-217` (`moment.astimezone(UTC)`) | `0001-01-01T00:00:00+05:00`, `0001-01-01T03:00:00+05:00`, `9999-12-31T23:00:00-05:00` pass `parse_instant` but make `is_midnight` raise | The three values via `review_as`, wrapped loop (so the RED is `missed != []` listing `OverflowError`); expectations per value: the first is reported `(a)` (own-offset midnight), the other two must simply not raise | `_EPOCH = datetime(1970,1,1,tzinfo=UTC)`; `own or (moment - _EPOCH) % timedelta(days=1) == timedelta(0)` (the reviewed fix; needs `timedelta` in the `datetime` import) | Existing plants (`.000Z`, `-00:00`, `.0Z`, `19:00-05:00`) and the `T00:00:01.000Z` control must keep their outcomes. Do the `is_midnight` edits (this, WR-02-G2, CR84G-IN-01, IN-01) in one task |
| **CR84G2-WR-02** own-offset leg unpinned | `is_midnight` `:214-217`; plants `:774-784` | A UTC-only mutant passes every test (all midnight plants are also UTC midnight) | Add plant `("inst-midnight-own-offset", review, review_as("2026-12-10T00:00:00+05:00"))` and prove load-bearing with a mutant rule built by parameter injection (`rule_inst_a(view, midnight=utc_only)` in a rules tuple) that must **miss** that plant | Keep the leg (decision: keep; dropping needs a ruling). Add the `midnight=` keyword with default `is_midnight` | Additive. RED = mutant survives without the plant (Pattern 1, test-gap form) |
| **CR84G2-WR-03** floor fix has no committed test | floor test `:621-651` (HEAD compares 0 with 0: no phase >= 84 VERIFICATION exists yet) | Reverting `:643` to a body substring count leaves every test green | Extract-then-plant `floor_counts(commit, floor, overlay=None)` returning judged and coarse counts (floor test calls it at HEAD); PINNED/79 legs with 82-VERIFICATION overlaid by `status: "passed"` and by `status: gaps_found` plus a body line quoting `` `status: passed` ``; assert `judged["val"] == coarse_passed` for both; mutant leg injects the old substring counter as a parameter and must fail on the quoted shape (5 vs 4 per CR84G-WR-01) | Helper factoring only; the existing floor assertions stay | The factoring touches the floor test body: keep every `assert` line byte-identical |
| **CR84G2-IN-01** `:645` and `:650` are one predicate, two calls | `:643` and `:648-650` | `coarse_verification(head, ...)` runs twice, the two asserts test one value | AST check on `inspect.getsource(test_the_recurrence_floor_is_pinned)`: exactly one `coarse_verification(` call (RED today: two) | `coarse_passed, unknown = coarse_verification(...)` once; keep both `assert judged["val"] == ...` lines (assign `passed = coarse_passed`) with a comment that `:650` duplicates `:645`. This keeps the assertion, so **no STOP**; removing it would be a STOP for a ruling (D85-01) | `git diff -U0 ... \| grep -cE '^-\s*assert'` must print 0 |
| **CR84G2-IN-02** docstring credits 84-05 with 84-06 | module docstring `:20-28` (84-05 paragraph says "in its own offset or in UTC") | Reader credits 84-05 with the UTC judgement | A docstring check using the module `__doc__`: the paragraph that starts `84-05` must not contain `UTC`; the `84-06` paragraph must (RED today) | Reword the 84-05 paragraph to "judges midnight on the parsed instant in its own offset"; leave the UTC sentence in 84-06 | None |

### Group B: DEBT72 (`.planning/v7.2-RECORD-DEBT-CHECK.py.txt`, 603 lines)

| Finding | Where | Current behaviour | RED plant (a new `--self-test` case) | Fix shape | Regression risk |
|---------|-------|-------------------|---------------------------------------|-----------|-----------------|
| **WR-05** `D.selection_copy` misses unquoted label text | `compare` `:377-379` (detects `SEL_PREFIX`, `"Accept`, `"Decline` only) | `The developer chose Accept (Recommended) for each.` and a backticked label give no problem | `judge(draft + "\nThe developer chose Accept (Recommended) for each.\n", None)` and a backticked variant; both want `["D.selection_copy"]` (today `[]`, a clean value mismatch) | Refuse any of the packet's labels (`Accept (Recommended)`, `Decline -> Phase 85`, `Decline -> Phase 86`) anywhere in the record | Verified: the ruled record and the frozen draft blob `a80ff30636` contain neither `Accept` nor `Decline` (grep count 0), so `PROBLEMS 0` holds |
| **WR-06** state derived from any `Accept*`/`Decline*` selection | `compare` `:420-424` (`sel.startswith("Accept")`) | A sitting whose four selections read `"Accept, inferred by agent"` gives DEBT72 `PROBLEMS 0`, `RETIRED 4` while SIT84 refuses it | `compare` over the ruled record and a `control_sitting({r: "Accept, inferred by agent" ...})`; want `["D.state"]` (today `[]`) | `want = RETIRED if sel == "Accept (Recommended)" else OPEN if sel == "Decline -> Phase 85" else None`; anything else `D.state` | The real sitting's R84-01..04 selections are exactly `"Accept (Recommended)"` (checked), so the unchanged record stays `RETIRED 4 OPEN 0 PROBLEMS 0`. Forms A/B/C use exact labels |
| **WR-07** V71 file count reads the index | `measure` `:311-312` (`git ls-files` with `:(glob)` pathspecs); header claims "working tree is never read for a figure" (`:7-8`) | A staged add/delete changes `FILES` with no commit | Fake-git plant: swap the module-level `git` for a wrapper that returns 99 paths for `ls-files` and delegates every other call to real git, run `measure()`, want `FIGURE V71 FILES 38 ...` (today 99). This is the only route that is RED by value on the unfixed code | `tree_paths(head, ".planning/phases")` filtered in Python by `PHASE_PATH`, phase in `PHASES`, and `fnmatch.fnmatchcase(name, "*KIND*.md")` for any of the four kinds, as a **set** (a name can match two kinds) | **Pre-registered:** at HEAD the filtered tree count is `38`, identical set to the index count (probed). The output line `FIGURE V71 FILES 38 DIFF_EXIT 0 FROZEN_EXIT 0` must stay byte-identical (it is recorded in the ruled record and compared by `D.figure`) |
| **IN-05** (half) judges files at the paths on the command line | `judge_file` `:433-443`, `main` `:581-599` | `PROBLEMS 0` describes the working-tree file, not the committed blob | `main(["--check-record", rec, "--sitting", sit, "--rev", DRAFT_COMMIT])` captured with `redirect_stdout`: want output containing `D.state`-class problems from the draft blob; today prints the usage line, rc 2 | `--rev <commit>` reads the record and sitting through `git cat-file blob <rev>:<path>` (repo-relative paths) | Additive CLI form; existing four modes unchanged; the interpreter-guard case must also cover the new argv |

### Group C: SIT84 (`.planning/phases/84-.../84-SITTING-CHECK.py.txt`, 642 lines)

| Finding | Where | Current behaviour | RED plant | Fix shape | Regression risk |
|---------|-------|-------------------|-----------|-----------|-----------------|
| **WR-03** "Question as asked" never compared | `parse_sitting` `:208-233` (no read of `**Question as asked:** `), `record_problems` `:236-340` | Rewriting R84-05's question, or deleting the line, gives `PROBLEMS 0` | `judge(a_form with R84-05's question replaced)` and `judge(a_form with the line deleted)`; want a sub-id (today `[]`) | Parse the line; require exactly one per section equal to the packet entry's `QUESTION` (`e["question"][0]`); either reuse `S.options_drift` or add `S.question` to `SUBIDS` with a case that fires it (the harness fails any sub-id no case fires, `:605-609`) | Verified: all 16 sections of the committed record equal their packet question exactly (script check: 0 differences), and `build_form` already writes the line for follow-ups too |
| **WR-04** `--check-record` trusts an unvalidated packet; decline recognised by prefix | `record_problems` (never calls `packet_problems`), decline test `v.startswith("Decline")` at `:331`, `tally` `:347`, `routes_lines` `:371` | With P84-01 option 2 relabelled `Defer -> Phase 85`, a record selecting it gives `ACCEPT 16 DECLINE 0` and `--routes` gives no route | Build the bad packet in memory, `build_form(bad_packet, lambda n: 2)`; want `S.packet_shape`/`S.route` in the record problems (today `[]`); a second case: `--routes` over it must refuse | Prepend `packet_problems(packet_text)[0]` to `record_problems`; treat selection of option index 2 as the decline (index, not prefix) in `record_problems`, `tally`, `routes_lines` | The committed packet has `PROBLEMS 0` (checked), so `FORM_TRUTH` figures for forms A-D, P are unchanged |
| **IN-03** heading `header "..."` not compared with packet HEADER | `record_problems` `:257-258` (regex `header "[^"]{1,12}"\)`) | Any 1-12 character header passes | Plant a section heading `(header "WRONG")`; want `["S.section_id"]` (today `[]`) | Require `rest == f'header "{entries[n]["header"][0]}")'` | Verified: all 16 committed headings equal their packet HEADER (script check: no mismatch) |
| **IN-05** (half) | `check_record` `:378-382`, `run_routes` `:385-389`, `main` `:620-636` | same as DEBT72 | `main(["--check-record", s, "--packet", p, "--rev", <commit>])` | `--rev` for the record and the packet | Additive CLI; extend the interpreter-guard case argv list |

**Suggested self-test totals to pre-register (planner pins the exact numbers):** DEBT72 `24 -> 29` (two WR-05, one
WR-06, one WR-07, one IN-05) and SIT84 `39 -> 45` (two WR-03, two WR-04, one IN-03, one IN-05). All new cases must
print `ok`; the unchanged `FORM_TRUTH` cases and the committed-packet-clean case must keep their values.

### Reviewer's WR-07 caveat (DEBT72)
`measure()` runs history and many blobs (several seconds): run it once per verify, not once per plant. The fake-git
plant calls it once.

## Common Pitfalls

### Pitfall 1: a RED that is really an ImportError or a raw exception
**What goes wrong:** executors write the plant first against a helper that does not exist, or against code that
raises, and record the traceback as RED. **How to avoid:** Pattern 1 (extract-then-plant; wrapped plant loops;
FAIL-line RED for checkers). **Warning signs:** `grep -cE "ImportError|NameError|AttributeError|KeyError|ERROR
collecting"` on the RED file is not 0 while the AssertionError count is below the plant count (T-84-60 form).

### Pitfall 2: the precheck fails itself
The venv launcher counts as a venv python process (see CDFIX-01). Exclude `os.getpid()` and `os.getppid()` and test it.

### Pitfall 3: a RED run leaves dangling links in `.pytest-temp`
The new AUD71-5 test must clean up its own inner links in a `finally`; otherwise the RED run itself pollutes the tree
and the next precheck prints `DANGLING 3`. The committed walk deletes nothing and no `git clean` is allowed.

### Pitfall 4: Phase 85's own records are judged by the tightened rules
`test_planning_record_frontmatter.py` runs at HEAD over committed history. After WR-02 lands, every Phase 85 SUMMARY
must be R-SUM clean (`requirements-completed:` one flow-list line, optional `requirements-contributed:`, no `#`, no
`partial`/`not complete`, no other `requirements*` key, every plan id covered). Write the 85 SUMMARY template once and
reuse it. `verified:`/`reviewed:` values must be real UTC instants written **after** every commit the file cites in
its body (clause (c)), and no later than the commit that sets the line (clause (b)); 85-VALIDATION.md must be
compliant (`status` other than `draft`, `nyquist_compliant: true`, `wave_0_complete: true`) before a `status: passed`
85-VERIFICATION (D84-02). Run the recurrence test after each record commit (D84-14).

### Pitfall 5: sequencing `requirements-completed`
Only the plan that finishes the last of the 18 findings may write `requirements-completed: [CDFIX-04]`; earlier ones
write `requirements-contributed: [CDFIX-04]` and the plan's own `requirements:` must still list `CDFIX-04` (the rule
checks ids against the plan's list and against REQUIREMENTS.md at the SUMMARY's add commit). With parallel CDFIX-04
plans "last" is ambiguous; make the recurrence plan the deliberate last one. CDFIX-01..03 plans use
`requirements-completed: [CDFIX-0n]` for themselves.

### Pitfall 6: shard and estimate bookkeeping
New test file: shard-1 insert, `collected` and `unsharded_collected` bump, estimates row without a clock suffix.
New test **functions** in existing files raise the real collected counts but only the AST floor is enforced; reconcile
the recorded counts from `--collect-only` deltas in one closing plan (precedent T-84-62) so the manifest is not
silently stale for Phase 86. Only one plan per wave may edit the manifest files.

### Pitfall 7: touching more than the 18 or the four requirements
T-84-68 form: no rule or fix beyond a named finding. Each added rule maps to exactly one finding id in the SUMMARY.

### Pitfall 8: the line-length gate and ruff
`scripts/*.py` E501 total is pinned over tracked files; new `tests/*.py` are on the gated surface. Keep every new
line at or under 100 columns. Lint only edited files with the bound interpreter; never `--fix`. The `.py.txt`
checkers are not Python files to ruff (no gate), but keep them tidy.

### Pitfall 9: pytest run discipline
One pytest at a time (guard enforces; the process check is blind, use `ps -W | grep -i venv | grep -ic "pytho[n]"`),
never `--basetemp`, never the full suite (hours), background anything over ~2 minutes (600 s of silence kills a
foreground executor), and never pipe pytest into `tail` and read the pipe's exit status (it reports tail's, not
pytest's). Redirect to a file, then read the file and the recorded exit code.

### Pitfall 10: Bash cwd persistence and CRLF
Use absolute paths in verify commands or re-pin cwd per command. Tracking files have mixed endings (ROADMAP CRLF,
REQUIREMENTS/STATE LF): the plans do not edit them. The two checker `.py.txt` files and the recurrence test are
LF-normalised on read (`replace("\r\n", "\n")`); keep edits byte-clean and re-run `git diff --stat` for unexpected
EOL changes.

## Code Examples

### Dangling walk (port of the scratch original)
```python
# Source: C:/temp/v71-p83/83-dangling.py (read in this session), behaviour preserved
import os

def dangling_count(root):
    count = 0
    root = str(root)
    walked = os.walk(root) if os.path.lexists(root) else []
    for dirpath, dirnames, filenames in walked:
        for name in dirnames + filenames:
            path = os.path.join(dirpath, name)
            if (os.path.islink(path) or os.path.isjunction(path)) and not os.path.exists(path):
                count += 1
    if os.path.lexists(root) and (os.path.islink(root) or os.path.isjunction(root)) \
            and not os.path.exists(root):
        count += 1
    return count
```

### Venv-process count with self-exclusion (new, testable)
```python
# ps -W columns: PID PPID PGID WINPID TTY UID STIME COMMAND  [VERIFIED: probe in this session]
def venv_python_count(ps_text, own_pids):
    count = 0
    for line in ps_text.splitlines()[1:]:
        fields = line.split(None, 7)
        low = line.lower()
        if len(fields) >= 4 and fields[3] in {str(pid) for pid in own_pids}:
            continue
        if "venv" in low and "python" in low:
            count += 1
    return count
```

### Floating a coarse-count seam (extract step, behaviour preserved)
```python
# Source: tests/test_planning_record_frontmatter.py:629-646 (current inline loop), as a function
def coarse_scope_counts(paths):
    summaries = inst = 0
    for path in paths:
        parts = path.split("/")
        if len(parts) != 4 or "/".join(parts[:2]) != PHASES_PREFIX:   # step 3 changes this
            continue
        ...
    return summaries, inst
```

### Mutant by parameter (no monkeypatch, nothing on disk)
```python
def utc_only(value: str) -> bool:      # the mutant the own-offset plant must catch
    ...
mutant_rules = (("inst_a", functools.partial(rule_inst_a, midnight=utc_only)),)
found, _, _ = judge(PINNED, PINNED_FLOOR, rules=mutant_rules, overlay=review_as("2026-12-10T00:00:00+05:00"))
assert review not in problem_files(found, "inst_a")        # the mutant misses it, so the plant is load-bearing
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Scratch scripts in `C:/temp/v71-p83` | Committed scripts under `scripts/`, tested over fixture trees | This phase (D85-12) | Phase 86's end suite precheck is reproducible |
| One uncoded `KeyError` per missing run-record key | `READ_RECORDS_UNREADABLE` with fixed details | Phase 81 introduced the pattern; extended here | Read model fails closed with a code |
| `main` lets resolve/listing/build_inputs/manifest errors escape | Codes 7-10 with `error <stage>: <ExcType>` | This phase | No traceback, nothing written |

**Deprecated/outdated:** none relevant. `os.path.isjunction` is new in Python 3.12 and available (3.12.10).

## Runtime State Inventory

Not a rename/refactor/migration phase. Omitted, with one explicit note: **stored data** none; **live service config**
none; **OS-registered state** none; **secrets/env** none; **build artifacts** none. The only runtime state is
`.pytest-temp` (gitignored; currently `DANGLING 0`, measured) and the scratch originals in `C:/temp/v71-p83`, which
are not repository state.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Placing the new named AUD71-5 test in `tests/test_v67_consumption_record.py` (shard-6) rather than in the new scripts test file is preferable | CDFIX-01 | Low: either placement satisfies D85-11; if moved, the new file's shard-1 count changes |
| A2 | A manifest rewritten to omit `retained_set_sha256` (or be non-JSON) can survive `store.read_run` for the code-10 leg | CDFIX-03 | Medium: if `_manifest_names_run` rejects it the leg exits 9; fallback is a keyword seam on `main` |
| A3 | Parsing the manifest immediately after `build_inputs` (before render) is acceptable under D85-05/07 | CDFIX-03 | Low: D85-07 asks for return "before render or deliver"; leaving the parse at `:565` also yields code 10 but after the pure render |
| A4 | Restricting the WR-02 `partial`/`not complete` regex to `requirements*` and `status` lines (instead of every frontmatter line) is a safe narrowing | CDFIX-04 | Medium: the review text says "any line"; a narrower rule could be read as weaker. Planner should follow the review text unless a real false positive appears in rehearsal |
| A5 | Adding a new sub-id `S.question` (vs reusing `S.options_drift`) for WR-03 | CDFIX-04 | Low: both satisfy the review; a new id must be added to `SUBIDS` and fired by a case |
| A6 | `ps -W` is on PATH when the precheck is started from Git Bash | CDFIX-01 | Medium: missing `ps` must fail closed (`PRECHECK_FAIL venv`) rather than crash |
| A7 | Estimates rows for new/changed test files do not need refreshing for files whose tests were only added to | Pitfall 6 | Low: only the new file's row is required; the rest are advisory timings |

## Open Questions (RESOLVED)

1. **D85-06 wording versus `_error_entry`.**
   - What we know: CONTEXT says the line is `error <stage> <ExcType>: <msg>` "through the existing `_error_entry`
     helper, as the deliver path does". `_error_entry` returns `step + ": " + type(error).__name__` and the deliver
     path prints `error deliver: OSError`; the driver contract and existing tests forbid any path or value in output.
   - What's unclear: whether `<msg>` is literal or shorthand.
   - Recommendation: follow the helper (`error resolve: OSError`); a literal message would leak paths and break the
     `str(tmp_path) not in out` assertions. Planner records this reading explicitly; if the developer wanted a message,
     it is a ruling, not an agent pick.
   - RESOLVED (orchestrator agent pick under v7.2 Q8, not a developer ruling): 85-03 Task 2 prints the helper form `error <stage>: <ExcType>` through `_error_entry`;
     85-03-SUMMARY.md states the deviation from the literal `<msg>`.
2. **Fixture route to the code-10 leg.** `read_run` validates the manifest names its run; confirm by a one-off probe
   which manifest bytes survive. Fallback: a `build_inputs_fn`-style keyword on `main` (D82-04 precedent).
   RESOLVED (orchestrator agent pick under v7.2 Q8, not a developer ruling): 85-03 Task 1 probes first (Step A) and adds the `build_inputs_fn` seam only if no variant survives
   `read_run` (Step B).
3. **Pathspec of the ported `CHECK diff`.** The scratch form includes `.planning/STATE.md`; the procedure text omits it.
   Recommendation: port the scratch list verbatim; note STATE.md is rewritten by the context-monitor hook at about 75%
   context (project memory), which would make `CHECK diff 1` a real failure to disclose, not a script bug.
   RESOLVED (orchestrator agent pick under v7.2 Q8, not a developer ruling): 85-01 Task 1 ports the scratch pathspec verbatim, including `.planning/STATE.md`.
4. **WR-02 regex scope** (A4 above). Rehearse over all committed SUMMARYs at HEAD/84 and PINNED/79 before deciding.
   RESOLVED (orchestrator agent pick under v7.2 Q8, not a developer ruling): 85-07 Task 2 applies the rule to every frontmatter line; a rehearsal false positive is a STOP.
5. **Which plan is "last" for CDFIX-04** (Pitfall 5): fixed by the wave order proposed below; the orchestrator should
   confirm before dispatch.
   RESOLVED (orchestrator agent pick under v7.2 Q8, not a developer ruling): 85-08 Task 3 writes `requirements-completed: [CDFIX-04]` in 85-08-SUMMARY.md.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (bound by T-1-28) |
| pytest in venv | all tests | yes | `>=8,<9` pin | none |
| ruff in venv | lint of edited files | yes (repo-configured) | not probed | none |
| git | checkers, precheck, recurrence test | yes | on PATH | none |
| MSYS `ps -W` (Git `usr/bin`) | precheck venv count | yes from Git Bash (probed) | - | fail closed (`PRECHECK_FAIL venv`) when absent |
| Symlink privilege on Windows | AUD71-5 test, dangling-walk test | yes here (AUD71-5 observed) | - | `pytest.skip` on `OSError`, as the existing test does |

**Missing dependencies with no fallback:** none. **With fallback:** `ps`, symlink privilege (both fail closed or skip).

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json`, so this section is included.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest `>=8,<9`; checkers have their own `--self-test` |
| Config file | `pyproject.toml` (`addopts = "--basetemp=.pytest-temp"`; do not pass `--basetemp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock <file>[::node]` (config `test_command`) |
| Full suite command | none in this phase (Q5: the end suite is Phase 86; never run it here) |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| CDFIX-01 | no dangling link after the AUD71-5 test | unit (new named) | `... tests/test_v67_consumption_record.py` (whole file; new node `test_the_aud71_5_test_leaves_no_dangling_link`) | Wave 0 for the new node |
| CDFIX-01 | sweep still passes | sweep | `... tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` | yes (`:1197`) |
| CDFIX-01 | walk prints `DANGLING 0` after the run | command | `./.venv/Scripts/python.exe -B scripts/suite_dangling_walk.py` expects `DANGLING 0` | Wave 0 (script) |
| CDFIX-01 | walk counts a planted link; precheck fails on wrong head and porcelain mismatch | unit | `... tests/test_suite_precheck_scripts.py` | Wave 0 (new file, shard-1) |
| CDFIX-02 | five coded refusals and deep nesting | unit | `... tests/test_demo5_read_model.py` (new parametrised test and deep-nesting test) | Wave 0 for new nodes |
| CDFIX-02 | purity and profile boundaries | structural | `... tests/test_demo5_purity.py` and `... tests/test_demo1a_profile_boundaries.py` | yes |
| CDFIX-03 | exit codes 7, 8, 9, 10 with stage token, empty output dir | unit over fixture stores | `... tests/test_demo5_real_render_driver.py` | Wave 0 for new nodes |
| CDFIX-03 | driver import allowlist and detectors still hold | structural | `... tests/test_demo5_real_render.py::test_the_driver_pins_the_real_paths_and_imports_only_the_allowlist` plus `::test_the_detectors_are_imported_not_copied` plus `::test_each_imported_detector_is_called` (node ids; the real-render pin test stays out, D78-10) | yes |
| CDFIX-04 | 11 recurrence-test findings | unit | `... tests/test_planning_record_frontmatter.py` (12.47 s for 10 tests today) | Wave 0 for new plants |
| CDFIX-04 | DEBT72 | self-test + record | `./.venv/Scripts/python.exe -B .planning/v7.2-RECORD-DEBT-CHECK.py.txt --self-test` (want `SELF-TEST n/n`, n = pre-registered, 29 suggested) and `--check-record .planning/v7.2-RECORD-DEBT-RULINGS.md --sitting .planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-RULINGS.md` (want `PROBLEMS 0`) | existing script |
| CDFIX-04 | SIT84 | self-test + record | `... 84-SITTING-CHECK.py.txt --self-test` (45 suggested) and `--check-record <84-SITTING-RULINGS.md> --packet <84-SITTING-PACKET.md>` (want `PROBLEMS 0`, `ACCEPT 16`, `DECLINE 0`, `UNRULED 0`) | existing script |

### Sampling Rate
- **Per task commit:** the touched file's own test file (all are seconds-scale: read model 2.9 s, driver 2.7 s,
  recurrence 12.5 s, purity 0.3 s), plus that task's RED/GREEN evidence files recorded under a scratch directory.
- **Per plan (after its last commit):** the plan's requirement row above, plus the sweep node, plus
  `tests/test_suite_shard_partition.py`, plus `ruff check` of the edited files only.
- **Closing plan / phase gate:** the D5GOV-01 four (`test_suite_shard_partition.py`, `test_run_service_pins.py`,
  `test_run_service_crash_matrix.py` (264 s, background, once), `test_demo0_component_discovery.py`),
  `tests/test_lint_line_length_regression.py` (after the new files are tracked), the recurrence test after every
  record commit, both checkers `--self-test` and `--check-record`, DEBT72/SIT84 `git diff --quiet` over every frozen
  Phase 84 record and over the v7.1 files (`V71 FILES 38 DIFF_EXIT 0 FROZEN_EXIT 0` stays), and the committed walk
  printing `DANGLING 0`. No full suite.

### Wave 0 Gaps
- [ ] `scripts/suite_dangling_walk.py` and `scripts/suite_precheck.py` (new) with `tests/test_suite_precheck_scripts.py`
  (new, shard-1) and a measured estimates row.
- [ ] RED evidence directory under the scratchpad (not `.planning/*.py`), one RED file per finding, each with an
  AssertionError (or `FAIL` line) count and a zero-traceback grep (T-84-60 form).
- [ ] The seams for extract-then-plant (`floor_counts`, `coarse_scope_counts`, `_parse`, `v71_files`) land as
  behaviour-preserving commits before their plants.
- [ ] No framework install needed.

## Security Domain

`security_enforcement` is not set in config, so this section applies. The phase is internal tooling; the relevant
ASVS surface is input validation and information disclosure.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|------------------|
| V2 Authentication | no | - |
| V3 Session Management | no | - |
| V4 Access Control | no (the phase must not touch the real store, the real consumption record, or any target) | the driver tests' own guards: `test_no_driver_main_call_reads_the_real_store`, `test_no_driver_test_reads_a_module_root`; sweeps `test_no_test_writes_the_real_consumption_record`, `test_no_test_writes_the_real_v67_record` |
| V5 Input Validation | yes | fixed-detail coded refusals in the read model; `INSTANT` parse that cannot raise; record checkers that refuse malformed records |
| V6 Cryptography | no (sha256 usage only, stdlib `hashlib`) | - |
| V7 Error Handling / Logging | yes | `_error_entry` prints step and class only; no traceback, path or value (D82-02) |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation (named, executable) |
|---------|--------|------------------------------------------|
| A driver failure prints a path or traceback | Information disclosure | each new driver leg asserts `Traceback not in out/err` and `str(tmp_path) not in out/err` (leg tests created by the CDFIX-03 plan) |
| A failed stage still writes the render | Tampering | each new driver leg asserts `_files(out_dir) == []` (created by the CDFIX-03 plan) |
| A read-model refusal detail embeds a value or path | Information disclosure | `message[len(UNREADABLE_PREFIX):] in _source_strings()` in the new parametrised test; literal constants only |
| A fix weakens an existing assertion | Tampering (T-84-58) | `git diff -U0 <BASE> HEAD -- <file> \| grep -cE '^-\s*assert'` prints `0` per edited test file |
| A test or script touches the real record or store | Elevation of privilege | `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` in every plan's verify set |
| A checker edit makes a ruled record fail | Denial of service on Phase 84/86 evidence | `--check-record` `PROBLEMS 0` for both checkers (T-84-59 form) and `git diff --quiet` over the frozen records |
| A new rule fails Phase 85's own records at HEAD | Denial of service | `tests/test_planning_record_frontmatter.py` run after every record commit; T-84-59 rehearsal at HEAD/84 and PINNED/79 before the rule lands |
| Bare `python` analyses the sibling worktree (T-1-28) | Spoofing | `scripts/claude_hooks/guard.py` denial (observed live in this session); each plan's verify prints `hayes_verify.__file__` under this repository's `src` |
| Protected worktree disturbed (T-1-11) | Tampering | each task's verify `git status --porcelain \| wc -l` equals the plan's recorded N0; explicit-path commits audited with `git show --name-status` |
| The precheck passes with a stale or foreign process or HEAD | Spoofing | the wrong-head, porcelain-mismatch, foreign-venv-process and planted-dangling-link fixtures in `tests/test_suite_precheck_scripts.py` (created by the CDFIX-01 plan) |

Per CLAUDE.md, the plan's `<threat_model>` must cite the named test or command per row (created by a named task of
that plan); rows with no executable check carry `accept` and a rationale.

## Suggested Plan Grouping, Waves and File Ownership

Constraint driving the shape: only one pytest process may run at a time in this tree, the basetemp is shared, and
`use_worktrees` is false. Plans touching disjoint files may be *authored* in parallel but their pytest runs must be
serialised, so waves below are sequential except where a pair uses no pytest.

| Wave | Plan | Requirement | Owns (edits) | Notes |
|------|------|-------------|--------------|-------|
| 1 | 85-01 | CDFIX-01 | `scripts/suite_dangling_walk.py`, `scripts/suite_precheck.py`, `tests/test_suite_precheck_scripts.py` (new), `tests/test_v67_consumption_record.py`, `tests/suite_shards.json` (new file's shard-1 entry and counts), `tests/suite_estimates.json` (new row) | Order: scripts and their tests, new named test RED, try/finally fix, walk `DANGLING 0`, shard four. Unblocks Phase 86's precheck |
| 2 | 85-02 | CDFIX-02 | `src/hayes_verify/demo5_read_model.py`, `tests/test_demo5_read_model.py` | No manifest edit. Verify with purity and profile boundaries |
| 3 | 85-03 | CDFIX-03 | `scripts/demo5_real_render.py`, `tests/test_demo5_real_render_driver.py` | No manifest edit. Verify the three source-reading nodes of `test_demo5_real_render.py` |
| 4 | 85-04 | CDFIX-04 (DEBT72: WR-05, WR-06, WR-07, IN-05 half) | `.planning/v7.2-RECORD-DEBT-CHECK.py.txt` | No pytest; can run in parallel with 85-05 |
| 4 | 85-05 | CDFIX-04 (SIT84: WR-03, WR-04, IN-03, IN-05 half) | `.planning/phases/84-records-recurrence-check-disposition-sitting/84-SITTING-CHECK.py.txt` | No pytest |
| 5 | 85-06 | CDFIX-04 (WR-01, WR-02, IN-01, IN-02, CR84G-IN-01, CR84G2-WR-01, CR84G2-WR-02) | `tests/test_planning_record_frontmatter.py` | The rule and `is_midnight` edits; rehearse at HEAD/84 and PINNED/79 |
| 6 | 85-07 | CDFIX-04 (IN-04, CR84G2-WR-03, CR84G2-IN-01, CR84G2-IN-02): last finisher, `requirements-completed: [CDFIX-04]` | `tests/test_planning_record_frontmatter.py` (floor test and docstring) | Same file as 85-06, strictly after it |
| 7 | 85-08 | bookkeeping | `tests/suite_shards.json`, `tests/suite_estimates.json` (count reconciliation from `--collect-only` deltas for the five touched test files) | Only after all test edits; sole manifest editor in this wave |

Rules for every plan: explicit-path commits only (`gsd-sdk commit` with empty `--files` stages all of `.planning/`;
never use it that way); no edit to `ROADMAP.md`, `REQUIREMENTS.md`, `STATE.md` (the orchestrator ticks by hand); each
SUMMARY frontmatter is R-SUM clean and records, for each finding it fixes, the fixing commit and the named plant (the
raw material for Phase 86's 50-row table, D85-04); `requirements-contributed: [CDFIX-04]` for 85-04..85-06.
If the orchestrator prefers fewer plans, merge 85-06 and 85-07 (one file) and merge 85-08 into 85-07; do not merge any
plans that edit different files into one commit.

## Sources

### Primary (HIGH confidence, read or executed in this session)
- `.planning/phases/85-suite-precheck-code-fixes/85-CONTEXT.md` (D85-01..13), `.planning/REQUIREMENTS.md` § CDFIX,
  `.planning/research/v7.2/RESEARCH.md` §§ 2-4 (traps 1-11), `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`
- `84-REVIEW.md` (WR-01..07, IN-01..05), `84-REVIEW-GAPS.md` (CR84G-IN-01, CR84G-WR-01), `84-REVIEW-GAPS-2.md`
  (CR84G2-WR-01..03, IN-01..02), `84-EXECUTION-RULINGS.md` (R84-E1..E3), `84-05-PLAN.md` threat register (T-84-50..68)
- Source read in full: `tests/test_planning_record_frontmatter.py`, `src/hayes_verify/demo5_read_model.py`,
  `scripts/demo5_real_render.py`, `.planning/v7.2-RECORD-DEBT-CHECK.py.txt`, `84-SITTING-CHECK.py.txt`,
  `tests/test_suite_shard_partition.py`; read in part: `tests/test_v67_consumption_record.py`,
  `tests/test_demo1b_consumption_record.py` (sweep rules), `tests/test_demo5_read_model.py`,
  `tests/test_demo5_real_render_driver.py`, `tests/test_demo5_real_render.py`, `tests/test_lint_line_length_regression.py`
- Executed: SIT84 and DEBT72 `--self-test`, `--check-record`, `--check-packet`; the read-model plant probe; the
  `ps -W` / `os.getppid()` probe; the dangling walk (`DANGLING 0`); a tree-versus-index V71 file count (38 and 38,
  same set); packet-versus-record question and header equality (16/16)
- `C:/temp/v71-p83/83-dangling.py` and `83-precheck.sh` (the scratch originals)

### Secondary (MEDIUM confidence)
- Project memory pointers (full suite hours, one pytest at a time, byte pins, executor watchdog, classifier on
  on-disk disarm legs), applied only where they agreed with a file read in this session

### Tertiary (LOW confidence)
- none

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, no new package; interpreter and pins read from the repository
- Architecture and per-finding fix shapes: HIGH for locations and current behaviour (probed); MEDIUM for the two
  fixture routes flagged in Open Questions 2 and 3
- Pitfalls: HIGH for the venv-launcher self-count, the `_source_strings()` literal rule and the CITED_TOKEN/DEBT72
  coupling (each verified); MEDIUM for the false-positive risk of the WR-02 regex (rehearsal decides)

**Research date:** 2026-12-12
**Valid until:** 2026-12-19 for line numbers (the target files move whenever a Phase 85 plan commits); the decisions
and invariants hold for the phase.
