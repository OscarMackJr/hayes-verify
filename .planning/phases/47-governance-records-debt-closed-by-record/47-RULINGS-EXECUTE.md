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
