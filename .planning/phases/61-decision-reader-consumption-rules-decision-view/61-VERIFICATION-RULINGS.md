# Phase 61 -- verification rulings (V61-01..02)

The orchestrator asked these two questions through its own `AskUserQuestion` in the main session on 2026-11-22,
after `61-VERIFICATION.md` (c47b7a38da) returned `human_needed`. They were asked in one call of two questions,
each `multiSelect` false, with no subagent between the questions and the answers. The option marked
"(Recommended)" is the orchestrator's recommendation. The questions, options and answers below are copied
exactly as the tool was given and returned them. Each ruling covers only what its question named.

## V61-01 -- The 61-14 decisions and T-61-181

**Question as asked:** V61-01 (Phase 61 verification, human item 1). Because review round 5 had no Critical or Warning, you were never asked about the gap plan 61-14 decisions. They are: the DR00 class name is read with type.__repr__ when the metaclass is not exactly type, and by an exact-str copy otherwise; three new tests; and the accepted threat T-61-181 (61-14-PLAN.md:544). The T-61-181 rationale says a colliding dict key's __eq__ runs 'once'. Review finding IN61R5-01 measured 5, 1001 and 100001 calls: the caller's own code sets the count, and every case still ends in a one-line DR00 refusal. What is your ruling?

**Header:** V61-01

**Options offered, in order:**
- `Ratify; record the bound (Recommended)` -- "Accept 61-14 as built. T-61-181 stays 'accept'. This ruling records that the rationale's 'once' is wrong: the count is chosen by the caller's code (measured 5/1001/100001) and always ends in a DR00 refusal. The plan file is not edited."
- `Ratify as built` -- "Accept 61-14 and T-61-181 as written, with no correction recorded."
- `Reopen with a gap plan` -- "Do not close Phase 61 yet. Plan a further gap closure that bounds or avoids the caller-code __eq__ path, followed by another review round."

**Option selected (verbatim):** "Ratify; record the bound (Recommended)"

**Free-text notes (verbatim):** none

## V61-02 -- The gap plans' agent recommendations

**Question as asked:** V61-02 (Phase 61 verification, human item 2). At R61E-02, R61E-03 and R61E-04 you were shown the agent recommendations from the gap plans with an offer to strike any, and you added no notes. The records say they 'remain unratified'. Examples: the eight pinned semantics flags, the $id pin, the 32-level depth bound, the ': ' header-key ban, the loader-path checks. One is looser than D61-05: the pure reader accepts any schema bytes that pass the reference walk (IN61R2-03). A '{}' schema with a record missing two facts is accepted. No decision comes out wrong, and load_inputs always reads the committed schema. What is your ruling?

**Header:** V61-02

**Options offered, in order:**
- `Ratify all as built (Recommended)` -- "All gap-plan agent recommendations become ratified. The schema bytes stay unpinned in the pure core, because load_inputs always supplies the committed schema."
- `Ratify all but the schema` -- "Ratify everything else. Open a gap plan that pins the schema bytes (blob or sha256) in the pure reader, followed by a review round."
- `Leave unratified, disclosed` -- "Close Phase 61 with these recorded as unratified agent recommendations, carried as debt into the milestone audit."

**Option selected (verbatim):** "Ratify all as built (Recommended)"

**Free-text notes (verbatim):** none
