# Phase 40 — Developer rulings after the void pass-1 attempt (plan 40-07)

Asked 2026-10-14 by the orchestrator's own AskUserQuestion in the main session, in two calls,
after the first pass-1 attempt stopped. Every answer is an offered label. This record does not
edit, re-rule or re-verify `40-CHECKPOINT-SHARD-EDITS.md` (R40 `c9efeddc27`) or the earlier
Phase 40 ruling records.

## The stop, as found (orchestrator's record; outputs outside the repository)

- Frozen commit F `b6ee76ff922b62f274488aa54449d4b28c678a1f`, N0 266. The run gate printed
  `MISSING [] [] MANIFEST ['shard-1', 'shard-2', 'shard-3', 'shard-4', 'shard-5', 'shard-6'] False (True, True, True)`.
  Collect-only: whole 7224; shards 46, 1490, 1151, 1497, 1305, 1735; collect-check `PROBLEMS 0`.
- Shard-6 (the first in the registered order) ended with the summary line
  `29 failed, 1699 passed, 1 skipped, 6 errors in 2357.21s (0:39:17)`; Claude Code reported its
  background shell stopped for critical system memory pressure. Two failed ids are expected
  ones; 27 failed and 6 errors are not, dominated by `GitReadError: rev-parse --verify
  HEAD^{commit} failed` and envelopes read MALFORMED or UNREADABLE.
- `summarize` raised `UnicodeDecodeError`: the output holds the byte `0xa7` (a cp1252 section
  sign printed from a failing test's source) at offset 36058, and the tool reads outputs as strict
  UTF-8.
- No other shard was launched; the orchestrator re-ran nothing.

## Call 1

### Q1, header "UTF-8 read" (verbatim)

The shard tool reads run outputs as strict UTF-8 and crashed on a cp1252 byte that a failing test printed. It fails closed: summarize, union-check and measure-record refuse, nothing passes wrongly. The Phase 39 outputs, with only the expected failures, read fine. The fix touches _read or _cmd_summarize, which existed before the phase and are on no signed item. What do you rule?

Options offered:
1. "Fix: replace bad bytes (Recommended)": _read decodes UTF-8 with errors='replace', so an undecodable byte becomes U+FFFD and the run is parsed. Ids and summary lines are ASCII and unaffected. A planted test with a 0xa7 byte is added, then a short review round. The fix becomes a new frozen commit, and pass 1 restarts from there.
2. "Carry, restart as is": No code change. Restart at the same frozen commit b6ee76ff92. If a shard's output again holds a non-UTF-8 byte, summarize refuses and the work stops for you.
3. "Stop for now": Neither fix nor restart. The phase waits.

**Selection (verbatim):** "Fix: replace bad bytes (Recommended)"

Its placement is settled by Q3 below: the orchestrator found after the answer that the option's
location, `_read`, would make plan 40-08's completeness test fail, and asked where the fix goes.

### Q2, header "Restart" (verbatim)

How should the measurement restart, given that pass 1's shard-6 output (killed under memory pressure, 27 unexpected failures and 6 errors) must not be renamed, deleted or silently replaced?

Options offered:
1. "Fresh pass-1 dir (Recommended)": Keep the current outputs untouched, record the attempt as void (memory pressure) in 40-07-SUMMARY, and run a full new pass 1 in a new directory, pass-1, after moving the void attempt's directory name aside to pass-1-void-memory. Moving the name is the only change; the file bytes stay identical, checked by sha256. All seven collect-only runs and six shards run again from the start.
2. "You run the shards": I prepare each shard command. You run them with `!` in your own session, outside the memory-pressure reaper, and the outputs go into a new directory. I check and record them.
3. "Wait": Restart nothing until you say so, for example after freeing memory or restarting Claude Code with CLAUDE_CODE_DISABLE_BG_SHELL_PRESSURE_REAP=1.

**Selection (verbatim):** "Fresh pass-1 dir (Recommended)"

## Call 2

### Q3, header "Fix place" (verbatim)

Your 'Fix: replace bad bytes' ruling, placed in _read, would make plan 40-08's completeness test fail: _read is a node that existed before the phase and is on no signed item, and the signed list (ITEMS plus the R40 record) cannot be edited. Where should the fix go?

Options offered:
1. "Only in approved nodes (Recommended)": Leave _read and _cmd_summarize unchanged. _cmd_union_check and _cmd_measure_record (item E7a, approved) read the run files as bytes and decode with errors='replace'. union-check and the record then work on such output, and the completeness test stays green. Left as is: the per-shard 'summarize' step stays strict; if it refuses on a bad byte I read the summary line directly, and the refusal is disclosed in the summary.
2. "_read, plus a signed addendum": Fix _read as first ruled. Plan 40-08's completeness test also reads this new ruling record as a second signed list naming _read. That changes the test's design, which goes beyond your B1 answer, and needs its own review.
3. "Carry instead": Change no code. Restart at b6ee76ff92. A bad byte in an output is a stop for you.

**Selection (verbatim):** "Only in approved nodes (Recommended)"

## What it routes to (orchestrator's reading; the selections above are the authority)

- `_cmd_union_check` and `_cmd_measure_record` read run outputs as bytes and decode UTF-8 with
  `errors='replace'`; `_read`, `_cmd_summarize` and every other node that existed before the
  phase are unchanged; no new top-level name. A planted test with a `0xa7` byte; a short review
  round of the fix.
- The per-shard `summarize` stays strict; a refusal there on a bad byte is answered by reading
  the summary line directly, and is disclosed in `40-07-SUMMARY.md`.
- The void attempt's directory `pass-1` is renamed to `pass-1-void-memory` with every file's
  sha256 checked before and after; nothing in it is edited or deleted. It is recorded as void
  (memory pressure) in `40-07-SUMMARY.md` and is not a measured pass.
- A new frozen commit after the fix; a full new pass 1 in `pass-1`: the run gate, seven
  collect-only runs, six shards in the registered order.
