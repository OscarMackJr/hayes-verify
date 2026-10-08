---
phase: 36-collectors-evaluators-21-controls
plan: 08
tasks-covered: [1]
---

# Phase 36 Plan 08: Pre-gate confirmation Summary (Task 1 only)

Task 1 confirmed the D36-01 gate is ready and unperformed at K3; the executor stopped at Task 2.

## Task 1

- Ledger commit `c1a2fd64cb2a74e2df9f5b4c4c7deabf33dcf504`: `36-RED-OBSERVATIONS.md`, 22 added, 0 removed.
- N0 = 266; porcelain 266 after the commit (267 with this SUMMARY).
- Step 1: `554 passed in 170.47s (0:02:50)`.
- Verify tuple `(25, 'NOT_PERFORMED', True, True, False)`, exit 0.
- K = `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63` (count 1); T = `713d78b760332b01d89a466a11a31fb661044304`; K..T count 0.
- Frozen pathspec diff EXIT=0; S5 EXIT=0; conftest check 0; both ruling-record existence tests EXIT=1.

## Task 2

Not performed by the executor. The checkpoint is the orchestrator's.

## Deviations from Plan

None.

## Threat Flags

None.

## Task 2 -- Checkpoint Status

Written by the orchestrator after the ruling-record commit R. Statements labelled "orchestrator
inference" are the orchestrator's; everything else is a fact read from the record or from git.

**PERFORMED by the developer on 2026-10-08.** All 25 items were asked by the orchestrator's own
AskUserQuestion in the main session, in the seven calls `ASK_CALLS` pins, `multiSelect` false, each
with the pinned header, question, labels and descriptions printed from `tests/demo3_criteria_gate.py`.
No subagent asked, relayed, pre-filled or recorded any answer. No option was marked recommended.

**Ruling-record commit R:** `268fca792c965df699d1f0ba7608faec8b421757`, listing exactly
`.planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md`. Record sha256
`56ef7cf3d37c4c43cdab89e1188f57b3e3adbc59056411347e8d4184dcbb9cd8`, 28575 bytes, 0 CR bytes.
K is K3 `1e27cfa3ee64f31d2134df396e3d5bd64db1ea63`; immediately before R the count of commits from K
to the last tracking commit printed `0`, and `docs/demo3/CRITERIA_RULING_RECORD.json` did not exist.

**Selections as recorded (verbatim labels; the record is the authority, not this list):**
CRITERION_009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 039, 042, 079: each
"Admit as proposed". REVIEW_COUNT_010 "1". REVIEW_COUNT_039 "1". TAG_PATTERN_013 "refs/tags/*".
SAMPLE_SIZE_014 "5". LINK_MINIMUM_014 "1". READING_013 "Every entry". READING_014 "Every pull
request". READING_039 "Every environment". PATTERN_042 "checkov". No item was answered "Other"; no
free-text notes were given; no item is left unruled.

**Record checks after writing:** `checkpoint_state` PERFORMED; `asked_item_problems` `[]`; every
"Question as asked" equals the pinned question; `tests/test_demo3_criteria_gate.py` over the ruled
record: `16 passed in 53.45s`.

**Told to the developer before the items were asked** (facts measured at K3, no recommendation): the
pinned READING_014 sentence about an empty sample (an empty or short sample stops as insufficient
evidence and no comparison runs); SAMPLE_SIZE_014's "fewer than N" sentence (an unreadable node in a
short sample stops as malformed first); that inside control 014's sample a null, negative, boolean or
non-integer count refuses as malformed and that with the size unruled every node is in scope;
REVIEW_COUNT_039's counting of repeated entries and refusal of malformed ones; READING_013's "no
tag-target ruleset" sentence against a ruleset whose target is absent or not a string (PG2-IN-07);
and that controls 020, 021 and 079 refuse on any reply shape but the published one, with it
unverified whether real replies carry `files.security` (079) or `conditions` on the ruleset list
(013).

**How the record was written (disclosed).** The selections were written by a scratchpad script that
calls the gate helper's own `ruled_variant` (the code path its tests use) with the real date, refuses
a label that was not offered and refuses to rewrite an item already ruled. Call 1 was written
immediately after it was answered. The command writing call 2 was denied by the Claude Code auto-mode
classifier (reason given: Instruction Poisoning); the orchestrator did not retry or route around it,
stopped, and told the developer. The developer's typed instruction was "keep asking calls 3-7, record
afterwards". Calls 3 to 7 were then asked, and calls 2 to 7 were written in one run of the same
script after call 7; that run was not denied. Deviation from the plan's step 4: 21 items were written
after the last call, not after each call. Orchestrator inference: the denial fired on the act of
recording a ruling, as this repository has seen before, and not on any defect in the answers, which
are the direct results of the orchestrator's own AskUserQuestion calls.

**From R on the record is never edited** (CLAUDE.md, Never re-open a genuinely-performed checkpoint).
The ruled-criteria record is 36-09's, built by code from the record at R.
