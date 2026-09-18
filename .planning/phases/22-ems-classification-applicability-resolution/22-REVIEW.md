---
phase: 22-ems-classification-applicability-resolution
reviewed: 2026-09-18T00:00:00Z
depth: deep
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo1a_applicability_resolution.py
  - tests/test_demo1a_applicability_resolution.py
  - tests/test_demo1a_phase22_governance.py
findings:
  critical: 5
  warning: 7
  info: 6
  total: 18
status: issues_found
---

# Phase 22: Code Review Report

**Reviewed:** 2026-09-18
**Depth:** deep (cross-file: `demo1a_git_reader`, `demo0_source_classifier`, `test_demo1a_phase21_governance`, 22-CONTEXT D22-01..D22-08, all four plan threat registers)
**Files Reviewed:** 3
**Status:** issues_found

## Summary

The resolver's refusal precedence matches the declared `RESOLUTION_CODES` order. The three
document-level semantics blocks and the per-entry default check are strict about type and value.
The real-data sweep is honestly `APPLICABILITY_UNRESOLVED` for all 80 controls.

The defects are in the resolving path, which only the synthetic fixture reaches, and in the
whole-population sweep:

- **Loosely-typed authority.** Any non-`null` `not_applicable_authority` counts as authority. That
  includes `""`, `false`, `0`, `[]`, `{}` and the string `"null"`.
- **Extra rule keys ignored.** A recognised rule's extra keys are silently dropped. This
  contradicts the module docstring and T-22-17.
- **Sweep attributes records by lookup.** The sweep looks each entry up again by its `control_id`
  instead of resolving the entry it is iterating over. As a result, duplicate ids and id-less or
  non-mapping entries all inherit another entry's `NOT_APPLICABLE`.
- **Empty sweep hides refusals.** The sweep returns `()` for documents that were admitted and read
  but refused. That discards both the refusal code and the D22-06 citation, so `uncited_resolutions`
  passes vacuously on it.

Every Critical below was reproduced with `./.venv/Scripts/python.exe` against real throwaway git
repositories under the session scratchpad. None of these inputs is exercised by any existing test,
and several "load-bearing" legs in the test file neutralise a test-local stub rather than the module.

The governance sweep (`test_demo1a_phase22_governance.py`) is sound. It is non-vacuous, it imports
its detectors, and its exclusion set is empty and asserted to be empty. It has only Info-level notes.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR-01: Any non-`null` `not_applicable_authority`, including `""`, `false`, `0`, `[]`, `{}` or `"null"`, is accepted as authority and resolves `NOT_APPLICABLE`

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:460-461`
**Issue:** The authority gate is `if entry.get("not_applicable_authority") is None`. Only a JSON
`null` or an absent key refuses. Every other JSON value passes as "authority confirmed". That
includes values that plainly declare no authority, which is the APPLIC-02 fail-open (T-22-02) at
the last gate before `NOT_APPLICABLE`. The module applies `_is_exactly_true` row-0 discipline to
every EMS boolean flag, but not to the one field that authorises a not-applicable answer.

Reproduced end to end through `_resolve_from_document`, with a recognised rule and a matching
target. Each of these authority values resolved `RESOLVED_NOT_APPLICABLE`:
`''`, `False`, `0`, `[]`, `{}`, `'null'`, `'  \n'`.

**Scope:** the rule that separates affected from unaffected inputs is `value is None`. Unaffected:
JSON `null`, or the key absent. Affected: every other JSON type and value, namely every string
(empty, whitespace-only, control-character-only, or `"null"`), both booleans, every number, every
array and every object. The defect is reachable only when the rule is recognised and every target
fact is known and matching, which today means synthetic data only.

**Fix:** Admit only a non-empty, stripped, printable string (or whatever exact shape EMS commits to
when it publishes one), and refuse everything else:
```python
authority = entry.get("not_applicable_authority")
if not (
    isinstance(authority, str)
    and authority == authority.strip()
    and authority != ""
    and authority.isprintable()
):
    return EMS_NOT_APPLICABLE_AUTHORITY_ABSENT
```
Add a parametrized leg over `""`, `False`, `0`, `[]`, `{}`, `"null"` and `" \n"` that requires
`EMS_NOT_APPLICABLE_AUTHORITY_ABSENT`.

### CR-02: A rule with the recognised `rule_kind` but extra structure is interpreted anyway, with the extra keys silently dropped. This contradicts the module docstring and T-22-17

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:307-325` (docstring claim at 35-37 and 311-313)
**Issue:** `_recognised_rule_when` checks `rule_kind` and `when`, and ignores every other key of the
rule mapping. The module docstring (lines 35-37) says a rule "with this exact `rule_kind` but
unfamiliar structure, is refused as unrecognised". T-22-17's mitigation cell says recognition
"admits exactly one mapping shape and refuses everything else". Neither claim is true, and neither
is tested: the four parametrized shapes at test lines 569-591 never add a key to a correctly-kinded
rule.

Reproduced with
`{"rule_kind": HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1, "when": {...}, "unless": {"contains_customer_data": "KNOWN_TRUE"}, "match": "any"}`
and target `contains_customer_data = KNOWN_TRUE`. The result was `RESOLVED_NOT_APPLICABLE`. The
`unless` clause, which should have blocked it, was ignored, as was the `any` semantics.

**Scope:** affected when a rule is a mapping whose `rule_kind` equals the constant and whose keys
are a strict superset of `{"rule_kind", "when"}`. Unaffected when the keys are exactly those two.
The same looseness applies to the entry itself: keys other than the five the module reads are
ignored. That is acceptable only because none of them can loosen a refusal. The rule mapping is
different, because its keys are its semantics.

**Fix:**
```python
if not isinstance(rule, dict) or set(rule) != {"rule_kind", "when"}:
    return None
if type(rule["rule_kind"]) is not str or rule["rule_kind"] != RECOGNISED_NOT_APPLICABLE_RULE_KIND:
    return None
```
Add an `extra_key_on_recognised_kind` case to `_UNRECOGNISED_RULE_SHAPES`.

### CR-03: A duplicate `control_id` resolves by first match, so a second, contradictory entry is reported `NOT_APPLICABLE` by the sweep and hidden from the single-control entry point

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:297-304`, `573-581`
**Issue:** `_matching_control_entry` returns the first entry whose `control_id` equals the request.
`resolve_every_control` iterates the entries, but for each one it resolves by id lookup, not by
the entry in hand. Two entries sharing an id therefore both resolve from the first.

Reproduced with a document holding `[SYN-1 with a recognised rule and authority, SYN-1 with a null rule and null authority]`.
The sweep produced two records, both `RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE`. The second entry
declared no rule and no authority, yet its record says `NOT_APPLICABLE`.
`resolve_control_applicability("SYN-1")` also returns `RESOLVED_NOT_APPLICABLE`, even though the
document is self-contradictory about that control. The 80-way authority-distribution witness
(test 1393-1424) cannot see this, because the real ids are unique.

**Scope:** any document in which two or more entries share a `control_id` value. Every entry after
the first with that id is misattributed. The single-control answer is order-dependent whenever the
duplicates disagree.

**Fix:** Refuse ambiguity. Add a refusal code, for example `EMS_CONTROL_ENTRY_AMBIGUOUS`, placed
after `EMS_CONTROL_ENTRY_ABSENT` in `RESOLUTION_CODES`, and give it a named leg. Have the sweep
resolve the entry it is iterating (`_resolve_entry(entry, ...)`) rather than re-looking it up:
```python
matches = [c for c in controls if isinstance(c, dict) and c.get("control_id") == control_id]
if len(matches) > 1:
    return EMS_CONTROL_ENTRY_AMBIGUOUS
```

### CR-04: Non-mapping and id-less entries all resolve through whichever entry lacks a `control_id`, so a string, a number or `null` in `controls` is reported `NOT_APPLICABLE`

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:573-581`, `297-304`, `472-478`
**Issue:** For a non-mapping entry, the sweep passes `control_id=None` to `_resolve_from_document`.
`_matching_control_entry(document, None)` then matches the first mapping whose
`candidate.get("control_id") == None`, which is any entry missing the key or carrying `null`. The
docstring (lines 555-556) promises such an entry "still yields a record (with `control_id` `None`),
so no entry silently vanishes". It does yield a record, but that record is another entry's answer.
`resolve_control_applicability` never validates `control_id` either, so a caller passing `None`
reaches the same match.

Reproduced with `controls = ["garbage", 42, null, {<recognised rule + authority, no control_id>}]`.
All four records were `None RESOLVED_NOT_APPLICABLE NOT_APPLICABLE`, and
`uncited_resolutions(records) == ()`. `resolve_control_applicability(None, ...)` also returned
`RESOLVED_NOT_APPLICABLE`.

**Scope:** affected entries are every non-`dict` entry, every `dict` entry with no `control_id` key,
and every `dict` entry with `control_id: null`. All of them resolve from the first `dict` entry of
the last two kinds. If there is no such entry, they refuse `EMS_CONTROL_ENTRY_ABSENT`, which fails
closed but gives the wrong reason. Entries with a non-`str` `control_id`, such as `1`, `true` or
`["x"]`, are accepted with no type check. Python's `1 == True` also lets a request for `True`
match an entry whose id is `1`.

**Fix:** Validate the requested id as a non-empty `str` (raise `ApplicabilityPreconditionError`
otherwise). In the sweep, resolve each entry directly, and give a non-mapping or
non-`str`-id entry its own refusal record, for example `EMS_CONTROL_ENTRY_MALFORMED`, rather than a
lookup:
```python
if not isinstance(control_id, str) or not control_id:
    raise ApplicabilityPreconditionError(f"control_id {control_id!r} is not a non-empty str")
```

### CR-05: `resolve_every_control` returns `()` for a source that was admitted and read, discarding the refusal code and its D22-06 citation. `uncited_resolutions` then passes vacuously

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:567-572` (docstring 558-561)
**Issue:** Five different situations collapse into the same empty tuple:
- the source was refused before admission (nothing read, so this one is legitimate);
- the bytes do not decode or parse;
- `controls` is absent or not a list;
- `controls` is `[]`;
- `controls` is not a list and the semantics blocks are also wrong.

In all but the first, the blob *was* read. The single-control entry point returns a cited refusal
(`EMS_SOURCE_DOCUMENT_UNREADABLE`, `EMS_CONTROL_ENTRY_ABSENT` or
`EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`, each with one citation). The sweep returns nothing.
That breaks D22-06's "cite whenever a source was actually read" for the population entry point:
`uncited_resolutions(())` is `()`, so the citation gate is green over a read-but-unreadable source.

D22-07 defines the honest demonstration as "zero resolved controls, a run status of
`NO_CONTROL_RESOLVED`". An empty sweep is indistinguishable from that in any count-based consumer.
It is equally consistent with "nothing to resolve", and the only protection is a docstring
sentence. `test_the_uncited_check_does_not_report_a_source_that_was_never_read` (test 1565)
asserts `() ` for the refused case and so pins the ambiguity rather than resolving it.

Reproduced:
```
unparseable                    sweep=() uncited=() single_code=EMS_SOURCE_DOCUMENT_UNREADABLE single_cites=1
controls_empty                 sweep=() uncited=() single_code=EMS_CONTROL_ENTRY_ABSENT        single_cites=1
controls_not_list              sweep=() uncited=() single_code=EMS_CONTROL_ENTRY_ABSENT        single_cites=1
bad_semantics_and_no_controls  sweep=() uncited=() single_code=EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED single_cites=1
```

**Scope:** every path through lines 567-572 except `admitted is None`. That is, every admitted
document whose parsed value is not a `dict` with a non-empty `controls` list.

**Fix:** Return a population-level result that carries the refusal instead of an empty tuple. For
example, return `{"population_code": ..., "citation": ..., "records": (...)}`, or raise or return a
single document-level refusal record carrying the code `applicability_refusal(None, document=...)`
reports and the citation. At minimum, make the sweep's return type distinguish "refused before
read", "read and refused" and "read, N records", and add a sweep leg for the unparseable and
`controls: []` cases that asserts a cited refusal.

## Warnings

### WR-01: `when` is validated by value membership only, so a rule keyed on `UNKNOWN` or on an undeclared field is "recognised" and deterministically resolves `APPLICABLE`

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:320-324`, `463-467`, `705-708`
**Issue:** `when` values may be any of the three `EXPECTED_CLASSIFICATION_STATES`, including
`UNKNOWN`. But `applicability_refusal` requires every named target fact to be `KNOWN_*`. A rule
`{"production": "UNKNOWN"}` can therefore never match, and it resolves `RESOLVED_APPLICABLE` for
every known target. Reproduced: `KNOWN_TRUE` gives `RESOLVED_APPLICABLE`, `KNOWN_FALSE` gives
`RESOLVED_APPLICABLE`, and `UNKNOWN` gives `TARGET_CLASSIFICATION_UNKNOWN`.

Such a rule also contradicts EMS's own `unknown_is_not_not_applicable`. It should be refused as
unrecognised, not turned into an answer. Field names are also unconstrained. `""`, `"production\n"`
or a name absent from `classification_vocabulary.fields` are all accepted, and the docstring at
365-366 says `fields` is "deliberately not interpreted".

**Fix:** Restrict `when` values to `_KNOWN_CLASSIFICATION_STATES`. Require every `when` key to be a
member of the document's own `classification_vocabulary.fields` (validated as a list of non-empty
strings), and refuse `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED` otherwise.

### WR-02: `uncited_resolutions` counts citations but never inspects them, so `[{}]`, `[None]`, `["x"]` and a catalog-path citation all pass as cited

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:606-608`
**Issue:** The D22-06 gate is `isinstance(citations, list) and citations`. Reproduced: each of
`[{}]`, `[None]`, `["x"]` and `[{"path": "registry/control_catalog.yaml"}]` on a
`RESOLVED_NOT_APPLICABLE` record returns `()`. D22-06 requires each citation to name commit, path
and blob. The only content check is the shipped `$defs` validation, which runs in tests over the
real sweep only, and not inside the gate a consumer would call.
**Fix:** Inside `uncited_resolutions`, require every citation to be a `dict` with exactly
`{"ems_commit", "path", "blob"}`, 40-hex `ems_commit`/`blob`, and `path == EMS_APPLICABILITY_AUTHORITY_PATH`.
Alternatively, call `definition_errors(..., "applicability_rule_citation", c)` there. Report the
record otherwise.

### WR-03: Unhashable target values and deeply nested JSON raise uncaught exceptions instead of refusing, and one bad value aborts the whole 80-control sweep

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:465-466`, `653-656`
**Issue:**
- **Unhashable target value.** `actual_state not in _KNOWN_CLASSIFICATION_STATES` is a `frozenset`
  membership test. A `target_classification` value that is a list or dict raises
  `TypeError: unhashable type`. Reproduced with `{"production": ["KNOWN_FALSE"], ...}`.
- **Deeply nested JSON.** `json.loads` on a deeply nested blob raises `RecursionError`, which is
  not in the `(UnicodeDecodeError, json.JSONDecodeError)` catch. Reproduced: `RecursionError`
  escapes rather than `EMS_SOURCE_DOCUMENT_UNREADABLE`.

Neither exception is `ApplicabilityPreconditionError`, and `resolve_every_control` has no per-entry
isolation.

**Fix:** Test `isinstance(actual_state, str) and actual_state in (...)`, or validate
`target_classification` up front as `dict[str, str]` and raise `ApplicabilityPreconditionError`.
Add `RecursionError` (and `ValueError` generally) to the parse catch.

### WR-04: Git failures after the precondition check are either reported as a content refusal or escape as a raw `GitReadError`, collapsing the raise-versus-refuse distinction the module promises

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:246-252`, `646-652`, `660-668`; docstring 218-227, 481-483
**Issue:**
- **Tree-walk failure.** A `walk_blobs` failure after `_require_resolvable_pin` succeeded is
  turned into `read_failed=True`, then `UNRESOLVED/SOURCE_READ_FAILED`, then
  `EMS_SOURCE_REFUSED_AS_AUTHORITY` with no citation. That is the same record as "path absent".
  `_source_refused_record` discards both the classifier's `reason` and the admission
  `refusal_reason`, so the two cannot be told apart.
- **Blob read failure.** A `read_blob_bytes` failure is not caught at all. Reproduced with a tree
  whose authority entry points at a missing blob: `GitReadError` escaped, and it is not an
  `ApplicabilityPreconditionError`.

This is the very distinction the `ApplicabilityPreconditionError` docstring says "must stay
distinguishable".

**Fix:** Carry the classifier `reason` and admission `refusal_reason` into the refused record. Wrap
`read_blob_bytes` (and a post-precondition `walk_blobs` failure) as `ApplicabilityPreconditionError`
or a distinct read-failure code, and document which one applies.

### WR-05: The authority path's tree-entry mode is never checked, so a symlink (`120000`) is admitted and resolves, and a gitlink (`160000`) crashes

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:265-275`, `649-652`
**Issue:** `walk_blobs` returns every non-tree entry with its mode. `classify_ems_source_at_pin`
uses `blobs[path][1]` and ignores `blobs[path][0]`.
- **Symlink.** Reproduced: a `120000` entry whose link-target bytes are the JSON document resolves
  `RESOLVED_NOT_APPLICABLE`. A checkout of that commit would not contain that document at that
  path.
- **Gitlink.** A `160000` gitlink's object id is a commit, so `read_blob_bytes` fails with an
  uncaught `GitReadError` (see WR-04).

**Fix:** Admit only mode `100644` (or `100644`/`100755`). Treat any other mode as not a
publishable source: `read_failed`, or a dedicated classifier input.

### WR-06: Several "load-bearing" legs neutralise a test-local stub, not the module, so they cannot fail on a regression. T-22-06's mitigation cell overstates what its named test does

**File:** `tests/test_demo1a_applicability_resolution.py:468-476`, `633-648`, `651-669`, `672-695`, `698-727`
**Issue:**
- **Four neutralised stubs.** `test_the_document_unreadable_check_is_load_bearing`,
  `test_the_entry_absent_check_is_load_bearing`, `test_the_rule_shape_recognition_check_is_load_bearing`
  and `test_the_not_applicable_authority_absent_check_is_load_bearing` each define a local
  `_neutralised` function and assert that *it* returns the wrong answer. That is true by
  construction. They then assert the real function's answer, which the direct legs already assert.
  None of them substitutes the neutralised check into `r` (compare `_load_bearing_pair`, 936-950,
  which does it correctly via `monkeypatch.setattr(..., raising=True)`). If the real check were
  deleted, the stub assertions would still pass, and only the duplicated real-code assertion would
  catch it.
- **Tautological pin leg.** `test_the_pin_equality_check_is_load_bearing` asserts
  `perturbed != CONFIRMED_EMS_PIN`, which is tautological. It never runs `_ruling_record_pin` or
  the equality against a perturbed record text. T-22-06's mitigation cell (22-01-PLAN.md:527)
  names it as "proving the comparison fires on a one-character perturbation". Under CLAUDE.md
  § Threat models, that is a named gate that does not do what the cell says.

**Fix:** Rewrite each leg to monkeypatch the real predicate or helper in `r` (or to feed a perturbed
in-memory record text through `_d1_section_text`'s regex and the equality), and assert the
module's own output changes. Factor `_d1_section_text` to accept text so it can be driven in
memory.

### WR-07: `classification_vocabulary` tolerates extra keys while `not_applicable_semantics` requires the exact key set, so a new EMS flag that changes unknown handling is silently accepted

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:361-377` vs `346-358`
**Issue:** `_not_applicable_semantics_recognised` enforces `set(semantics) == set(EXPECTED_...)`.
`_classification_vocabulary_recognised` checks `states` and two flags and ignores everything else.
A future EMS commit adding, say, `"unknown_is_false_for": ["production"]` would pass the
semantics gate unchanged, which is the exact drift T-22-15 exists to catch ("a future EMS commit
silently changing ... `classification_vocabulary`").
**Fix:** Pin the key set to `{"states", "fields", *EXPECTED_CLASSIFICATION_VOCABULARY_FLAGS}` (with
`fields` validated per WR-01), and add an `extra_flag` case to the classification-vocabulary
parametrization.

## Info

### IN-01: The precedence proof exercises 4 of the 11 refusal members

**File:** `tests/test_demo1a_applicability_resolution.py:1064-1102`
**Issue:** The chain covers VOCAB → ENTRY_ABSENT → RULE_ABSENT → AUTHORITY_ABSENT. These adjacent
pairs have no leg observing which one wins when both are present:
- UNREADABLE/semantics;
- the three semantics codes, against each other (only the pure `ems_semantics_problems` order is
  checked);
- ENTRY_ABSENT/DEFAULT;
- DEFAULT/RULE_ABSENT;
- RULE_SHAPE/AUTHORITY;
- AUTHORITY/TARGET_UNKNOWN.

The code order is correct today (verified by reading lines 439-469). A reorder of those pairs
would not be caught.
**Fix:** Extend the chain to trip every member at once and peel one cause at a time through all 11.

### IN-02: Duplicate JSON keys resolve last-wins, and `NaN`/`Infinity` are accepted

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:654`
**Issue:** `json.loads` silently keeps the last of duplicate keys. For example,
`{"not_applicable_authority": null, "not_applicable_authority": "X"}` yields `"X"`. It also
accepts non-standard `NaN` literals. The result is a parser differential with any stricter EMS
validator.
**Fix:** `json.loads(..., object_pairs_hook=_refuse_duplicates, parse_constant=_refuse)` and map
those errors to `EMS_SOURCE_DOCUMENT_UNREADABLE`.

### IN-03: Passthrough fields are recorded unvalidated, even under a semantics refusal

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:680-684`
**Issue:** `ems_unresolved_reason` and `ems_required_non_repository_authority` are copied verbatim,
whatever their type. That happens even when the document was refused because its semantics are
unrecognised, so the record carries values interpreted through semantics the module just rejected.
**Fix:** Populate them only once the semantics gate has passed, or type-check them as `str | None`.

### IN-04: Test helper `_with` shadows the imported `copy` module

**File:** `tests/test_demo1a_applicability_resolution.py:767`
**Issue:** `copy = dict(base)` shadows `import copy` (line 34), which `copy.deepcopy` at line 1547
depends on. It is harmless today because the shadow is function-local.
**Fix:** Rename it to `changed`.

### IN-05: Three consecutive blank lines before the 22-04 section

**File:** `tests/test_demo1a_applicability_resolution.py:1763-1765`
**Fix:** Reduce to two.

### IN-06: The governance reach check declares only the four PLAN files, and its non-vacuity leg tests set subtraction rather than the scanner

**File:** `tests/test_demo1a_phase22_governance.py:58-63`, `136-145`
**Issue:** If `22-CONTEXT.md`, `22-RESEARCH.md`, `22-RED-OBSERVATIONS.md`, `22-ORIGIN-MAIN-ROWS.md`
or a SUMMARY were renamed out of the `22-*.md` glob, no test would notice (the glob is still
non-empty). `test_the_scanner_reach_check_fires_on_a_withheld_plan` removes a name from `reached`
after scanning, so it can never observe a scanner defect. The same pattern appears in the Phase 21
file. The gate itself is sound: it is non-vacuous, it imports its detectors, and its exclusion set
is empty and asserted empty.
**Fix:** Declare the full expected document set, or at least CONTEXT, RESEARCH and
RED-OBSERVATIONS alongside the PLANs.

---

_Reviewed: 2026-09-18_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
