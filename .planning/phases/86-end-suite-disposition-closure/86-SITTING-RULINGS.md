# Phase 86 disposition sitting -- developer rulings (D86-01)

The orchestrator asks every question in the main session through its own AskUserQuestion, at most four per call,
multiSelect false, with no delegated helper between question and answer. Each "(Recommended)" mark is the
recommendation of plan 86-01, never a ruling. Each question's options are its packet entry's (86-SITTING-PACKET.md at
C86-K 53d05ba9d8), in order. A partial ruling closes only the entries it names. P86-13 asks only where CHECK83-PIN
appears in the v7.2 table and does not reopen R84-16.

Note on P86-11 (86-REVIEW-SIT.md WR-03; route ruled "Ask as written (Recommended)"): its Fix option says it edits the
existing assertion line, which D86-02 makes a STOP put back to the developer, and then ends "Additive only."; the two
statements conflict, and the STOP statement governs.

## R86-01 -- CR85-IN-03 (header "CR85-IN-03")

**Packet row:** P86-01

**Question as asked:** Phase 86 sitting, P86-01 CR85-IN-03: tests/test_suite_precheck_scripts.py:311 defines _main_always_ok and :316 opens LOAD_BEARING_CASES (13 rows, :317-329); seven of the eight non-clean PRECHECK["main"] rows disarm with _main_always_ok; only venv-own (:322) uses _main_without_own_pids, so the rows do not disarm a single input each. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_every_load_bearing_row_disarms_a_single_input` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; each LOAD_BEARING_CASES row disarms only its own input. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-02 -- CR85-IN-04 (header "CR85-IN-04")

**Packet row:** P86-02

**Question as asked:** Phase 86 sitting, P86-02 CR85-IN-04: scripts/suite_dangling_walk.py:32 calls os.walk(top) with the default onerror=None, so a directory that cannot be listed is skipped silently and its dangling links are not counted. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_the_dangling_walk_fails_closed_on_an_unlistable_directory` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the walk passes an onerror handler that makes the script fail non-zero. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-03 -- CR85-IN-05 (header "CR85-IN-05")

**Packet row:** P86-03

**Question as asked:** Phase 86 sitting, P86-03 CR85-IN-05: scripts/suite_precheck.py:99 sets the own-process set to {os.getpid(), os.getppid()} when own_pids is None; a wrapper process between bash and the script is not in that set, so its venv python line would be counted. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_a_wrapper_launched_precheck_does_not_count_its_parent_shell` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the own-process set covers the documented launcher chain. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-04 -- CR85-IN-06 (header "CR85-IN-06")

**Packet row:** P86-04

**Question as asked:** Phase 86 sitting, P86-04 CR85-IN-06: .planning/v7.2-RECORD-DEBT-CHECK.py.txt:452 runs the --rev loop for path in (record, sitting) with no option-shaped-path guard, where SIT84 refuses a leading dash; main cannot reach that loop with such a path today. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `option-shaped sitting path is refused` (proposed) in .planning/v7.2-RECORD-DEBT-CHECK.py.txt (a --self-test plant, the D85-02 checker form), RED first by AssertionError; an option-shaped record or sitting path is refused, as SIT84 does. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-05 -- CR85-IN-07 (header "CR85-IN-07")

**Packet row:** P86-05

**Question as asked:** Phase 86 sitting, P86-05 CR85-IN-07: tests/test_planning_record_frontmatter.py:82 defines CITED_TOKEN with [0-9a-fA-F]{7,40}, which also matches 7-digit decimal numbers and 7-letter hex words; a false match fails closed. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_a_decimal_or_all_letter_word_is_not_a_cited_commit` (proposed) in tests/test_planning_record_frontmatter.py, RED first by AssertionError; CITED_TOKEN requires a digit and a hex letter. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-06 -- CR85-IN-08 (header "CR85-IN-08")

**Packet row:** P86-06

**Question as asked:** Phase 86 sitting, P86-06 CR85-IN-08: tests/test_suite_precheck_scripts.py:123 calls pytest.skip(reason) in _dangling_link when the OS refuses a symlink, so every dangling-link leg skips; a SKIPPED outside known_skips is already a classifier finding. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_the_dangling_link_helper_never_skips` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; _dangling_link fails instead of skipping. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-07 -- CR85G-IN-01 (header "CR85G-IN-01")

**Packet row:** P86-07

**Question as asked:** Phase 86 sitting, P86-07 CR85G-IN-01: scripts/suite_precheck.py:56 calls subprocess.run with capture_output=True, text=True and no encoding, so output cp1252 cannot decode leaves stdout None and escapes as a traceback with no PRECHECK_FAIL line (reproduced). Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86 (Recommended)` -- "Phase 86 fix plan, before the freeze (D86-02): `test_a_non_utf8_git_output_prints_a_precheck_fail_line` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the git call decodes UTF-8 with replacement, so the failure path prints PRECHECK_FAIL. Additive only."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-08 -- CR85G-IN-02 (header "CR85G-IN-02")

**Packet row:** P86-08

**Question as asked:** Phase 86 sitting, P86-08 CR85G-IN-02: scripts/suite_precheck.py:51 defines ASCII_DIGITS = re.compile(r"[0-9]+") with no bound, so an N0 of more than 4300 digits passes it and int() then raises on Python 3.12, a crash with no PRECHECK_FAIL line (reproduced). Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86 (Recommended)` -- "Phase 86 fix plan, before the freeze (D86-02): `test_an_over_long_n0_prints_a_precheck_fail_line` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; ASCII_DIGITS is bounded to 1..9 digits. Additive only."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-09 -- CR85G-IN-03 (header "CR85G-IN-03")

**Packet row:** P86-09

**Question as asked:** Phase 86 sitting, P86-09 CR85G-IN-03: scripts/suite_precheck.py:128 reads porcelain =len( with one missing space; ruff format --check --diff on that one file prints that hunk and 1 file would be reformatted (exit 1). Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86 (Recommended)` -- "Phase 86 fix plan, before the freeze (D86-02): `test_suite_precheck_is_ruff_format_clean` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the one missing space is restored (read-only ruff format --check on that file). Additive only."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-10 -- CR85G-IN-04 (header "CR85G-IN-04")

**Packet row:** P86-10

**Question as asked:** Phase 86 sitting, P86-10 CR85G-IN-04: tests/test_suite_precheck_scripts.py:459 gives the git-missing row the _main_always_ok disarm, which replaces the whole main, and the probe at :402 (traced = "Traceback" in ...) cannot fire because _guarded catches the exception first. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_the_git_missing_leg_detects_an_escaped_traceback` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; the git-missing leg disarms only its own input and can see a traceback. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-11 -- CR85G-IN-05 (header "CR85G-IN-05")

**Packet row:** P86-11

**Question as asked:** Phase 86 sitting, P86-11 CR85G-IN-05: tests/test_demo5_read_model.py:1613 sets control_raised = True inside test_the_missing_key_details_are_load_bearing (:1597); the flag records control not yet seen, the inverse of its name, and the assertion at :1623 duplicates the next one; the logic is correct. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept (Recommended)` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86` -- "Phase 86 fix plan, before the freeze (D86-02): `test_the_missing_key_details_are_load_bearing` (existing) in tests/test_demo5_read_model.py, RED first by AssertionError; rename control_raised; this edits the existing assertion line assert not control_raised, control_plant, which D86-02 makes a STOP put back to the developer before any change. Additive only."

**Selection (verbatim):** "Accept (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-12 -- CR85G-IN-06 (header "CR85G-IN-06")

**Packet row:** P86-12

**Question as asked:** Phase 86 sitting, P86-12 CR85G-IN-06: scripts/suite_precheck.py:49 defines USAGE = "usage: suite_precheck.py <frozen sha> <N0>"; the 40-hex rule is only in the docstring, so an abbreviated sha gets the bare usage line. Accept it as it stands, or fix it in Phase 86 before the freeze?

**Options offered, in order:**
- `Accept` -- "Disposed by this ruling: the item stays as measured at HEAD, no cited file is edited, and its section C row reads ACCEPTED citing this ruling."
- `Fix in Phase 86 (Recommended)` -- "Phase 86 fix plan, before the freeze (D86-02): `test_an_abbreviated_sha_prints_the_forty_hex_rule` (proposed) in tests/test_suite_precheck_scripts.py, RED first by AssertionError; USAGE names the 40-hex rule. Additive only."

**Selection (verbatim):** "Accept"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent

## R86-13 -- CHECK83-PIN (header "CHECK83-PIN")

**Packet row:** P86-13

**Question as asked:** Phase 86 sitting, P86-13 CHECK83-PIN: R84-16 (84-SITTING-RULINGS.md) recorded the selection "Accept (Recommended)" for CHECK83-PIN; that ruling is not reopened here; CHECK83-PIN is outside the 62 rows, and the D86-10 EXTRA selection named only CR85-WR-01..04 and CR85-IN-01/02. Where does CHECK83-PIN appear in the v7.2 table?

**Options offered, in order:**
- `Leave out (EXTRA 6) (Recommended)` -- "CHECK83-PIN stays out of the v7.2 table; the check prints EXTRA 6; R84-16 stays the record of its disposition."
- `List in section D (EXTRA 7)` -- "CHECK83-PIN is listed in section D as an ACCEPTED row citing R84-16; the check prints EXTRA 7."

**Selection (verbatim):** "Leave out (EXTRA 6) (Recommended)"

**Free-text notes (verbatim):** none

**Relay path:** orchestrator AskUserQuestion, main session, no subagent
