# Phase 47 -- developer rulings during execution

Each ruling below was asked through the orchestrator's own `AskUserQuestion` in the main session; no
subagent sat between any question and its answer. An option marked "(Recommended)" was the
orchestrator's recommendation; a selection of it is the developer's ruling.

## R47-01, header "Guard" (2026-11-04)

**Context.** The 47-01 executor stopped at Task 1 under template rule 13 (stop on a denial): the
PreToolUse guard hook denied the plan's own Task 1 verify one-liner with `DENIED: Never touch ../ems
from a command.`, because the one-liner contains the literal text `'../ems'` as a needle to search for
in `.planning/v6.1-DISPATCH-RULE.md`. Nothing ran; nothing was committed; the untracked, unverified
`.planning/v6.1-DISPATCH-RULE.md` was left in place.

**Question as asked:** Plan 47-01's verify one-liner contains the literal text '../ems' (checking that the new dispatch-rule file lists ../ems as forbidden). The guard hook denies any Bash command containing that string ('Never touch ../ems from a command'), even though the command only reads a markdown file and never touches the EMS tree. Task 3's check script also contains that text. How should 47-01 proceed?

**Options offered, in order:**

- `Checks run from script files (Recommended)` -- "Every check that needs the text goes in a scratchpad script file, and the Bash command names only the file. The guard still sees every command; nothing in the command names ../ems. The plan is amended by one note saying so."
- `Amend the checks' wording` -- "Amend 47-01 so no check searches for that literal: verify the 'Always forbidden' section by a different needle (for example the words 'sibling EMS tree'), and keep ../ems only in the record file's own text."
- `Stop Phase 47 here` -- "Leave 47-01 unexecuted and remove the uncommitted dispatch-rule file; you decide how to proceed later."

**Option selected (verbatim):** "Checks run from script files (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator, stated so it can be corrected:** the question named plan 47-01
only, so this ruling covers 47-01's checks only (47-02's commands contain no such literal). It does
not permit any command that reads, writes or runs anything in the sibling EMS tree; the check scripts
only search planning-file text for the string. Every other guard rule stands.

## R47-02, header "m5 leg" (2026-11-04)

**Context.** The 47-02 executor committed Task 1 (63ce485153) and stopped before Task 2 under template
rule 14: its read-only rehearsal showed that after Task 2's planned GC43-IN-08 row flip to
`FIXED IN 47 (D47-06)`, `47-DEBT-ALL-CHECK.py.txt --self-test` reads `SELF-TEST 4/5`, because leg m5
builds its baseline from the real record (`base, _ = run(record, ...)`, line 279), which will then
already contain the expected problem. The orchestrator confirmed the cause at lines 266-288 before
asking.

**Question as asked:** 47-02 stopped before Task 2. Its rehearsal shows that after the planned GC43-IN-08 row flip, 47-DEBT-ALL-CHECK.py.txt's own self-test drops to 4/5: leg m5 (line 279) builds its baseline from the real record, which will then already read FIXED, so m5 can never be caught. The plan requires SELF-TEST 5/5 after the edit. The fix touches a file not on 47-02's permitted list. How should 47-02 proceed?

**Options offered, in order:**

- `Permit the one-line fix (Recommended)` -- "Add 47-DEBT-ALL-CHECK.py.txt to 47-02's permitted paths for one change: m5's baseline is the record with GC43-IN-08 reset to OPEN/47 (replace_row), so m5 tests the FIXED rule whatever the real row says. Its SELF-TEST must read 5/5 both before and after Task 2's row flip."
- `Accept SELF-TEST 4/5` -- "Proceed with Task 2 unchanged; record SELF-TEST 4/5 after the flip as a known check defect, carried to the Phase 51 gate."
- `Don't flip the row` -- "Make the 43-VALIDATION.md fix but leave GC43-IN-08 as OPEN owner 47 in the record; the Phase 51 packet reports it fixed from 47-02-SUMMARY.md."

**Option selected (verbatim):** "Permit the one-line fix (Recommended)"

**Free-text notes (verbatim):** none

**Scope as read by the orchestrator, stated so it can be corrected:** one change to
`47-DEBT-ALL-CHECK.py.txt` only, limited to the m5 leg's baseline; no other line of the check and no
other file is added to 47-02's permitted paths.
