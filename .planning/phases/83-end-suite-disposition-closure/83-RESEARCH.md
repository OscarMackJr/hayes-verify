# Phase 83: End Suite & Disposition Closure - Research (round 2)

**Researched:** 2026-12-10
**Domain:** governed six-shard suite run, node-level classification, disposition table + check, ten small fixes (demo5 read model, Phase 78 driver, two test files)
**Confidence:** HIGH for the fixes and the suite mechanics (read from the tree at HEAD `bf41d209b2` and the Phase 79 records); MEDIUM for the table/check design (no precedent file exists for an END check; it is built from the Phase 80 and 83-01 checks).
**Scope of this document:** round 2 of D83-10 only. Round 1 (83-01 packet/check, 83-02 sitting) is executed and committed.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
(Copied from `83-CONTEXT.md` § Implementation Decisions. Every one was the developer's own selection through the orchestrator's `AskUserQuestion` on 2026-12-10; they settle process only and dispose of no item.)

- **D83-01: packet sitting, in the first plan.** Plan 83-01 measures each post-research item, writes the packet and a read-only sitting check, commits them alone before any question. The orchestrator then runs a blocking sitting, one question per item, options Accept and Fix in Phase 83. Never auto-approved, never answered by agent text. Record committed alone. All before the freeze. (30 routed items: CR81-WR-01..05, CR81-IN-01..07, CR82-WR-01..05, CR82-IN-01..05, K-1, K-2, CR82G-WR-01, CR82G-IN-01..05.)
- **D83-02: the three agent-pick carries are asked in the same sitting** (A3, OBS82-V-01, checker W-1 for 82-04), each its own question. An agent may recommend acceptance but may not record it.
- **D83-03: fixes go in a Phase 83 fix plan, before the freeze.** Every declined item becomes a FIX with a named test that is RED first; each carries the CLGOV-01 governance set in the verify set of any plan that adds a module or a test file; the fix plan comes before the pre-registration and freeze so the end suite still runs "after the last fix".
- **D83-04: an unregistered red after the freeze is a STOP, ruled one red at a time** (blocking checkpoint, Accept or Fix). A fix lands with a RED-first test; then only the shard or shards holding the touched files re-run, at a new frozen commit, recorded with the procedure's `--pass-number 2` next to pass 1. Whole-suite re-runs are not used for this.
- **D83-05: per-shard seconds are recorded, not written back.** `tests/suite_shards.json` changes only when the procedure's Re-sharding rule fires (3600 s or more).
- **Carried from Phase 79, not re-asked:** D79-01 keep-awake loop (process-scoped, disclosed in the run record); D79-02 on any shard at 3600 s or more, or any timeout red, read Kernel-Power 506/507 first, a stall is a STOP; D79-03 confirm `C:/temp/v67-run/store` and `C:/temp/v70-render/` exist before the freeze, a skip or fail on any store leg of `tests/test_demo5_real_render.py` is a STOP; D79-04 pattern: pre-registration record committed alone and that commit is the frozen commit; the orchestrator runs the shards in the background one at a time; no executor runs them; no commit lands while a shard runs.
- **D83-06: one file with two sections.** `.planning/v7.1-DISPOSITION.md`: § A holds exactly the 65 RESEARCH § 3 ids; § B holds R66-C07, R66-C08, RSG-STAGE-TWO, RSG-GATE plus every D83-01/D83-02 item. The check prints `ROWS 65`, `EXTRA <n>`, `PROBLEMS 0`; the § B id set must equal the list frozen in the 83-01 packet.
- **D83-07: a new check file; the Phase 80 check stays byte-identical.** `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`, own `--self-test` and answered-form rehearsal, run as `./.venv/Scripts/python.exe -B`, `.py.txt` under the lint-gate rule.
- **D83-08: a FIXED row needs a PASSED test in the end suite.** Beyond CLEND-02's four conditions the check reads the committed end-suite node record and each FIXED row's named test must show PASSED. The same record proves CLEND-01's "every CLD5/CLDRV/CLRS test passed" (closing CLDRV-02 and CLRS-03). The table is therefore written after the suite.
- **D83-09: the milestone closes after Phase 83 is verified, in v7.0's order** (audit, close rulings, close by hand with local tag `v7.1`, no push). Phase 83's plans end with the table and its check.
- **D83-10: planning runs in two rounds.** Round 2 plans any fix plan, the pre-registration and freeze, the orchestrator's background suite run, and the classify-and-table plan. Fix tasks are written against real rulings.

### Claude's Discretion
- File names under `.planning/phases/83-end-suite-disposition-closure/`, and the form of the packet and pre-registration; both must be machine-checkable.
- Whether the 79 classifier (`79-PREREG-CHECK.py.txt --classify`) is reused as it is, or copied into an 83 check.
- The agent's recommendation on each sitting question (recommendation only).
- The expected-PASS list in the 83 pre-registration: the R66-C07/C08 and RSG nodes, and every test named in CLD5, CLDRV and CLRS, extracted mechanically from REQUIREMENTS.md.

### Deferred Ideas (OUT OF SCOPE)
- The milestone audit, the close rulings and the close by hand (D83-09) come after Phase 83 is verified.
- Also out of scope per the Phase Boundary: any run, fetch, network access, push, merge, dispatch, activation or promotion; any edit to `CLAUDE.md`, `.gitignore`, a cited SUMMARY/VALIDATION/VERIFICATION file, or `.planning/v7.1-DISPOSITION-CHECK.py.txt`; new questions about the 65 rows.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| CLEND-01 | After the last fix the full governed six-shard suite runs in the background at a frozen commit and is compared node for node with the CLBASE-01 baseline; every red pre-registered, ruled at Phase 80, or ruled at a Phase 83 checkpoint; every CLD5/CLDRV/CLRS test PASSED. | § Suite Run Design (pre-registration schema, expected reds/passes, classifier reuse, compare against the 79 node set, stall and re-shard handling); § Validation Architecture rows V-CLEND-01a..e. |
| CLEND-02 | A disposition table accounts for all 65 § 3 rows plus baseline findings; each row FIXED / ACCEPTED / CLOSED; read-only check prints `ROWS 65` and `PROBLEMS 0`. | § Table and END-DISPOSITION-CHECK Design; § Validation Architecture rows V-CLEND-02a..f. |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Interpreter:** always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28; a sibling worktree shadows `hayes_verify`). The workflow's default `python -m ...` sniff must be substituted. [VERIFIED: CLAUDE.md]
- **Protected worktree (T-1-11):** never `git clean`, `git reset`, `git stash`, `git checkout --`; never `ruff check --fix` or repo-wide `ruff check src tests`; lint only the files a task edits. Porcelain baseline is **266** at HEAD (measured this session). [VERIFIED: `git status --porcelain | wc -l` = 266]
- **Threat-model rule:** every `mitigate` row in a plan's `<threat_model>` must name the executable check that enforces it (test function, schema constraint, command with its assertion) and, if the check does not yet exist, the task in that same plan that creates it; otherwise the row must be `accept` with a rationale. A `checkpoint:human-verify` is never auto-approvable and never satisfied by agent text.
- **Scope:** no live run, fetch, network, push, merge, dispatch, activation or promotion. The v4.1/v6.7 one-run amendments are spent. Every success criterion is checkable by fixture test, code inspection or written record.
- **Memory traps that apply to round 2** (from the MEMORY.md index): concurrent pytest runs delete each other's `tmp_path`; no `--basetemp` in the repo (the repo's `pyproject.toml` already sets `.pytest-temp`); a piped pytest exit code is the pipe's; executor watchdog kills a foreground command silent for 600 s; Modern Standby stalls; the context-monitor hook rewrites STATE.md; `gsd-sdk query` tracking is denied by `guard.py` (tracking is by hand); the guard also denies any command line containing the bare word `pytest` without `-m` (it denied a `grep -n "pytest" pyproject.toml` this session); Git Bash can crash at start-up with exit 5 `add_item` (nothing ran; relaunch or use PowerShell); `.planning/*.py` breaks the lint gate (use `.py.txt`); `gsd-sdk commit` with empty `--files` stages all of `.planning/` (always pass explicit paths); executors reach for `git checkout --` (name the hand-revert path in dispatch prompts); executors substitute ImportError for RED (make RED an assertion failure a hard acceptance condition); the plan-checker samples threat rows (demand a scripted every-row audit); parse the `<threat_model>` from the **last** block of a plan; byte-pin tests catch ruled test edits; a new `run_service_*` module turns four crash-matrix name lists red (this phase adds none); a Phase 15 discovery token in new src text reclassifies AUTH-04 (new src text here adds none).

## Summary

Round 2 has five pieces of work, in this order: (1) fix the ten items the developer ruled "Fix in Phase 83" (R83-01/02/03/13/14/15/16/17/23/25), each RED first; (2) a pre-registration plus freeze, committed alone; (3) the orchestrator-only background run of the six shards at the frozen commit, with the D79-01/02/03 handling; (4) classification against the pre-registration and against the 79 baseline node set; (5) the table `.planning/v7.1-DISPOSITION.md`, its new check `.planning/v7.1-END-DISPOSITION-CHECK.py.txt`, and their verification against the committed end-suite node record.

The ten fixes are small and independent of any new module or test file. **Six change code** (P83-01, P83-02 in `src/hayes_verify/demo5_read_model.py`; P83-13, P83-14, P83-23, P83-25 in `scripts/demo5_real_render.py`) and **four are test-only** (P83-03, P83-15, P83-16, P83-17). Nine of the ten named tests live in shard-1 files and one (P83-17) in shard-6. None adds a test file or a module, so the CLGOV-01 "four plus partition" set is not mandatory by its own trigger; it is cheap, and this document recommends running the partition test and the line-length gate anyway. No Phase 83 fix test file is byte-pinned by any `*-WOUT-EDITS.json` (verified: no `demo5` string appears in `tests/test_ems_v2_output_regen.py`, and the candidate paths are run-service outputs).

The principal planning risks are not in the fixes. They are: (a) **shard-3 sits 15.09 s under the 3600 s re-shard line** (3584.91 s at Phase 79), so the end suite can fire the Re-sharding rule by noise alone, which D83-05 and the R80 "Close" ruling on R72-E23 leave governed "as written" (a pass 2 of all six shards, ~5.5 h more, and a signed manifest edit); (b) `measure-record` and `union-check` **refuse** unless the failed set equals the tool's built-in expected list, which the end suite's 11 expected reds do not equal, and the Phase 79 in-memory rebind (R79-01, R79-03) was ruled for Phase 79 only; (c) D83-04's partial re-run (only the shards holding touched files) cannot be recorded by `measure-record`, which requires all six shard outputs per pass; (d) a classifier that matches nodes by exact string must handle the one parametrised CLD5 test (`test_malformed_inputs_refuse_with_a_code`, 9 ids) and node ids that contain spaces.

**Primary recommendation:** plan two fix plans (83-03 read model, 83-04 driver + retained-gates test), then 83-05 pre-registration + freeze (committed alone, with a copied `83-PREREG-CHECK.py.txt`), 83-06 the orchestrator's run (never an executor), 83-07 classification + run record + table + END check. Make every test-only item's RED an in-memory mutant the new test itself must catch, and make every code item's RED an assertion failure against BASE recorded verbatim.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Refuse malformed run records with a code (P83-01/02) | `src/hayes_verify/demo5_read_model.py` (library) | tests/test_demo5_read_model.py | the read model owns `READ_RECORDS_UNREADABLE`; callers (driver) only book the class name |
| Driver exit set 0/2/3/4/5/6, no traceback (P83-13/14/23) | `scripts/demo5_real_render.py` (CLI driver) | tests/test_demo5_real_render_driver.py | the driver is the only process boundary that prints; the exit set is its contract (SC1, D82-02) |
| Output-dir overlap fail-closed (P83-25, P83-15) | driver `output_overlap_problems` | driver test, `main` legs | pure function inside the driver; `main` supplies the three roots |
| Test-only strengthening (P83-03/15/16/17) | tests | none | no behaviour change; the proof is a mutant the test must catch |
| Suite execution | orchestrator session (background process) | `scripts/suite_shard_tools.py` helpers | D40-16 / D79-04: never an executor, one process at a time |
| Classification and comparison | committed `.py.txt` checks run by `./.venv/Scripts/python.exe -B` | `79-PREREG-CHECK.py.txt`, `72-WREG-CLASSIFY.py.txt` (by runpy, sha-pinned) | read-only, standard library, rules on nothing |
| Disposition table | `.planning/v7.1-DISPOSITION.md` (record) | END check (`.py.txt`) | records are checked by code, never by prose |

## Standard Stack

No package is installed or upgraded in this phase. Everything below is already in the repository's venv. [VERIFIED: `./.venv/Scripts/python.exe -m pytest --version` = pytest 8.4.2; Python 3.12.10]

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python | 3.12.10 (`./.venv/Scripts/python.exe`) | every command, every check | CLAUDE.md interpreter binding; `json.loads(b"["*200000)` raises `RecursionError` here (measured) |
| pytest | 8.4.2 | the new tests and the suite | repo standard; invoked `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (the netblock plugin is part of every governed command) |
| `scripts/suite_shard_tools.py` | repo file | `collect-check`, `union-check`, `measure-record` | the procedure's own helper; it starts no test run |
| `.planning/phases/79-.../79-PREREG-CHECK.py.txt` + `72-WREG-CLASSIFY.py.txt` | repo files | classify a pass against a pre-registration | CLASS72 is loaded by `runpy` after a sha256 pin (`834ba514...`) |

### Supporting
| Item | Purpose | When to Use |
|------|---------|-------------|
| `C:/temp/v71-p79/79-keepawake.ps1` (sha256 `7428e356...`), `79-kp-strict.ps1` (sha256 `44a09966...`) | keep-awake loop; Kernel-Power 506/507 read | copy to `$SP = C:/temp/v71-p83` (exists); the 79 record shows how each was verified |
| `83-SITTING-CHECK.py.txt --tally` | prints the machine list of FIXITEM / ACCEPTITEM lines | the single source for the 10 fix items and the 23 accepted rulings (verified output below) |
| `.planning/v7.1-DISPOSITION-CHECK.py.txt` | pattern source only (parsers, `git_resolves`, answered-form builder) | read, copy patterns, **never edit** (D83-07) |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Copy `79-PREREG-CHECK.py.txt` into `83-PREREG-CHECK.py.txt` | Call the 79 file unmodified with `--classify --prereg 83-PREREG.json --pass-dir ... --compare72 79-WREG-BASELINE.txt` | Works for `--classify` (it reads `rec["sources"]`, not its own `SOURCE_PINS`; `79-WREG-BASELINE.txt` has the same `OUTCOME node` line format as 72-WREG-FINAL) but `--check-record`, `--freeze` and `rederive()` are bound to PH79 constants and to V79-W1's stale `tests/suite_shards.json` pin, and CHANGE lines print "72 -> 79". **Recommend the copy** (own self-test, own freeze rule, own `--compare79`). |
| `measure-record` for the run record | Build the 83 run record from the counted summary lines by code | `measure-record` REFUSES on the end suite's failed set (see Pitfall 3) unless the V62 list is rebound in memory, which needs a new developer ruling. **Recommend no `measure-record`**, with the open question below. |

**Installation:** none. **Package Legitimacy Audit:** not applicable. No external package is recommended, so no `slopcheck` run was needed. Packages removed: none. Packages flagged `[SUS]`: none.

## Architecture Patterns

### System Architecture Diagram (round 2 data flow)

```
 83-SITTING-RULINGS.md (C83-S 01cb9789e8)
        | --tally -> 10 FIXITEM lines (id, ruling, named test)
        v
 [83-03 fix plan: read model]   [83-04 fix plan: driver + retained-gates test]
   RED (assertion, verbatim) -> minimal fix -> GREEN -> file-level verify set -> pin test last
        |                                   |
        +---------------+-------------------+
                        v
 [83-05 pre-registration]  83-PREREG.json + 83-PREREG-CHECK.py.txt  (committed ALONE = frozen commit F)
        |   inputs: v6.6-RULED-REDS.json, 72-WREG-EXPECTED.txt, REQUIREMENTS.md (CLD5/CLDRV/CLRS names),
        |           the 10 FIXITEM tests, 79-WREG-BASELINE.txt (committed 79 node record)
        v
 [83-06 orchestrator run] preconditions -> keep-awake -> collect-whole + collect-shard x6 -> collect-check
        |    -> shard-1 .. shard-6 (background, one at a time, 7200000 ms) -> .exit files + summary lines
        |    -> Kernel-Power read per window -> union-check (expected "failed set differs")
        v
 [83-07 classify + record + table]
        classify --prereg 83-PREREG.json --pass-dir <pass-1> --compare79 79-WREG-BASELINE.txt  -> FINDINGS n
        83-WREG-END.txt (node record, committed)  ->  83-RUN-RECORD.md
        .planning/v7.1-DISPOSITION.md (§ A 65 rows, § B 37 ids)  --END check-->  ROWS 65 / EXTRA n / PROBLEMS 0
        any unregistered red -> STOP checkpoint (D83-04) -> Accept | Fix (RED first) -> re-run touched shards only
```

### Recommended plan shape
```
83-03-PLAN.md  fix plan A: demo5 read model        (P83-01, P83-02, P83-03)         files: src/hayes_verify/demo5_read_model.py, tests/test_demo5_read_model.py
83-04-PLAN.md  fix plan B: driver + gates test     (P83-25, P83-13, P83-23, P83-14, P83-15, P83-16, P83-17)
                                                    files: scripts/demo5_real_render.py, tests/test_demo5_real_render_driver.py, tests/test_run_service_retained_gates.py
83-05-PLAN.md  pre-registration + 83-PREREG-CHECK + freeze (committed alone)        (never edits src/tests/scripts)
83-06-PLAN.md  orchestrator-only run (autonomous: false; never dispatched to an executor)
83-07-PLAN.md  classification, run record, table, END check, verification
```
Fix plan A and B touch disjoint files but must run sequentially (never two pytest processes). Fix plans add **no module and no test file**, so no `tests/suite_estimates.json` or `tests/suite_shards.json` edit is needed.

### Pattern 1: RED for a code fix = an assertion failure against BASE, recorded verbatim
**What:** run the new named test against unmodified BASE; the failure must be an `AssertionError` (or a pytest failure by comparison), never `ImportError`, `NameError`, `AttributeError`, `KeyError` or a collection error. Wrap the call under test with the file's existing outcome helper (`_outcome`, `_raised_by`, `_code_of`) so a raised exception is compared, not propagated (Phase 82-04 precedent: "Every new leg was RED at BASE by an assertion failure, recorded verbatim"). [CITED: 82-04-PLAN.md must_haves]
**Example (P83-01), in-file helpers only:**
```python
# Source: tests/test_demo5_read_model.py helpers _build, _raised_by (lines 172, 1179)
def test_a_deeply_nested_run_record_is_refused_unreadable(plain, monkeypatch) -> None:
    deep = plain._replace(terminal=b"[" * 200000)
    raised = _raised_by(_build, deep)
    assert type(raised) is read_model.ReadModelRefused, repr(raised)   # BASE: RecursionError
    assert raised.code == "READ_RECORDS_UNREADABLE"
    assert str(raised).startswith(UNREADABLE_PREFIX)
    assert str(raised)[len(UNREADABLE_PREFIX):] in _source_strings()  # fixed detail text from the source
    # in-memory disarm leg: plain json.loads stands in for _loads
    monkeypatch.setattr(read_model, "_loads", lambda data: json.loads(data))
    assert isinstance(_raised_by(_build, deep), RecursionError)
```

### Pattern 2: RED for a test-only fix = an in-memory mutant the test itself must catch
**What:** the code under test is already right, so a new test passes against BASE. The only honest RED is the test's own disarm leg: build the mutant in memory (a monkeypatched seam, a `Path.unlink` no-op, a source text with one rule removed) and assert the test's predicate goes red on the mutant and green on the real code. Memory trap "executors substitute ImportError for RED": make "each disarm leg proven red, each restore proven green" a hard acceptance condition in the plan. Do not write the mutant to disk (the classifier denies on-disk disarm legs).
**Example (P83-16, no `exec`, no `DRIVER` rebinding):**
```python
# test_deliver_leaves_no_partial_on_failure -- uses only DRIVER["deliver"], RenderResult._replace, Path monkeypatches
result = DRIVER["render_checked"](case.inputs, store_roots=_roots(case), figures=case.figures)
bad_hash = result._replace(sha256="0" * 64)                  # forces the "written bytes differ" branch
errors_only = result._replace(errors=("x: E",))              # counts all 0, refusal None, text present
assert not any(result.counts.values()) and result.refusal is None and result.text is not None
assert DRIVER["deliver"](errors_only, out_a, "r.md") == "refused: not clean"   # only the `or result.errors` clause can refuse
# replace failure, in memory:
monkeypatch.setattr(Path, "replace", _raise_oserror)         # then restore with monkeypatch.undo()
assert _outcome(DRIVER["deliver"], result, out_b, "r.md") == "OSError" and _files(out_b) == []
# disarm the cleanup: Path.unlink no-op -> the .partial must now remain (proves the `finally` is what removes it)
```

### Pattern 3: Pre-registration + classify (79 precedent, adapted)
**What:** a JSON record with the same keys as `79-PREREG.json` (`expected_red`, `expected_red_timeout_only`, `expected_pass`, `expected_absent`, `known_skips`, `watch`, `run_order`, `sources` with sha256 pins, `rulings`, `base_commit`, `ceiling_seconds`, `manifest_at_freeze`, `predictions`), generated by code from committed sources and re-derived by the check (`rederive()` in the 79 check). Committed alone, together with its check; that commit is the frozen commit (D79-04, D83-05). Verified shape: [VERIFIED: 79-PREREG.json keys, read this session].

### Anti-Patterns to Avoid
- **Editing the parametrisation of an existing CLD5 test to add the deep-nesting plant.** The review suggests adding a `deeply_nested` plant to `UNREADABLE_PLANTS`; that changes the node set of the CLD5-01 named test `test_malformed_inputs_refuse_with_a_code` (9 ids today) and the load-bearing leg. R83-01 names a separate test; write the separate test and leave `UNREADABLE_PLANTS` alone.
- **Fixing more than the ruling named.** A ruling covers only what its question named (memory). R83-01 names `_loads`; the older `_parse_consumption` gap and the `importlib.import_module` evasion in CR82-WR-05 are not ruled "Fix". Do not widen.
- **A coarse guard that makes a sibling test green.** If P83-14's wrapper around the whole `check_counts` call lands before P83-23, a `claim_values` failure is already booked (as `checks`) and P83-23's RED vanishes. Pre-register, per item, the exact `error <step>: <Class>` line the test asserts, and order the tasks so each RED is real (see Fix Specifications).
- **Reading the real store in fix tests.** The driver test file's AST guards (`unguarded_main_calls`, `module_root_reads`) forbid any `DRIVER["main"]` call outside `_run_main` without the three root keywords, any read of `DRIVER["STORE_ROOT"]`-class constants, a bare `DRIVER` load that is not `DRIVER[...]`/`DRIVER.get(...)`, `__kwdefaults__`/`__defaults__`/`__globals__`, and any `run_path` call but the one assignment. All fixes must be tested over `tmp_path` fixture stores.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Parsing pytest `-rA` output into node outcomes | a new parser | `72-WREG-CLASSIFY.py.txt` via `runpy` (`parse_output`, `norm`, `node_of`, `counts_agree`, `STRENGTH`, `OUTCOMES`) as `79-PREREG-CHECK.py.txt` does | node ids contain spaces and brackets; the existing parser handles them, and a naive `\S+` regex mis-reads parametrised ids (this session's own node diff produced 223 false "gone" nodes that way) |
| Same-suite proof and partition check | custom comparison | `suite_shard_tools.py collect-check` and `union-check` | already encode the whole-tree vs six-shard set equality |
| Deep JSON `RecursionError` handling | a depth counter or custom parser | `except (ValueError, RecursionError)` around `json.loads` | one line; matches the review's own fix |
| Atomic write with cleanup | new helper | the existing `deliver` (`.partial` + re-hash + `replace` + `finally unlink`); only contain it in `main` | `deliver` already has the right shape; the defect is that nothing catches its failures |
| Table/record parsers | new grammars | patterns from `v7.1-DISPOSITION-CHECK.py.txt` and `83-SITTING-CHECK.py.txt` (section parser, `git_resolves`, relay-line check, answered-form builder, `--self-test`) | proven across two sittings; copy, never edit |
| Keep-awake / Kernel-Power | new scripts | the two committed-by-hash 79 scripts | their sha256 values are in `79-RUN-RECORD.md`; reuse keeps the disclosure identical |

**Key insight:** every artifact this phase needs already has a precedent file; the work is adaptation under exact constraints (frozen id lists, hash pins, committed-alone commits), not invention.

## Fix Specifications (the 10 items)

All line numbers are HEAD `bf41d209b2` and were read this session. "Shard" is from `tests/suite_shards.json` (shard-1 holds test_demo5_read_model.py, test_demo5_real_render_driver.py and test_demo5_real_render.py; shard-6 holds test_run_service_retained_gates.py). None of the ten named tests exists yet. [VERIFIED: `git grep` of each name in `tests` returned nothing; the 83-01 packet records the same.]

| Item | Finding source | Src site at HEAD | Named test (file, shard) | Kind |
|------|---------------|------------------|--------------------------|------|
| P83-01 CR81-WR-01 | 81-REVIEW.md:66 | `src/hayes_verify/demo5_read_model.py:163-168` `_loads` catches `ValueError` only | `tests/test_demo5_read_model.py::test_a_deeply_nested_run_record_is_refused_unreadable` (shard-1) | code |
| P83-02 CR81-WR-02 | 81-REVIEW.md:85 | `demo5_read_model.py:485` `schema = _loads(SCHEMA_PATH.read_bytes())` | `...::test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record` (shard-1) | code |
| P83-03 CR81-WR-03 | 81-REVIEW.md:98 | test `test_the_condition_code_shape_rule_is_load_bearing` at `tests/test_demo5_read_model.py:1557` | `...::test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch` (shard-1) | test-only |
| P83-13 CR82-WR-01 | 82-REVIEW.md:168 | `scripts/demo5_real_render.py:520` (`output_dir.iterdir()` on a file-valued `--output-dir`), `:393-414` `deliver`, `:556` | `tests/test_demo5_real_render_driver.py::test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback` (shard-1) | code |
| P83-14 CR82-WR-02 | 82-REVIEW.md:199 | `demo5_real_render.py:239-314` `check_counts` preamble (`:263-278`) unguarded; `:360` `first.encode("utf-8")`; `:367-375` call unguarded | `...driver.py::test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback` (shard-1) | code |
| P83-15 CR82-WR-03 | 82-REVIEW.md:231 | `tests/test_demo5_real_render_driver.py:124-158` `_driver_case` nests the roots under `base/retained` | `...driver.py::test_each_root_alone_overlapping_is_refused_by_main` (shard-1) | test-only |
| P83-16 CR82-WR-04 | 82-REVIEW.md:256 | `demo5_real_render.py:393-414` `deliver` (`.partial`, `or result.errors`) | `...driver.py::test_deliver_leaves_no_partial_on_failure` (shard-1) | test-only |
| P83-17 CR82-WR-05 | 82-REVIEW.md:273 | `tests/test_run_service_retained_gates.py:126-191` `labels_retained_use_problems` | `tests/test_run_service_retained_gates.py::test_each_labels_retained_use_rule_fires_alone` (shard-6) | test-only |
| P83-23 K-1 | 82-REVIEW.md:62 | `demo5_real_render.py:291-293` `claim_values(text)` evaluated outside `_guarded` | `...driver.py::test_a_claim_values_failure_is_a_hit_not_a_traceback` (shard-1) | code |
| P83-25 CR82G-WR-01 | 82-REVIEW-GAPS.md:94 | `demo5_real_render.py:447-468` `output_overlap_problems` applies the drive-letter rule to the output dir only | `...driver.py::test_a_non_plain_root_spelling_is_refused_by_the_overlap_check` (shard-1) | code |

### P83-01 (read model, `_loads`)
- **RED (assertion at BASE):** `_raised_by(_build, plain._replace(terminal=b"[" * 200000))` returns a `RecursionError` instance at BASE (measured on the venv interpreter: `json.loads(b'['*200000)` raises `RecursionError`, an MRO `RuntimeError`, not `ValueError`). The test asserts `type(raised) is read_model.ReadModelRefused`; BASE fails that assertion. [VERIFIED: probe run this session]
- **Fix:** `except (ValueError, RecursionError):` in `_loads` (`demo5_read_model.py:166`), same fixed detail string `"a run record is not JSON"` (the existing `test_malformed_inputs_refuse_with_a_code` requires the message tail to be a source string constant; do not introduce a new message).
- **Do not** edit `UNREADABLE_PLANTS`. **Optional, not ruled:** `_parse_consumption` (`:222-229`) has the same older gap; leave it, and list it as an uncarried note.
- **Disarm leg:** `monkeypatch.setattr(read_model, "_loads", lambda data: json.loads(data))` then expect `RecursionError`; `monkeypatch.undo()` then expect the coded refusal (the existing `test_the_unreadable_rules_are_load_bearing` is the in-file model: it must keep passing).
- **Pin:** touches demo5 src; real-render pin `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` (sha256 `6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16`, 68269 bytes) goes in the fix plan's **last** verify set (R80-40 precedent; at Phase 81 it ran in 1.29 s, 4 nodes with the R81-P3 hygiene nodes in 7.37 s). `tests/test_demo5_purity.py` (CLOSURE_PINS unchanged) must also run; the change adds no import and no first-party edge.

### P83-02 (read model, schema load)
- **Fix:** replace line 485's `_loads(SCHEMA_PATH.read_bytes())` with plain `json.loads(SCHEMA_PATH.read_bytes())` (`json` is already imported), "as at BASE" per the ruling's option text. (Alternative in the ruling text, "given its own code", is also admitted; the plain form is the minimal one.)
- **RED:** point `read_model.SCHEMA_PATH` (a module global read at call time) at a tmp file holding `b"not json"` with `monkeypatch.setattr`, then `_raised_by(_build, plain)`. At BASE this is a `ReadModelRefused` with code `READ_RECORDS_UNREADABLE`; the test asserts the result is **not** that (`not (isinstance(raised, read_model.ReadModelRefused) and raised.code == "READ_RECORDS_UNREADABLE")`) and, after the fix, that it is a `ValueError` that is not a `ReadModelRefused`. Add the positive control (`_build(plain)["controls"]` with the real schema) and a restore leg.
- Pin test in the last verify set.

### P83-03 (test-only, GI-02 load-bearing leg)
- **What exists:** `test_the_condition_code_shape_rule_is_load_bearing` (line 1557) disarms `_condition_code_problem` with only the repeat plant, which the schema's `uniqueItems` also refuses. The new test runs the leg over the branches with no downstream net: `["CRITERION_MATCHED", 7]` (non-str) and `["CRITERION_MATCHED", "criterion_matched"]` (pattern mismatch), plus `[None]`/`["CRITERION_MATCHED", None]` if wanted (all are in `CONDITION_CODE_PLANTS`), asserting on a recorder over `_category_qualifier` / `_resolve_condition_codes` exactly as `test_a_null_or_repeated_condition_code_is_refused_before_lookup` does (line 1523).
- **RED = mutant:** the leg must go red against an in-memory mutant `_condition_code_problem` that keeps only the repeat branch (`lambda codes: "a condition code is repeated" if codes and len(codes) != len(set(codes)) else None`). Because the real code satisfies the test, record RED as: with that mutant the test's predicate asserts the lookup recorder **saw** the codes (a failure of the "refused before lookup" property), proved by a helper that returns a boolean the test then asserts both ways.
- Use only `monkeypatch` as the fixture parameter name. **Never bind `monkeypatch` by `as monkeypatch`** or use `sys.modules`/`globals`/`importlib`/`exec`/`eval` (the demo1b consumption sweep, rules (u) and (l)). The file already uses `pytest.MonkeyPatch` parameters; follow it.

### P83-13 (driver, file-valued `--output-dir` and `deliver` failures)
- **BASE behaviour:** a file-valued `--output-dir` raises `NotADirectoryError` at `:520` (`output_dir.exists() and any(output_dir.iterdir())`; measured: `iterdir()` on a file raises `NotADirectoryError`). A failing `mkdir`/`write_bytes`/`replace`/hash-mismatch inside `deliver` propagates out of `main` at `:556`. Both end in a traceback and exit 1, with a path in the message. [VERIFIED: probe + code read]
- **Fix (keep the D82-01 order and the exit set exactly 0/2/3/4/5/6):** in `main`, `if output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir())): print("refusal: OUTPUT_DIR_NOT_EMPTY"); return 5` (a file-valued dir reuses the existing refusal line), and wrap the final `deliver` in `try/except Exception` that prints only `"error deliver: " + type(error).__name__` (use `_error_entry("deliver", error)`) and returns 5. `deliver` itself keeps its contract (returns strings; two existing tests call it directly).
- **RED:** (a) `_outcome(_run_main, file_path, case)` is `"NotADirectoryError"` at BASE, assertion `== 5` fails; (b) monkeypatch `Path.replace` in memory to raise `OSError(str(tmp_path))`; at BASE `_outcome(_run_main, out, case)` is `"OSError"`. After the fix assert exit 5, `"Traceback"` and `str(tmp_path)` absent from stdout and stderr (capsys), `_error_lines(out) == ["error deliver: OSError"]`, and `_files(out) == []`.
- The driver test must go through `_run_main`; do not call `DRIVER["main"]` elsewhere.

### P83-25 (driver, non-plain root spelling) — a reproduced fail-open
- **Reproduced this session** (`output_overlap_problems(root/out, [root_spelling])` on a local scratch dir, loopback only): plain root -> 1 problem; `\\?\`+root -> `[]`; `\\localhost\C$\...` -> `[]` (fail-open). Also `root:x` and `root:x\out` -> `[]` (that is CR82G-IN-01, **accepted**, R83-26; do not fix it here). [VERIFIED: probe_overlap.py output]
- **Fix:** apply the drive-letter rule to every root, lexically and resolved: collect `Path(root).drive` and `Path(root).resolve().drive` for each root, add `_NOT_DRIVE_LETTER` once if any drive (output or root) is not `X:`, and compare `target.is_relative_to(resolved_root)` using the same resolved roots. Reusing the existing fixed phrase `_NOT_DRIVE_LETTER` is what the review and the existing tests assume; the phrase says "output directory" (a wording blemish only; a new constant is the planner's pick, not required).
- **RED:** `overlap(plain_output_inside_root, [Path("\\\\?\\" + str(root)), ...])` returns `[]` at BASE; the test asserts `NOT_DRIVE_LETTER in problems` and that no problem names a path (`str(root)`/`root.name` absent), for both the verbatim and `\\localhost\C$` spellings, and also asserts a plain root still gives no `NOT_DRIVE_LETTER`. Existing legs in `test_the_output_dir_may_not_overlap_an_input_root` must stay green (they pass plain roots).
- Real-driver reachability stays low (REPO_ROOT verbatim is refused first by the shadow check, exit 6), which is why this is a unit-level test over the function.

### P83-23 (K-1) and P83-14 (CR82-WR-02): order matters
- **K-1 site:** `claim_values(text)` is evaluated while building the `counts` dict (`:291-293`), outside `_guarded`, so a raising `claim_values` escapes `check_counts`.
- **Constraints from existing tests:** `test_each_imported_detector_is_called` (tests/test_demo5_real_render.py:547) requires every imported detector to be an `ast.Call` target or the first positional argument of a `_guarded(...)` call, forbids the driver from *defining* a function named like a detector (`defined.isdisjoint(names)`), and counts 11 detector wrappers by monkeypatching the module attributes (`claim_values` lookup happens at call time inside `check_counts`; keep the `from demo5_report_support import claim_values, redaction_problems` import inside the function). Do not add an import (`IMPORT_ALLOWLIST`).
- **Recommended K-1 fix:** compute the limitation hit through a guarded call whose name is stable, e.g. a module-level helper `_limitation_hits(text, sentence)` that calls `limitation_problems(claim_values(text), sentence)` and is passed to `_guarded`, so the booked line is `error _limitation_hits: PlantedError` (the plan must pre-register this exact string; `_guarded` names the entry by `call.__name__`).
- **K-1 test:** `monkeypatch.setattr(support, "claim_values", raiser)` (the module is imported in the driver test as `support`), then `_run_main(out, case)`; assert exit 3, `_error_lines(out) == ["error _limitation_hits: PlantedError"]` (or the pre-registered name), no `Traceback`, no `str(tmp_path)`, no secret value, `_files(out) == []`. At BASE: `_outcome(_run_main, ...)` is `"PlantedError"` (assertion `== 3` fails).
- **P83-14 fix:** (i) guard the `check_counts(...)` call in `render_checked` (`:367`): `try: counts = check_counts(...) except Exception as error: return _errored("checks", error)`; (ii) move `encoded = first.encode("utf-8")` (`:360`) inside a `try` that books `_errored("render", error)` for a non-`str` render result or a lone surrogate. Leave `_errored`'s `figures` booking alone (CR82-IN-01 is accepted, R83-18; do **not** restructure `derived`).
- **P83-14 RED:** make the *preamble* fail without touching `claim_values`: a counter-wrapped `read_model.build_results` that returns `{"controls": [{}]}` (malformed) on its first call (`render_checked` line 346) and the real result afterwards, because the default renderer calls `build_results` itself. At BASE `_outcome(_run_main, ...)` is `"KeyError"`; after the fix exit 3 and `_error_lines(out) == ["error checks: KeyError"]`. Add a second leg: `render_fn=lambda **inputs: 7` (non-str, equal twice) gives `AttributeError` at BASE and `error render: AttributeError` after.
- **Task order (each RED must be real):** do P83-23 before P83-14. If P83-14's whole-call guard lands first, a `claim_values` failure is already contained and P83-23's RED disappears unless its assertion names the finer step line, which is why the exact lines are pre-registered per item.

### P83-15 (test-only, sibling roots)
- **Measured this session (scratch pytest outside the repo, `-p tests.aa4_suite_netblock -p no:cacheprovider`):** copying `case.retained_parent / "set"` to a sibling directory and using `case._replace(retained_parent=sibling)` gives three disjoint roots; a clean `main` returns 0 and writes one file; each root alone (output `root/"out-not-yet"`) returns 5; the retained bytes are equal after the copy; replacing one root by an unrelated directory changes the outcome from 5 to an uncaught store error (`StoreRefusedError` for the store and repository slots, `FileNotFoundError` for the retained slot), which is the in-memory per-root disarm. [VERIFIED: probe run, `1 passed in 0.80s`, porcelain still 266]
- **Design:** build the sibling layout inside the new test (do not change the shared `_driver_case`/module fixture, which other legs rely on). For each of the three roots assert exit 5 and `refusal: OUTPUT_DIR_OVERLAPS_INPUT`, no listing line, nothing written; then disarm that root's keyword (point it at an empty sibling) and assert exit != 5 using `_outcome` so a raised class name is compared, not propagated (use `_outcome(_run_main, target, own, **{keyword: elsewhere})`).
- RED = mutant (Pattern 2). The exit-4 store-only and retained-only legs from the review text are beyond the ruled test name; add only if cheap.

### P83-16 (test-only, `deliver`)
- At BASE `deliver` already cleans up (`finally: partial.unlink(missing_ok=True)`) and already refuses `result.errors`; the test documents both. See Pattern 2. Two proofs by construction: (a) an errors-only result with all counts zero, `refusal None` and `text` set can only be refused by the `or result.errors` clause; (b) with `Path.unlink` patched to a no-op the `.partial` file remains, proving the `finally` is load-bearing. Both without `exec` and without touching `DRIVER` as a bare name.

### P83-17 (test-only, `labels_retained_use_problems` plants)
- The checker has eight rules (another import form; alias count not one; non-Load context; call through the alias; read set not the pinned three; any other use of the alias; a demo3 build in a top-level function; any `build_document` call). Existing plants prove four. Build in-memory plants from the real labels source (`(SOURCE_DIRECTORY / LABELS_MODULE).read_text`) and assert **exactly** the expected problem list for each:
  - rule 1: append `import hayes_verify.run_service_retained` (unaliased); expect one "imports ... another way";
  - rule 2: remove the aliased import line (zero aliases); expect "0 aliased imports ..., not one" only (the alias loop does not run);
  - rule 3: append `retained.WORKFLOW_SLOTS = ()`; expect one "is not a read";
  - rule 4: existing call plant;
  - rule 5: a missing read (replace one `retained.ORIGIN_RETAINED` read) and a fourth read;
  - rule 6: existing bare-use plant;
  - rule 8 alone: a module-level `build_document(...)` call outside any function (the `_callers_of_the_build` rule only walks top-level `FunctionDef`s);
  - rule 7: **cannot fire alone**: `_is_build_call` requires the attribute name `build_document` on `fixture_run`, so any plant that satisfies rule 7 also satisfies rule 8. The review's "rule 7 alone" is unachievable without changing the checker; the test should assert the honest figure (a build in a function yields exactly the two lines for rules 7 and 8) and record why.
- Obey the file's "fragments" rule: do not write a literal `fixture_run.build_document(` in this file's text (another sweep reads it); build it from fragments as `_planted` and `test_the_labels_retained_use_check_is_load_bearing` do. Out of ruled scope: the `importlib.import_module("hayes_verify.run_service_retained")` evasion.

### Which files share a verify set
- Shard-1 files edited: `tests/test_demo5_read_model.py`, `tests/test_demo5_real_render_driver.py`. Shard-6: `tests/test_run_service_retained_gates.py`. Src/script edited: `src/hayes_verify/demo5_read_model.py`, `scripts/demo5_real_render.py`.
- **Per-task:** the new node alone, then its whole file. **Per plan, last set:** whole edited test files, `tests/test_demo5_purity.py`, `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` plus the other two store legs only if the plan wants OA-D7810 evidence (the real-render legs are suite-only under D78-10; the R80-40 override covers the pin), `tests/test_lint_line_length_regression.py`, `tests/test_suite_shard_partition.py`, `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`, and the two consumption sweeps `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` and `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` after every test-file edit (each ~20 s; memory: they live in another shard and go red only in the full suite). Run `ruff check` on exactly the files the task edits; the line-length gate (100 columns) sweeps tracked `src/` and `tests/` only, not `scripts/`.
- The driver edit also changes the real-render path (`render_checked`); include the pin test in the driver plan's last set as well.
- **Counts:** the AST floor (`test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`) is far from binding (recorded vs floor: shard-1 311/245, shard-6 3684/1943). Adding ten test functions needs **no** manifest edit. Expected collect-only total at the freeze: HEAD collects 10040 (measured this session), so **10050** if the ten tests are plain functions and nothing else is added; the pre-registration should pin that figure and the check should compare it.

## Suite Run Design

### Pre-registration content (83-PREREG.json)
Same schema as `79-PREREG.json` (read this session). Contents:
- **expected_red (11):** R66-C01..C06 and C09..C12 (from `.planning/v6.6-RULED-REDS.json`, `disposition == REBASELINED`, `expected_outcome == FAILED`; the 79 prereg lists exactly these 10) plus R71-E1 (`tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`, from `72-WREG-EXPECTED.txt` lines `PRIOR <node> ## R71-E1`). [VERIFIED: 79-PREREG.json `expected_red` has 11 entries; CONTEXT "Facts measured".]
- **expected_red_timeout_only (2):** the two `tests/test_demo0_terminal_determinism.py` DEMO0-TIMEOUT ids (R80-13 ruled Accept). The 79 classifier accepts PASSED (`PASS_OK`) or a `subprocess.TimeoutExpired`-only FAILED. Both passed at 79.
- **expected_pass:** the four formerly-red findings (R66-C07, R66-C08, RSG-STAGE-TWO, RSG-GATE), the three OA-D7810 store legs, the three GONE72 rename targets, **every test named in CLD5, CLDRV and CLRS (below), and the ten FIX tests**, de-duplicated by node id.
- **expected_absent:** the three 72 renames (as in 79).
- **known_skips:** the one Phase 39 id in `union_problems` (`tests/test_demo1a_run_entrypoint.py::test_the_byte_unchanged_pin_fires_on_a_revision_where_those_files_differed`).
- **watch:** the 79 watch node (`tests/test_ems_v2_pin_copy.py::test_the_copy_and_pin_record_were_added_after_the_verify_record_and_its_test`, shard-3 timeout history).
- **sources with sha256 pins:** every input read by code, including `tests/suite_shards.json` **at the freeze** (not 79's stale pin: V79-W1 documents that C79-M changed it), `79-WREG-BASELINE.txt`, `83-SITTING-RULINGS.md`, `REQUIREMENTS.md`.
- **predictions:** at minimum `union-check prints exactly one line "failed set differs: ..."`, `collect-check PROBLEMS 0`, whole collect-only total 10050, `FINDINGS 0`, every shard under 3600 s.

### Mechanical extraction of the CLD5/CLDRV/CLRS names
A scratch script (run this session, `extract.py`) found **35** backticked `test_*` names between `### CLD5` and `### CLEND` in REQUIREMENTS.md, all 35 present in the tree. Corrections the plan must build into its own extractor:
1. The window must **exclude `### CLGOV`** (it sits between CLD5 and CLDRV): its `tests/test_v62_closing_gate.py::test_claude_md_is_unchanged_over_committed_trees` is not a CLD5/CLDRV/CLRS name, and the bare name `test_claude_md_is_unchanged_over_committed_trees` exists in **three** files (`test_v6_closing_gate.py`, `test_v61_closing_gate.py`, `test_v62_closing_gate.py`). Resolve a bare name to a file only when exactly one `def` matches; use the explicit path when REQUIREMENTS gives one.
2. Exactly one named test is parametrised: `test_malformed_inputs_refuse_with_a_code` (9 ids `[provenance_null]` ... `[manifest_without_fixture_digest]`). A classifier that compares exact strings reports it ABSENT; expand to the nine collected ids, or match on the id before `[` and require every variant PASSED.
3. Node ids contain spaces and brackets elsewhere in the tree; use CLASS72's `node_of`/`parse_output`, never `\S+`.
Resulting expected-pass set size is about 35 minus the CLGOV name, plus 8 for the parametrised expansion, plus the ten FIX tests, plus the OA-D7810/GONE72 entries, de-duplicated; the plan should have the check print the derived count and the plan should pre-register it.

### Reuse of the 79 classifier
- `classify()` and `run_classify()` take everything from the prereg JSON (`rec["sources"]`, `run_order`, expected lists). They need `CLASS72_SHA256` to match (still true). Output lines: `CLASS79 <PRE|PRE_TIMEOUT|PASS_OK|ABSENT_OK|KNOWN_SKIP|WATCH_OK> ...`, `FINDING ... [P79.*]`, `COUNTS ...`, `FINDINGS n`.
- **`--compare72 <file>`** parses `OUTCOME node` lines under `# run:` headers via `final72()`; `79-WREG-BASELINE.txt` has exactly that format (9919 distinct `\S+::\S+` heads counted by a naive regex, 9997 by the classifier; 6 `# run:` headers). So the committed baseline works as the comparison input, and the Phase 79 pass-1 `shard-N.txt` files in `C:/temp/v71-p79/pass-1/` also exist but are scratch, so prefer the committed record (CLEND-01 asks for "committed node record").
- **A copied `--compare79` should do more than print CHANGE lines.** Define and register the expected diff: every 79 PASSED node is still PASSED; every 79 non-PASSED node is exactly one of the 11 expected reds, the 4 findings (FAILED -> PASSED), or a ruled timeout; new nodes since 79 are all PASSED (43 net at HEAD from Phases 81/82 by file counts: read_model 16, labels 5, driver 9, report 3, citations 1, real_render 1, hygiene 1, schema 1, retained_gates 1, v67_consumption 1, v67_run_package 3, profile_boundaries 1 = 43; plus the ten fix tests); nodes gone since 79 are only registered renames. Give each its own `P83.*` sub-id and a negative control in `--self-test` (the "a leg that never fires" rule).

### Run mechanics (orchestrator, copied from 79; verified files)
- Preconditions each launch: `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0; porcelain count `N0` = 266 unchanged; `git diff --quiet -- pyproject.toml src schemas contracts .gitignore` exit 0; conftest/`__init__` count 0. D79-03: confirm `C:/temp/v67-run/store` and `C:/temp/v70-render` exist (both present this session). [VERIFIED: `ls`]
- Whole-tree and per-shard collect-only, `collect-check` => `PROBLEMS 0`. Shard command exactly as in `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md` § The six shards, `-p tests.aa4_suite_netblock`, no selection flag, no base-temp flag, background, 7200000 ms timeout, one at a time; run order registered in the prereg; cut-off outputs (no pytest summary line) are never results; summary lines are read from the file, never from an exit code or a pipe.
- Runtimes (Phase 79, pass 1): shard-1 545.67 s, shard-2 1037.48, **shard-3 3584.91**, shard-4 1472.22, shard-5 923.44, shard-6 2663.63; total about 2 h 54 min wall clock at 79 (the memory note's "~5.5 h" is the older estimate; the 79 run finished 11:55 to 14:47). The ten new tests add seconds to shard-1 and shard-6 only; shard-3 holds none of the touched files.
- D79-02: read Kernel-Power 506/507 for every shard window (`79-kp-strict.ps1`, sha256 `44a099662d56...`); a window with events, any shard at or above 3600 s, or any `TimeoutExpired` red is a STOP for the developer.
- Union check: `suite_shard_tools.py union-check` will print one `failed set differs:` line and `PROBLEMS 1` because the end suite's 11 expected reds differ from the tool's `V61/V62_EXPECTED_FAILED_IDS` (V62 has 9 ids, neither R66-C01 nor R71-E1; the tool also requires the two DEMO0 ids in `EXPECTED_FAILED_IDS`). Pre-register that line as expected (79 did), and require `UNION_OTHER 0` (no overlap, gap, refused run, cut-off run or duplicate).

## Table and END-DISPOSITION-CHECK Design

### The 65 ids (measured)
`.planning/research/v7.1/RESEARCH.md` § 3 has **65** table rows across six tables (A..F). The id is the first cell of each row but 11 cells carry annotations, e.g. `AUD70-1 (META-70)`, `AUD67-4 (Nyquist v6.7)`, `AUD70-4 (placeholder \`verified:\`)`; the id token is the text before the first space. All 65 tokens are distinct. The proposed dispositions are **32 FIX, 32 ACCEPT, 1 none** (OA-SYNTH). Phase 80 ruled all 32 ACCEPT rows Accept and routed no row (`ROUTES 4`, all four are baseline findings, not § 3 rows). [VERIFIED: scratch parse of § 3, 65 ids; `--routes` output; R80 selection list]

### What the table must hold
- **§ A (exactly the 65 ids):**
  - the 32 FIX rows: type **FIXED**, with the fixing commit (Phase 81 or 82 SUMMARY / `git log`) and the named test(s);
  - the 32 ACCEPT rows: type **ACCEPTED**, with the R80 ruling id, the Phase 80 sitting-record commit, and the **verbatim selection string** copied from `80-SITTING-RULINGS.md`;
  - OA-SYNTH: type **CLOSED**, commits `f925311a6a` and `e904ffacef` (the same two the Phase 80 check pins as `OASYNTH_COMMITS`).
- **§ B (the 37 ids frozen in the packet):** R66-C07, R66-C08, RSG-STAGE-TWO, RSG-GATE (FIXED by 82-03, named tests from CLRS-03, PASSED in the end suite); the 10 FIX items (FIXED by the Phase 83 fix commits, named test, PASSED in the end suite); the 23 accepted items (ACCEPTED, citing R83-NN, `C83-S 01cb9789e8` and the verbatim selection from `83-SITTING-RULINGS.md`). `--tally` already prints the 10 FIXITEM and 23 ACCEPTITEM lines (verified output in this session). The § B id set must equal the 37 `BID:` lines in the packet, in content; compute it from the packet, never retyped.
- **EXTRA:** the count of § B rows beyond the 65 (`EXTRA 37`, or whatever the check derives); do not hard-code it.

### Things the check must verify (each with a negative control in `--self-test`)
1. `ROWS 65`: the § A id set equals the § 3 id set parsed from RESEARCH.md (first-token rule above); no duplicate, none missing, none extra.
2. `EXTRA n`: § B id set equals the packet's frozen `BID:` list.
3. Every cited commit resolves (`git cat-file -e <sha>^{commit}`), with the Phase 80 `git_resolves` pattern; short shas allowed only if they resolve uniquely.
4. Every named test function exists in the tree (`git grep` for `def <name>(` in the stated file) **for FIXED rows only**. Do not re-read test names out of RESEARCH § 3's Disp text: two ACCEPT rows there (CR72-CR-01, CR72-WR-02) name proposed tests that do not exist, and 11 FIX rows carry no backticked name at all (IN-07, GI-01, GI-06, GI-07, CR77-IN-01, CR78-WR-05, OA-SUITE, CR72-IN-01, CR72-IN-07, CR72-IN-08, SHARD3-RESHARD). For those the names come from REQUIREMENTS.md CLD5/CLRS and the Phase 81/82 SUMMARYs.
5. Every ACCEPTED row's selection string appears **verbatim** in the cited sitting record (`80-SITTING-RULINGS.md` or `83-SITTING-RULINGS.md`) under the right ruling section, with the relay line present, and no BANNED agent-text word in the cited section (the 83 sitting check's `BANNED` tuple).
6. **D83-08:** each FIXED row's named test shows PASSED in the committed end-suite node record (`83-WREG-END.txt` or the chosen name); a parametrised test needs every variant PASSED.
7. Read-only on Phase 80/83 records, the Phase 80 check, CLAUDE.md and `.gitignore` (git diff quiet over those paths).
8. `--self-test` with a fired-sub-id table (a sub-id whose leg never fires is itself a failure, as in `SIT83`), an interpreter guard (`REFUSED interpreter` outside the repo `.venv`, exit 2), and an **answered-form rehearsal in memory**: build the table from the real inputs in at least three forms (all FIXED/ACCEPTED as ruled; one FIXED row's test marked FAILED in a copied node record; one ACCEPTED selection altered by one character) and require the first to print `PROBLEMS 0` and the others to name the right sub-id. Memory: rehearse over a ruled record; Phase 39 passed unruled and failed 19 of 40 once answered.

### Ambiguous rows the plan must settle before writing the table
- **SHARD3-RESHARD** (research Disp "FIX") was ruled at the Phase 80 sitting (R72-E23, "Close (Recommended)"): that is a ruling, not a code fix. CLEND-02 allows CLOSED "(OA-SYNTH only)". The row can only be ACCEPTED citing that R80 ruling; record the choice as an agent pick for the developer to see, not as a ruling.
- **OA-SUITE** (research Disp "FIX") is closed by this phase's end suite itself (CLEND-01 "closes the second half of OA-SUITE"): its FIXED row cites the run-record commit and the end-suite record, not a test name.
- **GI-01/GI-06/GI-07/IN-07/CR77-IN-01/CR78-WR-05 and the CR72-IN-xx rows** map to REQUIREMENTS-named tests (e.g. CR78-WR-05 -> `test_the_inputs_are_unchanged_by_the_render`, a store leg that appears only in the suite, so its PASSED proof exists only after the end suite).
- Phase 81/82 fix commit ids per row are not collected in one place; the plan must assign a task that derives them by `git log`/SUMMARY reading and records the derivation (agent pick, checkable by `git cat-file`).

## Common Pitfalls

### Pitfall 1: shard-3 at 3584.91 s, 15.09 s under the ceiling
**What goes wrong:** noise pushes shard-3 to 3600 s or more; the procedure's Re-sharding rule then requires one re-assignment (a signed manifest edit to the pinned `tests/suite_shards.json`, CR40R4-17) and one full re-run of all six shards (`--pass-number 2`), about three more hours, and D83-05's "frozen commit is the last test-tree change" breaks.
**Why:** no shard-3 file is edited in Phase 83, but wall time varies (Modern Standby stalls cost Phase 51 about 8,400 s).
**Avoid:** keep-awake loop on; D79-02 Kernel-Power read first; write the contingency into 83-06 as a named Part A (Phase 79's `79-02` had the same "Part A not applicable" structure). The R80 R72-E23 ruling left the end suite "governed by the Re-sharding rule as written".
**Warning signs:** a shard-3 summary line at or above 3585 s; `CEILING shard-3` if `measure-record` is used.

### Pitfall 2: pytest `-rA` node ids with spaces and brackets
Parametrise ids carry spaces and `[`. Any `\S+` parse mis-keys them (this session: 223 false "gone" and 344 false "new" nodes). Use CLASS72's parser and compare with the same function on both sides.

### Pitfall 3: `union-check` / `measure-record` refuse on the end suite's failed set
`measure-record` REFUSES and writes nothing when the union check fails; the end suite's 11 expected reds are not the tool's expected list. At Phase 79 the developer ruled an in-memory rebind (R79-01, R79-03) for Phase 79's own run. **That ruling does not carry to Phase 83** (a ruling covers only what its question named). Options: (a) do not call `measure-record`, record seconds and summary lines by code; (b) ask the developer for a new ruling. **Recommend (a)**; D83-05 only requires the seconds be recorded, and no manifest write is wanted.

### Pitfall 4: D83-04's partial re-run versus the procedure's six-run pass
`measure-record --pass-number 2` takes six `--run` files. A re-run of only the shard(s) holding a touched file is not recordable that way. Define in the pre-registration, before any run, how the "effective" outputs are formed (per shard the latest counted output) and classify over a directory that merges pass-1 and pass-2 files by explicit copy with sha256 recorded. Present this as an open question for the planner rather than assuming it.

### Pitfall 5: the new tests trip an unrelated sweep in another shard
Three examples from memory: the demo1b/v67 consumption sweeps (rules `as monkeypatch`, `sys.modules`, `globals`, `importlib`, `exec`, `eval`); the driver test's own AST guards; the credential sweep over the repository text (`tests/test_aa4_suite_credential_sweep.py`, which also walks `.pytest-temp` if it is not ignored); key-material patterns checked against the driver and the driver test (`test_aa4_launcher_purity._KEY_MATERIAL_PATTERNS`). None of these appears in a single-file verify set. Name each node in the plan's last verify set.

### Pitfall 6: a "fires alone" claim that cannot hold (P83-17)
Rule 7 (demo3 build in a function) cannot fire without rule 8 (any `build_document` call). A plan task that demands "each of the eight rules alone" is unsatisfiable as written; state the co-fire explicitly and test the figure.

### Pitfall 7: tests that call the driver bypass the AST guards
A direct `DRIVER["main"](...)` call or a bare `DRIVER` argument turns `test_no_driver_main_call_reads_the_real_store` or `test_no_driver_test_reads_a_module_root` red. Route every `main` call through `_run_main`; patch the driver only through public seams (`Path.replace`, `Path.unlink`, `read_model.build_results`, `support.claim_values`, keyword roots).

### Pitfall 8: the real-render pin
`6f4cffb1...` / 68269 bytes depends on demo5 src bytes and on the driver's `render_checked` path. Run the pin test last in each fix plan (cheap, about 1.3 s). A change to the posix-root pattern would reopen D81-05; no accepted or fixed item here touches it (CR81-WR-05 and IN-04 are accepted).

### Pitfall 9: STATE.md and tracking
The context-monitor hook rewrites STATE.md at about 75% context; `gsd-sdk query` tracking helpers and `phase.complete` are unreliable here; tracking is by hand; compare raw bytes (CRLF/LF mixed files) before committing; `gsd-sdk commit` with empty `--files` stages all of `.planning/`.

## Code Examples

### Driver `main` containment (P83-13), minimal
```python
# Source: scripts/demo5_real_render.py:520 and :556 at HEAD; edits are two lines each
if output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir())):
    print("refusal: OUTPUT_DIR_NOT_EMPTY")
    return 5
...
try:
    outcome = deliver(result, output_dir, OUTPUT_NAME)
except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
    print("error " + _error_entry("deliver", error))
    return 5
if outcome != "written":
    return 5
return 0
```

### Overlap check over every root (P83-25)
```python
# Source: 82-REVIEW-GAPS.md CR82G-WR-01 fix, adapted to the existing inline style
spelled = Path(output_dir)
target = spelled.resolve()
resolved_roots = [Path(root).resolve() for root in roots]
drives = ([spelled.drive] if spelled.drive else []) + [target.drive]
drives += [Path(root).drive for root in roots if Path(root).drive] + [r.drive for r in resolved_roots]
not_plain = [d for d in drives if not (len(d) == 2 and d[0].isascii() and d[0].isalpha() and d[1] == ":")]
problems = [_NOT_DRIVE_LETTER] if not_plain else []
return problems + [
    f"output directory overlaps input root {position}"
    for position, resolved in enumerate(resolved_roots)
    if target.is_relative_to(resolved)
]
```

### Guard the whole check call and the encode (P83-14)
```python
# Source: 82-REVIEW.md CR82-WR-02 fix; booked as step "checks" / "render"
try:
    encoded = first.encode("utf-8")
except Exception as error:  # noqa: BLE001
    return _errored("render", error)
...
try:
    counts = check_counts(first, results=results, rows_reverified=rows_reverified,
                          set_supplied=inputs["retained_set"] is not None,
                          store_roots=store_roots, figures=figures, errors=errors)
except Exception as error:  # noqa: BLE001
    return _errored("checks", error)
```

### Classify command shape (copied check)
```
./.venv/Scripts/python.exe -B .planning/phases/83-end-suite-disposition-closure/83-PREREG-CHECK.py.txt \
    --classify --prereg .planning/phases/83-end-suite-disposition-closure/83-PREREG.json \
    --pass-dir C:/temp/v71-p83/pass-1 --compare79 .planning/phases/79-baseline-suite-shard-measurement/79-WREG-BASELINE.txt
# expected final lines:  FINDINGS 0   (exit 0)
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Phase 79: rebind V62 in memory so `measure-record` writes the manifest | Phase 83: no manifest write, seconds recorded only (D83-05) | Phase 83 context | no need for the rebind; no ruling for it exists |
| Baseline classifier tied to 72 (`--compare72`) | compare against the committed 79 node record | Phase 83 | one more `P83.*` family of checks; use a copied checker |
| Sitting checks (`SITCHECK`, `SIT83`) | table check `END-DISPOSITION` | Phase 83 | the Phase 80 file is a sitting check, not a table check, despite REQUIREMENTS calling it "extended" |

**Deprecated/outdated:** the memory note that the suite takes "~5.5 h": Phase 79 measured shard seconds sum to 9,727 s (about 2 h 42 min of pytest, 2 h 54 min wall clock including collection and gaps). [VERIFIED: 79-RUN-RECORD.md table]

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `copytree` of the retained set gives a valid sibling retained parent for every future fixture shape | P83-15 | Measured once (this session) for `retained_run`; the executor re-measures in Task 0 of its plan |
| A2 | The step names `checks`, `deliver`, `_limitation_hits` are the planner's picks, not requirements | P83-13/14/23 | None if pre-registered per item before RED; if the executor invents different names the per-item RED assertions diverge |
| A3 | SHARD3-RESHARD maps to an ACCEPTED row citing the R80 "Close" ruling rather than a new category | Table design | A developer who wants a different category would need to rule; surface it as an open question, not a decision |
| A4 | A merged pass-1 + pass-2 directory is an acceptable classifier input for D83-04 re-runs | Pitfall 4 | If rejected, a stop-and-ask on the first unregistered red is needed |
| A5 | Expected whole-tree collect-only total 10050 (HEAD 10040 + ten plain test functions) | Pre-registration | A parametrised fix test changes it; the plan must recompute at the freeze, not trust this figure |
| A6 | Phase 81/82 fixing commit per FIXED row can be derived from SUMMARYs and `git log` | Table design | Not measured here; a row without a derivable commit blocks `PROBLEMS 0` |

## Open Questions

1. **How is the D83-04 partial re-run recorded?** What we know: `measure-record --pass-number 2` needs six runs; D83-04 forbids whole-suite re-runs. Unclear: the "effective outputs" rule. Recommendation: define it in the pre-registration (latest counted output per shard, explicit copy into a merged directory, sha256 table), and treat any deviation as a developer question.
2. **Does the developer want `SUITE-MEASURE-PHASE-83.json`?** What we know: `measure-record` cannot run without a failed-set rebind that no ruling covers. Recommendation: no measure record; write seconds and summary lines into `83-RUN-RECORD.md` by code. If a record is wanted, ask a new blocking question (never an agent decision).
3. **SHARD3-RESHARD and OA-SUITE row types.** See Table design. Recommend ACCEPTED (citing the R80 ruling) and FIXED (citing the run record), flagged as agent picks.
4. **One fix plan or two?** Recommended two (disjoint files, separate shards); the planner may merge them but must keep P83-23 before P83-14 and the pin test last in each.
5. **Partial new-name for `_NOT_DRIVE_LETTER`.** Reuse is simplest and what existing tests expect; a distinct phrase for a non-plain root is cosmetic.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | every command | yes | 3.12.10 | none (bare `python` is forbidden) |
| pytest | fixes, suite | yes | 8.4.2 | none |
| git | commit resolution, diffs | yes | present | none |
| `C:/temp/v67-run/store` | real-render store legs (D79-03) | yes | present 2026-12-10 | STOP and ask if a leg skips or fails |
| `C:/temp/v70-render/` | real-render output dir | yes | present | same |
| `C:/temp/v71-p83` (`$SP`) | scratch outputs | yes | exists, 83-01/83-02 files inside | recreate with `mkdir -p` |
| `C:/temp/v71-p79/79-keepawake.ps1`, `79-kp-strict.ps1` | D79-01/D79-02 | yes | files present | recreate byte for byte from the fenced block in `64-14-SUMMARY.md` (as 79 did) and compare sha256 |
| PowerShell | Kernel-Power read, Git Bash fallback | yes | system | none |
| Git Bash | shell commands | intermittent | exit 5 `add_item` crash observed 3 times this session; each time nothing ran | relaunch or use PowerShell; confirm the output file before trusting a result |
| Network | nothing | not used | n/a | n/a |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none. (Git Bash start-up flakiness is the only operational hazard.)

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2, Python 3.12.10 |
| Config file | `pyproject.toml` (`addopts` carries `--basetemp=.pytest-temp`, ignored by `.gitignore`); the netblock plugin is loaded with `-p tests.aa4_suite_netblock` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>::<node>` |
| Full suite command | six serial shards per `SUITE-SHARD-PROCEDURE.md` (orchestrator only; never an executor; never in a plan's verify set) |

### Phase Requirements -> Test Map
| ID | Behavior | Test Type | Automated Command | File Exists? |
|----|----------|-----------|-------------------|-------------|
| P83-01 (CLEND-01 via D83-08) | a 200000-deep record is refused `READ_RECORDS_UNREADABLE` | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_read_model.py::test_a_deeply_nested_run_record_is_refused_unreadable` | Wave 0 (create; RED = `RecursionError` at BASE) |
| P83-02 | a corrupt packaged schema is not blamed on run records | unit | `... tests/test_demo5_read_model.py::test_a_corrupt_packaged_schema_is_not_reported_as_a_run_record` | Wave 0 (RED = code `READ_RECORDS_UNREADABLE` at BASE) |
| P83-03 | the shape rule refuses before any lookup on every branch | unit (mutant) | `... tests/test_demo5_read_model.py::test_the_condition_code_shape_rule_refuses_before_any_lookup_on_each_branch` | Wave 0 (RED = repeat-only mutant caught) |
| P83-13 | file-valued `--output-dir` and a failing `deliver` exit 5 with no traceback | unit | `... tests/test_demo5_real_render_driver.py::test_a_failing_deliver_or_a_file_output_dir_exits_5_without_a_traceback` | Wave 0 (RED = `NotADirectoryError` / `OSError` out of `main`) |
| P83-14 | a malformed result in the checks is a hit, exit 3, `error checks: KeyError` | unit | `... tests/test_demo5_real_render_driver.py::test_a_malformed_result_in_the_checks_is_a_hit_not_a_traceback` | Wave 0 |
| P83-15 | each root alone overlapping is refused by `main` | unit (sibling layout) | `... tests/test_demo5_real_render_driver.py::test_each_root_alone_overlapping_is_refused_by_main` | Wave 0 (RED = per-root disarm leg) |
| P83-16 | `deliver` leaves no `.partial`; errors-only is refused | unit (mutant) | `... tests/test_demo5_real_render_driver.py::test_deliver_leaves_no_partial_on_failure` | Wave 0 (RED = `Path.unlink` no-op disarm) |
| P83-17 | each reachable labels-retained rule fires alone (7 and 8 co-fire) | unit | `... tests/test_run_service_retained_gates.py::test_each_labels_retained_use_rule_fires_alone` | Wave 0 |
| P83-23 | a `claim_values` failure is a hit, exit 3, named step line | unit | `... tests/test_demo5_real_render_driver.py::test_a_claim_values_failure_is_a_hit_not_a_traceback` | Wave 0 (RED = uncaught `PlantedError`) |
| P83-25 | `\\?\` and `\\localhost\C$` root spellings are refused by the overlap check | unit | `... tests/test_demo5_real_render_driver.py::test_a_non_plain_root_spelling_is_refused_by_the_overlap_check` | Wave 0 (RED = `[]` at BASE, measured) |
| Regression: driver file | all 9 existing legs still green | unit | `... tests/test_demo5_real_render_driver.py` (9 passed, 3.18 s at HEAD, measured) | yes |
| Regression: pin | real render unchanged | store leg | `... tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` | yes (last in each fix plan's verify set) |
| Regression: purity | demo5 closure pins unchanged | unit | `... tests/test_demo5_purity.py` | yes |
| Gov set | lint line length, partition, credentials, consumption sweeps | unit | `... tests/test_lint_line_length_regression.py tests/test_suite_shard_partition.py tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` | yes |
| CLEND-01a | pre-registration derivable and committed alone | check | `./.venv/Scripts/python.exe -B .../83-PREREG-CHECK.py.txt --check-record .../83-PREREG.json` prints `PROBLEMS 0`; `git show --name-status --format= <F>` lists exactly the two record files | Wave 0 (create) |
| CLEND-01b | check is not vacuous | check | `... 83-PREREG-CHECK.py.txt --self-test` prints `SELF-TEST n/n`, every sub-id fires | Wave 0 |
| CLEND-01c | freeze: no src/tests/scripts change since the last fix | check | `... --freeze <F>` prints `FREEZE_OK`; `git diff --quiet <LASTFIX> <F> -- src tests scripts; echo $?` is 0 | Wave 0 |
| CLEND-01d | partition and same-suite proof | check | `suite_shard_tools.py collect-check ...` `PROBLEMS 0`; `union-check ...` exactly one `failed set differs:` line, `UNION_OTHER 0` | yes |
| CLEND-01e | every red registered, every named test PASSED | check | `... 83-PREREG-CHECK.py.txt --classify --prereg ... --pass-dir ... --compare79 ...` prints `FINDINGS 0` | Wave 0 |
| CLEND-02a..f | table rows, ids, commits, tests, verbatim selections, PASSED | check | `./.venv/Scripts/python.exe -B .planning/v7.1-END-DISPOSITION-CHECK.py.txt --check-table .planning/v7.1-DISPOSITION.md` prints `ROWS 65`, `EXTRA n`, `PROBLEMS 0`; `--self-test`; answered-form rehearsal | Wave 0 (create) |

### Sampling Rate
- **Per task commit:** the task's own named node (RED before, GREEN after), then its whole test file.
- **Per fix-plan merge:** the plan's last verify set (whole edited files, purity, line-length gate, partition test, credential sweep, the two consumption sweeps, the real-render pin last), run in the background when over a minute, one pytest process at a time, verdict read from the output file's summary line, never from a pipe.
- **Phase gate:** the six-shard end suite at the frozen commit, then `--classify` `FINDINGS 0` and the END check `PROBLEMS 0`, before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] ten new test functions (named above), none of which exists
- [ ] `83-PREREG.json` + `83-PREREG-CHECK.py.txt` (`.py.txt`, never `.py`, under `.planning/`)
- [ ] `.planning/v7.1-END-DISPOSITION-CHECK.py.txt` and `.planning/v7.1-DISPOSITION.md`
- [ ] no framework install; no `tests/conftest.py` or `__init__.py` to add (count must stay 0)

## Security Domain

`security_enforcement` is not set in `.planning/config.json`, so it is treated as enabled.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential is used (CLAUDE.md § Scope) |
| V3 Session Management | no | n/a |
| V4 Access Control | yes (local) | the driver's fail-closed overlap refusal (P83-25) and the human-checkpoint rule (no agent-written ruling) |
| V5 Input Validation | yes | coded refusal for malformed run records (P83-01/02); the driver prints only step and class names |
| V6 Cryptography | no | sha256 pins only, via `hashlib` |
| V7 Error Handling | yes | no traceback, path or value in output (D82-02): P83-13/14/23 |
| V8 Data Protection | yes | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation (name the check in the plan's threat model) |
|---------|--------|----------------------------------------------------------------|
| Output written inside an input root through a non-plain spelling | Tampering | `test_a_non_plain_root_spelling_is_refused_by_the_overlap_check` (created by the plan's P83-25 task) |
| Path-bearing traceback on stderr | Information disclosure | the P83-13/14/23 tests assert `"Traceback"` and `str(tmp_path)` absent from stdout and stderr |
| Bare `python` shadowed by the sibling worktree (T-1-28) | Spoofing | every check refuses outside the repo `.venv` (`REFUSED interpreter`, exit 2) and its self-test has the case; command audit `grep -c "python.exe"` |
| Protected worktree disturbed (T-1-11) | Tampering | porcelain count equals 266 before and after every commit (`git status --porcelain \| wc -l`); `ruff check` only on named files |
| A check tuned to the answers, or vacuous | Repudiation | pre-registration/freeze committed alone (`git show --name-status --format=`), `--self-test` sub-id table, answered-form rehearsal |
| An agent records a ruling it was not given | Repudiation | the unregistered-red STOP and any new question are asked through the orchestrator's own AskUserQuestion; the table's ACCEPTED rows are checked verbatim against committed rulings (END check sub-id) |
| Credential-shaped text committed | Information disclosure | the credential sweep node, run after each commit that adds text |
| Mutant left on disk after a killed harness | Tampering | in-memory mutants only; if a mutation test is killed, compare sha256 of the tracked modules against HEAD before continuing |

## Sources

### Primary (HIGH confidence, read this session)
- Repository files: `83-CONTEXT.md`, `83-02-SUMMARY.md`, `83-SITTING-PACKET.md`, `83-SITTING-RULINGS.md`, `83-SITTING-CHECK.py.txt` (`--tally` run), `83-01-PLAN.md`, `83-02-PLAN.md`; `.planning/REQUIREMENTS.md` (CLD5/CLGOV/CLDRV/CLRS/CLEND); `.planning/ROADMAP.md` § Phase 83; `CLAUDE.md`; the user memory index.
- Finding sources: `81-REVIEW.md` (WR-01..03), `82-REVIEW.md` (K-1, WR-01..05), `82-REVIEW-GAPS.md` (WR-01), `82-04-PLAN.md` (precedent).
- Code at HEAD `bf41d209b2`: `src/hayes_verify/demo5_read_model.py`, `scripts/demo5_real_render.py`, `tests/test_demo5_real_render_driver.py`, `tests/test_demo5_real_render.py`, `tests/test_demo5_read_model.py`, `tests/test_run_service_retained_gates.py`, `tests/test_suite_shard_partition.py`, `tests/suite_shards.json`, `scripts/suite_shard_tools.py`.
- Suite precedent: `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`; Phase 79 `79-CONTEXT.md`, `79-RUN-RECORD.md`, `79-02-SUMMARY.md`, `79-03-SUMMARY.md`, `79-RULINGS.md`, `79-PREREG.json`, `79-PREREG-CHECK.py.txt`, `79-WREG-BASELINE.txt`.
- Table precedent: `.planning/v7.1-DISPOSITION-CHECK.py.txt` (`--routes` run), `80-03-SUMMARY.md`, `80-CONTEXT.md`, `.planning/research/v7.1/RESEARCH.md` § 1.1 and § 3.
- Measurements run this session (read-only, no repository file written): `json.loads(b"["*200000)` -> `RecursionError`; `output_overlap_problems` probes on a local scratch directory (plain 1, `\\?\` 0, `\\localhost\C$` 0, `root:x` 0); `iterdir()` on a file -> `NotADirectoryError`; one run of `tests/test_demo5_real_render_driver.py` (9 passed in 3.18 s); a scratch sibling-roots probe outside the repository (clean exit 0, each root alone 5); whole-tree and 12-file `--collect-only` (10040 and 290 tests); porcelain count 266 before and after; the scratch tests used no `--basetemp` flag and left pytest's own `.pytest-temp` rotation entries from the one in-repo run.

### Secondary / Tertiary
- None. No web search or Context7 call was needed: every claim is about this repository, its tests and its own records.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, nothing new is installed; versions measured.
- Fix specifications: HIGH for the code sites and the RED figures (probes reproduced them); MEDIUM for the exact step-line names (planner picks).
- Suite run design: HIGH for mechanics (copied from a run that completed), MEDIUM for the D83-04 partial re-run recording (open question).
- Table/check design: MEDIUM, built from precedents; the 11 FIX rows without a named test and the SHARD3-RESHARD/OA-SUITE typing need an agent-pick disclosure.
- Pitfalls: HIGH, each is observed in the tree or in this repository's own history.

**Research date:** 2026-12-10
**Valid until:** until HEAD moves for any file named above (re-check with `git diff --quiet bf41d209b2 HEAD -- <path>`); the 83 sitting record and the 79 baseline are frozen.
