---
phase: 92-address-tech-debt-v8-0-carried-findings
plan: 05
subsystem: demo6-console src and tests
tags: [tech-debt, D92-06, console, server, comments, R92-S4]
requires: ["92-04"]
provides:
  - "comment-only fixes for CR91-IN-03, CR91-IN-04, CR90-IN-02, CR90-IN-04, CR89-IN-11, proven by 92-astequal.py"
  - "TRUNCATED_NOTE built from CAP_BYTES (CR90-IN-03) with a named, load-bearing test"
  - "_ConsoleServer (allow_reuse_address False, daemon_threads False) for CR89-IN-05 and CR89-IN-06 (exit code unchanged, R92-S4)"
affects:
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_pages.py
  - src/hayes_verify/demo6_console.py
  - src/hayes_verify/demo6_console_views.py
  - tests/test_demo6_console_views.py
  - tests/test_demo6_console_server.py
tech-stack:
  added: []
  patterns: ["docstring-blanking AST-equality inspection for comment-only edits", "in-memory load-bearing legs under pytest.raises(AssertionError) with _red"]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo6_console_server.py
    - src/hayes_verify/demo6_console_pages.py
    - src/hayes_verify/demo6_console.py
    - src/hayes_verify/demo6_console_views.py
    - tests/test_demo6_console_views.py
    - tests/test_demo6_console_server.py
decisions:
  - "R92-S4 applied as ruled (Fix, keep exit 0): one _ConsoleServer subclass; exit code after Ctrl-C stays 0, disclosed as fixing CR89-IN-06 only in part"
requirements-completed: []
metrics:
  completed: 2026-12-19
  tasks: 3
  files: 6
---

# Phase 92 Plan 05: D92-06 src-touching console Info items Summary

The eight src-touching D92-06 FIX items are done. Five are comment or docstring text only, proven by an
AST-equality inspection command. The truncation note is now an f-string over `CAP_BYTES` with byte-identical text.
The console serves through `_ConsoleServer`, a `ThreadingHTTPServer` subclass with `allow_reuse_address = False` and
`daemon_threads = False`, per R92-S4. With 92-04 this completes the 14 FIX items of D92-06 (R92-S1 accepted the
fifteenth).

## Commits

| Commit | Hash | Files |
|--------|------|-------|
| C92-6C `docs(92-05): comment-only fixes (D92-06: CR91-IN-03, CR91-IN-04, CR90-IN-02, CR90-IN-04, CR89-IN-11)` | 495d4528cb | M demo6_console_server.py, demo6_console_pages.py, demo6_console.py |
| C92-6D `fix(92-05): build the truncation note from CAP_BYTES (D92-06: CR90-IN-03)` | 81c2943356 | M demo6_console_views.py, tests/test_demo6_console_views.py |
| C92-6E `fix(92-05): serve through a non-daemon, no-reuse server class; Ctrl-C keeps exit 0 (D92-06: CR89-IN-05, CR89-IN-06 partial, R92-S4)` | 7fedcaa598 | M demo6_console_server.py, tests/test_demo6_console_server.py |

C6C_PARENT is b56b1afb67 (the 92-04 SUMMARY commit). Porcelain was 266 after each commit.

## Step 0 (`C:/temp/v80-p92/plan/92-05-start.txt`)

HEAD b56b1afb67, N0 266, PROC 0, ADDITIVE_SHA_OK 1 (92-additive.py sha256 8272089b...6135 matches), DEFS 14 54
(views, server), EMPTY_FORM_PHRASE 0, TS_CALLS 1, 92-04's SUMMARY commit is HEAD: `STEP0 OK`.

## Task 1: comment-only items (C92-6C)

- CR91-IN-03: comment above the last `return` of server `_run_line`: unreachable while the core's `_run_id_problem`
  and the server's `_is_run_id` use the same `citations.RUN_ID_PATTERN`; kept as a defensive answer with the generic
  code explanation.
- CR91-IN-04: the CR90G-IN-03 branch comment now says the stored approval is answered by a 409
  CONSOLE_APPROVAL_EXISTS page with the Authorization link, never the empty form (`never the empty form` count 1).
- CR89-IN-11 / CR90-IN-02: comments on the `render_target` `if problems:` branch (exercised by
  `test_every_renderer_escapes_its_values`) and the `render_refusal` CONSOLE_ENVELOPE_MALFORMED branch (exercised by
  `test_the_malformed_envelope_page_shows_the_exit_code_and_points_to_the_run_listing`), both marked defensive; the
  envelope comment says why it has no Runs link.
- CR90-IN-04: `_cited_entries` docstring extended: the coded row is reachable only by monkeypatching
  `citations.resolve_store_citation`; the value is the package's cited-record descriptor, not the evidence record.

Inspection command `C:/temp/v80-p92/92-astequal.py` (ASTEQUAL_SHA
db2774c445654dd12c94f9e8e4a037c049e2ca4c3218e7610d420256e657b4e1). It blanks every module, class and function
docstring to `pass` in both trees and compares `ast.dump`.

- `92-05-ast.txt` (worktree vs HEAD before the commit), and re-run against HEAD~1 after the commit:
  `AST_EQUAL src/hayes_verify/demo6_console_server.py`, `AST_EQUAL src/hayes_verify/demo6_console_pages.py`,
  `AST_EQUAL src/hayes_verify/demo6_console.py`.
- Negative control `NEG_ASTEQUAL_FIRES`: `--files 92-05-neg-old.py 92-05-neg-new.py` (one added statement) printed
  `AST_DIFFERS`, exit 1. Positive control: a pair that differs only in docstring and comment text printed
  `AST_EQUAL`, exit 0.
- Verify set (pages, server, core, boundary, lint line length) `92-05-c.txt`: `EXIT=0`, `154 passed in 25.09s`.
  Ruff clean on the three files.

## Task 2: CR90-IN-03 (C92-6D)

- `TRUNCATED_NOTE` is `f"Value truncated at {CAP_BYTES} bytes; ..."`. NOTE_SHA before and after:
  f1a3232c436e81cf99130855ca1277bd954721af432dc84a5a17772fe2270bc0 (EQUAL), so the note text did not change.
- New tests: `test_the_truncation_note_names_the_cap` (cap in the note; by `ast`, the assignment is a `JoinedStr`
  with one `FormattedValue` of `Name` `CAP_BYTES`; rebuilt from its parts it equals the module value) and
  `test_the_truncation_note_is_load_bearing` (rebuilt for cap 5: `"5 bytes"` in, `"4096"` out; a planted literal form
  makes the shape assertion raise AssertionError, RED line `truncation_note_literal`). No eval/exec/compile.
- `92-05-v.txt` (views, boundary, lint line length): `EXIT=0`, `47 passed in 11.05s`.
- `ADDITIVE_OK tests/test_demo6_console_views.py` against PLAN_BASE dfb6edff31. Ruff clean.

## Task 3: CR89-IN-05 and CR89-IN-06 per R92-S4 (C92-6E)

- Src: module-level `class _ConsoleServer(ThreadingHTTPServer):` with a docstring citing CR89-IN-05, CR89-IN-06 and
  R92-S4; `allow_reuse_address = False`, `daemon_threads = False` (`block_on_close` stays True from the stdlib).
  `main` builds `httpd = _ConsoleServer(address, make_handler(state))`; nothing else in `main` changed and `return 0`
  after Ctrl-C stays. No new import, no new src module. Docstring agent picks 1, 9 and 10 reworded so they stay true.
- Counts: `class _ConsoleServer(ThreadingHTTPServer):` 1; `ThreadingHTTPServer(` 0; `_ConsoleServer(address` 1;
  socket import 0.
- Edited existing tests (the two named ones; disclosed): in `test_the_server_module_defines_main_and_a_main_guard` the
  tuple entry `"ThreadingHTTPServer"` was **replaced** by `"_ConsoleServer"`, and
  `assert issubclass(server._ConsoleServer, server.ThreadingHTTPServer)` was added; in
  `test_a_bind_failure_is_coded_and_non_zero` the monkeypatch target `"ThreadingHTTPServer"` became `"_ConsoleServer"`.
  `git diff -U0` showed exactly these two removed lines.
- New tests: `test_the_console_server_class_refuses_address_reuse_and_waits_for_request_threads`,
  `test_a_ctrl_c_closes_the_server_once_and_exits_zero` (fake server class, nothing binds: returns 0, stderr exactly
  `console stopped\n`, one close, stdout one launch line), `test_the_console_server_class_is_load_bearing` (in memory,
  `daemon_threads` True and then `allow_reuse_address` True each make the class test raise AssertionError; RED lines
  `console_server_daemon_threads` and `console_server_allow_reuse_address` both printed).
- `92-05-vset.txt` (the plan's full verify set, incl. the four crash-matrix/consumption node ids): `EXIT=0`,
  `332 passed in 74.37s`.
- `ADDITIVE_OK tests/test_demo6_console_server.py` against PLAN_BASE. Ruff clean on both files.

## Disclosure: CR89-IN-06 is a partial fix

Per R92-S4 ("Fix, keep exit 0 (Recommended)"), the exit code after Ctrl-C stays 0, so an operator script cannot tell an
interrupted run from a clean stop by exit code (T-92-43, accepted by that ruling). A second Ctrl-C during the
`server_close` join surfaces the stdlib traceback. A real interrupted run is not fixture-testable here; the threading
part is covered only by the class-attribute test and its load-bearing leg, and the Ctrl-C path by the fake-server test.

## Agent picks (not rulings)

- The comment wordings of the five comment-only items, and the rewording of docstring picks 1, 9 and 10: agent pick
  (not a ruling).
- The positive control pair for 92-astequal.py, and the extra lint test in the Task 2 run: agent pick (not a ruling).
- The fake server's shape and the launch-line prefix check in the Ctrl-C test: agent pick (not a ruling).

## Deviations from Plan

None. The plan's one stated exception (the replaced composition-tuple entry) is disclosed above. No forbidden command
was attempted. No STOP rule fired. STATE.md, ROADMAP.md and REQUIREMENTS.md were not edited.

## Self-Check: PASSED

Commits 495d4528cb, 81c2943356, 7fedcaa598 are in `git log`; the six modified files exist; `C:/temp/v80-p92/92-astequal.py`
and the `$SP` output files exist.
