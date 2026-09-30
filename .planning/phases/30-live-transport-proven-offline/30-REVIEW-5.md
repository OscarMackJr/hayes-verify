---
phase: 30-live-transport-proven-offline
reviewed: 2026-09-29T00:00:00Z
depth: deep
round: 5
reviewed_at_head: 63e529ed60
id_prefix: P30R5-
verifies:
  - .planning/phases/30-live-transport-proven-offline/30-REVIEW-FIX-5.md
rulings: .planning/phases/30-live-transport-proven-offline/deferred-items.md § DI-30-R4-01
scope: "git diff f5720e7a38 55b3bffdf2 -- src tests"
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo1b_evidence_acquisition.py
  - tests/test_demo1b_live_assessment_run.py
  - tests/test_demo1b_github_transport.py
findings:
  critical: 0
  warning: 1
  info: 2
  total: 3
status: issues_found
---

# Phase 30: Code Review Report, Round 5 (confirmation review)

**Reviewed:** 2026-09-29, at HEAD `63e529ed60`
**Depth:** deep. This covers the five fix commits `e23cf935d1`..`55b3bffdf2`, judged against
DI-30-R4-01's wording. It includes 16 finish-clock path probes, 8 opener-shape probes, a
confinement probe and 21 mutant runs.
**Files Reviewed:** 3
**Status:** issues_found

## Summary

**Verdicts, judged against the exact wording of DI-30-R4-01:**

| Finding | Ruling | Verdict |
|---|---|---|
| P30R4-WR-01 | "Keep 13, record both" | **CLOSED** |
| P30R3-WR-03 (and P30R3-IN-03) | "Earlier stage's code" | **CLOSED** (see P30R5-IN-01 for a test-pin gap) |
| P30R4-WR-02 | not ruled (test hardening) | **PARTIAL**: the four named shapes are closed, but the class is not (P30R5-WR-01) |
| P30R4-IN-02 / IN-03 | not ruled (docstrings) | **CLOSED** |
| P30R4-IN-04 | not ruled (docstring) | **CLOSED** |

- **No Critical.** No probe or mutant produced exit 0 with a package that reads as success.
- **No tracked file edited.** `git diff --stat HEAD -- src tests` is empty, and the porcelain
  count is 265 before and after. This report is the only new path.
- `ruff check` on the three files (only those): All checks passed.
- Every pytest run used `-p tests.aa4_suite_netblock`, with no `--basetemp`, one process at a
  time. There was no network use and no live run, and the DEMO-1B authorization is unconsumed.
- Scratch: `…/scratchpad/r5review/`. It holds `test_p30r5_probe.py` (the probes), `probe_q2.txt`,
  `probe.txt`, `p30r5_mut.py` (the plugin), `drive.sh`, and `acq_subset/`, `acq_full/` and
  `x_transport/` (logs plus `summary.txt`).

### 1. P30R4-WR-01: CLOSED

- The ruling said "keep the exit code the stage chose, and also record that stage's own code as
  a limitation in the package, next to RUN_UNCLASSIFIED_FAILURE". Probe `classfail13_governed`
  gives:
  `exit=13 stage=EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE kl=[…, EVIDENCE_REPOSITORY_PROVIDER_UNAVAILABLE, RUN_UNCLASSIFIED_FAILURE]`.
  The exit code is kept, both codes are present, and they are adjacent.
- **The exit-9 case is pinned on its own.** The fixer had RED only for exit 13. My mutant A8
  skips the append for exit 9 only, and it is KILLED by the new test's second case.
- **Is the `except Exception: pass` fallback safe?** Yes.
  - The guarded block has only one mutation, the final `append`. Nothing before it mutates
    state, so a raise cannot leave a half-built entry.
  - Its inputs are module-built dicts and a fixed f-string over `str` values. On any reachable
    path it cannot raise, which is why A5 (re-raise instead of `pass`) survives the full file as
    an equivalent mutant.
  - If it were somehow reached, the package would revert to the round-4 shape, with
    `RUN_UNCLASSIFIED_FAILURE` alone. That would be silent (P30R5-IN-02). It is not fail-open:
    the results are still empty and the exit code is still non-zero.
- **The two conditions are equivalent on reachable paths.**
  - The dedup condition (`not in recorded_codes`) and the `!= RUN_UNCLASSIFIED_FAILURE` exclusion
    each survive the full file (A3, A4).
  - Both are equivalent there. In the `else` arm only base limitations precede the append. The
    `run_failure` arm is the only one that sets `RUN_UNCLASSIFIED_FAILURE`, and its append cannot
    raise.
  - They are defensive, not load-bearing. Recorded under IN-02.

### 2. P30R3-WR-03: CLOSED. Every path that reaches the finish clock with a non-OK stage

These are probes, each first run with a working clock and then with a finish clock that raises:

| Path | Governed (working clock) | Finish clock raises | Matches ruling? |
|---|---|---|---|
| target refused (6) | exit 6, pinned by test | 6 / TARGET_REPOSITORY_SUBSTITUTED / run=RUF / no package | yes |
| profile refused (7) | pinned by test | 7 | yes |
| retention refusal in resolution (8) | exit 8 / ARTIFACT_ALREADY_EXISTS | 8 / ARTIFACT_ALREADY_EXISTS / run=RUF / no package | yes (not pinned; IN-01) |
| evaluation incomplete (9) | exit 9 / EVALUATION_INPUT_INCOMPLETE | 9 / EVALUATION_INPUT_INCOMPLETE / run=RUF / no package | yes (not pinned; IN-01) |
| target unavailable (11) | exit 11 / TARGET_RESOLUTION_UNAVAILABLE | 11 / same / run=RUF / no package | yes (not pinned; IN-01) |
| acquisition refused (13) | pinned by test | 13 | yes |
| classification failure after exit 13 is set (`_record_late_failure` keeps 13) | 13 / EVIDENCE_…_UNAVAILABLE | 13 / EVIDENCE_…_UNAVAILABLE / run=RUF | yes |
| generic exception in resolution (14) | 14 / RUF | 14 / RUF / run=RUF | yes: the stage's own code is 14 |
| run_failure in acquisition (14) | 14 / RUF | 14 / RUF / run=RUF | yes |
| tally failure, no earlier stage (`_record_late_failure` sets 14) | 14 / RUF | 14 / stage=RUF / run=RUF | yes: exit 14 either way |
| clean run | 0 | 14 / stage=None / run=RUF | yes (DI-30-R2-01 as narrowed) |
| write refusal | not reachable before the finish clock | n/a | the writer runs after the clock |
| malformed (not raising) finish instant after target refused | n/a | 10 / stage=TARGET_REPOSITORY_SUBSTITUTED / run=RUN_CLOCK_INVALID | outside the ruling (it names the raising clock only); disclosed, and the docstring now names it as the one exception |

No path contradicts the ruling. In the tally-failure row, `stage_refusal` becomes
`RUN_UNCLASSIFIED_FAILURE`, not `None`. That is consistent with "EXIT_RUN_FAILED only when none
did", since the exit code is 14 either way, and the docstring does not promise `None` there.
P30R3-IN-03 is closed: the "always govern" sentence is now true, with its one exception named.

### 3. P30R4-WR-02: PARTIAL

- **Closed.** W7d, W7e, W7g, W7h and the 16 other planted shapes are reported by the AST half and
  selected by the runtime selector.
- **Confinement: yes.** Probe `test_q3_confinement` re-ran the five executed plants (tuple,
  walrus, `globals()[…]`, `vars()[…]`, `for`). Afterwards `transport._OPENER` had the same
  identity and the same handlers, and no `_unused` leaked into the real module.
  - `globals()` and `vars()` inside `exec(code, namespace)` resolve to the copy.
  - The `sys.modules[__name__]` plants are only parsed, never executed, because `__name__` in
    the copy still names the real module.
- **Not closed.** Five further shapes pass all 26 transport tests. Each one leaves the transport's
  opener proxied under `https_proxy`: see P30R5-WR-01.

### 4. Docstrings

- **Accurate.**
  - The `run_live_assessment` "In order" paragraph: the start clock, the HEAD read, and the
    pre-GET check between the profile gate and the resolver, with its 14-over-6 precedence.
  - The raising-finish-clock sentence and the closing "one exception" sentence, which were
    checked against every path in the table above.
  - The `_immediate_refusal` docstring. `RetainingFetch.__init__` does no I/O
    (`demo1b_retained_response_writer.py:188-192`).
  - The IN-04 shallow-copy docstring on `_opener_built_under_a_proxy`.
- **Not accurate.** These are the docstrings introduced by the WR-02 commit itself:
  - `_opener_hazard` says "Every other shape is reported".
  - `_opener_rebinding_problems` says it covers "every way the module's source could re-open
    WR-07".
  - `_is_opener_statement` says of a `def` or `class` that only reads `_OPENER`: "defining it
    cannot change the opener".

  All three are false (P30R5-WR-01).

## Narrative Findings (AI reviewer)

## Warnings

### P30R5-WR-01: The hardened `_OPENER` gate still admits five proxy-restoring shapes, and its docstrings claim completeness

**File:** `tests/test_demo1b_github_transport.py:586-628` (`_opener_hazard`), `:642-660` (`_opener_rebinding_problems`), `:663-677` (`_is_opener_statement`)

**Issue:** Each shape below was planted after the real `_OPENER` line in a scratch copy, with
`MODULE_PATH` pointed at the copy and the live `_OPENER` rebuilt as the mutated module would build
it. Every one passes **all 26 transport tests**.

An independent probe then ran the whole plant, not just the selector's subset, under a planted
`https_proxy`. In every case a proxying `ProxyHandler` ended up in the opener's live dispatch
(`real_effect_proxied=True`). That is WR-07's token-exposure regression.

| Shape | AST half | Runtime selector | Why it escapes |
|---|---|---|---|
| X1 `exec("_OPENER = urllib.request.build_opener(_NoRedirectHandler)")` | `[]` | not selected | the constant is the whole code string, never equal to `"_OPENER"`; `exec`/`eval`/`compile` are not in `_DYNAMIC_NAMESPACE_CALLS` |
| X2 `_OPENER.open = urllib.request.build_opener(_NoRedirectHandler).open` | `[]` | selected | an attribute store on `_OPENER` named `open` is not a hazard; `_carries_a_proxy_handler` inspects only `.handlers`, which is unchanged |
| X3 `_OPENER.handle_open.update(urllib.request.build_opener(_NoRedirectHandler).handle_open)` | `[]` | selected | an in-place mutation of the dispatch table; `.handlers` is unchanged, so the runtime check is blind |
| X4 `class _Installer:` whose body is `_OPENER.handle_open.update(...)` | `[]` | **not selected** | a class body executes at definition, but the selector skips `ClassDef` without a hazard. X6 (a `def` default argument) and X7 (a class body calling `getattr(_OPENER, 'add_' 'handler')(ProxyHandler())`) also escape, by probe |
| X5 `__builtins__['globals']()['_OP' + 'ENER'] = …` | `[]` | not selected | `globals` is reached by subscript, not a bare-name call, and the key is built dynamically |

The fix closes P30R4-WR-02's four named instances, but not the class it named ("any rebinding"),
which is what commit `2e5cb2c4e9` claims ("reject every _OPENER rebinding but the one plain
assignment").

- **X1 and X5 are true rebindings** of `_OPENER`, so they fall inside that claim.
- **X2, X3 and X4 are extensions**, the W7c class that `test_the_opener_is_bound_once_and_never_extended` names.
- **The docstrings overstate.** `_opener_hazard` says "Every other shape is reported", and
  `_is_opener_statement` says a definition "cannot change the opener". Both read as proof of
  absence, which CLAUDE.md § Threat models forbids asserting without a check behind it.
- **Severity.** This is a Warning, not Critical. The shipped module contains none of these shapes;
  the defect is in the regression gate, as in rounds 3 and 4.

**Fix:** Close the gaps additively, keeping every existing assertion.
```python
_DYNAMIC_NAMESPACE_CALLS = frozenset({"globals", "vars", "locals", "setattr", "delattr",
                                      "exec", "eval", "compile", "getattr", "__import__"})

# in _opener_hazard:
if isinstance(node, ast.Name) and node.id in {"__builtins__", "builtins"}:
    return f"builtins access at line {line}"
if isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store | ast.Del):
    root = node.value
    while isinstance(root, ast.Attribute | ast.Subscript):
        root = root.value
    if isinstance(root, ast.Name) and root.id == "_OPENER":
        return f"attribute store on _OPENER at line {line}"
if isinstance(node, ast.Attribute) and node.attr in {"handle_open", "handlers",
                                                      "process_request", "process_response"}:
    return f"opener dispatch table touched at line {line}"

# in _is_opener_statement: select a ClassDef or def that mentions _OPENER anywhere outside a
# function body (class body, decorators, defaults), not only one containing a hazard.

# in _carries_a_proxy_handler: also scan every list in opener.handle_open, and the __self__ of
# opener.open when it is not the opener itself.
```
Plant X1-X5 as positive controls in `rebinding_suffixes`. Also correct the three docstrings to
say "every shape listed", not "every shape".

## Info

### P30R5-IN-01: The finish-clock precedence is pinned for exits 6, 7 and 13 only

**File:** `tests/test_demo1b_live_assessment_run.py:1188-1269` (`test_a_raising_finish_clock_keeps_an_earlier_stage_refusals_own_code`)

**Issue:** Mutant B2 keeps the stage's exit code only for 6, 7 and 13, and gives 14 otherwise. It
survives the **full run file (38 passed)**. My probes show the code is correct for 8, 9 and 11,
but no test pins them. The ruling says "Pin it with tests". The source uses one generic
expression, so the risk is low.

**Fix:** Add three cases to the existing loop:
- target unavailable (`RawReply(429)` on `repository_url()`) → 11;
- a `retain_response` refusal at `RESP-0001` → 8 / `ARTIFACT_ALREADY_EXISTS`;
- a planted `input_problems` → 9.

### P30R5-IN-02: The WR-01 fallback and its guards are untested, and the fallback is silent

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1220-1239`

**Issue:** A3 (dedup removed), A4 (the `RUN_UNCLASSIFIED_FAILURE` exclusion removed) and A5
(`pass` → `raise`) each survive the full run file. A7 (non-str guard removed) survives the subset.
All four are equivalent on every reachable path, so this is not a defect.

If the `pass` were ever reached, the package would silently fall back to the contradiction that
round 4 recorded, with no trace. Fixer disclosure 3 already records this.

**Fix:** Optional. Set a flag in the fallback and fold it into the `RUN_UNCLASSIFIED_FAILURE`
detail, for example "(stage code not recorded)". Otherwise leave it disclosed.

## Mutant table

Test sets:
- "subset": `-k "classification or finish_clock"` on the run file, 4 tests.
- "full": all 38 tests in the run file.
- "transport": all 26 tests in the transport file.

The acquisition mutants were exec'd in memory into the live module. The X mutants used a scratch
copy of the transport source. Every mutant log shows `applied=1` and no APPLY-ERROR, and every
KILLED run failed on an `AssertionError`.

| Mutant | Fix | Test set | Result | Killing test / note |
|---|---|---|---|---|
| A1 stage-code append disarmed | R4-WR-01 | subset | KILLED | `…package_names_both_the_stage_code_and_the_unclassified_code` |
| A2 detail omits the failure name | R4-WR-01 | subset | KILLED | same |
| A3 dedup condition removed | R4-WR-01 | full | SURVIVED | equivalent (IN-02) |
| A4 `!= RUN_UNCLASSIFIED_FAILURE` removed | R4-WR-01 | full | SURVIVED | equivalent (IN-02) |
| A5 fallback re-raises | R4-WR-01 | full | SURVIVED | equivalent: unreachable (IN-02) |
| A6 `RUN_UNCLASSIFIED_FAILURE` limitation suppressed | R4-WR-01 | subset | KILLED | both classification tests |
| A7 `_is_non_empty_str` guard removed | R4-WR-01 | subset | SURVIVED | equivalent: `stage_refusal` is always a str when set (IN-02) |
| A8 append skipped for exit 9 only | R4-WR-01 | subset | KILLED | the new test's exit-9 case |
| B1 finish exit reverted to 14 | R3-WR-03 | subset | KILLED | `…keeps_an_earlier_stage_refusals_own_code` |
| B2 finish keeps only 6/7/13 | R3-WR-03 | full | SURVIVED | IN-01 |
| B3 `14 if stage_refusal is None else stage_exit_code` | R3-WR-03 | subset | SURVIVED | equivalent: `stage_refusal` is None exactly when the stage is OK |
| B4 finish `run_refusal` dropped | R3-WR-03 | subset | KILLED | both finish-clock tests |
| X1 `exec("_OPENER = …")` | R4-WR-02 | transport | SURVIVED | WR-01 |
| X2 `_OPENER.open = …` | R4-WR-02 | transport | SURVIVED | WR-01 |
| X3 `_OPENER.handle_open.update(…)` | R4-WR-02 | transport | SURVIVED | WR-01 |
| X4 class-body mutation | R4-WR-02 | transport | SURVIVED | WR-01 |
| X5 `__builtins__['globals']()[…]` | R4-WR-02 | transport | SURVIVED | WR-01 |

**Totals:** 17 mutants. 6 KILLED (A1, A2, A6, A8, B1, B4) and 11 SURVIVED:
- 5 equivalent: A3, A4, A5, A7 and B3;
- 1 test gap: B2;
- 5 gate escapes: X1-X5.

There were 0 APPLY-ERROR. A7 and B3 were confirmed only against the subset, so their equivalence
rests on reasoning, not a full-file run.

---

_Reviewed: 2026-09-29_
_Reviewer: Claude (gsd-code-reviewer), round 5_
_Depth: deep_
