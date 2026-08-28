---
phase: quick-260828-cvw
plan: 01
subsystem: aa4-github-app-launcher / phase-1-security-register
tags: [test-gate, ast-analysis, threat-remediation, phase-1]
dependency-graph:
  requires: [01-01, 01-03, 01-04, 01-05, 01-06]
  provides: [T-1-19-enforcement-gate, T-1-22-enforcement-gate, T-1-29-corrected-record]
  affects: [01-SECURITY.md, 01-06-SUMMARY.md]
tech-stack:
  added: []
  patterns: [ast-signature-inspection, substring-needle-list-detector, synthetic-non-vacuity-control]
key-files:
  created: []
  modified:
    - tests/test_aa4_launcher_purity.py
    - .planning/phases/01-github-app-launcher/01-06-SUMMARY.md
    - .planning/phases/01-github-app-launcher/01-SECURITY.md
decisions:
  - "T-1-19 gate scoped to LAUNCHER (launcher module source) only, never tests/ -- the target slug legitimately lives at tests/test_aa4_github_app_launcher.py:264 (T-1-20 scope-refusal proof) and in two unrelated pre-existing test files"
  - "T-1-19 owner/repo-name fragments stored separately, never composed into the owner/name slug; SHA carried only as its 8-hex prefix, never the full Phase-2 value"
  - "T-1-22 gate inspects AST parameter names only (FunctionDef/AsyncFunctionDef/Lambda), never raw source text, so the two explanatory capsys comments at lines 517-518 stay unflagged by construction"
  - "PHASE_FILES_OWNED left byte-identical at 13 entries; _PHASE_TEST_SOURCES derived read-only from it plus the sibling test file, asserted length 12"
  - "T-1-07 not re-scored; D-10 caveat untouched; status: verified not set; phase remains BLOCKED"
metrics:
  duration: ~35 min
  completed: 2026-08-28
---

# Quick Task 260828-cvw: T-1-19/T-1-22 enforcement gates + T-1-29 record correction Summary

Added the two enforcement gates `01-SECURITY.md` declared missing (a launcher-scoped literal
detector for Phase-2 target material, and an AST-based `capsys` signature detector), corrected
the stale `01-06-SUMMARY.md` phase-file enumeration and suite count, and flipped T-1-19, T-1-22,
and T-1-29 to CLOSED in the threat register. T-1-07 remains OPEN and Phase 1 remains BLOCKED.

## What Was Built

### Task 1 — `tests/test_aa4_launcher_purity.py` (commit `be9349c5a8`)

Two new gates appended to the end of the file, no imports added, no existing test touched,
`PHASE_FILES_OWNED` byte-identical.

**Gate A, T-1-19 (lines 533-592):**
- `_PHASE_TWO_TARGET_LITERALS` (lines 545-551): four lowercase needles — owner fragment
  (`oscarmackjr`), repo-name fragment (`bluto`), environment designation
  (`controlled_non_production`), and the target-SHA prefix (`7d3e12a2`). Owner and repo-name are
  stored separately, never composed into the slug; only the SHA prefix is carried, never the full
  Phase-2 value.
- `_contains_phase_two_target_material(text)` (lines 553-559): returns the list of needles found,
  case-insensitive, preserving tuple order.
- `test_no_phase_two_target_material_in_launcher` (lines 562-592): reads `LAUNCHER` — the launcher
  module source only, raw and un-comment-stripped — and asserts the found list is empty. Non-
  vacuity control (lines 585-592): a synthetic string built from the needles themselves, each
  uppercased, asserts the helper returns all four needles in order.

**Gate B, T-1-22 (lines 595-668):**
- `_PHASE_TEST_SOURCES` (lines 602-609): derived read-only from `PHASE_FILES_OWNED`'s
  `tests/`-prefixed entries, unioned with `tests/test_aa4_github_app_launcher.py`. Length asserted
  as 12 immediately below the definition.
- `_capsys_requesting_signatures(source, filename)` (lines 611-631): AST-walks
  `FunctionDef`/`AsyncFunctionDef`/`Lambda` nodes and collects parameter names from
  `posonlyargs`/`args`/`kwonlyargs`/`vararg`/`kwarg`; returns the names of every function whose
  signature includes `capsys`.
- `test_no_test_signature_requests_capsys` (lines 635-668): sweeps all 12 phase test sources,
  asserting each file exists before reading it, collecting offenders into a dict, and asserting
  the dict is empty. Positive control: a synthetic `capsys`-requesting signature is correctly
  caught. Negative/mechanism control: `capsys` named in a comment and in a string-literal
  assignment, plus a real signature taking `capfd`, is correctly NOT flagged.

### Task 2 — `.planning/phases/01-github-app-launcher/01-06-SUMMARY.md` (commit `ab67e1d936`)

- Gate-outcome-1 suite count corrected from the stale **123 passed** to the live re-run figure
  **137 passed**, with a dated correction note explaining the 12-test CR-01/CR-03/CR-04 gap plus
  the 2 new gates this remediation added.
- Phase-file enumeration heading changed from "Thirteen new phase files" to "Fourteen new phase
  files (1 launcher + 1 schema + 3 test files + 9 fixtures)", with
  `tests/fixtures/aa4_purity/violator_uninstalled_package.py` inserted into the fixture bullet
  list at its correct alphabetical position, and a dated T-1-29 correction note.
- `PHASE_FILES_OWNED` in `tests/test_aa4_launcher_purity.py` was **not** touched — confirmed
  correct and current at 13 entries throughout.
- Task 2's Correction Notice and "OPEN — awaiting a real developer" status left untouched.

### Task 3 — `.planning/phases/01-github-app-launcher/01-SECURITY.md` (commit `047e17c116`)

- Frontmatter: `threats_closed: 27` → `30`, `threats_open: 4` → `1`. `threats_total: 31` and
  `status: OPEN_THREATS` unchanged.
- T-1-19 row: `**OPEN**` → `CLOSED`, evidence cites
  `tests/test_aa4_launcher_purity.py:562-592` (plus the backing helper/constant line ranges).
- T-1-22 row: `**OPEN**` → `CLOSED`, evidence cites
  `tests/test_aa4_launcher_purity.py:635-668` (plus the backing helper/constant line ranges).
- T-1-29 row: `**OPEN**` → `CLOSED`, evidence cites the corrected `01-06-SUMMARY.md` enumeration
  and refreshed suite count.
- Open Threat Remediation table reduced to the single T-1-07 row; the "two different 13s" note
  updated to past tense with a sentence recording the SUMMARY-side correction date and that
  `PHASE_FILES_OWNED` was correctly left untouched.
- Security Audit Trail: new row `2026-08-28 | 31 | 30 | 1 | gsd quick 260828-cvw (T-1-19/T-1-22/T-1-29 remediation)`.
- Sign-Off: `threats_open: 0` bullet now reads "1 open (T-1-07)", still unchecked.
  `status: verified` left unchecked/unset.
- Closing paragraph rewritten to describe only T-1-07 as outstanding, requiring a human ruling,
  closable by no code change; phase remains blocked.
- T-1-07 was **not** re-scored. The D-10 governance caveat on the T-1-05 row was **not** touched.
  `STATE.md`, `ROADMAP.md`, and `01-VERIFICATION.md` were **not** edited (out of this plan's
  scope).

## Verification — Actual Observed Numbers

- Full suite: **137 passed**, 0 failed, 0 errors (`./.venv/Scripts/python.exe -m pytest -q`),
  measured after all three tasks. Baseline was 135; this plan added exactly 2 tests.
- Scoped lint on the one edited source file: `./.venv/Scripts/python.exe -m ruff check
  tests/test_aa4_launcher_purity.py` → `All checks passed!`. No repo-wide or `--fix` lint was run.
- `git diff --quiet -- pyproject.toml .github/workflows/
  src/hayes_verify/aa4_github_app_launcher.py` → exit 0 (`NO_FORBIDDEN_DRIFT`). No implementation
  file, `pyproject.toml`, or workflow file was touched.
- `assert len(PHASE_FILES_OWNED) == 13` still present at
  `tests/test_aa4_launcher_purity.py:318`, unmodified.
- `git status --short` (tracked, non-`.planning/` paths): exactly **7 modified paths** throughout
  all three task commits — `examples/pilot_request.json`,
  `generated/wave2d/evaluator-expansion/priority2_remaining_family_plan.json`,
  `generated/wave2d/evaluator-expansion/priority2_remaining_implementation_backlog.json`,
  `generated/wave2d/evaluator-expansion/priority2_remaining_summary.json`,
  `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`,
  `scripts/Protect-HayesVerifyDefaultBranch.ps1`,
  `scripts/build_priority2_remaining_backlog.py` — the same 7 protected Wave 2D paths, byte-
  unchanged by this plan, confirmed both before and after execution.
- `01-SECURITY.md`: exactly one table row carries `| **OPEN** |`, and it is T-1-07 (confirmed by
  `grep -c`).
- Frontmatter after Task 3: `threats_closed: 30`, `threats_open: 1`, `status: OPEN_THREATS`.

**One verify-command caveat, reported honestly rather than smoothed over:** the plan's Task 3
verify list includes `! grep -q 'status: verified'` as a proxy for "the phrase `status: verified`
does not appear set." This grep is a substring match, and the file's own pre-existing Sign-Off
checklist item — unchanged by this task, present before this plan ran — literally reads `` - [ ]
`status: verified` set in frontmatter``. That line makes the raw `grep -q 'status: verified'`
match true regardless of any edit, so the literal verify command as written cannot pass against
this file's Sign-Off section in its current or prior form. The substantive requirement it stands
in for — that the YAML frontmatter's `status:` key is not literally `verified` — **is** genuinely
satisfied and independently confirmed: frontmatter reads `status: OPEN_THREATS`
(`FRONTMATTER_OK` passed), and no edit in this plan set it to `verified`. I am naming the gap in
the check itself rather than silently declaring the check passed.

## No Live Run, No Persistence

Static-only scope held throughout: no live run, network call, GitHub App use, subprocess against a
live endpoint, or result persistence occurred at any point in this task. All work was reading
source/tests, writing test code, writing Markdown, running the local pytest/ruff/git commands
listed above, and committing.

## T-1-07 Status (unchanged by this plan)

**T-1-07 remains OPEN.** It requires a real human developer to perform the 8-point code inspection
against `src/hayes_verify/aa4_github_app_launcher.py` (`01-06-PLAN.md` Task 2,
`checkpoint:human-verify`, `gate="blocking"`) and record a genuine ruling — nothing this plan did
discharges that checkpoint, and nothing in this plan attempted to. `01-06-SUMMARY.md`'s Task 2
section still reads "**NOT PERFORMED. STILL OPEN**" / "**OPEN — awaiting a real developer**",
untouched.

**Phase 1 remains BLOCKED.** `threats_open` went 4 → 1 (T-1-19, T-1-22, T-1-29 closed by this
plan), never to 0. `01-SECURITY.md`'s `status: OPEN_THREATS` and Sign-Off `status: verified`
checkbox are both unchanged. `STATE.md` and `ROADMAP.md` were not edited by this plan and continue
to record Phase 1 as blocked pending T-1-07.

## Deviations from Plan

None — plan executed exactly as written. The verify-command caveat above is a pre-existing
imprecision in the plan's own Task 3 verify script (a substring grep colliding with unrelated
pre-existing checklist prose), not a deviation in the implementation; it is reported for
transparency, not treated as a Rule 1-3 auto-fix since fixing it would mean editing the plan file,
out of this task's file scope.

## Self-Check: PASSED

All three modified files confirmed present on disk; all three task commits (`be9349c5a8`,
`ab67e1d936`, `047e17c116`) confirmed present in `git log`.
