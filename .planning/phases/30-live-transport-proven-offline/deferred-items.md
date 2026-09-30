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

## DI-30-R4-01: rulings after confirmation review round 4

These follow 30-REVIEW-3.md (P30R3-WR-03 held) and 30-REVIEW-4.md (P30R4-WR-01; agent choices
noted in 30-REVIEW-FIX-4.md and 30-REVIEW-4.md). All four questions were asked through the
orchestrator's own AskUserQuestion in the main session on 2026-09-29. The selections are quoted
verbatim below; the text after each colon is the option's own description as it was asked.

- **P30R4-WR-01** (the package disagrees with the exit code after a classification failure):
  "Keep 13, record both (Recommended)": keep the exit code the stage chose, and also record that
  stage's own code as a limitation in the package, next to RUN_UNCLASSIFIED_FAILURE. Additive; no
  existing assertion changes.
- **P30R3-WR-03** (a raising finish clock after an earlier stage's refusal): "Earlier stage's
  code (Recommended)": return the earlier stage's own exit code and stage code (6/13/...). Write no
  package, with RUN_UNCLASSIFIED_FAILURE as run_refusal. This matches the docstring's "the stage's
  own code always governs". Pin it with tests. This narrows DI-30-R2-01 ruling 1, which said exit
  14, to the case where no earlier stage refused. It also settles P30R3-IN-03: the docstring stays
  true.
- **Agent-made choices, multi-select.** All four ticked: "Start clock → exit 14", "EMS resolved
  twice", "exec in proxy test", "Target-refused + bad input". A raising start clock gives exit
  14 with no package and no GET. The pre-GET EMS resolution runs a second time in evaluation. The
  WR-05 runtime proxy test uses exec/compile over the transport module's statements. A
  target-refused run with a bad input now gives exit 14 with no package, where it used to give
  exit 6 with a package.
- **The nine fixes marked "requires human verification"** (round 1: CR-01, WR-01..05 and WR-07;
  round 2: R2-WR-01; round 3: DI-30-R2-01 ruling 1): "Confirm all 9". Per the option asked,
  R2-WR-01 is confirmed on the basis that P30R4-WR-01 is fixed as ruled above.

**Not ruled, and left to the fix round without a ruling:** P30R4-WR-02 (the WR-05 AST gate
misses tuple, walrus and `globals()` rebinding; test hardening only), P30R4-IN-01..04.

## DI-30-SEC-01: how T-30-03 is closed after security re-audit 3

30-SECURITY.md § Re-audit 3 (a025e0ba45) kept T-30-03 OPEN. The redirect tests' fake 3xx is not shaped like
a real one: a follow gated on `"Location" in exc.headers` passes all 33 tests, yet follows a real GitHub-shaped
301 with the Bearer token. The shipped transport makes one request and returns the 3xx in every probe.

**Developer ruling, verbatim selection**, asked through the orchestrator's own AskUserQuestion in the main
session on 2026-09-30: "Realistic-3xx test, then re-audit (Recommended)". This means: add a test that drives the
REAL _OPENER and the stdlib error chain, with only https_open replaced by canned GitHub-shaped 3xx responses (a
real HTTPMessage, a canonical Location, a JSON body with `url`, each of 301/302/303/307/308), asserting exactly
one open. Test-only. Then one more focused re-audit. If that re-audit still finds an escape, the orchestrator
returns to the developer.

No accept of T-30-03 was ruled.
## DI-30-SEC-02: closing T-30-03 after security re-audit 4

30-SECURITY.md § Re-audit 4 (074283939b) marked T-30-03 CLOSED (80/80, status verified), recording four
follow escapes as limits. Under DI-30-SEC-01 an escape found by that re-audit comes back to the developer. Two
escapes (`exc.fp.getheader('Location')` and `type(exc.fp).__name__ == 'HTTPResponse'`) fire on every real GitHub
redirect, because the test's canned response is an `addinfourl` while a live request yields an `HTTPResponse`.
The other two need exact header values (Server, API version) that the test does not imitate.

**Developer ruling, verbatim selection**, asked through the orchestrator's own AskUserQuestion in the main
session on 2026-09-30: "Fix exc.fp type, accept rest (Recommended)". This means: make one small test-only change,
so that the canned https_open returns a genuine HTTPResponse built from wire bytes, as the auditor's probe did. It
must kill the fp_getheader and fp_type plants. Accept the remaining contrived-gate limits (Server and API-version
values, and relative, http://, 300 and Content-Location Locations) as documented limits of T-30-03. The
orchestrator verifies the RED itself and closes, with no further re-audit round.

**Accepted by the developer, as limits of T-30-03:** server_exact_follow, api_version_selected_follow, and the
relative-Location, http://-Location, status-300 and Content-Location follow shapes.