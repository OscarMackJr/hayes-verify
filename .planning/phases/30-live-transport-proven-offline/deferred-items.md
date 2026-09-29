# Phase 30 -- Deferred Items and Rulings

## DI-30-R2-01: a raising finish clock after every GET (review fix round 2)

Fix round 2 (`fdbcd303a6`, R2-WR-01) made a raising finish `clock()` write a package whose
`finished_at_utc` is the start instant, with a limitation disclosing the substitution. That
departs from round 1's rule never to substitute a time: a malformed but non-raising finish instant
still means `EXIT_RUN_CLOCK_REFUSED` with no package.

**Developer rulings, verbatim selections.** Both were asked through the orchestrator's own
AskUserQuestion in the main session on 2026-09-29.
- "No package, exit 14 (Recommended)": when the finish clock raises, the live run returns exit 14
  and writes no package. It never records a time that was not measured. The retained raw responses
  remain on disk. This is consistent with `EXIT_RUN_CLOCK_REFUSED`.
- "Yes, add follow-up (Recommended)": correct the run-status test's docstring, which overstates its
  coverage, and add an isolated test of a tally failure after a successful evaluation. Additive only.

**Applied by:** fix round 3 (see 30-REVIEW-FIX-3.md). The first ruling authorises changing the
assertion in `test_a_raising_finish_clock_is_a_governed_stop_after_every_get`, a test added in
round 2, from "package written" to "no package, exit 14".

## DI-30-SUITE-01: the credential sweep matches synthetic `github_pat_` strings Phase 30 added

The phase-close full suite at `f74d60d44f` (orchestrator-launched,
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests`) ended
`8 failed, 4670 passed, 1 skipped in 3202.83s (0:53:22)`, EXIT=1. Six failures are the known
DI-26-01/02 and DI-28-SUITE-01's four. The two new ones are T-5-45
(`test_no_real_credential_or_key_material_in_the_repository`) and T-5-49
(`test_the_exclusion_set_is_exactly_the_pinned_tuple`). `FINE_GRAINED_PATTERN`
(`github_pat_[A-Za-z0-9_]{40,}`) matched three synthetic, non-credential strings:
`tests/test_demo1b_live_repository_evidence_provider.py:419` and
`tests/test_demo1b_live_platform_evidence_provider.py:275` (a redaction-test exception message),
and `30-RESEARCH.md:633` (an illustrative fake token).

**Developer rulings, verbatim selections.** Both were asked through the orchestrator's own
AskUserQuestion in the main session on 2026-09-29.
- "Build token at runtime (Recommended)": build the token-shaped string at runtime in the two
  test files. The option also said to add 30-RESEARCH.md to `_PINNED_EXCLUDED_FILES`. That half
  could not be applied: T-5-48 (`test_every_excluded_file_carries_only_the_known_synthetic_control`)
  forbids any fine-grained-PAT match in an excluded file. The orchestrator reported this and asked
  again. The question's own wording scoped this ruling to the test-file half.
- "Split the example string (Recommended)": change 30-RESEARCH.md:633 in place, without adding or
  removing lines, to `"github_pat_" + "SYNTHETIC_NOT_REAL_000..."`.

**Applied by:** the fix commit after this record. It is a one-line change in each of the three
files, and every line number stays the same. `_PINNED_EXCLUDED_FILES` is unchanged. Result: the
sweep, both provider files and both lint gates gave `81 passed`, EXIT=0.
