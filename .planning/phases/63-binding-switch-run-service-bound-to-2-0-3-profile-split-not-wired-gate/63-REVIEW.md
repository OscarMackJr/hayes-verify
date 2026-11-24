---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
reviewed: 2026-11-23T00:00:00Z
depth: standard
diff_base: 1010daedf47c41355ffbf9ae2263b774947093ba
files_reviewed: 8
files_reviewed_list:
  - src/hayes_verify/run_service_entry.py
  - src/hayes_verify/run_service_request.py
  - tests/test_ems_v2_run_records_purity.py
  - tests/test_ems_v2_decision_reader_purity.py
  - tests/test_run_service_applicability_pin.py
  - tests/test_run_service_command.py
  - tests/test_run_service_entry_sources.py
  - tests/test_run_service_request.py
findings:
  critical: 0
  warning: 3
  info: 4
  total: 7
status: issues_found
---

# Phase 63: Code Review Report

**Reviewed:** 2026-11-23
**Depth:** standard (plus cross-file checks where a test claims to guard src behaviour)
**Files Reviewed:** 8 (the Phase 63 diff `1010daedf4..HEAD` of each file only)
**Status:** issues_found

## Summary

The src change is small and correct. `_applicability_bound` and `_pinned_records_bound` now
compare each record's one citation to `request_contract.APPLICABILITY_*`. The manifest's
`ems_authority_pin` is no longer read. The new sha pin compares real values. I measured these:

- installed `PINNED_APPLICABILITY_RECORDS.json` = staged `ems_v2_run_records_2_0_3.json` =
  `f1570977...ccc6`;
- `ems_v2_run_records_v1_negative_control.json` = `149c4187...d61d`, which equals
  `git show 1010daedf4:docs/run_service/PINNED_APPLICABILITY_RECORDS.json`;
- the Phase 23 ruling record = `b8aeaaa9...e140`, the same in the working tree, at HEAD and at the
  ruling commit 3c8e899f0c (autocrlf is false; the file has no CR).

The leg-1 and leg-2 negative controls, the pin-split legs and the not-wired closure leg disarm
through module attributes that are looked up by name at call time (`globals()[name]` in both
`_first_refusal`s; `sys.modules[__name__]._construct_refusal`; `crash._hayes_imports`). Each leg
restores in memory. None of them can pass vacuously: if a patch failed to take effect, the
disarmed assertion would turn red. `ruff check` on the 8 files passes.

The new `_construct_problems` gate does what the round-3 plants test. It does not close the class
it was written for. CR62R3-WR-01/02 were about a writer-only capability escaping `write_staged`
through shared state. The gate refuses the two named routes (attribute store, `global`) and admits
every other route into shared state. I measured four admitted routes and one exemption bypass;
see WR-01 and WR-02. Each planted variant returns `[]` from `_scope_problems`,
`_construct_problems`, `rp.environment_reach`, `builder_hygiene_problems` and every
`rp.sweep_findings` key. The probe ran the test module's own helpers in memory with
`./.venv/Scripts/python.exe`; no pytest was run.

Severity note: the same leak class was graded WARNING in CR62R3 (WR-01..03), so it is graded
WARNING here for consistency. The builder as committed contains none of these constructs. The
defect is that the gate D63-04 cites as the fix for WR-01/02 is incomplete.

## Warnings

### CR63-WR-01: The construct gate admits writer-capability smuggling through shared mutable containers and through call arguments

**File:** `tests/test_ems_v2_run_records_purity.py:539-575` (`_construct_refusal` / `_construct_problems`), with `NODE_TYPES_ALLOWED` at `:494-503`

**Issue:** `smuggle_attr_store` and `smuggle_global` (`:610-623`) model one threat: `write_staged`
parks a writer-only callable where code outside the writer can call it later. The gate refuses
only two carriers: an `Attribute` in Store context and the `Global`/`Nonlocal` node types. Several
other carriers pass every gate. `Subscript`, `Store`, `List`, `Dict` and `Call` are all in
`NODE_TYPES_ALLOWED`, and `append`, `setdefault`, `get`, `found` and `RunRecordsRefusal` are all
in `OUTSIDE_ALLOWED`. Each plant below, applied with `_planted`, gives `[]` from all five gates
named in the Summary:

1. **Module-level list.** Add `found: Final[list[object]] = []` before `STAMP`. In the writer add
   `found.append(tmp.write_bytes)`. In `translate` add `found[0](b'')`.
2. **Module-level dict, subscript store.** In the writer add `found['w'] = load_inputs`. In
   `translate` add `found['w'](Path('.'))`. This is the `load_inputs` escape that
   `alias_load_inputs_in_translate` refuses only when `load_inputs` is named directly.
3. **Module-level dict, `setdefault`.** In the writer add
   `found.setdefault('w', tmp.write_bytes)`. Outside add `found.get('w')(b'')`.
4. **Mutable class-body attribute.** Add `found: list[object] = []` in the
   `RunRecordsRefusal` body. In the writer add `RunRecordsRefusal.found.append(tmp.replace)`. In
   `translate` add `RunRecordsRefusal.found[0](Path('x'))`. The Attribute `found` is in Load
   context, so the attribute-store branch never fires.
5. **Argument passing.** In the writer add `canonical_bytes(tmp.write_bytes)`. `canonical_bytes`
   calls `records(b'')`. The write then runs in a function body outside the writer.

Failure scenario: a later edit adds a cache list, or something like a "pending writes" list, to
the builder. `translate` or `canonical_bytes` then performs filesystem writes or reads inputs
through a writer-only callable. Every purity test stays green. That is the fail-open D63-04 was
meant to close.

**Fix:** Close the class, not the carriers. A writer-only callable must never exist as a value.
Refuse any writer-only callable name that is not the direct `func` of a `Call`, wherever it
appears:

```python
WRITER_CALL_ONLY: Final[frozenset[str]] = frozenset(
    {"write_bytes", "replace", "with_name", "load_inputs", "build_records_bytes"}
)

def _call_func_ids(tree: ast.AST) -> set[int]:
    return {id(node.func) for node in ast.walk(tree) if isinstance(node, ast.Call)}

# in _construct_refusal (pass call_funcs in, as `exempt` is passed):
name = node.attr if isinstance(node, ast.Attribute) else (
    node.id if isinstance(node, ast.Name) else None)
if name in WRITER_CALL_ONLY and isinstance(node.ctx, ast.Load) and id(node) not in call_funcs:
    problems.append(f"scope: capability-value {name} at line {line}")
```

The real builder uses each of these names only as `x.name(...)` or `name(...)`, so it stays
clean. Plants 1-5 are each refused. Then add plants 1-5 to `ROUND3_PLANTS` (or a ROUND4 tuple),
with the expected `capability-value` names and a round-2 miss leg, as `:626-651` does now. As
defence in depth, also refuse a module-level or class-body `Assign`/`AnnAssign` whose value is a
`List`, `Dict` or `ListComp`, so no shared mutable container exists at all. The builder has none
today; its module level holds only `Constant` and `Tuple` values.

### CR63-WR-02: The `self.problems` exemption is keyed on the spelling `self`, so rebinding `self` turns the exempt store into a class-attribute store

**File:** `tests/test_ems_v2_run_records_purity.py:516-536` (`_refusal_exempt_ids`, `_is_exempt_store`)

**Issue:** The exemption requires `node.value.id == "self"`, `attr == "problems"`, and the node
being anywhere inside `RunRecordsRefusal.__init__`. Nothing checks that `self` is still the
instance. Measured plant:

- in `__init__`, after the `super().__init__(...)` line, add `self = RunRecordsRefusal`;
- in the writer, add `RunRecordsRefusal([tmp.write_bytes])`;
- in `translate`, add `RunRecordsRefusal.problems[0](b'')`.

`_scope_problems` and `_construct_problems` both return `[]`. A runtime check of the same shape
shows that `R([print])` leaves `R.problems == (print,)` on the class. So the one exempt
attribute store becomes a class-level carrier for a writer-only capability. This is exactly the
`smuggle_attr_store` threat, routed through the exemption.

**Fix:** In `_construct_refusal`, refuse any `Name` in Store context whose `id` is `self`, and
refuse `self` as a `For` or comprehension target. Also narrow the exemption: `self` must be the
first `arg` of that `__init__`, and the store must be a direct `Assign`/`AnnAssign` statement in
`__init__`'s own body, not in a nested def. Add the rebind plant to the round-3 or round-4 table
with an expected `{"self-rebind"}` (or `attribute-store`). The fix in WR-01 (no capability as a
value) also closes this route.

### CR63-WR-03: The WSPLIT-01 enforcing test claims the profile pin is checked "only" by `_ems_pin_matches`; stage 1 checks it too, and the real request path never reaches the leg

**File:** `tests/test_run_service_entry_sources.py:408-454` (`test_each_pin_is_checked_in_its_own_place`); cross-file `src/hayes_verify/run_service_request.py:184-186`, `:470-481`

**Issue:** The docstring says the request's profile pin is checked "only by `_ems_pin_matches`".
D63-01 requires that "swapping either pin is refused by its own check, and only by that check".
The committed record `docs/ems_v2/ems_v2_pin_split_record.md` names this test as `enforced_by`.
In fact, stage 1 `_ems_authority_path_ok` (`run_service_request.py:184-186`) also refuses any pin
whose `authority_path != AUTHORITY_PATH`. The WR41-01 comment at `:212-213` says so as well.
`evaluate_request` runs stage 1 before stage 2 (`:475-480`). So `request_v2` (the 2.0.3 pin, v2
path) is refused by the real path with `SVC_EMS_AUTHORITY_PATH_INVALID` before
`_ems_pin_matches` is consulted. With `_ems_pin_matches` disarmed, `evaluate_request(request_v2,
...)` still refuses. Leg A shows a flip only because it calls
`check_profile_and_control_set` (stage 2) on its own.

Nothing fails open: the pin is checked twice, so it is stricter. But the record and the named
test assert a single-check property that the system does not have. A later change could remove
the stage-1 path check and the test would not notice. A later change could also make the stage-1
check accept the v2 path, and the "only" claim would still read as proven.

**Fix:** Make the test state what is true and pin it. Assert
`request_contract.check_request(request_v2) == request_contract.SVC_EMS_AUTHORITY_PATH_INVALID`.
Add a leg that disarms `_ems_authority_path_ok` in memory: `check_request` then passes and stage 2
still refuses. Reword the docstring, and if the developer agrees, the record line too, to "the
profile pin is checked by the stage-1 shape check and by `_ems_pin_matches`, never by the
citation checks". A change to the record's ruled wording goes to the developer; it is not an
agent edit.

## Info

### CR63-IN-01: Two "the request's EMS triple" phrases are stale after D63-01

**File:** `src/hayes_verify/run_service_entry.py:26`, `:571`

**Issue:** The module docstring says the records are "bound to the request's EMS triple ...
(D43-04)". The first line of `_applicability_bound`'s docstring says each record carries "exactly
the request's EMS triple". Both now compare to the module constants
`request_contract.APPLICABILITY_*`, which is not the request's pin: the request's pin is the v1
profile pin. 63-04-SUMMARY disclosed both. The file is not in the byte-pin set
(`tests/test_run_service_pins.py` does not name it).

**Fix:** Replace both with "the 2.0.3 applicability triple (D63-01)", wrapped within 100
characters.

### CR63-IN-02: Pin-test names now claim the opposite of what they check

**File:** `tests/test_run_service_applicability_pin.py:95` (`test_the_pinned_records_are_bound_to_the_confirmed_triple`), `:117-123` (`test_the_pinned_records_equal_a_fresh_resolution`)

**Issue:** In `run_service_request`, "confirmed" now names the v1 constants (`CONFIRMED_*`). The
first test asserts the records cite the 2.0.3 triple, which is not the confirmed triple. The
second test no longer resolves anything. It asserts installed == staged and that the staged bytes
are canonical, which `test_the_installed_records_equal_the_staged_records_byte_for_byte`
(`:126-135`) already asserts. The fresh derivation lives in `tests/test_ems_v2_run_records.py:126`.

**Fix:** Rename the tests to `..._bound_to_the_applicability_triple` and
`..._are_canonical_staged_bytes`, or remove the duplicate. Renames that a shard row or the
expected-failure list cites must be applied there too.

### CR63-IN-03: `_citation_source_problems` sees only `request_contract.<NAME>` attribute reads

**File:** `tests/test_run_service_applicability_pin.py:204-226`

**Issue:** The check counts `Attribute(Name("request_contract"), attr)` nodes and the literal
`"ems_authority_pin"`. Three things it does not see:

- `from hayes_verify.run_service_request import CONFIRMED_EMS_COMMIT`;
- `chain.CONFIRMED_...` re-exports;
- a key built as `"ems_" + "authority_pin"`.

The behavioural legs in `test_each_pin_is_checked_in_its_own_place` (`manifest_v2pin`,
`records_v1`) would still catch an actual behaviour change, so this is a weak static supplement,
not a fail-open.

**Fix:** Also flag any `Name` or `alias` that equals a `V1_NAMES` entry, and any `ImportFrom`
from `hayes_verify.run_service_request` in the entry.

### CR63-IN-04: Two branches of `_construct_refusal` are never the only refusal

**File:** `tests/test_ems_v2_run_records_purity.py:553-565`

**Issue:** The `MatchClass.kwd_attrs` branch and the `ast.Del` context branch can only fire
alongside a node-type refusal, because `Match*`, `Delete` and `Del` are not in
`NODE_TYPES_ALLOWED`. They only add names to the expected sets. That is harmless, but it hides
the fact that the node allowlist carries the whole load for those constructs.

**Fix:** Note this in the docstring, or drop the branches and the extra expected names.

---

_Reviewed: 2026-11-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
