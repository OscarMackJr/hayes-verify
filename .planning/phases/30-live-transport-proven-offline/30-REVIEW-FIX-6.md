---
phase: 30-live-transport-proven-offline
fixed_at: 2026-09-29T00:00:00Z
review_path: .planning/phases/30-live-transport-proven-offline/30-REVIEW-5.md
iteration: 6
findings_in_scope: 3
fixed: 2
skipped: 1
status: partial
---

# Phase 30: Code Review Fix Report, Round 6

**Fixed at:** 2026-09-29
**Source review:** .planning/phases/30-live-transport-proven-offline/30-REVIEW-5.md (P30R5-)
**Iteration:** 6
**Starting HEAD:** `bfd54d2ddf`
**Rulings consulted:** deferred-items.md § DI-30-R4-01 ("exec in proxy test" accepted).

**Summary:**
- Findings in scope: 3 (P30R5-WR-01, P30R5-IN-01, P30R5-IN-02)
- Fixed: 2 (WR-01, IN-01). Both are test-only. WR-01 also corrects docstrings in the test file.
- Not changed: 1 (IN-02). It is disclosed below, as directed.
- `src/` is unchanged: `git diff --stat HEAD -- src` is empty. The B2 mutant edit was reverted
  by hand, and `cmp` against a pre-edit snapshot returned 0 (sha256
  `03bc3601…c1fb3e771` before and after).
- No existing assertion was changed or deleted. The only removed lines in either diff are the
  three corrected docstrings, one reworded comment ("every other rebinding shape" became "each
  rebinding shape listed below"), and one function signature that gained a `monkeypatch`
  parameter.

## Fixed Issues

### P30R5-WR-01: The `_OPENER` gate admits five proxy-restoring shapes, and its docstrings claim completeness

**Files modified:** `tests/test_demo1b_github_transport.py`
**Commit:** `25535a8172`
**Applied fix:** I added a shape-independent behavioural test,
`test_the_executed_module_source_yields_an_unproxied_opener_whatever_its_shape`. The existing AST
gate and runtime selector are unchanged in behaviour.

How the test works:
- **Proxy environment.** `https_proxy`, `HTTPS_PROXY`, `http_proxy` and `HTTP_PROXY` are set with
  `monkeypatch`.
- **Execution.** The transport's entire source is read from `_BEHAVIOURAL_SOURCE_PATH`, a plain
  module-level name that defaults to `MODULE_PATH` and can be redirected for a mutation run. It
  is compiled and executed as a fresh module. The namespace is `vars()` of a new module object
  built with `type(transport)(name)`, named
  `hayes_verify._demo1b_github_transport_isolated_copy`. It is never the real module's globals.
  The fresh module is registered in `sys.modules` for the test only, using
  `monkeypatch.setitem`, so a `sys.modules[__name__]` in the executed source reaches the copy.
- **Reference opener.** This is the opener "the way the module's single plain assignment builds
  it". The statements before the one plain `_OPENER` assignment run in a second fresh module,
  and then that assignment's value expression is `eval`'d there. Nothing after the assignment
  runs. The test asserts there is exactly one plain assignment.
- **`_opener_problems(opener, reference)`** inspects the object, not the source:
  - its class `is` the reference's class;
  - `set(vars(opener)) == set(vars(reference))`, so there is no instance-level `open` or any
    other override;
  - no leaf in any instance table (`handlers`, `handle_open`, `handle_error`,
    `process_request`, `process_response`) is proxy-related. Proxy-related means any class in
    its MRO is named `*proxy*`, or it has non-empty `.proxies`, or it has any attribute named
    `*proxy*`;
  - every leaf handler is one of the opener's own `handlers`, by identity;
  - the shape of all tables (containers, keys, and handler class qualnames) equals the
    reference's.
- **Assertions.**
  - The reference itself has no problems.
  - The executed source's `_OPENER` has no problems.
  - The real imported `transport._OPENER`, checked against a reference built from the tracked
    source, has no problems. This covers mutation at import time.
  - As in-test positive controls, X1–X5 are appended to the tracked source and executed the same
    way. Each is reported.
- **D30-07.** The module type is taken from the loaded transport module (`type(transport)`), and
  every urllib class is reached only through the executed source's own namespace. The test file
  adds no import and names no `urllib`, `importlib` or `types` import. The D30-07 gate
  (`tests/test_demo1b_phase30_governance.py`) and `tests/test_aa4_suite_offline.py` pass, and
  neither pin was bumped.

I corrected three docstrings and one comment:
- `_opener_hazard`: "Every other shape is reported" became "The shapes reported are exactly those
  listed here". It now also names P30R5-WR-01's five unreported shapes and the behavioural
  backstop.
- `_opener_rebinding_problems`: "every way" became "the listed ways". It now says it covers only
  the shapes `_opener_hazard` lists, that P30R5-WR-01's five pass it, and it names the backstop.
- `_is_opener_statement`: "defining it cannot change the opener" was removed. It now says a
  class body and a `def`'s defaults and decorators run at definition (X4), that `exec("...")` and
  `__builtins__` access are not selected, and that the backstop covers them.
- The in-test comment "every other rebinding shape is reported too" became "each rebinding shape
  listed below is reported too".

**RED/GREEN (scratch copies only; the tracked file was never edited).**
- **Setup.** `scratchpad/r6/make_copies.py` wrote six copies of the transport source. Each has
  the plant inserted directly after the real `_OPENER` line; X0 has no plant. The scratch plugin
  `scratchpad/r6/r6_redirect.py`, loaded with `-p r6_redirect` and `PYTHONPATH=scratchpad/r6`,
  sets `_BEHAVIOURAL_SOURCE_PATH` from `R6_SOURCE`. Each run logged exactly one "R6 redirected"
  line.
- **Command.** `./.venv/Scripts/python.exe -m pytest -q -s -p tests.aa4_suite_netblock -p r6_redirect tests/test_demo1b_github_transport.py -k whatever_its_shape`

| Copy | Plant | Result | First reported problem |
|---|---|---|---|
| X0 | none (the real source) | **1 passed**, exit 0 (GREEN) | none |
| X1 | `exec("_OPENER = urllib.request.build_opener(_NoRedirectHandler)")` | **1 failed**, exit 1 | `proxy-related ProxyHandler in handlers` (+4) |
| X2 | `_OPENER.open = urllib.request.build_opener(_NoRedirectHandler).open` | **1 failed**, exit 1 | `instance attributes [..., 'open', ...] differ from the reference's` (+3) |
| X3 | `_OPENER.handle_open.update(urllib.request.build_opener(_NoRedirectHandler).handle_open)` | **1 failed**, exit 1 | `UnknownHandler in handle_open is not an own handler` (+11) |
| X4 | `class _Installer:` whose body does the X3 update | **1 failed**, exit 1 | `UnknownHandler in handle_open is not an own handler` (+11) |
| X5 | `__builtins__['globals']()['_OP' + 'ENER'] = urllib.request.build_opener(_NoRedirectHandler)` | **1 failed**, exit 1 | `proxy-related ProxyHandler in handlers` (+4) |

Every RED failed at the same line, the assertion on the executed source's `_OPENER`
(`tests/test_demo1b_github_transport.py:944` at the time of the run), with an `AssertionError`.

**GREEN:** the whole transport file gave `27 passed` (26 existing plus 1 new).
`ruff check tests/test_demo1b_github_transport.py` gave "All checks passed!". The two lint gates
and the Phase 30 governance file together gave `28 passed`, EXIT=0.

### P30R5-IN-01: The finish-clock precedence was pinned for exits 6, 7 and 13 only

**Files modified:** `tests/test_demo1b_live_assessment_run.py`
**Commit:** `c3872396f7`
**Applied fix:** I extended
`test_a_raising_finish_clock_keeps_an_earlier_stage_refusals_own_code` additively. The existing
`cases` loop is untouched. A second loop, `later_cases`, runs the same assertions for three more
cases. Each is first run governed, with a working clock, which writes a package and returns the
stage code. It is then run with the raising finish clock, which must keep the exit code and stage
code, set `run_refusal` to RUN_UNCLASSIFIED_FAILURE, write no package, and keep the same retained
IDs.
- **target unavailable:** `RawReply(429)` on `repository_url()`. Expected exit 11 and
  `TARGET_RESOLUTION_UNAVAILABLE`.
- **retention refused in resolution:** `writer.retain_response` raises
  `RetainedWriteRefusedError("ARTIFACT_ALREADY_EXISTS")` at `RESP-0001`. Expected exit 8 and
  `ARTIFACT_ALREADY_EXISTS`.
- **evaluation incomplete:** `evaluators.evaluate_every_control` returns a planted
  `input_problems`. Expected exit 9 and `EVALUATION_INPUT_INCOMPLETE`.

The per-case patches are scoped with `monkeypatch.context()`. That required adding a
`monkeypatch` fixture parameter to the signature, which is the diff's only removed line.

**RED:** src was hand-edited at `demo1b_evidence_acquisition.py:1282`, the finish-clock
`"exit_code"` line, and restored by hand.
- **Command.** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_live_assessment_run.py -k keeps_an_earlier_stage_refusals_own_code`

| Mutant | Kept codes | Result | Failing case |
|---|---|---|---|
| none (GREEN) | all | **1 passed**, exit 0 (27.90s) | none |
| B2 (the reviewer's) | 6, 7, 13 | **1 failed**, exit 1 | `target unavailable`: `assert 14 == 11` |
| B2a (my own extra) | 6, 7, 13, 11 | **1 failed**, exit 1 | `retention refused in resolution`: `assert 14 == 8` |
| B2b (my own extra) | 6, 7, 13, 11, 8 | **1 failed**, exit 1 | `evaluation incomplete`: `assert 14 == 9` |

So each of the three new cases is independently load-bearing. After the restore:
- `cmp src/hayes_verify/demo1b_evidence_acquisition.py scratchpad/r6/acq_before_b2.py` returned 0.
- `git diff --quiet HEAD -- src` returned 0, after `git update-index -q --refresh`.

`ruff check tests/test_demo1b_live_assessment_run.py` gave "All checks passed!".

## Skipped Issues

### P30R5-IN-02: The WR-01 fallback and its guards are untested, and the fallback is silent

**File:** `src/hayes_verify/demo1b_evidence_acquisition.py:1220-1239`
**Reason:** It is disclosed only, as directed. No change was made, since this round is test-only
and `src/` is out of scope.
**Original issue:** Mutants A3 (dedup removed), A4 (the `RUN_UNCLASSIFIED_FAILURE` exclusion
removed) and A5 (`pass` becomes `raise`) survive the full run file. A7 (non-str guard removed)
survives the subset. The reviewer judged all four equivalent on every reachable path, so this is
not a defect. If the `except Exception: pass` fallback were ever reached, the package would
silently revert to the round-4 shape: RUN_UNCLASSIFIED_FAILURE alone, with no stage-code
limitation and no trace. That is not fail-open, because the results stay empty and the exit code
stays non-zero. The reviewer's optional fix was to fold a flag into the RUN_UNCLASSIFIED_FAILURE
detail. It remains open for a developer decision. Fixer disclosure 3 of round 5 already records
the same point.

## Disclosures

1. **The backstop is behavioural, not complete.**
   - It executes every statement of the source and inspects the resulting object, so it does not
     depend on syntax shape.
   - It does not detect a plant that monkeypatches shared state outside the module's own
     namespace. Examples are a class-level override on the shared `OpenerDirector`, or a
     replacement of `build_opener` or `ProxyHandler` in the shared urllib module. That state is
     shared with the reference, and the reference is built after such a plant would have run.
   - Such a plant, executed in the test, would also leak into the rest of the session. None of
     X1–X5 does this; each touches only the fresh module's `_OPENER`.
   - These cases were not chased, per the instruction not to chase more shapes.
2. **The real-module half had no RED of its own.** The check on the real `transport._OPENER` was
   not shown RED, because that would need an edit to src or a mutation of the live opener. It
   uses the same `_opener_problems` function that went RED on all five copies.
3. **The proxy-relatedness predicate is name-based.** It matches "proxy" in MRO class names and
   in attribute names. I checked every handler in the real opener: none has "proxy" in any class
   or attribute name, so the check does not fire on the clean opener. A proxy handler class whose
   name and attributes avoid "proxy" would still be caught by the foreign-handler and table-shape
   checks, provided it is added to a dispatch table.
4. **Scratch files** are all in
   `C:\Users\OMack\AppData\Local\Temp\claude\C--temp-standars-hayes-verify\78b666b5-21d5-4318-9d78-6b185f349e2c\scratchpad\r6\`.
   They are `probe_dir.py`, `make_copies.py`, `r6_redirect.py`, `red_wr01.sh`, `copy_X*.py`,
   `red_wr01_*.txt`, `in01_*.txt`, `acq_before_b2.py`, `green1.txt`, `lint1.txt` and
   `final.txt`. None is in the repo.
5. **Safety.** No network, live run, or real token was used. No `git add -A`, `git add .`,
   clean, reset, stash, `checkout --` or restore was run. No gsd-sdk state, roadmap or
   requirements helper was used. STATE, ROADMAP, REQUIREMENTS and deferred-items were not
   edited.

## Final verification

The final command was run in the background, with output in `scratchpad/r6/final.txt`:

`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_*.py tests/test_aa4_suite_credential_sweep.py tests/test_aa4_suite_offline.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py`

Result: **387 passed in 188.43s**, EXIT=0.

- **Commits:** `25535a8172` (WR-01) and `c3872396f7` (IN-01). Each touches exactly one path, per
  `git show --name-status`.
- **Porcelain:** 265 after both commits, the same as the baseline. With this report it is 266.

---

_Fixed: 2026-09-29_
_Fixer: Claude (gsd-code-fixer), round 6_
_Iteration: 6_
