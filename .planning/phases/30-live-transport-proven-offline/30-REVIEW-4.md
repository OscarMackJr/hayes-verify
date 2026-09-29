---
phase: 30-live-transport-proven-offline
reviewed: 2026-09-29T23:14:37Z
depth: deep
round: 4
reviewed_at_head: 985e6d97a0
id_prefix: P30R4-
verifies:
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-FIX-4.md
scope: "git diff fcc1579eaa 1528c12b65 -- src tests"
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo1b_evidence_acquisition.py
  - tests/test_demo1b_live_assessment_run.py
  - tests/test_demo1b_github_transport.py
findings:
  critical: 0
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 30: Code Review Report, Round 4 (confirmation review)

**Reviewed:** 2026-09-29T23:14:37Z, at HEAD `985e6d97a0`
**Depth:** deep. This covers the six fix commits `7822c9e4ba`..`1528c12b65`, the call chains they
touch (the repository provider constructor, `RetainingFetch`, `resolve_every_control`, the live
target resolver and the contract schema), and a required mutation pass of 26 mutants.
**Files Reviewed:** 3
**Status:** issues_found

## Summary

**Verdict.**
- No Critical. No probe or mutant produced exit 0 with a package that reads as success.
- Four of the six fixes are **CLOSED**: WR-01, WR-04, WR-06 and IN-01.
- Two are **PARTIAL**:
  - **WR-02** closes the escape, but it introduces a new inconsistency. When classification
    raises after a branch has set its stage code, the exit code names one refusal and the
    written package names another (P30R4-WR-01).
  - **WR-05** kills the two named shapes, W7b and W7c. Three other rebinding shapes still pass
    both new tests and both old ones (P30R4-WR-02).
- Mutation pass: 26 mutants, **21 KILLED, 5 SURVIVED, 0 APPLY-ERROR**.
  - The survivors are N4, N5, W7d, W7e and W7g.
  - N4 and N5 are equivalent on every reachable path. They are recorded as Info (P30R4-IN-01).
- P30R3-WR-03 and P30R3-IN-03 are **unchanged**, as instructed:
  - The finish-clock return (`:1229-1243`) is identical.
  - So is the docstring sentence "the stage's own exit code and code always govern when both
    occur" (`:950-951`).
  - Neither is re-raised here.

**How the evidence was produced.**
- Every probe and mutant ran with `./.venv/Scripts/python.exe -B`, one process at a time.
- Every pytest run used `-p tests.aa4_suite_netblock`. The probes install the netblock in process
  before importing `hayes_verify`, and `hayes_verify` resolved to this tree's `src`.
- No `--basetemp` was passed. No network was used and no live run was made. The DEMO-1B
  authorization is unconsumed.
- Mutants were applied in memory: `inspect.getsource`, then an exact single-occurrence replace,
  then `exec` into the live module. The W7 mutants used a scratch copy of the transport source,
  and the transport test's `MODULE_PATH` was pointed at that copy.
- No tracked file was edited. Porcelain was 265 before and after, and
  `git diff --stat HEAD -- src tests` is empty.
- One interruption: the first W7 driver invocation died on a Git-bash `add_item` fatal error and
  was then killed by the watchdog. It had produced no results. It was re-run once, in the
  background, and every W7 row below comes from that re-run.
- Scratchpad files:
  - `p30r4_probe.py`, `p30r4_w7probe.py`, `p30r4_mutprobe.py`: the probes, with `.txt` outputs;
  - `p30r4_mut.py`: the plugin;
  - `p30r4_drive.sh`: the driver;
  - `r4_wr01/`, `r4_wr02/`, `r4_wr02_full/`, `r4_misc/`, `r4_w7/`: per-mutant logs and
    `summary.txt`.

## The six fixes: verdicts

| # | Fix | Verdict | Evidence |
|---|---|---|---|
| 1 | P30R3-WR-01: offline-knowable inputs are checked before any GET | **CLOSED** | See point (a) below. All six bad inputs give 0 GETs, a clean run still gives 10 GETs, and mutants P1-P7 are all killed. |
| 2 | P30R3-WR-02: the classification block is governed | **PARTIAL** | The escape is closed. `input_problems_not_str` and a `__str__` that raises are now governed stops, and N1-N3 are killed. The fix introduces a mismatch between the exit code and the package when a branch raises after setting its stage code (P30R4-WR-01). N4 and N5 survive on an unreachable branch (P30R4-IN-01). |
| 3 | P30R3-WR-04: the `resolve_head_commit` catch is tested | **CLOSED** | W1c is killed by `test_a_head_commit_failure_is_refused_before_any_fetch`. The kill is an assertion failure, not an ImportError. |
| 4 | P30R3-WR-05: the WR-07 proxy gate is host-independent | **PARTIAL** | W7b and W7c are killed by both new tests. W7d (tuple target), W7e (walrus) and W7g (`globals()[...]`) survive all 26 transport tests. Each of them leaves the real opener proxied under `https_proxy` (P30R4-WR-02). |
| 5 | P30R3-WR-06: chain refusals beyond the provider codes | **CLOSED** | C4, C4b (only `COMMIT_MISMATCH` ignored) and C4c (only `RECORD_ID_NOT_UNIQUE` ignored) are all killed by `test_every_provider_reachable_chain_refusal_is_a_governed_stop_with_its_own_exit_code`. |
| 6 | P30R3-IN-01: a raising start clock | **CLOSED** (the exit code is an agent choice; see point (c)) | Probe: `start_clock_raises: exit=14 run=RUN_UNCLASSIFIED_FAILURE GETs=0 run_root_exists=False`. I1-I4 are all killed. |

### (a) The WR-01 pre-check: does it accept exactly what the later stages accept?

**GET counts** (`p30r4_probe.py pre`):
```
clean:                        exit=0  GETs=10 results=21
bad_paths_dotdot:             exit=14 stage=RUN_UNCLASSIFIED_FAILURE GETs=0 run_root_exists=False
bad_paths_list:               exit=14 ... GETs=0
bad_paths_empty:              exit=14 ... GETs=0
bad_paths_dup:                exit=14 ... GETs=0
ems_root_missing:             exit=14 ... GETs=0
ems_root_is_hayes_repo:       exit=14 ... GETs=0   (a real git root that lacks the EMS pin)
target_refused_clean:         exit=6  GETs=1  written=True
target_refused_and_bad_ems:   exit=14 GETs=0  written=False
target_refused_and_bad_paths: exit=14 GETs=0  written=False
```

**Equivalence.**
- The paths check is the provider's own `_validate_acquisition_paths`, the same code the late
  constructor runs.
- The sha check is equivalent too. The pre-check passes `target_contract["repository"]
  ["commit_sha"]` and the late constructor passes `resolved_target["commit_sha"]`, but the
  resolver copies that field straight from the contract (`demo1b_live_target_resolution.py:327`),
  and the schema pins it as a `const`. A valid run therefore cannot be refused by the sha half,
  and nothing the pre-check passes can fail the sha check later.
- The EMS half calls the same body, `_resolve_profiled_applicability`, with the same arguments.

**I/O.**
- The provider constructor does no I/O (`demo1b_live_repository_evidence_provider.py:137-146`).
- `RetainingFetch.__init__` does not create `run_root`. The probe shows `run_root_exists=False`
  after a pre-check refusal.
- `resolve_every_control` reads only local git objects at the pinned commit, through
  `demo1a_git_reader`. There is no network path, and the netblock was installed throughout.

**Precedence change.** A target-refused run with a bad acquisition path or EMS root used to give
exit 6 with a governed package, after 1 GET. It now gives exit 14 with no package and 0 GETs.
Spending no GETs is WR-01's intent, so this is not a defect. It is recorded under P30R4-IN-02
because the refusal now names nothing.

### (b) WR-02: the state left by a partial exception

Every branch sets `stage_exit_code` and `stage_refusal` first and appends its limitation last. A
raise in between therefore leaves the stage code set but its limitation missing.
`_record_late_failure` then keeps the stage code, per R2-WR-01's rule, and appends only
`RUN_UNCLASSIFIED_FAILURE`. Probes:
```
acq_refused_reasons_missing:  exit=13 stage=EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE written=True
                              kl=[..., 'RUN_UNCLASSIFIED_FAILURE']
    RUN_UNCLASSIFIED_FAILURE :: The run was refused at RUN_UNCLASSIFIED_FAILURE, before every
                                control could be resolved: KeyError raised while classifying ...
incomplete_limitation_raises: exit=9 stage=EVALUATION_INPUT_INCOMPLETE kl=[..., 'RUN_UNCLASSIFIED_FAILURE']
problem_str_raises:           exit=9 stage=EVALUATION_INPUT_INCOMPLETE kl=[..., 'RUN_UNCLASSIFIED_FAILURE']
else_branch_unpack_fails:     exit=14 stage=RUN_UNCLASSIFIED_FAILURE results=0 (consistent)
```

The package is not fail-open: the results are empty and `run_status` is `NO_CONTROL_RESOLVED`.
But it is not self-consistent. The package says the run "was refused at
RUN_UNCLASSIFIED_FAILURE". It never names the code that the exit code (13 or 9) and
`stage_refusal` report, and the classified read error (`429`) is lost from the durable record.
See P30R4-WR-01.

### (c) IN-01: exit 14 for a raising start clock

- The choice is consistent with DI-30-R2-01's ruled asymmetry for the finish clock: a raising
  clock gives exit 14, and a malformed instant gives exit 10 (probe
  `start_clock_malformed: exit=10 run=RUN_CLOCK_INVALID`).
- It is still an agent choice. The ruling's question named the finish clock only, so under this
  project's rule it does not cover the start clock.
- There is a second inconsistency. The five pre-GET exit-14 refusals come in two shapes:
  - start clock and head commit: `run_refusal=RUN_UNCLASSIFIED_FAILURE`, `stage_refusal=None`;
  - the WR-01 pre-check: `stage_refusal=RUN_UNCLASSIFIED_FAILURE`, `run_refusal=None`.

  A caller that branches on one field will misfile the other shape (P30R4-IN-02).
- A developer should confirm the start-clock code. The code is not wrong as written.

### (d) WR-05: `exec`/`compile` in the transport test, against D30-07's intent

- D30-07 confines network-capable **imports**. The governance gate is import-based
  (`tests/test_demo1b_phase30_governance.py:32-54`), and the file still imports none.
- The `exec` does not widen capability: `urllib` was already reachable as `transport.urllib`
  through the loaded module's namespace.
- The executed statements are only the module-level `_OPENER` statements selected by AST. They
  build an opener and never call `.open`, and the netblock would block a socket regardless.
- Assessment: it does not sidestep D30-07. It does sit close to the project's own "capability
  reintroduced through `exec`/`compile`" concern, which `tests/test_aa4_live_runtime_purity.py:76-77`
  enforces for runtime modules and not for tests. That makes it a disclosure matter for the
  developer, as the fixer already said.
- **Soundness.** The runtime half re-runs exactly the statements `_is_opener_statement` selects,
  so it is only as good as that selector. Its blind spots are the same as the AST half's:
  `ast.Tuple` targets, `ast.NamedExpr`, and subscript or `setattr` rebinding. Both halves
  therefore miss the same shapes, and there is no independent backstop (P30R4-WR-02).
- The docstring says "`transport._OPENER` itself is never touched". That holds only while the
  first selected statement rebinds `_OPENER`. An Expr-only source would mutate the real opener,
  because `dict(vars(transport))` shares the object. My own `p30r4_w7probe.py` showed this
  pollution for the `handlers.append` plant, and I discarded that row. It is low risk: the real
  module's first selected statement is the binding.

### (e) The EMS resolution runs twice

- `resolve_every_control` was called 2 times in a clean run, and the two results were equal
  (`resolve_every_control calls: 2 equal: True`).
- Both calls read git objects at a 40-hex pinned commit. The objects are content-addressed, so
  the two calls can diverge only through a transient git failure or a mutated EMS repository
  between them.
- Divergence fails loud, and the late result is the one used. Planted second-call failure:
  `ems_diverges_second_fails: exit=14 written=True GETs=10 kl=[..., RUN_UNCLASSIFIED_FAILURE]`.
  This is the pre-fix behaviour, so nothing is worse.
- Cost measured here: 3.05-3.09 s for a clean recorded run. A pre-check refusal takes 0.24-0.31 s.

## Mutant table

Test set:
- "subset": the `-k` expression naming the fix's own test(s), with `-x`.
- "full run file": all 36 tests in `tests/test_demo1b_live_assessment_run.py`.
- "transport file": all 26 tests in `tests/test_demo1b_github_transport.py`.

Every survivor was confirmed against the full file.

| Mutant | Fix | Test set | Result | Killing test / note |
|---|---|---|---|---|
| P1 pre-check removed | WR-01 | subset | KILLED | `test_a_bad_offline_run_input_is_refused_before_any_fetch` (3 GETs) |
| P2 pre-check without the EMS half | WR-01 | subset | KILLED | same (10 GETs on the EMS case) |
| P3 pre-check without the paths half | WR-01 | subset | KILLED | same |
| P4 pre-check moved after the resolver | WR-01 | subset | KILLED | same (3 GETs) |
| P5 pre-check swallows and continues | WR-01 | subset | KILLED | same |
| P6 refusal shape swapped (`run_refusal` / `stage_refusal`) | WR-01 | subset | KILLED | same |
| P7 pre-check exit code becomes `EXIT_CONTRACT_INVALID` | WR-01 | subset | KILLED | same |
| N1 classification `try` neutered | WR-02 | subset | KILLED | `test_a_classification_failure_is_a_governed_stop_after_every_get` |
| N2 `classification_failure` never recorded | WR-02 | subset | KILLED | same |
| N3 `str(problem)` removed | WR-02 | subset | KILLED | `test_a_non_str_input_problem_is_a_governed_stop_after_every_get` |
| N4 classification failure dropped when the exit code is `EXIT_OK` | WR-02 | full run file (36) | **SURVIVED** | Equivalent on reachable paths; P30R4-IN-01 |
| N5 classification failure keeps partial results | WR-02 | full run file (36) | **SURVIVED** | Equivalent on reachable paths; P30R4-IN-01 |
| W1c `resolve_head_commit` `try` removed | WR-04 | subset | KILLED | `test_a_head_commit_failure_is_refused_before_any_fetch` |
| C4 only the two provider codes refuse | WR-06 | subset | KILLED | `test_every_provider_reachable_chain_refusal_...` (`assert 0 == 13`) |
| C4b `COMMIT_MISMATCH` ignored | WR-06 | subset | KILLED | same |
| C4c `RECORD_ID_NOT_UNIQUE` ignored | WR-06 | subset | KILLED | same |
| I1 start-clock `try` removed | IN-01 | subset | KILLED | `test_a_raising_start_clock_is_refused_before_any_fetch` |
| I2 raising start clock routed to exit 10 / `RUN_CLOCK_INVALID` | IN-01 | subset | KILLED | same |
| I3 raising start clock swallowed as `None` | IN-01 | subset | KILLED | same |
| I4 start-clock refusal shape swapped | IN-01 | subset | KILLED | same |
| W7b second `_OPENER =` binding | WR-05 | transport file | KILLED | both new tests |
| W7c `_OPENER.add_handler(ProxyHandler())` | WR-05 | transport file | KILLED | both new tests |
| W7d `_OPENER, _unused = build_opener(_NoRedirectHandler), None` | WR-05 | transport file (26) | **SURVIVED** | none; P30R4-WR-02 |
| W7e `(_OPENER := build_opener(_NoRedirectHandler))` | WR-05 | transport file (26) | **SURVIVED** | none; P30R4-WR-02 |
| W7g `globals()['_OPENER'] = build_opener(_NoRedirectHandler)` | WR-05 | transport file (26) | **SURVIVED** | none; P30R4-WR-02 |

**Totals:** 26 mutants: 21 KILLED, 5 SURVIVED (N4, N5, W7d, W7e, W7g), 0 APPLY-ERROR.

- Every KILLED log was spot-checked, and each kill was an `AssertionError`, not a compile, name
  or import error.
- Unmutated baselines: the survivor runs themselves are green baselines, with 36 and 26 passed.
- Supplementary helper probe `p30r4_w7probe.py`:
  - A `for _OPENER in (...)` rebinding (W7h) also escapes both helpers.
  - `_OPENER.handlers.append(ProxyHandler())` (W7f) is caught by the runtime half.

## Warnings

### P30R4-WR-01: A classification failure after a branch sets its stage code writes a package that contradicts the returned exit code

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1149-1198, 1205-1222`; `tests/test_demo1b_live_assessment_run.py` (`test_a_classification_failure_is_a_governed_stop_after_every_get`)

**Issue:** This defect was introduced by the P30R3-WR-02 fix.
- Each classification branch assigns `stage_exit_code` and `stage_refusal` before it builds and
  appends its limitation.
- If anything between those two steps raises, the new `except` records only
  `classification_failure`.
- `_record_late_failure` then keeps the already-set stage code, because
  `stage_exit_code != EXIT_OK`, and appends only a `RUN_UNCLASSIFIED_FAILURE` limitation.

The result is a written, schema-valid package whose only refusal statement is "The run was
refused at RUN_UNCLASSIFIED_FAILURE", returned with `exit_code=13` and
`stage_refusal=EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE`, or with 9 and
`EVALUATION_INPUT_INCOMPLETE`. The package carries no other field that names the stage code; the
run manifest holds only ids and instants. So the durable artifact never names the refusal that
the exit code reports. The classified read error (here the 429) is lost from it.

Reproduced by probes `acq_refused_reasons_missing`, `incomplete_limitation_raises` and
`problem_str_raises` (section (b)). The new test asserts exit 13, the primary code, and the
`RUN_UNCLASSIFIED_FAILURE` statement. It never asserts that the package names the primary code,
so it pins the mismatch in place.

The pre-existing R2-WR-01 paths (tally and assembly) never hit this, because there the stage's
limitation had always been appended before the late failure. It fails loud and not open, so this
is a Warning. But the package produced by a one-run authorization would misreport why the run
stopped.

**Fix:** Make each branch's effect atomic. Build the limitation first, then assign the codes
last:
```python
elif acquisition_refused:
    read_errors = [...]
    detail = "; ".join([...])
    limitation = _refusal_known_limitation(str(acquisition_primary_reason), detail)
    known_limitations.append(limitation)
    stage_exit_code = EXIT_ACQUISITION_REFUSED
    stage_refusal = acquisition_primary_reason
```
If a raise can still leave the stage code set, fall back in the `except`: append a limitation for
the stage code with a fixed detail. For example, when `stage_refusal` is set and no entry carries
it, append `_refusal_known_limitation(str(stage_refusal), "detail unavailable: " +
classification_failure)`. Extend the test to assert that
`acquisition.EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE` (or the literal) is among the package's
`limitation_code`s. Moving the stage assignment changes a governed outcome, so a developer
should confirm which code the package must carry.

### P30R4-WR-02: The WR-05 opener gate still misses three rebinding shapes (W7d, W7e, W7g survive)

**File:** `tests/test_demo1b_github_transport.py:563-586` (`_opener_rebinding_problems`), `:589-598` (`_is_opener_statement`)

**Issue:** Both new halves recognise a binding only as `ast.Assign`, `ast.AnnAssign` or
`ast.AugAssign` whose target is a bare `ast.Name`. Three shapes each rebind the module's
`_OPENER` to a default-proxy opener, which is WR-07's token-exposure regression, and all three
pass all 26 transport tests:
- W7d: `_OPENER, _unused = urllib.request.build_opener(_NoRedirectHandler), None`. The target is
  `ast.Tuple`.
- W7e: `(_OPENER := urllib.request.build_opener(_NoRedirectHandler))`. This is `ast.NamedExpr`.
- W7g: `globals()['_OPENER'] = urllib.request.build_opener(_NoRedirectHandler)`. The target is
  `ast.Subscript`.

A `for _OPENER in (...)` target also escapes the helpers (probe W7h). Because the runtime half
executes only the statements the same narrow selector picks, it cannot backstop the AST half. On
this host `getproxies()` is `{}`, so the old runtime check cannot catch these either.

This is the class P30R3-WR-05 named ("any module-level `_OPENER` binding after the first"), and
the fix closed only its two instances. It is a Warning, as in round 3.

**Fix:** Count every binding of the name, whatever the syntax, and reject dynamic rebinding:
```python
def _binds_opener(node: ast.AST) -> bool:
    return (isinstance(node, ast.Name) and node.id == "_OPENER"
            and isinstance(node.ctx, ast.Store))

bindings = sum(1 for node in ast.walk(tree) if _binds_opener(node))
# ast.Name(ctx=Store) covers Assign, AnnAssign, AugAssign, Tuple/List targets, NamedExpr,
# for/with/except targets. Also reject any string constant "_OPENER" (globals()/setattr/vars)
# and any `global _OPENER`.
```
Add planted controls for W7d, W7e, W7g and W7h next to the three that exist.

## Info

### P30R4-IN-01: WR-02's success-branch classification failure is untested (N4 and N5 survive; equivalent on reachable paths)

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1191-1198, 1221-1222`

**Issue:** N4 records a classification failure only when a stage code is already set. N5 records
the limitation without emptying the results. Both survive all 36 run tests.

They differ from HEAD only when the `else` branch raises. That branch's only fallible statement
is the unpacking of `evaluated_conditions`, and `_split_conditions` (inside the earlier catch-all)
always returns a 2-tuple. So the difference is reachable only through a planted
`_split_conditions`.

Even then the result is fail-loud: the schema refuses the inconsistent package. Probe:
`else_unpack_N4...: exit=8 stage=LIVE_PACKAGE_INVALID written=False results=21`. HEAD gives exit
14 with a written package.

**Fix:** Optionally add a case that plants `_split_conditions` to return `((),)` and asserts exit
14, `control_results == []`, and a written package.

### P30R4-IN-02: The WR-01 pre-check refusal names nothing, and the pre-GET exit-14 shapes disagree

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1022-1027` versus `:958-961` and `:985-988`

**Issue:** The pre-check catches every exception and discards its type. Four distinct caller
errors all come back as `stage_refusal=RUN_UNCLASSIFIED_FAILURE` with no package and no detail:
a bad path tuple, a duplicate path, a missing EMS root, and an EMS root without the pin. For a
Phase 31 operator preparing the one run, that is the least diagnosable refusal in the module,
yet the inputs are exactly the ones the operator supplies.

The pre-check also puts `RUN_UNCLASSIFIED_FAILURE` in `stage_refusal`. The start-clock and
head-commit refusals put it in `run_refusal`, with the same exit code and the same
"nothing written".

As a side effect, a target-refused run with a bad input is now exit 14 with no package, where it
used to be exit 6 with one (section (a)). That is acceptable, and it was not disclosed.

**Fix:** Capture `type(exc).__name__` and, for the known precondition errors
(`LiveRepositoryEvidencePreconditionError`, `ApplicabilityPreconditionError`), return it in a
result field or a stderr-safe detail. Pick one field for pre-GET unclassified refusals. Both
changes alter governed outputs, so they are for the developer.

### P30R4-IN-03: The `run_live_assessment` and `_immediate_refusal` docstrings are stale after the round-4 fixes

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:883-884, 918-930`

**Issue:**
- The "In order" paragraph omits two steps: the raising start clock (exit 14) and the WR-01
  pre-check, which runs between the profile gate and the resolver.
- `_immediate_refusal` says it is for refusals "reached before `RetainingFetch` is ever built".
  The head-commit and WR-01 pre-check refusals both happen after it is built. They issue no
  fetch, but the text is false.

This finding is separate from P30R3-IN-03, which concerns the "always govern" sentence and is
held.

**Fix:** Add the two steps to the ordered list. Reword `_immediate_refusal` to say "before any
fetch is issued".

### P30R4-IN-04: The WR-05 runtime helper can mutate the real opener, contrary to its docstring

**File:** `tests/test_demo1b_github_transport.py:600-617`

**Issue:** `namespace = dict(vars(transport))` copies references, so `namespace["_OPENER"]` is
the real `transport._OPENER` until a selected statement rebinds it. A source whose first
selected `_OPENER` statement is an `Expr` call would mutate the real opener for the rest of the
session. Examples are a reordered module, or a mutant that removes the binding but keeps an
`add_handler`. That contradicts "`transport._OPENER` itself is never touched". The same effect
polluted one row of this reviewer's own probe.

**Fix:** Before the `exec`, set `namespace["_OPENER"] = None` or delete the key, so that any
statement which reaches the opener without first binding it fails loudly.

---

_Reviewed: 2026-09-29T23:14:37Z_
_Reviewer: Claude (gsd-code-reviewer), round 4, confirmation review_
_Depth: deep_
