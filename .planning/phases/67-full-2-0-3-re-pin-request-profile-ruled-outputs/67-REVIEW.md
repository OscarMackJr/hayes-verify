---
phase: 67-full-2-0-3-re-pin-request-profile-ruled-outputs
reviewed: 2026-12-01T00:00:00Z
depth: standard
files_reviewed: 13
files_reviewed_list:
  - src/hayes_verify/run_service_request.py
  - schemas/run_service_request.schema.json
  - schemas/run_service_manifest.schema.json
  - schemas/run_service_journal_entry.schema.json
  - docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json
  - tests/test_v67_repin.py
  - tests/test_ems_v2_output_regen.py
  - tests/test_run_service_request.py
  - tests/test_run_service_entry_sources.py
  - tests/test_run_service_applicability_pin.py
  - tests/test_run_service_chain.py
  - tests/test_run_service_authorization.py
  - tests/test_run_service_store_journal.py
findings:
  critical: 1
  warning: 3
  info: 5
  total: 9
status: issues_found
---

# Phase 67: Code Review Report

**Reviewed:** 2026-12-01
**Depth:** standard, plus cross-file checks of the refusal paths (stage 2, the chain's manifest check, the entry's applicability citation check, and the regen harness's admission/re-ask binding)
**Files Reviewed:** 13. The scope is `git diff bed63b0bfd HEAD` over the files listed. For `tests/test_ems_v2_output_regen.py`, only the generation-2 parts were reviewed.
**Status:** issues_found

## Summary

**The run-service re-pin is sound.**
- `EMS_PIN_2_0_3` is the single source. The six live names derive from it.
- `_ems_pin_not_superseded` sits between the control-set row and `_ems_pin_matches`. `run_service_chain.STAGE_OF_CODE` maps it to stage 2, and the journal-entry enum carries it.
- A request citing 62a8955 or 26197f68 cannot pass stage 2, because `_ems_pin_matches` still requires the exact 2.0.3 triple. With the superseded check removed, those requests fall to `SVC_EMS_PIN_MISMATCH`. That is correct, and `test_the_superseded_check_is_load_bearing` proves it.
- The manifest check (`run_service_chain.py:366-373`) and the entry's citation check (`run_service_entry.py:588-592`) read the derived names at call time. The existing `test_the_citation_source_check_is_load_bearing` pins the entry's reads.
- I found no fail-open on the request side.

**The admission binding has a structural fail-open.** No code ties a ruled "Accept" to the bytes it was shown. Admission is by label alone, gated only on the committed edits table equalling a fresh emit. So any later change that moves a regenerated value is admitted under the 2026-11-29 rulings without a new per-file ruling. X67-18 named exactly this hazard, but it was closed only for X13, by hand, through `REASK_IDS_67`. The other twelve ids, and X13 itself on any further change, remain open. This matters because DOUT-01 stays open for Phases 68-69.

**The test-quality and robustness findings concern:**
- no gate on committed halts;
- a precondition that `apply_plan_67` omits but `phase_67_step` enforces;
- a pinned history-record line that names a deleted test as its enforcer.

## Critical Issues

### CR67-01: A ruled "Accept" is not bound to the bytes it was shown, so a later regeneration change is admitted without a per-file ruling

**File:** `tests/test_ems_v2_output_regen.py:1938-1942, 1969-1993, 2044-2058, 2068-2093, 2377-2416`

**Issue:** Admission works like this:
- `admitted_ids_67` and `reasked_67` return the ids whose selected label is `Accept`. Nothing else in the section is read.
- `phase_67_step` (:2051-2062) and `apply_plan_67` (:2077-2092) then apply `table[qid]`, provided the committed `67-WOUT-EDITS.json` equals a fresh emit (`table_drift_67`).

Nothing compares the ruled question to the table entry:
- The ruled question carries the after-size and sha prefix, for example `66080 B sha256 32dbf88d -> 66080 B sha256 dee2d169` for X03.
- The record header cites packet sha `22c26b81…`.
- The X13R packet addendum cites table sha `71cd2b7c…`.

None of these is read by code. `reasked_67` checks only that the re-ask record cites the sha of whatever file sits at `PACKET_REASK_67`. It never checks that the packet, or the re-ask question, describes the table's current X13 entry. No test pins the table's sha either: a grep of `tests/` finds neither `71cd2b7c` nor `94fffa16`.

**Failure scenario:** Phase 68 or 69 changes something that moves a terminal digest, for example a src change in the run path or a new `DERIVED_67` site in `test_run_service_entry.py`.
1. `test_the_phase_67_edits_table_is_the_emit_of_a_fresh_regeneration` goes red.
2. The operator runs `--emit67`, which rewrites `67-WOUT-EDITS.json`. That test goes green again.
3. `--apply67 X03` runs. `reasked_67` still admits X03 from the 2026-11-29 "Accept (Recommended)" section, `table_drift_67` is empty, and the new bytes are written.
4. `test_every_admitted_output_equals_a_fresh_regeneration` passes, because expected and tree moved together.

No verbatim ruling ever saw those bytes, which violates D67-02 and DOUT-01.

This is exactly the defect the X67-18 question described: "the old X13 'Accept' would still admit the new 4-edit X13". The fix was manual and per-id: an operator has to remember to add the id to `REASK_IDS_67`.

The only accidental pin is the X67-13 disarm leg (:2496, :2501). It hard-codes the tree hashes of CRASH (`d4f7bdc7`) and LEDGER (`5799463e`), so X07 and X13 would trip it. X02-X05, X08, X09, X12 and X15-X18 have no pin at all.

**Fix:** Bind each admitted section to the bytes it ruled. Do it in `phase_67_step` and in `apply_plan_67`, and make both fail closed. For example, parse the `-> <len> B sha256 <8hex>` clause from the section's verbatim question line and compare it with the after-bytes the step would write:

```python
_AFTER = re.compile(r"-> ([0-9]+) B sha256 ([0-9a-f]{8});")

def ruled_after_67(text: str) -> dict[str, tuple[int, str]]:
    """{id: (after length, after sha256 prefix)} from each section's question line."""
    ...  # one question line per section, else RecordError

# in phase_67_step / apply_plan_67, for each admitted qid:
after = question_bytes_67(table[qid], pre[path], fresh)
if (len(after), _sha(after)[:8]) != ruled[qid]:
    problems.append(f"{qid}: the table's after-bytes are not the bytes the ruling was shown")
```

The re-ask record supplies its own `ruled` entries for `REASK_IDS_67`. A stronger alternative is to have the record cite the full table sha and to check `_sha(raw)` against it. Then any re-emit is refused until a fresh ruling cites the new table. Add a load-bearing leg as well: change one emitted value in memory, and the step must report the problem.

## Warnings

### WR67-01: Committed Phase 67 halts are not gated by any test, and the committed-state leg of the re-ask test is dead

**File:** `tests/test_ems_v2_output_regen.py:2045, 1359-1369, 3142-3146`

**Issue:** `phase_67_step` discards the halt list (`admitted, _halts = reasked_67(...)`). `admitted_tree_problems`, and therefore `test_every_admitted_output_equals_a_fresh_regeneration`, never reports a halting committed record. Halts are enforced only inside `--apply67` (:2390).

The one leg that inspected the committed pair is guarded by `if committed is not None and reask is None:` (:3145). Since 91aae00e73 committed `67-WOUT-RULINGS-X13R.md`, that guard is always false. No test now asserts that the committed record plus re-ask yield exactly the 13 ruled ids with no halts.

**Failure scenario:** An appended or re-asked section records `"Stop"` or `Not ruled.` for an id that was never applied, for example a new section for X06. Under D67-03 the phase must stop. But every pytest gate stays green, because the step simply does not apply that id.

The same holds if a later edit leaves the committed re-ask record with an unrelated halting line outside its section. `_halt_reasons` scans every line, but nothing in pytest calls it on the committed text.

**Fix:** Add a committed-state test:
```python
def test_the_committed_phase_67_record_admits_the_ruled_ids_and_does_not_halt() -> None:
    record, _raw = committed_67()
    admitted, halts = reasked_67(record, *committed_reask_67())
    assert halts == []
    assert admitted == {"X02", "X03", "X04", "X05", "X07", "X08", "X09", "X12", "X13",
                        "X15", "X16", "X17", "X18"}
```
Also either make `phase_67_step` return the halts as problems, or delete the dead `reask is None` branch so that it no longer reads as coverage.

### WR67-02: `apply_plan_67` omits the START_COMMIT_67 precondition that `phase_67_step` enforces, so `--apply67` can write bytes the tree gate then rejects

**File:** `tests/test_ems_v2_output_regen.py:2086-2092` (compare :2056-2058)

**Issue:**
- `phase_67_step` refuses an admitted id whose `pre` bytes are not its START_COMMIT_67 bytes: "before X.. it is not its START_COMMIT_67 bytes".
- `apply_plan_67` has no such check. For a whole-file question, `question_bytes_67` returns `fresh["files"][path]` and ignores `before` (:2007-2008).

**Failure scenario:** A future `ADMISSION_CHAIN` row admits a ruled hand edit to `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (X02) after START_COMMIT_67.
1. `--apply67 X02` sees the tree equal to `pre`, and plans the fresh whole bytes.
2. It overwrites the chain-admitted ruled edit without refusing.

The harness test then fails afterwards, so the worktree was mutated by a write that should have been refused up front. For edit questions the same gap holds whenever the old lines happen to still match.

**Fix:** In `apply_plan_67`, before planning each id:
```python
if pre.get(path) != start_bytes_67(path):
    raise ApplyRefused(f"{path}: before {qid} it is not its START_COMMIT_67 bytes")
```
Add a negative leg to `test_apply67_writes_only_admitted_ids` with a planted `pre`.

### WR67-03: A pinned history-record line names a deleted test as its enforcer

**File:** `tests/test_run_service_entry_sources.py:483-486`; `docs/ems_v2/ems_v2_pin_split_record.md:19`

**Issue:** Phase 67 deleted `test_each_pin_is_checked_in_its_own_place`. But `_split_record_lines()` still requires the history record to carry `enforced_by: tests/test_run_service_entry_sources.py::test_each_pin_is_checked_in_its_own_place`, and `test_the_pin_split_record_states_the_ruled_split` asserts that line is present.

The suite now actively pins a record that names, as its enforcing check, a test that does not exist. That is the pattern CLAUDE.md § Threat models forbids: prose asserting a control with nothing behind it. The retirement record (`docs/ems_v2/ems_v2_pin_split_retired_record.md`, § Superseded prose) calls the split record dated history. It does not disclose that the record's `enforced_by` line is now dangling.

**Failure scenario:** A later reader or auditor follows `enforced_by` to find the control and finds nothing. Meanwhile a green test vouches for the line.

**Fix:** Leave the history record unedited (D67-08). Either:
- add a test in `tests/test_v67_repin.py` asserting that the named test is absent, with the retirement record stating that the line is dangling and superseded by `test_one_2_0_3_pin_governs_control_selection_and_applicability`; or
- add a line to the retirement record's § Superseded prose naming the dangling `enforced_by`, and extend `test_the_wsplit_retirement_record_states_the_retirement` to require it.

## Info

### IN67-01: The X67-13 disarm-leg expected strings are tree-hash literals

**File:** `tests/test_ems_v2_output_regen.py:2493-2502`

**Issue:** The strings embed the applied tree's hashes (`d4f7bdc7…`, `5799463e…`, `85cdad00…`). They are an accidental, partial byte pin, covering only X07 and X13 (see CR67-01). Any legitimate later regeneration needs them re-measured. The verifier could not establish that they were script-produced.

**Fix:** Derive them in the test from `_tree_bytes` and `_describe`, or replace them with a structural assertion: the set of path prefixes and the "before X.." markers.

### IN67-02: `record_problems` P7's `digest not in packet` clause is vacuous, and P6 is not section-scoped

**File:** `tests/test_v67_repin.py:263-274, 282`

**Issue:**
- P7: `digest` is always `_digest_shown(cp2_packet)` (:282), so `digest not in packet` can never be true. Only the `shown != ...` half of the check bears load.
- P6: the source-paragraph search uses the first `**Source.**` line anywhere in the record, not the one in the CP section.

**Fix:** Drop the vacuous clause, or pass the measured profile sha as `digest`. Scope P6 to the section, or to the preamble explicitly.

### IN67-03: The request and manifest schemas still point the pin at a file that now holds the superseded triple

**File:** `schemas/run_service_request.schema.json:26-28`; `schemas/run_service_manifest.schema.json:59-61`

**Issue:** `$comment`: "applicability_basis is in docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json". Its `ems_pin` is now 62a8955, which `test_ems_authority_supplied_as_the_authorization_is_refused` asserts is `SUPERSEDED_EMS_COMMIT`.

**Fix:** Update the comment to cite `EMS_PIN_2_0_3` in `run_service_request.py` and the retirement record.

### IN67-04: The new profile's embedded `approval` block names the Phase 23 ruling of 2026-09-19

**File:** `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json:2-9`

**Issue:** The block was copied as ruled (R67-05), so this is not a defect against the ruling. But anyone reading the profile file alone sees an approval that predates the document. Its true approval, CP2 at e02f8faa8d, appears only in `.planning/`.

**Fix:** None required under R67-05. Consider a sibling pointer record next to the profile that cites CP2.

### IN67-05: Some generation-2 tests silently read HEAD state or carry dead branches

**File:** `tests/test_ems_v2_output_regen.py:3002-3034, 2478-2480, 3258-3262`

**Issue:**
- `test_apply67_refuses_a_halting_record` patches `committed_67` but not `committed_reask_67`, so its "reaches regenerate" leg depends on the committed X13R record being well formed.
- The `if not admitted:` and `if raw is None:` branches are unreachable now that both records are committed.

**Fix:** Patch `committed_reask_67` to `(None, None)` in that test, and remove or explicitly mark the pre-ruling branches.

---

_Reviewed: 2026-12-01_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard (+ cross-file refusal paths)_
