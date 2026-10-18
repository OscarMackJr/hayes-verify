---
phase: 41-run-request-contract-pure-lifecycle-core
reviewed: 2026-10-18T00:00:00Z
depth: standard
files_reviewed: 11
files_reviewed_list:
  - src/hayes_verify/run_service_lifecycle.py
  - src/hayes_verify/run_service_request.py
  - schemas/run_service_request.schema.json
  - schemas/run_service_authorization.schema.json
  - tests/test_run_service_pins.py
  - tests/test_run_service_gates.py
  - tests/test_run_service_lifecycle.py
  - tests/test_run_service_request_gates.py
  - tests/test_run_service_request.py
  - tests/test_run_service_authorization.py
  - tests/test_demo1a_profile_boundaries.py
findings:
  critical: 1
  warning: 4
  info: 7
  total: 12
status: issues_found
---

# Phase 41: Code Review Report

**Reviewed:** 2026-10-18
**Depth:** standard (plus in-memory mutation probes and a 120,000-case schema/hand differential fuzz)
**Files Reviewed:** 11 (`test_demo1a_profile_boundaries.py`: only the Phase 41 hunks from commits 1309144b78 and 02a22c5732)
**Status:** issues_found

## Summary

I reviewed the two pure modules, both schemas, the six new test files and the tripwire bump. On
JSON-native inputs I found no fail-open in the shipped hand-coded checks. I probed these inputs:
bool in place of str, tuple in place of list, str subclasses, Unicode digits, a trailing `\n` under
`$`, `+00:00` against `Z`, non-str keys, duplicate ids, missing against empty, every non-frozenset
ledger type, and both window boundaries. Each was refused or raised as designed.

The differential fuzz ran 60,000 mutated requests and 60,000 mutated authorizations through both
`check_request` / `_authorization_well_formed` and `Draft202012Validator`. It found disagreements
only in the authorization windows, and in every one the hand check was the stricter side (see
WR41-03).

Baseline: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` over the six
`test_run_service_*.py` files gives 100 passed.

The Critical finding is a test gap on a refusal path. The out-of-scope check compares three scope
fields, but every OUT_OF_SCOPE test plants a difference in `commit_sha` only. A mutant that drops
the `target_repository` and `profile_digest` comparisons still passes all 69 request and
authorization tests. Under that mutant, an authorization granted for another repository is
accepted.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR41-01: OUT_OF_SCOPE is untested for `target_repository` and `profile_digest`; removing those comparisons stays green and accepts an authorization for another repository

**File:** `tests/test_run_service_authorization.py:332, 566-568, 715-721` (the check under test is `src/hayes_verify/run_service_request.py:388-396`)

**Issue:** `_authorization_in_scope` loops over all three `SCOPE_FIELDS`. Every test that expects
`SVC_AUTHORIZATION_OUT_OF_SCOPE` builds its case the same way, with
`_mutated(("scope", "commit_sha"), OTHER_COMMIT)`: in `test_five_defects_give_five_distinct_codes`,
in `_drive_svc_authorization_out_of_scope`, and in `_stage_three_cases`. The scope-field degenerate
cases (`scope.target_repository:*`, `scope.profile_digest:*`) are all format defects, so they stop
at MALFORMED and never reach the scope comparison. No test plants a well-formed scope that names a
different repository or a different profile digest.

The load-bearing leg (`test_each_authorization_check_is_load_bearing[SVC_AUTHORIZATION_OUT_OF_SCOPE]`)
disarms the whole predicate, so it cannot detect the loss of one field from the comparison.

I proved this by running it. I wrote an in-memory pytest plugin in the scratchpad, outside the
repository, that rebinds `run_service_request._authorization_in_scope` to compare only
`commit_sha`. I then ran:

```
PYTHONPATH=<scratch>/mutplug SCOPE_MUTANT=commit_only ./.venv/Scripts/python.exe -m pytest -q \
  -p tests.aa4_suite_netblock -p scope_mutant_plugin \
  tests/test_run_service_request.py tests/test_run_service_authorization.py
-> [mutant applied: commit_only]  69 passed
```

Under the same mutant, this input is accepted, while the real code refuses it:

```python
AUTH["scope"] = {"target_repository": "https://github.com/someone-else/OtherRepo",
                 "commit_sha": C,              # same commit as the request
                 "profile_digest": "0" * 64}
evaluate_request(REQ, AUTH, frozenset(), "2026-10-17T12:00:00Z")
# real code : SVC_AUTHORIZATION_OUT_OF_SCOPE
# mutant    : None   <- an authorization for another repository is accepted
```

SVC-04 says "out of scope means the scope object differs from the request" (D41-05). For two of the
three members, nothing executable enforces that refusal. This is the gap class CLAUDE.md's
threat-model rule targets: the test suite names the control, but nothing proves the control works.

**Fix:** add one OUT_OF_SCOPE case per scope member, each with an otherwise valid record, and pin
that every member is covered:

```python
@pytest.mark.parametrize("member", sorted(SCOPE_FIELDS))
def test_each_scope_member_mismatch_is_out_of_scope(member: str) -> None:
    other = {
        "target_repository": "https://github.com/oscarmackjr-twg/OtherRepository",
        "commit_sha": OTHER_COMMIT,
        "profile_digest": OTHER_DIGEST,
    }[member]
    record = _mutated(("scope", member), other)
    assert Draft202012Validator(SCHEMA).is_valid(record)
    assert check_authorization(_request(), record, frozenset(), NOW) == SVC_AUTHORIZATION_OUT_OF_SCOPE
    assert evaluate_request(_request(), record, frozenset(), NOW) == SVC_AUTHORIZATION_OUT_OF_SCOPE
```

Also add `{p[1] for p in cases} == SCOPE_FIELDS` so that a fourth scope field cannot be left
unexercised.

## Warnings

### WR41-01: Stage functions are public but fail open when called alone

**File:** `src/hayes_verify/run_service_request.py:201-209, 250-252, 435-440`

**Issue:** `_ems_pin_matches` compares `ems_commit` and `authority_blob` but not `authority_path`. It
relies on stage 1 having enforced the const. `check_profile_and_control_set` and
`check_authorization` are exported without a leading underscore, and neither re-runs the earlier
stages.

Measured: a request whose `authority_path` is `"x"` returns `None` from
`check_profile_and_control_set`. Only `evaluate_request` is safe. A Phase 42-44 caller that composes
the stages itself, for example to journal a stage-2 refusal, could silently skip the pin path
check.

**Fix:** either make the per-stage functions private (`_check_profile_and_control_set`,
`_check_authorization`) and export only `evaluate_request` and `check_request`, or have each later
stage begin by asserting that the earlier stages pass (`if check_request(request) is not None:
raise ValueError(...)`). In either case, add `authority_path` to `_ems_pin_matches` so that the
triple check is self-contained, as D41-03 describes the triple.

### WR41-02: Request identity is not canonical over equivalent GitHub targets

**File:** `src/hayes_verify/run_service_request.py:53-55, 140-146, 272-289`

**Issue:** `TARGET_REPOSITORY_PATTERN` accepts every case variant of an owner and name, and also a
`.git` suffix. `identity_of` hashes the string verbatim. Measured:
`https://github.com/OSCARMACKJR-TWG/riskmvp` and `https://github.com/oscarmackjr-twg/RiskMVP.git`
both pass stage 1 and give run ids different from the canonical form. All three name one GitHub
repository.

Phase 44 (IDEM-01) builds idempotent replay on this digest, and D41-01 makes the digest the request
identity. Equivalent requests therefore get distinct run ids. Authorization scope matching is exact
string equality, so it fails closed. The defect is in identity, not authorization.

**Fix:** decide on one canonical form and enforce it. The smallest change is to reject a `.git`
suffix in the pattern and in both schemas, for example with a `(?<!\.git)$` lookbehind. For case,
either lowercase owner and name before hashing and scope comparison, or require lowercase in the
pattern and schemas. This changes the request contract, so treat it as a developer ruling.

### WR41-03: The authorization schema-agreement test samples disagreements; the D41-14 claim "agree except the declared calendar-invalid cases" is false

**File:** `tests/test_run_service_authorization.py:114-116, 537-544`

**Issue:** `HAND_STRICTER_THAN_SCHEMA` declares only `window_*_utc:calendar_invalid` (day 30 of
February). The schema pattern also accepts all of the following, and `is_utc_instant` rejects each
one. I measured every case:

- `2026-12-31T23:59:60Z` (leap second)
- `2026-10-17T24:00:00Z`
- `2026-10-17T12:00:61Z`
- `0000-01-01T00:00:00Z`
- `2026-00-01T00:00:00Z`
- `2026-11-91T00:00:00Z` (both found by fuzz)

The hand check is the stricter side each time, so this is not fail-open. But the test asserts set
equality only over its own sampled labels, so the documented agreement boundary is
under-specified. A future change to `is_utc_instant` that loosened it would go undetected unless it
hit February 30.

**Fix:** declare the disagreement as a class rather than one label. For example, assert that every
disagreement is `(hand=False, schema=True)` on a window field whose value matches the schema
pattern but fails `strptime`. Then plant the six values above as named cases.

### WR41-04: An inverted or zero-length window is reported EXPIRED, not MALFORMED

**File:** `src/hayes_verify/run_service_request.py:377-385`; pinned by `tests/test_run_service_authorization.py:400-403`

**Issue:** A record with `window_start_utc >= window_end_utc` can never be valid at any `now`.
Measured: start == end == now gives `SVC_AUTHORIZATION_EXPIRED`, as does an inverted window. D41-07
is headed "a bad window is MALFORMED", and the code reports a structurally impossible record as a
timing failure. Phase 43's terminal record will carry this code to an operator, who would be told
to obtain a fresh window rather than to fix the record. The test pins the current behaviour, so
this was a deliberate choice, but no ruling covers it.

**Fix:** add `authorization["window_start_utc"] < authorization["window_end_utc"]` to
`_authorization_well_formed`, which makes the case MALFORMED. Or record a developer ruling that
inverted means EXPIRED. Either way, cite the decision in the test.

## Info

### IN41-01: The duplicate-id clause in `_control_set_matches` is dead

**File:** `src/hayes_verify/run_service_request.py:198`

**Issue:** `sorted(value) == sorted(APPROVED_CONTROL_IDS)` already implies no duplicates, because
the approved tuple is duplicate-free. `len(set(value)) == len(value)` therefore never decides an
outcome. I ran a mutant without it: 69 passed, and duplicates are still refused
`SVC_CONTROL_SET_MISMATCH`. This is harmless, but readers may believe a separate duplicate guard is
load-bearing.

**Fix:** drop it, or keep it with a comment saying it is belt-and-braces.

### IN41-02: Refusal chains dispatch through `globals()` by name

**File:** `src/hayes_verify/run_service_request.py:236-242`

**Issue:** Any rebinding of a module attribute at runtime silently changes the refusal behaviour.
The purity gate's `FORBIDDEN_CALLS` does not consider `globals()`. The indirection exists to make
the disarm legs possible.

**Fix:** keep it, but document in the module docstring that the chain is late-bound by design for
the in-memory disarm legs.

### IN41-03: `is_legal` is not total

**File:** `src/hayes_verify/run_service_lifecycle.py:63-65`

**Issue:** `is_legal(["RECEIVED"], "VALIDATED")` raises `TypeError: unhashable type`. `derive_state`
guards against this, but `is_legal` is public and its docstring says "True exactly when".

**Fix:** add `type(from_state) is str and type(to_state) is str and ...`.

### IN41-04: `derive_state` refuses a log whose first entry is RECEIVED

**File:** `src/hayes_verify/run_service_lifecycle.py:68-81`

**Issue:** The fold starts at RECEIVED, so an event log that records "enter RECEIVED" as its first
event derives `None`. This is the behaviour the tests intend, but it is a contract Phase 42's
event-name mapping must honour, and it is stated nowhere except in a test loop.

**Fix:** state in the docstring that RECEIVED is implicit and is never an entered state.

### IN41-05: The pin test checks the working tree, never HEAD

**File:** `tests/test_run_service_pins.py:122-129`

**Issue:** A commit that changes a pinned file, followed by an uncommitted revert in the working
tree, passes. SVC-05's "certified code unchanged" is a claim about history.

**Fix:** add a leg comparing the `walk_blobs(HEAD)` blob for each pinned path with the opening
commit's blob.

### IN41-06: The request agreement test declares no hand-stricter case, but a `dict` subclass disagrees

**File:** `tests/test_run_service_request.py:118, 373-397`

**Issue:** An `OrderedDict` request is refused `SVC_REQUEST_NOT_AN_OBJECT` by the hand check and
accepted by the schema. It cannot come from `json.loads`, so it is not reachable through JSON.

**Fix:** note that the agreement scope is JSON-native values only.

### IN41-07: `run_id_for` and `request_digest` mint ids for stage-2-refused requests

**File:** `src/hayes_verify/run_service_request.py:272-299`

**Issue:** `identity_of` gates only on stage 1. A request with the wrong profile or control set
still receives an `SVC-` run id. This may be wanted for a rejected-request journal in Phase 42, but
it is unstated.

**Fix:** document it, or gate on stages 1 and 2.

---

_Reviewed: 2026-10-18_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
