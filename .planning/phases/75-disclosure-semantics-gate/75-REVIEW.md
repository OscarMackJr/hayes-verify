---
phase: 75-disclosure-semantics-gate
reviewed: 2026-12-07T04:49:05Z
depth: deep
files_reviewed: 8
files_reviewed_list:
  - tests/test_demo5_disclosure_record.py
  - tests/test_demo5_semantics_draft.py
  - tests/test_demo5_semantics_checkpoint.py
  - tests/suite_shards.json
  - tests/suite_estimates.json
  - .planning/phases/75-disclosure-semantics-gate/75-DISCLOSURE-v67-evidence-origin.md
  - .planning/phases/75-disclosure-semantics-gate/75-DRAFT-semantics-table.json
  - .planning/phases/75-disclosure-semantics-gate/75-CHECKPOINT-SEMANTICS-S1.md
findings:
  critical: 1
  warning: 8
  info: 10
  total: 19
status: issues_found
---

# Phase 75: Code Review Report

**Reviewed:** 2026-12-07T04:49:05Z
**Depth:** deep
**Files Reviewed:** 8
**Status:** issues_found

## Summary

I scoped the review to the explicit Phase 75 file list. For `tests/suite_shards.json` and
`tests/suite_estimates.json`, I read only the additions in `git diff caa2fcbca3 HEAD`. The three
`.planning` records were read as data that the tests check. I made no git-log fallback and ran no
pytest. Every finding marked "probe-confirmed" was reproduced by calling the phase's own pure
functions from `./.venv/Scripts/python.exe` against in-memory mutations. Nothing was written to the
tree except this file.

The committed state is currently correct. Sitting 1 adopts every cluster cleanly. The disclosure
inputs (manifest, `CONTROL_SLOTS`, `WORKFLOW_SLOTS`, evaluator module) are byte-identical between
the v6.7 close commit `a52080b2b5` and HEAD. The defects below are gates that report clean on states
they should reject. The most serious is in the closure gate. `ruled_rows` ignores sitting order, so
a later amendment or "Leave unruled" answer cannot revoke an earlier adoption. Several disclosure
and record checks also accept contradictory or free-form content that a reader would take as part
of the record.

## Critical Issues

### CR-01: A later amendment or "Leave unruled" never revokes an earlier adoption, so `ruled_rows` reports rows the developer re-opened as ruled

**File:** `tests/test_demo5_semantics_checkpoint.py:1052-1086` (with `sitting_problems` at `1017-1049`)
**Issue:** `ruled_rows` gathers every clean adoption from every record into one flat list and
ignores order. A row counts as ruled if any adoption, at any time, showed that exact row. Later
answers on the same cluster are never consulted. `sitting_problems` has the same gap: on an
amendment it sets `amended_at[base]` but never pops `adopted_at[base]`. Neither function reports
an outstanding amendment on a previously adopted cluster.

Probe-confirmed scenario, using the module's own fakes:
1. Sitting 1 adopts all clusters at draft D.
2. The draft is redrafted to E, changing only R003's reason.
3. Sitting 2 asks C2 at E, and the developer selects `All six as blocked`. Status is
   `amendment requested (unconfirmed)`.
4. The agent reverts the draft to D's content.

Results:
- `record_problems(two) == []`
- `sitting_problems([one, two]) == []`
- `ruled_rows(final, [one, two])[1] == []`

So R002 to R007 are reported ruled at their old categories, although the developer's latest answer
asks for every one of them to be `blocked`. The same happens when sitting 2's answer is
`Leave unruled`. This is the same class of failure as the CLAUDE.md § Human checkpoints rule: a
ruling the developer withdrew is still counted. The closure test
`test_every_draft_row_is_ruled_in_the_committed_sittings` would pass over that sequence.

**Fix:** Apply answers in sitting order, letting the latest answer per base cluster win. Re-derive
the status instead of trusting the recorded one (see IN-04). Refuse closure while any amendment is
outstanding:
```python
latest: dict[str, tuple[SectionAnswer, dict]] = {}
for text in records:  # records_in_order
    parsed = parse_record(text)
    draft = _draft_of(parsed, draft_at)
    if draft is None:
        continue
    for answer in _answers_of(parsed):
        if is_known_cluster(answer.cluster):
            latest[base_cluster(answer.cluster)] = (answer, draft)
adopted = [(base, draft) for base, (answer, draft) in latest.items() if answer.clean_adopt]
```
Also, in `sitting_problems`, call `adopted_at.pop(base, None)` whenever a later answer is not a
clean adopt. Add a load-bearing plant for the four-step sequence above.

## Warnings

### WR-01: The closure gate reads a hardcoded one-element list of sittings, so a later committed sitting is ignored

**File:** `tests/test_demo5_semantics_checkpoint.py:1534`
**Issue:** `COMMITTED_SITTINGS` is `(…S1.md,)`. Suppose a `75-CHECKPOINT-SEMANTICS-S2.md` is
committed (by `write_record`, which uses `RECORD_NAME_PATTERN`) that amends or un-rules a cluster.
Neither `test_the_committed_semantics_sittings_are_well_formed` nor
`test_every_draft_row_is_ruled_in_the_committed_sittings` reads it. The closure stays green on S1
alone, which compounds CR-01. Nothing checks that the tuple matches the records on disk or at HEAD.
**Fix:** Derive the list from HEAD. Run `git ls-tree --name-only HEAD -- <PHASE_REL>/`, filter it
with `75-CHECKPOINT-SEMANTICS-S(\d+)\.md`, sort by k, and assert the k values are `1..n`
contiguous. Alternatively, keep the tuple and assert it equals that derived list.

### WR-02: The v6.7 outcome column is unanchored for 039 and 042, so swapping PASS and FAIL passes

**File:** `tests/test_demo5_disclosure_record.py:56-61, 259-267`
**Issue:** Only three things constrain outcomes:
- the aggregate `EXPECTED_OUTCOME_COUNTS`, which is retyped;
- the Q7 phrase, which covers synthetic rows only;
- `RECORDED_REASONS`, which forces 030/033/052/062/075 to UNSUPPORTED.

That leaves 039 and 042 as the only free rows, and their outcomes can be swapped. Probe-confirmed:
setting `EMS-CTRL-039` to `FAIL` and `EMS-CTRL-042` to `PASS` in the record gives
`disclosure_problems(...) == []`. The dated disclosure could therefore state the wrong failing
control for a v6.7 run, and the test would stay green.
**Fix:** Pin each non-synthetic row's outcome to an in-repo source that is not the record itself.
For example, cite the v6.7 terminal/outcome record at `V67_CLOSE_COMMIT` if it lists per-control
outcomes. Failing that, add an explicit `EXPECTED_NON_SYNTHETIC_OUTCOMES` map with a docstring
naming where each value was measured, and add a swap plant to
`test_the_disclosure_check_is_load_bearing`.

### WR-03: A contradictory second row for a control is ignored if it does not match `ROW_PATTERN` exactly

**File:** `tests/test_demo5_disclosure_record.py:71-78, 188-197`
**Issue:** `record_rows` finds rows only through the strict `ROW_PATTERN`, and the duplicate check
runs only over matches. Probe-confirmed: inserting `| EMS-CTRL-009 | PASS | target fetched | S009 |`
(no hyphen) beside the real 009 row gives `disclosure_problems(...) == []`. A reader then sees two
contradictory origins for 009. The same applies to any row with an off-vocabulary outcome or an
extra column.
**Fix:** Collect every line matching `^\| EMS-CTRL-` first, then require each one to fullmatch
`ROW_PATTERN`:
```python
for line in record_text.splitlines():
    if line.startswith("| EMS-CTRL-") and not ROW_PATTERN.fullmatch(line):
        problems.append(f"malformed control row: {line!r}")
```

### WR-04: A v6.7 close marker is silently dropped from the byte-unchanged set when it stops being tracked

**File:** `tests/test_demo5_disclosure_record.py:121-123, 382`
**Issue:** `V67_MARKER_PATHSPECS` keeps only the markers tracked at HEAD, evaluated at import time.
The test asserts only that at least one marker remains. Today only
`.planning/v6.7-MILESTONE-AUDIT.md` is tracked (verified with `git ls-tree`). Suppose a later
milestone archive runs `git mv` on it to `.planning/milestones/v6.7-MILESTONE-AUDIT.md`. The moved
path becomes the only marker, the deletion of the original path is never diffed against
`V67_CLOSE_COMMIT`, and the "byte-unchanged" check passes on a changed v6.7 record set.
**Fix:** Filter by what was tracked at `V67_CLOSE_COMMIT`, not at HEAD. Use
`git ls-tree --name-only a52080b2b5… -- <marker>`. Then `v67_unchanged_problems` reports any marker
deleted or moved since the close.

### WR-05: The Gate-4 outcome pairing is retyped, so the completeness test misses a changed verdict map

**File:** `tests/test_demo5_semantics_draft.py:119-125, 218`
**Issue:** `GATE4_PAIRS` restates the pairing that `_outcome_for_verdict`
(`src/hayes_verify/demo3_control_evaluators.py:706-718`) returns. No test ties the two together.
Suppose the code changes `(FAIL, ARTIFACT_NOT_OBSERVED)` to
`(HUMAN_REVIEW_REQUIRED, ARTIFACT_NOT_OBSERVED)`. `vocabulary_clusters` still requires the
`FAIL/ARTIFACT_NOT_OBSERVED` key, the draft and the ruled table keep a key the code no longer
emits, and the real key is never required. That contradicts the module's D75-06 claim that
vocabulary is enumerated "from the imported code constants".
**Fix:** Derive the pairs by calling `_outcome_for_verdict` over
`(kinds.MATCH, kinds.MISMATCH, kinds.NOT_COMPARABLE) × (presence-only control, ordinary control)`.
Alternatively, assert that `GATE4_PAIRS` equals that derived set.

### WR-06: The "no skip leg" sweep does not detect `xfail`

**File:** `tests/test_demo5_disclosure_record.py:133, 295-298`
**Issue:** `SKIP_NAMES` is `{"skip", "skipif", "importorskip"}`. A
`@pytest.mark.xfail` decorator turns any failure of the disclosure tests into a non-failing
XFAIL, which fails open just like a skip. Probe-confirmed:
`foreign_read_problems("import pytest\n@pytest.mark.xfail\ndef test_x():\n    pass\n") == []`.
D75-02 says the test "has no skip leg", but this check does not enforce that.
**Fix:** Add `"xfail"` to `SKIP_NAMES`, and also consider `"exit"`. Add a planted-xfail case to
`test_the_disclosure_test_reads_only_in_repo_inputs`.

### WR-07: `derive_status` ignores the answer type, and rule T1 forbids recording a typed answer that equals a label

**File:** `tests/test_demo5_semantics_checkpoint.py:479-490, 857-859`
**Issue:** The module docstring (D75-12) says "any typed answer … gives amendment requested".
However, `derive_status("C1", "Adopt as drafted", None)` returns `adopted` whatever was typed. T1
then requires `answer_type == "option"` whenever the text equals a label. Probe-confirmed: a record
whose C1 answer was genuinely typed as `Adopt as drafted` (`answer_type: "typed"`) is refused with
`T1: C1 answer type 'typed'`. The only way to get it written is to relabel the answer as `option`.
So the grammar pushes the recorder to falsify the "Answer type (verbatim)" field, and the
fail-closed reading of typed answers is not implemented.
**Fix:** Pass `answer_type` into `derive_status` and return `STATUS_AMENDMENT` for any `typed`
answer. Change T1 to check only that `answer_type in ANSWER_TYPES`, and that `option` implies
`selected in labels`. Then require `clean_adopt` as now.

### WR-08: `suite_shards.json` adds about 45 tests to shard-1 but leaves its measured counts unchanged

**File:** `tests/suite_shards.json:6-16`
**Issue:** The Phase 75 diff adds four files to shard-1, but `"collected": 57` and
`"unsharded_collected": 9713` are unchanged while `"measured": true` still stands. The new files
add 7 + 24 + 11 + 2 = 44 collected items per `suite_estimates.json`, plus one deselected. The guard
`count_problems` (`tests/test_suite_shard_partition.py:181-195`) checks only the sum and an AST
floor. The shard-1 floor is 51, below 57 (computed with the module's own `ast_floor`), so the stale
figure passes. Separately, the diff also adds `tests/test_v67_outcome_record.py`, which is not a
Phase 75 file, without saying so.
**Fix:** Re-measure shard-1 and `unsharded_collected` on the next full-suite run. Alternatively,
set `"measured": false` until that run, so the manifest does not claim a measurement it lacks.
Record in the phase summary why `test_v67_outcome_record.py` joined this phase's diff.

## Info

### IN-01: `derive_origins` labels a control with no slots `target-fetched`

**File:** `tests/test_demo5_disclosure_record.py:178-180`
**Issue:** `fetched == len(slots)` is `0 == 0` for an empty slot tuple. Probe-confirmed:
`CONTROL_SLOTS["EMS-CTRL-999"] = ()` derives `target-fetched`, the most favourable label, from no
evidence at all. Test 1's pinned counts catch this today, but the pure function is wrong.
**Fix:** `if not slots: raise ValueError(f"control {control_id} has no slots")`.

### IN-02: The disclosure describes the v6.7 run but reads its inputs at HEAD

**File:** `tests/test_demo5_disclosure_record.py:307-312`
**Issue:** The manifest, `CONTROL_SLOTS` and `WORKFLOW_SLOTS` are read from the working tree and
current imports. They are unchanged since `a52080b2b5` (verified with `git diff --quiet`), but none
of the three is in `V67_PATHSPECS`. A future fixture or collector change would re-derive a
historical v6.7 fact from post-v6.7 code. Test 1 fails closed on count changes only.
**Fix:** Read the manifest blob at `V67_CLOSE_COMMIT`, or add the three source paths to the
byte-unchanged pathspecs.

### IN-03: The uncarriable and G1 checks pass Unicode line separators and C1 controls

**File:** `tests/test_demo5_semantics_checkpoint.py:493-504, 952-960`
**Issue:** U+2028, U+2029, U+0085 (NEL) and DEL/C1 controls are carried unescaped. Probe-confirmed:
notes such as `"first\u2028**Status:** adopted\u0085x"` pass every rule, and the record then has
195 `splitlines()` lines against 194 `split("\n")` lines. Editors and any `splitlines()` consumer
would show a fake `**Status:** adopted` line.
**Fix:** In `uncarriable` and `_rule_g1`, refuse any character with
`unicodedata.category(c) in {"Cc", "Zl", "Zp"}`, apart from LF before escaping.

### IN-04: Head and tail free text is unchecked, and `ruled_rows` trusts the recorded Status

**File:** `tests/test_demo5_semantics_checkpoint.py:667-687, 1002-1010`
**Issue:** Two probe-confirmed cases pass every rule, so agent prose can sit inside a ruling record:
- a line such as "The developer approved every cluster in advance." inserted in the head;
- a fake `## C9 -- …` section after `## Clusters not asked in this sitting`, which is parsed as
  tail.

Neither counts in `ruled_rows`. However, `_answers_of` takes the recorded `**Status:**` without
re-deriving it, so `ruled_rows` is only safe while U1 runs in a separate test.
**Fix:** Whitelist the exact head and tail line shapes. In `ruled_rows`, recompute the status with
`derive_status` at the cited questions commit, or skip records whose `record_problems` is non-empty.

### IN-05: `ANSWER_TYPES` is unused, and `build_record` accepts any answer type

**File:** `tests/test_demo5_semantics_checkpoint.py:258, 539-540`
**Issue:** The docstring says `build_record` refuses "before anything is built", but
`answer_type: "bogus"` builds. Probe-confirmed: only T1 catches it later, inside `write_record`.
**Fix:** In `_refuse_answers`, add `if entry["answer_type"] not in ANSWER_TYPES: raise RecordRefused(...)`.

### IN-06: Several checks have no load-bearing plant

**File:** `tests/test_demo5_disclosure_record.py:392-434`; `tests/test_demo5_semantics_checkpoint.py:1461-1509`
**Issue:**
- In the disclosure, no mutation exercises the Q7-phrase check, the outcome-count check, the
  rulings outcome line, the `RECORDED_REASONS` check or the duplicate-row check.
- In the record rules, each rule is planted on one branch only. Unplanted branches include H1's
  relay and unmarked phrases, D1's render sha, version and render-equality checks, Q1's heading
  check, V1's unknown-cluster check and N1's amendment line.
**Fix:** Add one plant per branch, asserting the specific problem prefix.

### IN-07: A draft row's axis and emission are not tied to its field

**File:** `tests/test_demo5_semantics_draft.py:339-342`
**Issue:** `axis` and `emission` are checked for membership only. A `terminal.*` row with
`axis: control_outcome`, or a PASS row marked `schema_only`, passes `draft_problems`.
**Fix:** Derive the expected axis from the field prefix. Require `emitted` for the
code-emitted outcomes and `open_pattern` for C8.

### IN-08: Rule M1 scans the developer's verbatim text

**File:** `tests/test_demo5_semantics_checkpoint.py:947-949`
**Issue:** A developer note that contains a marker word such as "agent pick" makes the record
unwritable. The verbatim answer cannot be carried, even though the marker rule targets agent
prose.
**Fix:** Run M1 over the record with the Selected and Notes values masked, or refuse such answers at
`_refuse_answers` with a named reason.

### IN-09: The draft renderer does not escape newlines or backticks

**File:** `tests/test_demo5_semantics_draft.py:438-447`
**Issue:** A reason containing `\n`, or a value containing a backtick, breaks the Markdown table.
The byte-equality test still passes because both sides use the same renderer.
**Fix:** Refuse `\n` and backticks in `_row_problems`, or escape them in `_cell` and `_code_cell`.

### IN-10: The foreign-read sweep matches only forward-slash drive roots

**File:** `tests/test_demo5_disclosure_record.py:132, 287-299`
**Issue:** `"C:/"` does not match `"C:\\temp\\v67-out"`. Probe-confirmed: this returns `[]`.
Nor does the sweep catch `Path.home()`, `os.environ` or `..` paths.
**Fix:** Add `"C:\\"`, plus a case-insensitive drive-letter regex `^[A-Za-z]:[\\/]`, to the needles.

---

_Reviewed: 2026-12-07T04:49:05Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
