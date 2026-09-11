---
phase: 15-authority-resolution-discovery
plan: 31
subsystem: demo0-phase-governance
tags: [gap-closure, round-3, GC2-WR-04, interpreter-binding, T-1-28, soft-wrap-guard]
status: complete
dependency-graph:
  requires: ["15-30"]
  provides:
    - "the bare-runner rule flags the runner word in any letter case, the legacy dotted alias, the uv tool-runner and the poetry/pdm/hatch/pipx run wrappers"
    - "the bare-runner rule flags a runner opening a Markdown list item, a subshell parenthesis, a command substitution, a double-bar chain, or a call-operator ampersand"
    - "the bare-runner rule flags a runner whose argument is a directory with a trailing separator, or a node-id token carrying a double colon"
    - "a relative venv interpreter is treated as unbound after a directory change on the same line, in any letter case, including a parenthesised cd, pushd, chdir, Set-Location, Push-Location and the short sl alias"
    - "the soft-wrap guard exempts a line-start runner only when the previous line ends in a bound interpreter's own module flag"
  affects:
    - "tests/test_demo0_phase_governance.py"
tech-stack:
  added: []
  patterns:
    - "wrapper-command alternation built from fragment constants (_DOTTED_RUNNER_ALIAS, _UV_TOOL_RUNNER_WORD), re.IGNORECASE, same self-scanning discipline as the runner/interpreter words"
    - "_previous_line_ends_in_a_bound_module_flag: a dedicated predicate replacing an inline boolean, checking three conditions (trailing -m, an interpreter token immediately before it modulo option flags, and that token's own binding) instead of one"
key-files:
  created: []
  modified:
    - "tests/test_demo0_phase_governance.py"
    - ".planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md"
decisions:
  - "No D15 decision touched. The developer's six-line pin ruling (STATE.md Decisions, 2026-09-10,
    second entry) is honoured exactly and not widened -- the Task 2 Step C re-measurement over the
    plans/summaries/test-files surface found exactly the six pinned lines, nothing beyond them."
  - "Two of the sixteen new Task 1 legs (the double-bar chain, and the file-path-plus-double-colon
    node-id) were found, by direct measurement, to already pass on the unwidened detector -- see
    Deviations. Disclosed rather than silently kept as if they were fresh REDs."
metrics:
  duration: "~2 hours"
  completed: "2026-09-11"
actuals:
  tokens: 11015
  tasks: 2
  commits: 2
  plan_head_before: "3fc3f141350a236ae31863f889c4b3343c6728e6"
---

# Phase 15 Plan 31: GC2-WR-04 interpreter-binding gate widening (runner case/alias/wrappers, command-start forms, argument shapes, directory-change unbinding, soft-wrap guard) Summary

Widened `tests/test_demo0_phase_governance.py`'s bare-runner rule to catch letter-case variants of
the runner console script's own name, its legacy dotted-alias spelling, five tool-runner wrapper
words, five new command-start shapes (a Markdown list item, a subshell parenthesis, a command
substitution, a double-bar chain, a call-operator ampersand), and two new argument shapes (a
directory ending in its own path separator, and a node-id carrying a double colon); widened the
directory-change rule that unbinds a relative venv interpreter to six spellings in any letter case;
and tightened the soft-wrap guard so it no longer exempts a line-start runner after any unrelated
command's own trailing module flag -- only after one that itself follows a bound interpreter.

## What Was Built

**Task 1 (GC2-WR-04 runner rule).** `tests/test_demo0_phase_governance.py`:

- Two new module-level fragment constants, `_DOTTED_RUNNER_ALIAS` (the runner's legacy dotted
  spelling, built from three joined literals) and `_UV_TOOL_RUNNER_WORD` (the uv wrapper's own
  single-word tool-runner shortcut, built by appending one character to the existing `_UV_WORD`
  fragment) -- following the file's own self-scanning discipline of never spelling an offending
  word contiguous with a command argument in this file's own source.
- `_COMMAND_START` recompiled to add, ahead of and alongside its existing alternatives: a
  line-start-only Markdown list-item marker (a dash, a star, a plus, or a digit sequence followed
  by a dot, with optional leading indentation, each requiring trailing whitespace before the
  command word); a bare opening parenthesis; a dollar-sign-then-parenthesis command substitution;
  a doubled chain-separator character (checked ahead of the single one so both characters of the
  pair are consumed together); and a single call-operator character followed by whitespace.
- `_RUNNER_INVOCATION` recompiled with case-insensitive matching (the same rationale WR-12 already
  applied to the interpreter token -- the OS resolves a console-script name case-insensitively
  too), its optional wrapper prefix widened from one wrapper to an alternation of five (uv's own
  `run` subcommand, its single-word shortcut, and the poetry/pdm/hatch/pipx `run` subcommands),
  and its own runner alternation widened to accept either the dotted-alias spelling or the plain
  runner word.
- `_RUNNER_ARGUMENT_SHAPE` widened to also accept a token carrying a path separator with nothing
  required after that separator (so a bare directory argument, the most common real invocation
  shape, now counts as command-shaped) and a token carrying a double colon (a pytest node-id).
- The module docstring's "What the detector catches" paragraph gained a new paragraph, in words
  only, describing every Task 1 widening.
- `test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes` extended (not
  renamed) with sixteen new legs, each fragment-joined at test time: the runner word fully
  upper-cased; the runner word title-cased with a quiet flag and a trailing-separator directory;
  the dotted alias; the uv tool-runner word; the poetry wrapper's own `run` subcommand; the uv
  word's own `run` subcommand; a dash-, star-, and plus-prefixed list item; a one-digit and a
  two-digit (leading-indented) numbered list item; an opening parenthesis; a dollar-parenthesis
  command substitution; a double-bar chain; a single call-operator ampersand; a node-id argument
  carrying a file path and a double colon; and a bare node-id argument carrying neither a path
  separator nor a `.py` suffix, added beyond the plan's own list to isolate the double-colon
  argument-shape widening from the separator-shape one (see Deviations).
- `test_the_detector_still_ignores_prose_and_the_bound_runner` extended (not renamed) with five new
  false-positive legs: a dash list item whose runner word is followed by the plain English word
  "run" (not a command-shaped argument); a numbered list item opening with ordinary English prose;
  the runner word alone in backticks immediately followed by a closing backtick (no whitespace
  gap, so no argument can follow); an ampersand appearing in prose ahead of the runner word and a
  prose word (the word itself is not command-shaped); and a prose sentence naming a directory with
  a trailing separator, with no runner word present at all.

**Task 2 (GC2-WR-04 directory-change unbinding and soft-wrap guard).**

- `_DIRECTORY_CHANGE` recompiled case-insensitively, its leading class gaining an opening
  parenthesis, and its command word widened from the single lowercase `cd` word to an alternation
  of six: `cd`, `pushd`, `chdir`, `Set-Location`, `Push-Location`, and the short `sl` alias -- each
  still required to be its own command word (preceded by a line start, an opening parenthesis, a
  chain separator, or whitespace), never a substring of a longer word.
- A new predicate, `_previous_line_ends_in_a_bound_module_flag(previous_line) -> bool`, replaces
  the soft-wrap guard's prior one-line boolean (`bool(_MODULE_FLAG_AT_LINE_END.search(previous_line))`,
  which honoured *any* trailing module flag regardless of what preceded it). The new predicate is
  `True` only when all three hold: the previous line ends in the module flag; the text before it
  ends with an interpreter-token match followed by zero or more option flags in the existing
  option-flag form; and the text before that token satisfies the repository-relative binding rule
  and carries no directory change. `_line_has_offending_runner` now calls this predicate in place
  of the old inline check.
- The module docstring's "What the detector catches" paragraph gained a second new paragraph, in
  words only, describing the directory-change and guard-tightening widenings.
- `test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes` extended again
  with six directory-change legs, each pairing one of the six spellings above with the relative
  venv interpreter's own module flag and the runner word on the same line: a parenthesised `cd`, a
  `pushd`, a `Set-Location`, a `Push-Location`, an upper-cased `cd`, and a `chdir`.
- New test `test_the_soft_wrap_guard_honours_only_a_bound_module_flag`, with seven two-line legs
  (a)-(g): (a) prose ending in a version-control commit's own message flag, then a runner line,
  flagged on the runner's own line only; (b) a sibling worktree's venv interpreter ending in the
  module flag, then a runner line, flagged on both lines; (c) a directory change sharing a line
  with the relative venv interpreter's own module flag, then a runner line, flagged on both lines;
  (d) a bare launcher word ending in its own module flag, then a runner line, flagged on both
  lines; (e)-(g) three genuinely bound soft-wrap pairs (the plain bound interpreter, the same with
  an encoding option ahead of the module flag, and the backslash-spelled bound interpreter), each
  staying unflagged on both lines -- proving the three historical soft-wrap lines in the 15-11,
  15-12 and 15-13 PLANs stay exempt.

## Step C — the widened-surface re-measurement

Task 2 Step C re-ran `_bare_python_invocations` over every file `_scanned_files()` reaches (the
plans/summaries/test-files surface this plan does not widen -- that scope widening was Plan
15-25's), with the pin exemption *not* applied, listing every raw hit:

```
scanned files: 84
raw hits (pin exemption NOT applied): 6
pinned set size: 6
15-01-SUMMARY.md:115 pinned=True
15-02-SUMMARY.md:175 pinned=True
15-03-SUMMARY.md:165 pinned=True
15-06-SUMMARY.md:248 pinned=True
15-06-SUMMARY.md:257 pinned=True
15-11-SUMMARY.md:229 pinned=True
hits beyond pins: set()
pins not hit: set()
```

Exactly six raw hits, and all six are the pinned lines named in STATE.md's Decisions section (a
`**Verification:**` bullet backtick-quoting the bare runner console script with a flag and a
test-file path argument; a prose sentence backtick-quoting it with a selector flag; a numbered
deviation entry doing the same; and a sentence naming "the project's pinned Python interpreter" in
English immediately before backtick-quoting the bare runner). No hit beyond the six pins, and no
pin left unhit. The plan did not stop and return a new hit.

**The pin set and the review exemption set are unchanged.** `git diff -U0 9e99e761fd --
tests/test_demo0_phase_governance.py | grep -c "_PINNED_HISTORICAL_RUNNER_LINES\|_REVIEW_DOCUMENTS_QUOTING_OFFENDERS"`
prints `0` -- neither `_PINNED_HISTORICAL_RUNNER_LINES` nor `_REVIEW_DOCUMENTS_QUOTING_OFFENDERS`
is touched anywhere in this plan's diff against the fixed base `9e99e761fd`.

## Legs -> GC2-WR-04 mapping

| Leg (described in words) | Task | Requirement text this closes |
|---|---|---|
| Runner word in any letter case | 1 | "flags the runner word in any letter case" |
| Legacy dotted-alias spelling | 1 | "the legacy dotted runner alias" |
| uv tool-runner word and the poetry/pdm/hatch/pipx `run` wrappers | 1 | "the uv tool-runner and the poetry/pdm/hatch/pipx run wrappers" |
| Dash/star/plus/numbered list item | 1 | "a runner opening a Markdown list item" |
| Opening parenthesis | 1 | "a subshell parenthesis" |
| Dollar-parenthesis | 1 | "a command substitution" |
| Double-bar chain | 1 | "a double-bar chain" |
| Single-ampersand call operator | 1 | "a call-operator ampersand" |
| Trailing-separator directory argument | 1 | "a runner whose argument is a directory with a trailing separator" |
| Node-id argument (double colon) | 1 | (neighbour widening the review's own suggested fix would have missed) |
| Parenthesised cd, pushd, Set-Location, Push-Location, upper-cased cd, chdir | 2 | "a directory change on the same line, in any letter case, including a parenthesised cd and the pushd, chdir, Set-Location and Push-Location commands and their short alias" |
| Soft-wrap guard honouring only a bound module flag | 2 | "the soft-wrap guard exempts a line-start runner only when the previous line ends in a bound interpreter's module flag" |
| Every bound/prose/list-item-prose form stays unflagged; widened gate's raw hits are exactly the six pinned lines | 1 & 2 | "Every bound, prose and list-item-prose form stays unflagged. Over the committed tree, the widened gate's raw hits are exactly the six pinned historical lines" |

## Deviations from Plan

### Auto-fixed / test-design adjustments

**1. [Override rule 10 -- measurement over the plan's implied claim] Two of the sixteen new Task 1
legs already passed on the unwidened detector.**
- **Found during:** Task 1 Step A (RED), by direct `_bare_python_invocations(line)` calls before
  writing the RED capture.
- **Issue:** The plan's `<behavior>` text lists "a double-bar chain, then the runner word and a
  flag" and "the runner word followed by a node-id argument, a file path, a double colon, then a
  test name" as forms that must be newly flagged. Measured directly: `"a || " + runner + " -q"`
  already returned a non-empty result on HEAD's unwidened code, because the existing bare
  single-bar alternative in `_COMMAND_START` already matches the *second* of two adjacent `|`
  characters as its own one-character command start under `finditer` -- a structural property of
  overlapping single-character matches, true for any text containing `||` immediately followed
  (through optional whitespace) by a command-shaped runner invocation, independent of what
  precedes the bars. Likewise, `runner + " tests/x.py::test_a"` already matched the *existing*
  `_RUNNER_ARGUMENT_SHAPE`'s path-separator clause (`\S*[/\\]\S+`, satisfied from the `/` in
  `tests/x.py` onward) before any double-colon widening was added -- the double-colon widening this
  leg was meant to exercise was masked by the separator it also carries.
- **Fix:** Kept both legs in the positive test (they remain true, required assertions both before
  and after widening, and Task 1 Step B still adds the explicit `\|\|` alternative the plan and
  review direct, for clarity and parity with the review's literal fix text -- it changes no
  observed behaviour for the double-bar leg specifically). Added one additional leg, per Rule 2 (a
  widening should have a test that actually exercises it as new capability rather than a no-op
  superset of already-covered ground): a bare double-colon node-id with no path separator and no
  `.py` suffix (`runner + " governance::test_case"`), independently confirmed unflagged on the
  unwidened code, giving the double-colon argument-shape alternative its own genuine RED.
  Disclosed in full, with the measurement table, under `## Plan 15-31` Task 1 in
  `15-GAP-RED-OBSERVATIONS.md`.
- **Files modified:** `tests/test_demo0_phase_governance.py`,
  `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md`.
- **Commit:** `1bea606a45`.

No other deviations. Every task's `<action>` steps were followed as written; no D15 decision was
touched; no architectural change was needed; the pin set and the review-document exemption set
were never edited.

## Verification (post-last-code-change)

- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_phase_governance.py --basetemp=.pytest-temp`
  -> `12 passed`.
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py --basetemp=.pytest-temp`
  -> `201 passed in 82.72s`.
- `./.venv/Scripts/python.exe -m pytest -q tests/test_demo0_*.py tests/test_lint_line_length_regression.py tests/test_portfolio_enforced_claim_gate.py --basetemp=.pytest-temp`
  (the plan's own `<verification>` command) -> `223 passed in 96.39s`.
- `./.venv/Scripts/ruff.exe check tests/test_demo0_phase_governance.py` -> `All checks passed!`. No
  line in the edited file exceeds 100 characters (swept, both after Task 2 and again after this
  SUMMARY's own drafting).
- CR-byte count of every edited file: `0` (LF-only), confirmed after each edit.
- `git diff --stat 3fc3f141350a236ae31863f889c4b3343c6728e6 HEAD -- .planning/phases/15-authority-resolution-discovery/`
  lists only `15-GAP-RED-OBSERVATIONS.md` before this SUMMARY's own commit.
- `../ems/.git/index`: `94516` bytes, sha256 prefix `49f71b301fef23b9` -- unchanged from plan
  start. Wave 2D fingerprint: `e3f9c8934335cc865d929552b411ff96fc5b343e` -- unchanged from plan
  start.
- Worktree baseline: 7 modified tracked / 255 untracked at plan start; 9 modified tracked (the 7
  baseline plus this plan's two files) / 255 untracked after Task 2's commit -- no other tracked
  or untracked path touched.

## Self-Check: PASSED

- `tests/test_demo0_phase_governance.py` -- FOUND
- `.planning/phases/15-authority-resolution-discovery/15-GAP-RED-OBSERVATIONS.md` -- FOUND
- commit `1bea606a45` -- FOUND (`git log --oneline --all | grep 1bea606a45`)
- commit `3f0f52a6d8` -- FOUND (`git log --oneline --all | grep 3f0f52a6d8`)
