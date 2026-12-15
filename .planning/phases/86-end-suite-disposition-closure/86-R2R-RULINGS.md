---
phase: 86-end-suite-disposition-closure
ruled: 2026-12-15
---

# Phase 86 round-2 revision readings R86-P2-06..09 (86-R2R-RULINGS.md; named outside the REVIEW* and RUN-RULINGS record families)

The round-2 plan revision (iteration 1, plans 86-17..21 at sha256 8aeef665…, 1bc4f697…, eb42dcb8…, e8fda092…,
0bc185b7…) made four readings of its own. The developer ruled each one through AskUserQuestion on 2026-12-15, and
each selection is copied verbatim below. The orchestrator wrote only the questions and the options; it did not rule.
No round-2 plan is committed or dispatched yet. This file uses no `## R86-E..` heading.

## R86-P2-06 Scope of "pass 2" in Q-R2-A and R86-P2-03

Question as asked: "Your rulings Q-R2-A (\"A1 measured manifest after a pass 2\") and R86-P2-03 (\"A1 confirm run\")
say \"pass 2\". The reviser read that as only the D86-05 all-six pass 2. Under that reading, a D86-06 pass 2 that
re-runs only the touched shards leaves the manifest as it is, writes no C86-M commit, and the run record says \"not
applied (no pass 2)\" with the in-suite ceiling test as evidence. Which does \"pass 2\" mean?"

Options offered: "D86-05 all-six only (Recommended)"; "Any pass 2".

Selection: "D86-05 all-six only (Recommended)"

## R86-P2-07 The D86-03 estimates note after C86-M

Question as asked: "Under A1, commit C86-M restores tests/suite_estimates.json to its FROZEN1 bytes, so the old pass-2
wording \"the estimates cut removed it\" would be false at HEAD. The reviser rewrote the D86-03 estimates note in 86-19
and 86-21 to say the row reads 26 passed again after C86-M. Accept the rewording?"

Options offered: "Accept rewording (Recommended)"; "Reword differently".

Selection: "Accept rewording (Recommended)"

## R86-P2-08 Where the SHARD3-CEILING confirmation is recorded

Question as asked: "The SHARD3-CEILING confirmation required by R86-P2-03 has to be recorded in v7.2-DISPOSITION.md.
The reviser puts it in a second uncounted level-2 section, \"## Notes (R86-P2-03)\". This relies on an earlier
measurement that END72 ignores level-2 sections other than A to D; the plan checker is re-measuring that for this
heading now. Where should the confirmation go?"

Options offered: "Uncounted Notes section (Recommended)" ("Keep \"## Notes (R86-P2-03)\". If the checker finds END72
does not ignore it, I come back to you; nothing gets edited around it."); "Run record only".

Selection: "Uncounted Notes section (Recommended)"

Effect: if the iteration-2 plan check finds that END72 does not ignore this heading, the question goes back to the
developer. Nothing is edited around it.

## R86-P2-09 § E Route ruling cell texts

Question as asked: "Every § E row in v7.2-DISPOSITION.md now has a pre-registered Route ruling cell. For carried items
that were never routed, the cell cites the section that disclosed them: CR86-IN-01..08 and CR86S-IN-01..06 read
\"R86-STOP-01; 86-ROUTE-RULINGS.md § Not ruled\", P86-13-A1/A2/A4 read \"R86-R4-V04 (§ Not ruled)\", R2P-01 reads
\"R86-P2-05\", and the LIMIT-* rows cite their ruling's Effect paragraph. Accept these cell texts?"

Options offered: "Accept cell texts (Recommended)"; "Mark unruled as UNRULED".

Selection: "Accept cell texts (Recommended)"

## Not ruled

The iteration-2 plan check is still running. None of its findings is ruled here.
