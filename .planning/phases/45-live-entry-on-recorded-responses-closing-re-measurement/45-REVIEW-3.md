---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
reviewed: 2026-11-01T00:00:00Z
depth: deep
diff_base: c89ef03c78~1
commit_reviewed: c89ef03c78
finding_prefix: CR45R3-
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_retained.py
  - tests/test_run_service_retained_gaps_two.py
findings:
  critical: 0
  warning: 1
  info: 2
  total: 3
status: issues_found
---

# Phase 45: Code Review Report, round 3 (gap-closure commit c89ef03c78)

**Reviewed:** 2026-11-01
**Depth:** deep. The review covers `git diff c89ef03c78~1 c89ef03c78`, plus every caller of
`_replay_retained_matches`, `carries_retained_alias` and `verify_retained_set`.
**Files Reviewed:** 3. The `tests/suite_shards.json` (+1 path) and `tests/suite_estimates.json`
(+1 row) hunks were spot-checked.
**Status:** issues_found
**Finding prefix:** CR45R3-. `45-REVIEW.md` and `45-REVIEW-2.md` are untouched.

## Summary

All runs used the venv interpreter under `-p tests.aa4_suite_netblock`, one process at a time.
Scratch directory:
`C:/Users/OMack/AppData/Local/Temp/claude/C--temp-standars-hayes-verify/3d396b87-18f0-4c95-a4b4-f7f5187e47ac/scratchpad/review45/`.

**1. Round-2 probes re-run at HEAD.** Files `test_review45r2_probes.py` and
`test_review45r3_probes.py`, output `run7_r3.txt`.

| Round-2 finding | At HEAD | Closed? |
|---|---|---|
| CR45R2-C1 | `raised` and `publish`: the bound set gives `()`; another set, no set and an empty directory each give `('REPLAY_CORPUS_MISMATCH',)`. The committed parametrised test covers all four classes (`raised`, `publish`, `bound`, `interrupted`). | **Yes** |
| BLOCKED unguarded | The guard sits inside the non-BLOCKED chain, after `elif derived is not None` (`run_service_entry.py:1846`). `test_a_blocked_retained_replay_is_not_guarded` shows that an honest resume-drift replay with the changed set is `()`. | Yes, as designed (T-45-64) |
| CR45R2-W1 | `Retained`, `RETAINED`, `./`, `/`, backslash and a `supplied` alias are all refused before a run with exit 35. `//`, `/./` and `x/retained/` are also refused. | **Yes for the named variants.** See CR45R3-W1. |
| CR45R2-W2 | An empty-binding set is refused with `RETAINED_RESPONSE_UNBOUND`. | **Yes** |
| CR45R2-W3 | The malformed-set replay that raised `TypeError` now returns `('REPLAY_CORPUS_MISMATCH',)`. A fixture-only FAILED replay given a set also returns `CORPUS_MISMATCH`. | **Yes** |

A legitimate fixture-only FAILED replay with no set is unaffected. `_replay_retained_matches`
returns True when both the binding and the directory are None, and the fixture-only analogue
still gives `REPLAY_STOP_DIFFERS` with another fixture. W3 and W4 from round 1 still refuse.

**2. New fail-opens or tracebacks.**
- No new fail-open or traceback is reachable through `run`, `main` or `replay`.
- One Warning: the alias normaliser still misses spellings that the slot check accepts
  (CR45R3-W1).
- One Info: `RecursionError` is outside the new read-error conversion, but it cannot be reached
  through any entry point (CR45R3-I1).
- `_READ_ERRORS` hides nothing it should not. `RetainedSetRefusedError` derives from
  `RuntimeError`, not from any member of `_READ_ERRORS` (measured: `issubclass(...) == False`),
  so coded refusals pass through unchanged. The conversion only turns uncoded errors into a
  refusal (fail-closed).

**3. Counts.** All held:
- `RETAINED_CAUSE_CODES` is 14 (all distinct).
- `REPLAY_FINDING_CODES` is 13.
- There are 14 `globals()["_seal"](` sites.
- `git diff --name-status` shows only `A tests/test_run_service_retained_gaps_two.py`, plus `M`
  on the two suite json files. No existing test was edited.

**4. The new tests are not vacuous.** The three committed files pass: `36 passed in 13.11s`
(`run8_committed.txt`). Each `_is_load_bearing` test goes refused, then disarmed with a
different observable, then restored:

| Test | Disarm | Disarmed observable |
|---|---|---|
| `_source_names_retained` | the old literal prefix | SEALED `RETAINED_VARIANT_PACKAGE` |
| `_set_serves_a_record` | lambda returning True | the set verifies, `ZERO_SET_SHA256` |
| read-error conversion | `_READ_ERRORS = ()`, which is looked up at except time | `TypeError` |
| FAILED guard | `_replay_retained_matches` returns True | `()` for both the other set and the empty directory |
| null-binding guard | `_replay_retained_matches` returns True | `REPLAY_PACKAGE_UNREBUILDABLE` |

`test_a_blocked_retained_replay_is_not_guarded` is a negative-space test. It checks that the
honest replay is `()`. It then swaps `entry.lifecycle` for a namespace whose `BLOCKED` never
matches, which routes the BLOCKED run into the FAILED chain; the replay then becomes
`CORPUS_MISMATCH` and returns to `()` once restored. That proves the guard is reachable and
deliberately bypassed for BLOCKED, so the test is not vacuous.

## Warnings

### CR45R3-W1: The alias normaliser still misses spellings the slot check accepts; its docstring claims "any spelling"

**File:** `src/hayes_verify/run_service_retained.py:327-336`

**Issue:**

- `_source_names_retained` requires one `/`-segment to equal `"retained"` after `.lower()`.
- `demo3_fixture_run.source_slot_problems` only requires one segment to equal the slot id. It
  places no constraint on the other segments.
- So any segment that reads as "retained" but is not byte-equal after lowercasing passes the
  slot check and escapes the alias check.

The docstring says "in any spelling the slot check accepts", which is not true.

**Reproduction** (`test_review45r3_probes.py::test_alias_spellings`). Each case is a copy of
`<set>/materialised/manifest.json` with `fixture:retained/` replaced, run as a fixture-only run.
Each printed `slot_ok True flagged False SEALED`:

- `fixture: retained/` (leading space)
- `fixture:retained /` (trailing space)
- `fixture:retained./`
- `fixture:retained_/`
- `fixture:re-tained/`
- `fixture:retained\u200b/` (zero-width space)
- `fixture:ret\u0430ined/` (Cyrillic а)
- `fixture:retained%2F/`

As in CR45R2-W1:

- the packages are not byte-identical to the retained package, because the source string changes
  the corpus digest;
- no consumer reads the alias.

So this remains a Warning. It shows that a label blocklist cannot be complete.

**Fix:** Pick one. Either one is a behaviour change that needs a ruling, so carry it if it is not
ruled.

- **(a) Allowlist instead of blocklist.** Require every fixture `source` to match
  `fixture:[a-z0-9_.-]+(/[a-z0-9_.-]+)*`, which is ASCII, lowercase and has no whitespace. Then
  refuse when any segment, with `.`, `_` and `-` stripped, equals `retained`. That closes the
  whitespace, zero-width, homoglyph and `%2F` spellings and the separator-punctuation variants
  together.
- **(b) Accept the residual.** Narrow the docstring to the spellings actually covered, and record
  the residual as a threat row with `accept`. The control would then be stated as covering the
  literal and normalised alias, not any retained-looking label.

## Info

### CR45R3-I1: `RecursionError` is outside the CR45R2-W3 conversion in `verify_retained_set`

**File:** `src/hayes_verify/run_service_retained.py:611-620` (`verify_retained_set`), and
`_READ_ERRORS` at :145-152

**Issue:**

- Deeply nested JSON in `materialised/manifest.json` makes `verify_retained_set` raise
  `RecursionError`. Probe `test_deep_json_in_materialised_manifest_verify` printed
  `DEEP ESCAPED verify RecursionError`.
- The docstring says "An uncoded read error of a malformed set is `RETAINED_SET_UNREADABLE`".
- No entry point is exposed:
  - acceptance and `_retained_target_problem` catch the entry's `_READ_ERRORS`, which includes
    `RecursionError`;
  - `_run_opened` and `_verified_rebuild` catch `Exception`;
  - replay reaches stage 2 only after a digest match with an acceptance-verified set, or now
    returns `CORPUS_MISMATCH` (the probe's replay printed `('REPLAY_CORPUS_MISMATCH',)`).

**Fix:** Add `RecursionError` to the retained module's `_READ_ERRORS`, matching the entry's
tuple. This also closes CR45-I4 in this module.

### CR45R3-I2: A set supplied for a null binding is a mismatch on SEALED and FAILED replay, but not on BLOCKED

**File:** `src/hayes_verify/run_service_entry.py:1830-1846`

**Issue:** The W3 rule ("a set given for a null binding is `REPLAY_CORPUS_MISMATCH`") is enforced
by `_replay_retained_matches`. That function is consulted only on the SEALED and FAILED paths. A
BLOCKED replay of a fixture-only run, or of a retained run, with an arbitrary set still returns
`()`. This is consistent with T-45-64's BLOCKED carve-out, but the `replay` docstring states the
rule without that limit.

**Fix:** Add "(SEALED and FAILED only)" to the docstring sentence. Optionally, apply the
null-binding half to BLOCKED as well, since it cannot conflict with resume drift, where the
binding is non-null.

---

_Reviewed: 2026-11-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
