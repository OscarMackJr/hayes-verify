---
phase: 28-w1-diagnosis-blocking-ruling
reviewed: 2026-09-27T22:00:00Z
depth: standard
files_reviewed: 8
files_reviewed_list:
  - tests/test_demo1a_w1_diagnosis.py
  - tests/test_demo1a_profile_records.py
  - tests/test_demo1a_phase28_governance.py
  - tests/test_demo1a_w1_gate_record.py
  - tests/test_demo1a_profile_ancestry.py
  - docs/demo1b/DEMO_1B_W1_PREDICTION.json
  - docs/demo1b/DEMO_1B_W1_PREDICTION.md
  - docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md
findings:
  critical: 1
  warning: 11
  info: 9
  total: 21
status: issues_found
---

# Phase 28: Code Review Report

**Reviewed:** 2026-09-27T22:00:00Z
**Depth:** standard
**Files Reviewed:** 8
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

I reviewed the six new Phase 28 files in full. For `tests/test_demo1a_profile_records.py` and `tests/test_demo1a_profile_ancestry.py`, I reviewed only the lines changed since `59b8e0913d`. The review was read-only: I ran no pytest, because a full-suite run is in progress. I used `git diff`/`git log`/`git show` and one `./.venv/Scripts/python.exe` snippet that reads the Phase 26 golden package's keys.

I checked the invariants these tests guard against the tree. They hold today:
- no `src/`, `schemas/` or `docs/demo1a/` change since the phase base `3e39b43f9e`;
- the prediction blob is unchanged;
- the pre-prediction window `3e39b43f9e..bb3c009e3a` holds three diffed commits and no transport path;
- the golden package binds the same EMS pin and profile digest as the prediction.

The findings are about **fail-open enforcement**: checks that would stay green if the invariant they claim to guard were broken, and doc claims that cite a test which does not assert them. The one Critical is the D28-06 no-write sweep, the enforcing check the `../ems` threat row names. It is purely syntactic and sees only direct calls. The governance file it scans already reaches git write verbs through imported helpers (`hash-object -w`, `commit-tree`, `init`), and the sweep reports `{}`. So the diagnosis record's statement that no Phase 28 test "ever reaches a write-capable call" is false as written, and the check cannot detect the D28-06 case of "subprocess git write verbs" reached through a helper.

I did not assess the committed developer rulings in `28-CHECKPOINT-W1-GATE.md`. The gate-record findings below concern only the tests' ability to detect a malformed record.

## Critical Issues

### CR-01: The D28-06 no-write sweep is fail-open for any write reached through an imported helper, and the scanned file already does this

**File:** `tests/test_demo1a_phase28_governance.py:111-154`, `:39`, `:496-517`, `:613`; `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:127-133`

**Issue:** `write_capable_sites` flags a call only by the callee's own name: the `func.id`/`func.attr` in `FORBIDDEN_CALL_NAMES`, a one-positional-arg `.replace`, or `subprocess.<run-name>`. It does not follow imports, and it does not look at the arguments passed to helpers. The scanned file `test_demo1a_phase28_governance.py` imports `_init_throwaway` and `_commit_files_in_throwaway` (line 39), and calls them at lines 496-517 and 613. Those helpers run `git init`, `git hash-object -w` and `git commit-tree` through `subprocess.run`, via `test_demo1a_readonly_proof._throwaway_git`. `scan_declared_surface()` still returns `{}`. So:

- D28-06 names "subprocess git write verbs" as a shape the named test must catch. A git write verb passed as a string argument to any helper is invisible to the sweep.
- `DEMO_1B_W1_DIAGNOSIS.md:129-130` says no Phase 28 test "ever reaches a write-capable call or a write-capable import that could reach the EMS root". It cites this sweep as proof. The sweep cannot prove "reaches", only "spells directly".
- Here is a concrete fail-open. Any of the following in a scanned file keeps `test_no_write_no_phase_twenty_eight_file_makes_a_write_capable_call` green:
  - `_commit_files_in_throwaway(EMS_ROOT, ...)`
  - `entrypoint.main([... "--run-root", str(EMS_ROOT / "x")])` (`entrypoint` is imported at line 47)
  - `p.replace(target=EMS_ROOT / "y")` (keyword form; line 141 requires `not node.keywords`)
  - `Path.replace(p, EMS_ROOT / "y")` (two positional arguments)
  - `io.FileIO(EMS_ROOT / "x", "w")`
  - `getattr(p, "write_text")("y")`
  - `sys.modules["subprocess"].run([...])`

Today's git helpers are covered at runtime by `_throwaway_git`'s three assertions, which is why the invariant currently holds. But that guard is not the check the threat row names, and it covers nothing for `entrypoint.main` or plain Python file writes.

**Fix:** Make the check match its claim. Pick one, or narrow the prose to "direct calls" and add the second control:
```python
# 1. Import allowlist: every name a scanned file imports from another tests/ module, or from
#    hayes_verify, must be in a pinned allowlist whose members are each proven write-free
#    or tmp_path-guarded.
ALLOWED_TEST_HELPER_IMPORTS = frozenset({"_throwaway_git", "_init_throwaway",
                                         "_commit_files_in_throwaway"})  # all routed via _throwaway_git
ALLOWED_HAYES_ATTRIBUTE_READS = {"entrypoint": frozenset({"EXIT_OK"})}   # attribute reads only, never calls

def imported_helper_problems(tree): ...
# 2. Flag any Call whose func is a bare getattr(...) result or a sys.modules subscript,
#    `.replace` with any keyword, `io.FileIO`/`io.open`, and any call whose name is an
#    imported test helper not in the allowlist.
```
Add `_FORBIDDEN_SOURCES` negative controls for each shape above: `p.replace(target=...)`, `Path.replace(p, x)`, `io.FileIO(...)`, `entrypoint.main([...])`, `_commit_files_in_throwaway(EMS_ROOT, ...)`. Then reword `DEMO_1B_W1_DIAGNOSIS.md:129-130` to exactly what the check proves.

## Warnings

### WR-01: The no-write sweep's completeness test misses a file Phase 28 edited

**File:** `tests/test_demo1a_phase28_governance.py:58-78, 239-247`; `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:129`

**Issue:** Commit `a4fca61c79` (Phase 28) edited `tests/test_demo1a_profile_ancestry.py::test_the_declared_phase_twenty_two_and_twenty_three_paths_cover_the_new_demo1a_paths_at_head`. That file and function are in neither `PHASE_TWENTY_EIGHT_SCANNED_FILES` nor `PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS`. `test_no_write_every_phase_twenty_eight_test_file_is_scanned` only globs `test_demo1a_w1_*.py` / `test_demo1a_phase28_*.py`, so edits to older files are invisible to it. The docstring says it "proves this set is complete against the files actually on disk", but it only proves completeness against two name shapes. The record's "No Phase 28 test or source file" therefore overclaims.

**Fix:** Add the edited function to `PHASE_TWENTY_EIGHT_SCANNED_FUNCTIONS`. Also derive the phase surface from history: diff `PHASE_TWENTY_EIGHT_BASE_COMMIT..HEAD` through `reader.diff_tree_blobs` over first-parent commits, restricted to `tests/` and `src/`, and assert that every changed `.py` path is either scanned in full or has each changed top-level `def` declared.

### WR-02: "Never edited since the prediction commit" is checked only at the endpoints

**File:** `tests/test_demo1a_phase28_governance.py:314-319`

**Issue:** `test_prediction_files_are_unchanged_since_the_prediction_commit` compares the blob at HEAD with the blob at `PREDICTION_COMMIT`. If a commit edits the prediction and a later commit restores it, the test stays green. D28-10 ("The original is never edited") and the module docstring ("has never been edited since") claim more than this.

**Fix:** Walk `HEAD` back to `PREDICTION_COMMIT`, reusing the `transport_path_commits_not_after` stack/visited shape, and assert that no commit's first-parent `diff_tree_blobs` contains `PREDICTION_JSON_PATH` or `PREDICTION_PROSE_PATH`. Add a throwaway-history negative control with an edit-then-revert.

### WR-03: The predicted refusal position and refusing check are committed but never verified

**File:** `tests/test_demo1a_phase28_governance.py:322-347`; `docs/demo1b/DEMO_1B_W1_PREDICTION.json` (`predicted_refusal_position`, `predicted_refusing_check`, per control)

**Issue:** D28-07 requires each control's "reason code and refusal position". `test_prediction_agrees_with_the_resolver_at_the_pin` checks `predicted_refusal_code`, `predicted_applicability` and `predicted_outcome` only. No test reads `predicted_refusal_position` or `predicted_refusing_check`. A prediction reading position 5 or the wrong function would pass every pin. The same goes for `approved_profile.path` and the `target` block: nothing ties them to `APPROVED_PROFILE_PATH` or to the ruled target in CLAUDE.md § Scope amendment.

**Fix:** In the resolver-agreement test, add:
```python
walk = _return_names(r._entry_refusal)   # or import ENTRY_REFUSAL_WALK from the diagnosis module
assert walk[control["predicted_refusal_position"] - 1] == record["code"]
assert walk.count(record["code"]) == 1  # position is unambiguous for this code
assert control["predicted_refusing_check"] == (
    "src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal")
```
Also assert `prediction["approved_profile"]["path"]` equals the profile path, and pin `prediction["target"]` to the ruled URL and SHA.

### WR-04: The golden-package agreement never checks that the golden run had the same EMS pin and profile

**File:** `tests/test_demo1a_phase28_governance.py:350-365`

**Issue:** The test compares outcomes, condition codes, `per_state_counts` and `run_status`. It never checks `golden["authority_binding"]["ems_commit"]` or `golden["authority_binding"]["supported_control_profile_sha256"]` against `prediction["ems_pin"]` and `prediction["approved_profile"]["document_sha256"]`. They match today (checked by hand: `62a8955d…` and `347364b8…`). But if the golden were regenerated at another pin or profile, the "independent" corroboration would silently become agreement with a different configuration. `exit_code` is compared only to the constant `EXIT_OK`, because the golden package carries no exit code.

**Fix:**
```python
assert golden["authority_binding"]["ems_commit"] == prediction["ems_pin"]
assert (golden["authority_binding"]["supported_control_profile_sha256"]
        == prediction["approved_profile"]["document_sha256"])
assert set(golden_by_id) == {c["control_id"] for c in prediction["controls"]}
```

### WR-05: `test_legs_leave_the_admitted_document_unmutated` tests only its own deep copies

**File:** `tests/test_demo1a_w1_diagnosis.py:341-365`; cited at `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:89-93`

**Issue:** The test re-implements the Leg 2 and Path B mutations on copies it made itself, then checks that the original's digest did not change. That proves only that `copy.deepcopy` works. It does not exercise `test_legs_two_...` or `test_path_b_...`. If `copy.deepcopy` were deleted from either of those tests, this test would stay green. `_read_admitted_authority` has no cache, so each call re-parses from the git blob, and the final "fresh re-read" assertion cannot fail either. The record cites this test as proof the rule "is never written back to the admitted document".

**Fix:** Share one mutation helper between the legs and this test. For example, `_leg_two_mutated(document) -> (mutated_document, entry)` and `_path_b_mutated(document)`: the leg tests call them, this test calls the same helpers and asserts the original digest is unchanged. Add an AST check that inside the leg/Path B tests, every subscript assignment's base traces to a `copy.deepcopy` result. Alternatively, reword the record to say what is actually proven.

### WR-06: The ruling-shape check's negative control bypasses the function under test

**File:** `tests/test_demo1a_w1_gate_record.py:187-202, 417-447`

**Issue:** `test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance` asserts `_record_shape_problems(record) == []`. Its docstring says the next test "proves it actually fires on a malformed ruled body, so passing here is not vacuous". But `test_checkpoint_shape_check_fires_on_a_malformed_ruling` calls the imported `_ruling_body_problems` directly for both malformed bodies. Only the missing-section case goes through `_record_shape_problems`. A mutant that changes line 199 to `if body.strip():` (skip every non-empty body) survives all 15 tests. The record is now ruled, so this is the only test checking the committed ruling bodies' Provenance and notes lines.

**Fix:** Build the malformed variants as whole records and route them through `_record_shape_problems`:
```python
bad = _ruled_variant(_synthetic_record()).replace("**Provenance:**", "**Source:**", 1)
assert any("Provenance" in p for p in _record_shape_problems(bad))
unquoted = _ruled_variant(_synthetic_record()).replace('"SYNTHETIC-OPTION"', "SYNTHETIC-OPTION", 1)
assert any("Option selected" in p for p in _record_shape_problems(unquoted))
```

### WR-07: An `Other` selection is never required to carry its free-text notes

**File:** `tests/test_demo1a_w1_gate_record.py:211-233`

**Issue:** The record's own rule (`28-CHECKPOINT-W1-GATE.md:21-22`) is "A free-text answer is recorded as the option `Other`, with the text in the notes." `_asked_item_problems` accepts `selected == "Other"` without checking notes. A ruling recorded as `"Other"` with `**Free-text notes (verbatim):** none` passes every test, which loses the developer's actual answer. There is also no negative control for the "selection is not offered or Other" branch (line 231-232).

**Fix:** Import `ruled_notes`, which the module docstring already claims is imported. Add a problem when `selected == "Other" and ruled_notes(text).get(item_id) is None`. Add in-memory negative controls for an asked item selected as `"SYNTHETIC-OPTION"`, and for `"Other"` with notes `none`.

### WR-08: Packet header and question fidelity match by substring, so the 12-character header limit is never enforced on the packet

**File:** `tests/test_demo1a_w1_gate_record.py:346-351, 519-522`

**Issue:** `_gate_packet_fidelity_problems` uses `header_line not in body` and `question_line not in body`. A packet line `**Header:** Transport and live run` contains `**Header:** Transport` and passes. So does a question with appended text, including a recommendation phrased without the word "recommend". `test_checkpoint_every_header_is_at_most_twelve_characters` checks only the `ITEM_HEADERS` constant, never the packet. The AskUserQuestion header limit therefore has no check on the text that is actually presented.

**Fix:** Match whole lines:
```python
lines = body.split("\n")
if lines.count(header_line) != 1 or any(l.startswith("**Header:**") and l != header_line for l in lines): ...
if lines.count(question_line) != 1 or any(l.startswith("**Question:**") and l != question_line for l in lines): ...
```
Add negative controls that append text to the header line and to the question line.

### WR-09: The run-level claim cites a test that asserts neither `run_status` nor `per_state_counts`

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:118-125`

**Issue:** The record says a sealed run reports UNSUPPORTED 21, `run_status: NO_CONTROL_RESOLVED` and `exit_code: 0` "all at once, never one without the other". It cites `tests/test_demo1a_run_entrypoint.py::test_a_fixture_run_seals_a_schema_valid_package`. That test (`test_demo1a_run_entrypoint.py:233-238`) asserts schema validity, `seal.written` and `exit_code == EXIT_OK` only. No cited test asserts the conjunction for a single run. The `RESOLVED_OUTCOME_TOKENS` claim (line 121-124) cites nothing. The golden comparison checks `run_status` and counts, but on a stored package with no exit code (see WR-04).

**Fix:** Add a test, cited here, that runs `_drive_fixture_run` once and asserts `result["package"]["run_status"] == "NO_CONTROL_RESOLVED"`, `result["package"]["per_state_counts"] == EXPECTED_PER_STATE_COUNTS` and `result["exit_code"] == EXIT_OK` together. Add a pin that `demo1a_control_evaluators.RESOLVED_OUTCOME_TOKENS == ("PASS", "FAIL", "NOT_APPLICABLE")`.

### WR-10: The position table claims its predicates are asserted, but only the order of the returned codes is checked

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:19-35`; `tests/test_demo1a_w1_diagnosis.py:162-187, 263-273`

**Issue:** The record says the cited test "asserts the AST return order ... against this exact table". The table's Predicate column (`_control_entry_well_formed`, `_not_applicable_rule_present`, …) is not asserted. `_return_names` records only the returned expression, never the guarding `if` test. Swapping `_not_applicable_rule_present` for another predicate at position 4 leaves the test green while the table's "position 4 = `_not_applicable_rule_present`" becomes false.

**Fix:** Extend the walk to pairs of `(guard predicate name, return name)` by walking `ast.If` nodes whose body is a single `Return`. Pin the table as `ENTRY_REFUSAL_GUARDS = (("_control_entry_well_formed", "EMS_CONTROL_ENTRY_MALFORMED"), ...)`. Alternatively, reword the record to "asserts the return-code order".

### WR-11: "Phase 28 files no new or changed request" has no byte-stability check

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:109-114`; `tests/test_demo1a_profile_records.py:505-514`

**Issue:** The two cited tests prove the committed register equals its regeneration, and that the 21 profiled ids are a subset of the regenerated `EMSREQ-APPLIC-RULES` rows. Neither proves the register is unchanged since the phase base. If someone edited the condition map or candidate and regenerated the register, adding or changing requests, both tests would stay green. The new test's docstring ("the register stays byte-stable") claims what it does not check. Today `git diff 3e39b43f9e HEAD -- docs/demo1a/` is empty, so the invariant holds, but nothing enforces it.

**Fix:** Pin the register blob, the same way the prediction is pinned:
```python
base_blobs = reader.walk_blobs(PHASE_TWENTY_EIGHT_BASE_COMMIT, repository_root=REPO_ROOT)
head_blobs = reader.walk_blobs(reader.resolve_head_commit(repository_root=REPO_ROOT), repository_root=REPO_ROOT)
assert head_blobs[REQUESTS_PATH][1] == base_blobs[REQUESTS_PATH][1]
```
Cite that test in the record.

## Info

### IN-01: Most `FORBIDDEN_CALL_NAMES` entries have no negative control

**File:** `tests/test_demo1a_phase28_governance.py:84-104, 192-206`

**Issue:** `_FORBIDDEN_SOURCES` exercises `open`, `write_text`, `write_bytes`, `mkdir`, `unlink`, `rename`, `replace`, the `os`/`shutil`/`subprocess` imports, `__import__` and the Attribute-receiver `subprocess.run`. None of these has a negative control:
- the call names `touch`, `rmdir`, `symlink_to`, `hardlink_to`, `chmod`, `system`, `popen`, `import_module`, `eval`, `exec`;
- the `importlib` and `tempfile` imports;
- the `Name`-receiver `subprocess.Popen` branch.

Deleting any of them from the sets goes unnoticed.

**Fix:** Parametrize the negative control over every member of `FORBIDDEN_CALL_NAMES`, `FORBIDDEN_IMPORT_ROOTS` and `SUBPROCESS_RUN_NAMES`, generated from the sets themselves.

### IN-02: The instruction to Phases 29-30 about module naming is close to moot

**File:** `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md:140-143`; `tests/test_demo1a_phase28_governance.py:372-376, 457-461`

**Issue:** The walker never diffs a descendant of `PREDICTION_COMMIT`. On linear history, no Phase 29-30 commit can ever be reported, whatever it is named. Naming matters only for a branch forked before the prediction and merged later. The record's "must name their transport/live modules … to match it" suggests a forward-looking control that mostly does not exist. Also, D28-09's wording is "every commit that touches". The walker deliberately scopes to post-base commits, and the two widenable schemas were touched before the prediction in pre-base history. That scope is sound but should be stated.

**Fix:** Reword so the record says that for linear history the walk is a one-time historical check of the window `3e39b43f9e..bb3c009e3a`, and name the pre-base carve-out.

### IN-03: No negative control for a pre-prediction commit reachable only through a post-prediction merge

**File:** `tests/test_demo1a_phase28_governance.py:457-461, 586-622`

**Issue:** The in-code comment claims that case is found. No throwaway-history test builds B -> P -> M, where M merges a side branch X forked from B that touches a transport path.

**Fix:** Add that history and assert that `X` is reported.

### IN-04: The exit-code paragraph rule is coarse and depends on phrasing

**File:** `tests/test_demo1a_phase28_governance.py:724-733`

**Issue:**
- Paragraph granularity lets one bullet mentioning `NO_CONTROL_RESOLVED` whitelist every other bullet in the same unbroken list.
- The regex `exit[ _]code` misses "exit status", "exits 0" and "exit-code".

**Fix:** Evaluate each bullet or list item separately, and widen the regex to `(?i)exit(?:[ _-]?(?:code|status)|s\s+(?:with\s+)?0)`.

### IN-05: The "packet opens with" check is fail-open on CRLF

**File:** `tests/test_demo1a_w1_gate_record.py:531-534`

**Issue:** `packet_text.split("\n\n", 1)[0]` finds no `\n\n` in a CRLF file, so the "first paragraph" becomes the whole packet and the check passes wherever the sentence appears.

**Fix:** Normalise `\r\n` first, or assert `b"\r" not in` the packet bytes.

### IN-06: Several pins compare a literal with itself

**File:** `tests/test_demo1a_w1_diagnosis.py:268-269`; `tests/test_demo1a_phase28_governance.py:559`; `tests/test_demo1a_profile_ancestry.py` (`assert len(PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS) == 3`)

**Issue:** `ENTRY_REFUSAL_WALK[3] == "EMS_NOT_APPLICABLE_RULE_ABSENT"`, `len(TRANSPORT_LIVE_PATH_PATTERNS) == 11` and `len(...) == 3` each compare a module literal with another literal in the same file, so they cannot fail independently. They are harmless, but they should not be counted as enforcement.

**Fix:** Drop them, or anchor them to an external source such as the plan's pinned list or `_return_names(r._entry_refusal)`.

### IN-07: The gate-record module docstring is stale

**File:** `tests/test_demo1a_w1_gate_record.py:6-8, 23-26`

**Issue:** The docstring says the record "is a skeleton: each item reads `NOT YET ASKED` / `NOT YET RULED`", but the record is now ruled (`68e88ab4f3`). The reuse note lists `ruled_notes` as imported, but it is not in the import list at lines 44-53.

**Fix:** Update the prose, and import `ruled_notes` if WR-07 is adopted.

### IN-08: `ems_head_observation` bypasses source admission and strict parsing, and is now dead code

**File:** `tests/test_demo1a_w1_diagnosis.py:190-210`

**Issue:** The observation uses bare `json.loads`, which accepts duplicate keys and non-standard constants, and skips the classifier admission that `_read_admitted_authority` applies. It could therefore report a document the resolver would refuse. Its only caller, 28-04, is complete. Nothing enforces "never called by a test".

**Fix:** Route it through `r._read_admitted_authority(ems_commit=head, ...)`, or move it to a non-test script under the phase directory.

### IN-09: The Phase 28 file set is declared three times

**File:** `tests/test_demo1a_phase28_governance.py:58-64, 549-551`; `tests/test_demo1a_profile_ancestry.py` (`PHASE_TWENTY_EIGHT_DEMO1A_TEST_PATHS`)

**Issue:** The same three paths are hand-maintained in three places. Adding a fourth Phase 28 file requires three coordinated edits, and only the glob test catches a miss in one of them.

**Fix:** Declare the set once, for example in the governance module, and import it. Alternatively, assert equality across the copies.

---

_Reviewed: 2026-09-27T22:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
