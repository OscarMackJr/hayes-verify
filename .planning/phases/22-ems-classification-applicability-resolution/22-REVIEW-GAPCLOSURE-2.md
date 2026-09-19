---
phase: 22-ems-classification-applicability-resolution
reviewed: 2026-09-19T08:33:22Z
depth: deep
review_kind: gap-closure confirmation review (round 3)
diff_base: ed95c411aa
supersedes: none (22-REVIEW.md and 22-REVIEW-GAPCLOSURE.md are left intact; their IDs remain citable)
files_reviewed: 2
files_reviewed_list:
  - src/hayes_verify/demo1a_applicability_resolution.py
  - tests/test_demo1a_applicability_resolution.py
findings:
  critical: 0
  warning: 2
  info: 1
  total: 3
status: issues_found
---

# Phase 22: Gap-Closure Code Review Report (round 3, confirmation)

**Reviewed:** 2026-09-19T08:33:22Z
**Depth:** deep
**Diff reviewed:** `ed95c411aa..HEAD`. Plan 22-10 is commits 0940af6538 and 0c3c3c1e6f. Plan 22-11 is fd1c085eec and a2c6771c63. The docs commits carry no source.
**Files Reviewed:** 2
**Status:** issues_found
**ID prefix:** `GC2-`. `GC-` IDs refer to `22-REVIEW-GAPCLOSURE.md`. Bare `CR-`/`WR-`/`IN-` IDs refer to `22-REVIEW.md`.

## Summary

I attacked every round-2 finding again at HEAD, using new inputs. Everything ran through
`./.venv/Scripts/python.exe` against throwaway git repositories under the session scratchpad. The
scripts are `gc2_attack.py` and `gc2_surrogate.py`. The mutant work used `gc2_mutant_plugin.py` and
`gc2_run_mutants.sh`, with the whole test file run once per mutant, one run at a time, and no file
edited.

- **No Critical.** No refused, malformed or unrecognised input was found that ends `RESOLVED_*`
  through a defect in the round-2 diff.
- **`resolution_basis` holds its contract.** It is `None` on every non-resolving record I built:
  source refused, population record, all entry-level refusals, all document-level refusals,
  ambiguous and malformed elements. On a resolving record it names only the two
  `HAYES_HYPOTHETICAL_` kinds and the entry's own ref.
- **The strict parse hook has no bypass.** `_parse_document` is the module's only JSON read. No
  other `src/` module parses this blob.
- **All seven round-2 findings are closed as scoped.** Two residues are reported as new findings:
  - Lone-surrogate string escapes pass the "strict" reader. A consumer that replaces them sees a
    parser differential that reaches the ambiguity check (GC2-WR-01).
  - The `isprintable` conjunct of the authority-ref clause can be deleted with all 292 tests
    green (GC2-WR-02). This is the fourth clause deletion the brief asked for.
- **IN-02's numeric half has a small value-level residue** (GC2-IN-01).

## Round-2 and round-1 closure table

| Finding | Verdict | Fresh inputs at HEAD | Evidence / residue |
|---|---|---|---|
| GC-CR-01 | **CLOSED** | All of these return the `_UNREADABLE_DOCUMENT` sentinel:<br>• `{"a":1,"\u0061":2}` (a key repeated only through an escape)<br>• the same pair inside an object inside an array<br>• a repeat 500 objects deep<br>• an astral character written raw and again as a surrogate-pair escape<br>• an identical duplicate (`"authority_ref":"X","authority_ref":"X"`)<br>End to end, both entry points give `EMS_SOURCE_DOCUMENT_UNREADABLE` with 1 citation for:<br>• `null` authority, then `"not_applicable_\u0061uthority"`<br>• `control_id` `"SYN-1"`, then `"\u0063ontrol_id":"SYN-2"`, requesting `SYN-2`<br>• a `when` field repeated through `"pr\u006fduction"`<br>• a 599-control document with the repeat buried in control 500's nested object | The hook runs on the *decoded* member name, so escapes cannot evade it. The rebinding leg `test_the_repeated_member_refusal_is_load_bearing` fires. A residue of the same parser-differential class, through lone surrogates rather than repeated names: GC2-WR-01. |
| GC-WR-01 | **CLOSED** (for the three enumerated clauses) | I re-ran the reviewer's three mutants and one new one, whole file each (`gc2_mut_*.txt`). Results:<br>• `no_kind_check`: exit 1, 5 failed (`wrong_kind`, `rule_kind_as_authority_kind` and the three clause legs)<br>• `no_ref_check`: exit 1, 6 failed (`empty_ref`, `unstripped_ref`, `integer_ref` and the three clause legs)<br>• `no_keyset_check`: exit 1, 4 failed (`extra_scope_key` and the three clause legs)<br>• new `ref_without_printable`: **exit 0, 292 passed** | The kind, ref and key-set clauses are each killed. `CAPABILITY_CONTROL_GATES` now names `test_the_authority_kind_clause_is_load_bearing`, which reads the constant by attribute (asserted through the AST). Residue: the ref clause's `isprintable` conjunct can be deleted (GC2-WR-02). |
| GC-WR-02 | **CLOSED** | Reported, not raised, for:<br>• an unhashable `applicability`<br>• a `code` of `[]` with a good citation, correctly *not* reported (cited)<br>• a missing `code` with `UNRESOLVED`, reported | `_code_is_source_unread` checks for `str` before membership. The leg observes the `TypeError` coming back when the check is neutralised. |
| GC-WR-03 | **CLOSED** | A `RESOLVED_NOT_APPLICABLE` code with `UNRESOLVED` and 0 citations is reported. An unread code with `UNRESOLVED` and a forged `resolution_basis` is exempt. That is correct for this gate, because it audits citations, not basis. | A `str`-subclass `code` or `applicability` that equals the constant is exempt. It is value-equal, so this is not a defect. |
| GC-WR-04 | **CLOSED** | `resolution_basis` values seen:<br>• resolving record: `{rule_kind: HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1, authority_kind: HAYES_HYPOTHETICAL_NOT_APPLICABLE_AUTHORITY_V1, authority_ref: "X"}`<br>• null rule, unknown target, semantics refusal, absent control, ambiguous pair, malformed sibling: `None` | Both kinds are reachable only after exact-equality recognition, so the basis can never name a non-Hayes kind. `test_every_record_carries_exactly_the_seven_record_keys` pins `None` on 96+ refusal records, the 80 real ones included. A mutant that puts a basis on a refusal therefore fails. Schemas are untouched. |
| GC-WR-05 | **CLOSED** | The document has two `SYN-1` elements (different passthrough), an `""`-id element, and `SYN-3`, under `requires_explicit_controlled_rule: false`. Results:<br>• both `SYN-1` records and the id-less record carry `(None, None)`<br>• the single call equals `sweep[0]` and also `sweep[1]`<br>A new case: a well-formed junk sharer `{"control_id":"SYN-1"}` makes both records `AMBIGUOUS` with no passthrough. | Attributability depends only on the element and the document, and single/sweep agreement holds. `SYN-3` still passes through under the document refusal. That is round-1 IN-03, known open, and no worse. |
| GC-IN-01 | **CLOSED** | `null` returns `None`, which is readable and gives `EMS_APPLICABILITY_VOCABULARY_UNRECOGNISED`. Empty bytes, a BOM, and a 5000-digit integer each return the sentinel, which is `UNREADABLE`. | Identity test against a private `object()`. No residue. |
| CR-02 (round 1) | **CLOSED** | A repeated `when`, `rule_kind` or `when` field, including repeats written through escapes, gives `UNREADABLE`. | None. |
| CR-03 (round 1) | **CLOSED** for repeated names | An escaped repeated `control_id` gives `UNREADABLE`. | A lone-surrogate id pair is a separate differential that reaches the same check: GC2-WR-01. |
| WR-06 (round 1) | **CLOSED** for the named clauses | See GC-WR-01. | GC2-WR-02 is the class recurring one level down. |
| IN-02 (round 1) | **PARTIALLY CLOSED** | `NaN`, `Infinity` and `-Infinity` tokens give `UNREADABLE`. | `1e400` and `-1e400` parse to `±inf` with no refusal (GC2-IN-01). Lone surrogates are accepted (GC2-WR-01). |

**Mutant note.** The 5/6/4 counts match the matrix plan 22-11 recorded. The three clause legs fail under every whole-function mutant, because the replaced conjunction no longer calls the factored predicate they neutralise. The kill that is specific to each clause is its own `_MAPPING_SHAPED_AUTHORITY_VALUES` rows. Exit codes: `scratchpad/gc2_mut_summary.txt`.

The known-open items are no worse than described: GC-IN-02, IN-03, IN-04 to IN-06, and the
cited-unread-record observation. `tests/test_demo1a_phase22_governance.py` has no change in this range.

## Narrative Findings (AI reviewer)

## Warnings

### GC2-WR-01: The "strict" reader accepts lone-surrogate escapes. Two control ids that a replacing reader sees as one both resolve here, which bypasses the ambiguity refusal through a parser differential (the GC-CR-01 class, via string content instead of member names)

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:1245-1265` (`_parse_document`). The claim is at 1251-1254 ("the reader is strict … a strict reader and a lenient one would read different documents"). The effect is at 451-454 (`_is_control_id`) and 463-479 (`_control_id_shared`).

**Issue:** Python's `json` decodes `"\ud800"` (an unpaired surrogate) into a `str` that holds a
surrogate code point. RFC 8259 §8.2 calls such strings' behaviour unpredictable. Strict readers
reject them, and many lenient readers replace them with U+FFFD. `_parse_document` does neither.
`_is_control_id` accepts any non-empty `str`, so two elements can differ only in their lone
surrogate. Reproduced with `scratchpad/gc2_surrogate.py`, using the resolving synthetic control
twice with ids `"SYN-\ud800"` and `"SYN-\udc00"`:

- Single call for `"SYN-\ud800"`: `RESOLVED_NOT_APPLICABLE / NOT_APPLICABLE`, 1 citation.
- Sweep: two `RESOLVED_NOT_APPLICABLE` records.
- The same bytes read by a U+FFFD-replacing reader give ids `['SYN-\ufffd', 'SYN-\ufffd']` (both U+FFFD), and the
  module's own walk over that reading returns `EMS_CONTROL_ENTRY_AMBIGUOUS`.
- `json.dumps(record, ensure_ascii=False).encode("utf-8")` raises `UnicodeEncodeError`. The
  resolved record cannot be serialised as UTF-8 at all.

This is a Warning rather than a Critical, unlike GC-CR-01. Python's reading drops no content: the two
ids really are different code-point sequences. The conflation needs a lossy reader downstream. As
with every round-1 Critical, resolving is reachable only with the `HAYES_HYPOTHETICAL_` strings
present, so today this is synthetic-only. Still, the docstring's strictness claim is false, and this
is exactly the "different documents under different readers" risk that plan 22-10 set out to close.

**Scope.** The deciding rule is whether the blob contains an unpaired `\uD800`–`\uDFFF` escape in any
string that the module interprets:
- **Affected:** `control_id` values. This is the only interpreted string that is not gated by
  `_is_printable_token` or by exact equality with an ASCII constant. `unresolved_reason` and
  `required_non_repository_authority` passthrough values are also affected, but that is output
  corruption only, IN-03's surface.
- **Unaffected:**
  - `when` field names, `classification_vocabulary.fields` and `authority_ref`. Surrogates are
    category Cs, `isprintable()` is `False`, and each of these refuses.
  - `rule_kind`, `authority_kind`, states and vocabularies, which require exact ASCII equality.
  - Member names. An extra surrogate key is refused by the exact key sets, or is an unread element
    member.
  - The real pinned blob, whose 87+ objects parse identically under the test's own strict
    measurement.

**Fix:** Refuse surrogates at parse time, mapping the refusal to `EMS_SOURCE_DOCUMENT_UNREADABLE`
exactly as repeated names are. The object hook cannot see array elements or scalar roots, so walk
the parsed tree once:
```python
def _refuse_lone_surrogates(value: object) -> object:
    stack = [value]
    while stack:
        item = stack.pop()
        if isinstance(item, str):
            try:
                item.encode("utf-8")
            except UnicodeEncodeError as exc:
                raise _NonInteroperableJsonError("lone surrogate in a string") from exc
        elif isinstance(item, dict):
            stack.extend(item.keys()); stack.extend(item.values())
        elif isinstance(item, list):
            stack.extend(item)
    return value

# in _parse_document:
return _refuse_lone_surrogates(json.loads(...))
```
Add a `_REPEATED_MEMBER_CASES`-style leg over the two-id pair above, requiring `UNREADABLE` in both
entry points, and a load-bearing leg that rebinds the walker to the identity function and observes
`RESOLVED_NOT_APPLICABLE`.

### GC2-WR-02: The `isprintable` conjunct of the authority-ref clause can be deleted with all 292 tests green. This is WR-06's class, one level below the three clauses GC-WR-01 closed

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:618-621` (`_authority_ref_recognised`) and 509-516 (`_is_printable_token`). Tests: `tests/test_demo1a_applicability_resolution.py:4545-4556` (`_MAPPING_SHAPED_AUTHORITY_VALUES`) and 4660-4673.

**Issue:** The docstrings at 589-595 and 970-972 promise that the ref is "a non-empty, stripped,
printable string". The seven mapping-shaped values exercise the ref with `""`, `" x"` and `7`.
None of them carries a ref that is non-empty and stripped but not printable. Measured
(`scratchpad/gc2_mutant_plugin.py`, `GC2_MUTANT=ref_without_printable`) with
`_authority_ref_recognised` replaced by the same predicate minus `isprintable()`:
`292 passed in 220.93s`, exit 0 (`gc2_mut_ref_without_printable.txt`). Under that mutant,
`{"authority_kind": K, "authority_ref": "x\ny"}` (or `"x\x00y"`, or `"x\u2028y"`) is recognised.
The entry resolves, and the record's `resolution_basis.authority_ref` carries the control character.
At HEAD all four refs refuse (probed directly).

The other two uses of `_is_printable_token`, rule field names and declared fields, have their own
non-printable tests. So a mutant of the shared predicate dies, but a mutant confined to the ref
clause does not. This is a Warning, not a Blocker, because the code at HEAD is correct and the ref is
not the trust-deciding clause (the kind is). Nothing stops a regression, though, and T-22-100's
Mitigation Plan cell claims these legs enforce the ref clause.

**Scope.** The deciding rule is whether a mutation's first behavioural difference needs a ref that is
a non-empty, stripped `str` containing a non-printable character.
- **Affected:** the `isprintable()` conjunct as reached through `_authority_ref_recognised`.
- **Unaffected:**
  - the `value != ""` conjunct, killed by `empty_ref`
  - the `value == value.strip()` conjunct, killed by `unstripped_ref`
  - the `isinstance(value, str)` conjunct, killed by `integer_ref`
  - the kind and key-set clauses, killed by `no_kind_check` (5 failed) and by the recorded matrix

**Fix:** Add `("non_printable_ref", {"authority_kind": _K, "authority_ref": "x\ny"})` and
`("nul_in_ref", {"authority_kind": _K, "authority_ref": "x\x00y"})` to
`_MAPPING_SHAPED_AUTHORITY_VALUES`. Re-run `ref_without_printable` and observe it killed.

## Info

### GC2-IN-01: IN-02's non-standard-number half is closed only at the token level. `1e400` and `-1e400` parse to `±inf` with no refusal, and `inf` reaches a resolving record's passthrough

**File:** `src/hayes_verify/demo1a_applicability_resolution.py:327-331` (`_refuse_non_standard_constant`) and 1258-1263
**Issue:** `parse_constant` fires only on the literal tokens `NaN`, `Infinity` and `-Infinity`. An
overflowing number, which RFC 8259 permits syntactically but whose range is implementation-defined,
becomes `float('inf')` through `float()`, and `1e-400` silently becomes `0.0`. Reproduced
(`gc2_attack.py D`): `"unresolved_reason": 1e400` on the resolving control gives
`RESOLVED_NOT_APPLICABLE` in both entry points with `ems_unresolved_reason == inf`.
`json.dumps(record)` then emits the non-RFC token `Infinity`, and under `allow_nan=False` it raises.
No interpreted position accepts a number (flags require the boolean `True`, and everything else is a
string or a list of strings), so this cannot change an outcome.
**Scope:** only numeric literals outside the double range, and only in unread or passthrough members.
**Fix:** Either pass `parse_float=_strict_float`, raising `_NonInteroperableJsonError` when
`math.isfinite(float(text))` is false, or narrow the docstrings at 309-312 and 1251-1254 to "the
three non-standard tokens".

---

_Reviewed: 2026-09-19T08:33:22Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
