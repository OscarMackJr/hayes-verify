**Agent-written. Recommendations only; this packet rules on nothing.**

# Phase 86 sitting packet (plan 86-01, D86-01, D86-10)

This packet is written before the Phase 86 disposition sitting and committed with the read-only sitting check
`86-SITTING-CHECK.py.txt` (SIT86), before any question is asked (D86-01). It holds 13 entries: the 12 items of R85-C1
(CR85-IN-03..08 from 85-REVIEW.md as P86-01..06, CR85G-IN-01..06 from 85-REVIEW-GAPS.md as P86-07..12) and one extra
ask, CHECK83-PIN, as P86-13 (D86-10). The sitting asks one question per entry, at most 4 per `AskUserQuestion` call,
multiSelect false, in P86 order (a planner pick, not a ruling). Each entry gives one line of evidence measured at HEAD.
Every "(Recommended)" mark is the recommendation of plan 86-01 and is never recorded as a ruling; each entry is ruled
only by the developer's own selection at the sitting (plan 86-02). A partial ruling closes only the entries it names.
P86-13 is an extra ask about table placement only: it asks where R84-16 appears in the v7.2 table and does not reopen
R84-16, which stays the record of its disposition. Each row's Fix option names one backticked RED-first test or plant,
repeated on its `ROUTE 2` line; names marked (proposed) do not exist at HEAD (collision check: ten new test names
`HITS 0`, the P86-04 plant label `HITS 0`); P86-11 names the existing enclosing test (`HITS 1`), and its fix edits an
existing assertion line, which D86-02 makes a STOP put back to the developer before any change. Accept 12 is the
minimum-change alternative; fixing the precheck's four warnings in Phase 85 produced six new Info items. The four Fix
recommendations (P86-07, 08, 09, 12) all sit in `scripts/suite_precheck.py`.

Re-measure basis: HEAD 8e340fca6e0e962d7f788b18a0e80548dde97a9a

Evidence commands (read-only): `grep -nF` for each entry's anchor; `./.venv/Scripts/python.exe -m ruff format --check
--diff scripts/suite_precheck.py` (exit 1, one hunk, `1 file would be reformatted`); the shard figures of the three
test files from `tests/suite_shards.json`; `git grep -c "def <name>(" -- tests` for each proposed test name;
`git log 6fa6906005..HEAD -- scripts tests` prints nothing.

## Errata

- Porcelain count: plan 86-01 section Fixed values gives the planner figure 267 (measured at 2c40deae2d, with the then
  untracked 86-PATTERNS.md). The figure measured for this packet is 266 (N0), after 86-PATTERNS.md was committed;
  86-CONTEXT.md and 86-RESEARCH.md both give 266, which agrees.
- P86-01 row count: plan 86-01 as committed at ae4d23aadd pre-registered "six of the seven" rows. The measured figure
  is seven of the eight non-clean PRECHECK["main"] rows; the plan clause was corrected at 8e340fca6e.
- 86-RESEARCH.md cites `:316-328` for the LOAD_BEARING_CASES rows. The measured span is `:316` for the opening line
  and `:317-329` for its 13 rows. 86-CONTEXT.md and 86-RESEARCH.md are not edited.

## Entries

### P86-01 -- CR85-IN-03
- HEADER: CR85-IN-03
- GROUP: REVIEW
- SOURCE: 85-REVIEW.md CR85-IN-03
- EVIDENCE: tests/test_suite_precheck_scripts.py:311 defines _main_always_ok and :316 opens LOAD_BEARING_CASES (13 rows, :317-329); seven of the eight non-clean PRECHECK["main"] rows disarm with _main_always_ok; only venv-own (:322) uses _main_without_own_pids, so the rows do not disarm a single input each
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-01 CR85-IN-03: tests/test_suite_precheck_scripts.py:311 defines _main_always_ok and :316 opens LOAD_BEARING_CASES (13 rows, :317-329); seven of the eight non-clean PRECHECK["main"] rows disarm with _main_always_ok; only venv-own (:322) uses _main_without_own_pids, so the rows do not disarm a single input each. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_every_load_bearing_row_disarms_a_single_input` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; each LOAD_BEARING_CASES row disarms only its own input. Additive only.
- ROUTE 2: 86 || `test_every_load_bearing_row_disarms_a_single_input`
- RECOMMENDED: 1 -- the behaviour legs are sound and 85-09 added single-input disarms for five gap rows; the item is test naming

### P86-02 -- CR85-IN-04
- HEADER: CR85-IN-04
- GROUP: REVIEW
- SOURCE: 85-REVIEW.md CR85-IN-04
- EVIDENCE: scripts/suite_dangling_walk.py:32 calls os.walk(top) with the default onerror=None, so a directory that cannot be listed is skipped silently and its dangling links are not counted
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-02 CR85-IN-04: scripts/suite_dangling_walk.py:32 calls os.walk(top) with the default onerror=None, so a directory that cannot be listed is skipped silently and its dangling links are not counted. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_the_dangling_walk_fails_closed_on_an_unlistable_directory` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the walk passes an onerror handler that makes the script fail non-zero. Additive only.
- ROUTE 2: 86 || `test_the_dangling_walk_fails_closed_on_an_unlistable_directory`
- RECOMMENDED: 1 -- unreproduced in 85-REVIEW.md; the walk runs under .pytest-temp, which the suite itself creates

### P86-03 -- CR85-IN-05
- HEADER: CR85-IN-05
- GROUP: REVIEW
- SOURCE: 85-REVIEW.md CR85-IN-05
- EVIDENCE: scripts/suite_precheck.py:99 sets the own-process set to {os.getpid(), os.getppid()} when own_pids is None; a wrapper process between bash and the script is not in that set, so its venv python line would be counted
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-03 CR85-IN-05: scripts/suite_precheck.py:99 sets the own-process set to {os.getpid(), os.getppid()} when own_pids is None; a wrapper process between bash and the script is not in that set, so its venv python line would be counted. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_a_wrapper_launched_precheck_does_not_count_its_parent_shell` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the own-process set covers the documented launcher chain. Additive only.
- ROUTE 2: 86 || `test_a_wrapper_launched_precheck_does_not_count_its_parent_shell`
- RECOMMENDED: 1 -- unreproduced in 85-REVIEW.md; the documented launch is the venv launcher, which the set covers, and an extra count fails closed

### P86-04 -- CR85-IN-06
- HEADER: CR85-IN-06
- GROUP: REVIEW
- SOURCE: 85-REVIEW.md CR85-IN-06
- EVIDENCE: .planning/v7.2-RECORD-DEBT-CHECK.py.txt:452 runs the --rev loop for path in (record, sitting) with no option-shaped-path guard, where SIT84 refuses a leading dash; main cannot reach that loop with such a path today
- COST: the fix is a --self-test plant in .planning/v7.2-RECORD-DEBT-CHECK.py.txt, so it adds no test node and shard-1 (collected 377, unsharded 10072) is unchanged; no new module or test file, so CLGOV-01 and D5GOV-01 are not added (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-04 CR85-IN-06: .planning/v7.2-RECORD-DEBT-CHECK.py.txt:452 runs the --rev loop for path in (record, sitting) with no option-shaped-path guard, where SIT84 refuses a leading dash; main cannot reach that loop with such a path today. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `option-shaped sitting path is refused` (proposed) in .planning/v7.2-RECORD-DEBT-CHECK.py.txt (a --self-test plant, the D85-02 checker form), RED first by AssertionError; an option-shaped record or sitting path is refused, as SIT84 does. Additive only.
- ROUTE 2: 86 || `option-shaped sitting path is refused`
- RECOMMENDED: 1 -- main cannot reach the loop with an option-shaped path today

### P86-05 -- CR85-IN-07
- HEADER: CR85-IN-07
- GROUP: REVIEW
- SOURCE: 85-REVIEW.md CR85-IN-07
- EVIDENCE: tests/test_planning_record_frontmatter.py:82 defines CITED_TOKEN with [0-9a-fA-F]{7,40}, which also matches 7-digit decimal numbers and 7-letter hex words; a false match fails closed
- COST: shard-1 holds tests/test_planning_record_frontmatter.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-05 CR85-IN-07: tests/test_planning_record_frontmatter.py:82 defines CITED_TOKEN with [0-9a-fA-F]{7,40}, which also matches 7-digit decimal numbers and 7-letter hex words; a false match fails closed. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_a_decimal_or_all_letter_word_is_not_a_cited_commit` (proposed) in tests/test_planning_record_frontmatter.py, RED first by AssertionError; CITED_TOKEN requires a digit and a hex letter. Additive only.
- ROUTE 2: 86 || `test_a_decimal_or_all_letter_word_is_not_a_cited_commit`
- RECOMMENDED: 1 -- unreproduced in 85-REVIEW.md, and a false match fails closed

### P86-06 -- CR85-IN-08
- HEADER: CR85-IN-08
- GROUP: REVIEW
- SOURCE: 85-REVIEW.md CR85-IN-08
- EVIDENCE: tests/test_suite_precheck_scripts.py:123 calls pytest.skip(reason) in _dangling_link when the OS refuses a symlink, so every dangling-link leg skips; a SKIPPED outside known_skips is already a classifier finding
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-06 CR85-IN-08: tests/test_suite_precheck_scripts.py:123 calls pytest.skip(reason) in _dangling_link when the OS refuses a symlink, so every dangling-link leg skips; a SKIPPED outside known_skips is already a classifier finding. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_the_dangling_link_helper_never_skips` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; _dangling_link fails instead of skipping. Additive only.
- ROUTE 2: 86 || `test_the_dangling_link_helper_never_skips`
- RECOMMENDED: 1 -- an unexpected SKIPPED is already a classifier finding in the governed suite

### P86-07 -- CR85G-IN-01
- HEADER: CR85G-IN-01
- GROUP: GAPS
- SOURCE: 85-REVIEW-GAPS.md CR85G-IN-01
- EVIDENCE: scripts/suite_precheck.py:56 calls subprocess.run with capture_output=True, text=True and no encoding, so output cp1252 cannot decode leaves stdout None and escapes as a traceback with no PRECHECK_FAIL line (reproduced)
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-07 CR85G-IN-01: scripts/suite_precheck.py:56 calls subprocess.run with capture_output=True, text=True and no encoding, so output cp1252 cannot decode leaves stdout None and escapes as a traceback with no PRECHECK_FAIL line (reproduced). Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 (Recommended) || Phase 86 fix plan, before the freeze (D86-02): `test_a_non_utf8_git_output_prints_a_precheck_fail_line` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the git call decodes UTF-8 with replacement, so the failure path prints PRECHECK_FAIL. Additive only.
- ROUTE 2: 86 || `test_a_non_utf8_git_output_prints_a_precheck_fail_line`
- RECOMMENDED: 2 -- reproduced, and it breaks the failure contract the Phase 85 fix was written to keep

### P86-08 -- CR85G-IN-02
- HEADER: CR85G-IN-02
- GROUP: GAPS
- SOURCE: 85-REVIEW-GAPS.md CR85G-IN-02
- EVIDENCE: scripts/suite_precheck.py:51 defines ASCII_DIGITS = re.compile(r"[0-9]+") with no bound, so an N0 of more than 4300 digits passes it and int() then raises on Python 3.12, a crash with no PRECHECK_FAIL line (reproduced)
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-08 CR85G-IN-02: scripts/suite_precheck.py:51 defines ASCII_DIGITS = re.compile(r"[0-9]+") with no bound, so an N0 of more than 4300 digits passes it and int() then raises on Python 3.12, a crash with no PRECHECK_FAIL line (reproduced). Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 (Recommended) || Phase 86 fix plan, before the freeze (D86-02): `test_an_over_long_n0_prints_a_precheck_fail_line` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; ASCII_DIGITS is bounded to 1..9 digits. Additive only.
- ROUTE 2: 86 || `test_an_over_long_n0_prints_a_precheck_fail_line`
- RECOMMENDED: 2 -- reproduced, the IN-02 class the Phase 85 fix closed for its stated case only

### P86-09 -- CR85G-IN-03
- HEADER: CR85G-IN-03
- GROUP: GAPS
- SOURCE: 85-REVIEW-GAPS.md CR85G-IN-03
- EVIDENCE: scripts/suite_precheck.py:128 reads porcelain =len( with one missing space; ruff format --check --diff on that one file prints that hunk and 1 file would be reformatted (exit 1)
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-09 CR85G-IN-03: scripts/suite_precheck.py:128 reads porcelain =len( with one missing space; ruff format --check --diff on that one file prints that hunk and 1 file would be reformatted (exit 1). Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 (Recommended) || Phase 86 fix plan, before the freeze (D86-02): `test_suite_precheck_is_ruff_format_clean` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the one missing space is restored (read-only ruff format --check on that file). Additive only.
- ROUTE 2: 86 || `test_suite_precheck_is_ruff_format_clean`
- RECOMMENDED: 2 -- one byte, and it pairs with P86-07, 08 and 12 in the same file

### P86-10 -- CR85G-IN-04
- HEADER: CR85G-IN-04
- GROUP: GAPS
- SOURCE: 85-REVIEW-GAPS.md CR85G-IN-04
- EVIDENCE: tests/test_suite_precheck_scripts.py:459 gives the git-missing row the _main_always_ok disarm, which replaces the whole main, and the probe at :402 (traced = "Traceback" in ...) cannot fire because _guarded catches the exception first
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-10 CR85G-IN-04: tests/test_suite_precheck_scripts.py:459 gives the git-missing row the _main_always_ok disarm, which replaces the whole main, and the probe at :402 (traced = "Traceback" in ...) cannot fire because _guarded catches the exception first. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_the_git_missing_leg_detects_an_escaped_traceback` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the git-missing leg disarms only its own input and can see a traceback. Additive only.
- ROUTE 2: 86 || `test_the_git_missing_leg_detects_an_escaped_traceback`
- RECOMMENDED: 1 -- the behaviour leg itself is sound; the item is the strength of its disarm, the P86-01 class

### P86-11 -- CR85G-IN-05
- HEADER: CR85G-IN-05
- GROUP: GAPS
- SOURCE: 85-REVIEW-GAPS.md CR85G-IN-05
- EVIDENCE: tests/test_demo5_read_model.py:1613 sets control_raised = True inside test_the_missing_key_details_are_load_bearing (:1597); the flag records control not yet seen, the inverse of its name, and the assertion at :1623 duplicates the next one; the logic is correct
- COST: edits the existing test in tests/test_demo5_read_model.py (shard-1, collected 377, unsharded 10072) and adds no test node; no new module or test file, so CLGOV-01 and D5GOV-01 are not added (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-11 CR85G-IN-05: tests/test_demo5_read_model.py:1613 sets control_raised = True inside test_the_missing_key_details_are_load_bearing (:1597); the flag records control not yet seen, the inverse of its name, and the assertion at :1623 duplicates the next one; the logic is correct. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept (Recommended) || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 || Phase 86 fix plan, before the freeze (D86-02): `test_the_missing_key_details_are_load_bearing` (existing) in tests/test_demo5_read_model.py, RED first by AssertionError; rename control_raised; this edits the existing assertion line assert not control_raised, control_plant, which D86-02 makes a STOP put back to the developer before any change. Additive only.
- ROUTE 2: 86 || `test_the_missing_key_details_are_load_bearing`
- RECOMMENDED: 1 -- the logic is correct, and the fix edits an assertion line, which D86-02 makes a STOP

### P86-12 -- CR85G-IN-06
- HEADER: CR85G-IN-06
- GROUP: GAPS
- SOURCE: 85-REVIEW-GAPS.md CR85G-IN-06
- EVIDENCE: scripts/suite_precheck.py:49 defines USAGE = "usage: suite_precheck.py <frozen sha> <N0>"; the 40-hex rule is only in the docstring, so an abbreviated sha gets the bare usage line
- COST: shard-1 holds tests/test_suite_precheck_scripts.py (collected 377, unsharded 10072); a new test node changes both counts, so the fix plan does that arithmetic and re-runs tests/test_suite_shard_partition.py; a new module or test file would put CLGOV-01 and D5GOV-01 in its verify set (D86-02); no file pinned by tests/test_ems_v2_output_regen.py is touched
- QUESTION: Phase 86 sitting, P86-12 CR85G-IN-06: scripts/suite_precheck.py:49 defines USAGE = "usage: suite_precheck.py <frozen sha> <N0>"; the 40-hex rule is only in the docstring, so an abbreviated sha gets the bare usage line. Accept it as it stands, or fix it in Phase 86 before the freeze?
- OPTION 1: Accept || Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling.
- OPTION 2: Fix in Phase 86 (Recommended) || Phase 86 fix plan, before the freeze (D86-02): `test_an_abbreviated_sha_prints_the_forty_hex_rule` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; USAGE names the 40-hex rule. Additive only.
- ROUTE 2: 86 || `test_an_abbreviated_sha_prints_the_forty_hex_rule`
- RECOMMENDED: 2 -- one line, in the same file and fix commit as P86-07, 08 and 09

### P86-13 -- CHECK83-PIN
- HEADER: CHECK83-PIN
- GROUP: EXTRA
- SOURCE: 84-SITTING-RULINGS.md:248 R84-16; 86-CONTEXT.md D86-10
- EVIDENCE: R84-16 (84-SITTING-RULINGS.md) recorded the selection "Accept (Recommended)" for CHECK83-PIN; that ruling is not reopened here; CHECK83-PIN is outside the 62 rows, and the D86-10 EXTRA selection named only CR85-WR-01..04 and CR85-IN-01/02
- QUESTION: Phase 86 sitting, P86-13 CHECK83-PIN: R84-16 (84-SITTING-RULINGS.md) recorded the selection "Accept (Recommended)" for CHECK83-PIN; that ruling is not reopened here; CHECK83-PIN is outside the 62 rows, and the D86-10 EXTRA selection named only CR85-WR-01..04 and CR85-IN-01/02. Where does CHECK83-PIN appear in the v7.2 table?
- OPTION 1: Leave out (EXTRA 6) (Recommended) || CHECK83-PIN stays out of the v7.2 table; the check prints EXTRA 6; R84-16 stays the record of its disposition.
- OPTION 2: List in section D (EXTRA 7) || CHECK83-PIN is listed in section D as an ACCEPTED row citing R84-16; the check prints EXTRA 7.
- RECOMMENDED: 1 -- R84-16 is disposed in 84-SITTING-RULINGS.md and lies outside the 62 rows; the D86-10 EXTRA selection named only the six R85-E3 fixes
