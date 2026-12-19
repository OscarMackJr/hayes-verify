# Phase 92 — D92-06 ruling sitting

**Held:** 2026-12-19, during `/gsd-plan-phase 92`, after research (`92-RESEARCH.md`, commit 987d2c8e3d) and before
planning.
**Asked by:** the orchestrator, using its own AskUserQuestion, one question per item (D92-06).
**Answered by:** the developer. The questions, the options offered and the selections are quoted verbatim below.
Nothing in this record was ruled by an agent. Each ruling closes only the item its question names.

The research proposed ACCEPT for one item, CR91-IN-05. It also raised three scope questions: D92-02 regen,
CR90-IN-01 exemption and CR89-IN-06 exit code. Each of the four was asked.

---

### R92-S1 — CR91-IN-05

**Question:** "Phase 92 sitting, item CR91-IN-05: for a hand-planted invalid approval.json, the Authorization link leads to a bare coded 409 refusal page with no links (demo6_console_server.py _review_or_refuse). Research proposes ACCEPT: only a hand-planted file reaches it, it fails closed with a coded 409, and a fix would collide with the plain-refusal page test (test_demo6_console_pages.py:289). How do you rule?"

**Options offered:**
- "Accept (Recommended)": "Record CR91-IN-05 as an accepted residual. No code change."
- "Fix it": "Give the _review_or_refuse refusal page links. This means editing the pages test expectation and adding a plan."

**Selected:** "Accept (Recommended)"

**Effect:** CR91-IN-05 is an accepted residual, with no code change.

---

### R92-S2 — D92-02 regen-governance edit

**Question:** "Phase 92 sitting, D92-02 scope: editing tests/test_run_service_crash_matrix.py (adding the demo6_console reach to TRACKED_SRC_ENTRY_REACH) turns tests/test_ems_v2_output_regen.py red, because the crash matrix is a byte-pinned candidate path. Making it green needs a second governance edit: a POST_69_CHAIN admission row in test_ems_v2_output_regen.py, a RULING_FILES entry, and an R92-02 ruling heading committed first. Does your D92-02 ruling cover that edit?"

**Options offered:**
- "Authorise it (Recommended)": "Add the POST_69_CHAIN row, the RULING_FILES entry and the R92-02 heading. The crash node and the regen test both end green."
- "Decline": "Do not edit the crash matrix. The crash-matrix node stays red and R91-E03 keeps standing."

**Selected:** "Authorise it (Recommended)"

**Effect:** The D92-02 work includes the `POST_69_CHAIN` admission row, the `RULING_FILES` entry and an `R92-02`
ruling heading. The heading is committed before the crash-matrix edit commit, and that commit's subject names
`R92-02`.

---

### R92-S3 — CR90-IN-01 exemptions

**Question:** "Phase 92 sitting, item CR90-IN-01: the fix makes the RCBND-03 forbidden-reach needles case-insensitive and adds a 'consumed' needle. That flags read_consumed_ids (demo6_console.py:607, the D88-09 spent-id read) and 5 constants in demo6_console_views.py, so six exact-pair exemptions are needed. This widens the exemption set that R90-P2 ruled to be exactly read_consumption. How do you rule?"

**Options offered:**
- "Fix with exemptions (Recommended)": "Add the six exact-pair exemptions, including read_consumed_ids, and disclose the widening of R90-P2. The sweep gets the load-bearing plants."
- "Accept instead": "Leave the needles as they are and record CR90-IN-01 as an accepted residual."

**Selected:** "Fix with exemptions (Recommended)"

**Effect:** CR90-IN-01 is a FIX, with six exact-pair exemptions including `("consumed", "read_consumed_ids")`. The
widening of the R90-P2 exemption set is disclosed in the disposition table.

---

### R92-S4 — CR89-IN-06 exit code

**Question:** "Phase 92 sitting, item CR89-IN-06 (Ctrl-C during a start kills the run thread, and the process exits 0): research proposes a _ConsoleServer subclass with daemon_threads=False, which also carries the CR89-IN-05 fix allow_reuse_address=False. That way Ctrl-C waits for an in-flight run to finish. What about the exit code after Ctrl-C?"

**Options offered:**
- "Fix, keep exit 0 (Recommended)": "Fix the threading and the bind. The exit code stays 0, and the unfixed exit-code part is disclosed as a partial fix."
- "Fix, non-zero if run held": "Also return non-zero when Ctrl-C arrives while a start holds the lock, and 0 otherwise. This reuses an existing code, because new exit constants are banned."
- "Accept IN-06": "Fix only CR89-IN-05 (allow_reuse_address=False) and record CR89-IN-06 as an accepted residual."

**Selected:** "Fix, keep exit 0 (Recommended)"

**Effect:** CR89-IN-05 and CR89-IN-06 are fixed by one `_ConsoleServer` subclass (`daemon_threads = False`,
`allow_reuse_address = False`). The exit code after Ctrl-C stays 0. The exit-code part of CR89-IN-06 is not fixed,
and it is disclosed as a partial fix.

---

## Outcome of D92-06

The 15 console Info items now stand as follows:
- 14 FIX: every item except CR91-IN-05. CR89-IN-06 is a partial fix, as ruled in R92-S4.
- 1 accepted: CR91-IN-05, under R92-S1.

No item is left unruled.
