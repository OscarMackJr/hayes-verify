# Phase 63 -- Planning Rulings

**Recorded:** 2026-11-23, during `/gsd-plan-phase 63`, after the phase researcher returned (63-RESEARCH.md, committed
alone at `3065136012`) and before the planner was spawned.

**How asked.** Four questions in one `AskUserQuestion` call, then one more in a second call. The orchestrator asked
all of them itself in the main session. No subagent relayed any of them. The option marked "(Recommended)" was the
orchestrator's recommendation, and selecting it is the developer's ruling. R63-01..04 were asked because
63-CONTEXT.md "Open items the planner must put to the developer, not decide" names them (D63-02 leg-1 source, D63-03
per-test dispositions, outside-seam edits). R63-04 is the outside-seam stop that research found (63-RESEARCH.md,
"Dispatch-rule position", stop 3).

**Relation to earlier records.** R63-03 is a narrow exception to the v6.5 seam (REQUIREMENTS.md "Seam"; start rulings
Q2/Q7; `.planning/v6.5-DISPATCH-RULE.md`). It follows the R62-01 precedent. Nothing else in Q0-Q13, D62-01..05 or
D63-01..05 changes.

---

## R63-01 -- v1 bytes for the negative control

**Question as asked (verbatim):** "Phase 63 planning, R63-01 v1 bytes for the negative control (D63-02 leg 1): the test must show the real v1 records bytes (sha256 149c4187…, 13,711 bytes) are refused by the sha pin, without git at test time. After the swap, the only in-tree copy of those bytes is gone (research searched all 3,502 tracked files: the installed file is the only copy). WREC-01 says the v1 file's bytes stay recoverable 'from git history only' for the installed path. Where should leg 1 get the v1 bytes?"

**Options offered, in order:**

- `Fixture copy (Recommended)` -- "Commit a byte copy as docs/ems_v2/ems_v2_run_records_v1_negative_control.json in the swap commit. A test pins its sha 149c4187…, another asserts the installed path no longer holds those bytes, and the run service never reads it. You read WREC-01 'git history only' as covering the installed path, not a test fixture."
- `Git at test time` -- "Read the v1 bytes with git show at test time. This overrides D63-02's 'no git at test time' for this one test."
- `Stand-in bytes only` -- "No v1 copy. Leg 1 asserts that the sha constant 149c4187… is not the pin and is refused, using stand-in bytes. Weak: it does not test the real v1 bytes."

**Option selected (verbatim):** "Fixture copy (Recommended)"

**Free-text notes (verbatim):** none

---

## R63-02 -- Per-test disposition of the swap reds

**Question as asked (verbatim):** "Phase 63 planning, R63-02 per-test disposition of the swap reds (D63-03): the off-tree measurement found 106 nodes green today and red after the atomic swap. Each is named in 63-RESEARCH.md's drift table with cause and failing line. B (4 nodes) assert the v1 identity: applicability_pin x3 and entry_sources 'agrees_with_the_launcher_original'. H (4 nodes) are test_run_service_command nodes broken by the _changed_blob_bytes helper (see R63-03). The other 98 are digest/golden-driven (T/P/R/D/V/M/O): 11 in the seam files (entry 7, entry_sources 4) and 87 outside (crash_matrix 53, retained_* 19, resume 7, replay 3, command 3, duplicate 1, ledger 1). How are they disposed?"

**Options offered, in order:**

- `Fix B in 63, carry 98 (Recommended)` -- "The swap plan rewrites the 4 B nodes in the seam files as part of the binding change. The 98 digest-driven nodes are carried red, each listed by name, to the Phase 64 per-file checkpoint. No golden or digest constant is edited in 63. H follows R63-03."
- `Fix B + in-seam 11 in 63` -- "Also regenerate the 11 in-seam digest/golden expectations (entry, entry_sources) in 63 with before/after shown. Carry only the 87 out-of-seam nodes."
- `Ask me file by file` -- "The plan puts each of the 14 files to you separately before the swap plan runs."

**Option selected (verbatim):** "Fix B in 63, carry 98 (Recommended)"

**Free-text notes (verbatim):** none

**Scope of this ruling.** It covers exactly the 106 nodes named in 63-RESEARCH.md § "Drift table (D63-03)". A node
that goes red in the real tree and is not on that list is not covered. That includes any further closing-packet
node (R63-04) and anything the phase-end WREG-01 runs A/B/C show. Each such node goes to the developer by name.

---

## R63-03 -- Outside-seam helper in tests/test_run_service_command.py

**Question as asked (verbatim):** "Phase 63 planning, R63-03 outside-seam helper: tests/test_run_service_command.py::_changed_blob_bytes (:179-187) plants a change by replacing CONFIRMED_AUTHORITY_BLOB (v1) inside the installed records bytes. After the swap that string is absent, so the helper fails and 4 nodes break, including the existing PINNED_LEGS pinned-file load-bearing legs. The fix is one line, using the new 2.0.3 blob constant, but that file is not one of the six R62-03 seam files. What should happen?"

**Options offered, in order:**

- `Seam exception, helper only (Recommended)` -- "Add a narrow v6.5 exception to the dispatch rule: in tests/test_run_service_command.py only the _changed_blob_bytes helper's blob constant changes, in the swap commit. No other byte of the file changes, and the file's other 3 digest reds stay carried per R63-02."
- `Carry the 4 red` -- "Leave the file untouched. The 4 nodes, including PINNED_LEGS, stay red to Phase 64. The new leg tests in the pin file are the live pinned-file legs meanwhile."

**Option selected (verbatim):** "Seam exception, helper only (Recommended)"

**Free-text notes (verbatim):** none

**Count note (orchestrator's, not part of the ruling).** The research drift table lists 7 nodes for this file: 4 H
and 3 digest-driven (`every_bound_file_check_has_exactly_one_leg` D, `every_command_outcome_prints_one_json_envelope`
T, `refuses_relative_paths_with_exit_35_and_writes_nothing` T). The ruling fixes only the H helper. The 3 stay carried
under R63-02.

---

## R63-04 -- Closed-packet red from editing run_service_entry.py

**Question as asked (verbatim):** "Phase 63 planning, R63-04 closed-packet red: tests/test_v62_closing_packet.py checks that the committed 55-REVIEW-PACKET.md:28-29 cites run_service_entry.py at blob 25030a9006. Any edit to run_service_entry.py, which Phase 63 must make, turns at least 1 node red. Research thinks more v62 and v6 closing-packet nodes go the same way but could not measure them off-tree. How should Phase 63 handle it?"

**Options offered, in order:**

- `Carry red, measure first (Recommended)` -- "Do not edit the closed packet. The first plan that edits run_service_entry.py records the real-tree result of test_v6_closing_packet.py and test_v62_closing_packet.py before and after. The 1 known node is carried red to Phase 64. Any further red node is put to you by name before the plan closes."
- `Record a supersession` -- "Permit a recorded supersession of the packet's pinned blob (editing a closed milestone's record, with an amendment note)."

**Option selected (verbatim):** "Carry red, measure first (Recommended)"

**Free-text notes (verbatim):** none

---

## Delegation re-confirmed after the pause

**Question as asked (verbatim):** "Phase 63: before the pause you said 'continue unattended using recommended actions' for plan-phase 63. Does that still hold for the rest of this plan-phase run (planner, checker revision loop, gates, commits)? Your rulings (anything 63-CONTEXT reserves for you, new outside-seam stops, and checkpoints) would still be asked either way."

**Options offered, in order:** `Yes, continue unattended (Recommended)` -- "Take the recommended option at routine workflow choices, marked as agent picks in the record; stop only for developer-owned rulings." / `No, ask me at each choice` -- "Ask at each routine workflow choice too."

**Option selected (verbatim):** "Yes, continue unattended (Recommended)"

---

## Disclosed, not ruled

- **Pre-existing reds at HEAD, not Phase 63 drift.** The orchestrator ran
  `tests/test_demo1a_profile_boundaries.py` in the real tree at `3065136012`: 2 failed, 21 passed.
  - `test_the_outside_glob_routing_exemptions_are_the_measured_set` fails on the extra item `ems_v2_decision_reader.py`.
  - `test_the_module_scope_figures_are_the_measured_set` fails on `61 == 60`.
  - Both come from the `ems_v2_*` src modules added in v6.4/v6.5. The file is not in baseline runs A/B/C.
  - No ruling on them was found in the v6.4/v6.5 phase records.
  - They are not put to the developer in Phase 63, since no Phase 63 change causes them. They go to Phase 64's full
    governed suite or the v6.5 audit, as an open item.
- **Refusal-code wording.** D63-02 names `SVC_BOUND_FILES_NOT_PINNED` / `SVC_APPLICABILITY_NOT_BOUND`. The measured
  codes on the pinned-records path are `SVC_APPLICABILITY_FILE_DIGEST_MISMATCH` (leg 1, sha) and
  `SVC_APPLICABILITY_FILE_NOT_BOUND` (leg 2, citation), both exit 34; see 63-RESEARCH.md. This corrects the wording
  only. The ruled substance stands: existing codes, no new code, no tuple moves.
- **Agent picks under the delegation (not developer rulings).** Research was run without asking, because D63-03
  assigns the measurement to research. The planner uses the research's discretion recommendations: constant names,
  the WSPLIT record at `docs/ems_v2/ems_v2_pin_split_record.md`, and no new test file.
