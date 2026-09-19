---
phase: 22-ems-classification-applicability-resolution
reviewed: 2026-09-19T00:00:00Z
depth: deep
review_kind: gap-closure re-review (round 2)
diff_base: 16c9a3431e
supersedes: none (22-REVIEW.md is left intact; its CR-/WR-/IN- IDs remain citable)
files_reviewed: 3
files_reviewed_list:
  - src/hayes_verify/demo1a_applicability_resolution.py
  - tests/test_demo1a_applicability_resolution.py
  - tests/test_demo1a_phase22_governance.py
findings:
  critical: 1
  warning: 5
  info: 2
  total: 8
status: issues_found
---

# Phase 22: Gap-Closure Code Review Report (round 2)

**Reviewed:** 2026-09-19
**Depth:** deep. Cross-file coverage: `demo1a_git_reader`, `demo0_source_classifier`, `schemas/demo1a_assessment_package.schema.json`, and the threat rows of `22-06-PLAN.md`.
**Diff reviewed:** `16c9a3431e..HEAD`. Commits d76f3f8067 through 86fcf46ef0 change the two files below. `tests/test_demo1a_phase22_governance.py` has no change in this range.
**Files Reviewed:** 3
**Status:** issues_found
**ID prefix:** `GC-`. Round-1 IDs (CR-/WR-/IN-) refer to `22-REVIEW.md`.

## Summary

Each of the thirteen round-1 findings claimed closed was attacked again at HEAD. The inputs were new
ones, not the ones the SUMMARYs quote. They ran through `./.venv/Scripts/python.exe` against
throwaway git repositories under the session scratchpad (`gc_attack.py`, `gc_closure.py`,
`gc_mutant_plugin.py`).

- **Closed in full: ten.** Every new input designed to hit them fails closed.
- **Partially closed: three.** CR-02, CR-03 and WR-06.

Two things make them partial:

- **Duplicate JSON member names.** Round 1 recorded this as IN-02, an Info-level parser-differential
  note. It is now worse than described. The gap closure claims exact key sets ("a key outside
  either set is never silently dropped"), and last-wins parsing silently drops a whole rule
  `when`, an authority, a `control_id`, or an EMS semantics flag. This lets a document that
  declares `null` authority resolve `RESOLVED_NOT_APPLICABLE` (GC-CR-01).
- **The authority recogniser's three clauses are untested.** Each can be deleted with all 225 tests
  in the file still green (GC-WR-01). This is WR-06's defect class again. The deleted clauses are
  exactly the ones that make the Hayes-hypothetical authority distinguishable from any other
  authority.

The other new defects:

- `uncited_resolutions` raises on an unhashable `code` (GC-WR-02).
- `uncited_resolutions` exempts a `NOT_APPLICABLE`, zero-citation record whenever its `code` claims
  the source was unread (GC-WR-03).
- No resolved record carries the Hayes-hypothetical provenance its docstring promises (GC-WR-04).
- Under a document-level refusal, the sweep attributes passthrough from duplicate and id-less
  elements, and disagrees with the single-control entry point (GC-WR-05).

The precedence walk matches `RESOLUTION_CODES` exactly. The code order was read at lines 703-789.
The 19-pair stage chain covers every adjacent pair, and for a linear first-match walk that is
sufficient. Its reorder leg fires. Over resolving synthetic data, the sweep and the single call
agree for every well-formed, uniquely identified element. The one exception is GC-WR-05.

## Round-1 closure table

| Round-1 | Verdict | Fresh inputs used at HEAD (all via `.venv` Python) | Evidence / residue |
|---|---|---|---|
| CR-01 | **CLOSED** | Seven new authority values, each resolving to `EMS_NOT_APPLICABLE_AUTHORITY_UNRECOGNISED`: the *rule* kind used as `authority_kind`; ref `" x"`; ref `7`; an extra `scope` key; a missing ref; the bare kind string; the correct mapping wrapped in a list. | Behaviour is correct. Enforcement is not: no test reaches the kind, ref or key-set clause (GC-WR-01). A duplicated `not_applicable_authority` member reopens the fail-open (GC-CR-01). |
| CR-02 | **PARTIALLY CLOSED** | Refused: extra `priority` key; key `"when "`; kind-only rule; when-only rule; list-wrapped kind. | A rule carrying two `when` members resolves by the *last* one, and the first is silently dropped. That contradicts the closure's own "never silently dropped" (GC-CR-01). |
| CR-03 | **PARTIALLY CLOSED** | `[SYN-1(null rule), SYN-2, SYN-1]`: both SYN-1 records are `EMS_CONTROL_ENTRY_AMBIGUOUS`, and so is the single call. SYN-2 resolves. | An element whose JSON carries `"control_id":"SYN-1","control_id":"SYN-2"` escapes the ambiguity check and resolves `NOT_APPLICABLE` as SYN-2 (GC-CR-01). Under a document-level refusal, the duplicates' passthrough is attributed per element (GC-WR-05). |
| CR-04 | **CLOSED** | Elements `true`, `1.0`, `{"control_id":""}` and `{"control_id":["SYN-1"]}` are each `EMS_CONTROL_ENTRY_MALFORMED` with `control_id` `None`, and the well-formed sibling still resolves. Requested ids `""`, `0`, `False` and `("SYN-1",)` each raise `ApplicabilityPreconditionError`. | Passthrough residue on id-less elements under a document refusal: GC-WR-05. |
| CR-05 | **CLOSED** | Documents `{}`, `[]`, `42`, `{"controls": null}` and a BOM-prefixed `{}` each give exactly one cited population record. `uncited_resolutions` gives `()` on each, correctly. | None. |
| WR-01 | **CLOSED** | `when` values `{"production":"KNOWN_FALSE","tier":"UNKNOWN"}`, `{"Production":...}` and `{"production":"known_false"}` all give `EMS_NOT_APPLICABLE_RULE_SHAPE_UNRECOGNISED`. | None. |
| WR-02 | **CLOSED** | These are all reported: an extra citation key, an uppercase blob, a `./`-prefixed path, `[good, None]`, and a citation tuple instead of a list. | New defects inside the same gate: GC-WR-02 and GC-WR-03. Shape-only acceptance: GC-IN-02. |
| WR-03 | **CLOSED** | These targets raise `ApplicabilityPreconditionError` in both entry points: a bytes value, `"KNOWN_FALSE "`, a tuple key, and a `frozenset`. A 200,000-deep nested array gives `EMS_SOURCE_DOCUMENT_UNREADABLE` in both. | None. |
| WR-04 | **CLOSED** | A missing blob raises `ApplicabilityPreconditionError` with `__cause__` of type `GitReadError`. | The refused record still carries no classifier reason. A symlink and an absent path give identical records. That is acceptable only because read failures now raise. |
| WR-05 | **CLOSED** | Symlink `120000` with valid JSON bytes, and gitlink `160000`: both `EMS_SOURCE_REFUSED_AS_AUTHORITY` with 0 citations. `100755` is admitted. | None. |
| WR-06 | **PARTIALLY CLOSED** | Every leg named in round 1 now installs its stand-in into `r`, with `raising=True`. `test_the_pin_equality_check_is_load_bearing` now drives `_ruling_record_pin` over a perturbed text. | The defect class recurs on `_not_applicable_authority_recognised`'s three clauses. Each of three in-memory mutants passed all 225 tests (GC-WR-01). |
| WR-07 | **CLOSED** | Adding a fifth key refuses. | A *duplicated* flag member (`"unknown_is_not_false": false, "unknown_is_not_false": true`) passes, but that is GC-CR-01's root cause, not a fifth key. |
| IN-01 | **CLOSED** | Read `_entry_refusal` against `_PRECEDENCE_STAGES`. For a total first-match order, "every adjacent pair in order" implies the whole order. `test_the_stage_chain_fires_on_an_installed_reorder` observes row 15 flipping. | None. |

Known and deliberately open, per the brief: IN-03, IN-04, IN-05 and IN-06 are unchanged or no worse
than described. `tests/test_demo1a_phase22_governance.py` is untouched in the diff. IN-02 is **worse
than described** and is re-raised as GC-CR-01. The known observation about cited
`EMS_SOURCE_REFUSED_AS_AUTHORITY` records is not re-reported. GC-WR-03 is a different hole: a record
with *no* citation that claims `NOT_APPLICABLE`.

## Narrative Findings (AI reviewer)

## Critical Issues

### GC-CR-01: Duplicate JSON member names defeat the gap closure's exact-key-set guarantees. A document declaring `null` authority, or a contradictory `when`, resolves `RESOLVED_NOT_APPLICABLE` (IN-02, now worse than described)

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:1141-1149` (`_parse_document`), with its effect at 475-556, 592-632 and 413-435. The claims it falsifies are at 136-139 ("a key outside either set is never silently dropped") and 38-41.

**Issue:** `_parse_document` calls `json.loads(raw.decode("utf-8"))` with no `object_pairs_hook`, so
a repeated member name keeps its *last* value and discards the others without a trace. Round 1
recorded this as IN-02 (Info). Plans 22-05, 22-06 and 22-07 then built their closures on exact key
sets and on "never silently dropped". Duplicate members defeat each of those closures, and a
parser that keeps the *first* member (or rejects duplicates) reads a different, non-resolving
document.

Reproduced at HEAD (`scratchpad/gc_attack.py F` and an inline check). Each row uses the
recognised synthetic rule and authority and a matching target:

| Duplicated member | First value | Last value (used) | HEAD result |
|---|---|---|---|
| `not_applicable_authority` | `null` | recognised Hayes mapping | `RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE`, 1 citation |
| rule `when` | `{"production":"KNOWN_TRUE"}` (gives `APPLICABLE` for this target) | `{production, internet_exposed: KNOWN_FALSE}` | `RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE` |
| element `control_id` (beside a real `SYN-1`) | `"SYN-1"` (makes the id ambiguous) | `"SYN-2"` | the single call for `SYN-2` gives `RESOLVED_NOT_APPLICABLE`; the sweep does too, with no `EMS_CONTROL_ENTRY_AMBIGUOUS` anywhere |
| `not_applicable_semantics.absence_of_evidence_is_not_not_applicable` and `classification_vocabulary.unknown_is_not_false` | `false` | `true` | `ems_semantics_problems(...) == []` |

The first row is round 1's CR-01 fail-open in a new form: a document that says, among other
things, that there is no authority is resolved as authorised. The second row is round 1's CR-02:
extra rule structure silently dropped. The third bypasses CR-03's ambiguity refusal.

**Scope:** The deciding rule is whether any JSON object on a read path holds a repeated member
name. Affected: every object whose members this module interprets. That covers:
- the document root (`applicability_vocabulary`, `not_applicable_semantics`,
  `classification_vocabulary`, `controls`);
- each semantics block's flags, `fields` and `states`;
- each control element's `control_id`, `default_applicability_result`, `not_applicable_rule`,
  `not_applicable_authority`, `unresolved_reason` and `required_non_repository_authority`;
- the rule's `rule_kind` and `when`, and each `when` field name;
- the authority's `authority_kind` and `authority_ref`.

Unaffected: documents with unique member names everywhere, which includes the real pinned blob.
Resolving outcomes remain reachable only with the `HAYES_HYPOTHETICAL_` strings present, so today
this is synthetic-only. That is the same reachability as every round-1 Critical. The
refusal-side rows (semantics flags, ambiguity) do not need the Hayes strings at all.

**Fix:** Reject duplicates at parse time and map the rejection to `EMS_SOURCE_DOCUMENT_UNREADABLE`.
This also closes IN-02's `NaN`/`Infinity` half:
```python
class _DuplicateMemberError(ValueError):
    pass

def _refuse_duplicate_members(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        if key in result:
            raise _DuplicateMemberError(key)
        result[key] = value
    return result

def _refuse_constant(name: str) -> object:
    raise ValueError(name)

def _parse_document(raw: bytes) -> object | None:
    try:
        return json.loads(
            raw.decode("utf-8"),
            object_pairs_hook=_refuse_duplicate_members,
            parse_constant=_refuse_constant,
        )
    except _DOCUMENT_PARSE_FAILURES:
        return None
```
Add a parametrized leg over the four rows above that requires `EMS_SOURCE_DOCUMENT_UNREADABLE` in
both entry points. Add a load-bearing leg that removes the hook in memory and observes
`RESOLVED_NOT_APPLICABLE`.

## Warnings

### GC-WR-01: No test reaches the kind, ref or key-set clause of `_not_applicable_authority_recognised`. Each can be deleted with all 225 tests green, and the gate bound to `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` never compares that constant (WR-06 class; CLAUDE.md § Threat models)

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:544-556`; `tests/test_demo1a_applicability_resolution.py:2603-2690`, `2751-2764`; the binding at module lines 272-275; `22-06-PLAN.md:428` (T-22-59)

**Issue:** All 26 values in `_NON_NULL_AUTHORITY_VALUES` are bare scalars, lists, `{}` or `{"a": 1}`.
Every one fails on `isinstance(authority, dict)` or on the key-set test, *before* the kind or ref
is looked at. The load-bearing leg neutralises the whole function over `""`. No test anywhere
supplies a two-key mapping with a wrong `authority_kind` or a bad `authority_ref`, and none
supplies a mapping with the right kind plus an extra key. `grep authority_kind|authority_ref` in the
test file matches only the `_SYN_AUTHORITY` fixture at lines 90-91.

Measured: three in-memory mutants were installed through a pytest plugin (`scratchpad/gc_mutant_plugin.py`,
`-p gc_mutant_plugin`). No file was edited. The whole file ran under each mutant:

| Mutant | Effect | Result |
|---|---|---|
| `no_kind_check` | any `authority_kind` string accepted | exit 0, 225/225 passed |
| `no_ref_check` | any `authority_ref` accepted | exit 0, 225/225 passed |
| `no_keyset_check` | extra authority keys silently dropped | exit 0, 225/225 passed |

Under `no_kind_check`, `{"authority_kind": "EMS_REAL_AUTHORITY_V1", "authority_ref": "x"}` makes
`applicability_refusal` return `None`. That is a resolution on an authority shape Hayes never
declared, and it is precisely the "Hayes-hypothetical shape mistakable for EMS authority" risk
T-22-64 exists for.

`CAPABILITY_CONTROL_GATES` binds `RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND` to
`test_an_unrecognised_not_applicable_authority_refuses`, which never compares that constant.
T-22-59's Mitigation Plan cell names the same test. Under CLAUDE.md § Threat models, this is a
named gate that does not enforce what is claimed for it. The code at HEAD is correct, so this is a
Warning rather than a Blocker, but nothing stops a regression.

**Scope:** The deciding rule is whether a mutation's first behavioural difference needs a
two-key mapping to observe it. Affected: the `kind == RECOGNISED_NOT_APPLICABLE_AUTHORITY_KIND`
clause, the `_is_printable_token(authority_ref)` clause, and the `set(authority) == _RECOGNISED_AUTHORITY_KEYS`
clause, when the other two still hold. Unaffected: the `isinstance(authority, dict)` clause, which
the scalar values kill.

**Fix:** Add mapping-shaped values to `_NON_NULL_AUTHORITY_VALUES`:
- `{"authority_kind": "EMS_AUTHORITY_V1", "authority_ref": "x"}`
- `{"authority_kind": r.RECOGNISED_NOT_APPLICABLE_RULE_KIND, "authority_ref": "x"}`
- `{"authority_kind": K, "authority_ref": ""}`
- `{"authority_kind": K, "authority_ref": " x"}`
- `{"authority_kind": K, "authority_ref": 7}`
- `{"authority_kind": K}`
- `{"authority_kind": K, "authority_ref": "x", "scope": "all"}`

Then give each clause its own `_load_bearing_pair` leg, replacing the function with a copy that
omits exactly that clause. Re-point `CAPABILITY_CONTROL_GATES` and T-22-59 at the kind-clause leg.

### GC-WR-02: `uncited_resolutions` raises `TypeError` on a record whose `code` is unhashable, although its contract says an undeclared code "fails closed" and is reported

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:1034`

**Issue:** `record.get("code") in SOURCE_UNREAD_CODES` tests membership in a `frozenset`. Reproduced:
records with `code` equal to `[]`, `{}` or `["EMS_SOURCE_REFUSED_AS_AUTHORITY"]` each raise
`TypeError: unhashable type`. The docstring at 1007-1011 says that a code this module does not
declare is "treated as read and so fails closed", and that a malformed record is reported. The
gate exists to audit records a consumer holds and does not trust. One corrupt record aborts the
whole audit instead of being reported. A caller that catches broadly and treats "no result" as
"nothing uncited" turns this into a pass.

**Scope:** The deciding rule is whether `record` is a `dict` whose `code` value is unhashable.
Affected: a `list`, `dict` or `set` `code`. Unaffected: non-`dict` records (reported at 1031) and
any hashable `code`.

**Fix:**
```python
code = record.get("code")
if isinstance(code, str) and code in SOURCE_UNREAD_CODES:
    continue
```
Add a leg over `[]`, `{}` and `["EMS_SOURCE_REFUSED_AS_AUTHORITY"]` that asserts each record is reported.

### GC-WR-03: `uncited_resolutions` exempts any record whose `code` says "unread", including one that claims `NOT_APPLICABLE` with zero citations. That contradicts its "strict superset of the shipped schema" claim

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:1034-1035`, docstring 1025-1028; `schemas/demo1a_assessment_package.schema.json:249-259`

**Issue:** The exemption depends on `code` alone. Reproduced: this record returns `()` from
`uncited_resolutions`, and so does the same record with `applicability: "APPLICABLE"`:
```python
{"control_id": "SYN-1", "code": "EMS_SOURCE_REFUSED_AS_AUTHORITY",
 "applicability": "NOT_APPLICABLE", "applicability_rule_citations": []}
```
The docstring says the rule is "a strict superset" of the shipped package rule, under which a
`NOT_APPLICABLE` outcome requires `applicability_rule_citations` `minItems: 1` (D21-02). It is not a
superset: the one record shape that D21-02 exists to catch passes, as long as its `code` is the
unread one. Before the source is admitted this module only ever produces `APPLICABILITY_UNRESOLVED`
(`_source_refused_record`, 1152-1160). A record pairing the unread code with any answered
applicability is internally inconsistent, and it should be reported rather than exempted.

This is not the known "a cited `EMS_SOURCE_REFUSED_AS_AUTHORITY` record is never reported"
observation. That one concerns a record with *extra* citations. This one is a record *missing* a
citation that the shipped schema requires.

**Scope:** The deciding rule is `code in SOURCE_UNREAD_CODES` combined with `applicability` other
than `APPLICABILITY_UNRESOLVED`. Affected: `NOT_APPLICABLE`, `APPLICABLE`, and any other
non-unresolved value, including a missing key. Unaffected: unread-code records whose applicability
is exactly `APPLICABILITY_UNRESOLVED`.

**Fix:**
```python
if (
    isinstance(code, str)
    and code in SOURCE_UNREAD_CODES
    and record.get("applicability") == APPLICABILITY_UNRESOLVED
):
    continue
```
Add a leg asserting that the record above is reported.

### GC-WR-04: A resolved record carries no trace of the Hayes-hypothetical rule or authority that produced it. The docstring says that provenance is "unmistakable in any record that ever carries it", but no record carries it

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:120-134` (the claim), `388-404` and `1242-1298` (the record)

**Issue:** The `HAYES_HYPOTHETICAL_` prefix is described as "load-bearing: it makes the shape's
provenance unmistakable in any record that ever carries it". `_resolution_record` has six keys:
`control_id`, `applicability`, `code`, `applicability_rule_citations`, `ems_unresolved_reason` and
`ems_required_non_repository_authority`. Neither the rule kind nor the authority kind nor the
authority ref is among them.

Reproduced (`gc_attack.py C`): the `RESOLVED_NOT_APPLICABLE` record contains no
`HAYES_HYPOTHETICAL` substring. Its only provenance is a citation naming the EMS commit and
`registry/archive_assessment_applicability_authority.json`. A downstream consumer holding the
record cannot tell a not-applicable answer granted by the Hayes-declared hypothetical shape from
one granted by a real EMS authority. The citation affirmatively points at EMS.

T-22-64 ("a Hayes-declared hypothetical authority or rule kind read as an EMS-published shape") is
mitigated only by checking the constants' own spelling and their absence from the pinned blob.
Nothing checks the output.

**Scope:** Affected: every record whose `code` is `RESOLVED_NOT_APPLICABLE` or `RESOLVED_APPLICABLE`,
in both entry points. The deciding rule is the `code is None` branch at 1270-1298. Unaffected: all
fourteen refusal codes, because no rule was applied.

**Fix:** Carry the applied shapes on every resolving record, for example
`"applied_rule_kind": RECOGNISED_NOT_APPLICABLE_RULE_KIND` and `"applied_authority": dict(authority)`.
The alternative is a `resolution_basis: "HAYES_HYPOTHETICAL_FIXTURE"` field. Assert its presence in
`test_the_phase_closes_with_both_resolving_branches_still_reachable`. Or narrow the docstring
claim so that it describes only the constants.

### GC-WR-05: Under a document-level refusal, the sweep attributes EMS passthrough fields to id-less and duplicate elements, and disagrees with the single-control entry point, contrary to `_UNATTRIBUTABLE_ENTRY_CODES` and to `resolve_every_control`'s docstring

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:1189-1216` and `1254-1258`; docstring 950-959

**Issue:** `_resolve_entry` returns the document-level code before `_entry_refusal` runs. As a result,
`EMS_CONTROL_ENTRY_MALFORMED` and `EMS_CONTROL_ENTRY_AMBIGUOUS` are never assigned, and
`_entry_resolution_record`'s `attributable` test (`code not in _UNATTRIBUTABLE_ENTRY_CODES`) is true
for every `dict` element.

Reproduced (`gc_attack.py D`) with `applicability_vocabulary: ["APPLICABLE"]`:
- Two `SYN-1` entries give two sweep records. Both are `SYN-1`, but they carry different passthrough:
  `FIRST/EMS` and `SECOND/ORGANIZATION`. `resolve_control_applicability("SYN-1")` returns
  `FIRST/EMS`, and `single == sweep[1]` is `False`. That contradicts the docstring's "for a
  well-formed element the record equals the one `resolve_control_applicability` returns".
- An id-less `dict` element gives `control_id: None` with passthrough `IDLESS` / `A-SYN-1`. That is
  a declaration attributed to no identifiable control, which is exactly what plan 22-05's design
  decision 3 (`_UNATTRIBUTABLE_ENTRY_CODES`) says never happens.

A count-by-authority consumer, like the 80-way distribution witness, would count both duplicates'
authorities under one id. IN-03 covers passthrough under a semantics refusal in general. This
finding is the narrower attribution and agreement defect that the new code's own invariants rule out.

**Scope:** The deciding rule is `_document_refusal(document) is not None` together with an element
that is a `dict` and is either not well formed or shares its id. Affected: every such element, for
any of the four document-level codes (`EMS_SOURCE_DOCUMENT_UNREADABLE` cannot co-occur with an
enumerable population, so in practice the three semantics codes). Unaffected: non-`dict` elements,
whose passthrough is `None`, and uniquely identified well-formed elements, where the sweep and the
single call agree.

**Fix:** Compute attributability from the element independently of the code:
```python
attributable = (
    isinstance(entry, dict)
    and _control_entry_well_formed(entry)
    and not _control_id_shared(entry, document)
)
```
The builder needs `document` for this. The alternative is to emit no passthrough under any
document-level code, which also resolves IN-03. Add a sweep leg for duplicates and an id-less
element under a semantics refusal, asserting `None` passthrough and single/sweep equality.

## Info

### GC-IN-01: A registry blob whose bytes are the valid JSON `null` is reported `EMS_SOURCE_DOCUMENT_UNREADABLE`

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:715-719`, `1141-1149`
**Issue:** `_parse_document(b"null")` returns `None`, the same sentinel it uses for a parse failure, so
`_document_readable` reports a document that parsed successfully as unreadable (reproduced). The
result fails closed, but gives the wrong reason. A `{}` or `42` document gives
`EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`, so `null` is the only valid JSON value that is
misreported. **Scope:** the exact JSON value `null` only.
**Fix:** Return a private sentinel object from `_parse_document` on failure, and test for identity
with it.

### GC-IN-02: The citation gate accepts any 40-hex commit and blob, for example all zeros. It proves shape, not provenance

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:1045-1061`
**Issue:** `{"ems_commit": "0"*40, "path": <authority path>, "blob": "0"*40}` is accepted as cited
(reproduced). The gate has no pin context, so this is inherent to a pure function. The docstring's
"names the admitted authority exactly" overstates it. Only
`test_the_citation_blob_is_confirmed_by_an_independent_tree_walk` binds a blob to a commit, and it
does so only for the real sweep.
**Fix:** Either accept an optional `ems_commit`/`blob` expectation in `uncited_resolutions`, or
narrow the docstring to "well-formed".

---

_Reviewed: 2026-09-19_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
