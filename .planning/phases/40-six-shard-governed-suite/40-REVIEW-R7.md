---
phase: 40-six-shard-governed-suite
reviewed: 2026-10-14T00:00:00Z
depth: standard
scope: "git diff 6f85b24298 1ea7599cfc (round 7: the 40-RULINGS-PASS1-VOID Q1/Q3 fix)"
files_reviewed: 2
files_reviewed_list:
  - scripts/suite_shard_tools.py
  - tests/test_suite_shard_six_tools.py
findings:
  critical: 0
  warning: 1
  info: 3
  total: 4
status: issues_found
---

# Phase 40: Code Review Report, round 7 (fix commit 1ea7599cfc)

**Reviewed:** 2026-10-14
**Depth:** standard, with in-memory probes and in-memory mutants
**Files Reviewed:** 2
**Status:** issues_found (0 Critical)

## Summary

The commit changes only the bodies of `_cmd_union_check` (`scripts/suite_shard_tools.py:611-614`)
and `_cmd_measure_record` (`:689-692`), plus one additive test block
(`tests/test_suite_shard_six_tools.py:961-1025`). `_read`, `_ids`, `_cmd_summarize`,
`_cmd_collect_check`, `parse_run_output` and `union_problems` are byte-unchanged. The commit adds
no top-level name to the tool. `git log 6f85b24298..1ea7599cfc` holds this one commit and touches
these two files only. That matches the routing in 40-RULINGS-PASS1-VOID ("Only in approved
nodes"). Run in memory at `1ea7599cfc`, `completeness_problems(*tree_facts(OPENING_COMMIT, 1ea7599cfc…), ITEMS, approved_items(R40))`
returns `[]`. `ruff check` passes on both files.

Results for the five checks requested:

1. **No UnicodeDecodeError; clean input parses the same as before.** All four reads (the
   collect-only whole and the run files in both commands) now decode with `errors="replace"`.
   The real void-pass sample `pass-1-void-memory/shard-6.txt` refuses under strict decoding at
   offset 36058 (`0xa7`). Decoded with replacement, it has three U+FFFD characters, all in
   traceback or source lines **before** the `short test summary info` header (0 after it).
   `parse_run_output` reads `{'failed': 29, 'passed': 1699, 'skipped': 1, 'error': 6}` and
   `2357.21` s, which matches the summary line in the ruling record. On ASCII input, strict and
   replace decoding give identical strings (checked on `collect-whole.txt`). The id extraction
   is the same expression as `_ids`.
2. **No fail-open from replacement.** Probes of `union_problems`:
   - A U+FFFD in an id's function part gives `id in shard 1 absent from the whole tree` and
     `id in no shard`.
   - A U+FFFD in the file part gives `run 1 refused: status line with an unparseable id`
     (`_ID_RE`).
   - A U+FFFD in the status word gives `final line counts 2 passed but 1 ids were read`.
   - A U+FFFD in the final line gives `no final summary line`.
   - A U+FFFD in a `FAILED … - <message>` tail still yields the correct id.
   - A U+FFFD on the whole side gives `id in no shard`.

   Python's maximal-subpart replacement never consumes a following `\n` or `\r\n`, so lines
   cannot merge. Probed with `\xe2\n`, `\xe2\x82\n`, `\xf0\x9f\n`, `\xc2\r\n`, `\xed\xa0\x80\n`
   and `\xff\xfe\n`: each kept the next `PASSED` line intact. Two distinct ids that collapse to
   one replaced string are caught by the final-line count cross-check. Every damage path fails
   closed.
3. **`output_sha256` still covers raw bytes.** Both hashes are over raw bytes: shard rows at
   `:718` (`raw` from `read_bytes`) and collect-only at `:732` (`read_bytes`).
4. **The new test pins the change.** Six in-memory mutants were each run against
   `test_union_check_and_measure_record_read_a_non_utf8_byte_in_a_traceback_line`, with no
   on-disk edit. The test fails on every one:
   - union whole strict
   - union runs strict
   - record whole strict
   - record runs strict
   - shard sha over decoded text
   - collect sha over decoded text

   The unmutated source passes.
5. **Nothing else changed.** Confirmed by the diff, as above.

No Critical finding. One Warning is outside the diff: the plan's own gates still read shard
outputs strictly.

## Warnings

### CR40R7-01: The 40-07 route command and Task verify one-liner still read shard outputs as strict UTF-8, so the byte this fix tolerates still stops the plan

**File:** `.planning/phases/40-six-shard-governed-suite/40-07-PLAN.md:197` and `:253` (outside the
commit; it bears on the frozen commit about to be made)

**Issue:** The route command at `:197` decides the plan's route by itself. It reads each shard
with `open(d+f'shard-{i+1}.txt',encoding='utf-8').read()`. The Task verify at `:253` reads the
same way and also uses strict `t['_ids']` for the whole file.

The two pass-1-void outputs that held `0xa7` are the expected trigger. If the restarted pass 1
writes such a byte again, this is what happens:

- `union-check` and `measure-record` now succeed.
- The route command raises `UnicodeDecodeError` and exits 1 with a traceback. Under `:211-215`
  that is "a stop for the developer".
- The Task verify fails.

This fails closed, so nothing passes wrongly. But the fix does not deliver what Q1 selected:
"the run is parsed". The only parts the ruling leaves strict are per-shard `summarize` and its
disclosed fallback. It does not name the route command or the Task verify.

**Fix:** Before the new frozen commit, take this to the developer rather than editing plan text
unasked. The options are:

- (a) Change both one-liners to read shards as
  `open(p,'rb').read().decode('utf-8','replace')` and to build the whole id list the same way.
  Ids, statuses and seconds are unchanged on clean input; see check 1.
- (b) Record that a bad byte reaching the route command is a developer stop, and say so in the
  summary.

Either way, state it before pass 1 starts, not after it stops.

## Info

### CR40R7-02: measure-record reads the collect-only file twice, once to parse and once to hash

**File:** `scripts/suite_shard_tools.py:689` and `:732`

**Issue:** `whole` is parsed from one `read_bytes()` call. `collect_only.output_sha256` hashes a
second `read_bytes()` call. If the file changed between the two reads, the recorded hash would not
be of the bytes that were counted. The shard rows avoid this by reading once into `raws`. This was
already true before the commit (`_ids` followed by `read_bytes`), and there is no practical
attacker. **Fix:** Read once into `whole_raw`, and decode and hash that same value.

### CR40R7-03: The new test plants the byte only above the short-summary block, and nothing pins fail-closed on a damaged id

**File:** `tests/test_suite_shard_six_tools.py:967-975`

**Issue:** `_byte_plant` puts the line at the top of each file, outside the `-rA` block. In real
pytest output, a non-UTF-8 byte can also appear in a `FAILED <id> - <message>` tail inside that
block. The probes above show that case parses correctly, and that a U+FFFD inside an id fails
closed. No test pins either behaviour. **Fix:** Add an additive test along these lines:

- One planted run with the byte in a `FAILED … - ` tail. The union output should equal the clean
  case.
- One planted run with the byte inside an id. It should give `PROBLEMS` > 0 and exit 1.

### CR40R7-04: collect-check stays strict, and the decode expression is now duplicated

**File:** `scripts/suite_shard_tools.py:596-608`, `:612-613`, `:689-690`

**Issue:** `_cmd_collect_check` still uses strict `_ids`, as Q3 routes. A non-UTF-8 byte in
`collect-whole.txt` would therefore stop the run at collect-check before union-check could
tolerate it. Collect-only output is pytest-generated id text, so the risk is low. The rule
"decode with replacement, keep `::` lines" now exists twice, inline, alongside `_ids`. That is
the cost of the ruling's no-new-top-level-name constraint. **Fix:** None required. Disclose in
`40-07-SUMMARY.md` that collect-check stays strict.

---

Probe and mutant scripts (scratch, untracked):
`C:/temp/standars/hayes-verify-run40-outputs/review-r7/probe.py` and `mutants.py`. The sample
`pass-1-void-memory/shard-6.txt` was only read. No pytest process was started.

_Reviewed: 2026-10-14_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
