---
phase: 27-certification-the-closing-review-gate
reviewed: 2026-09-26T00:00:00Z
depth: deep
files_reviewed: 10
files_reviewed_list:
  - src/hayes_verify/demo1a_reconciliation.py
  - src/hayes_verify/demo1a_profile_ancestry.py
  - tests/test_demo1a_demo0_byte_unchanged.py
  - tests/test_demo1a_reconciliation.py
  - tests/test_demo1a_evidence_acquisition.py
  - tests/test_demo1a_profile_ancestry.py
  - tests/test_demo1a_phase27_governance.py
  - tests/test_demo1a_certification_replay.py
  - tests/test_demo1a_certification.py
  - tests/test_demo1a_certification_gate_record.py
findings:
  critical: 5
  warning: 9
  info: 7
  total: 21
status: issues_found
---

# Phase 27: Code Review Report

**Reviewed:** 2026-09-26
**Depth:** deep
**Files Reviewed:** 10 (plus the related data records `docs/demo1a/DEMO_1A_CERTIFICATION.json`, `DEMO_1A_CERTIFYING_MEASUREMENT.json` and `DEMO_1A_RECONCILIATION_SUPERSESSION.json`)
**Status:** issues_found

## Summary

Scope was the diff `860f6aa110..HEAD` over the ten listed files. The two `src/` changes are a docstring reflow and a 26→34 declared-path pin; neither changes behaviour, and the eight new declared paths match exactly the eight non-planning files Phase 27 added (`git diff --name-status 860f6aa110 HEAD -- . ':!.planning'`). The four new test files pass at HEAD: 12, 30, 8 and 4 passed, each run on its own through `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`.

Passing is the problem. Taken together, the governance and certification checks fail open in five reproduced ways:

1. A certifying-suite failure can be left out of the measurement record.
2. The "only the two D2 residuals" bar can be self-certified.
3. A replay record from a shadowed interpreter (T-1-28), or one with a non-reproducing scenario, is accepted.
4. Since 3d976cda7d, a genuine developer ruling can be quietly removed from the record without any test failing.
5. A recorded selection that was never offered, or a derivation table that disagrees with `derive_dispositions`, goes undetected.

Every Critical below was reproduced **in memory** by scratch scripts outside the repository. They are under the session scratchpad: `repro.py`, `repro2.py` and `repro3.py`. Each script imports the test modules, loads the committed records, builds a tampered copy with `copy.deepcopy` or `str.replace`, and runs the helpers the tests themselves call. No file in the repository was written, and `evidence/` was confirmed absent afterwards.

Nothing in this review re-rules, questions or edits the 27-09 checkpoint ruling. The findings concern what the *tests* bind. They do not concern whether the recorded rulings are genuine.

The replay driver cannot write outside a redirected run root in-suite. `RUN_OUTPUT_ROOT` is read at call time (`demo1a_run_entrypoint.py:143`), and both driver tests redirect it. The one weak spot is `test_main_prints_canonical_json_and_returns_by_all_reproduce`, which has no redirect of its own (WR-07).

## Narrative Findings (AI reviewer)

## Critical Issues

### CR-01: A certifying-suite failure can be omitted from the measurement record and every check still passes

**File:** `tests/test_demo1a_certification_gate_record.py:837-868` (`_measurement_problems`); also `:961-974`, `:977-992`
**Issue:** `_measurement_problems` iterates only over `full_suite.failed_node_ids`. It parses `failed` out of `summary_line` and checks it against `full_suite.failed`, but it never checks `len(failed_node_ids) == failed`. As a result, "every certifying-suite failure attributed" is enforced only for the failures someone chose to list.

**Reproduced (repro.py, CR-01 leg):** take the committed measurement and remove the `DI-25-03b` node id from both `failed_node_ids` and `failure_classification`. Set `failures_only_the_two_d2_residuals = true`. `summary_line` still reads `3 failed, 3980 passed, 1 skipped …` with only 2 ids listed, and `_measurement_problems(...)` returns `[]`. The same is true of the inline assertions in the three tests that call it.

Failure scenario: a certifying run fails on a new test. Whoever writes the measurement lists only the known D2 residuals, and the certification gate stays green.

**Fix:**
```python
if len(failed_node_ids) != failed or len(set(failed_node_ids)) != failed:
    problems.append(
        f"full_suite.failed_node_ids has {len(failed_node_ids)} ids; summary says {failed} failed"
    )
```
Also add a planted-omission leg to `test_the_measurement_check_fires_on_a_planted_inconsistency`.

### CR-02: The v3.0 bar is computed against a residual set the measurement supplies itself

**File:** `tests/test_demo1a_certification_gate_record.py:870-882`, `:988-992`
**Issue:** `failures_only_the_two_d2_residuals` is checked against `measurement["v3_0_bar"]["v3_0_failed_node_ids"]`, a list inside the record being checked. Nothing binds that list to `certification["suite_bar"]["v3_0_failed_node_ids"]` or to `19-CLOSE-MEASUREMENTS.md`. `v3_0_bar.v3_0_passed` and `failures_outside_the_d2_residuals` are not checked at all.

**Reproduced (repro.py, CR-02 leg):** set `v3_0_failed_node_ids` to all three failed ids, `failures_only_the_two_d2_residuals = true`, `failures_outside_the_d2_residuals = []` and `v3_0_passed = 0`. `_measurement_problems(...)` returns `[]`.

Failure scenario: the bar reads "only the two D2 residuals" while a third failure is present.

**Fix:** in `_measurement_problems`:
- Require `v3_0_bar["v3_0_failed_node_ids"] == certification["suite_bar"]["v3_0_failed_node_ids"]` and `v3_0_bar["v3_0_passed"] == certification["suite_bar"]["v3_0_passed"]`.
- Compute `expected_passed_not_smaller` from `certification["suite_bar"]["v3_0_passed"]` rather than the literal `2481`.
- Require `failures_outside_the_d2_residuals == sorted(classification[n] for n in failed_node_ids if n not in v3_0_failed)` in record order.

### CR-03: Neither the certifying command nor the measurement check enforces T-1-28 or per-scenario reproduction

**File:** `tests/test_demo1a_certification_replay.py:124-201`; `tests/test_demo1a_certification_gate_record.py:1009-1028`
**Issue:** Two gaps, in the driver and in the record check.

(a) `main()` returns 0 whenever `record["all_reproduce"]` is true. It ignores:
- `hayes_verify_origin_in_repository`, which is computed and never enforced;
- `sealed` and `replay_exit_code`;
- the number of scenarios. `all_reproduce` starts `True`, so zero scenarios exit 0.

**Reproduced:** with `run_certification_replay` patched to return `{"hayes_verify_origin_in_repository": False, "scenarios": [], "all_reproduce": True}`, `main([])` returns `0`.

(b) `test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` checks `output["all_reproduce"]`, the scenario paths, the golden canonical digests, and `output_sha256`. But `output_sha256` is a digest of `output` itself, stored beside it, so the comparison is a digest compared to itself. The test never checks:
- `hayes_verify_origin_in_repository`;
- each `scenario["reproduces"]`;
- `replayed_stripped_sha256 == golden_stripped_sha256`;
- `golden_stripped_sha256` against a fresh strip of the golden;
- `sealed` or `replay_exit_code`.

**Reproduced (repro.py, CR-03 leg):** set `hayes_verify_origin_in_repository = false` and change scenario 0 to `reproduces=false`, `replayed_stripped_sha256="0"*64`, `replay_exit_code=3` and `sealed=false`. Then recompute `output_sha256`. Every assertion of that test still holds.

Failure scenario: the certifying command is run under the sibling-worktree shadow that CLAUDE.md measured, and the certification accepts the result.

**Fix:**
```python
# driver
all_reproduce = bool(scenarios) and len(scenarios) == len(CERTIFICATION_REPLAY_SCENARIOS) and all(
    s["reproduces"] and s["sealed"] for s in scenarios
)
# main
ok = record["all_reproduce"] and record["hayes_verify_origin_in_repository"]
return 0 if ok else 1
```
In the measurement test, assert `output["hayes_verify_origin_in_repository"] is True`. For each scenario, also assert:
- `reproduces is True` and `sealed is True`;
- `replayed_stripped_sha256 == golden_stripped_sha256 == document_sha256(strip_volatile_fields(golden, pointers=_GOLDEN_REPRODUCTION_IGNORED_POINTERS))`;
- `ignored_pointers == sorted(_GOLDEN_REPRODUCTION_IGNORED_POINTERS)`.

### CR-04: Since 3d976cda7d, a genuine ruling can be un-recorded and every record-state test still passes

**File:** `tests/test_demo1a_certification_gate_record.py:633-665`, `:750-767` (commit 3d976cda7d)
**Issue:** The generalisation derives each test's expectation from `ruled_selection(text)`, which reads the record under test. The parser test now accepts any mix of ruled and unruled items. The derivation test's committed-record leg is a tautology, because `derive_dispositions` returns the sentinel exactly when `ruled_selection(...).get(id) is None` (`:506-509`), so `(derived == SENTINEL) == is_unruled` cannot fail for any record.

The tests were made to hold "before and after" the ruling, so now they pin neither state. CLAUDE.md § "Never re-open a genuinely-performed checkpoint" (severity: blocking) forbids un-recording a ruling that was given. After e92a5c7ad6, no test enforces that for 27-09.

**Reproduced (repro3.py):** replace CERT's three ruled lines in the committed record text with `NOT YET RULED`. Every assertion from the record-state tests still holds:
- names in order: True;
- sections: True;
- shape problems: `[]`;
- parser leg: True, with `['RULING_SECTION_NOT_YET_RULED: 1']`;
- derivation leg: True.

CERT now derives `NOT YET RULED`.

**Fix:** Add a monotonicity pin against the commit that recorded the rulings. This only pins the record against its own history and authors nothing:
```python
RULING_RECORD_COMMIT = "e92a5c7ad6..."  # full SHA
def test_no_recorded_ruling_has_been_unrecorded_or_altered() -> None:
    at_ruling = _git_show_text(RULING_RECORD_COMMIT, RECORD_REL_PATH)
    then, now = ruled_selection(at_ruling), ruled_selection(_read_record())
    then_notes, now_notes = ruled_notes(at_ruling), ruled_notes(_read_record())
    for item_id, selected in then.items():
        if selected is not None:
            assert now.get(item_id) == selected, item_id
            assert now_notes.get(item_id) == then_notes.get(item_id), item_id
```
Also replace the tautological derivation leg with a comparison against an independent source; see CR-05.

### CR-05: The recorded "Options offered", the selected label and the mechanical derivation table are bound by no test

**File:** `tests/test_demo1a_certification_gate_record.py:323-333` (`_ruling_body_problems`), `:1495-1497` (`_OPTIONS_OFFERED_RE`, defined and never used)
**Issue:**
- The checkpoint record's `**Options offered, in order:**` line is never compared with `offered_options(item_id)`. The regex written for that check is dead code.
- The selected label is never checked to be one of the offered labels or `Other`.
- The `## Disposition derivation (orchestrator, mechanical)` table, which says it holds "Values printed by `derive_dispositions`", is never compared with `derive_dispositions(text, certification)`.

Under CLAUDE.md, that table heading is prose asserting a control that nothing enforces.

**Reproduced (repro2.py):** in the in-memory record, change CERT's offered line to `` `Accept as build record (Recommended)` ``, the selection to `"Accept as build record (Recommended)"`, and the table's CERT row selection to `Accept`. Every record test still passes: names/order True, shape `[]`, parser leg True. But the selected label is not an offered option (`False`), and `derive_dispositions` now gives CERT `REJECTED` while the table still says `ACCEPTED`.

(The committed record is consistent today. `derive_dispositions` over HEAD reproduces the table exactly. The defect is that nothing would notice if it drifted.)

**Fix:** add three checks:
1. For each item with a record section, parse `_OPTIONS_OFFERED_RE` and assert it equals `"; ".join(f"`{l}`" for l in offered_options(item_id))`.
2. For each ruled item, assert `selected in offered_options(item_id) + ("Other",)`, or allow `Type it via Other`/`Other` explicitly per item.
3. Parse the derivation table rows (`| <id> | <selected> | <disposition> |`) and assert `{id: disposition} == derive_dispositions(text, certification)` and `{id: selected} == ruled_selection(text)`, over exactly `all_item_ids`.

## Warnings

### WR-01: The non-reproduction negative control passes without its planted marker

**File:** `tests/test_demo1a_certification_replay.py:240-275`
**Issue:** `_fake_replay` returns a deep copy of the golden. The golden already carries `_PHASE_TWENTY_SIX_GOLDEN_KNOWN_LIMITATIONS`, and the driver then applies `_with_golden_known_limitations` a second time, so the limitation entries are duplicated. That duplication is enough on its own to make every scenario non-reproducing.

**Reproduced (repro.py):** `_golden_reproduces(golden, _with_golden_known_limitations(copy.deepcopy(golden)))` is `False` for all three goldens.

The `PLANTED_NON_REPRODUCTION_MARKER` is therefore not what the control proves, and a driver that compared the wrong fields would still pass it.

**Fix:** have the fake return a package with the golden amendment removed, so an unmodified fake would reproduce. Then assert that an unplanted fake gives `reproduces is True` and that the planted one gives `False`.

### WR-02: `test_the_markdown_check_fires_on_an_edited_view` is a tautology

**File:** `tests/test_demo1a_certification.py:725-730`
**Issue:** It asserts `rendered + "EDITED BY HAND\n" != rendered`, which is true for any string. It never runs the real comparison from `test_the_markdown_view_is_generated_from_the_record`. A renderer that ignored its input, or a check changed to `in` or `startswith`, would still pass.

**Fix:** factor out `_markdown_problems(view_text, record) -> list[str]` and use it in the real test. Then assert that it reports nothing for the rendered synthetic view and reports a problem for the edited view, including an edit in the middle of the text.

### WR-03: A debt-register entry outside the two pinned maps gets no disposition check

**File:** `tests/test_demo1a_certification.py:590-634`
**Issue:** The disposition checks loop only over `_DEBT_ITEM_FAILURE_IDS` and `_DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES`. No assertion ties the union of their keys to `set(register)`, and register dispositions are never checked against `DISPOSITIONS`.

Failure scenario: someone adds `## DI-26-11: …` to `deferred-items.md` and a register row with `"disposition": "ANYTHING"`. The test passes, despite its docstring saying the disposition is "derived by rule rather than accepted by assertion".

**Fix:** `assert set(_DEBT_ITEM_FAILURE_IDS) | set(_DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES) == set(register)` and `assert all(e["disposition"] in DISPOSITIONS for e in register.values())`.

### WR-04: "Exactly one disposition" is not enforced; duplicate ledger lines silently take the last one

**File:** `tests/test_demo1a_certification.py:297-308`, `:566-587`
**Issue:** `_ledger_dispositions` builds a dict, so a second `DISPOSITION DI-25-03b …` line appended to the append-only ledger overwrites the first. `by_node` collapses the same way.

Failure scenario: the ledger carries two contradictory dispositions for one failure, and the test named `…has_exactly_one_disposition` passes.

**Fix:** collect the matches into a list, then assert that the failure ids and the node ids are each unique before building the maps.

### WR-05: The packet's v3.0-bar pin is satisfied by any `true`/`false` anywhere in the packet

**File:** `tests/test_demo1a_certification_gate_record.py:1766-1769`
**Issue:** `assert token in packet_text` for `"true"`/`"false"` holds on almost any prose; 6 lines in the current packet contain one of them. The bar values are not bound.

**Fix:** assert the exact rendered lines, for example `f"passed_not_smaller: {json.dumps(v3_0_bar['passed_not_smaller'])}"`, inside the CERT material section returned by `_packet_sections`.

### WR-06: The packet-fidelity negative control exercises a helper that no real-path test calls

**File:** `tests/test_demo1a_certification_gate_record.py:1530-1577`, `:1773-1815`
**Issue:** `_packet_fidelity_problems` is proven to fire on a synthetic packet, but it is never applied to the committed packet. The real packet is checked by separate inline copies of the same logic (`:1639-1670`, `:1672-1687`, `:1733-1742`). A later edit to one copy leaves the negative control proving the other, so any drift passes.

**Fix:** add `assert _packet_fidelity_problems(_read_packet(), *args) == []` and have the inline tests call the helper rather than restate it.

### WR-07: The `main()` test relies on a `raising=False` module patch and has no run-root redirect

**File:** `tests/test_demo1a_certification_replay.py:278-306`
**Issue:** The patch goes through `sys.modules[__name__]` with `raising=False`. If that lookup ever resolves to a module object other than `main`'s globals (for example under `--import-mode=importlib` with a duplicate import), the patch silently creates a new attribute. `main()` would then run the real replay with the un-redirected `RUN_OUTPUT_ROOT` and write `evidence/demo1a_runs/…` in-suite, which the design forbids (H11).

**Fix:** `monkeypatch.setitem(main.__globals__, "run_certification_replay", fake)` without `raising=False`, plus `monkeypatch.setattr(entrypoint, "RUN_OUTPUT_ROOT", tmp_path / "runs")` as defence in depth.

### WR-08: Phase 27 governance checks depend on ambient `core.autocrlf` and the stat cache, which 27-01 set out to remove

**File:** `tests/test_demo1a_phase27_governance.py:259-281` (through `_git_diff_quiet`)
**Issue:** `_git_diff_quiet` runs with `GIT_CONFIG_NOSYSTEM=1`, so the effective setting is the repository-local `core.autocrlf=false` (measured with `git config --show-origin`). `git -c core.autocrlf=false hash-object -- generated/demo/demo_0_external_target_criteria.json` gives `8e696abd…`, but the committed blob is `9be5952c…`. `test_no_demo0_artifact_has_changed_since_v3_0` passes only because the index stat entry is clean. A touch or index refresh re-hashes the file and the test fails, which recreates DI-25-01 in a new gate. The check also cannot see a new untracked file under `generated/demo` or `docs/demo`.

**Fix:** pass `-c core.autocrlf=true` (the D27-12 pin) to this diff, or compare `_pinned_hash_object` per tracked path. Also add `git ls-files --others --exclude-standard -- generated/demo docs/demo` and assert that it prints nothing.

### WR-09: The summary-line grammar cannot parse a run with no failures

**File:** `tests/test_demo1a_certification_gate_record.py:172-174`, `:775-783`
**Issue:** The regex requires `(\d+) failed, `. A clean certifying run prints `3983 passed, 1 skipped in …` and trips the parse assertion, and so do runs with `errors`, `xfailed` or `deselected` clauses. The comment implies only `skipped` is optional. This fails closed, but it means a future clean run cannot be recorded without editing the gate, which is exactly the kind of edit that weakens it.

**Fix:** parse each `N <word>` clause of the line into a dict. Require the known words, default `failed`/`skipped` to 0, and flag unknown clauses (errors, xpassed) as problems.

## Info

### IN-01: Leg (a) of the moved-path test compares a commit with itself

**File:** `tests/test_demo1a_reconciliation.py:827`
**Issue:** `row["branch_blob"]` is built by `m.build_record` from `walk_blobs(BRANCH_MEASUREMENT_COMMIT)` (`demo1a_reconciliation.py:1342`). The test compares it with `ls-tree BRANCH_MEASUREMENT_COMMIT`, the same immutable source, so the leg cannot fail. Leg (b), HEAD against the supersession record, is the real check.
**Fix:** drop leg (a) or restate it as a check that the module and test constants agree (`fresh_record["branch_measurement_commit"] == BRANCH_MEASUREMENT_COMMIT`).

### IN-02: The T-27-03 source-inspection pins are narrower than their names

**File:** `tests/test_demo1a_demo0_byte_unchanged.py:441-452`; `tests/test_demo1a_reconciliation.py:362-376`
**Issue:** Both inspect only named functions and match only the spelling `_git("hash-object"`. A new ambient `hash-object` read elsewhere in the file, or one spelled `_git('hash-object'` or `_git_text(["hash-object"`, would pass. The reconciliation check requires `_pinned_hash_objects(` in the untracked-row test but does not forbid an ambient read there.
**Fix:** walk the whole module AST for `"hash-object"` string constants and assert that each lives inside `_pinned_hash_object(s)`, `_hash_object_of_bytes`, or the one allowed forbidden-digest site.

### IN-03: The digest check's "missing entry" branch is unreachable from the real test

**File:** `tests/test_demo1a_certification.py:520-540`, `:561-563`
**Issue:** `blob_by_path` is built from the record's own entries, so a dropped entry can never be reported as missing on the real path. The negative control covers a case the real test never produces. Group membership is covered separately at `:510-517`.
**Fix:** build `blob_by_path` from `EXPECTED_GROUP_PATHS` instead of the record.

### IN-04: A known-limitation `test` citation resolves to any function name

**File:** `tests/test_demo1a_certification.py:470-476`, `:678-679`
**Issue:** `_defined_test_names` returns every `def` in the file (`ast.walk`, including helpers and nested functions), so a citation to `_load` or a nested helper resolves.
**Fix:** restrict it to top-level or class-level names starting with `test_`, as `_test_function_names` in the governance file does.

### IN-05: The notes grammar cannot hold a verbatim note that contains `"`

**File:** `tests/test_demo1a_certification_gate_record.py:156-158`
**Issue:** `"(?:[^"]*)"` rejects any note containing a double quote, so a developer's verbatim text with a quote cannot be recorded without altering it. This fails closed through the shape check.
**Fix:** match `"(.*)"$` (greedy to the end of the line), or document the escaping rule.

### IN-06: Measurement and certification may trail the recorded UNFIXED-DI-25-03b notes

**File:** `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` (`certifying_commit` `f8d913d32d`, 3 failed); `docs/demo1a/DEMO_1A_CERTIFICATION.json` (DI-25-03b `UNFIXED_WITHIN_RULES`)
**Issue:** The recorded free-text notes for UNFIXED-DI-25-03b say that a certifying run is "to be repeated at 074858bff6". No test in scope can observe whether that re-measurement exists. This is flagged for the orchestrator only. It is not a comment on the ruling, and the ruling needs no change.
**Fix:** none in the tests. If a re-measurement is produced, record it beside the existing one; do not overwrite it.

### IN-07: The no-test-deleted check keys on `path::name`

**File:** `tests/test_demo1a_phase27_governance.py:138-166`
**Issue:** Two classes in one file with the same `test_*` method name collapse to one entry, so deleting one of them goes unseen. A test body reduced to `pass` also passes, since only presence is checked.
**Fix:** key on `path::Class::name`. Content weakening is covered by `tests_modified_since_phase_start` only for files with `M` status.

---

_Reviewed: 2026-09-26_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
