---
phase: 63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate
round: 2
scope: gap plan 63-07 (diff 09451d9ee3..bea0f18e08; C63-7a 5e982a83b3, C63-7b bea0f18e08)
reviewed: 2026-11-23T00:00:00Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - tests/test_ems_v2_run_records_purity.py
  - tests/test_run_service_entry_sources.py
  - docs/ems_v2/ems_v2_pin_split_record.md
findings:
  critical: 0
  warning: 2
  info: 3
  total: 5
status: issues_found
---

# Phase 63: Code Review Report, Round 2 (gap plan 63-07)

**Reviewed:** 2026-11-23
**Depth:** standard, plus cross-file reads of `src/hayes_verify/ems_v2_run_records.py` (the text
the gates parse) and `src/hayes_verify/run_service_request.py:184-267`, `:470-485`
**Files Reviewed:** 3, read in full against the diff `09451d9ee3..bea0f18e08`
**Status:** issues_found

## Summary

**RV1 core (CR63-WR-01).** The `value` rule holds. I planted 26 candidate routes into the builder
text in memory, using the test module's own `_planted`. For each one I ran `_scope_problems`,
`_construct_problems`, `_capability_problems`, `rp.environment_reach`, `builder_hygiene_problems`,
every `rp.sweep_findings` key, and `builder_allowlist_problems`. The allowlist check ran over an
in-memory source object: no file was written and no pytest was run. Each run used
`./.venv/Scripts/python.exe`, and the builder loaded from this repository
(`C:\temp\standars\hayes-verify\src\...`). The unplanted builder is `[]` under every gate.

Every route that produces a writer-only callable as a value was refused by at least one gate:
lambda, `getattr` with a string, `functools.partial`, `operator.methodcaller`, a generator
expression, a list comprehension of bound methods, the walrus operator, `nonlocal`, returning the
capability, `yield`, star-args, `**` keyword args, a default argument outside the writer, a
class-body descriptor, an import alias onto an outside name, and an import alias inside the writer.
I found no way to make a writer-only callable into a value.

**RV4.** The nested-def rule closes the closure route. Lambda, generator, `yield` and async defs are
refused by the node allowlist. The exact gate results are in the route table below.

**Residue.** Five plants pass every gate but carry no capability. Each one moves a `Path` object
or plain data out of the writer, or adds a harmless top-level def. Outside code can still reach
nothing on a `Path`: `dir(Path) & OUTSIDE_ALLOWED == {'__init__', 'name'}`. I did not run the
`__init__` re-initialisation of a passed-out `Path`. It does no I/O, and the writer can already
compute any target path with `/`.

**CR63-WR-02 is not fully closed.** The `self-rebind` and `unpinned-store` rules are meant to keep
the single admitted attribute store on the exception instance. The SUMMARY (`63-07-SUMMARY.md:32`)
and threat row T-63-50 (`63-07-PLAN.md:555`) both claim that. Two shapes defeat it, and every gate
returns `[]` for each:

- `import ... as self` inside `__init__` (WR-01);
- a positional-only parameter ahead of `self` (WR-02).

In both, the store lands on an object the code chooses: a class, or a module such as `json`. The
payload is still limited by the `value` rule, so no writer-only callable escapes through it. The
gate's stated invariant is still false, and the builder can still change shared state in other
modules. That is the WR-02 harm class, so both are graded WARNING, the same as round 1.

**RV2.** The fix holds. `test_each_pin_is_checked_in_its_own_place` now asserts:

- `check_request(request_v2) == SVC_EMS_AUTHORITY_PATH_INVALID`;
- leg S1: only stage 1 flips when `_ems_authority_path_ok` is disarmed;
- leg A: stage 2 flips and stage 1 still refuses;
- leg S1+A: both stages accept and the input check still refuses;
- leg B.

Each disarm goes through `globals()[name]` in `_first_refusal` (`run_service_request.py:251-257`),
so it reaches the predicate. Each leg asserts the restore. The docstring's line reference
`run_service_request.py:184-186` is correct.

The record's new `profile_pin_checked_by` line is true to the code for the two value-equality
checks. It is incomplete about the stage-1 format checks (IN-02).

**Other checks.** `ruff check` on the two test files passes. The capability disarm legs look
predicates up through `sys.modules[__name__]`/`getattr(module, ...)` at call time, and each leg
asserts its restore. None of them can pass vacuously. One rule has no plant that only it refuses
(IN-01).

### Candidate routes measured (in memory; gates: scope / construct / capability / env / hygiene / sweeps / allowlist)

| Route | Refused by | Every gate `[]`? |
|---|---|---|
| lambda closure passed out | construct (`Lambda`) | no |
| `getattr(records, 'write_bytes')` outside | scope (`getattr`) | no |
| `functools.partial(tmp.write_bytes, ...)` | scope (`partial`), capability (`value:write_bytes`), allowlist (`functools`) | no |
| `operator.methodcaller('write_bytes', ...)` outside | scope (`methodcaller`), allowlist (`operator`) | no |
| generator expression passed out (deferred) | construct (`GeneratorExp`) | no |
| `[tmp.write_bytes for ...]` | capability (`value:write_bytes`) | no |
| walrus `found := tmp.write_bytes` | construct (`NamedExpr`), capability | no |
| `nonlocal` in writer | construct (`Nonlocal`); does not compile either | no |
| `return tmp.write_bytes` | capability | no |
| `yield tmp.write_bytes` | construct (`Yield`), capability | no |
| `canonical_bytes(*[tmp.write_bytes])` | construct (`Starred`), capability | no |
| `canonical_bytes(**{'records': tmp.write_bytes})` | capability | no |
| default `_w=load_inputs` on an outside def | scope, capability | no |
| top-level `class Hook(dict): __init__ = canonical_bytes` | scope (`Hook`) | no |
| `from reader import load_inputs as found` used in `translate` | scope + capability (alias resolved) | no |
| `from reader import load_inputs as li` inside writer, `li` passed out | capability (`value:load_inputs`) | no |
| `for self in (...)` in `__init__` | capability (`self-rebind`) | no |
| `(self.problems, found) = ...` in `__init__` | capability (`unpinned-store`) | no |
| `return tmp` (a Path to the caller) | none; no capability (Path has no outside-allowed I/O name) | yes, harmless |
| `canonical_bytes(tmp)` with outside `records.name` | none; data only | yes, harmless |
| `RunRecordsRefusal([tmp])` in writer | none; data only (already legitimate shape) | yes, harmless |
| `@canonical_bytes` decorator on `translate` | none; no capability | yes, harmless |
| a second top-level `def write_staged` | none; both bodies are writer scope, nothing gains reach | yes, harmless |
| `import ... as self` in `__init__`, second pinned store | **none** | **yes: WR-01** |
| `import json as self` in `__init__` (module attribute store) | **none** | **yes: WR-01** |
| `def __init__(inst, /, self, problems=())` | **none** | **yes: WR-02** |

## Warnings

### CR63R2-WR-01: The `self-rebind` rule sees only `Name` stores, so `import ... as self` inside `__init__` turns the pinned store into a store on a foreign class or module

**File:** `tests/test_ems_v2_run_records_purity.py:816-825` (`_rebind_refusal`), with
`:763-788` (`_pinned_store_ids`) and `:337-345` (`_import_aliases`)

**Issue:** `_rebind_refusal` refuses a `Name` in Store/Del context whose id is `self` or the first
parameter. An `import` statement binds its name through an `ast.alias`, which is not a `Name`. So
rebinding `self` with an import is never refused. `Import` and `ImportFrom` are in
`NODE_TYPES_ALLOWED`, and nothing restricts them to module level.

`_pinned_store_ids` admits every direct `Assign` to `self.problems` in `__init__`'s body, so a
second store after the import is pinned too. `_import_aliases` maps `self` to `json` or `Decision`,
both in OUTSIDE_ALLOWED, so `_scope_problems` stays `[]`.

Measured plant, applied with `_planted` at `INIT_LINE`:

```python
        super().__init__("; ".join(problems))
        self.problems = tuple(problems)
        import json as self          # or: from hayes_verify.ems_v2_decision_reader import Decision as self
        self.problems = tuple(problems)
```

Results:

- `_pinned_store_ids` returns 2 pinned stores with `first == "self"`.
- All seven gates return `[]` for both variants, and both variants compile.
- The instance keeps its `problems`, so behaviour tests stay green.
- A toy class of the same shape, executed in memory (not the builder), left
  `json.problems == ('a',)`. That is a write to a stdlib module's attribute. The `Decision` variant
  writes to a class in the reader module.

The SUMMARY's line "any rebind of `self` or of `__init__`'s first parameter is refused"
(`63-07-SUMMARY.md:32`) is false. So is the T-63-50 mitigation's claim that the exemption cannot
become a class store.

The payload is still limited by the `value` rule. I could not route a writer-only callable through
this store; a `Path` or data can be routed.

**Fix:** Refuse any `Import`/`ImportFrom` that is not directly in the module body. The builder
imports only at top level. Measured: the builder stays `[]`. Both variants and the
`alias_in_writer_value` route are refused. The eight ROUND4 plants are unaffected.

```python
def _nested_import_refusal(node: ast.AST, top_level: set[int]) -> list[str]:
    if isinstance(node, (ast.Import, ast.ImportFrom)) and id(node) not in top_level:
        return [f"scope: nested-import at line {node.lineno}"]
    return []
# top_level = {id(n) for n in tree.body}; add ("nested_import", "_nested_import_refusal")
# to CAPABILITY_RULES, a ROUND4/ROUND5 plant per variant with expected {"nested-import"},
# and the ROUND*_DISARMED rows.
```

You could also make `_rebind_refusal` refuse an `ast.alias` whose `asname`, or the head of its
`name`, is `self` or `first`.

### CR63R2-WR-02: `_pinned_store_ids` takes the first parameter from `args.args` and ignores `posonlyargs`, so the pinned spelling can name a caller-supplied object

**File:** `tests/test_ems_v2_run_records_purity.py:768-771`

**Issue:** `first = init.args.args[0].arg` skips positional-only parameters. Take the plant
`def __init__(inst, /, self: object, problems: object = ()) -> None:`. The instance is `inst`, and
`self` is an ordinary argument. `first` is still `"self"`, the unchanged
`self.problems = tuple(problems)` is still the one pinned store, and no `Name` rebinds `self`.

All seven gates return `[]`, and the plant compiles. A toy class of the same shape, run as
`R(R, ['p'])`, left `R.__dict__['problems'] == ('p',)`: a class-level store through the pinned
spelling. This is the exact WR-02 outcome.

As committed, the plant breaks the builder's own positional `RunRecordsRefusal(problems)` calls,
and the behaviour tests would see that. The gate itself does not refuse it, and it is the gate that
T-63-50 names as the mitigation.

**Fix:** Take the instance parameter as `(init.args.posonlyargs + init.args.args)[0]`. Refuse an
`__init__` that has any `posonlyargs`, `vararg`, `kwonlyargs` or `kwarg`; the builder's is
`(self, problems)`. Measured: the builder stays `[]`, this plant is refused, and the ROUND4 plants
are unaffected. Add the plant with an expected sid, for example `init-signature`.

## Info

### CR63R2-IN-01: No plant shows `self-rebind` as the only refusal, so its load-bearing leg proves the sid is emitted, not that the rule closes a route

**File:** `tests/test_ems_v2_run_records_purity.py:943-951` (`exempt_self_rebind`), `:1080-1097`

**Issue:** `exempt_self_rebind` is also refused by `value:write_bytes`. With `_rebind_refusal`
disarmed, every ROUND4 plant is still refused (measured: no plant becomes `[]`). So
`test_each_capability_rule_is_load_bearing[self_rebind]` only shows the sid disappearing.

A rebind-only plant does exist and is refused by that rule alone. At `INIT_LINE`, add
`self = RunRecordsRefusal` and then `self.problems = tuple(problems)`. Measured:
`_capability_problems == ['scope: self-rebind at line 56']`, scope and construct both `[]`, and
`[]` with the rule disarmed.

**Fix:** Add that plant to ROUND4 with expected `{"self-rebind"}`, plus its DISARMED rows, so the
rule carries a route of its own.

### CR63R2-IN-02: The split record names one of stage 1's five profile-pin checks, and its two new required lines are literals, not built from constants

**File:** `docs/ems_v2/ems_v2_pin_split_record.md:13`; `tests/test_run_service_entry_sources.py:332-347`, `:350-368`

**Issue:** Stage 1 also checks the request pin with `_ems_pin_is_an_object`,
`_ems_pin_has_no_unknown_field`, `_ems_commit_ok` and `_ems_authority_blob_ok`
(`run_service_request.py:227-240`). These are format and shape checks. For the 2.0.3 swap only
`_ems_authority_path_ok` fires, so the line is true for value equality. Read alone,
"checked by ... stage 1 `_ems_authority_path_ok`" suggests that is stage 1's only pin check.

`_split_record_lines`' docstring says the lines are "built from the code's constants".
`SPLIT_CHECKED_BY_LINE` and `SPLIT_WORDING_RULING_LINE` are hand-written literals. The check-tuple
asserts at `:428-435` tie the two predicate names to code. The constant names quoted in the line
(`AUTHORITY_PATH`, `CONFIRMED_*`) are not tied.

**Fix:** Carry it; a wording change to the record needs a developer ruling. In the test, either
reword the docstring or build the quoted constant names from `request_contract` attributes.

### CR63R2-IN-03: The stage order that round 1 raised is not pinned

**File:** `tests/test_run_service_entry_sources.py:445-508`

**Issue:** CR63-WR-03 noted that the real path, `evaluate_request`, refuses `request_v2` at stage 1
before stage 2 runs. The new test calls each stage on its own and never calls `evaluate_request`.
If the stage order were swapped, the first refusal code would change and this test would stay
green.

**Fix:** Add `evaluate_request(request_v2, ...) == SVC_EMS_AUTHORITY_PATH_INVALID`, using whatever
authorization fixture the request tests already use, and the S1-disarmed variant, which gives
`SVC_EMS_PIN_MISMATCH`.

---

_Reviewed: 2026-11-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
