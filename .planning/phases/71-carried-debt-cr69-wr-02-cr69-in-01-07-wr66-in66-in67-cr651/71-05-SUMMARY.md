---
phase: 71-carried-debt-cr69-wr-02-cr69-in-01-07-wr66-in66-in67-cr651
plan: 05
requirements: [RDEBT-03]
key-files:
  modified: [tests/test_v66_ruled_reds.py]
commits: [6ad178c4dd]
---

# Phase 71 Plan 05: ruled-reds checks hardened Summary

`tests/test_v66_ruled_reds.py` now refuses missing, empty, malformed, duplicate and mistyped evidence, and every review branch has a named in-memory plant (WR66-01, 02, 04, 05, 06, 07, IN66-01; WR66-03 docstring per R71-05).

## Commit

- C71-RED = 6ad178c4dd `test(71-05): one plant per review branch; ...` -- exactly `M tests/test_v66_ruled_reds.py`. Porcelain 266 after the commit (= PORC0).

## Evidence

- RED (`71-05-red.txt`): 12 failed, 33 passed, all AssertionError, 0 ImportError/NameError/AttributeError. The 18 WR66-05 branch plants were already green (the existing branches are reachable in memory); the 9 item plants and the 3 further tests failed RED.
- GREEN (`71-05-red2.txt`): 45 passed. `tests/test_lint_line_length_regression.py`: 8 passed. ruff clean on the file.
- `.planning/v6.6-RULED-REDS.json`: `git diff --quiet HEAD` exits 0 (RECORD_UNCHANGED). `all_problems(raw) == []` and `ruled_red_nodes` returns the same 10 nodes as before (differs from the saved before-file only by its missing trailing newline).
- `grep -c WR66-03` = 1; `grep -c "as monkeypatch"` = 0. Dispatch check `PROBLEMS 0` (13 plans).

## Collect delta (for 71-09)

`tests/test_v66_ruled_reds.py`: before 15, after 45 (+30 = 27 `test_each_review_branch_is_load_bearing[...]` + 3 new tests). The nine `test_the_record_check_is_load_bearing[...]` ids are unchanged.

New node ids:
- `test_each_review_branch_is_load_bearing[...]` x27: the 18 branch ids (`evidence_mismatch`, `node_not_failed`, `missing_fixdigest`, `base65_sha_pin`, `d13_label_differs`, `d13_description_not_offered`, `subject_differs`, `selected_label_differs`, `expected_outcome_mismatch`, `fix_id_without_fixed`, `fixed_without_fix_id`, `order`, `numbering`, `record_kind_pin`, `baseline_pin`, `source_path_pin`, `row_key_set`, `rule_key_set`) and the 9 item ids (`missing_field_line`, `empty_field_line`, `malformed_prefix_line`, `n_is_a_bool`, `node_not_a_str`, `empty_location`, `fix_id_not_a_str`, `prefix_not_16_hex`, `unoffered_label`).
- `test_a_duplicate_ruling_or_diagnosis_section_is_reported`
- `test_ruled_red_nodes_refuses_an_invalid_record`
- `test_the_d13_subject_and_offered_labels_are_checked`

WR66-05 plant count: 18. Plan-named outcome changes: none; no existing node changed outcome.

## Agent picks (not rulings)

- Every problem message and plant id as the plan listed them.
- B2 (18 branch plants) and W6 (extra WR66-04/01/07 plants) as planned.
- Plants edit the planted text inside one heading's chunk (`_edit_chunk`, asserting the old text occurs once in that chunk), which is at least as strict as the plan's whole-text `count == 1`.
- `all_problems` gained keyword-only `rulings=`, `diagnosis=`, `baseline=` overrides so each plant's containment check runs over the same planted inputs.
- `node_not_failed` also plants the new sha into the planted record's baseline, so form checks pass in the containment call.
- Any other missing-label handling: a diagnosis row with no `Offered options` line counts as offering nothing.

## Deviations

1. [Rule 1 - keeps an existing node's outcome] The plan's WR66-07 text lists `ruling_id` among the fields that must be non-empty `str` in `form_problems`. With that, the existing plant `test_the_record_check_is_load_bearing[missing_ruling_id]` (ruling_id None) would have its `set(want) <= set(all_problems(planted))` leg fail, because `all_problems` returns form problems alone. `ruling_id` is therefore left to `disposition_problems`, whose `R66-Cnn` match already refuses a null, empty or non-str id (that is the plant's want). No coverage is lost; the existing node is unchanged. This is the only departure from the plan text.
2. The "self-test 70/70" figure named in Task 2 was not located in `v6.7-DISPATCH-CHECK.py.txt` output; only `PLANS 13 / PROBLEMS 0` was printed, and that is what is recorded.

## Known Stubs

None.

## Self-Check: PASSED

- 6ad178c4dd exists, touches only the test file; SUMMARY present.
