# Phase 67 -- plan-time rulings

**Source.** These are the developer's selections, made in the main session's own `AskUserQuestion` during
`/gsd-plan-phase 67` on 2026-11-29, after the research (`67-RESEARCH.md`, bdb230a6fc).
- The options were prepared by an agent. "(Recommended)" marks the orchestrator's recommendation.
- The developer added no free-text notes.
- Each question below is copied verbatim as it was asked. Each selection is copied verbatim as it was given.
- The **Effect** lines are the orchestrator's reading of each selection. They are not rulings.

**Not ruled here.** These are left to their own blocking checkpoints, as D67-01..03 rule:
- the checkpoint-1 file choice;
- the checkpoint-2 digest approval;
- the per-file output rulings.

Nothing below decides any of them.

### R67-01 -- Phase 67 seam (OQ1)

**Question (verbatim):** "OQ1 — Phase 67 seam (D65-07). Research found it much wider than CONTEXT's six files: 27 existing files (run_service_request.py, the request/manifest/journal-entry schemas, TERMINAL_RECORD_GOLDEN.json, suite_shards.json, the regen harness, 19 test modules) plus 3 new paths (a 2.0.3 profile under docs/run_service/, tests/test_v67_repin.py, a WSPLIT-01 retirement record under docs/ems_v2/). Full text: 67-RESEARCH.md § 2.4. Which seam do you rule?"

**Options offered, in order:** `Maximal seam now (Recommended)`; `Minimal now, amend later`; `Seam after checkpoint 1`.

**Selected (verbatim):** "Maximal seam now (Recommended)"

**Effect:**
- Plan 67-01 appends the `67-RESEARCH.md` § 2.4 seam text verbatim to `.planning/v6.6-DISPATCH-RULE.md`, after an
  amendment paragraph citing this ruling, before any other Phase 67 plan runs.
- A seam path is a ceiling, not a permission to edit. Each plan lists only the files its ruled work edits.
- A seam file that no ruled work uses stays unedited.

### R67-02 -- What the seam assumes before checkpoint 1 (OQ2)

**Question (verbatim):** "OQ2 — What the seam assumes before checkpoint 1 (the profile file choice, D67-01). Measured: editing the DEMO-1A profile in place would edit docs/demo1a/** (never-edited, R65-02), break DEMO_1A_CERTIFICATION.json's blob/sha pin, the DEMO-1B and demo3 citations of 347364b8, the byte-pinned approval gate's 62a8955 check, and stale scripts/preflight.ps1 (scripts/ is never written). A new file touches none of these. Checkpoint 1 itself still asks the file choice separately."

**Options offered, in order:** `Seam carries new-file branch (Recommended)`; `Rule the R65-02 lift now`.

**Selected (verbatim):** "Seam carries new-file branch (Recommended)"

**Effect:**
- Checkpoint 1 still asks the file choice and shows both options with the consequences above.
- If "edit existing" is chosen there, no work starts until a separate lift of R65-02 and a seam amendment are ruled.
- R65-02 is not lifted.

### R67-03 -- Shape of the single 2.0.3 constant set (OQ3)

**Question (verbatim):** "OQ3 — Shape of the single 2.0.3 constant set (D67-04). Can the existing names stay?"

**Options offered, in order:** `Keep names, one source (Recommended)`; `Rename to one family`.

**Selected (verbatim):** "Keep names, one source (Recommended)"

**Effect:**
- The 2.0.3 values sit in one place in `src/hayes_verify/run_service_request.py`.
- `CONFIRMED_*`, `APPLICABILITY_*` and `AUTHORITY_PATH` are derived from it.
- `run_service_entry.py` and `run_service_chain.py` are expected to need no edit.
- The SC3 test proves the derivation by AST inspection plus a rebinding leg.

### R67-04 -- SC1 negative control and schema consts (OQ4)

**Question (verbatim):** "OQ4 — SC1's negative control, and whether the request schema pins commit and blob. Measured: a full old triple is refused at stage 1 by SVC_EMS_AUTHORITY_PATH_INVALID before SVC_EMS_PIN_SUPERSEDED can fire, and a test requires stage 1 and the schema to agree. Under A, 'accepts only the 2.0.3 triple' is met by stage 1 + stage 2 together. Please confirm that reading by choosing A."

**Options offered, in order:** `Stage 2 only (Recommended)`; `Pin commit/blob in schema`; `New stop at stage 1`.

**Selected (verbatim):** "Stage 2 only (Recommended)"

**Effect:**
- SC1's "accept only the 2.0.3 triple" is read as stage 1 and stage 2 together. The developer confirmed this reading
  by selecting the option.
- The schema's `authority_path` const moves to the v2 path. Commit and blob stay pattern-checked.
- `SVC_EMS_PIN_SUPERSEDED` is a stage-2 stop.
- The control drives four shapes:
  - old commit with the new path → `SVC_EMS_PIN_SUPERSEDED`;
  - old blob with the new path → `SVC_EMS_PIN_SUPERSEDED`;
  - old commit plus old blob with the new path → `SVC_EMS_PIN_SUPERSEDED`;
  - the full old triple → `SVC_EMS_AUTHORITY_PATH_INVALID`.

### R67-05 -- The new profile's approval block (OQ5)

**Question (verbatim):** "OQ5 — The new 2.0.3 profile's `approval` block. Its digest covers the approval block, so the profile cannot cite the checkpoint that approves its own digest."

**Options offered, in order:** `Copy DEMO-1A block (Recommended)`; `New block citing checkpoint 1`.

**Selected (verbatim):** "Copy DEMO-1A block (Recommended)"

**Effect:**
- The new profile copies the DEMO-1A `approval` block unchanged. Only `ems_pin.ems_commit` changes.
- The digest approval is recorded in a Phase 67 checkpoint record, committed alone, with the profile diff shown.
- This applies only if checkpoint 1 chooses the new-file option.

### R67-06 -- Regen harness extension (OQ6)

**Question (verbatim):** "OQ6 — How the regen harness is extended (D67-07). Measured: the harness takes its expected bytes from a fresh regeneration, so once the constants move, 3 of its 18 nodes go red. 20 terminal_sha256 sites in 8 modules plus W02 change. Derived literals it does not regenerate also move: 8 run-id lines, 4 manifest-sha lines, terminal.py:84, and about 36 crash-matrix terminal digests."

**Options offered, in order:** `Generation 2 in same file (Recommended)`; `Separate harness file`; `Hand-edit derived literals`.

**Selected (verbatim):** "Generation 2 in same file (Recommended)"

**Effect:**
- `tests/test_ems_v2_output_regen.py` gains a Phase 67 generation:
  - a Phase 67 start commit;
  - a Phase 67 site table whose old literals are the values ruled in Phase 64;
  - new producers for the derived-literal families;
  - a Phase 67 rulings record and edits file under the Phase 67 directory.
- The Phase 64 expected tree is frozen from its committed table.
- There is one ruling per changed file, and `--apply67` writes only admitted ids.
- `ADMISSION_CHAIN` gets a row for each hand-edited candidate.
- `64-WOUT-EDITS.json` is never edited.
- No value is typed by hand.

### R67-07 -- Restating D67-03 at the output checkpoint (OQ6b)

**Question (verbatim):** "OQ6b — Restating D67-03 for the output checkpoint: if a module whose assertions are tied to the new values is ruled 'keep old', the tree stays red. Under D67-03 the phase then stops and routes to a gap plan. Should the output checkpoint state that on every ruling?"

**Options offered, in order:** `State it at the checkpoint (Recommended)`; `No restatement`.

**Selected (verbatim):** "State it at the checkpoint (Recommended)"

**Effect:**
- At the output checkpoint, every "keep old" option says plainly that the tree stays red.
- It also says that the phase then stops and routes to a gap plan (D67-03).

### R67-08 -- Per-file dispositions D67-08 leaves open (OQ7, multi-select)

**Question (verbatim):** "OQ7 — Per-file dispositions that D67-08 leaves open. Which of these stay unchanged, with the reason recorded? Measured: the 3 phase26 demo1a goldens are blob-pinned by DEMO_1A_CERTIFICATION.json. scripts/preflight.ps1 cannot be written and stays true under the new-file option. Leaving docs/demo3/PER_CONTROL_DESIGN_RECORD.json and W01 bindings.ems_pin unchanged keeps W01 byte-identical. Selected items stay unchanged; unselected items get regenerated or edited under a ruling."

**Options offered, in order:** `3 phase26 goldens`; `scripts/preflight.ps1`; `demo3 design record + W01 ems_pin`.

**Selected (verbatim):** "3 phase26 goldens, scripts/preflight.ps1, demo3 design record + W01 ems_pin"

**Effect:**
- All three items stay unchanged:
  - the 3 `tests/fixtures/demo1a/golden/phase26-*/package.json` goldens;
  - `scripts/preflight.ps1`;
  - `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` together with W01 `bindings.ems_pin`.
- A Phase 67 record states the reason for each.
- The `preflight.ps1` reason depends on checkpoint 1 choosing the new-file option. Under "edit existing" it would go
  stale, and that is the R67-02 path.

### R67-09 -- Retirement record and new test location (OQ8)

**Question (verbatim):** "OQ8 — Where do the WSPLIT-01 retirement record (SC3) and the new Phase 67 tests go? The seam you ruled at OQ1 already lists docs/ems_v2/ems_v2_pin_split_retired_record.md and tests/test_v67_repin.py on its new: line."

**Options offered, in order:** `docs/ems_v2/ + test_v67_repin (Recommended)`; `Record under .planning/`.

**Selected (verbatim):** "docs/ems_v2/ + test_v67_repin (Recommended)"

**Effect:**
- The retirement record is `docs/ems_v2/ems_v2_pin_split_retired_record.md`.
- The tests go in `tests/test_v67_repin.py`, with one `tests/suite_shards.json` row at its sorted place and no
  estimates entry (the R66-03 pattern).
- Under R66-D13, the six shard counts are re-recorded in the same commit.

### R67-10 -- Stop-count test name (OQ9)

**Question (verbatim):** "OQ9 — The test named test_the_journal_stage_map_is_exactly_the_twenty_refusal_codes will cover 21 codes once SVC_EMS_PIN_SUPERSEDED is added. Should it be renamed?"

**Options offered, in order:** `Keep name, fix docstring (Recommended)`; `Rename by ruling`.

**Selected (verbatim):** "Keep name, fix docstring (Recommended)"

**Effect:**
- The node id stays the same, so there is no GONE or NEW node against BASE65.
- Its docstring and count are corrected to 21.
