# Phase 71: Carried Debt - Research

**Researched:** 2026-12-04
**Domain:** test-and-governance debt in a protected, byte-pinned Python repository (no live run)
**Confidence:** MEDIUM-HIGH. Every "present at HEAD" claim was checked by reading the code or running an in-memory probe. Line numbers are as measured on 2026-12-04 and drift; the planner re-greps before pinning any.

<user_constraints>
## User Constraints (from 71-CONTEXT.md, D71-01..10; binding)

Copied in substance; the planner reads 71-CONTEXT.md for the verbatim text.
- D71-01: fold CR70-WR-01..04 and CR70-IN-01..07 into Phase 71 as RDEBT-04.
- D71-02: the store_root / retained_set overlap refusal lives in the run service (`run_service_entry.py`); the v67 test imports the shared normaliser.
- D71-03: pin HEAD:CLAUDE.md as exactly 8091 B, sha256 0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2, until Phase 73.
- D71-04: RGATE helpers are rehearsed over answered in-memory record forms.
- D71-05: the v6.6 records are pinned by bytes at their ruling commits (bc00f8ef1a, 24dbfe1c27).
- D71-06..08: per-item fix / carry / close rulings are asked at plan time, including stale items and items already fixed.
- D71-09, D71-10: ratified.
Out of scope: anything the context file defers; no live run, fetch, push, merge, dispatch or activation.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| RDEBT-01 | gate-record tests no longer pass vacuously; v6.7 RGATE helpers rehearsed | § RDEBT-01 design, CR69-WR-02 row |
| RDEBT-02 | CR69 warnings/infos | classification table |
| RDEBT-03 | 28 items WR66/IN66/IN67/CR651* | classification table |
| RDEBT-04 | CR70-WR-01..04, IN-01..07 | classification table, § D71-02, § D71-03 |
</phase_requirements>

## Summary

47 items. Measured outcome: **0 already fixed at HEAD; 37 in-seam fixes; 6 RULING-NEEDED (+2 partial); 4 close candidates (no fix, or the suggested fix is stale/wrong/conflicting).** Every item is still present. All 47 still need a D71-08 ruling. The ones that need no ruling to fix are in-seam only in the sense that they touch no frozen/pinned surface; D71-06 still asks fix / carry / close for each.

Three findings change the plan: (1) `run_service_entry.py` is NOT a regen byte-pin candidate, so the D71-02 edit needs no ADMISSION_CHAIN row, but it must pass the entry gates; a replace-free `PureWindowsPath` normaliser was proven clean against them on a scratch copy. (2) CR651-I1 and CR651R2-W2 are mutually exclusive. (3) New test files must not contain the token `ems_v2_decision_reader` (WR66-10 pin goes in an already-admitted file).

**Primary recommendation:** one Phase 71 seam (below); fix the 37 in-seam items in four waves (run-service + docs, fetch tests, gate-record tests, harness/ruled-reds/applicability tests); ask the developer about the 6 RULING-NEEDED and 4 close items at plan time.

## Per-item classification (D71-06)

Legend: IS = in-seam; RN = RULING-NEEDED; CL = close candidate. "Present" = verified at HEAD by reading/running. Test files: `t_fetch` = tests/test_riskmvp_fetch.py, `t_gate` = tests/test_v66_gate_records.py, `t_v67p` = tests/test_v67_run_package.py, `t_red` = tests/test_v66_ruled_reds.py, `t_pin` = tests/test_run_service_applicability_pin.py, `t_regen` = tests/test_ems_v2_output_regen.py, `t_repin` = tests/test_v67_repin.py, `t_demo` = tests/test_demo1a_profile_boundaries.py, `t_v61p` = tests/test_v61_closing_packet.py.

| Item | Defect | Present at HEAD (evidence) | Fix target | Class | Why | Review fix still right? | Proposed test / edit |
|---|---|---|---|---|---|---|---|
| CR69-WR-02 | gate-record tests pass vacuously when a record is deleted; selections never cross-checked | yes: `t_gate` :224-235 `return` when record absent; `gate_order_problems` (:148) has only O1/O2 | `t_gate`; new `tests/test_v67_gate_records.py` | IS | neither is pinned | yes | replace `return` with an assertion that the committed record exists and equals the ruling-commit blob (D71-05); add cross-check cases to RGATE helpers |
| CR69-IN-01 | retry test patches `_sleep` with `raising=False` | yes `t_fetch`:1764 | `t_fetch` | IS | | yes | drop `raising=False`; the existing `_REAL_SLEEP` identity leg at :1870 stays |
| CR69-IN-02 | `_sleep` is a mutable module seam in production code | yes `riskmvp_fetch.py`:739-741, documented there as an agent pick | none | CL | | WRONG: a kwarg alternative breaks the `_REAL_SLEEP` identity assertion (:1870) | close as accepted, cite the in-source comment |
| CR69-IN-03 | no-instant check catches only a bare 20-char Z instant (v66 and v67 copies) | yes (v67 copy `t_v67p`:411-416; v66 copy in frozen `tests/test_v66_run_package.py`) | `t_v67p` (IS); v66 copy | v67 IS; v66 RN | `test_v66_run_package.py` is D70-02 frozen | yes | widen to any ISO-8601 shape with offset/fraction; negative control with a fractional instant. Ask carry/close for the v66 copy |
| CR69-IN-04 | `synthetic` branch of `label_problems` never disarmed | yes: `t_v67p`:484-496 has no synthetic leg; v66 copy same | `t_v67p`; v66 copy | v67 IS; v66 RN | frozen file | yes | add `test_synthetic_label_branch_is_load_bearing` using `pytest.MonkeyPatch.context() as patch` |
| CR69-IN-05 | label hardcodes four control IDs untied to controls assessed | yes: derived set from `demo3_control_collectors.CONTROL_SLOTS` with basis `NO_REAL_EXEMPLAR` is exactly EMS-CTRL-030, 052, 062, 075 (verified) | `t_v67p` | IS | | yes | `test_synthetic_label_ids_match_control_slots` deriving from CONTROL_SLOTS; pre-register the four ids in the test (not derived expectation only) |
| CR69-IN-06 | malformed Phase 69 table entries raise KeyError/TypeError not TableError | yes `t_regen`:2587 `edits_table_69` unguarded `edit["new"]`, `whole[...]` | `t_regen` (harness is not a candidate) | IS | | yes | guard + `test_edits_table_69_reports_malformed_entry_as_table_error` |
| CR69-IN-07 | seam test checks declared not actual files; run commands mix relative interpreter with absolute paths | yes: `t_gate`:314 `_files_modified` frontmatter only; v67 docs use `./.venv` plus `C:/temp/standars/hayes-verify` paths | `t_gate` (IS); `docs/v67_run_package/*` (IS); v66 docs frozen | IS (partial RN) | Phase 72 also edits v67 docs; v66 docs D70-02 | yes | diff-vs-declared helper (probe proved 23=23=23 over 69's commits); docs half joins CR70-IN-06 wording; v66 docs half: ask carry/close |
| WR66-01 | `diagnosis_problems` compares `found.get(key) != mine` (missing key equals None) | yes `t_red`:285 | `t_red` | IS | | yes | `test_missing_key_is_not_equal_to_none` |
| WR66-02 | `parts[2] if len(parts)==4 else ""` swallows malformed rows | yes `t_red`:259 | `t_red` | IS | | yes | malformed-row plant |
| WR66-03 | a field recomputed from BASE65 | yes the weakness; fix touches the record field name | `.planning/v6.6-RULED-REDS.json` | RN | changes a v6.6 record | STALE: BASE65 file has 0 `^E ` lines, so "recompute from BASE65" has nothing to recompute | ask close, or a rename ruling |
| WR66-04 | duplicate sections are last-wins | yes `t_red`:187-191, 257-260 | `t_red` | IS | | yes | duplicate-section plant refused |
| WR66-05 | `ruled_red_nodes` unvalidated | yes `t_red`:308 | `t_red` | IS | | yes | type/shape check + plant |
| WR66-06 | row types unchecked in `form_problems` | yes (probe: committed record is all exact types) | `t_red` | IS | | yes | type plants; committed record must still pass |
| WR66-07 | `label_agrees` uses startswith | yes `t_red`:201 | `t_red` | IS | | yes | exact-equality plant (probe: every selected_label is among its offered options) |
| WR66-08 | `packet_commit` / commit figure not validated | yes `tests/v62_closing_packet.py`:1811 | frozen module | RN | R70-03 frozen | yes | ask carry/close |
| WR66-09 | plants incomplete | yes | `t_red` | IS | | yes | add the missing plants |
| WR66-10 | F7a HEAD-tree scoping unpinned | yes `t_demo` (`assert len(outside)==62`, :548-563 exemptions) | `t_demo` | IS | new file would trip the reader token | yes | pin in `t_demo` (admitted in `READER_NAMERS_TESTS` :261), NOT a new file |
| WR66-11 | prefix/shape weakness in record checks | yes (16-hex prefixes verified exact) | `t_red` | IS | | yes | plant |
| IN66-01 | minor ruled-reds item | yes | `t_red` | IS | | yes | edit with WR66 batch |
| IN66-02 | `render_packet` item | yes `v62_closing_packet.py`:1726 | frozen | RN | R70-03 | yes | carry/close |
| IN66-03 | `code_figure_lines(commit)` item | yes :251 | frozen | RN | R70-03 | yes | carry/close |
| IN67-01 | CHAINLEG hard-codes tree hashes | yes `t_regen`:3425-3470 | `t_regen` | IS | | STALE: "derive" is circular | structural variant: assert the chain commit's tree equals the candidate-set tree via a recorded constant plus a negative control |
| IN67-02 | `record_problems` P6/P7 weak | yes `t_repin`:263-282 | `t_repin` | IS | | yes | plants |
| IN67-03 | stale `$comment` pointing at EXPECTED_COUNTS_POST_CRITERIA.json | yes `schemas/run_service_request.schema.json`:26, `run_service_manifest.schema.json`:59 | both schemas | IS | not hash-pinned (verified) | yes | reword to `EMS_PIN_2_0_3` (`run_service_request.py`:66); `jsonschema` tests re-run |
| IN67-04 | profile file digest-pinned | yes | none | CL | R67-05: no fix required | n/a | close |
| IN67-05 | `test_apply67_refuses_a_halting_record` weak | yes `t_regen`:3934 | `t_regen` | IS | | yes | strengthen |
| CR651-W1 | admission chain item | yes `t_regen` (dead `if not admitted:` :3405) | `t_regen` | IS | | yes | remove dead branch or assert |
| CR651-W2 | CHAINLEG tree hashes hard-coded | yes :3425-3470 | `t_regen` | IS | | same as IN67-01 | do with IN67-01 |
| CR651-I1 | `_applicability_bound` does not exact-type the manifest | yes `run_service_entry.py`:586, :615 | `run_service_entry.py`, `t_pin` | IS | entry is not a candidate | yes, but conflicts with R2-W2 | `type(manifest) is dict` + plant; `len(dict_gets)==2` unaffected (counts `dict.get(record,...)` only) |
| CR651-I2 | note-only item | yes | none | CL | no fix required | n/a | close |
| CR651-I3 | gates test name says "once" but asserts 5 | yes | gates file | IS | rename is a node-id change; ledger sibling is a regen candidate (do not touch) | yes | rename in gates file only; shard count unchanged |
| CR651R2-W2 | plant a record key to reach the handler | yes the gap | `t_pin` | CL | | STALE: R65.1-08 already refuses that plant before the handler; and if I1 lands, no single-clause plant reaches the handler | close as defence in depth, or choose I1 or W2, not both |
| CR651R2-I1 | `_liar_stamp_records` still uses EMS_AUTHORITY | yes | `t_pin` | IS | | yes | change plant source |
| CR651R2-I2 | `dict_gets == 2` does not name keys | yes | `t_pin` | IS | | yes | name the two keys; EXACTLEG `source.count(old)==1` over the function source incl. docstring: do not duplicate those clause strings |
| CR651R3-I1 | `EXACT_STR_SUBJECTS` still {"key","field","value"} | yes | `t_pin` | IS | | yes | extend + plant tied to `EXACT_PLANTS` (:1351-1353); each plant adds a node |
| CR70-WR-01 | package says the pair is checked; no refusal exists | yes `docs/v67_run_package/RUN_PACKAGE.md`:31-35 | `run_service_entry.py`, RUN_PACKAGE.md | IS | D71-02 | yes | refusal + reword to name `SVC_STORE_RETAINED_OVERLAP`; keep R69_01 sentence and label verbatim |
| CR70-WR-02 | overlap clause fails open for Win32 spellings | yes (measured `C:/s/r.`, `C:/s/r `, `//?/C:/s/r`, `//./C:/s/r`) | `run_service_entry.py`, `t_v67p` | IS | | yes | shared `path_key`; 20-case table |
| CR70-WR-03 | no test detects bytes appended to CLAUDE.md before Ph 73 | yes (prefix-only test) | `t_v67p` | IS | | yes | `test_head_claude_md_is_the_8091_byte_base`: sha256 + length of `git cat-file blob HEAD:CLAUDE.md` bytes; negative leg `base + b"x"` in memory |
| CR70-WR-04 | blocked-cleanup leg of generic Exception branch untested | yes: no `FETCH_FAILED` + leftover test | `t_fetch` | IS | | yes | `_cleanup_case(..., rename_failures=0, rmtree_failures=None, opener=<raising opener as :724>)` asserting `refusal: FETCH_FAILED`, `detail: RuntimeError; leftover <partial>`, 8 rmtree calls; third leg in `test_the_leftover_naming_is_load_bearing` |
| CR70-IN-01 | BaseException branch discards cleanup result | yes `riskmvp_fetch.py`:817-819; docstring "any exception" :787 | `riskmvp_fetch.py`, `t_fetch` | IS | | yes | surface leftover; fix docstring |
| CR70-IN-02 | PRE_SWAP_COMMIT pinned 4 times; parent claim asserted nowhere | yes (`t_v61p`:38, `t_v67p`:51, frozen v61/v62 gate files) | `t_v67p` | IS (consolidation RN) | two copies sit in frozen gate files | yes | assert parent: `git rev-parse e1d67fed21^` == 1673c996d801602c33cd48438fcc0d44299df653 (both ancestors of HEAD via full-SHA `git rev-list HEAD \| grep -cx`) |
| CR70-IN-03 | autouse clone: `render_scope_section` never really executed; plant says "at HEAD" | yes `t_v61p`:40-75, :1322 | `t_v61p` | IS | not frozen | yes | direct test that the real function's `co_names` contains `blob_at`, `sc4_exit` (verified); fix message |
| CR70-IN-04 | two v67 checks have weak negative controls | yes `t_v67p`:393-400, :427-431 | `t_v67p` | IS | | yes | stronger plants |
| CR70-IN-05 | `placeholder_problems` crashes on malformed command line | yes `t_v67p`:251 `findall(...)[2]` | `t_v67p` | IS | | yes | length guard + malformed plant |
| CR70-IN-06 | no path-spelling guidance for `!` under Git Bash | yes | `docs/v67_run_package/*` | IS | Phase 72 also edits these | yes | one sentence; no "past byte", no `<ABS NEW DIR>`; test constraints preserved |
| CR70-IN-07 | `_LAST_RMTREE` module-global list read by position | yes `t_fetch`:1812, :1867, :2010 | `t_fetch` | IS | | yes | per-case list via `_cleanup_case` |

### Counts
In-seam fix: 37. RULING-NEEDED: 6 whole rows (WR66-03, WR66-08, IN66-02, IN66-03, plus the v66 copies of CR69-IN-03 and CR69-IN-04), 2 partial (CR69-IN-07 v66 docs half; CR70-IN-02 consolidation of frozen copies). Close candidates (no fix or fix stale/wrong): 4 (CR69-IN-02, IN67-04, CR651-I2, CR651R2-W2). Already fixed: 0 of the 47 (CR66-01, CR651-C1, CR651R2-W1 are fixed but outside this list). Stale/wrong suggested fixes: 4 (CR69-IN-02 wrong, WR66-03 stale, IN67-01 circular, CR651R2-W2 stale).

### RULING-NEEDED items
1. WR66-08, IN66-02, IN66-03: frozen `tests/v62_closing_packet.py` (R70-03). Options: carry, or close.
2. WR66-03: needs `.planning/v6.6-RULED-REDS.json` field rename; suggested fix is stale. Options: close, or ruling to edit the record.
3. CR69-IN-03 and CR69-IN-04 v66 copies: `tests/test_v66_run_package.py` (D70-02). v67 copies are fixed in-seam.
4. CR69-IN-07 v66 docs half (`docs/v66_run_package/**`, D70-02).
5. CR70-IN-02 consolidation of the constant in the frozen gate files; in-seam work only adds the parent assertion.
6. Editing any of the 20 regen candidates is outside the seam (see seam); none of the 47 needs it (CR651-I3 renames only in the gates file).

### STALE/WRONG suggested fixes (D71-08)
- CR69-IN-02: kwarg alternative contradicts the `_REAL_SLEEP` assertion (:1870); the seam is documented intent.
- WR66-03: BASE65 holds no E-lines.
- IN67-01: "derive the hashes" is circular; use a structural assertion.
- CR651R2-W2: its record-key plant is refused earlier by R65.1-08; and CR651-I1 removes the only single-clause plant, so the two are exclusive. Close or merge.

## Phase 71 seam proposal

Verified against `.planning/v6.7-DISPATCH-CHECK.py.txt` on a scratch rule copy (real rule 11827 B plus the append): `check_rule` returned `[]`, `--self-test` returned 70/70 on both the real file and the scratch copy; the check does not refuse extra seams. Files not present at the dispatch base must go on the `new` line (the check reported D.new when v67 files were listed as existing). `check_plan` refused CLAUDE.md, `tests/test_v66_run_package.py`, `tests/v62_closing_packet.py`, `.gitignore`, any regen-candidate not in the seam, and any new `run_service_*` module. (The D.dir lines in the scratch run came from my synthetic plan placing docs files in a tests slot, not from the rule.)

```
## Seam -- Phase 71
- existing: `src/hayes_verify/run_service_entry.py`, `src/hayes_verify/riskmvp_fetch.py`, `schemas/run_service_request.schema.json`, `schemas/run_service_manifest.schema.json`, `tests/test_riskmvp_fetch.py`, `tests/test_v66_gate_records.py`, `tests/test_v61_closing_packet.py`, `tests/test_v66_ruled_reds.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/test_ems_v2_decision_reader_purity.py`, `tests/test_v67_repin.py`, `tests/test_ems_v2_output_regen.py`, `tests/test_run_service_applicability_pin.py`, `tests/test_run_service_entry_gates.py`, `tests/suite_shards.json`
- new: `tests/test_v67_gate_records.py`, `tests/test_v67_run_package.py`, `docs/v67_run_package/RUN_PACKAGE.md`, `docs/v67_run_package/WALKTHROUGH.md`
```
Append after a blank line at EOF of `.planning/v6.7-DISPATCH-RULE.md` (append-only; pinned prefix 11827 B, sha256 86f30048...e7b0). `tests/test_ems_v2_decision_reader_purity.py` may be dropped from `existing` if WR66-10 is pinned in `t_demo` only. Overlap with Phase 72: docs/v67_run_package/* and tests/test_v67_run_package.py are edited by both phases; Phase 72's seam must list them too, and the plans must sequence.

## Regen byte-pin candidates (RULING-NEEDED surface, none touched)
20 paths computed with the harness's own `module_paths()`, `_WHOLE_OWNER`, ENTRY_SOURCES, GEN2_CANDIDATES and table-edit paths: the two goldens (`docs/ems_v2/ems_v2_run_service_package_golden.json`, `docs/run_service/TERMINAL_RECORD_GOLDEN.json`), `tests/test_v62_closing_packet.py`, and these 17 `tests/test_run_service_*.py`: command, crash_matrix, duplicate, entry, entry_sources, identity, ledger, replay, resume, retained_entry, retained_gaps, retained_gaps_two, retained_recovery, retained_seal, single_use, store_sealed, terminal. Editing one needs a new ADMISSION_CHAIN row (now 3: CRASH/R65-01, LEDGER/R65.1-E4, ENTRY_SOURCES/R67-03). NOT candidates: `src/hayes_verify/run_service_entry.py`, `t_pin`, `test_run_service_entry_gates.py`, the harness, `t_red`, `t_demo`, `t_repin`, `t_v67p`, `t_gate`, `t_fetch`, `t_v61p`, the schemas.

## D71-02 overlap refusal (run_service_entry.py)

**Where.** `main()` (~:2069-2140): `_parse_arguments` (:907) yields `parsed` with `store_root` and optional `retained_set` (`_PATH_FLAGS` :260, `_OPTIONAL_PATH_FLAGS` :268); `_paths_absolute` (:941) refuses relative paths. Add the overlap check immediately after it, as an `elif` on the same `globals()[...]` call style: sets `envelope = _envelope(reason_code=SVC_STORE_RETAINED_OVERLAP)`, `parsed = None`. Placement in `main` (not `run()`) avoids the many in-process `run()` callers with separate tmp dirs. Keep the predicate separate from `_paths_absolute`: `tests/test_run_service_command.py`:1221 and the regen harness (:596-608) monkeypatch `entry._paths_absolute`.

**Code name.** `SVC_STORE_RETAINED_OVERLAP`: no collision (`grep -i overlap src/hayes_verify/run_service_*.py` is empty). Map to exit 35 in `exit_code_of` (:1867; tuple at :1887). Fallback if the developer prefers no new code: reuse `SVC_ARGUMENTS_REFUSED`.

**Normaliser** (replace-free, `ntpath`-free; only `PureWindowsPath` added to the existing `from pathlib import Path`):
```python
_EXTENDED_PREFIXES = ("\\\\?\\", "\\\\.\\")

def path_key(path: str) -> tuple[str, ...]:
    pure = PureWindowsPath(path)
    drive = pure.drive
    rest = list(pure.parts[1:]) if pure.root else list(pure.parts)
    if drive[:4] in _EXTENDED_PREFIXES:
        drive = drive[4:]
        if drive[:4].upper() == "UNC\\":
            drive = "\\\\" + drive[4:]
    keep = []
    for part in rest:
        if part == "..":
            if keep: keep.pop()
            continue
        stripped = part.rstrip(". ")
        if stripped: keep.append(stripped)
    return (drive.lower(), *(p.lower() for p in keep))

def paths_overlap(first, second):
    one, two = path_key(first), path_key(second)
    return one[: len(two)] == two or two[: len(one)] == one

def _store_retained_overlap(parsed):
    if type(parsed) is not dict or "retained_set" not in parsed:
        return False
    return paths_overlap(parsed["store_root"], parsed["retained_set"])
```
Prototype result (Python 3.12.10): 19 of 20 table cases pass; the one miss is `C:/s/r/.../retained` vs `C:/s/r/retained`, where `...` strips to empty and is dropped, so it reports overlap (a fail-closed false positive, which is acceptable; document it, do not add it as an expected-False case).

**Gates proved on a scratch copy** (`tests/test_run_service_entry_gates.py` helpers): handler profile stays {exception 5, base 0, bare 0}; `write_problems` empty (an earlier `.replace` version failed with `call replace`, and `ntpath` is avoided); no clock/env/location/discovery/outcome hits; entry read sites, first-party imports and exit bindings unchanged; import closure tops unchanged (18 modules, no new top); `tests/test_ems_v2_decision_reader_purity.py` sweep findings all same; new entry globals are `PureWindowsPath`, `SVC_STORE_RETAINED_OVERLAP`, `_EXTENDED_PREFIXES`, `_store_retained_overlap`, `path_key`, `paths_overlap` (the crash matrix only forbids other modules storing to entry globals). No new `run_service_*` module (D.new / R45-04).

**Tests this could turn red:** `test_run_service_command.py` closure-tops list (`EXPECTED_TOPS`, :1149) is unaffected because no new top; any refusal-code enumeration over `exit_code_of`: the planner must grep `SVC_ARGUMENTS_REFUSED` across `tests/` and add the new code where the exit-35 group is enumerated (those files are regen candidates if they are `test_run_service_*.py`: if one enumerates, that is RULING-NEEDED, so prefer reuse of `SVC_ARGUMENTS_REFUSED` in that case). I did not complete this enumeration; it is an open check (see Open Questions).

**Test direction.** `t_v67p` already imports `entry`, `fetch`, `terminal` from src; delegate `_normalised`, `paths_overlap`, `retained_set_mismatch` to `entry.path_key`/`entry.paths_overlap`, keeping module-level `paths_overlap` (`_assert_load_bearing` patches module attributes). Named tests: `test_run_service_refuses_overlapping_store_and_retained_set` (calls `entry.main` with synthetic absolute argv, no files, expects exit 35 and the code) and `test_overlap_refusal_is_load_bearing` (patch `entry._store_retained_overlap` to `lambda parsed: False` via `pytest.MonkeyPatch.context() as patch`; reason falls back to `SVC_ARGUMENTS_REFUSED`, so the assertion fails on the exact code).

**Accepted residual:** 8.3 short names, junctions and symlinks cannot be resolved lexically.

## D71-03 CLAUDE.md pin
`git show HEAD:CLAUDE.md` is 8091 B, sha256 0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2; the working copy matches and the first 8091 bytes are identical. Read bytes with `packet46.blob_at` (cat-file blob; no cp1252 decode trap) rather than `git show` text. The existing `claude_base_problems` is prefix-only; the new test pins whole-file length and digest and has a `base + b"x"` negative leg. Phase 73 replaces this pin when it appends.

## RDEBT-01 gate-record design
Facts: working `69-CHECKPOINT-OWNER.md` bytes equal blob bc00f8ef1a2b248a9ea47a509029109a046adce4 (1650 B; selection "Approve the run package"); GONOGO equals 24dbfe1c27f4b6e29e485a3111f2b7cc99030314 (1345 B; selection "Go"); both LF, tree clean. `t_gate`:243-246 builds an in-memory pair "Do not approve" + "Go" and asserts `gate_order_problems == []` (it only checks O1/O2).

Home: new `tests/test_v67_gate_records.py` (on the seam `new` line; must not contain the token `ems_v2_decision_reader`). It joins shard-6.

Helpers (pure, in-memory, rehearsed over `_answered(gate, selection, notes)` forms before any real record exists) and refusal cases each must hit:
- RGATE-01 `owner_record_problems`: record absent; no question; options not recorded; selection empty; selection neither an offered label nor recorded free text; relay path missing; agent-authored/auto-approved marker; carried over from v6.6 (equal to the bc00f8ef1a blob).
- RGATE-02 `amendment_record_problems`: all of the above plus owner-approval and run-authorization slot values absent; wording absent.
- RGATE-03 `gonogo_record_problems`: all of the above; selection "Go" while owner selection is not "Approve the run package" (the existing :243 pair must now be refused); "Go" without an adopted amendment; "Go" asked before the append commit; a No-Go that nonetheless states a run is permitted; both records equal to the v6.6 blobs.
- Each helper gets a `test_<rule>_is_load_bearing` in-memory disarm leg (`pytest.MonkeyPatch.context() as patch`; RED must be an AssertionError, not ImportError), and a test that the Phase 73 forms (answered "Approve"/"Go", answered "Do not approve"/"No-go") yield `[]` or the expected problem. D71-05: byte-pin test over the two v6.6 blobs by full SHA.
Also fix the vacuous tests in `t_gate` (:224-235) to assert presence.

## SC4 test-outcome invariants and shard counts
No existing test node should change outcome: rewording/strengthening only adds legs or new nodes. `tests/suite_shards.json` (manifest_version, measured, `unsharded_collected` 9556; shards sum to it; each at or above the AST floor): shard-3 holds `t_regen`, `t_v61p`, reader purity; shard-5 holds `t_demo`; shard-6 holds `t_fetch`, `t_pin`, `test_run_service_entry_gates.py`, `t_gate`, `t_red`, `t_repin`, `t_v67p` (shard-6 collected 3506). Any added node raises its shard and the total; the new `test_v67_gate_records.py` is added to shard-6's `files`. A rename leaves counts unchanged (CR651-I3). Precedent: commit 6c649c0d95 (shard-6 3485 to 3506, total 9535 to 9556). Procedure: `./.venv/Scripts/python.exe -m pytest --collect-only -q <file>` before and after per touched file; update the manifest in the same plan as the node additions. `t_pin` plants are parametrized over `EXACT_PLANT_IDS`, one node each.

## Pitfalls
- Reader token: a NEW test file containing `ems_v2_decision_reader` turns `test_no_other_test_module_names_the_decision_reader` red.
- Entry write gate bans call names `replace`, `rename`, `open`, `mkdir`, `write_text`, etc. and modules `os`, `io`, `shutil`, `tempfile`; location names (`resolve`, `cwd`, `home`, `__file__`...) are banned too.
- Docs edits must keep the R69_01 sentence and the label verbatim; no "past byte", no `<ABS NEW DIR>`.
- EXACTLEG texts need `source.count(old) == 1`; a docstring edit must not duplicate them.
- In-memory legs: `with pytest.MonkeyPatch.context() as patch`, never `as monkeypatch` (consumption sweep).
- Pre-register ground truth (the four control ids, 8091/sha, blob SHAs) before dispatch; a derived expectation is circular.
- Do not touch `.gitignore`, `pyproject.toml`, `docs/v66_run_package/**`, `tests/test_v66_run_package.py`, the five R70-03 frozen modules, the first 8091 B of CLAUDE.md, or any regen candidate.
- No git undo verbs; hand-revert. Lint only touched files; also run the line-length regression gate.
- Only one pytest at a time; check `ps -W | grep -i venv | grep -ic "pytho[n]"`.

## Don't Hand-Roll
Path normalisation uses `PureWindowsPath`, not regex or string `replace`; gate-record shape uses the existing `_answered`/`_labels` helpers in `t_gate`; byte reads use `packet46.blob_at`.

## Environment Availability
Python 3.12.10 in `./.venv`; git; no external services. `slopcheck`: not applicable, no packages are installed (stdlib only). Package Legitimacy Audit: none required.

## Assumptions Log
| # | Claim | Risk if wrong |
|---|-------|---------------|
| A1 | Existing run_service tests do not enumerate refusal codes in a way that a new code breaks (not fully enumerated) | a regen-candidate edit becomes RULING-NEEDED; fall back to reusing `SVC_ARGUMENTS_REFUSED` |
| A2 | Existing `run()` tests never pass overlapping store and retained paths | irrelevant if the check stays in `main` |
| A3 | Line numbers cited are as of 2026-12-04 | planner must re-grep |
| A4 | Shard-count deltas are not computed; they depend on final node counts | manifest check goes red until updated |

## Open Questions (RESOLVED)
1. Does any `tests/test_run_service_*.py` enumerate exit-35 reason codes? Run `grep -n SVC_ARGUMENTS_REFUSED tests/*.py` at plan time; if so, reuse the existing code. RESOLVED: no test pins the entry reason codes (orchestrator plan-time check, 71-PLAN-RULINGS.md); SVC_STORE_RETAINED_OVERLAP stands.
2. Phase 72 also edits `docs/v67_run_package/*` and `tests/test_v67_run_package.py`: sequence the phases' plans (72 depends on 71). RESOLVED: Phase 72 depends on Phase 71 (ROADMAP); Phase 71 plans run in a strict depends_on chain.
3. CR651-I1 versus CR651R2-W2: needs the developer's choice (recommended: fix I1, close R2-W2). RESOLVED: R71-13 "Fix I1, close R2-W2 (Recommended)".

## Validation Architecture

| Property | Value |
|---|---|
| Framework | pytest (venv Python 3.12.10); add `-p tests.aa4_suite_netblock` as other phases do |
| Quick run | targeted node selection per requirement below |
| Full suite | not run in Phase 71 (v6.7 Q4: once, in Phase 72) |

| Req | Behavior | Command |
|---|---|---|
| RDEBT-01 | gate-record tests, helpers, byte pins | `./.venv/Scripts/python.exe -m pytest tests/test_v66_gate_records.py tests/test_v67_gate_records.py -p tests.aa4_suite_netblock -q` |
| RDEBT-02 | fetch + v67 package + harness | `./.venv/Scripts/python.exe -m pytest tests/test_riskmvp_fetch.py tests/test_v67_run_package.py -p tests.aa4_suite_netblock -q`; then `./.venv/Scripts/python.exe -m pytest tests/test_ems_v2_output_regen.py -k "table_69 or chain" -p tests.aa4_suite_netblock -q` |
| RDEBT-03 | ruled reds, repin, pin, demo, entry gates | `./.venv/Scripts/python.exe -m pytest tests/test_v66_ruled_reds.py tests/test_v67_repin.py tests/test_run_service_applicability_pin.py tests/test_run_service_entry_gates.py -p tests.aa4_suite_netblock -q` |
| RDEBT-04 | overlap, CLAUDE.md pin, v61 packet, reader purity | `./.venv/Scripts/python.exe -m pytest tests/test_v67_run_package.py tests/test_v61_closing_packet.py tests/test_ems_v2_decision_reader_purity.py -p tests.aa4_suite_netblock -q` |
| Seam | dispatch rule | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` (expect PROBLEMS 0) and `--self-test` (70/70) |
| Shards | manifest consistency | the manifest test over `tests/suite_shards.json`; locate with `grep -ln unsharded_collected tests/*.py` |
Run long selections in the background; never judge pass/fail from a piped exit code. Wave 0 gaps: `tests/test_v67_gate_records.py`.

## Security Domain / Threat model inputs
ASVS: V5 input validation (path normalisation) and V12 file handling apply; no auth/crypto.

| Threat | STRIDE | Disposition | Enforcing check (must exist or be created in the same plan) |
|---|---|---|---|
| T-71-01 store/retained overlap spelled in a Win32-equivalent form bypasses refusal | Tampering | mitigate | `test_run_service_refuses_overlapping_store_and_retained_set` + `test_overlap_refusal_is_load_bearing` + the 20-case table in `t_v67p` |
| T-71-02 bytes appended to CLAUDE.md before Phase 73 | Tampering | mitigate | `test_head_claude_md_is_the_8091_byte_base` with `base + b"x"` negative leg |
| T-71-03 v6.6 gate records replaced or re-used as v6.7 rulings | Spoofing/Repudiation | mitigate | `test_v66_gate_records_equal_ruling_commit_blobs` (full SHAs bc00f8ef1a2b248a9ea47a509029109a046adce4, 24dbfe1c27f4b6e29e485a3111f2b7cc99030314) |
| T-71-04 gate-record tests pass on absent record | Repudiation | mitigate | presence assertions in `t_gate` plus RGATE helper absent-record cases |
| T-71-05 a "Go" recorded without owner approval or amendment | Elevation | mitigate | `gonogo_record_problems` cases and `..._is_load_bearing` legs |
| T-71-06 entry edit adds a write/location/discovery path | Tampering | mitigate | `tests/test_run_service_entry_gates.py` (write, location, handler profile, first-party imports) run over the edited file |
| T-71-07 a fix edits a frozen or byte-pinned file | Tampering | mitigate | `./.venv/Scripts/python.exe -B .planning/v6.7-DISPATCH-CHECK.py.txt` (D.never / D.seam) plus `tests/test_ems_v2_output_regen.py` byte-pin tests |
| T-71-08 symlink/junction/8.3 alias defeats lexical overlap check | Tampering | accept | residual: lexical check cannot resolve filesystem aliases; developer supplies distinct directories |
Per the memory rule, audit threat rows with the threat block excluded from the scanned text, and assert the row count.

## Sources
Primary (repository reads and in-memory probes, HIGH): 71-CONTEXT.md, 69/70/66/67/65.1 REVIEW files, v6.7-DISPATCH-RULE.md and check (self-test 70/70), tests named above, `src/hayes_verify/run_service_entry.py`, `riskmvp_fetch.py`, `git cat-file` of the pinned blobs. No external web sources were used. Scratch probes lived only in the session scratchpad.

## Metadata
Confidence: classification MEDIUM-HIGH (each item inspected; some line numbers from earlier reads); seam HIGH (check run); D71-02 gate-compatibility HIGH on a scratch copy; shard arithmetic LOW (deferred to execution).
Valid until: next commit touching the named files.
