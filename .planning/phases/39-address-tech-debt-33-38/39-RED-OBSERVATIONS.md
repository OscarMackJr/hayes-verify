# Phase 39 RED/GREEN observations

Append-only. Pytest output verbatim.

## 39-05 Task 1 -- RED

Command: `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_demo3_debt_checkout_independence.py`

The two builders were unedited at this run: sha256 of `tests/demo3_run_request_ruling_builder.py`
was `e4045b08ab24dcd60adc05489da2d4d4e47f9d26438f1c84aeeea700dd311925` and of
`tests/demo3_run_request_gate.py` was
`7a8080a26cc994b07b9a948f9b1e4496fff97da7792f535ba715e907cdd5ea82`.

Final summary line:

```
2 failed, 7 passed in 24.56s
```

Failing node 1, `test_the_on_disk_checkpoint_comparison_is_checkout_independent`:

```
>       assert _binding() == []
E       AssertionError: assert ['the checkpo...uling commit'] == []
E
E         Left contains one more item: 'the checkpoint file on disk differs from the blob at the ruling commit'
E         Use -v to get more diff

tests\test_demo3_debt_checkout_independence.py:93: AssertionError
```

Failing node 2, `test_the_skeleton_header_digests_are_checkout_independent`:

```
>       assert g._skeleton_header() == expected
E       assert ['# Phase 38 ...").', '', ...] == ['# Phase 38 ...").', '', ...]
E
E         At index 14 diff: "**Where the material lives.** The run authorization request record is `docs/demo3/RUN_AUTHORIZATION_REQUEST.json`, sha256 `5a0f5478a5066110b4d84c6868aefe7d44cbb5a4ebd165a5d9c677a431565764`. The draft Scope amendment is `docs/demo3/RUN_AUTHORIZATION_DRAFT_AMENDMENT.md`, sha256 `528944d7c7983fda9f3f7e706aaee32651e7fe7640502b54281f0234019eb0d4`. Everything the developer reviews, and every question exactly as it will be asked, is in `.planning/phases/38-closing-gate-run-request-blocking-ruling/38-REVIEW-PACKET.md`, referenced item by item below. This reco...
E
E         ...Full output truncated (2 lines hidden), use '-vv' to show

tests\test_demo3_debt_checkout_independence.py:123: AssertionError
```

Passing in the same run: the two `test_a_changed_on_disk_checkpoint_is_refused_under_both_line_endings`
cases, the four `test_a_changed_request_or_draft_moves_the_header_digest` cases and
`test_the_ruling_record_bytes_are_unmoved`.

## 39-05 Task 2 -- GREEN

Each run alone, `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`.
Summary lines verbatim:

```
tests/test_demo3_debt_checkout_independence.py:   11 passed in 31.66s
tests/test_demo3_run_request_ruling_record.py:    10 passed in 57.00s
tests/test_demo3_run_request_ruling_builder.py:   26 passed in 19.03s
tests/test_demo3_run_request_gate.py:             31 passed in 0.93s
tests/test_demo3_run_request_hygiene.py:          15 passed in 28.98s
tests/test_demo3_run_request_packet.py:           18 passed in 1.11s
tests/test_demo3_run_request_draft.py:            10 passed in 0.96s
```

Each of the six Phase 38 files reads 0 failed. No pre-edit run of those six was made: none of the
six was edited by this plan, so their collected count is unchanged, and their passed count equals it
with 0 failed and 0 skipped.

Builders after the fix: sha256 of `tests/demo3_run_request_ruling_builder.py` is
`e528ef7ca15be53a8b0c28b94024eab15ed16f6e112b8260a7fd70e45a74f0cf` and of
`tests/demo3_run_request_gate.py` is
`75e7c08c43d39404d50845cf2341c0031090b5964e1373868bf4dd71a4a6441f`. The ruling record's sha256 is
still `38074b89a7cd0c744d1a3cfcaa5a117b2021ca044c0ff09d08e174d836549bf0`.
