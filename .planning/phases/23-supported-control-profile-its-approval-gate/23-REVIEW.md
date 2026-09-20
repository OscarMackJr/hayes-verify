---
phase: 23-supported-control-profile-its-approval-gate
reviewed: 2026-09-19T00:00:00Z
depth: deep
files_reviewed: 11
files_reviewed_list:
  - src/hayes_verify/demo1a_profile_ancestry.py
  - src/hayes_verify/demo1a_profile_approval_gate.py
  - src/hayes_verify/demo1a_profile_conditions.py
  - tests/test_demo1a_profile_ancestry.py
  - tests/test_demo1a_profile_approval_gate.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo1a_profile_checkpoint_record.py
  - tests/test_demo1a_profile_conditions.py
  - tests/test_demo1a_profile_records.py
  - tests/test_demo1a_phase23_governance.py
  - tests/test_demo1a_phase_governance.py
findings:
  critical: 2
  warning: 5
  info: 7
  total: 14
status: issues_found
---

# Phase 23: Code Review Report

**Reviewed:** 2026-09-19
**Depth:** deep
**Files Reviewed:** 11
**Status:** issues_found

## Summary

Three source modules and eight test files, reviewed against the milestone invariant that a
missing identity, authority, evidence, binding or authorization must produce a governed stop and
never an inferred PASS.

What holds. Every refusal path I traced end to end fails closed on an unreadable or absent source:
`_ruling_record_text` returns `""` on an unreadable blob and every item then reads unruled;
`ruled_rule_digests` returns `{}` with no question line and `_digest_as_ruled` then returns
`False`; `_item_sections` returns `None` for an absent or duplicated heading;
`pre_profile_ruling_phase_artifact_commits` raises rather than returning `()` when history is
unreadable. The selection regex is greedy, which is the safe direction -- a line carrying two
quoted labels captures neither. The `R1|R2P|R2` alternation is ordered so `R2P` cannot be read as
`R2` (reproduced). Refusal precedence is first-match-wins in fact, and the adjacent-pair
assertions in `test_the_refusal_precedence_is_first_match_wins` cover the whole chain. The
negative controls I checked are real: each `..._is_load_bearing` item rebinds a name the code
under test resolves through module globals at call time, so the mutation is genuinely observed,
and each planted-module leg feeds the plant through the same entry the real sweep uses.

What does not hold. Two fail-open paths, one of them the exact prose-asserts-a-control shape
CLAUDE.md § Threat models names. The approval gate pins the ruling record's **path** and not its
**commit**, so the T-23-33 mitigation ("ruled content swapped after the ruling", rated critical in
23-04-PLAN.md's register) is circular against any edit that touches the record itself; I
reproduced that all ten post-ruling commits, and HEAD, are accepted as the cited ruling commit.
And `_condition_two` derives DEMONSTRATED as the else-branch of a single-token test, so any
applicability value other than `APPLICABILITY_UNRESOLVED` -- including an unrecognised one paired
with an absent-entry reason code -- reads as authority present, with the reason code unchecked on
that branch. Every sibling function in the same module (`owner_for`, `evidence_source_class_for`,
`_check_rule`, `_require_confirmed_pin`) raises on an unknown token; this one does not.

Reproduction of every claim below used the bound interpreter only
(`./.venv/Scripts/python.exe`), read-only, against this working tree. No source file was
modified and no test file was run.

## Critical Issues

### CR-01: The approval gate pins the ruling record's path but not its commit, so "content swapped after the ruling" is closed only for swaps that leave the record alone

**File:** `src/hayes_verify/demo1a_profile_approval_gate.py:357-358` (`_record_path_is_phase_twenty_three`), `:390-402` (`_ruling_record_text`), `:424-431` (the gate's record-bound checks)

**Issue.** `approved_profile_refusal` proves three things about the ruling record: that the
Phase 21 gate accepts the citation (the commit is an ancestor of the caller's `reachable_from`,
the path resolves to a blob there, and the blob carries a ruled section); that
`profile["approval"]["ruling_record"]["path"]` equals `PHASE_TWENTY_THREE_RULING_RECORD_PATH`;
and that the record's text **at the commit the profile itself names** approves every item and
carries a digest for the selected rule equal to the profile's controls digest.

Nothing anywhere in the module constrains *which* commit that is. The profile chooses it.

I reproduced this. Taking the committed
`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` unchanged and substituting each
commit between the pinned ruling commit `3c8e899f0c` and HEAD into
`approval.ruling_record.commit`, then calling `approved_profile_refusal(..., reachable_from=HEAD)`:

- cites HEAD `d5b8f126e7` instead of `3c8e899f0c`: refusal `None` (consumed)
- commits after the ruling commit that the gate also accepts: **10 of 10**
- cites the ruling commit's first parent (the unruled skeleton): `PROFILE_APPROVAL_RECORD_NOT_RULED`

The failure scenario. The M2 question line in the record is the *only* source of the ruled
controls digest (`ruled_rule_digests` -> `question_as_asked(text, "M2")`). A single commit on the
trusted branch that edits `23-CHECKPOINT-PROFILE-REVIEW.md` -- replacing
`R1 sha256:fc4ba0cc...` with `R1 sha256:<new>`, or rewriting M2's selection to another rule --
together with a profile whose controls hash to `<new>` and which cites that new commit, returns
`None` from `approved_profile_refusal` and is consumed by `load_approved_profile`. There is no
refusal code for it; `APPROVAL_GATE_REFUSAL_CODES` has none. This needs strictly less capability
than the already-disclosed T-21-98 residual: T-21-98 is about *fabricating* a commit outside
recorded history, this needs only an ordinary commit on the branch.

The module docstring at `:12-13` states the gate refuses "a ruling record other than the Phase 23
record". A reader takes that to mean the record the developer ruled. It means path equality at a
caller-chosen commit. That is the failure shape CLAUDE.md § Threat models exists to stop: prose
asserting a control reads exactly like a control.

The commit *is* pinned -- but only in the test tree, and only over this repository's own document:
`tests/test_demo1a_profile_ancestry.py:49` declares `PROFILE_RULING_RECORD_COMMIT`, and
`tests/test_demo1a_profile_checkpoint_record.py:903` reports `PROFILE_CITES_ANOTHER_COMMIT` for
the on-disk profile. Neither reaches the gate a Phase 24-27 consumer calls, which is the whole
point of PROFILE-02 and of the standing consumer sweep in
`tests/test_demo1a_profile_boundaries.py`. A consumer under `tmp_path`, or a second profile
document, is unprotected.

**Fix.** Pin the ruling commit in the module, beside the path, with its own refusal code between
the path check and the option check:

```python
PROFILE_RULING_RECORD_COMMIT: Final[str] = "3c8e899f0cc489028e50396e6c0dd38f7355289a"
PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT: Final[str] = (
    "PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT"
)


def _record_commit_is_the_ruled_commit(profile: dict) -> bool:
    return profile["approval"]["ruling_record"]["commit"] == PROFILE_RULING_RECORD_COMMIT
```

called from `approved_profile_refusal` immediately after
`_record_path_is_phase_twenty_three`, with `PROFILE_RULING_RECORD_NOT_THE_RULED_COMMIT` inserted
into `APPROVAL_GATE_REFUSAL_CODES` at that position. Pinning the record's **blob sha256** instead
is equally sound and survives a rebase; pinning both is better. Under CLAUDE.md § Threat models
the fix is not complete until a named test enforces it -- a
`::test_a_profile_citing_a_later_commit_of_the_same_record_is_refused` item plus a
`::test_the_ruling_commit_check_is_load_bearing` monkeypatch leg -- and the new pair is added to
`CAPABILITY_CONTROL_GATES`. Move `PROFILE_RULING_RECORD_COMMIT` to the module and have
`tests/test_demo1a_profile_ancestry.py` import it, so one pin serves both.

### CR-02: `_condition_two` infers DEMONSTRATED from "not the unresolved token", and never checks the reason code on that branch

**File:** `src/hayes_verify/demo1a_profile_conditions.py:184-194`

**Issue.**

```python
status = (
    d0.NOT_DEMONSTRATED
    if record["applicability"] == resolution.APPLICABILITY_UNRESOLVED
    else d0.DEMONSTRATED
)
```

Condition 2 DEMONSTRATED is the claim "applicability is resolved at the pin" -- an
authority-present claim. It is derived here by negating a single token. Every value that is not
that token, recognised or not, reads as authority present. `_with_owner` then calls `owner_for`,
which validates the reason code only on the non-DEMONSTRATED branch
(`demo1a_profile_conditions.py:158-159` returns `None` before the closure check), so the reason is
never checked at all when the status is DEMONSTRATED.

Reproduced, calling the module's own functions directly:

```
record = {"control_id": "EMS-CTRL-901",
          "applicability": "SOMETHING_ELSE_ENTIRELY",
          "code": EMS_CONTROL_ENTRY_ABSENT,
          "applicability_rule_citations": []}

_condition_two(record)
  -> {'status': 'DEMONSTRATED', 'reason_codes': ['EMS_CONTROL_ENTRY_ABSENT'], 'evidence': []}
_with_owner("2", ...)
  -> {'status': 'DEMONSTRATED', ..., 'owner': None}
```

A control whose EMS entry is *absent* reads DEMONSTRATED, unowned, with no evidence, and is
therefore admitted by R0, R1, R2, R2P, R3 and R4 alike. The symmetric case is refused correctly --
an `APPLICABILITY_UNRESOLVED` record carrying `RESOLVED_APPLICABLE` raises
`ProfileConditionError: unknown reason 'RESOLVED_APPLICABLE' for condition 2` -- which is exactly
the asymmetry: the closed-vocabulary discipline is applied on one branch and not the other.

**Reachability, stated precisely.** I did **not** find an input to
`condition_map_at_confirmed_pin` that reaches this: the Phase 22 resolver validates its own
applicability vocabulary and refuses an unrecognised one with
`EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`, so every record it emits carries one of the three
declared tokens. The reachable surface is `condition_map_from_sources`, which is public,
documented as taking caller-supplied `resolver_records`, and exercised that way by
`tests/test_demo1a_profile_conditions.py::_resolver_record`. The defect is that the derivation
core relies on a *caller* to keep the invariant that every other function in the same module
enforces for itself, and it relies on it in the fail-open direction.

**Fix.** Validate the token against the resolver's own declared vocabulary and validate the
reason on both branches:

```python
_RESOLVED_APPLICABILITIES: Final[frozenset[str]] = frozenset(
    {resolution.APPLICABLE, resolution.NOT_APPLICABLE}
)


def _condition_two(record: Mapping) -> dict:
    applicability = record["applicability"]
    if applicability not in resolution.EXPECTED_APPLICABILITY_VOCABULARY:
        raise ProfileConditionError(
            f"unknown resolver applicability {applicability!r} for {record.get('control_id')!r}"
        )
    if applicability in _RESOLVED_APPLICABILITIES:
        if record["code"] not in (
            resolution.RESOLVED_APPLICABLE,
            resolution.RESOLVED_NOT_APPLICABLE,
        ):
            raise ProfileConditionError(
                f"resolved applicability {applicability!r} with non-resolving code "
                f"{record['code']!r}"
            )
        status = d0.DEMONSTRATED
    else:
        status = d0.NOT_DEMONSTRATED
    ...
```

`EXPECTED_APPLICABILITY_VOCABULARY` already exists at
`src/hayes_verify/demo1a_applicability_resolution.py:103` and is not imported here -- import it
rather than restating the three tokens. Add a named test alongside
`::test_the_owner_reason_closure_is_load_bearing`, for example
`::test_an_unknown_resolver_applicability_token_raises_rather_than_reading_demonstrated`, and add
`("_condition_two", "<that test>")` to `CAPABILITY_CONTROL_GATES`.

## Warnings

### WR-01: `profile_id` and `approval.approved_on` are unbound by the gate

**File:** `src/hayes_verify/demo1a_profile_approval_gate.py:410-436`

**Issue.** Reproduced against the real committed profile at HEAD:

```
real profile                              -> None
profile_id = "PROFILE-not-the-ruled-one"  -> None
approved_on = "1999-01-01"                -> None
controls reversed                         -> PROFILE_SEMANTICALLY_INVALID
```

The controls, the classes, the versions and the pin are all bound. The profile's own **identity**
is not: `PROFILE_ID` is declared at `:81` and referenced only by `approved_profile_from_candidate`,
never by a predicate the gate calls. Two profile documents carrying different `profile_id` values
and the same ruled controls are both consumable, so a later phase that keys anything on
`profile_id` can be handed either. `approved_on` is likewise free text within the schema's date
shape, including a date before the ruling commit -- a governance claim with nothing enforcing it,
while the machinery to enforce it already exists as `_approved_on_from_record` in
`tests/test_demo1a_profile_checkpoint_record.py:845`, in the test tree rather than the module.

Aggravating: `load_approved_profile` (`:451-467`) reads the **working tree**
(`path.is_file()`, `path.read_bytes()`), not a committed object, while D23-03/D23-04 bind every
other Phase 23 read to a commit. The boundaries sweep does not catch this because
`_demo0_or_working_tree_reads` is applied only to `_DERIVATION_MODULE`
(`tests/test_demo1a_profile_boundaries.py:429-436`). Content is still pinned by the digest, so the
concrete exposure is exactly the two unbound fields above, now settable by an uncommitted edit in
a dirty worktree.

**Fix.** Add to `approved_profile_refusal`, after the record-path check:

```python
if profile["profile_id"] != PROFILE_ID:
    return PROFILE_ID_NOT_AS_RULED
```

and bind `approved_on` to the date the ruling record's own provenance line carries, moving
`_approved_on_from_record` into the module. Declare both new codes in
`APPROVAL_GATE_REFUSAL_CODES` and give each a named test.

### WR-02: `approved_profile_from_candidate` raises `KeyError` where it documents `ProfileApprovalPreconditionError`, and projects the candidate's pin unchecked

**File:** `src/hayes_verify/demo1a_profile_approval_gate.py:490-526`

**Issue.** The docstring promises `ProfileApprovalPreconditionError` "for a record that is not a
candidate record, a rule outside R1, R2, R2P and R3, or a rule with no member". The guard at
`:498-503` checks only `record_kind` and the rule id; `:504`, `:505`, `:513` and `:514` then index
blindly. Reproduced:

```
{"record_kind": "DEMO1A_PROFILE_CANDIDATE"}                        -> KeyError: 'rules'
{"record_kind": ..., "rules": {"R1": {}}}                          -> KeyError: 'controls'
{"record_kind": ..., "rules": {"R1": {"controls": [ ... ]}}}       -> KeyError: 'ems_commit'
```

Separately, `:513` copies `candidate["ems_commit"]` into the projected `ems_pin` with no check
that it is the confirmed pin. Reproduced: a candidate record with
`ems_commit = "1111...1111"` yields `{'ems_commit': '1111111111111111111111111111111111111111'}`.
The gate refuses that profile afterwards with `PROFILE_EMS_PIN_NOT_CONFIRMED`, so the fail-open is
contained -- but D23-01's stated discipline is that a non-pin commit is refused *before* anything
is built, and this builder is the one place in Phase 23 that constructs a profile from a pin it
did not check. Note also that
`tests/test_demo1a_profile_checkpoint_record.py::_profile_on_disk_problems` calls this builder as
its source of truth for "what the ruling authorises"; a candidate record pinned elsewhere would
make that comparison compare two wrong things.

**Fix.** Convert the blind indexing into checked lookups that raise
`ProfileApprovalPreconditionError`, and refuse a candidate whose `ems_commit` is not
`resolution.CONFIRMED_EMS_PIN`:

```python
if candidate.get("ems_commit") != resolution.CONFIRMED_EMS_PIN:
    raise ProfileApprovalPreconditionError("the candidate is not pinned to the confirmed EMS pin")
entry = candidate.get("rules", {}).get(rule)
if not isinstance(entry, dict) or not isinstance(entry.get("controls"), list):
    raise ProfileApprovalPreconditionError(f"the candidate carries no controls for rule {rule!r}")
```

### WR-03: `ems_facts` and `applicability_fact` degrade to empty instead of refusing when a source is unadmitted

**File:** `src/hayes_verify/demo1a_profile_conditions.py:784-841` (`_parsed_controls`, `ems_facts`), `:995-1029` (`_classification_inputs`, `applicability_fact`)

**Issue.** `_parsed_controls` returns `[]` for a source that is absent, unadmitted or not
strictly parseable (`:789-792`), with no distinction between "this source names no control" and
"this source could not be read". `_classification_inputs` compounds it with
`facts.get("archive_classification_prerequisites") or []`.

The consequence lands in a governance statement the developer reads. With the EMS archive
unadmitted, `applicability_fact` renders:

> ... Resolving applicability would also need the **0** classification inputs the EMS archive
> authority names **()**, and the C1-approved target contract cannot carry them ...

A reader takes that as "there is nothing further needed". Likewise
`catalog_classification_status_counts`, `scope_registry_classification_status_counts` and
`archive_unresolved_reason_counts` all read `{}` for an unreadable source, and
`EMSREQ-CATALOG-STATUS` then renders `{}` against `{}` as though the two sources agreed. This is
the "empty result reads as nothing wrong" shape.

No test exercises it: `tests/test_demo1a_profile_records.py` only asserts the real-data values, and
there is no negative control for an unadmitted source anywhere in
`tests/test_demo1a_profile_conditions.py`.

**Fix.** Make the unreadable case a refusal rather than an empty one. `_parsed_controls` should
take the source's own `refusal_reason` into account and `ems_facts` should raise
`ProfileConditionError` when a source a rendered fact depends on is not admitted -- or, if the
facts must survive a partly unreadable pin, carry the refusal reason into the rendered text so the
sentence reads "the EMS archive authority could not be read at the pin (<reason>)" rather than
"the 0 classification inputs ... ()". Pair the change with a test that plants an unadmitted
archive source and asserts the refusal or the disclosing text.

### WR-04: the Phase 24-27 path predicate enumerates two shapes, and the escape is not among the three limits the module restates

**File:** `src/hayes_verify/demo1a_profile_ancestry.py:121-128` and `:29-32`

**Issue.** `is_phase_twenty_four_to_twenty_seven_path` accepts a path only if it matches
`^[.]planning/phases/2[4-7]-[^/]+/` or matches
`phase21_ancestry.is_demo1a_artifact_path` and is outside the pinned set. The second half is the
seven patterns at `demo1a_checkpoint_ancestry.py:80-88`, all of which require the literal
`demo1a` in the path.

So a Phase 24-27 **source** artifact escapes the pre-ruling walk entirely whenever its commit does
not also touch the phase's planning directory. Concretely, none of these is a Phase 24-27 path
under either half: `src/hayes_verify/aa4_result_sink.py`, `schemas/aa4_assessment_run.schema.json`,
`tests/fixtures/aa4/...`, `registry/...`, `src/hayes_verify/evaluator_families/<new>.py`, or any
Phase 25 collector or evaluator module named without the `demo1a_` prefix -- which is exactly what
B1's approved binding ids (`hayes.collector.*`, `hayes.evaluator.*`) forward-declare for Phase 25
to implement.

The module restates the Phase 21 walker's three limits at `:29-32` (rewritten history, a
pre-ruling edit to an already-pinned path, and tracking files belonging to no phase). This fourth
one -- a later-phase artifact outside both enumerated shapes -- is not among them, and it is the
one a Phase 25 implementation is most likely to hit. `test_no_phase_24_to_27_artifact_predates_the_profile_ruling`
returning `()` is therefore weaker than its name suggests, and its own non-vacuity argument
(the five throwaway histories) only proves the walker reports paths the predicate accepts.

**Fix.** Either state the limit plainly in the module docstring beside the other three, or -- the
stronger option, and the one the existing design already supports -- give each of Phases 24-27 a
declared path set the way Phases 20-23 have, and make the predicate "in a later phase's declared
set, or under `.planning/phases/2[4-7]-*/`". Until then the ROADMAP criterion-2 claim should be
worded as what is checked: no Phase 24-27 *planning* artifact and no new `demo1a_` namespace path
predates the ruling.

### WR-05: R4 admits a control whose blocking condition has no owner, and "exactly one owner" is not what any predicate checks

**File:** `src/hayes_verify/demo1a_profile_conditions.py:284-289` (`_not_demonstrated_owned`), `:307-312` (`_rule_four`), `:255-268` (`MEMBERSHIP_RULE_TEXT`)

**Issue.** `_rule_one` and `_rule_three` both pair their own predicate with
`_not_demonstrated_owned`. `_rule_four` does not: it asserts only that no blocking cell is owned
by `EMS_AUTHORITY`, which an **unowned** blocking cell satisfies vacuously. Reproduced over a
hand-built row whose condition 4 is `NOT_DEMONSTRATED` with `owner: None`:

```
R4 -> ('EMS-CTRL-901',)      # admitted
R1 -> ()                     # refused
R3 -> ()                     # refused
```

R4 therefore admits a control carrying a gap nobody is responsible for, which is the opposite of
what an ownership-based rule is for. Not reachable through `_with_owner`, which sets an owner for
every non-DEMONSTRATED cell; reachable through a caller-supplied map, which is how
`candidate_control_ids` is documented and tested.

Separately, `MEMBERSHIP_RULE_TEXT["R1"]` and `["R3"]` both say "has **exactly one** owner", and
`_not_demonstrated_owned`'s docstring name says the same. What the code checks is
`cell["owner"] in CONDITION_OWNERS` -- membership, not cardinality. The cell shape carries a single
`owner` scalar, so the two coincide today, but the rule text pinned in the candidate record and
shown to the developer describes a check that does not exist.

**Fix.** Either add `and _not_demonstrated_owned(row)` to `_rule_four` -- which changes a
pre-registered rule and so needs its text and its recorded populations updated together -- or
state in `MEMBERSHIP_RULE_TEXT["R4"]` that it is deliberately the weaker rule and does not require
ownership. Reword R1's and R3's text to "has an owner in `CONDITION_OWNERS`", matching the check.

## Info

### IN-01: `APPROVAL_GATE_REFUSAL_CODES` is dead data whose order is not the enforced order

**File:** `src/hayes_verify/demo1a_profile_approval_gate.py:136-145`

The tuple is referenced nowhere in the module -- only by
`tests/test_demo1a_profile_approval_gate.py:601`. The real precedence is
`ABSENT, UNREADABLE, <the eight Phase 21 codes>, PIN, PATH, OPTION, DIGEST, VERSION, CLASSES`;
the tuple omits the middle eight, which the comment at `:134-135` discloses. Nothing derives the
`if` chain from the tuple, so the two can drift. Deriving the chain from a
`(code, predicate)` tuple would make the declared order the enforced order.

### IN-02: `_ALLOWED_DEMO0_NAMES` carries a stale entry no Phase 23 module uses

**File:** `tests/test_demo1a_profile_boundaries.py:144-156`

`_registry_row` is allowlisted; `src/hayes_verify/demo1a_profile_conditions.py` references only
`d0._entry_for` and `d0.registry_header_findings` among the private/pure helpers. The sibling
allowlists (`_ROUTING_ALLOWLIST`, `_CONSUMER_ALLOWLIST`) are each asserted equal to the measured
flagged set; this one is not, so it can widen or go stale silently. Remove the entry, or add an
assertion that every allowlisted DEMO-0 name is actually referenced.

### IN-03: `_demo0_name_allowed` blanket-allows any upper-case DEMO-0 attribute

**File:** `tests/test_demo1a_profile_boundaries.py:236-237`

`return name in _ALLOWED_DEMO0_NAMES or name.isupper()`. The forbidden path constants
(`DEFAULT_OUTPUT_PATH`, `AUTHORITY_RECORD_PATH`, `SCHEMA_PATH`, `_REPOSITORY_ROOT`) are caught by
the earlier `_FORBIDDEN_DEMO0_NAMES` branch, so the sweep is correct today; a *future* upper-case
DEMO-0 path or output constant would pass the D23-06 boundary unless someone also remembers to add
it to the forbidden set. An explicit allowlist of the constants Phase 23 actually reads
(`CONDITION_KEYS`, `CONDITION_STATUSES`, `DEMONSTRATED`, `NOT_DEMONSTRATED`, `FAILED`,
`PUBLISHED_EMS_SOURCE_PATHS`, `PUBLISHED_REGISTRY_PATH`, `EVALUATOR_*`, the reason codes) would
close it.

### IN-04: the ruling-commit test asserts less than its name and its comment claim

**File:** `tests/test_demo1a_profile_ancestry.py:273-306`

`assert any(label is not None for label in selections.values())` -- one ruled item satisfies it.
The name says "is the first ruled version of the record". The parent-is-fully-unruled and
diff-touches-only-the-record legs do most of the work, so the conclusion happens to hold; the
assertion should be `all(...)` (or an explicit count) to say so. Separately, the comment at
`:44-46` states that `git log --format=%H -- <path>` "lists exactly two commits" -- prose with no
enforcing check, which is the CLAUDE.md § Threat models shape in miniature. Assert the commit count
over the path, or drop the claim.

### IN-05: the C2 fallback enum is read as "the first `allOf` member carrying an enum"

**File:** `src/hayes_verify/demo1a_profile_approval_gate.py:190-198`

`next(part["enum"] for part in ... if "enum" in part)` takes the first enum-bearing `allOf`
member. `unresolved_fallback_outcome` has exactly one today, so the read is correct; a second
restricting enum added later would be silently ignored and the accepted subset would be wider than
the schema's. A schema with no enum member raises a bare `StopIteration` at import. The pinned test
at `tests/test_demo1a_profile_approval_gate.py:952` uses `(enum,) = [...]` and would fire, so the
exposure is bounded -- but the module's own read should be the strict one:
`enums = [part["enum"] for part in ... if "enum" in part]` with an explicit length check, or an
intersection of every enum present.

### IN-06: module-level `assert` invariants are stripped under `-O`

**File:** `src/hayes_verify/demo1a_profile_ancestry.py:69`, `:93`, `:100-102`

The 4/15/71 path-set cardinality pins are import-time `assert` statements and vanish under
`python -O`. The same pattern is inherited from `demo1a_checkpoint_ancestry.py:130`/`:160`/`:165`,
so this is consistency with an existing precedent rather than a new defect -- but the pins are
load-bearing for the ancestry predicate's soundness, and a `raise` would survive optimisation.

### IN-07: committed test evidence collects `FunctionDef` only, not `AsyncFunctionDef`

**File:** `src/hayes_verify/demo1a_profile_conditions.py:693-697`

`_committed_test_evidence` gathers `node.name` for `isinstance(node, ast.FunctionDef)`. An
`async def test_*` at module top level contributes no name, so conditions 7-10 would read
NOT_DEMONSTRATED for a family whose only named tests are async. The direction is fail-closed, and
the docstring says it follows DEMO-0's own matching logic, so the divergence may be deliberate --
but it is not stated. Either add `ast.AsyncFunctionDef` or note that async test functions are not
recognised as named test evidence.

---

_Reviewed: 2026-09-19_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
