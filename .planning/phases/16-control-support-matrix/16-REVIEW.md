---
phase: 16-control-support-matrix
reviewed: 2026-09-11T18:29:10Z
depth: standard
files_reviewed: 6
files_reviewed_list:
  - src/hayes_verify/demo0_control_support_matrix.py
  - schemas/demo0_control_support_matrix.schema.json
  - tests/test_demo0_control_support_matrix.py
  - tests/test_demo0_control_support_matrix_mutation_kills.py
  - tests/test_demo0_control_support_matrix_schema.py
  - tests/test_portfolio_enforced_claim_gate.py
findings:
  critical: 0
  warning: 3
  info: 2
  total: 5
status: issues_found
---

# Phase 16: Code Review Report

**Reviewed:** 2026-09-11T18:29:10Z
**Depth:** standard
**Files Reviewed:** 6
**Status:** issues_found

## Summary

I read `demo0_control_support_matrix.py` end to end (2219 lines), its schema, and the three test
files named in scope, plus the two upstream modules it composes (`demo0_source_classifier.py`,
`demo0_git_reader.py`) far enough to confirm the fail-closed guarantees this module relies on
(`eligibility_authority_admission`, `path_git_state`'s repository-confinement refusal) actually
hold at that layer. I traced every one of the ten § 7 condition evaluators, the D16-12 precedence
reducer, the writer's schema-then-semantic-contradiction gate, and the D16-04 candidate-isolation
machinery, looking specifically for a path by which a missing/malformed/unexpected input could
reach `MACHINE_READY` or `demo_eligible = true`, or drop a `blocking_reason`, on the **published**
side.

I did not find a published-side fail-open. Every condition evaluator defaults toward
`NOT_DEMONSTRATED`/`FAILED` on an unreadable, absent, or malformed input; `eligibility_authority_
admission` and `_admission_info`'s `PUBLISHED_AUTHORITY_MODE` arm route every source through the
same fail-closed gate; the writer independently recomputes `validation`, `derived_counts`, and
every row's `demo_eligible`/`machine_support_state`/`blocking_reason` before ever writing a byte, so
a hand-tampered artifact is refused (`test_the_writer_refuses_a_count_that_contradicts_the_rows`).
Candidate isolation (D16-04/CTRL-05) is real: the published pass is fixed before the candidate pass
ever runs, `_attach_candidate_classification` only ever appends a new key, and
`test_candidate_isolation_holds` plus its two dedicated mutation kills (M16-07, M16-08) do
demonstrate they'd catch a leak into a published field or count.

What I did find is a genuine, currently-live logic defect on the **candidate** side (Finding
CR16-01): the candidate shadow pass's test-evidence loader ignores the `mode` argument every other
loader in this module honours, so conditions #7-#10 can never be admitted by a real untracked test
file in `CANDIDATE_SHADOW_MODE`, contrary to D16-04/D16-11's stated design -- and I reproduced this
against the real committed artifact, not merely against the source. I also found two test-coverage
gaps relative to this codebase's own "a mitigation must name what enforces it" standard
(CR16-02, CR16-03), and two lower-severity code-quality notes (CR16-04, CR16-05).

## Warnings

### CR16-01: The candidate shadow pass never admits a real candidate test module for conditions 7-10

**File:** `src/hayes_verify/demo0_control_support_matrix.py:716-766` (`_load_test_evidence`), consumed
at `src/hayes_verify/demo0_control_support_matrix.py:1188-1231` (`_evaluate_test_evidence_condition`)

**Issue:** Every other per-mode loader in this module (`_load_registry_source`, `_load_evaluator_
code`, `_load_rules_files`) takes a `mode` parameter and routes admission through `_admission_info`,
which is the one function documented to change behaviour by mode (`_admission_info`'s own docstring,
line 424: *"The one place a mode changes admission."*). `_load_test_evidence` (line 716) takes **no**
`mode` parameter at all, and its admission line (line 754):

```python
admission = eligibility_authority_admission(classification, source_path=rel_path)
```

always calls the strict, published-only gate (`AUTHORITY_REFUSED_CANDIDATE_SOURCE` for any
`CANDIDATE`-classified path), regardless of which mode's `load_matrix_sources` call is in progress.
`_evaluate_test_evidence_condition` (line 1188) then gates conditions 7-10 purely on
`entry["admitted"]` (line 1209), so a genuinely untracked/candidate test module can **never** be
admitted for these four conditions even in `CANDIDATE_SHADOW_MODE`, contradicting the module's own
top-level docstring (lines 11-13: *"the candidate pass admits ... untracked tests"*) and D16-11
(*"Untracked tests count only in the D16-04 shadow classification"*).

This is not hypothetical. `tests/test_github_security_monitoring_family.py` is untracked
(`git status --porcelain` reports `??`), imports `hayes_verify.evaluator_families.
github_security_monitoring` at top level, and defines
`test_security_monitoring_fail_closed_for_unregistered_control`, whose name matches condition 7's
pattern (`(?:^|_)(?:fails?_closed|missing|malformed|absent)(?:_|$)`). `EMS-CTRL-022`'s candidate
registry family (`registry/wave2d_evaluator_registry_v1_8.json`) is exactly
`github_security_monitoring`. Reading the **committed** artifact confirms the defect fires live:

```
EMS-CTRL-022 candidate condition 7:
{'status': 'NOT_DEMONSTRATED', 'reason_codes': ['NO_ADMITTED_NAMED_TEST'],
 'evidence': ['no admitted test module imports hayes_verify.evaluator_families.github_security_monitoring']}
```

That evidence string is false: an admitted-in-candidate-mode test module importing exactly that
family module does exist in the tree; `_load_test_evidence` simply never marks it admitted. Because
`_build_candidate_source_ledger` (line 1900-1919) *does* separately recompute
`admitted_in_candidate_mode` with the correct mode-aware `_admission_info` call for the ledger
display, the ledger's own `admitted_in_candidate_mode` field disagrees with the row-level
`candidate_eligibility_conditions["7"]` computed for the same path -- the fix was applied to the
ledger's presentation but never propagated to the actual condition evaluators that consume
`sources["test_evidence"]`.

**Why the test suite doesn't catch it:** `test_candidate_isolation_holds`'s favourable-candidate
helper, `_make_candidate_maximally_favourable` (test file, lines 1079-1092), directly overwrites
`sources["test_evidence"]["by_family"][family]` with `"admitted": True` entries, bypassing
`_load_test_evidence` entirely, so it never exercises the real admission path for test evidence.
`test_candidate_field_diffs_follow_declared_field_order` calls the real `_load_test_evidence` under
`CANDIDATE_SHADOW_MODE`, but only asserts the committed artifact matches a **fresh recomputation
through the same buggy function** -- a self-consistency check that cannot detect a defect present on
both sides of the comparison.

**Impact:** D16-04's stated deliverable is "measuring the delta" publishing the candidate set would
make -- the phase context calls this "the actionable output for whoever reviews DEMO-0." This defect
makes that measurement wrong specifically for conditions 7-10, in the conservative direction
(understating candidate readiness), for every control whose only test evidence is a genuinely
untracked test file. It does not affect the published side (I confirmed `candidate_classification`
is additive-only and the leak-detecting mutation kills M16-07/M16-08 are sound), so this is a
correctness/measurement defect rather than a fail-open.

**Fix:** Give `_load_test_evidence` a `mode` parameter and route its admission call through
`_admission_info(classification, source_path=rel_path, mode=mode)` (the same call every sibling
loader already makes), then pass `mode=mode` at its one call site in `load_matrix_sources` (line
836). Add a test that drives the real `_load_test_evidence`/`_evaluate_test_evidence_condition` path
(not a synthetic override) against a real untracked test file and asserts it reaches `DEMONSTRATED`
under `CANDIDATE_SHADOW_MODE` -- `test_candidate_isolation_holds`'s favourable-input helper should
stop hand-setting `test_evidence[...]["admitted"]` once the loader is fixed, so a future regression
of this exact defect would be caught by the isolation test itself no longer needing the workaround.

### CR16-02: CTRL-04's magic-number sweep exempts every subscript-index constant, not only legitimate ones

**File:** `tests/test_demo0_control_support_matrix.py:1534-1607` (`_subscript_index_constant_ids`,
`_eligibility_literal_findings`)

**Issue:** As directed by the review brief, I traced whether `_subscript_index_constant_ids` (line
1534) could admit an eligibility-governing `x[15]`/`x[20]`/`x[25]`/`x[80]`. It cannot: the first,
unconditional sweep in `_eligibility_literal_findings` (lines 1552-1559) walks the **entire module**
for any `Constant` whose value is in `_ELIGIBILITY_FORBIDDEN_LITERALS = {15, 20, 25, 80}`, with no
function scoping and no subscript exemption at all -- so any of those four specific values, used as
a subscript index or anywhere else, is still caught.

What the subscript exemption *does* weaken is the second, broader sweep (lines 1567-1583), which is
supposed to catch **any** integer literal other than 0/1 inside every `_evaluate_*` function and the
four named reducer functions -- the sweep the test's own docstring (line 1545-1548) describes as
reporting "every literal or out-of-scope constant use that could govern eligibility." That sweep
exempts, by `id()`, every `Constant` used directly as a `Subscript` index anywhere in the enclosing
function (line 1579: `id(node) not in subscript_index_ids`), without restricting the exemption to a
known-legitimate lookup such as `PUBLISHED_EMS_SOURCE_PATHS[3]`. A future magic number smuggled in as
a dict/list index inside, say, `derive_demo_eligible` or `select_machine_support_state` -- e.g. a
governing `SOME_TABLE[42]` -- would be invisible to this sweep, because it is neither 0/1 nor one of
the four forbidden literals, and the subscript exemption removes it from the "other than 0/1" check
entirely regardless of what it indexes into.

**Verdict:** Not a live bypass for CTRL-04's stated four forbidden literals (15/20/25/80), which
remain caught unconditionally. It is a real weakening of the broader defense-in-depth sweep the test
claims to run, for any *other* eligibility-governing magic number expressed as a subscript index.

**Fix:** Scope the exemption to the specific constant tuples this module actually indexes into by
position (`PUBLISHED_EMS_SOURCE_PATHS`), e.g. by checking the subscripted expression's base name
against an explicit allowlist, rather than exempting every subscript index unconditionally.

### CR16-03: Schema `pattern` constraints have no negative-control test

**File:** `schemas/demo0_control_support_matrix.schema.json:27,29` (`hayes_verify_commit`,
`ems_commit`); `:318` (`control_id`); `tests/test_demo0_control_support_matrix_schema.py`

**Issue:** `tests/test_demo0_control_support_matrix_schema.py`'s own module docstring states its
purpose is "Negative controls proving every structural constraint in
`schemas/demo0_control_support_matrix.schema.json` actually rejects." Its schema walkers
(`_nested_object_locations`, `_enum_locations`) only discover `additionalProperties: false` objects
and `enum`/`const` leaves; neither walker, nor any other test in the file, exercises the three
`"pattern"` constraints (`control_id`'s `^EMS-CTRL-0(0[1-9]|[1-7][0-9]|80)$`, and the two 40-hex
commit patterns). `test_demo0_control_support_matrix.py`'s
`test_population_gate_blocked_record_refuses_the_matrix` does feed a malformed commit string
(`"not-a-commit"`) through `load_authority_population`, but that proves the **loader's own** regex
(`_FULL_COMMIT_RE`) refuses -- a different code path from the **schema's** `pattern` constraint on
the emitted matrix, which is never independently exercised.

Per this project's own CLAUDE.md rule ("a mitigation must name what enforces it" / "a `mitigate` row
with no named enforcing check is ... an issue to report, in the same class as a task missing its
`verify` field"), a declared schema `pattern` with no proving negative control is exactly this
pattern applied to test coverage rather than a threat-model row: the schema *reads* as validated by
"every structural constraint actually rejects," but three of its constraints are not.

**Fix:** Add a parametrized negative-control test analogous to `test_an_out_of_vocabulary_value_is_
rejected_for_every_closed_enum`, but walking `pattern` leaves (e.g. mutate `rows[0]["control_id"]` to
`"EMS-CTRL-999"` and `ems_commit` to a 39-or-41-character / non-hex string), asserting
`Draft202012Validator` rejects each.

## Info

### CR16-04: `_admission_info`'s candidate-mode arm skips the input validation its published-mode arm relies on

**File:** `src/hayes_verify/demo0_control_support_matrix.py:423-440`

**Issue:** `_admission_info`'s `PUBLISHED_AUTHORITY_MODE` branch (line 428) delegates to
`eligibility_authority_admission`, which validates `source_path` is a non-empty `str` and
`classification` is a member of `SOURCE_CLASSIFICATIONS` before deciding admission (fail-closed on a
malformed input). The `CANDIDATE_SHADOW_MODE` branch (lines 429-439) instead computes
`admitted = classification in {PUBLISHED, ACTIVATED, CANDIDATE}` directly, with no type/emptiness
check on either argument first. Every current call site only ever passes a `classification` value
produced by `classify_from_git_state` (always one of the four known strings), so this is not
reachable with a malformed input today, but it is an asymmetry between the two branches of a
function whose own docstring calls itself "the one place a mode changes admission" -- a future
caller passing a less-trusted value through the candidate arm would not get the same fail-closed
guarantee the published arm provides.

**Fix:** Route both arms through a shared input-validation helper, or at minimum add the same
`isinstance`/non-empty checks to the candidate-mode branch before the membership test.

### CR16-05: `compute_derived_counts` silently drops a row carrying an out-of-vocabulary `machine_support_state`

**File:** `src/hayes_verify/demo0_control_support_matrix.py:1612-1627`

**Issue:** `state_counts[state] = state_counts.get(state, 0) + 1` (line 1619) will happily create a
new key for any `state` value, including one outside `MACHINE_SUPPORT_STATE_PRECEDENCE`, but the
function's return value (line 1623-1625) only ever re-reads the nine known keys
(`{state: state_counts[state] for state in MACHINE_SUPPORT_STATE_PRECEDENCE}`). A row whose
`machine_support_state` were ever something other than one of the nine closed states would be
silently excluded from `machine_support_state_counts`'s totals rather than raising or being flagged
-- the sum of the nine counts would then legitimately be less than `len(rows)`, with no signal
pointing at why. In practice `select_machine_support_state`'s own precedence tuple and the output
schema's `enum` constraint both prevent this today, so this is defense-in-depth only.

**Fix:** Either assert `state in MACHINE_SUPPORT_STATE_PRECEDENCE` before incrementing, or compute
the total from `state_counts` unconditionally and assert it equals `len(rows)` before returning.

---

_Reviewed: 2026-09-11T18:29:10Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
