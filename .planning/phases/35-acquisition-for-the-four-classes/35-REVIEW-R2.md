---
phase: 35-acquisition-for-the-four-classes
round: 2
reviewed: 2026-10-05T00:00:00Z
depth: deep
diff_range: 54bcb02414..HEAD
files_reviewed: 14
files_reviewed_list:
  - src/hayes_verify/demo2_supplied_artifact_seam.py
  - src/hayes_verify/demo2_evidence_acquisition.py
  - docs/demo3/ACQUISITION_OUTPUT.schema.json
  - tests/demo2_schema_builder.py
  - tests/demo2_fixture_corpus.py
  - tests/test_demo2_supplied_artifact_seam.py
  - tests/test_demo2_evidence_acquisition.py
  - tests/test_demo2_chain_load_bearing.py
  - tests/test_demo2_seam_contracts.py
  - tests/test_demo2_recorded_fixtures.py
  - tests/test_demo2_fixture_sweep.py
  - tests/test_demo2_acquisition_schema.py
  - tests/test_demo2_acquisition_output.py
  - tests/test_demo2_layer_confinement.py
findings:
  critical: 0
  warning: 4
  info: 4
  total: 8
status: issues_found
---

# Phase 35: Code Review Report, Round 2 (after gap closure 35-06 and 35-07)

**Reviewed:** 2026-10-05
**Depth:** deep
**Files reviewed:** 14: the two demo2 modules, the schema, the schema builder, the fixture corpus, and all nine `tests/test_demo2_*.py` files.
**Status:** issues_found
**Finding prefix:** `CR35R2-`. Round 1's ids `CR35-01..17` are cited only as cross-references.

## Method

- Static review plus pure-function probes. No pytest run and no test module imported. Every probe used `./.venv/Scripts/python.exe` with `src` first on `sys.path`, and printed `module file: C:\temp\standars\hayes-verify\src\...` to confirm it loaded this worktree, not the sibling one (T-1-28). Each probe finished in seconds. Scratch scripts are outside the repo: `probe.py` and `probe_ast.py` in the scratchpad.
- **Exhaustive differential.** For every Unicode code point except surrogates, four strings were built: `c`, `'a'+c+'b'`, `c+'a'` and `'a'+c`. Each was checked by:
  - the orchestrator's `_value_is_structural`
  - the seam's `_value_is_structural`
  - `Draft202012Validator` (jsonschema 4.26.0) on the committed schema's `unreadable_items/items` node (`STRUCTURAL_PATTERN` plus `no_control_characters`).

  There were **0 disagreements** across about 4.4M strings. So in Python, module acceptance equals schema acceptance for every structural field.
- Every other claim below was reproduced by calling `acquire_six_class_evidence` directly, or by exec-ing the test file's own AST-scan functions (extracted from source) on planted modules.

## Round-1 closure verdicts (CR35-01..CR35-12, scope of R35-G1 / R35-G2)

| Id | Verdict | Evidence |
|----|---------|----------|
| CR35-01 | **Closed** | Orchestrator `_slot_is_the_design_slot` (`demo2_evidence_acquisition.py:625-631`, called at `:653`) and seam `_slot_is_bound_to_the_class` (`demo2_supplied_artifact_seam.py:258-265`) both pin the design slot. The autouse repair fixture is gone, and the stub default is the design slot. Negative controls exist for both layers and the schema (`test_the_stub_envelopes_carry_the_design_slot_without_repair`). |
| CR35-02 | **Closed** | The exhaustive differential above shows 0 mismatches, seam and orchestrator alike. |
| CR35-03 | **Closed** | `_disclosure_values_are_in_contract` (`:589-600`) applies the caps 23/12 and the structural check. `_premise_codes_are_codes` (`:603-611`) is at least as strict as the schema (adds a 10 000 cap). The caps are pinned to the schema by `test_the_disclosure_caps_are_the_contract_caps`. |
| CR35-04 | **Closed** for string inputs | `_agreement_matches_the_values` (`:614-622`). See CR35R2-I2 for a non-string residue. |
| CR35-05 | **Closed** | `:661-663`: an empty class needs `None` or sound provenance, otherwise it is `EVIDENCE_SUPPLIED_METADATA_MALFORMED` and `carried=False`. |
| CR35-06 | **Closed** | `_declared_items_well_formed` uses the structural predicate. `_carried_item` (`:339-344`) always yields a structural string, but see CR35R2-W2 (totality). |
| CR35-07 | **Closed** for the four supplied classes | `:655-658` checks the form and the envelope class. `:491-508` checks that `refusal_reasons` is empty when `refused is None`. |
| CR35-08 | **Partially closed** | See CR35R2-W1. A class that drops its records because of its *own* internal duplicate still changes a keeper's status. |
| CR35-09 | **Closed** | All 30 structural and 10 code pattern nodes carry `allOf: [$ref no_control_characters]`. Recounted from the builder: 6×4 provenance/disclosure + 6 unreadable = 30; 4 premise + 6 seam_refusal = 10. The frozen guard is byte-equal to the source def. |
| CR35-10 | **Partially closed** | See CR35R2-W3. All 11 named evasions are caught, but six indirect-access forms pass the new AST scan. |
| CR35-11 | **Partially closed** | See CR35R2-W4. Non-JSON class declarations and JSON-shaped issuer text in non-`.json` files still evade. |
| CR35-12 | **Closed** | `_METADATA_MUTATIONS` (14 cases × 4 classes = 56 acquisitions), run without the repair fixture, asserts that the status is not `ACQUIRED` and that the output validates. Each injection is also proven schema-rejected. |

CR35-13..17 (Info) were left open by R35-G1's scope. They are not re-reported here. CR35-15 is still observable: a real seam with `ems_facts=None` returns `refused=None`, and the orchestrator then reads it as `EVIDENCE_SUPPLIED_METADATA_MALFORMED` (probe 4).

## Summary

No Critical findings.

The central round-1 property is now true in Python for every realistic input: an ACQUIRED supplied class's output validates against the regenerated schema. Every round-1 malformation is refused before it reaches the output.

Four Warnings remain:
- **W1.** The two-pass uniqueness still lets a class that ends up dropping its records (through its own internal duplicate) refuse a keeper. That contradicts the module docstring's "never" and the R35-G2 ruling text.
- **W2.** `acquire_six_class_evidence` can still raise, despite its "never a raise" contract. This is pre-existing, and the CR35-06 fix kept it.
- **W3.** The new D35-05 AST scan, named as the enforcing check, is bypassed by any access to the bytes through the `state` dict or `self.__dict__`.
- **W4.** The CR35-11 sweep still misses EMS-class declarations in non-JSON files, and JSON-shaped `"issuer": "EMS"` text in non-`.json` files.

## Warnings

### CR35R2-W1: Two-pass uniqueness counts a class that later drops its records, so a failing class can still refuse a keeper (CR35-08 partially open)

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:720-771` (`_keeps_records_apart_from_uniqueness` at `:724`; `keeping` at `:751`; `other_ids` at `:754-759`)

**Issue:** Pass A decides `keeping[name]` with uniqueness *excluded*. A class whose only defect is an **internal** duplicate record id therefore counts as a keeper, and its ids are offered to every other class in pass B. Pass B then refuses it `EVIDENCE_RECORD_ID_NOT_UNIQUE`, so it drops its records. Its ids have nonetheless already been counted against the other classes.

Reproduced (probe 1):
- The platform seam returns `EV-0021`, `EV-0021` (internal duplicate) and `EV-0011`.
- Result: `REPOS: EVIDENCE_RECORD_ID_NOT_UNIQUE`, `PLATF: EVIDENCE_RECORD_ID_NOT_UNIQUE`, all others `ACQUIRED`.
- Without the shared `EV-0011` (probe 1b), the repository is `ACQUIRED`.

So the repository's status is changed by a class that keeps no records. That contradicts:
- R35-G2 ("Uniqueness counts only records of classes that keep their records")
- the module docstring at `:41-49` and `:734-737` ("a class that dropped its records can never change another class's status")
- D35-09 and D35-11.

None of the seven `_dropping_cases` (`tests/test_demo2_evidence_acquisition.py:1084`) and none of the `CONDITION_LEGS` drives this branch. Severity is Warning, not Critical, because it fails closed.

**Fix:** Intra-class uniqueness depends only on the class's own records, so evaluate it in pass A:
```python
def _record_ids_are_unique_within(state):   # the first three checks of the current predicate
    ...
# pass A: first_failing considers intra-class uniqueness as position 6
# pass B: only the cross-class part, over other_ids from classes whose pass-A outcome keeps records
```
Equivalently, after pass B, iterate `keeping` to a fixpoint: drop any class whose final status is not record-keeping, and recompute pass B until stable. Add a `_dropping_cases` entry `internal-duplicate` that expects the repository to be `ACQUIRED`. Add a matching `CONDITION_LEGS` leg as well.

### CR35R2-W2: `acquire_six_class_evidence` raises on a declared item whose `repr` raises or recurses, breaking its "never a raise" contract

**Files:**
- `src/hayes_verify/demo2_evidence_acquisition.py:339-344` (`_carried_item`)
- `:848` (`_class_entry` calls `_declared_items_of` on every path, including `SOURCE_UNAVAILABLE`)

**Issue:** `_carried_item` calls `repr(item)` on any non-structural member of `unreadable_items` or `missing_paths`. A seam that answers with an item whose `__repr__` raises, or a deeply nested list, makes the entry point raise. Probe 2 showed `RuntimeError` from a raising `__repr__`, and probe 2b showed `RecursionError` from a 100 000-deep nested list.

The module's own contract (`:870-871`, "never a raise") and `_call_seam`'s guard (`:281`, "a seam exception must never propagate") say this must not happen. The `repr` call predates the gap closure (`54bcb02414:270-281`), and the CR35-06 rewrite kept it and added a second `repr` layer. No test drives a hostile item.

**Fix:** Make `_carried_item` total:
```python
def _carried_item(item: object) -> str:
    if isinstance(item, str) and _value_is_structural(item):
        return item
    try:
        shown = repr(item) if isinstance(item, str) else "<" + type(item).__name__ + ">"
    except Exception:  # noqa: BLE001
        shown = "<unrepresentable>"
    return shown if _value_is_structural(shown) else repr(shown)
```
Only `str` items need `repr`, which is total for `str`. For anything else, carry the type name. Add a test that passes an object with a raising `__repr__` in `unreadable_items` and asserts `SOURCE_UNAVAILABLE` with no raise.

### CR35R2-W3: The D35-05 artifact-byte AST scan is bypassed by indirect access through `state` or `self.__dict__` (CR35-10 partially open)

**File:** `tests/test_demo2_supplied_artifact_seam.py:240-376` (`_is_direct_carrier`, `_tainted_names` at `:267`, `_scan_artifact_bytes` at `:337`)

**Issue:** The scan treats a value as tainted only when it is reached:
- by the literal key `"artifact_bytes"` (subscript or `.get`)
- by the attribute `_artifact_bytes`
- by a single-target `Name` alias of those.

But the seam hands the bytes inside `state`, a dict passed to **every** chain predicate (`demo2_supplied_artifact_seam.py:361-374`). So any predicate can reach the bytes without naming them. Each of these was planted as a new function into the real module source and run through the test's own scan functions, exec'd from the test file. **All six returned `[]` (not detected):**

| Planted body | Result |
|---|---|
| `for v in state.values(): if type(v) is bytes: return v[:4] == b'%PDF'` | not detected |
| `return vars(self)['_artifact' + '_bytes'].decode()` | not detected |
| `d = self.__dict__; return [x for x in d.values() if type(x) is bytes][0].hex()` | not detected |
| `k = 'artifact_' + 'bytes'; return state[k].decode('latin-1')` | not detected |
| ``return state.get(f"artifact_{'bytes'}").split(b',')`` | not detected |
| `return 'PDF' in str(state)` | not detected |

The module docstring (`:17-19`) names this test as the enforcing check for D35-05. Under CLAUDE.md's threat-model rule, it is still weaker than the mitigation it is cited as. The 35-07 SUMMARY claim that the scans "fire on every evasion the review names" is literally true but does not establish the invariant.

**Fix:** Close the data-flow at its source, not by pattern:
- Taint `state` itself in every function that receives it.
- Forbid `state.values()`, `state.items()`, iteration over `state`, `str(state)`, `repr(state)`, and any non-constant subscript or `.get` key on `state`.
- Forbid `vars(...)`, `__dict__` and `getattr(self, <non-constant>)` anywhere in the module.

Alternatively (structural): stop putting the bytes in the shared `state` dict. Pass a `_digest` and an `_is_bytes` flag computed in `__call__`, so no predicate ever receives the bytes. Add one planted control per form above.

### CR35R2-W4: The fixture sweep still misses EMS-class declarations and JSON-shaped issuers outside `.json` files (CR35-11 partially open)

**File:** `tests/test_demo2_fixture_sweep.py:50-52, 104-129`

**Issue:**
1. **EMS class declared in a non-JSON file.** `_is_ems_class_fixture` gets `document=None` for every non-`.json` file. So a `other/x.yaml` with `evidence_source_class: EMS_EMS_EVIDENCE` and no marker is not recognised as an EMS-class fixture, and its missing marker goes unreported. Only the `demo2/ems` directory rule catches non-JSON files.
2. **The issuer regex is defeated by a closing quote.** `_ISSUER_TEXT` is `issuer\s*[:=]\s*["']?EMS`, case-insensitive. Verified false against `{"issuer": "EMS"}` and `"issuer" : "ems"`. Those strings are the content of a `.jsonl`, `.ndjson`, `.json5`, `.JSON` (uppercase suffix, so routed to the text branch) or `.txt` copy of a sidecar. The regex is also false for YAML block forms (`issuer: >-\n  EMS`, `issuer:\n  - EMS`).
3. **Record-like keys are not checked in non-JSON files at all.** For example, `findings:` in a `.yaml` passes.

**Fix:**
- Allow an optional closing quote after the key: `r"issuer[\"']?\s*[:=]\s*(?:>-?\s*|-\s*)?[\"']?EMS\b"`.
- Treat the suffix case-insensitively (`path.suffix.lower() == ".json"`).
- Apply a text form of the class declaration (`evidence_source_class[\"']?\s*[:=]\s*[\"']?EMS_EMS_EVIDENCE`) and of the normalised record-like keys to non-JSON text.
- Plant one control per form.

## Info

### CR35R2-I1: The "keeper never changed" docstring hides a status inversion in the other direction

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:46-48`

**Issue:** Probe 7 gave the organizational class a wrong slot and a record id that collides with the service class. Its status reads `EVIDENCE_RECORD_ID_NOT_UNIQUE`, so its real defect (`EVIDENCE_SUPPLIED_METADATA_MALFORMED`) is demoted to a secondary reason by another class's records. The docstring documents this, so it is not a decision violation. Still, the primary reason of a non-keeper is set by a different class.

**Fix:** Either note this in D35-09's record, or move cross-class uniqueness after position 7, so that only a class that would otherwise keep its records can read `NOT_UNIQUE`.

### CR35R2-I2: Equality-only checks accept non-string metadata values

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:577, 622, 637, 642`

**Issue:** Four checks use `==` or `in` with no `isinstance(str)` guard:
- `evidence_authority_agreement`
- `acquisition_form`
- the envelope `evidence_source_class`

An object whose `__eq__` always returns `True` passes all four. Probes 3 and 3b returned `ACQUIRED`, and the agreement object is then carried into the output, where it is neither schema-valid nor JSON-serialisable. Only a hostile injected seam can do this, so it is Info.

**Fix:** Prefix each comparison with `isinstance(value, str) and`.

### CR35R2-I3: `test_every_condition_helper_is_legged_and_called_by_its_position` is satisfiable by a docstring

**File:** `tests/test_demo2_chain_load_bearing.py:694-705`

**Issue:** The test asserts `f"{helper_name}(" in inspect.getsource(caller)`. That substring is satisfied by a docstring or comment that mentions the call. If someone deleted the real call from `_provenance_is_sound` or `_declared_items_well_formed` and left a docstring mention, this test would still pass. Those two callers are covered behaviourally only through the shared `_value_is_structural` legs.

**Fix:** Walk `ast.parse(source)` for `ast.Call` nodes whose `func` is `Name(id=helper_name)`.

### CR35R2-I4: The contract's `\S` differs between Python and ECMA-262 regex dialects

**File:** `docs/demo3/ACQUISITION_OUTPUT.schema.json` (`STRUCTURAL_PATTERN` nodes)

**Issue:** The frozen guard's own description insists on ECMA portability. But ECMA `\s` includes U+FEFF and excludes U+0085, while Python's `\s` and `str.isspace` do the opposite. A provenance value `"\ufeffx"` is ACQUIRED (Python-valid), and an ECMA-based validator rejects it. `"\u0085x"` is refused by the modules, yet an ECMA validator accepts it.

**Fix:** Either state that the contract is evaluated under Python `re`, or replace `\S` with an explicit class, and add U+FEFF/U+0085 to `_value_is_structural`'s edge set.

---

_Reviewed: 2026-10-05_
_Reviewer: Claude (gsd-code-reviewer), round 2_
_Depth: deep_
