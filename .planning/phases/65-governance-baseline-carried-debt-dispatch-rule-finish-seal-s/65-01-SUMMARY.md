---
phase: 65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s
plan: 01
subsystem: governance (v6.6 dispatch rule and check)
tags: [DGOV-01, dispatch-rule, dispatch-check, base-relative, append-only]
requires: []
provides:
  - .planning/v6.6-DISPATCH-RULE.md (v6.6 rule, Phase 65 seam, never-edited set, rename amendment)
  - .planning/v6.6-DISPATCH-CHECK.py.txt (base-relative check with --self-test)
affects: [65-02, 65-03, 65-04, 65-05, every later v6.6 plan dispatch]
tech-stack:
  added: []
  patterns: [one pinned git ls-tree at V66BASE, rule-prefix sha256 pin, in-memory per-sub-rule disarm]
key-files:
  created:
    - .planning/v6.6-DISPATCH-RULE.md
    - .planning/v6.6-DISPATCH-CHECK.py.txt (created as .py in C66-1, renamed by developer ruling)
  modified: []
decisions:
  - "Developer ruling 2026-11-26: Rename to .py.txt (Recommended) -- supersedes the OQ2 agent pick only"
metrics:
  completed: 2026-11-26
  tasks: 3
  commits: 3 (plan said 2; the third is the ruled rename)
---

# Phase 65 Plan 01: v6.6 dispatch rule and base-relative dispatch check Summary

The v6.6 dispatch rule (`.planning/v6.6-DISPATCH-RULE.md`) records D65-05..07 and R65-01..03 verbatim,
the base, the never-edited set and the Phase 65 seam. The stdlib-only check
`.planning/v6.6-DISPATCH-CHECK.py.txt` judges "existing" against one `git ls-tree` at
`fdd84a4be90902d9365e6bfad4857f6ca974ddb8` (never HEAD), pins the rule's Phase 65 prefix and reads
`PLANS 5` / `PROBLEMS 0` over the five Phase 65 plans. Every executor dispatch in v6.6 cites
`.planning/v6.6-DISPATCH-RULE.md`.

## Commits

| # | Hash | Subject | name-status |
|---|------|---------|-------------|
| C66-1 | `e9b763ae88e1e3ef2ac46b5b98531e22a15fa4d5` | docs(65-01): v6.6 dispatch rule and base-relative dispatch check (DGOV-01, D65-05..07, R65-01..03) | `A .planning/v6.6-DISPATCH-CHECK.py`, `A .planning/v6.6-DISPATCH-RULE.md` |
| rename | `e3a31e37374fc4bfe3d5b7c4eeb45b5f2a792e07` | docs(65-01): rename dispatch check to .py.txt and append the ruling to the rule (developer ruling, lint gate) | `R100 .planning/v6.6-DISPATCH-CHECK.py -> .planning/v6.6-DISPATCH-CHECK.py.txt`, `M .planning/v6.6-DISPATCH-RULE.md` |
| summary | (this commit) | docs(65-01): summary | `A` this file |

The plan said "exactly 2 commits". There are 3, because of the developer ruling below.

## Base derivation (Task 1, measured at HEAD = P0 `deabeb3f2fa2a8170391b39dafcb44b778bd2021`)

- `git rev-list HEAD | grep -cx fdd84a4be90902d9365e6bfad4857f6ca974ddb8` printed `1`.
- `git diff --name-only fdd84a4be90902d9365e6bfad4857f6ca974ddb8 HEAD -- . ':!.planning' | wc -l` printed `0`.
- V66BASE is the commit `docs(v6.6): open milestone v6.6 EMS 2.0.3 Live Demo Readiness -- 14 requirements ...`.
  `git ls-tree -r --name-only` at the base lists 3632 paths.
- The never-edited classes at the base match the pins, 8/19/9/2/5/24/12/6/2. The six present exact paths
  are present. `.planning/milestones/v4.1-MILESTONE-AUDIT.md` is absent.

## Task 1: rule verify

`CR 0`, `SEAM_HEADINGS 1`, `SEAM65 1`. Every key string count is at least 1: the base hash (3),
the CLAUDE prefix sha (1), the heading text (1), the three R65 selections (1 each), both v4.1 paths
(1 each) and `to be appended by ruling` (3). The `':!.planning'` diff count is 0.

There are three lines over 100 columns that are neither verbatim copies nor the mandated seam line: line 7 is one
unbreakable backticked path (102 chars), then the stop sentence (quoted as one line, per the v6.5 precedent)
and the `- existing:` seam line (format fixed by the plan).

The verbatim check (enforcing check of T-65-07) printed:

```
VERBATIM_FOUND D65-05 520
VERBATIM_FOUND D65-06 633
VERBATIM_FOUND D65-07 584
VERBATIM_FOUND R65-01 1120
VERBATIM_FOUND R65-02 446
VERBATIM_FOUND R65-03 285
VERBATIM_OK
```

`$SCRATCH/65-01-verbatim.py`, sha256 `9dfab187a6e3c9a631a4680430129852f5e51db07578d6e8cd21e2d27b3f1df2`:

```python
"""65-01 Task 1 verbatim check (T-65-07): D65-05/06/07 and R65-01..03 occur byte-for-byte in RULE66."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(r"C:\temp\standars\hayes-verify")
PH65 = ROOT / ".planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s"
CONTEXT = (PH65 / "65-CONTEXT.md").read_bytes()
RULINGS = (PH65 / "65-PLAN-RULINGS.md").read_bytes()
RULE = (ROOT / ".planning/v6.6-DISPATCH-RULE.md").read_bytes()


def between(src: bytes, start: bytes, end: bytes) -> bytes:
    i = src.index(start)
    j = src.index(end, i + len(start))
    return src[i:j].rstrip(b"\n")


pieces = {
    "D65-05": between(CONTEXT, b"- **D65-05:**", b"- **D65-06:**"),
    "D65-06": between(CONTEXT, b"- **D65-06:**", b"- **D65-07:**"),
    "D65-07": between(CONTEXT, b"- **D65-07:**", b"\n### Baseline"),
    "R65-01": between(RULINGS, b"## R65-01 ", b"## R65-02 "),
    "R65-02": between(RULINGS, b"## R65-02 ", b"## R65-03 "),
    "R65-03": between(RULINGS, b"## R65-03 ", b"## Not asked"),
}
bad = 0
for key, piece in pieces.items():
    if len(piece) < 200 or piece not in RULE:
        print("VERBATIM_MISSING", key)
        bad += 1
    else:
        print("VERBATIM_FOUND", key, len(piece))
if bad:
    sys.exit(1)
print("VERBATIM_OK")
```

## Rule-prefix pin

`RULE_PREFIX_LENGTH = 11308` and
`RULE_PREFIX_SHA256 = 5bfa5c8556c4637c5cf3a7562d317caa005df2553910939b4d08e0eb326b4be8`. These are the
whole rule as written by Task 1 and committed in C66-1. After the ruled append the rule is 11996 bytes
(sha256 `cf37c177b9aa8f2028135c24ea8f64ae9fa301aec6c273bfc6b4fa5e6619f0e3`), and the case
`rule real passes` still passes, so the prefix is unchanged.

## Task 2: check

- The check file's sha256 is `8f9e504afacd2e230b358ecadd67d2ec050945e255bdc2b2604f6d138dc478b6`. The rename
  is R100, so the bytes are identical before and after it.
- 443 lines. `LONG 0 CR 0`.
- Sub-rules: D.census, D.heading, D.lines, D.form, D.dir, D.scripts, D.union, D.cite, D.never,
  D.seam, D.new, R.prefix, R.seam.
- The only self-references to its filename are the docstring usage line (line 6) and the usage print (line
  437). They are text only. `ROOT` comes from `Path(__file__).resolve().parent.parent`, so the rename broke
  no logic, and no logic was changed.
- Ruff on the explicit `.py.txt` path printed `All checks passed!` (`RUFF_EXIT=0`).
  `ruff check --show-files` lists the file, so ruff does lint it by explicit path.

Self-test tail, re-run at the new path (`SELFTEST_EXIT=0`, 0 FAIL lines, `CASE base-relativity ok` once):

```
CASE strict R.prefix ok
CASE strict R.seam ok
COVERAGE OK
SELF-TEST 56/56
```

## Task 3: default run (`$SCRATCH/65-01-check2.txt`, at the new path, exit 0)

```
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-01-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-02-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-03-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-04-PLAN.md OK
PLAN .planning/phases/65-governance-baseline-carried-debt-dispatch-rule-finish-seal-s/65-05-PLAN.md OK
PLANS 5
PROBLEMS 0
```

The first run before C66-1, at the `.py` path (`$SCRATCH/65-01-check.txt`), had identical output and exit 0.

## Lint-regression gate (OQ2) and the developer ruling

**First run, after C66-1:** `PYTEST_EXIT=1`, `1 failed, 7 passed in 9.93s`. The red node, verbatim:

```
FAILED tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree
E       AssertionError: the ungated remainder is no longer entirely under scripts/, so 12-LINT-MEASUREMENT.md's fourth accepted residual is stale and must be re-measured: ['.planning/v6.6-DISPATCH-CHECK.py']
E       assert not ['.planning/v6.6-DISPATCH-CHECK.py']
tests\test_lint_line_length_regression.py:796: AssertionError
```

The executor stopped and returned to the orchestrator. It did not rename the file or edit the test.

**Developer ruling, verbatim.** It was received through the orchestrator's own AskUserQuestion on
2026-11-26 and covers only this stop:

- Question as asked: "Plan 65-01 stopped after commit C66-1 (e9b763ae88). tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree is red because a tracked .py now sits outside scripts/: ['.planning/v6.6-DISPATCH-CHECK.py']. The check's own content is clean (ruff clean, LONG 0, self-test 56/56, PLANS 5 / PROBLEMS 0). OQ2 was an agent pick that says the .py name stands and that a red lint test goes to you, never to a rename. What should happen?"
- Options offered, in order: "Rename to .py.txt (Recommended)", "Amend test + 12-LINT record", "Leave red, record it", "Stop the phase".
- Option selected (verbatim): "Rename to .py.txt (Recommended)"
- Option description shown with it: "Follows the 64.1 precedent (64.1-DISPATCH-CHECK.py.txt). A new commit renames it to .planning/v6.6-DISPATCH-CHECK.py.txt and appends a dated note to RULE66 naming the new path. RULE66 is append-only, so its earlier text keeps saying '.py'. Plans 65-02..05 are not edited; their dispatch prompts substitute the new name. Then the lint test is re-run and the SUMMARY is written."

**Applied in commit `e3a31e3737`:**
- `git mv -- .planning/v6.6-DISPATCH-CHECK.py .planning/v6.6-DISPATCH-CHECK.py.txt`.
- An appended section `## Amendment -- check file renamed (developer ruling, 2026-11-26)` in RULE66, with no
  existing byte touched and no new seam heading.
- The append was made by `$SCRATCH/65-01-append.py` (sha256
  `dca31715e90e5c82d4ce2fbcbf2226354b3579f359d4cc189445761d5bc9ec4f`). It refuses to write unless the old file
  matches the 11308-byte pin, refuses CR bytes, seam headings and lines over 100 columns, and re-checks the
  prefix afterwards. It printed `APPEND_OK 11996`.

```python
"""65-01 append of the rename ruling to RULE66 (bytes I/O, LF only, prefix untouched)."""
from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path

RULE = Path(r"C:\temp\standars\hayes-verify\.planning\v6.6-DISPATCH-RULE.md")
PIN_LEN = 11308
PIN_SHA = "5bfa5c8556c4637c5cf3a7562d317caa005df2553910939b4d08e0eb326b4be8"
TEXT = """
## Amendment -- check file renamed (developer ruling, 2026-11-26)

C66-1 (`e9b763ae88`) turned
`tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree`
red because a tracked `.py` sat outside `scripts/`. Asked through the orchestrator's
AskUserQuestion, the developer selected "Rename to .py.txt (Recommended)". The check is now
`.planning/v6.6-DISPATCH-CHECK.py.txt`, run as
`./.venv/Scripts/python.exe -B .planning/v6.6-DISPATCH-CHECK.py.txt`. Every earlier mention of
`.planning/v6.6-DISPATCH-CHECK.py` in this file and in the Phase 65 plans reads as that path.
The OQ2 agent pick ("the `.py` name stands") is superseded by this ruling only.
"""

old = RULE.read_bytes()
if len(old) != PIN_LEN or hashlib.sha256(old).hexdigest() != PIN_SHA:
    print("PREFIX_MISMATCH_BEFORE")
    sys.exit(1)
add = TEXT.encode("utf-8")
if b"\r" in add or b"\n## Seam -- " in add:
    print("BAD_APPEND")
    sys.exit(1)
if any(len(line) > 100 for line in TEXT.split("\n")):
    print("LONG_LINE")
    sys.exit(1)
new = old + add
tmp = RULE.with_suffix(".md.tmp")
tmp.write_bytes(new)
os.replace(tmp, RULE)
back = RULE.read_bytes()
ok = back[:PIN_LEN] == old and hashlib.sha256(back[:PIN_LEN]).hexdigest() == PIN_SHA
print("APPEND_OK" if ok else "APPEND_FAILED", len(back))
sys.exit(0 if ok else 1)
```

**Re-run after the rename** (`65-01-lint2-*`): `PYTEST_EXIT=0` and the summary line `8 passed in 2.63s`.

## SC1 narrowing (a question for the developer at phase close)

ROADMAP 65 SC1 says the rule covers "all 14 requirements". D65-07 and the OQ4 agent pick narrow that
to the Phase 65 seam plus the never-edited set. The seams of DRED-01, DPIN-01/02, DOUT-01, DFETCH-01,
DE2E-01, DSYN-01, DPKG-01, DGATE-01 and DREG-01's end half (Phases 66-69) are stubs, "to be appended by
ruling". ROADMAP.md is not edited. Whether that wording stands is a question for the developer at phase
close.

## Agent picks (not rulings)

OQ2 was superseded by the ruling above, for the filename only. OQ4, OQ6 and OQ7 are agent picks, and so are
the seam machine format, the rule-prefix pin and reading the rule file from the working tree. All are listed
in RULE66 § Agent reading, not a ruling.

## Deviations from Plan

- [Ruled] The check was renamed to `.py.txt` and a third commit was added, per the developer ruling above.
- [Rule 3 - lint] Ruff flagged three issues in the first draft. Two were fixed in the code (a split long
  assignment, `min` instead of `sorted()[0]`). The blind `except Exception` that the self-test needs (the
  plan says an exception is a FAIL) carries `# noqa: BLE001`; `src/` has 55 such uses.
- [Design] D.never is checked first for each path and skips the other per-path legs for it. This makes
  "exactly one D.never problem" hold for root files (`CLAUDE.md`, `.gitignore`), which have no section line.

## Worktree (T-65-08)

The before snapshots were taken at PLAN_BASE = P0. Porcelain count: 268 before, 268 after the rename
commit. The after-snapshot `cmp` results are reported by the orchestrator hand-off, taken after this
commit. Nothing outside `.planning/` changed since P0 (count 0). STATE.md, ROADMAP.md and
REQUIREMENTS.md were not touched, and no gsd-sdk tracking helper was called.

## Threat Flags

None. The check runs only `git ls-tree` at the pinned base, makes no network call and writes no file.

## Self-Check: PASSED

The rule and the check exist at their paths. Commits `e9b763ae88` and `e3a31e3737` are in `git log`.
