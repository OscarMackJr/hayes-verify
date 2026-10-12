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
