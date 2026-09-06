---
phase: 12-lint-enforcement
plan: 15
subsystem: testing
tags: [ruff, pytest, lint-enforcement, gap-closure, e501]

# Dependency graph
requires:
  - phase: 12-lint-enforcement
    provides: "12-11..12-14's CR-01/CR-02 fixes to _selects_e501 and _ruff_config_offenders,
      which GR-01/GR-02 are the same defect class reproduced through vectors those fixes do not
      read"
provides:
  - "_selects_e501 widened to reject both spellings of the [tool.ruff(.lint)].pycodestyle
    max-line-length threshold override (GR-02), fail-closed at both the lint-nested and
    deprecated top-level table locations"
  - "test_no_competing_ruff_configuration_file_exists — a new absence gate that fails the day a
    .ruff.toml or ruff.toml arrives anywhere under the repository root, since either resolves
    ahead of and does not merge with pyproject.toml's [tool.ruff] (GR-01)"
  - "Both fixes confirmed against real ruff 0.16.3, two-directionally, on the exact configs that
    defeated the shipped gates before this plan"
affects: [12-16, 12-17, 12-18]

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Absence gate with a vacuous-absence guard (visited > 1) copied from the existing
      test_pytest_configuration_is_unmodified_and_declares_no_addopts_change shape"
    - "Predicate + inline synthetic control pairing (Shape A, 12-PATTERNS.md § 3½) reused for a
      filename predicate instead of a config-key predicate"

key-files:
  created: []
  modified:
    - tests/test_aa4_suite_lint.py

key-decisions:
  - "GR-02's fix lives entirely inside _selects_e501, not as a new entry on either suppression-key
    tuple — keeps the predicate and its inline controls the single source of truth for \"is E501
    in force\", per the plan's explicit interface constraint"
  - "The deprecated top-level [tool.ruff.pycodestyle] spelling is rejected fail-closed alongside
    the lint-nested one, so the predicate never has to be right about which spelling a future
    ruff release honours"
  - "GR-01's gate walks the whole repository tree (not just src/tests) because a competing config
    file anywhere overrides [tool.ruff] for that subtree, matching the vacuous-absence guard shape
    the pytest-configuration gate already established"

patterns-established: []

requirements-completed: [LINT-01]

# Metrics
duration: 25min
completed: 2026-09-06
---

# Phase 12 Plan 15: GR-01/GR-02 gap-closure (competing ruff config file, E501 threshold override) Summary

**Closed GR-01 and GR-02 — a competing `.ruff.toml`/`ruff.toml` now trips a named absence gate, and
`_selects_e501` now rejects both spellings of the `pycodestyle.max-line-length` threshold override,
both confirmed against real ruff 0.16.3 in both directions on the exact configs that defeated the
shipped gates.**

## Performance

- **Duration:** 25 min
- **Started:** 2026-09-06T22:18:00Z (approx, first Read call)
- **Completed:** 2026-09-06T22:43:48Z
- **Tasks:** 3 completed (Task 3 verification-only, no code edit)
- **Files modified:** 1 (`tests/test_aa4_suite_lint.py`)

## Accomplishments

- `_selects_e501` widened to reject the `max-line-length` threshold override at both the
  `lint.pycodestyle` and deprecated top-level `pycodestyle` locations (GR-02), with a third inline
  control proving the rejection keys on the threshold override specifically, not on the mere
  presence of a `pycodestyle` table
- A new gate, `test_no_competing_ruff_configuration_file_exists`, walks the whole repository tree
  and fails on any `.ruff.toml`/`ruff.toml` found anywhere (GR-01) — the file-resolution route
  neither shipped config gate reads
- Both fixes proven against real ruff 0.16.3, two-directionally, in the session scratchpad, never
  inside the protected working tree
- `pyproject.toml` untouched; the full suite was not re-run

## Task Commits

Each task was committed atomically:

1. **Task 1: GR-02 — make `_selects_e501` account for E501's own threshold** — `d431e5f3f6` (fix)
2. **Task 2: GR-01 — a gate that notices a competing ruff configuration file** — `b660cd058a`
   (feat)
3. **Task 3: Prove both fixes against real ruff, then lint and run the consumer gates** — no
   commit (verification-only; no code changed). Evidence captured below.

**Plan metadata:** commit pending (this SUMMARY + STATE/ROADMAP/REQUIREMENTS update)

## Files Created/Modified

- `tests/test_aa4_suite_lint.py` — `_selects_e501` widened (GR-02); new
  `_COMPETING_RUFF_CONFIG_NAMES`, `_competing_ruff_config_hits`, and
  `test_no_competing_ruff_configuration_file_exists` added (GR-01)

## Decisions Made

See `key-decisions` in frontmatter. No deviations from the plan's stated interface constraints —
neither suppression-key tuple was touched, and the order-sensitive
`test_ruff_configuration_carries_no_repository_wide_suppression_key` control was left byte-for-byte
unchanged (confirmed passing throughout).

## Deviations from Plan

None — plan executed exactly as written. Task 3 required no code edit, matching its own action
text (probes, lint, and gate verification only).

## Task 1 Step A — Pre-fix fail-open, observed verbatim

Driven from the repository root, `./.venv/Scripts/python.exe -c` with `sys.path.insert(0, "tests")`,
against the pre-fix `_selects_e501`/`_ruff_config_offenders`:

```
cfg1 (lint-nested pycodestyle):
 _selects_e501(cfg1) -> True
 _ruff_config_offenders(cfg1) -> []
 cfg1.get(line-length)==100 -> True
cfg2 (top-level pycodestyle):
 _selects_e501(cfg2) -> True
 _ruff_config_offenders(cfg2) -> []
 cfg2.get(line-length)==100 -> True
```

where `cfg1 = {"line-length": 100, "lint": {"extend-select": ["E501"], "pycodestyle":
{"max-line-length": 500}}}` and `cfg2` is the same shape with `pycodestyle` at the top level. This
matches `12-REVIEW-GAPS.md`'s GR-02 measurement exactly (`True`/`[]`/`True`), confirming the fail-open
existed before any edit and giving the widened predicate a real failing leg to have fixed.

Post-fix, the same three configurations plus the two required non-vacuity legs:

```
post-fix lint-nested bypass -> False
post-fix top-level bypass -> False
post-fix selecting config -> True
post-fix pycodestyle without max-line-length -> True
```

`grep -c "max-line-length" tests/test_aa4_suite_lint.py` → `9` (>= 4 required).
`git diff --quiet -- pyproject.toml` → exit 0.

## Task 3 — Real-ruff measurement (for `12-18`'s `12-LINT-MEASUREMENT.md`)

**Both probes below are one-off human-run measurements. No test re-runs them.** The shipped,
standing enforcement is `_selects_e501` (Task 1) and
`test_no_competing_ruff_configuration_file_exists` (Task 2) — this section is evidence that those
two predicates now agree with real ruff on the configurations that previously defeated them, not a
gate in its own right.

**Observed `ruff --version`:** `ruff 0.16.3`

### Probe 1 — GR-02, two-directional

Scratchpad project (outside the repository): `ruff_cfg1.toml` carries `line-length = 100`,
`[lint] extend-select = ["E501"]`, and `[lint.pycodestyle] max-line-length = 500`; `m.py` carries
one 131-column line (`x = "` + 125×`a` + `"`).

```
$ ruff check --config ruff_cfg1.toml --no-cache m.py
All checks passed!
exit status: 0
```

With only the `[lint.pycodestyle]` table removed (`ruff_cfg2.toml`, otherwise identical):

```
$ ruff check --config ruff_cfg2.toml --no-cache m.py
E501 Line too long (131 > 100)
 --> .../m.py:1:101
Found 1 error.
exit status: 1
```

Clean first, one E501 finding second — exactly the expectation measured twice already. Parsing
`ruff_cfg1.toml` with `tomllib` and shaping it into the `[tool.ruff]` form the predicate consumes:

```
parsed shape: {'line-length': 100, 'lint': {'extend-select': ['E501'],
  'pycodestyle': {'max-line-length': 500}}}
_selects_e501(ruff_table) -> False
```

The post-Task-1 `_selects_e501` returns `False` on the parsed GR-02 probe config — the predicate
and real ruff now agree about a config where they previously disagreed.

### Probe 2 — GR-01, two-directional

Scratchpad project directory (outside the repository): `pyproject.toml` with
`[tool.ruff] line-length = 100` and `[tool.ruff.lint] extend-select = ["E501"]`; a sibling
`.ruff.toml` with `line-length = 100` and `[lint] extend-select = []`; `m.py` with one 131-column
line.

```
$ ruff check m.py          # .ruff.toml present
All checks passed!
exit status: 0
```

With `.ruff.toml` deleted:

```
$ ruff check m.py          # .ruff.toml removed
E501 Line too long (131 > 100)
 --> m.py:1:101
Found 1 error.
exit status: 1
```

`All checks passed!` first, one E501 finding second — the override, measured in this venv, in both
directions.

**No probe artefact entered the repository.** Both scratchpad probe directories were removed
immediately after capture. `git status --porcelain -- 'src/*.py' 'tests/*.py' | grep -c '^??'`
returns `24` (unchanged), and `git status --porcelain` shows no new competing config file anywhere.

### Lint and consumer gates

```
$ ./.venv/Scripts/python.exe -m ruff check --no-cache tests/test_aa4_suite_lint.py
All checks passed!
```

```
$ ./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py \
    tests/test_lint_line_length_regression.py tests/test_aa4_suite_structural_map.py \
    tests/test_aa4_suite_offline.py -q
56 passed
```

```
$ ./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py \
    tests/test_lint_line_length_regression.py -q
19 passed
```

10 tests in `test_aa4_suite_lint.py` before this plan (18 total across both files), plus Task 2's
one new test — `19 passed` confirmed exactly.

### Full-suite budget

**The full suite was not run.** D12-09's five-run budget plus one stated extension is spent — run 6
of 6 measured **1291 passed / 0 failed / 0 errors in 425.71s** at commit `ca043e7122` (plan `12-14`,
the last commit to touch a non-`.planning` path before this plan). That figure is cited as the
standing full-suite evidence; this plan verifies with targeted per-file pytest runs only.

## Self-Check: PASSED

- FOUND: `tests/test_aa4_suite_lint.py`
- FOUND: `.planning/phases/12-lint-enforcement/12-15-SUMMARY.md`
- FOUND: commit `d431e5f3f6` (Task 1)
- FOUND: commit `b660cd058a` (Task 2)
- FOUND: commit `a464eef87d` (this SUMMARY)
