---
phase: 12-lint-enforcement
verified: 2026-09-06T15:38:30Z
status: gaps_found
score: 4/7 must-haves verified
overrides_applied: 0
re_verification:
  previous_status: gaps_found
  previous_score: 3/5
  gaps_closed:
    - "CR-01 (test_aa4_suite_lint.py fail-open on a bare `select` key / `extend-ignore` / `exclude`) — `_selects_e501` now rejects these, independently confirmed by direct code read"
    - "CR-02 (undisclosed repo-wide reach) — `12-LINT-MEASUREMENT.md` now names the fourth accepted residual (345 E501 violations / 94 files / 137 ungated `scripts/*.py`) under a verbatim, dated developer ruling, and `test_the_gate_surface_and_the_ruff_config_reach_agree` pins the 345/94 counts with real (non-tautological) equality assertions"
  gaps_remaining: []
  regressions: []
gaps:
  - truth: "The permanent test proving E501 selection is live cannot be silently neutralized by a future config change (successor to CR-01)"
    status: failed
    reason: >
      CR-01's named vectors (bare `select`, `extend-ignore`, `exclude`) are genuinely fixed —
      confirmed by direct read of `_selects_e501`/`_ruff_config_offenders` in
      `tests/test_aa4_suite_lint.py`. But `12-REVIEW-GAPS.md` (code review completed the same
      session, dated 2026-09-06) found two NEW, independently-reproduced fail-opens in the exact
      same defect class, and I re-reproduced both live against ruff 0.16.3 in a throwaway project
      outside the repository: (1) a root `.ruff.toml` completely overrides `[tool.ruff]` in
      `pyproject.toml` — measured: a `.ruff.toml` carrying `[lint] extend-select = []` alongside an
      untouched `pyproject.toml` `extend-select = ["E501"]` reports `All checks passed!` on a
      135-column line, and `git grep -rn "ruff.toml" tests/ src/ pyproject.toml` returns zero hits,
      confirming no gate anywhere notices; (2) `[tool.ruff.lint.pycodestyle] max-line-length = 500`
      disables E501 up to 500 columns while `line-length = 100` and `extend-select = ["E501"]` stay
      exactly as pinned — measured: `All checks passed!` on the same 135-column line with this key
      added. Both configurations leave `_selects_e501` returning `True` and
      `_ruff_config_offenders` returning `[]`; both would leave all 18 gate tests green. This is
      the identical failure class CLAUDE.md's "a mitigation must name what enforces it" rule exists
      to prevent, reproduced inside this phase's own remediation of the same class of defect.
    artifacts:
      - path: "tests/test_aa4_suite_lint.py"
        issue: "`_selects_e501`/`_ruff_config_offenders` read only `pyproject.toml`'s `[tool.ruff]` table; nothing in the test tree asserts the absence of a competing `.ruff.toml`/`ruff.toml` (which ruff resolves ahead of `pyproject.toml` and does not merge), and `_selects_e501` does not account for `[tool.ruff.lint.pycodestyle] max-line-length` overriding E501's effective threshold independently of `line-length`"
    missing:
      - "A test asserting no `.ruff.toml`/`ruff.toml` exists anywhere in the repository that would take precedence over `[tool.ruff]` (12-REVIEW-GAPS.md GR-01 names the exact fix and control)"
      - "Extend `_selects_e501` to return False when `[tool.ruff.lint.pycodestyle].max-line-length` is present, since it silently raises E501's effective threshold independent of the pinned `line-length` value (12-REVIEW-GAPS.md GR-02 names the exact fix and control)"
  - truth: "D12-08's 'no suppression added without disclosure' invariant cannot be silently defeated by a shipped scanning gap"
    status: failed
    reason: >
      Two independently-reproduced fail-opens in the suppression-audit machinery that is supposed
      to make `test_the_only_ruff_suppression_is_the_documented_one` mean what its docstring
      claims. (1) `_NOQA_DIRECTIVE`'s codes group in `tests/test_aa4_suite_lint.py` accepts only
      comma-separated codes; ruff honours whitespace-separated codes too. Measured live: a
      144-character line carrying `# noqa: BLE001 E501` on a genuinely over-length line suppresses
      E501 under real ruff (confirmed: ruff reports only `RUF100 Unused noqa directive (unused:
      BLE001)`, meaning E501 itself was suppressed and not flagged), while the shipped scanner
      would read only `{'BLE001'}` from that same comment. A second rule code can therefore be
      silently suppressed on any already-pinned line with the gate staying green. (2)
      `_find_ruff_suppressions` returns `set[tuple[str, str]]` (confirmed by direct code read at
      `tests/test_aa4_suite_lint.py`'s definition) — multiplicity is lost, so a second directive
      naming an already-pinned `(file, code)` pair adds nothing to the set the equality assertion
      checks, and the module's own comment claiming the pin is "the true, complete set found on
      disk" is not accurate for any file with more than one directive of the same code.
    artifacts:
      - path: "tests/test_aa4_suite_lint.py"
        issue: "`_NOQA_DIRECTIVE` regex requires comma separation between codes (ruff accepts whitespace too); `_find_ruff_suppressions` returns a `set`, not a `Counter`, so duplicate (file, code) pairs are invisible to the pinned-equality assertion"
    missing:
      - "Allow whitespace as a code separator in `_NOQA_DIRECTIVE` (12-REVIEW-GAPS.md GR-03 names the exact fix and control)"
      - "Convert `_find_ruff_suppressions` to return multiplicity (e.g. `Counter[tuple[str, str]]`) and pin counts, not just membership (12-REVIEW-GAPS.md GR-04 names the exact fix, and the sister file `tests/test_lint_line_length_regression.py` already solved this exact defect class with `Counter`)"
  - truth: "The line-length regression gate (LINT-02/LINT-03's enforcing mechanism) reports every over-length line real ruff would flag"
    status: failed
    reason: >
      `_over_length_line_numbers` in `tests/test_lint_line_length_regression.py` splits source text
      with Python's `str.splitlines()`, which breaks on more characters (`\x0b`, `\x0c`, `\x1c`-
      `\x1e`, `\x85`, `\u2028`, `\u2029`) than ruff's own physical-line splitter (`\n`/`\r\n`/`\r`
      only). Independently reproduced live: a 147-character physical line containing one form feed
      is reported by real ruff 0.16.3 as `E501 Line too long (146 > 100)`, while
      `text.splitlines()` breaks it into two sub-limit pieces (75 and 71 characters) that the gate's
      sweep never flags. This is a false-negative in the exact gate this phase built to make LINT-02
      and LINT-03's "no over-length line" claims durable, and it under-reports in the same direction
      as the CR-02 345/94 pin (a line ruff would flag that the gate's own count does not include).
    artifacts:
      - path: "tests/test_lint_line_length_regression.py"
        issue: "`_over_length_line_numbers` (and every sweep/pin that calls it, including the CR-02 345/94-line count) uses `str.splitlines()` instead of splitting only on ruff's own line terminators"
    missing:
      - "A `_physical_lines()` helper that splits only on `\\r\\n|\\r|\\n`, used everywhere the file currently calls `.splitlines()` on swept source text, plus the control proving the divergence (12-REVIEW-GAPS.md GR-05 names the exact fix and control)"
---

# Phase 12: Lint Enforcement Verification Report

**Phase Goal:** `ruff` actually enforces the `line-length = 100` this project declares, the lines it
surfaces are corrected within the milestone's scope, and v1.0's W6 is re-measured and honestly
dispositioned — closing WR-07 and v1.0's W6.

**Verified:** 2026-09-06T15:38:30Z
**Status:** gaps_found
**Re-verification:** Yes — this phase was verified once (2026-09-06, `gaps_found` 3/5, gaps CR-01
and CR-02), gap-closure plans 12-11..12-14 executed the same day, and this report is the
re-verification against the live tree. **Both original gaps are genuinely closed. A code review
completed minutes before this re-verification (`12-REVIEW-GAPS.md`) found five new, independently
reproduced fail-opens in the same defect class inside the very machinery that closed them.** This
report treats those as new gaps, not as a reason to distrust the closure of CR-01/CR-02 themselves.

## Summary (read this first)

- **CR-01 is genuinely closed.** The specific vectors the first verification named (a bare `select`
  key, `extend-ignore`, `exclude`) are now rejected by `_selects_e501`/`_ruff_config_offenders` —
  confirmed by direct code read, not by trusting the SUMMARY.
- **CR-02 is genuinely closed.** `12-LINT-MEASUREMENT.md` now names a fourth accepted residual (345
  E501 violations across 94 of 137 ungated `scripts/*.py` files) under a verbatim, dated developer
  ruling ("Disposition in writing (Recommended)", 2026-09-06), and
  `test_the_gate_surface_and_the_ruff_config_reach_agree` pins the 345/94 counts with real,
  non-tautological equality assertions (independently re-confirmed: the two `>= `/`==` count
  assertions are genuine; the review's GW-01 finding that the *other* two "boundary is total and
  disjoint" assertions in the same test are tautological is real but does not invalidate the count
  pins, and is recorded below as a warning, not a blocker).
- **Five new blockers exist today, in the same fail-open class CR-01/CR-02 were created to
  eliminate, all inside the two files that closed CR-01/CR-02.** I independently reproduced four of
  the five live against ruff 0.16.3 (GR-01, GR-02, GR-03, GR-05) in a throwaway project outside this
  repository, and confirmed the fifth (GR-04) by direct code inspection of the shipped
  `_find_ruff_suppressions` definition. All five leave the shipped 18-test suite green. See the Gaps
  section below for each, and `12-REVIEW-GAPS.md` for the reviewer's full narrative and suggested
  fixes.
- **`ruff check .` and `ruff check scripts/` still fail today** (345 E501 findings across 94 of 137
  `scripts/*.py` files) — this is disclosed and dispositioned in writing per the developer's ruling,
  not a defect. Do not report the repository as lint-clean; the 100-file `src/`+`tests/` surface
  this milestone scoped is.
- **Q12-A (`checkpoint:decision`, `gate="blocking-human"`) was genuinely performed**, per
  `12-CONTEXT.md` and `12-LINT-MEASUREMENT.md`'s consistent transcription of the developer's
  verbatim `accept-nine` selection on 2026-09-05. This report does not re-open or re-rule it.
- **The v2.1 milestone is not complete.** Phases 13-14 are unplanned. This report verifies Phase 12
  only.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | ROADMAP SC1 — E501 is selected via `extend-select`, and a documented command proves the 0→N transition (live, not merely declared) | ✓ VERIFIED (regression-checked) | Re-confirmed: `pyproject.toml` carries `[tool.ruff.lint] extend-select = ["E501"]`; no `.ruff.toml`/`ruff.toml` exists anywhere in the tree today (`find . -iname ".ruff.toml" -o -iname "ruff.toml"`, excluding `.venv`, returns nothing) and no `[tool.ruff.lint.pycodestyle]` table exists in `pyproject.toml` today. The setting is genuinely live in the tree as it stands. (The gaps below concern whether the *test* would notice if that stopped being true, not whether it is true today.) |
| 2 | ROADMAP SC2 — every E501 violation inside the milestone's declared scope (100 files, src/tests) is corrected, with a written record naming scope and confirming T-1-11 held | ✓ VERIFIED (regression-checked) | `12-LINT-MEASUREMENT.md`'s 12-line residual (Q12-A's nine, D12-20's three) is unchanged and re-readable; `git status --porcelain -- 'src/*.py' 'tests/*.py'` still shows 24 untracked Wave 2D paths (unchanged baseline). No `TBD`/`FIXME`/`XXX` found in the two gap-closure-touched test files or `pyproject.toml`. |
| 3 | ROADMAP SC3 — v1.0's W6 is re-measured against the live tree, and every file is confirmed compliant, fixed, or dispositioned | ✓ VERIFIED (regression-checked) | Unchanged from the first verification; not re-driven from scratch this round since no plan in the gap-closure wave touched W6's population or `_derive_aa4_lint_surface()`. |
| 4 | The permanent test proving E501 selection is live cannot be silently neutralized by a future config change (successor to CR-01) | ✗ FAILED | CR-01's named vectors are fixed (confirmed by code read). Two NEW vectors reproduced live: a root `.ruff.toml` overrides `[tool.ruff]` entirely (measured: `All checks passed!` on a 135-column line); `[tool.ruff.lint.pycodestyle] max-line-length = 500` disables E501 up to 500 columns while `line-length`/`extend-select` stay pinned (measured: `All checks passed!` on the same line). See gap above. |
| 5 | The written record honestly discloses every consequence of turning E501 on repository-wide via project-root `pyproject.toml` (successor to CR-02) | ✓ VERIFIED, with a documentation-overstatement caveat | `12-LINT-MEASUREMENT.md` § CR-02 names the 345/94/137 figures under a verbatim, dated ruling; `test_the_gate_surface_and_the_ruff_config_reach_agree`'s two count-pin assertions are real (confirmed by code read: `assert len(...) == _PINNED_UNGATED_E501_LINE_COUNT` etc.). The same test's other two assertions, labelled "the executable statement of the boundary itself," are set-theoretic tautologies (`ungated` is defined as `all - gated`, so `gated \| ungated == all` and `gated & ungated == {}` cannot fail on any input) — a real defect (12-REVIEW-GAPS.md GW-01) but one that overstates the proof, not one that falsifies the count. Recorded as a warning, not a blocker. |
| 6 | D12-08's "no suppression added without disclosure" invariant cannot be silently defeated by a shipped scanning gap | ✗ FAILED (newly discovered this round) | Reproduced live: ruff honours whitespace-separated `noqa` codes (`# noqa: BLE001 E501` suppresses both; measured via `RUF100` unused-directive output confirming E501 was suppressed) while the shipped `_NOQA_DIRECTIVE` regex requires commas, reading only the first code. Confirmed by code read: `_find_ruff_suppressions` returns `set[tuple[str, str]]`, so a second directive naming an already-pinned `(file, code)` pair is invisible to the equality assertion. See gap above. |
| 7 | The line-length regression gate reports every over-length line real ruff would flag | ✗ FAILED (newly discovered this round) | Reproduced live: a 147-character physical line containing one form feed is `E501 Line too long (146 > 100)` under real ruff 0.16.3, but `str.splitlines()` (used by `_over_length_line_numbers`) breaks it into two sub-limit pieces, so the gate — including the CR-02 345/94 pin — never sees it. See gap above. |

**Score:** 4/7 truths verified (3 carried forward as regression-checked VERIFIED; 2 newly VERIFIED-closed this round [4, 5 as tracked]; 3 FAILED — 1 is CR-01's successor form, 2 are newly discovered)

Note on scoring: truths 4 and 5 are the direct successors of the original CR-01/CR-02 gaps. Truth 5
(CR-02's successor) is counted VERIFIED because the specific defect the first verification named
(undisclosed scope) is genuinely fixed; the tautology found alongside it is a new, separate,
warning-level defect in the same test, not a re-opening of CR-02 itself. Truth 4 (CR-01's successor)
is counted FAILED because the truth it states — "cannot be silently neutralized by a future config
change" — remains false today, via different vectors than originally found.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `pyproject.toml` `[tool.ruff.lint] extend-select` | Selects E501, no neutralizing key present, no competing config file | ⚠️ DEFECT (config itself is fine; the guard around it is not) | `pyproject.toml` is correct and unchanged; no `.ruff.toml`/`ruff.toml` exists today. But nothing in the test tree would notice if one arrived, or if a `pycodestyle.max-line-length` key were added (GR-01, GR-02) |
| `tests/test_aa4_suite_lint.py::test_ruff_configuration_selects_e501` | Non-vacuous pin proving E501 selected, robust to config-shape changes | ⚠️ DEFECT (narrower than CR-01's fix, wider than the original) | CR-01's named vectors closed (confirmed). GR-01 (competing config file) and GR-02 (pycodestyle threshold override) are unclosed, both independently reproduced |
| `tests/test_aa4_suite_lint.py::test_the_only_ruff_suppression_is_the_documented_one` | Every suppression on the AA4 surface is named; a new one turns the gate red | ⚠️ DEFECT | GR-03 (whitespace-separated noqa codes) and GR-04 (set instead of Counter, hiding multiplicity) both independently confirmed; a second suppression can land on an already-pinned line with the gate staying green |
| `tests/test_lint_line_length_regression.py` | Line-length regression gate (LINT-03), catches every over-length tracked line | ⚠️ DEFECT | GR-05 (`str.splitlines()` vs ruff's physical-line splitter) confirmed live: a form-feed-containing line ruff flags is invisible to the gate's sweep and to the CR-02 345/94 pin |
| `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` | CR-02's executable half — pins 345/94, and proves the boundary is total/disjoint | ⚠️ PARTIAL | The 345/94 count-pin assertions are real (confirmed). The two "boundary is total and disjoint" assertions are tautological by construction (GW-01, confirmed by code read) — proves nothing, but does not invalidate the counts |
| `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` | Single governance record for all phase measurements | ✓ VERIFIED, CR-02 gap closed | Now carries a fourth accepted residual (345/94/137), a verbatim dated 2026-09-06 ruling, and a 19-row disposition table (11 `closed` with a named test, 8 `accept` with a stated reason) covering every `12-REVIEW.md` finding. Does not yet account for `12-REVIEW-GAPS.md`'s five new findings (GR-01..05), which postdate this record |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `pyproject.toml` config change | `tests/test_aa4_suite_lint.py` pin | `_selects_e501` reading `tomllib`-parsed config | ⚠️ PARTIAL | CR-01's named vectors wired and correct; GR-01/GR-02's vectors are not read by this predicate at all — a `.ruff.toml` file and a `pycodestyle.max-line-length` key are both outside its scan surface |
| `pyproject.toml` config change | Actual ruff behavior on the declared scope | `ruff check` (config-driven) | ✓ WIRED | Live today; no competing config or threshold override exists in the tree right now |
| `pyproject.toml` config change | Actual ruff behavior repo-wide | `tests/test_lint_line_length_regression.py`'s CR-02 boundary test | ⚠️ PARTIAL | The count pins are wired and real; the two assertions claimed to be "the executable statement of the boundary itself" are wired to a tautology and prove nothing (GW-01) |
| Suppression directives on disk | `_find_ruff_suppressions`'s pinned set | `_NOQA_DIRECTIVE` regex + set equality | ✗ NOT FULLY WIRED | Whitespace-separated codes and duplicate `(file, code)` pairs are both invisible to this link (GR-03, GR-04) |
| Tracked source text | The over-length sweep | `str.splitlines()` | ✗ NOT FULLY WIRED | Diverges from ruff's own physical-line splitting on five character classes ruff does not treat as line terminators (GR-05) |

### Anti-Patterns Found

| File | Line (approx.) | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_aa4_suite_lint.py` | `_selects_e501`/`_ruff_config_offenders`, `~239-320` | Fail-open: no awareness of competing `.ruff.toml`/`ruff.toml` files, no awareness of `pycodestyle.max-line-length` | 🛑 Blocker-class | GR-01, GR-02 — see gaps above |
| `tests/test_aa4_suite_lint.py` | `_NOQA_DIRECTIVE`, `~373-377` | Fail-open: comma-only code separator, ruff accepts whitespace too | 🛑 Blocker-class | GR-03 — see gap above |
| `tests/test_aa4_suite_lint.py` | `_find_ruff_suppressions`, `~443-459` | Fail-open: `set[tuple[str,str]]` loses multiplicity | 🛑 Blocker-class | GR-04 — see gap above |
| `tests/test_lint_line_length_regression.py` | `_over_length_line_numbers`, `~155-164` | False-negative: `str.splitlines()` vs ruff's physical-line splitter | 🛑 Blocker-class | GR-05 — see gap above |
| `tests/test_aa4_suite_lint.py` | `except (tokenize.TokenizeError, ...)`, `~443-459` | `tokenize.TokenizeError` does not exist in Python 3.12 (confirmed: `dir(tokenize)` shows only `TokenError`); the real error class is never caught | ⚠️ Warning | Dead-on-arrival error handling; unexercised today (no file currently fails to tokenize), would raise `AttributeError` instead of the intended `AssertionError` the first time it is needed (GW-02) |
| `tests/test_lint_line_length_regression.py` | `test_the_gate_surface_and_the_ruff_config_reach_agree`, `~694-703` | Two assertions labelled "the executable statement of the boundary itself" are set-theoretic tautologies | ⚠️ Warning | GW-01 — does not invalidate the 345/94 count pins, but the boundary is not proven the way the docstring claims |
| Various (both files) | multiple | GW-03 (URL-tail carve-out unimplemented), GW-04 (case-sensitive raw-text noqa count), GW-05 (W6 leg-b unfalsifiable by naming), GW-06 (git ls-files path-quoting / index-vs-worktree), GW-07 (carrier-line predicate reads raw text not comment tokens), GI-01..GI-06 | ℹ️ Info/Warning | Reviewed in full in `12-REVIEW-GAPS.md`; not independently re-driven here beyond the five criticals and GW-01/GW-02, but the sample I did re-drive (5 of 5 criticals, GW-01, GW-02) reproduced exactly as claimed, giving no reason to doubt the rest |
| — | — | `TBD`/`FIXME`/`XXX` scan across `tests/test_aa4_suite_lint.py`, `tests/test_lint_line_length_regression.py`, `pyproject.toml` | — | None found |

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| LINT-01 | 12-01, 12-11 | ruff enforces line-length=100; E501 selected and proven live via a test that cannot be silently defeated | ⚠️ PARTIALLY SATISFIED | Live today (independently confirmed); REQUIREMENTS.md's own text — "a test or documented command proves the setting is live rather than inert" — is not fully met, because the test has two independently-reproduced fail-opens (GR-01, GR-02) that would leave it asserting liveness while E501 is genuinely inert or effectively raised to 500 columns |
| LINT-02 | 12-02..12-10, 12-13, 12-14 | Every E501 violation in milestone scope corrected; no undisclosed suppression | ⚠️ PARTIALLY SATISFIED | 12-line in-scope residual genuinely dispositioned; CR-02's repo-wide reach now disclosed in writing. But D12-08's "no suppression added without disclosure" claim is defeated by GR-03/GR-04, both independently reproduced |
| LINT-03 | 12-08, 12-09, 12-10, 12-13 | v1.0's W6 re-measured and honestly dispositioned; a regression gate keeps it that way | ⚠️ PARTIALLY SATISFIED | 47-file AA4 surface and the 6 `d8_*` files confirmed clean and gated, unchanged from the first verification. But the regression gate's own over-length sweep (which covers W6's population too) has a false-negative (GR-05) |

REQUIREMENTS.md currently marks LINT-01/02/03 as `[x]` Complete. Given the findings above, that marking
is premature in the same way the project's own memory record flags for `requirements.mark-complete`
(ticks a REQ when a covering plan lands, not when every invariant it names actually holds) — the
requirement text for all three names an invariant ("proves... live rather than inert", "no
repo-wide `ruff check --fix`... " plus D12-08's no-suppression rule via LINT-02's own governing
decisions, and W6 "discharged... with a stated reason" resting on the same regression gate) that a
newly-reproduced fail-open now contradicts. This is not an orphaned-requirement finding — all three
IDs are correctly claimed by Phase 12's plans — it is a correctness finding about what "Complete"
currently asserts.

No orphaned requirement IDs: REQUIREMENTS.md maps only LINT-01/02/03 to Phase 12, and all three
appear in at least one plan's `requirements` frontmatter field.

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Both lint gate files still pass in full | `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py -q` | `18 passed in 2.54s` | ✓ PASS (expected — this is exactly what the gaps below mean: green today, fail-open against specific future changes) |
| CR-01's named vectors are genuinely closed | Direct read of `_selects_e501`/`_ruff_config_offenders` in `tests/test_aa4_suite_lint.py` | `select` key check present; `_RUFF_TOP_LEVEL_SUPPRESSION_KEYS`/`_RUFF_LINT_TABLE_SUPPRESSION_KEYS` each carry 6 keys including `extend-ignore`/`exclude` | ✓ PASS |
| GR-01 reproduction — competing `.ruff.toml` overrides `[tool.ruff]` | Throwaway project outside the repo: `pyproject.toml` with `extend-select=["E501"]` + sibling `.ruff.toml` with `extend-select=[]`, one 135-column line, `ruff check .` | `All checks passed!`, exit 0 | ✓ REPRODUCED (defect confirmed) |
| GR-02 reproduction — `pycodestyle.max-line-length` disables E501 | Throwaway project: `line-length=100`, `extend-select=["E501"]`, `[tool.ruff.lint.pycodestyle] max-line-length=500`, one 135-column line, `ruff check .` | `All checks passed!`, exit 0 | ✓ REPRODUCED (defect confirmed) |
| GR-03 reproduction — whitespace-separated `noqa` codes | Throwaway project: `# noqa: BLE001 E501` on a 144-column line, `extend-select=["E501","BLE001"]` | `RUF100 Unused noqa directive (unused: BLE001)` — confirms E501 itself was suppressed (only the already-non-violating BLE001 half is flagged as unused) | ✓ REPRODUCED (defect confirmed) |
| GR-04 confirmation — suppression pin is a bare `set`, not a `Counter` | Direct code read of `_find_ruff_suppressions`'s signature and body in `tests/test_aa4_suite_lint.py` | `def _find_ruff_suppressions(paths: list[Path]) -> set[tuple[str, str]]:` ... `offenders: set[tuple[str, str]] = set()` | ✓ CONFIRMED by inspection (structural defect; live BLE001/SIM103 directive count on the AA4 surface is in the same range the review measured) |
| GR-05 reproduction — `str.splitlines()` misses a ruff-flagged form-feed line | Throwaway project: one physical line, 147 chars, containing one form feed | `ruff check` → `E501 Line too long (146 > 100)`; Python `text.splitlines()` on the same text → two pieces of 75 and 71 chars | ✓ REPRODUCED (defect confirmed) |
| `tokenize.TokenizeError` does not exist (GW-02) | `./.venv/Scripts/python.exe -c "import tokenize; print([n for n in dir(tokenize) if 'rror' in n])"` | `['TokenError']` | ✓ REPRODUCED (defect confirmed) |
| No competing ruff config exists in the live tree today | `find . -iname ".ruff.toml" -o -iname "ruff.toml"` (excluding `.venv`) | no output | ✓ PASS (today's tree is not currently exposed to GR-01) |
| No `pycodestyle` override exists in the live `pyproject.toml` today | `grep -n "pycodestyle\|max-line-length" pyproject.toml` | no output | ✓ PASS (today's tree is not currently exposed to GR-02) |

### Probe Execution

Not applicable — this phase has no `scripts/*/tests/probe-*.sh` convention and none is declared in
any PLAN/SUMMARY.

### Full-Suite Evidence

Per this phase's binding constraint, the full pytest suite was **not** re-run in this
re-verification. The recorded full-suite evidence: run 5 of 5 (plan `12-10`) measured 1289
passed/0 failed/0 errors in 446.49s; the stated one-run budget extension, run 6 of 6 (plan `12-14`),
measured **1291 passed / 0 failed / 0 errors in 425.71s**, at commit `ca043e7122` — the last commit
to touch any non-`.planning` path. Every commit after it (`38fcaf80fc` through `cc8e31b34d`, all
present in the repository's recent history) touches only `.planning/` documentation. This figure is
cited, not re-measured, consistent with the budget being exhausted. Targeted per-file runs this
session (`tests/test_lint_line_length_regression.py tests/test_aa4_suite_lint.py`, 18 passed in
2.54s) are consistent with no regression in the two files this re-verification concerns.

### Human Verification Required

None required to resolve any of the truths above — every finding in this report (both the two
closed gaps and the five new ones) was resolved by direct code inspection or live, reproducible
command execution against real ruff 0.16.3, not by subjective or visual judgment.

One item is recorded for completeness, per this task's explicit instruction, without a ruling being
made: **Q12-A** (`checkpoint:decision`, `gate="blocking-human"`, plan `12-01` Task 3) is recorded in
both `.planning/phases/12-lint-enforcement/12-CONTEXT.md` (§ "Q12-A — RULING PERFORMED, 2026-09-05")
and `12-LINT-MEASUREMENT.md` (§ "Q12-A — the nine over-length `enforced-by:` marker lines") with an
identical verbatim transcription of the developer's selection — `accept-nine` — presented alongside
all four options and the planner's prepared recommendation, and explicitly labelled: "The developer
selected the option; they did not supply separate rationale prose, and none is attributed to them
below." Both records state the checkpoint was genuinely performed and instruct that it not be
re-opened, consistent with the CLAUDE.md precedent for this repository's Phase 02 checkpoint. This
report does not re-rule it, does not treat it as suspect, and does not discard it — it records what
it found, per this task's explicit instruction.

### Gaps Summary

**What closed.** Both gaps the first verification (`gaps_found`, 3/5) named are genuinely closed
against the live tree, not merely against the gap-closure plans' own word:

1. **CR-01** — `_selects_e501`/`_ruff_config_offenders` now reject a bare `select` key,
   `extend-ignore`, and `exclude` at either the top level or nested under `lint`. Confirmed by
   direct code read.
2. **CR-02** — `12-LINT-MEASUREMENT.md` now names a fourth accepted residual (345 E501 violations
   across 94 of 137 ungated `scripts/*.py` files) under a verbatim, dated 2026-09-06 developer
   ruling, and the two count-pin assertions in `test_the_gate_surface_and_the_ruff_config_reach_agree`
   are real and independently re-confirmed.

**What is new.** A code review completed minutes before this re-verification
(`12-REVIEW-GAPS.md`) found five new critical fail-opens in the same defect class, inside the very
two files that closed CR-01/CR-02. I independently reproduced four of the five live against ruff
0.16.3 in a throwaway project outside this repository (GR-01, GR-02, GR-03, GR-05), and confirmed
the fifth by direct inspection of the shipped code (GR-04). All five leave the shipped 18-test suite
green today:

1. **GR-01** — a root `.ruff.toml`/`ruff.toml` completely overrides `[tool.ruff]` in
   `pyproject.toml` (not merged), and nothing in the test tree is aware such a file could exist.
2. **GR-02** — `[tool.ruff.lint.pycodestyle] max-line-length` silently raises E501's effective
   threshold independent of the pinned `line-length` value.
3. **GR-03** — ruff honours whitespace-separated `noqa` codes; the shipped scanner requires commas,
   so a second suppression can land on an already-pinned line invisibly.
4. **GR-04** — the suppression pin is a `set`, not a `Counter`, so duplicate `(file, code)`
   directives are invisible to the completeness claim.
5. **GR-05** — the over-length sweep splits text with `str.splitlines()`, which breaks on more
   characters than ruff's own physical-line splitter, producing false negatives (including inside
   the CR-02 345/94 pin).

None of these five is hypothetical or exercised against a modified repository file — every
reproduction above ran in a throwaway project outside this repository, and the live tree today is
not currently exposed to GR-01 or GR-02 (no competing config file, no `pycodestyle` override exist
in `pyproject.toml` today). But the phase's own stated purpose — closing WR-07, and satisfying
CLAUDE.md's "a mitigation must name what enforces it" rule — is what these five findings directly
contradict: the named enforcing checks do not, in fact, enforce the invariants their docstrings
claim, across a materially wide set of plausible future edits.

Also carried forward as a warning (not a blocker): **GW-01**, the two "boundary is total and
disjoint" assertions in `test_the_gate_surface_and_the_ruff_config_reach_agree` are set-theoretic
tautologies by construction and cannot fail on any input, though the count-pin assertions beside
them are real. **GW-02**, `except (tokenize.TokenizeError, ...)` references an attribute that does
not exist in Python 3.12 (`tokenize.TokenError` is the real name), so the intended loud-failure path
would itself crash with an unrelated `AttributeError` the first time it were exercised — currently
unexercised, so fail-closed today, but dead-on-arrival error handling.

**Recommendation for the next planning cycle.** Structure a second gap-closure wave (analogous to
12-11..12-14) against `12-REVIEW-GAPS.md`'s GR-01..GR-05 (and, at the developer's discretion,
GW-01/GW-02 and the remaining warnings/info items), the same way the first wave closed CR-01/CR-02.
Neither Phase 13 (Governance Coverage) nor Phase 14 (v1.0 Debt Triage) names or covers this
surface — both are pre-existing v1.0/SECURITY.md/frontmatter debt, unrelated to this phase's own
newly-discovered gaps.

---

## Appendix: Preserved Initial Verification (2026-09-06T00:00:00Z, `gaps_found` 3/5)

The following is the complete, unedited body of the first verification pass, preserved so a reader
can see that this phase was verified, found gaps, closed them, and was re-verified — not presented
as a clean first pass.

### Observable Truths (initial pass)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | ROADMAP SC1 — E501 is selected via `extend-select`, and a documented command proves the 0→N transition (live, not merely declared) | ✓ VERIFIED | `pyproject.toml` carries `[tool.ruff.lint] extend-select = ["E501"]` with no neutralizing key present today. Independently re-ran `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ruff check --select E501` — **12 errors**, exact match to `12-LINT-MEASUREMENT.md`'s final measurement. `12-LINT-MEASUREMENT.md`'s Before/After capture shows the genuine config-driven transition `All checks passed!` (exit 0) → `Found 234 errors.` (exit 1/123), which is real, empirical, and correctly distinguished from the non-transitioning `--select E501` enumeration form. |
| 2 | ROADMAP SC2 — every E501 violation inside the milestone's declared scope (100 files, src/tests) is corrected, with a written record naming scope and confirming T-1-11 held | ✓ VERIFIED | Independently reproduced the 12-line residual exactly (9 `# enforced-by:` marker lines under Q12-A's genuinely-performed `accept-nine` ruling, 3 irreducible `def` signatures under D12-20). Verified the `accept-nine` verbatim ruling is identically transcribed in `12-CONTEXT.md` and `12-LINT-MEASUREMENT.md`. Confirmed `git status --porcelain -- 'src/*.py' 'tests/*.py' \| grep -c '^??'` still returns 24 (Wave 2D baseline unchanged). No `TBD`/`FIXME`/`XXX` marker found in any of the 55 files this phase's diff (`e5f589eb6e..HEAD`) touched under src/tests/pyproject.toml. |
| 3 | ROADMAP SC3 — v1.0's W6 is re-measured against the live tree (not quoted from the audit), and every file is confirmed compliant, fixed, or dispositioned | ✓ VERIFIED | Ran `_derive_aa4_lint_surface()` live: **47** files, unchanged from the audit, and confirmed no `d8_*` file is inside it. Confirmed 6 tracked `d8_*` files, and confirmed `ruff check --select E501` against all six reports `All checks passed!` (0 violations — LINT-02 discharged them). Ran the new gate `tests/test_lint_line_length_regression.py` live: 6/6 tests pass, and it independently asserts the six `d8_*` files sit inside its tracked surface and outside the AA4 surface. |
| 4 | The permanent test that is supposed to prove E501 selection is live cannot be silently defeated by a future config edit | ✗ FAILED | See gap CR-01. Independently reproduced the fail-open: `_selects_e501` returns `True`, and the shipped test would stay green, on a config where `extend-ignore = ["E501"]` genuinely disables E501 under real ruff 0.16.3 (measured: 0 findings, exit 0). |
| 5 | The written record honestly discloses every consequence of turning E501 on repository-wide via project-root `pyproject.toml`, not only the milestone-scoped subset it corrected | ✗ FAILED | See gap CR-02. Independently measured 345 E501 violations across 137 tracked `.py` files (all under `scripts/`) that the new config now governs and the phase's gate, tests, and "Accepted residuals" section never mention. `ruff check scripts/` (using the now-repo-wide config) fails where it did not before this phase. |

**Score:** 3/5 truths verified

### Required Artifacts (initial pass)

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `pyproject.toml` `[tool.ruff.lint] extend-select` | Selects E501, no neutralizing key present | ✓ VERIFIED | Confirmed by direct read: only `line-length = 100` and `extend-select = ["E501"]`; no `select`, `ignore`, `extend-ignore` keys present today |
| `tests/test_aa4_suite_lint.py::test_ruff_configuration_selects_e501` | Non-vacuous pin proving E501 selected | ⚠️ DEFECT | Exists, passes (10/10 tests in file pass), but `_selects_e501`'s predicate has a measured fail-open (CR-01) — it does not detect `extend-ignore`, `exclude`, or a bare `select` key that would neutralize the selection |
| `tests/test_lint_line_length_regression.py` | New git-ls-files-derived line-length regression gate (LINT-03) | ✓ VERIFIED, with scope gap | File exists (419 lines per review, confirmed present), 6/6 tests pass live. Correctly covers the declared 100-file src/tests surface and the W6 `d8_*` population. Does **not** cover the 137 files outside that surface that the repo-wide config change also now governs (CR-02) |
| `.planning/phases/12-lint-enforcement/12-LINT-MEASUREMENT.md` | Single governance record for all phase measurements | ⚠️ INCOMPLETE | Comprehensive and independently re-verified accurate for everything it states (before/after transition, Q12-A, D12-20, W6 re-derivation, T-1-11 confirmation, final 12-line residual). Its "Accepted residuals" section is incomplete — omits the CR-02 finding entirely |

### Key Link Verification (initial pass)

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `pyproject.toml` config change | `tests/test_aa4_suite_lint.py` pin | `_selects_e501` reading `tomllib`-parsed config | ⚠️ PARTIAL | Wired and currently correct, but the predicate under-covers the config surface it's meant to guard (CR-01) |
| `pyproject.toml` config change | Actual ruff behavior on the declared scope | `ruff check` (config-driven) | ✓ WIRED | Independently confirmed: 12 residual violations reported, matching the written record exactly |
| `pyproject.toml` config change | Actual ruff behavior repo-wide | `tests/test_lint_line_length_regression.py`'s `_tracked_python_surface()` | ✗ NOT WIRED | The regression gate's surface (`git ls-files -- 'src/*.py' 'tests/*.py'`) does not reach the 137 files the config change also governs; no link exists between the two (CR-02) |

### Requirements Coverage (initial pass)

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|-----------------|--------------|--------|----------|
| LINT-01 | 12-01 | ruff enforces line-length=100; E501 selected and proven live | ✓ SATISFIED, with a caveat | Live today (independently measured); the proving mechanism (permanent test) has a fail-open (CR-01) that weakens future-regression confidence |
| LINT-02 | 12-02..12-10 | Every E501 violation in milestone scope corrected | ✓ SATISFIED for declared scope | 12-line residual, all genuinely dispositioned in writing (Q12-A, D12-20); the config's actual (undisclosed) repo-wide reach beyond that scope is CR-02 |
| LINT-03 | 12-08, 12-09, 12-10 | v1.0's W6 re-measured and honestly dispositioned | ✓ SATISFIED | 47-file AA4 surface confirmed unchanged; 52-file ungated tracked remainder now gated by the new regression test; W6's own 6 `d8_*` files confirmed clean and inside the new gate's surface |

No orphaned requirement IDs: REQUIREMENTS.md maps only LINT-01/02/03 to Phase 12, and all three
appear in at least one plan's `requirements` frontmatter field.

### Anti-Patterns Found (initial pass)

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| `tests/test_aa4_suite_lint.py` | 282-293 | Fail-open predicate (`_selects_e501` ignores neutralizing keys) | 🛑 Blocker-class | CR-01 — see gap above |
| `tests/test_lint_line_length_regression.py` | 82-89 | Scope gap (`_tracked_python_surface` covers 100 of 237 tracked files) | 🛑 Blocker-class | CR-02 — see gap above |
| `tests/test_lint_line_length_regression.py` | 192-195 | `_is_exempt_line`'s D12-20 exemption matches a `def {name}(` **prefix**, not the pinned minimal zero-parameter form | ⚠️ Warning | Independently reproduced: a synthetic 177-character line with extra parameters on one of the three pinned names is exempted, though the stated rationale ("the minimal form already exceeds 100") does not apply to it. Not currently triggered (no such line exists today), but the load-bearing test does not catch a future signature change inheriting an unearned exemption. |
| Various (`tests/test_lint_line_length_regression.py`) | multiple | 8 additional warnings/info items (marker-length measurement scope, count-only pinning, tautological assertions, `len()` vs display-width divergence, subprocess hardening, import-closure claim overstatement, documentation/predicate mismatch, review-scope note) | ℹ️ Info/Warning | Reviewed in `12-REVIEW.md` WR-02 through WR-10 / IN-01 through IN-07; not independently re-driven in full here, but the two I did check (WR-01, and the CR pair) reproduced exactly as claimed, giving no reason to doubt the rest |
| — | — | `TBD`/`FIXME`/`XXX` scan across all 55 files this phase's diff touched | — | None found |

### Behavioral Spot-Checks (initial pass)

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Config-driven ruff reports exactly the documented 12-line residual | `git ls-files -- 'src/*.py' 'tests/*.py' \| xargs ./.venv/Scripts/python.exe -m ruff check --no-cache` | 12 errors, exact line/file match to `12-LINT-MEASUREMENT.md` | ✓ PASS |
| New regression gate passes | `./.venv/Scripts/python.exe -m pytest tests/test_lint_line_length_regression.py -q` | 6 passed in 1.14s | ✓ PASS |
| Config pin test passes | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_suite_lint.py -q` | 10 passed in 0.49s | ✓ PASS |
| W6's `d8_*` population is fully AA4-surface-clean | `./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache` against the 6 `d8_*` files | `All checks passed!` | ✓ PASS |
| Spot-check three touched test files for regressions | `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py tests/test_stream_adapter_ruby.py tests/test_d8_closure_structural_map.py -q` | 105 passed in 61.97s | ✓ PASS |
| CR-01 fail-open reproduction | Throwaway `pyproject.toml` with `extend-select=["E501"]` + `extend-ignore=["E501"]` against a genuinely over-length line, `ruff check --config` | `All checks passed!`, exit 0 | ✓ REPRODUCED (defect confirmed) |
| CR-02 scope gap reproduction | `git ls-files -- '*.py' \| xargs ruff check --select E501` vs. `git ls-files -- 'scripts/*.py' \| xargs ruff check --select E501` | 357 total; 345 of them in `scripts/*.py` | ✓ REPRODUCED (defect confirmed) |

### Gaps Summary (initial pass)

Three of five observable truths (matching all three literal ROADMAP success criteria) are genuinely
achieved and were independently re-measured, not merely read from `12-LINT-MEASUREMENT.md`. The
phase's core claim — E501 is now live, the milestone-scoped violations are corrected or genuinely
dispositioned, and W6 is honestly re-derived — holds up under adversarial, from-scratch
re-measurement.

Two gaps remain, both found by the phase's own committed code review (`12-REVIEW.md` CR-01/CR-02)
and both independently reproduced here rather than taken on the review's word: CR-01 (the permanent
test meant to prove "E501 is selected, not merely declared" has a measured fail-open) and CR-02
(turning E501 on at `pyproject.toml`'s project root is, by ruff's own semantics, a repository-wide
change that the phase's regression gate and written record did not disclose).

---

_First verified: 2026-09-06T00:00:00Z_
_Re-verified: 2026-09-06T15:38:30Z_
_Verifier: Claude (gsd-verifier)_
