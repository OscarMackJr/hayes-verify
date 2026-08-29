---
phase: 03-real-evidence-acquisition
remediated_at: 2026-08-29T00:00:00Z
review_path: .planning/phases/03-real-evidence-acquisition/03-REVIEW.md
findings_fixed:
  - CR-01
  - CR-02
  - CR-03
findings_left_open_by_design:
  - WR-01
  - WR-02
  - WR-03
  - IN-01
status: all_critical_fixed
---

# Phase 3: Code Review Remediation

**Remediated at:** 2026-08-29T00:00:00Z
**Source review:** `.planning/phases/03-real-evidence-acquisition/03-REVIEW.md`
**Scope:** the three Critical findings only (CR-01, CR-02, CR-03). WR-01, WR-02, WR-03, and IN-01
are unchanged, as scoped by the developer.

Each fix below follows this repository's Phase 2 remediation bar: the defect was reproduced against
the pre-fix module and the wrong output recorded verbatim, the fix applied, the same reproduction
re-run and the correct output recorded, and a regression test written and *observed* failing by name
against the pre-fix code (temporarily reverted by editing, never by `git checkout --`/`git reset`)
before being observed passing after the fix was restored. Commit hashes below are on the isolated
fixer worktree branch and were fast-forwarded onto `planning/aa4-d8-milestone` as this remediation's
final step.

## CR-01 -- fixture `read_error` silently reported as a clean `READY_STATIC` pass

**File:** `src/hayes_verify/aa4_real_evidence.py`, `_call_fixture_evidence_provider`.

**Reproduced (pre-fix), verbatim:** an active, in-window, attributable authorization plus an
`evidence_provider` seam returning exactly the shape the real `FixtureEvidenceSource` returns on a
parse failure (`{"fixture_directory": ..., "records": [], "record_validation_errors": [],
"read_error": "JSONDecodeError"}`) through `acquire_governed_evidence` produced:

```json
{
  "state": "READY_STATIC",
  "reasons": [],
  "primary_reason": null,
  "checks": [
    {"check": "authorization", "verdict": "PASS", "reason_codes": []},
    {"check": "provenance_stamp", "verdict": "PASS", "reason_codes": []},
    {"check": "contract_conformance", "verdict": "PASS", "reason_codes": []},
    {"check": "evidence_source", "verdict": "PASS", "reason_codes": []},
    {"check": "promotion_boundary", "verdict": "PASS", "reason_codes": []}
  ]
}
```

**Fix:** `_call_fixture_evidence_provider` now reads the `read_error` key the
`FixtureEvidenceProvider` contract documents. A non-empty string value returns
`EVIDENCE_FIXTURE_RESULT_MALFORMED` -- an **existing** frozen-thirteen code, deliberately not a new
one: a `read_error`-bearing dict is the same seam producing a result this module cannot use for its
intended purpose, the same relationship `EVIDENCE_AUTHORIZATION_MALFORMED` already has to its own
three distinct sub-causes (non-dict provider result, `parse_error`, missing required key). The
code's message text was broadened accordingly (never silently reused unchanged, per D-11) to name
both conditions it now covers.

**Reproduced (post-fix):** the same input now returns `state: "BLOCKED"`, `primary_reason:
"EVIDENCE_FIXTURE_RESULT_MALFORMED"`, with the `evidence_source` check `FAIL`.

**Regression test:** `test_fixture_read_error_is_a_governed_stop_not_an_inferred_pass`
(`tests/test_aa4_real_evidence.py`). Observed **FAILING** against the pre-fix code
(`assert 'READY_STATIC' == 'BLOCKED'`) with the fix temporarily removed by editing (restored
immediately after); observed **PASSING** with the fix restored.

**Commit:** `4c6469adb3` -- `fix(03): CR-01 fixture read_error must produce a governed BLOCKED stop`.

## CR-02 -- character-shape-only timestamp validation lets calendar-invalid values pass

**File:** `src/hayes_verify/aa4_real_evidence.py`, `_is_canonical_utc_instant` /
`_is_zulu_utc_instant` (called from `normalize_utc_instant`).

**Reproduced (pre-fix), verbatim:**

```
>>> module.normalize_utc_instant("9999-99-99T99:99:99+00:00")
'9999-99-99T99:99:99+00:00'          # accepted
>>> provider.normalize_utc_instant("9999-99-99T99:99:99+00:00")
None                                  # correctly rejected
```

Fed as an otherwise-valid, active, attributable authorization's `window_end_utc`, with the clock
inside the apparent window, `acquire_governed_evidence` returned `state: "READY_STATIC"`,
`reasons: []` -- no `EVIDENCE_AUTHORIZATION_MALFORMED` at all.

**Hard constraint respected:** `aa4_real_evidence.py` is the pure module; its import closure must
stay exactly `{__future__, typing}` (`test_real_evidence_import_closure_is_allowlisted`,
`test_purity_analyser_is_the_launcher_gates_analyser`). `datetime` was **not** imported.

**Fix:** added a pure-arithmetic calendar/time range check (`_is_calendar_valid_instant`,
`_is_leap_year`, `_days_in_month`) operating only on the `int()` builtin and comparisons over the
fourteen already-digit-proven `YYYYMMDDHHMMSS` characters `_date_time_digits` extracts:

- year 0001-9999 (measured: `datetime` rejects year `0000` with "year 0 is out of range", a
  construction-time rejection, not merely a format mismatch)
- month 01-12
- day 01-`<days in month>`, including the Gregorian leap-year rule (divisible by 4, not by 100
  unless also by 400) for February
- hour 00-23
- minute 00-59
- second 00-59 (measured: `datetime.strptime` rejects a leap second `...:59:60...` with "second
  must be in 0..59", so a leap second is **not** treated as a plausible boundary value here either)

Every bound was measured directly against the live
`datetime.strptime(candidate, "%Y-%m-%dT%H:%M:%S%z")` call the pure predicate must agree with,
using the project interpreter (`./.venv/Scripts/python.exe`) — see the commit message for the full
measured table (year 0000, leap years 2024/2000 valid, 2023/1900 invalid, hour 24, minute 60, leap
second 60, all confirmed to raise `ValueError`).

**Differential fuzz check (post-fix):** 137,214 candidate timestamps (every year in
`{1, 4, 100, 400, 1900, 2000, 2023, 2024, 2026, 9999, 0}` crossed with every month 0-13, every day
0-32, and boundary hour/minute/second values) compared between `module.normalize_utc_instant` and
`provider.normalize_utc_instant`: **zero divergence**.

**Test pin closed:** `test_pure_and_provider_normalizers_agree`'s parametrize list was vacuous
against this exact divergence (only well-formed instants, empty/whitespace, `"NOT-A-DATE"`, a
sub-second form, and a non-UTC offset). Extended with the shape-valid/calendar-invalid cases
(`"9999-99-99T99:99:99+00:00"`, `"2026-13-40T25:99:99+00:00"`, the Zulu form, leap-year boundaries,
hour/minute/second overflow, year `0000`, a leap second).

**Regression test:** `test_calendar_invalid_window_end_is_malformed_not_ready_static` (full
`acquire_governed_evidence`-level flip). Observed **12** of the new/extended
`test_pure_and_provider_normalizers_agree` parametrizations plus the new dedicated test **FAILING**
against the pre-fix predicate (temporarily reverted by editing the function bodies' final `return`
expression, restored immediately after); observed all **PASSING** with the fix restored.

**Commit:** `900ecc7b10` -- `fix(03): CR-02 restate timestamp validation with real calendar/time
range checks`.

## CR-03 -- the checkpoint-ruling gate can be satisfied by an empty verbatim response

**File:** `tests/test_aa4_real_evidence_checkpoint_record.py`, `_has_nonempty_line_after`.

**Reproduced (pre-fix), verbatim:**

```python
text = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n## Verification\nAll tests pass.\n"
_summary_state(text)  # -> "RULED"
```

No developer text follows `VERBATIM_MARKER` at all; the "non-empty line" the pre-fix scan found
belonged to an unrelated later `## Verification` section.

**Fix:** `_has_nonempty_line_after` now stops at the next Markdown heading (a line whose first
non-whitespace character is `#`), scoping the scan to the marker's own paragraph, instead of
scanning to end-of-section. Added a fourth `DEFECT` non-vacuity control (marker immediately followed
by a blank line and then a later heading) to
`test_every_phase_three_checkpoint_summary_is_in_a_permissible_state`, and updated the docstring's
"six controls" count to seven.

**Regression test:** the same synthetic case added as `DEFECT` control 4, inside
`test_every_phase_three_checkpoint_summary_is_in_a_permissible_state`. Observed **FAILING** against
the pre-fix scan (`assert 'RULED' == 'DEFECT'`, temporarily reverted by editing the function body,
restored immediately after); observed **PASSING** with the fix restored.

**Both directions of the critical distinction, verified directly (outside pytest, post-fix):**

- `03-08-SUMMARY.md` (the real developer ruling at line ~413, `DEVELOPER RESPONSE (VERBATIM):`
  followed by the developer's real, non-empty response) still classifies as `"RULED"` -- a true
  positive. **The file was never edited** (`git status --porcelain` / `git diff --stat` against it
  both empty throughout this remediation).
- A scratch copy constructed under the session scratchpad directory (`cr03_scratch_empty_response_
  SUMMARY.md`, **not** under `.planning/`) with an empty verbatim response immediately followed by a
  later `## Verification` section now classifies as `"DEFECT"` -- the true negative CR-03 exists to
  close.

**Commit:** `31c52ed4e9` -- `fix(03): CR-03 scope the checkpoint ruling gate's non-empty-response
scan to its own paragraph`.

## Discovered, out-of-scope: a `core.autocrlf` / linked-worktree checkout artifact

Running this remediation inside an isolated `git worktree` (as this fixer role requires, to avoid
racing the foreground session on the protected main working tree) surfaced a pre-existing, unrelated
artifact: this repository's `core.autocrlf=true` setting converts LF line endings to CRLF on a fresh
`git worktree add` checkout, inflating `contracts/schemas/wave2d_evidence_record.schema.json` from
1362 to 1431 bytes even though the underlying git blob is byte-identical
(`c58983eeba7de6ea8bd0f838a9e77e346406a0cc` in both the main working tree and the linked worktree).
The main repository's own long-standing checkout on disk was never affected by this conversion and
still holds the raw LF bytes.

This causes `tests/test_aa4_evidence_contract.py::test_evidence_schema_matches_the_contract_freeze_pin`
(a raw-byte SHA-256 comparison) to fail **only inside the linked worktree**, on a file no CR-01/
CR-02/CR-03 fix touches, and which this remediation is explicitly forbidden from touching (a frozen
contracts schema). It is **not** a regression from this remediation -- reproduced by running the
full suite in a freshly created, wholly unmodified worktree immediately after `git worktree add`,
before any edit. `git status --porcelain`-based checks (`worktree_matches_head`,
`test_frozen_binding_matches_target_tuple`) transiently showed the same class of artifact
immediately after worktree creation but resolved themselves once the worktree's git index had been
touched by this remediation's own commits (git's status comparison passes the working-tree content
through the autocrlf "clean" filter before diffing against the index, so it does not trip on the
CRLF conversion the way a raw-byte hash does).

This is not fixed here: it is a repository-wide git configuration interaction, unrelated to the
three Critical findings, and touching `core.autocrlf` or the frozen schema file would be out of
scope and risk the unrelated Wave 2D work this working tree also carries (`CLAUDE.md` § Protected
worktree).

## Full suite

**Stated baseline (main working tree, before this remediation):** `406 passed, 0 failed`.

**Isolated fixer worktree** (git-tracked files only -- the ~46 untracked Wave 2D test files present
in the main working tree are, correctly, absent from a linked worktree, since `git worktree add`
checks out only committed content):

| When | Collected | Passed | Failed |
|---|---|---|---|
| Baseline (fresh worktree, before any edit) | 360 | 357 | 3 (`test_evidence_schema_matches_the_contract_freeze_pin`, `test_worktree_matches_head_true_for_clean_tracked_path`, `test_frozen_binding_matches_target_tuple` -- all three the `core.autocrlf` artifact above, none touched by this remediation) |
| Phase-3 scope only (7 files REVIEW.md reviewed), after all 3 fixes | 119 | 118 | 1 (the same freeze-pin artifact) |
| Full worktree suite, after all 3 fixes | 375 | 374 | 1 (the same freeze-pin artifact) |

Net: +15 tests collected (the CR-01, CR-02, and CR-03 regression tests plus the extended
`test_pure_and_provider_normalizers_agree` parametrizations), 0 regressions in any file this
remediation did not touch, and the one remaining failure is the pre-existing, unrelated, environment
artifact documented above.

**Post fast-forward, in the main working tree** (true comparison against the stated 406 baseline,
including the untracked Wave 2D files, run with `./.venv/Scripts/python.exe` per `CLAUDE.md`'s
interpreter-binding rule, after the fixer's isolated worktree branch was fast-forwarded onto
`planning/aa4-d8-milestone` and removed):

```
421 passed in 7.22s
```

`406 + 15 = 421`: 0 failed, 0 regressions, and the `core.autocrlf` artifact documented above does
not reproduce here -- it is specific to a freshly checked-out linked worktree, and the main working
tree's own long-standing checkout was never affected by it. The unrelated Wave 2D modified/untracked
paths this working tree carries (`examples/pilot_request.json`,
`generated/wave2d/evaluator-expansion/*`, `scripts/Build-Wave2DPriority2RemainingBacklog.ps1`, and
others per `CLAUDE.md` § Protected worktree) were confirmed still present and untouched by
`git status --porcelain` immediately before this run.

## Scope discipline

WR-01, WR-02, WR-03, and IN-01 are unchanged: `git diff --stat` across every commit this remediation
made touches exactly `src/hayes_verify/aa4_real_evidence.py`,
`tests/test_aa4_real_evidence.py`, and `tests/test_aa4_real_evidence_checkpoint_record.py` -- no
other source or test file. `.planning/phases/03-real-evidence-acquisition/03-08-SUMMARY.md` was never
edited.

---

_Remediated: 2026-08-29T00:00:00Z_
_Fixer: Claude (gsd-code-fixer)_
