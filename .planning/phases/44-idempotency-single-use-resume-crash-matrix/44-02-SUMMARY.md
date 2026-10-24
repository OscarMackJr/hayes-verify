---
phase: 44-idempotency-single-use-resume-crash-matrix
plan: 02
subsystem: run-service
tags: [idempotency, consumption-ledger, single-use, IDEM-03, D44-01, D44-02, D44-03, R44-05]
requires:
  - hayes_verify.run_service_chain (consumption_record_for, consumption_document, consumption_name; 44-01)
  - hayes_verify.run_service_store (_require_root, _require_link_free, _publish_exclusive, _records_in)
provides:
  - store.publish_consumption / read_consumption / read_consumed_ids, STORE_LEDGER_NOT_INTACT, LEDGER_REFUSAL_CODES
  - entry._run_opened (shared post-open tail), entry._acquire_document (counted acquisition seam)
  - the ledger record published in a run immediately before CONSUMED
affects:
  - plan 44-04 (main() reads the ledger instead of frozenset())
  - plan 44-07 (resume calls _run_opened; R44-06 replaces the exit-33 answer to a ledger STORE_RECORD_EXISTS)
tech-stack:
  added: []
  patterns: [write-once exclusive-link ledger, never-skip ledger read, globals() call-time seam]
key-files:
  created:
    - tests/test_run_service_ledger.py
  modified:
    - src/hayes_verify/run_service_store.py
    - src/hayes_verify/run_service_entry.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions:
  - "R44-15: the realpath grep reads 166 (unchanged docstring) and 167 (code), both byte-identical to HEAD"
  - "R44-16: RSA- + 64 A is the refused over-long id; RSA- + 63 A is pinned as accepted"
  - "Private helper _require_authorization_id holds the id check so it runs before the root check"
metrics:
  duration: "about 46 minutes of execution (19:28Z to 20:14Z, 2026-10-24), excluding the S15 stop wait"
  completed: 2026-10-24
  tasks: 2
  files: 5
---

# Phase 44 Plan 02: Write-once consumption ledger at the consumption boundary Summary

The run store now has a write-once consumption ledger. Each authorization id is published once as
`<store_root>/consumed/<authorization_id>.json` through the existing exclusive `os.link` publish,
and a second publish of the same id is refused with `STORE_RECORD_EXISTS` whichever run attempts
it. The ledger is read back as a frozenset; a bad file refuses the whole read with
`STORE_LEDGER_NOT_INTACT` and is never skipped. In a run, the ledger record is published after the
input checks and immediately before CONSUMED. The run reaches that point through one shared tail,
`_run_opened`, which still holds the entry's only `except Exception`, and acquisition goes through
one counted seam, `_acquire_document`.

## Baseline and commits

- **N0 at start:** `git status --porcelain | wc -l` printed **268**. HEAD was `d291294d1c`,
  `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` gave EXIT=0, and no venv
  python process was running.
- **S15 stop during Task 1.** Nothing was committed and one file was left uncommitted, at sha256
  `c6f1533c...91b6e`. The developer ruled R44-15 and R44-16, recorded at `f6d63d6b56` in
  `44-RULINGS-EXECUTE.md`. I resumed from the uncommitted file, unchanged, with porcelain at 269.
- **Commit A, Task 1:** `cd64f9041d`. `git show --name-status` lists
  `M src/hayes_verify/run_service_store.py`, `M tests/suite_estimates.json`,
  `M tests/suite_shards.json` and `A tests/test_run_service_ledger.py`.
  - Porcelain after it was 268.
  - EXIT=0 for `pyproject.toml contracts .gitignore` and EXIT=0 for
    `pyproject.toml src schemas contracts .gitignore`.
  - `git diff --quiet HEAD~1 HEAD -- tests/test_run_service_store.py
    tests/test_run_service_store_gates.py tests/test_run_service_entry_gates.py` gave EXIT=0.
  - The conftest check printed 0.
- **Commit B, Task 2:** `aa199acaee`. `git show --name-status` lists
  `M src/hayes_verify/run_service_entry.py`, `M tests/suite_estimates.json` and
  `M tests/test_run_service_ledger.py`.
  - Porcelain after it was 268.
  - Both invariants gave EXIT=0.
  - `git diff --quiet HEAD~1 HEAD -- tests/test_run_service_entry.py
    src/hayes_verify/run_service_terminal.py schemas/run_service_terminal_record.schema.json
    docs/run_service/TERMINAL_RECORD_GOLDEN.json` gave EXIT=0.
  - The conftest check printed 0.

## Summary lines, verbatim

| Run | Output file | Summary line |
|-----|-------------|--------------|
| Task 1 single-file (estimate) | `44-02-ledger-single-a.txt` | `16 passed in 5.11s` |
| Sweep after Task 1 test file | `44-02-sweep-a.txt` | `1 passed in 60.08s (0:01:00)` |
| Task 1 verify | `44-02-a.txt` | `234 passed in 81.41s (0:01:21)` |
| Task 2 single-file (estimate) | `44-02-ledger-single-b.txt` | `21 passed in 20.76s` |
| Sweep after Task 2 test edit | `44-02-sweep-b.txt` | `1 passed in 59.31s` |
| Task 2 verify | `44-02-b.txt` | `141 passed in 206.70s (0:03:26)` |
| Post-commit gates (line length, shard partition, shard-6 tools, manifest pin, sweep) | `44-02-post.txt` | `46 passed in 85.90s (0:01:25)` |

The output files are in the session scratchpad
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/f25859e8-61d9-4a63-b574-4e534a5ee723/scratchpad`.
The 14 test functions collect as 16 tests and the 19 as 21, because two tests are parametrized
over `consumed` and `record`. The shard-6 `collected` (1735) and `seconds` (2923.06) figures are
unchanged.

## Pre-registered ground truth, confirmed

| Figure | Pre-registered | Measured |
|--------|----------------|----------|
| `grep -n "os.path.realpath(path)"` | 167 | `166 167`, both at HEAD and after commit A (R44-15). Lines 166, 167, 200 and 317 are byte-identical to HEAD, and the entry_gates pin passed in the Task 1 verify |
| `grep -n "\.absolute()"` | 200 317 | `200 317 ` |
| Names a clean run publishes, in order | the eleven names | `manifest.json`, `0001-RECEIVED.json`, `0002-VALIDATED.json`, `0003-AUTHORIZED.json`, `RSA-PHASE41-TEST-01.json`, `0004-CONSUMED.json`, `0005-ACQUIRING.json`, `0006-EVALUATING.json`, `package.json`, `terminal.json`, `0007-SEALED.json` (asserted literally by `test_a_run_publishes_its_ledger_record_before_consumed`) |
| Ledger record length and digest | 342, `beb795d1...a9d6` | 342, `beb795d130af5b62ae9914ef2c07acfb03afa7eacce7426f5c8078dcdb2fa9d6` (asserted) |
| Terminal record digest | `f92ab076...7874` | `f92ab076f7b340ee00a4b8473d5d08fcdd85c075bd60a429a325d7e959ff7874` (asserted) |
| Entry `except Exception` count | 1 | 1 (grep and AST) |
| `tests/test_run_service_entry.py` and `tests/test_run_service_store.py` | not edited | not edited (EXIT=0 above) |

## Acceptance greps

- Task 1:
  - The four function definitions grep prints `4`.
  - `os.unlink` prints `1`.
  - Lines added with unlink, rename, replace, removesuffix or an import print `0`.
  - `consumed/<authorization_id>.json` occurs `2` times.
  - The test file has `14` test definitions and `0` `with ... as monkeypatch`.
- Task 2:
  - The test file has `19` test definitions.
  - `def _run_opened(`, `globals()["_acquire_document"]`, `store.publish_consumption(` and
    `except Exception` each print `1`.

## Deviations from Plan

**1. [Plan text, ruling R44-15] The realpath grep prints 166 and 167, not 167**
- I found this in Task 1, at the pitfall check, and stopped under S15.
- At HEAD the grep also matches the `_normalised` docstring on line 166. Under the ruling, 167
  means the code line. Lines 166 and 167 are byte-identical to HEAD, and the entry_gates pin passes.

**2. [Plan text, ruling R44-16] The over-long id is `RSA-` + 64 `A`**
- The behavior block listed `RSA-` + 63 `A` as refused, but `AUTHORIZATION_ID_PATTERN` accepts it.
- Under the ruling, `test_a_planted_authorization_id_is_refused_before_any_path_is_built` refuses
  `RSA-` + 64 `A`. In a separate store it pins `RSA-` + 63 `A` as accepted by
  `publish_consumption` and read back by `read_consumption`. The pattern and the schema are
  unchanged.

**3. [Discretion, disclosed] A private helper `_require_authorization_id`**
- The plan names `_consumption_path` as the private helper. Its order also requires the id check
  before the record check and the root check, but `_consumption_path` needs a root.
- `_require_authorization_id` holds that check. `publish_consumption` and `read_consumption` call
  it first, and `_consumption_path` calls it again before building any path. It is private, adds
  no import and no `os.*` call, and does not reach `_write_manifest`.

**4. [Lint, fixed by hand] Two ruff findings in the first draft of the test file**
- B023 flagged loop-bound lambdas. I moved the three ledger calls into the helper `_ledger_codes`.
- Two lines needed reformatting; I fixed them by edit, with no `--fix`.

**5. [Wording] The `_run_opened` docstring does not spell `except Exception`**
- Its first draft did, which made `grep -c "except Exception"` print 2. It now says "its one
  handler of uncoded errors", so the grep counts only the handler and prints 1.

**6. [Interpretation] The docstring's sentence on `STORE_RECORD_EXISTS` is kept**
- Inside the replaced "Consumption" paragraph I kept "An identical request is refused by the
  store's STORE_RECORD_EXISTS on its manifest", because it is still true.

No other edit was made to an existing file. `main()` is unchanged and still passes `frozenset()`.
No runtime denial occurred. Each background run was read only after its completion notice, and
one test process ran at a time.

## TDD gate compliance

Both tasks are `tdd="true"`, but each test was committed together with the code it covers. Commit
A holds the store functions and the store tests; commit B holds the entry change and the entry
tests. There is no separate failing `test(...)` commit.

The RED legs are in memory, through the `monkeypatch` fixture parameter:
- `test_the_consumed_link_check_is_load_bearing` shows refused, then NOT_REFUSED with
  `_link_free` disarmed, then refused again.
- `test_the_ledger_write_is_load_bearing` shows the ledger name present, then absent with
  `publish_consumption` disarmed, then present again.

No tracked file was edited on disk to disarm anything.

## Known Stubs

None. `main()` still passing `frozenset()` is planned for plan 44-04. The exit-33 answer to a
ledger `STORE_RECORD_EXISTS` inside a run is planned for plan 44-07 (R44-06).

## Threat Flags

None outside the plan's register. The new file surface is `consumed/` below the injected store
root, covered by T-44-02, T-44-03, T-44-04 and T-44-04b.

## Self-Check: PASSED

- FOUND: tests/test_run_service_ledger.py
- FOUND: commit cd64f9041d
- FOUND: commit aa199acaee
