---
phase: 35-acquisition-for-the-four-classes
reviewed: 2026-10-05T00:00:00Z
depth: deep
diff_range: 095a4a3518..HEAD
files_reviewed: 26
files_reviewed_list:
  - src/hayes_verify/demo2_supplied_artifact_seam.py
  - src/hayes_verify/demo2_evidence_acquisition.py
  - docs/demo3/ACQUISITION_OUTPUT.schema.json
  - tests/demo2_fixture_corpus.py
  - tests/demo2_schema_builder.py
  - tests/fixtures/demo2/service/artifact.txt
  - tests/fixtures/demo2/service/supplied.json
  - tests/fixtures/demo2/organizational/artifact.txt
  - tests/fixtures/demo2/organizational/supplied.json
  - tests/fixtures/demo2/application/artifact.txt
  - tests/fixtures/demo2/application/supplied.json
  - tests/fixtures/demo2/ems/artifact.txt
  - tests/fixtures/demo2/ems/supplied.json
  - tests/test_demo2_supplied_artifact_seam.py
  - tests/test_demo2_evidence_acquisition.py
  - tests/test_demo2_chain_load_bearing.py
  - tests/test_demo2_seam_contracts.py
  - tests/test_demo2_recorded_fixtures.py
  - tests/test_demo2_fixture_sweep.py
  - tests/test_demo2_acquisition_schema.py
  - tests/test_demo2_acquisition_output.py
  - tests/test_demo2_layer_confinement.py
  - tests/test_demo1a_profile_boundaries.py
  - tests/suite_shards.json
findings:
  critical: 2
  warning: 10
  info: 5
  total: 17
status: issues_found
---

# Phase 35: Code Review Report

**Reviewed:** 2026-10-05
**Depth:** deep, meaning the review traced calls across modules: seam to orchestrator to schema to tests
**Files Reviewed:** 26. That is 24 list entries, with the eight fixture files counted one by one. `test_demo1a_profile_boundaries.py` and `suite_shards.json` were reviewed only as their diff against 095a4a3518.
**Status:** issues_found

How the review was done:
- Static only. No test was run. The only Python executed was `re.search` on the schema's own pattern strings, to confirm how Python's `$` anchor behaves.
- Fixture digests were recomputed with `sha256sum`, and all four match their sidecars.
- The diffs for `suite_shards.json` (nine rows added) and `test_demo1a_profile_boundaries.py` (count 45→47, two modules added to both sets) are internally consistent. No finding.

## Summary

The main defect is a class of inputs the orchestrator **ACQUIRES** while the closed output schema (D35-14, the contract Phase 36 consumes) **rejects** them. The orchestrator's metadata check (`_supplied_metadata_is_well_formed`) is looser than the schema in five places:

1. `slot_id`. The schema pins a const per class. The orchestrator accepts any `A-Z0-9_` string.
2. Provenance strings. The schema requires no edge whitespace and no CR, LF or TAB. The orchestrator only rejects values that are entirely blank.
3. Disclosure values and `premise_codes`. The schema applies caps, a pattern and a code pattern. The orchestrator accepts any string.
4. The provenance of an empty-records class. The orchestrator never checks it, yet still carries it into the output.
5. `unreadable_items` members.

Items 3 and 5 are partly disclosed in 35-04-SUMMARY. Items 1, 2 and 4 are not.

The 35-04 autouse fixture covers up item 1:
- Every stub envelope in `test_demo2_evidence_acquisition.py` carries `slot_id: "S_SYNTHETIC_SLOT"`, and the orchestrator returns **ACQUIRED** for all of them.
- The output tests pass only because the fixture rewrites that slot to the design slot before the orchestrator sees it.
- No test anywhere asserts that a wrong (but well-formed) slot id is refused or rejected.

Smaller issues:
- The cross-class uniqueness check lets an unavailable or wrong-class class change another class's status. This contradicts D35-09 and D35-11.
- The EMS acquisition form (DESIGN-03) is neither checked by the orchestrator nor carried in its output.
- The disclosure's `AGREE`/`DISAGREE` value is trusted, not recomputed.
- Several scanners can be satisfied trivially: the never-parses AST scan, the fixture-sweep issuer/key match, and `git diff --quiet` with no commit argument.

## Critical Issues

### CR35-01: The orchestrator ACQUIRES any well-formed `slot_id`, and the 35-04 autouse fixture hides it

**Files:**
- `src/hayes_verify/demo2_evidence_acquisition.py:506-508`
- `src/hayes_verify/demo2_supplied_artifact_seam.py:228`
- `tests/test_demo2_acquisition_output.py:62-74`
- `tests/test_demo2_evidence_acquisition.py:54`

**Issue:** For a supplied class, position 7 only checks that `slot_id` matches `_shaped(…, _CODE_ALPHABET, 1, 10_000)`. The seam's own check (`_all_in(slot_id, _SLOT_ALPHABET)`) is just as loose. The schema, by contrast, pins `slot_id` to `const` equal to the class's design-record slot. For example, `S030_DR_TEST_RECORD` for the service class is at `ACQUISITION_OUTPUT.schema.json` `/properties/classes/properties/EMS_SERVICE_EVIDENCE/properties/slot_id/anyOf/1/const`.

Concrete failures:
- `_supplied_envelope(cls, held)` in `test_demo2_evidence_acquisition.py` defaults `slot_id` to `"S_SYNTHETIC_SLOT"`. `BASELINE` (line 159) asserts every class is `ACQUIRED` with that slot id. Each of those results fails schema validation on `slot_id`.
- A service seam built with `slot_id="S075_EMS_SCAN_RECORD"` (the EMS slot) or any other well-formed slot is returned `ACQUIRED` by both `SuppliedArtifactSeam` and the orchestrator. The artifact is then bound to the wrong evidence slot, and only an out-of-band schema validation would catch it.

The fixture `_design_slot_for_stub_envelopes` calls `overrides.setdefault("slot_id", _slot_of(cls))` on both `stubs._supplied_envelope` and `chain_tests._supplied_envelope`. That rewrites the input so `test_every_reachable_status_output_validates` and `test_orchestrator_acceptance_implies_schema_acceptance` pass. Without the fixture, the first test fails on every `ACQUIRED` supplied class.

So the fixture does mask a real slot-id mismatch: the orchestrator-accepts-only-what-the-schema-accepts property is false for `slot_id`, and the fixture exists because it is false. A grep of `slot_id` across all `*demo2*` tests finds no negative control for a wrong-but-well-formed slot id, neither against the orchestrator nor against the schema.

**Fix:**
1. Give the orchestrator the per-class slot binding as data. It cannot import the design record, so take a `slot_ids: Mapping[str, str]` keyword, or a restated constant pinned by a test against `PER_CONTROL_DESIGN_RECORD.json`, as is done for `SUPPLIED_ISSUERS`. Then refuse a mismatch:
   ```python
   expected = state.get("expected_slot_id")
   if envelope.get("slot_id") != expected:
       return False
   ```
2. Remove the autouse fixture and change the stub default to the design slot. If the helper file must stay unedited, rename the fixture to say it repairs the input, and add a negative control: a stub with `slot_id="S_SYNTHETIC_SLOT"` must not be `ACQUIRED`, and its output must fail `_errors(...)`.

### CR35-02: Provenance values with edge whitespace or an embedded CR, LF or TAB are ACQUIRED through the real seam, but the schema rejects them

**Files:**
- `src/hayes_verify/demo2_supplied_artifact_seam.py:173-178`
- `src/hayes_verify/demo2_evidence_acquisition.py:253-257, 481`
- `docs/demo3/ACQUISITION_OUTPUT.schema.json` (`provenance/anyOf/1/properties/{supplied_by,original_locator}`, pattern `^\S(?:[^\r\n\t]*\S)?$`)

**Issue:** Both `_provenance_is_complete` (seam) and `_provenance_is_sound` / `_is_blank` (orchestrator) reject only values made entirely of whitespace. These values reach `ACQUIRED` with the provenance carried into the output, and the schema rejects them (confirmed with `re.search` on the schema's own pattern: `' a'` → no match, `'a\nb'` → no match):
- `supplied_by=" Jane Doe"`
- `original_locator="docs/a\tb.pdf"`
- `supplied_by="line1\nline2"`

Provenance is the field the supplier actually controls. Unlike the disclosure values, it does not come from the design record. So this is reachable from the real `SuppliedArtifactSeam`, not only from stubs. 35-04-SUMMARY's "Known limitation" names only disclosure values and `unreadable_items`; provenance is not disclosed. No test drives an edge-whitespace or embedded-newline provenance value through the orchestrator. `test_supplied_metadata_must_be_well_formed` covers only `" "`.

**Fix:** Make the seam and orchestrator predicates equal the schema's structural pattern, with character loops (no `re`, so the import closures are unchanged):
```python
def _is_structural(value: object) -> bool:
    if not isinstance(value, str) or not value:
        return False
    if value[0].isspace() or value[-1].isspace():
        return False
    return not any(ch in "\r\n\t" or ord(ch) < 32 or ord(ch) == 127 for ch in value)
```
Use it in `_provenance_is_complete` and `_provenance_is_sound`. Add parametrised cases (`" x"`, `"x "`, `"a\nb"`, `"a\tb"`) to both the seam tests and the orchestrator tests, each asserting refusal.

## Warnings

### CR35-03: Disclosure values and `premise_codes` that the schema rejects are ACQUIRED, and the "not reachable" disclosure is wrong for the real seam

**Files:**
- `src/hayes_verify/demo2_evidence_acquisition.py:486-497`
- `src/hayes_verify/demo2_supplied_artifact_seam.py:263-273, 315-321`

**Issue:** `_disclosure_is_sound` only requires each of the four value fields to be a `str`, and each `premise_codes` member to be a `str`. The schema adds:
- `minLength 1`
- `maxLength` 23 for the authority fields and 12 for the scope fields
- `STRUCTURAL_PATTERN`
- `^[A-Z][A-Z0-9_]*$` for each premise code

`SuppliedArtifactSeam` passes `ems_facts` values and `premise_codes` straight through. So `SuppliedArtifactSeam(..., ems_facts={"catalog_scope": "ORGANIZATIONAL_UNIT", ...})` (19 characters, over 12) or `premise_codes=("lower",)` yields an `ACQUIRED` class whose output fails the schema.

35-04-SUMMARY:92-95 says this is "not reachable from ... the real providers". The real seam is the provider, and nothing in the seam bounds these values; only the current design-record contents happen to fit. `premise_codes` is not mentioned in the disclosure at all.

**Fix:** In `_disclosure_is_sound`, enforce the same caps, the structural shape (see CR35-02) and the code shape (`_shaped(code, _CODE_ALPHABET, 1, 10_000) and code[0] in _UPPER`). Pin the caps against the builder's values with a test, so the orchestrator and the schema cannot drift apart.

### CR35-04: A disclosure whose AGREE/DISAGREE contradicts its own four values is accepted

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:494-495`

**Issue:** The orchestrator checks only that `evidence_authority_agreement` is in `(AGREE, DISAGREE)`. Example: an envelope with `catalog_evidence_authority="Organizational evidence"`, `scope_registry_evidence_authority="Service evidence"` and `evidence_authority_agreement="AGREE"`. That is a false agreement on exactly the CTRL-052 question D35-01 exists to disclose truthfully, and it is `ACQUIRED` and carried into the output. The schema cannot express the cross-field rule, so the orchestrator is the only possible gate.

**Fix:**
```python
agree = (disclosure["catalog_evidence_authority"] == disclosure["scope_registry_evidence_authority"]
         and disclosure["catalog_scope"] == disclosure["scope_registry_scope"])
if disclosure["evidence_authority_agreement"] != (AGREE if agree else DISAGREE):
    return False
```
Add a test with a mismatched agreement value.

### CR35-05: A supplied class with no records carries unchecked provenance into the output

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:511, 631-646`

**Issue:** `return not _records_of(envelope) or _provenance_is_sound(...)` skips the provenance check when `records` is empty. Position 7 still answers `True`, so `carried` is `True` and `envelope["provenance"]` is copied out as-is.

Example: `_supplied_envelope(SERVICE, (), provenance={"issuer": "VENDOR", "x": 1})`. The class becomes `EVIDENCE_MISSING`, and its output entry contains `{"issuer": "VENDOR", "x": 1}`. The schema rejects that on both the issuer enum and `additionalProperties`. The same happens on `SOURCE_UNAVAILABLE` and `ACQUISITION_INCOMPLETE` paths with empty records. This makes "every reachable output validates" false.

**Fix:** When there are no records, require `provenance is None or _provenance_is_sound(provenance)`. Alternatively, carry provenance only when it is sound:
```python
"provenance": dict(p) if _provenance_is_sound(p) else None
```

### CR35-06: `unreadable_items` members that are empty or have edge whitespace reach the output

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:270-294, 642`

**Issue:** This is disclosed in 35-04 but not fixed, and the paths are broader than the disclosure says:
- `_declared_items_well_formed` accepts `(" x",)` and `("x\n",)`, so the class is `ACQUISITION_INCOMPLETE` and the output carries values the schema's `STRUCTURAL_PATTERN` rejects (or, for `"x\n"`, accepts only because of the `$` quirk in CR35-09).
- On the `SOURCE_UNAVAILABLE` path, `_declared_items_of` carries `""` verbatim, and that is schema-invalid.

The 35-04 disclosure says these values are "not asserted either way". So the closed-contract claim has a known, untested hole.

**Fix:**
- Apply the CR35-02 `_is_structural` predicate in `_declared_items_well_formed`.
- In `_declared_items_of`, map a non-structural member to `repr(item)`, which always matches the pattern. That keeps the disclosure without breaking the contract.

### CR35-07: The supplied-envelope contract is not checked (`acquisition_form`, envelope class, `refusal_reasons`), so the EMS class can be ACQUIRED under any form

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:428-431, 500-512`

**Issue:** DESIGN-03 rules that the EMS class takes `SUPPLIED_DIGEST_BOUND_ARTIFACT` "and no other". The orchestrator never reads `envelope["acquisition_form"]`, the envelope-level `evidence_source_class`, or `refusal_reasons`. None of them appears in the output entry either, which has 14 keys and no form.

Examples:
- `_supplied_envelope(EMS, (record,), acquisition_form="LIVE_API_PULL")` → `ACQUIRED`.
- An envelope with `refused=None` but `refusal_reasons=("SUPPLIED_ARTIFACT_DIGEST_MISMATCH",)`, which is internally inconsistent → `ACQUIRED`. With empty records it becomes `EVIDENCE_MISSING`, so a seam refusal reads as missing, which the module docstring says must never happen.

The ruled form is enforced only by which callable the tests choose to inject.

**Fix:** For supplied classes, require all of:
- `envelope.get("acquisition_form") == "SUPPLIED_DIGEST_BOUND_ARTIFACT"` (a restated constant, pinned by test to `seam.SUPPLIED_ARTIFACT_FORM`)
- `envelope.get("evidence_source_class") == state["evidence_source_class"]`
- `refusal_reasons` empty whenever `refused is None`

Add a leg for each.

### CR35-08: Cross-class uniqueness lets an unavailable or wrong-class class change another class's status, against D35-09 and D35-11

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:461-473, 708-713`

**Issue:** `other_record_ids` collects ids from every other envelope, including envelopes whose own class is `SOURCE_UNAVAILABLE` (a `read_error` alongside records), `EVIDENCE_WRONG_CLASS` or `EVIDENCE_RECORD_MALFORMED`.

Concrete case:
- The platform seam returns `{"records": (_record(PLATFORM, 11),), "read_error": "X"}`.
- Platform becomes `SOURCE_UNAVAILABLE`.
- The repository's default record `EV-0011` now collides, so repository becomes `EVIDENCE_RECORD_ID_NOT_UNIQUE` and loses its records.

D35-09 says "One unavailable class never hides another class's result". D35-11 says a wrong-class refusal leaves "Other classes ... unaffected". The 35-01 plan text ("against every record id any other class's seam returned") conflicts with both decisions, and the code follows the plan. This fails closed rather than open, but it is still a decision violation.

**Fix:** Compute `other_ids` only from envelopes whose class would keep records. That needs two passes: positions 1-5 first, then uniqueness. Alternatively, take this conflict to the developer to decide. Add a test where an unavailable class's records collide with an `ACQUIRED` class.

### CR35-09: `STRUCTURAL_PATTERN` fields lack the `no_control_characters` guard and accept a trailing newline and C0 characters

**Files:**
- `tests/demo2_schema_builder.py:187-188, 198-226, 266-271`
- `tests/demo3_schema_checks.py:21`

**Issue:** jsonschema evaluates `pattern` with Python `re.search`, where `$` matches just before a trailing `\n`. Verified:
- `'abc\n'`, `'a\x00b'`, `'a\x01b'` and `'x\x7f'` all match `^\S(?:[^\r\n\t]*\S)?$`.
- `'ABC\n'` matches `^[A-Z][A-Z0-9_]*$`.

The fields affected are provenance `supplied_by`/`original_locator`, the four disclosure values, `unreadable_items/items`, `premise_codes/items` and `seam_refusal`. All of them accept these values.

The schema's own frozen `$defs/no_control_characters` documents exactly this defect (CR-01, 21-10) and guards every frozen variable-length field. The 35-04 additions do not reuse it. So the closed contract admits NUL bytes and trailing newlines in supplier-controlled provenance.

**Fix:** Add `"allOf": [{"$ref": "#/$defs/no_control_characters"}]` to every `STRUCTURAL_PATTERN` and `_CODE_PATTERN` node in the builder, regenerate the schema, and add negative controls for `"x\n"` and `"a\x00b"`.

### CR35-10: The "never parses artifact content" scan is easy to satisfy trivially

**File:** `tests/test_demo2_supplied_artifact_seam.py:211-234`

**Issue:** The scan forbids only six attribute names (`decode`, `loads`, `load`, `split`, `splitlines`, `read`). All of these would pass it:
- `str(artifact, "utf-8", "ignore")`
- `artifact[:4] == b"%PDF"`
- `b"EMS" in artifact`
- `artifact.find(...)`, `artifact.startswith(...)`, `artifact.hex()`
- `int.from_bytes(artifact[:2], "big")`

The undecodable-bytes proof does not help either: `errors="ignore"` decoding succeeds on `b"\xff\xfe..."`.

The module docstring names this test as the enforcing check for D35-05, so under the CLAUDE.md threat-model rule it is the mitigation, and right now it is too weak to count as one.

**Fix:** Use an AST check that `artifact_bytes`/`self._artifact_bytes` appears only as:
- the argument of `hashlib.sha256(...)`
- the operand of `type(...) is bytes`
- an assignment target or source in `__init__` and `__call__`'s `state` dict

Fail on any `Subscript`, `Compare` with `In`, `Call` other than `hashlib.sha256`/`type`, or `Attribute` access on it. Plant a negative control for each form.

### CR35-11: The fixture sweep is case-sensitive and exact-match, and scans keys only in JSON

**File:** `tests/test_demo2_fixture_sweep.py:45-55, 83-94`

**Issue:**
- `value == EMS_ISSUER` misses `"ems"`, `"Ems"` and `"EMS "`.
- `key in EMS_RECORD_LIKE_KEYS` misses `"Findings"`, `"scanResults"` and `"ScanRun"`.
- Key and issuer checks run only on `.json` files, so a `.yaml` or `.txt` fixture with `issuer: EMS` is never scanned.
- The marker check (`marker not in path.read_bytes()`) accepts the marker anywhere in the file. The recorded-fixture test requires it as a prefix.
- An EMS-class fixture is recognised only by the `demo2/ems` directory or a top-level `evidence_source_class`. A nested declaration, such as `records[0].evidence_source_class`, is not recognised.

D35-08's SC2 sweep can therefore be passed by a fabricated EMS record that differs only in case or file extension.

**Fix:**
- Normalise before comparing: `str(value).strip().upper() == "EMS"`, and compare keys case-insensitively after removing `_`.
- Scan the text of non-JSON files for `issuer\s*[:=]\s*["']?ems` (case-insensitive).
- Recognise nested `evidence_source_class` declarations.
- Add a planted control for each evasion.

### CR35-12: `test_orchestrator_acceptance_implies_schema_acceptance` covers only platform record fields, so its name claims more than it checks

**File:** `tests/test_demo2_acquisition_output.py:174-204`

**Issue:**
- All 10 mutations are record-field mutations on the platform class.
- None touches supplied metadata (slot id, provenance, disclosure, premise codes) or `unreadable_items`, which is where CR35-01 through CR35-06 sit.
- It asserts only that the mutated status is `!= ACQUIRED`, never that an `ACQUIRED` output validates.

It looks like a general orchestrator-to-schema implication proof, but it says nothing about the supplied classes.

**Fix:** Add the metadata mutations as cases:
- wrong slot
- `" x"` provenance
- an over-cap disclosure value
- a lowercase premise code
- an AGREE/value mismatch
- junk provenance with empty records
- `(" x",)` as `unreadable_items`

Assert, for each, that either the status is not `ACQUIRED` and the output validates, or the output validates. Run it without the CR35-01 fixture.

## Info

### CR35-13: `git diff --quiet -- <paths>` with no commit compares only the working tree with the index

**File:** `tests/test_demo2_layer_confinement.py:151-157`

**Issue:** A committed or staged edit to either orchestrator passes this test. The sha256 pins in `test_the_demo1a_and_demo1b_orchestrators_are_byte_stable` are the real gate, so this test adds almost nothing.

**Fix:** Pass a pinned commit, as `test_demo2_seam_contracts._git_diff_is_quiet` does with `c5d7a56df4`, or drop the test.

### CR35-14: `observation_binding_problems` returns `[]` for `{"classes": {}}` and for a result missing classes

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:734-768`

**Issue:** An empty or truncated class map passes the binding check. It also never checks that observations exist only for record-keeping statuses.

**Fix:** Require `set(result["classes"]) == set(SIX_EVIDENCE_SOURCE_CLASSES)`, and require empty records and observations outside `_RECORD_KEEPING_STATUSES`.

### CR35-15: The seam and the orchestrator handle missing EMS facts differently

**Files:**
- `src/hayes_verify/demo2_supplied_artifact_seam.py:315-321`
- `src/hayes_verify/demo2_evidence_acquisition.py:492`

**Issue:** The seam reports missing or non-string facts as a `DISAGREE` disclosure, and its test treats this as graceful degradation (`test_every_supplied_seam_carries_the_disclosure`). The orchestrator refuses the same envelope as `EVIDENCE_SUPPLIED_METADATA_MALFORMED` and drops a digest-verified artifact. The two layers disagree on whether a missing fact is a disclosure or a defect.

**Fix:** Document the intended semantics in one place. Either have the seam refuse when facts are missing, or have the orchestrator accept null facts with `DISAGREE`.

### CR35-16: The source checks treat whitespace differently

**Files:**
- `src/hayes_verify/demo2_supplied_artifact_seam.py:211-213`
- `src/hayes_verify/demo2_evidence_acquisition.py:345-347`

**Issue:** The seam rejects any `str.isspace()` character, for example U+00A0 and U+0085. The orchestrator, like the schema, rejects only `" \t\r\n"` and C0/DEL. A record with `source="fixture:a b"` is refused by the seam but `ACQUIRED` from any other provider. This is harmless today but is drift between restated rules.

**Fix:** Use one definition, the schema's: `ch in " \t\r\n" or ord(ch) < 32 or ord(ch) == 127`.

### CR35-17: The profile is validated but never used

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:372-391, 652-723`

**Issue:** `_profile_usable` accepts any non-empty class string, such as `"EMS_BOGUS"`, and the profile's classes are never compared with `SIX_EVIDENCE_SOURCE_CLASSES` or used to choose which classes to walk. A profile naming an unknown class gives `RUN_ACCEPTED`. This is inherited from demo1a semantics.

**Fix:** Either refuse `EVIDENCE_PROFILE_UNUSABLE` when a class falls outside the six, or document that the profile is a liveness check only.

---

_Reviewed: 2026-10-05_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
