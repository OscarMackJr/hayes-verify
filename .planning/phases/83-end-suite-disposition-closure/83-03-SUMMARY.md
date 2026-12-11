---
phase: 83-end-suite-disposition-closure
plan: 03
requirements: [CLEND-01, CLEND-02]  # contributes; not complete
commits: [239587ca87, b2f29904f7]
---

# Phase 83 Plan 03: R83-01/02/03 read-model fixes Summary

Deep-nesting refusal (`_loads` catches RecursionError), plain `json.loads` for the packaged schema, and an
in-memory-mutant-proven shape-rule test, each with its named test RED first (D83-03).

- PLAN_BASE 3764639e2f27f2ac1618c7e5cb1f5b11d3c0db35 (P0_OK), N0 266, SRC_DIFF=0, plan sha256 matched.
- C83-F1 239587ca87: `src/hayes_verify/demo5_read_model.py`, `tests/test_demo5_read_model.py` (R83-01, R83-02).
- C83-F2 b2f29904f7: `tests/test_demo5_read_model.py` (R83-03, test-only).
- Porcelain 266 after each commit and at the end (before this SUMMARY).

## RED (files in C:/temp/v71-p83)

- P83-01 `83-03-red-P83-01.txt` EXIT=1: `AssertionError: RecursionError('maximum recursion depth exceeded while
  decoding a JSON array from a unicode string')`; `assert <class 'RecursionError'> is <class ...ReadModelRefused'>`; `1 failed`.
- P83-02 `83-03-red-P83-02.txt` EXIT=1: `AssertionError: ReadModelRefused('READ_RECORDS_UNREADABLE: a run record is
  not JSON')`; `assert not True`; `1 failed`.
- P83-03 `83-03-red-P83-03.txt` EXIT=1 (first-written form, repeat-only mutant in memory around the main loop):
  `AssertionError: (['CRITERION_MATCHED', 7], [('qualifier', [...7]), ('resolve', [...7])], ...)`;
  `assert not True where True = _lookup_saw_the_codes(...)`; `1 failed`.
- Forbidden-error count (ImportError|ModuleNotFoundError|NameError|AttributeError|SyntaxError|ERROR collecting): 0 in each.

## GREEN

- Each named node `1 passed`; whole file `53 passed` after C83-F1, `54 passed` after C83-F2; ruff clean on the two edited files.
- LV-A (`83-03-lv.txt`, EXIT=0): `864 passed in 545.61s (0:09:05)`.
- LV-B pin, run last (`83-03-pin.txt`, EXIT=0): `PASSED ...test_the_real_render_matches_the_pinned_sha256`, `1 passed in 0.52s`.
- GOV_DIFF=0 (CLAUDE.md, .gitignore, tests/test_demo5_purity.py unchanged); pyproject/src/schemas/contracts/.gitignore diff quiet.

## Agent picks (not a ruling)

- Plain `json.loads` for the schema, among R83-02's two named alternatives.
- The two no-net plants (`["CRITERION_MATCHED", 7]`, `["CRITERION_MATCHED", "criterion_matched"]`) for R83-03; they
  are held in a new tuple `NO_NET_CONDITION_CODE_PLANTS`, `CONDITION_CODE_PLANTS` untouched.

## Deviations

None to the plan. Note: the test block for Task 2 was appended to the test file with a shell append, not a script; no
denial occurred. The mutant is only in memory (`pytest.MonkeyPatch.context() as mutant`).

## Uncarried notes (out of ruled scope)

`_parse_consumption`'s same older RecursionError gap; CR81-WR-04/05 and CR81-IN-01..07 (ruled Accept).
