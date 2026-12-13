---
phase: 85-suite-precheck-code-fixes
plan: 06
subsystem: recurrence-test
tags: [CDFIX-04, R-INST, WR-01, IN-01, CR84G-IN-01, CR84G2-WR-01, CR84G2-WR-02]
requires: [85-05]
provides:
  - "tests/test_planning_record_frontmatter.py: _parse (impossible date -> None), overflow-safe is_midnight (aware arithmetic against _EPOCH, own-offset leg kept), View.inst_files as (key, values) pairs, rule_inst_a midnight= seam with no PLACEHOLDER_SUFFIXES test"
  - "four new R-INST (a) plants, two quiet controls, an in-test UTC-only mutant leg, and test_placeholder_suffixes_are_subsumed_by_is_midnight; T collects 11"
affects: [86]
tech-stack:
  added: []
  patterns:
    - "mutant injected through the rule_inst_a keyword midnight=utc_only (bound with functools), never monkeypatch"
    - "plant loop wraps judge in try/except (ValueError, OverflowError) so a raise becomes the loop's assertion"
key-files:
  created:
    - .planning/phases/85-suite-precheck-code-fixes/85-06-SUMMARY.md
  modified:
    - tests/test_planning_record_frontmatter.py
key-decisions:
  - "CR84G2-WR-02: the own-offset leg of is_midnight is kept and pinned by plant inst-midnight-own-offset (agent pick stated in the plan; the review offered keep, or drop under a ruling; keep needs no ruling)"
  - "PLACEHOLDER_SUFFIXES is kept as a constant; only rule_inst_a's use of it is dropped (the subsumption test reads it)"
requirements-completed: []
requirements-contributed: [CDFIX-04]
duration: 20min
completed: 2026-12-12
---

# Phase 85 Plan 06: R-INST (a) fixes for WR-01, IN-01, CR84G-IN-01, CR84G2-WR-01, CR84G2-WR-02 Summary

The R-INST (a) path of `tests/test_planning_record_frontmatter.py` (T) now judges every `verified:`/`reviewed:` key
in a secondary file, reports an impossible date or an out-of-range UTC reading as an `(a)` problem instead of
raising, no longer carries a dead placeholder-suffix test, and has its own-offset midnight leg pinned by a plant that a
UTC-only mutant cannot pass (D85-01). Every plant was RED by AssertionError before the fix; no existing assert line was
removed; the PINNED legs and the HEAD judgement are byte-identical before and after (T-84-58, T-84-59).

## Finding rows (raw material for Phase 86's table, D85-04)

| Finding | Fix | Fixing commit | RED commit | Named plant / test |
|---|---|---|---|---|
| WR-01 (84-REVIEW) | `View.inst_files` returns `(pairs, primary)`; a secondary file carries every present one of `verified`, `reviewed`; `rule_inst_a/b/c` and `judge` iterate the pairs; unjudged only when no pair has values | 2cd2adc755 | c20de77528 | `inst-secondary-both-keys` in `test_r_inst_is_load_bearing[a]` |
| IN-01 (84-REVIEW) | `_parse` returns None when `datetime.fromisoformat` raises ValueError; `parse_instant` and `is_midnight` go through it | 2cd2adc755 | c20de77528 | `inst-impossible-date` |
| CR84G-IN-01 (84-REVIEW-GAPS) | `or value.endswith(PLACEHOLDER_SUFFIXES)` dropped from `rule_inst_a` (constant kept) | 2cd2adc755 | c20de77528 | `test_placeholder_suffixes_are_subsumed_by_is_midnight` |
| CR84G2-WR-01 (84-REVIEW-GAPS-2) | `is_midnight`: `own or (moment - _EPOCH) % timedelta(days=1) == timedelta(0)`, no `astimezone` | 2cd2adc755 | c20de77528 | `inst-overflow-own-midnight`; quiet controls `quiet-0001-03h`, `quiet-9999-23h` |
| CR84G2-WR-02 (84-REVIEW-GAPS-2) | own-offset leg kept (agent pick) and pinned; `rule_inst_a(view, *, midnight=is_midnight)` seam; module-level mutant `utc_only` | 2cd2adc755 (pin is in c20de77528) | c20de77528 | `inst-midnight-own-offset` plus the in-test mutant leg `functools.partial(rule_inst_a, midnight=utc_only)` |

## Pre-registered figures (checked at BASE 8eb3f89eea, all equal)

- Plan sha256 `3395dd44...82ee` matched; PORC0 266; process check 0.
- T 807 lines; `parse_instant` :203-206, `is_midnight` :209-217 (`astimezone(UTC)`), `View.inst_files` :276-298,
  `rule_inst_a` :417-433 (`endswith(PLACEHOLDER_SUFFIXES)` :429), `test_r_inst_is_load_bearing` :743-799
  (`inst_plants` :774-784, loop :785-791, control :792-796).
- Collect at BASE: `10 tests collected` (`$SP/85-06-collect-base.txt`); 11 after.
- Rehearsal at BASE (`$SP/85-06-rehearse-base.txt`): `HEAD problems 0`; PINNED inst_a/b/c problem files 5/2/6;
  `PINNED judged [('inst_a', 10), ('inst_b', 10), ('inst_c', 10), ('sum', 24), ('val', 5)]`;
  `PINNED unjudged ['.planning/phases/83-end-suite-disposition-closure/83-REVIEW-RULINGS.md']`; the 82-REVIEW and
  82-REVIEW-GAPS `reviewed:` lines each counted 1.
- Current failures (`$SP/85-06-probe.txt`), verbatim:
  ```
  parse_instant 2026-02-30T10:00:00Z RAISES ValueError: day is out of range for month
  is_midnight 0001-01-01T00:00:00+05:00 RAISES OverflowError: date value out of range
  is_midnight 0001-01-01T03:00:00+05:00 RAISES OverflowError: date value out of range
  is_midnight 9999-12-31T23:00:00-05:00 RAISES OverflowError: date value out of range
  WR-01 overlay gaps inst_a problems: []
  own-offset 2026-12-10T00:00:00+05:00: real is_midnight -> True ; utc_only -> False
  ```

## RED (Task 1, commit c20de77528; `$SP/85-06-red.txt`)

```
exit 1
2 failed, 9 passed in 14.52s
FAILED tests/test_planning_record_frontmatter.py::test_r_inst_is_load_bearing[a]
FAILED tests/test_planning_record_frontmatter.py::test_placeholder_suffixes_are_subsumed_by_is_midnight
raw-exception grep: 0
E   AssertionError: plants not caught: ['inst-secondary-both-keys', 'inst-impossible-date: ValueError', 'inst-overflow-own-midnight: OverflowError']
E   AssertionError: rule_inst_a still tests PLACEHOLDER_SUFFIXES beside is_midnight
```

## Mutant (in memory, `$SP/85-06-mutant.py`)

At the RED commit (`$SP/85-06-mutant.txt`):
```
MUTANT AssertionError: plants not caught: ['inst-secondary-both-keys', 'inst-impossible-date: ValueError', 'inst-overflow-own-midnight', 'inst-midnight-own-offset']
MUTANT-OWN-OFFSET rules=mutant reported=False
MUTANT-OWN-OFFSET rules=RULES reported=True
```
After the fix (`$SP/85-06-mutant-after.txt`): the UTC-only mutant is still killed, now only by the own-offset plants:
```
MUTANT AssertionError: plants not caught: ['inst-overflow-own-midnight', 'inst-midnight-own-offset']
MUTANT-OWN-OFFSET rules=mutant reported=False
MUTANT-OWN-OFFSET rules=RULES reported=True
```

## Rehearsal (T-84-59) and GREEN (Task 2, commit 2cd2adc755)

- `$SP/85-06-rehearse-before.txt` (at c20de77528, equal to the BASE capture) vs `-after.txt`: `REHEARSE_SAME`;
  `HEAD problems 0`.
- `$SP/85-06-green.txt`: exit `0`, `11 passed in 14.77s`.
- Post-fix probe (`$SP/85-06-probe-after.txt`): `parse_instant 2026-02-30T10:00:00Z -> None`;
  `is_midnight 0001-01-01T00:00:00+05:00 -> True`, `0001-01-01T03:00:00+05:00 -> False`,
  `9999-12-31T23:00:00-05:00 -> False`; the WR-01 overlay now gives
  `inst_a .../82-REVIEW-GAPS.md: (a) reviewed: 2026-12-10T00:00:00Z is not an instant`.
- ruff on T: `All checks passed!`; removed-assert count `0`; `astimezone` count `0`;
  `endswith(PLACEHOLDER_SUFFIXES)` count `0`; forbidden-token grep `0`; no line over 100 columns; no non-ASCII.
- Light set (`$SP/85-06-light.txt`): exit `0`, `32 passed in 56.64s`.
- Interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Deviations from Plan

1. **Pytest FAILED-line suffix (known host behaviour, not a STOP).** The acceptance text expects
   `FAILED ... - AssertionError`; on this host the short-summary lines carry no suffix. The evidence is the
   `E   AssertionError` lines above plus the raw-exception grep printing `0`.
2. **Rehearsal script prints more than the plan names.** Besides `HEAD problems <n>` and `PINNED <rule> <files>`,
   `85-06-rehearse.py` prints the judged counts, the unjudged list and every PINNED problem message, so the
   before/after `diff` is stricter than planned. It was identical.

3. **SUMMARY re-committed once.** The first summary commit (2af7c871f4) had `functools.partial` in a frontmatter
   pattern line, which tripped the plan's `partial|not complete` frontmatter grep (it printed `1`). The line was
   reworded and the SUMMARY committed again, alone.

No STOP fired. No existing assert line was removed, merged or rewritten; the `found, _, _ = judge(...)` line in the
clause-(a) plant loop was moved inside a `try` as the plan directs.

## Known Stubs

None.

## Self-Check: PASSED

- FOUND: tests/test_planning_record_frontmatter.py (contains `def test_placeholder_suffixes_are_subsumed_by_is_midnight`)
- FOUND: c20de77528 (RED), 2cd2adc755 (fix); each name-status exactly `M tests/test_planning_record_frontmatter.py`
- Porcelain after each commit: 266 (= PORC0)
