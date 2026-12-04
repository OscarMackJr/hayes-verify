# Phase 70 -- Plan-time rulings

**Recorded:** 2026-12-04, during `/gsd-plan-phase 70`, after research (`70-RESEARCH.md` § Open Questions 1-3 and
§ 6). The developer selected these through the orchestrator's own AskUserQuestion in the main session. No subagent
stood between question and answer. Every selection was the option marked "(Recommended)", and no free-text notes
were given. Each ruling covers only what its question named.

Open Question 4 (whether a blocked-cleanup leftover is named on every refusal path or only on the rename path) was
not asked. It is a plan-time agent pick. The plan must state its pick and mark it "agent pick (not a ruling)".

## R70-01 -- Seam scope

**Question (verbatim):** "Q1, seam scope. ROADMAP SC1 says .planning/v6.7-DISPATCH-RULE.md states which existing
files each of the 16 v6.7 requirements may edit. v6.6 instead appended one seam per phase, by ruling, before that
phase's first plan (D65-07). The seams for Phases 71-74 cannot be known until those phases are discussed. How should
the rule cover the other phases?"

**Selected:** "Phase 70 now, rest later (Recommended)". Option text: "Write Phase 70's real seam now. List
RDEBT/RREG/RPKG/RAMD/RRUN/RREC with 'seam to be appended verbatim by ruling before that phase's first plan'. The
rule file is append-only through a length+sha256 prefix pin."

## R70-02 -- CLAUDE.md in the dispatch check

**Question (verbatim):** "Q2, CLAUDE.md in the dispatch check. RGOV-01 never-edits 'the first 8091 bytes of
CLAUDE.md', but Phase 73 (RAMD-01) must append to CLAUDE.md. The v6.6 check refused any plan that listed CLAUDE.md at
all. How should the v6.7 check treat CLAUDE.md?"

**Selected:** "Per-seam refusal + byte pins (Recommended)". Option text: "CLAUDE.md is in no seam for Phases 70-72
and 74, so listing it there is refused as out of seam (with a negative control). The 8091-B prefix (sha256
0555b210…) is guarded by the v67 package test now and by Phase 73's append test later."

## R70-03 -- Frozen-by-record files

**Question (verbatim):** "Q3, frozen-by-record files. Research found that editing tests/v61_closing_gate.py or
tests/v61_closing_packet.py would change blob citations in the committed v6.1 and v6.2 packets (51-REVIEW-PACKET.md
cites the v61_closing_gate.py blob 101 times). The D70-01 re-pin avoids them: it edits only
test_v61_closing_gate.py, test_v62_closing_gate.py and test_v61_closing_packet.py, and in scratch all 8 tests went
green with the packet render byte-equal. Should the never-edited list also include tests/v61_closing_gate.py,
tests/v61_closing_packet.py, tests/v62_closing_gate.py, tests/v62_closing_packet.py and
tests/test_v62_closing_packet.py?"

**Selected:** "Add all five (Recommended)". Option text: "The check refuses any v6.7 plan that lists them. This
protects the committed v6.1/v6.2 records mechanically."

## R70-04 -- Phase 70 seam

**Question (verbatim):** "Q4, Phase 70 seam. Approve this seam for Phase 70? Existing files:
src/hayes_verify/riskmvp_fetch.py, tests/test_riskmvp_fetch.py, tests/test_v61_closing_gate.py,
tests/test_v62_closing_gate.py, tests/test_v61_closing_packet.py, tests/suite_shards.json. suite_shards.json is
included because a new test file must join shard 6 and raise the collected counts, as in the v6.6 precedent
ee72c4e294. New files: docs/v67_run_package/RUN_PACKAGE.md, WALKTHROUGH.md, CLAUDE_MD_AMENDMENT_DRAFT.md, and
tests/test_v67_run_package.py. The two .planning/v6.7-DISPATCH-* files are new .planning paths and need no seam
entry."

**Selected:** "Approve as drafted (Recommended)". Option text: "The planner writes exactly this seam into the rule
file."
