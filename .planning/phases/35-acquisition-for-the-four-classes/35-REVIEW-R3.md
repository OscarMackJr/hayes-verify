---
phase: 35-acquisition-for-the-four-classes
round: 3
reviewed: 2026-10-06T00:00:00Z
depth: deep
diff_range: c245ad58c3..HEAD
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
  warning: 3
  info: 5
  total: 8
status: issues_found
---

# Phase 35: Code Review Report, Round 3 (after gap closure 35-08 and 35-09)

**Reviewed:** 2026-10-06
**Depth:** deep
**Files reviewed:** 14. The 35-08/35-09 diff touches 7 of them (`git diff --stat c245ad58c3..HEAD`). The schema, the schema builder and the fixture corpus are unchanged this round.
**Status:** issues_found
**Finding prefix:** `CR35R3-`. `CR35-*` and `CR35R2-*` ids appear only as cross-references.

## Method

- Static review plus pure-function probes. No pytest run, and no test module imported. Test-side scan functions were extracted from the test source by AST and exec'd on their own, as in round 2.
- Every probe ran under `./.venv/Scripts/python.exe` with `src` first on `sys.path`. Each printed `module file: C:\temp\standars\hayes-verify\src\hayes_verify\demo2_evidence_acquisition.py`, which confirms it loaded this worktree (T-1-28). Each finished in seconds.
- Nothing was written inside the repository. Planted sweep trees were built and removed under the scratchpad.
- Probe scripts, all in the scratchpad:
  - `r3_common.py` (the helper prefix of round 2's `probe.py`)
  - `r3_orch.py` (W1, W2, boundary copy)
  - `r3_reach.py` (W3 scans)
  - `r3_sweep.py` (W4 sweep)
  - `r3_misc.py` (gate strength, debt drift)

## Round-2 closure verdicts (CR35R2-W1..W4, scope of R35-G4)

| Id | Verdict | Evidence |
|----|---------|----------|
| CR35R2-W1 | **Closed** | Round 2's reproduction: platform `EV-0021, EV-0021, EV-0011` now gives `PLATF: NOT_UNIQUE` and every other class (repository included) `ACQUIRED`. Each of the six classes was also tried as the duplicator (own id twice, plus the repository's or platform's id). In every case only the duplicator reads `NOT_UNIQUE`, the other five are `ACQUIRED`, and the output validates against the schema. Duplicate plus `missing_paths` gives the same result. Pass A calls `_record_ids_are_unique_within` (`demo2_evidence_acquisition.py:848-851`), so a class with an internal repeat is never a keeper. Both condition legs exercise the helper: leg 0 flips the repository to `NOT_UNIQUE`, leg 1 flips the platform to `ACQUIRED`. Residue: CR35R3-I1 (transitive form, docstring overclaim). |
| CR35R2-W2 | **Closed** | A raising `__repr__` gives `SOURCE_UNAVAILABLE` with `('<Bad>',)`, and a 100 000-deep list gives `('<list>',)`. Neither raises, and both outputs are schema-valid. `_call_seam` copies a dict answer through `_plain` (`:330-364`), which reads containers only through base-class slots (`dict.items`, `list.__iter__`, `tuple.__iter__`, `str.__str__`). `_type_name_of` guards a hostile metaclass. The 6 + 9 hostile cases in the tests match these probes. New defect introduced by the copy: CR35R3-W1 (exponential copy of a shared DAG). |
| CR35R2-W3 | **Partially closed** | All six round-2 forms are now detected, as are all 17 `_PLANTED_REACH_FORMS`. But the reach scan's own R1 allowance, "`state` may be the sole argument of any call whose function is a subscript", lets `state` pass to an unscanned helper. Four new planted forms pass all three gates (reach scan, byte scan, never-parses). See CR35R3-W2. |
| CR35R2-W4 | **Closed for the forms named** | The issues round 2 named are now caught: JSON-shaped issuer text in `.jsonl`, `.ndjson` and `.txt`; YAML folded and block-sequence issuer forms; EMS-class declarations in `.yaml`, `.jsonl`, `.toml` and `.JSON`; and record-like keys in non-JSON files. The real tree is still clean, and its census is still `{json_files: 34, ems_class_fixture_files: 2}` (computed directly). Residue: CR35R3-W3 (list-valued issuer/class, JSON and YAML-flow) and CR35R3-I5. |

### Recorded debt (R35-G4): status after this round

- **CR35R2-I2: effectively closed, incidentally.** Before this round, an always-equal object passed the agreement, form and class checks. Now the boundary copy turns it into an `_Unrepresentable`, which compares by identity, so it is refused as `EVIDENCE_SUPPLIED_METADATA_MALFORMED` (`r3_misc.py`). The `isinstance(str)` guards round 2 recommended are still absent. The copy is now the only thing that closes this.
- **CR35R2-I1: unchanged.** An organizational class with a bad slot that collides with the service class still reads `NOT_UNIQUE`.
- **CR35R2-I3, CR35R2-I4 and CR35-13..17: unchanged by this round's diff.** Not re-reported.

## Summary

No Critical findings. The four round-2 Warnings are closed for every reproduction round 2 gave, and the boundary copy does not change any legitimate answer:
- The real `SuppliedArtifactSeam` envelope stays `ACQUIRED` and schema-valid.
- A `str`-enum issuer is copied to an exact `str` and stays `ACQUIRED`.
- Nesting depths 60-70 on an ignored key stay `ACQUIRED`.

Three new Warnings:
- **W1.** The new `_plain` copy is exponential on a shared-reference answer. A seam answer of about 60 small lists never returns, which breaks the "never a raise" totality that 35-08 was written to restore.
- **W2.** The D35-05 reach scan explicitly whitelists the one call form that hands `state` to an unscanned function. The seam docstring's new sentence, "no predicate can reach the bytes except by naming them", is therefore not enforced.
- **W3.** The sweep treats a block-sequence issuer (`issuer:\n  - EMS`) as a hit. It misses the same list in JSON (`{"issuer": ["EMS"]}`) and in YAML flow form (`issuer: [EMS]`).

## Warnings

### CR35R3-W1: `_plain` copies a shared-reference answer exponentially, so a 60-node seam answer hangs or exhausts memory (new in 35-08)

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:330-350` (`_plain`), `:364` (`return _plain(result, 0), None`, outside the `try`)

**Issue:** `_plain` bounds *depth* (64) but not *work*. It copies every path rather than every object. So a DAG whose nodes are shared is unrolled into a tree:

```python
x = ["v"]
for _ in range(n):
    x = [x, x]   # n+1 list objects in memory, 2**n paths
```

Measured, with the DAG placed as an ignored extra key of the service envelope (`r3_orch.py`):

| n | seconds |
|---|---|
| 14 | 0.012 |
| 16 | 0.068 |
| 18 | 0.268 |
| 20 | 1.090 |

The time doubles per level. At n = 60, still under the depth limit, the copy needs about 2^60 node visits. It also *retains* every copy, so in practice it ends in `MemoryError`. `MemoryError` is an `Exception`, and `_plain` runs outside `_call_seam`'s `try`, so it escapes `acquire_six_class_evidence`. That is the "never a raise" contract (`:974-976`) that R35-G4/CR35R2-W2 directed this plan to make true.

Before 35-08 the orchestrator never walked an answer it did not need, so this is a regression introduced by the fix. The same class of input (a hostile seam answer) was Warning in round 2. The hostile cases `deep-nesting` and `self-referential` do not exercise it, because neither shares a node across siblings.

**Fix:** Bound total work, not just depth. Either memoise by `id()` so each container is copied once (this also preserves sharing and cycles):
```python
def _plain(value, depth, seen):
    ...
    key = id(value)
    if key in seen:
        return seen[key]
    # build the copy, store it in seen[key] before recursing into children, return it
```
or carry a node budget (for example 100 000 nodes per answer) and return `_Unrepresentable` once it is spent. Also wrap the `_plain` call in `_call_seam` so that any residual `Exception` maps to a source failure. Add a hostile case `shared-dag` (n = 40) to `_HOSTILE_SEAM_ANSWERS` and assert it finishes and is `ACQUIRED` or `SOURCE_UNAVAILABLE`.

### CR35R3-W2: The reach scan's R1 permits `state` as the sole argument of any subscript-call, so the bytes reach an unscanned helper (CR35R2-W3 partially open)

**File:** `tests/test_demo2_supplied_artifact_seam.py:424-458` (`_state_use_is_allowed`, the `ast.Call` branch at `:445-451`); seam docstring `src/hayes_verify/demo2_supplied_artifact_seam.py:20-22`

**Issue:** R1 allows `state` to be "the one argument of the chain dispatch". But it identifies the dispatch only structurally: any `Call` whose `func` is an `ast.Subscript`, with `state` as its single positional argument. The scan then checks only names spelled `state` and `self`. Any function that receives the dict under another parameter name is unchecked, and R5 constrains only functions registered in `_SEAM_CHECKS`.

Appended to the real module source and run through all three of the test file's own gates (`_artifact_byte_use_problems`, `_state_and_self_reach_problems`, and the `test_the_seam_never_parses_artifact_content` attribute set), each of these returned **no problem** (`r3_reach.py`):

| Planted form | Result |
|---|---|
| `namespace = globals(); return namespace["_peek"](state)` + `def _peek(st): return [v for v in st.values() if type(v) is bytes][0][:4] == b"%PDF"` | NOT DETECTED |
| `return (_peek,)[0](state)` + `def _peek(st): return b"EMS" in next(v for v in st.values() if type(v) is bytes)` | NOT DETECTED |
| module-level `_TABLE["p"] = _peek`; `def _planted_predicate(state): return _TABLE["p"](state)` | NOT DETECTED |
| `return (_peek,)[0](state)` + `def _peek(ctx): blob = ctx["artifact_" + "bytes"]; return blob.hex()` | NOT DETECTED |

The first form is the module's own dispatch idiom (`namespace = globals()`, `namespace[predicate](state)`), so it is the most natural shape a future edit would take. The 35-08 seam docstring now asserts "Predicates receive the shared state only through constant keys, so no predicate can reach the bytes except by naming them". Under CLAUDE.md's threat-model rule, that sentence cites a check that does not enforce it.

**Fix:** Either:
- Pin R1's call allowance to the one dispatch site: inside `SuppliedArtifactSeam.__call__`, within the `for code, predicate in _SEAM_CHECKS` loop, with `func` equal to `namespace[predicate]` and `namespace` bound from `globals()`. Or
- Apply R1 to **every parameter of every module-level function and method**, not only to the name `state`.

The structural alternative from round 2 still stands: compute `_is_bytes` and the digest in `__call__`, and never place the bytes in the shared `state`. Add the four forms above to `_PLANTED_REACH_FORMS`.

### CR35R3-W3: A list-valued EMS issuer or class declaration evades the sweep in JSON and in YAML flow form, though the block form is a planted hit

**File:** `tests/test_demo2_fixture_sweep.py:92` (`_walk_json` issuer test), `:66-76` (`_declares_ems_class`), `:54-62` (`_VALUE_LEAD`)

**Issue:** 35-09 added `issuer:\n  - EMS` (`id="yaml-sequence"`) as a form the sweep must catch, so a list-valued issuer is a hit by the plan's own standard. The same list in other spellings is missed (`r3_sweep.py`, planted under the scratchpad):

| File | Content | Sweep result |
|---|---|---|
| `demo2/service/a.json` | `{"provenance": {"issuer": ["EMS"]}}` | `[]` |
| `demo2/service/a.yaml` | `issuer: [EMS]` | `[]` |
| `demo2/service/a.yaml` | `issuer: ["EMS"]` | `[]` |
| `other/a.json` | `{"evidence_source_class": ["EMS_EMS_EVIDENCE"]}` | `[]`, census `ems_class_fixture_files: 0` |
| `other/a.yaml` | `evidence_source_class: [EMS_EMS_EVIDENCE]` | `[]`, census 0 |

The causes:
- `_walk_json` compares `str(value).strip().upper()` with `"EMS"`, so `"['EMS']"` never matches. It recurses into the list but loses the `issuer` key context.
- `_VALUE_LEAD` admits `>`, `|` and `- `, but not `[`.

**Fix:**
- In `_walk_json` and `_declares_ems_class`, when the value is a list, test each string member.
- Extend `_VALUE_LEAD` with an optional flow-sequence opener: `(?:[>|][-+]?\s*|-\s+|\[\s*)?`.
- Plant one control per row above.

## Info

### CR35R3-I1: A pass-A keeper that ends `NOT_UNIQUE` still refuses a third class; the `_walk_classes` docstring says this cannot happen

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:836-838` (docstring), `:45-52` (module docstring), `:857-863` (`other_ids`)

**Issue:** service = {EV-0031}, organizational = {EV-0031, EV-0051}, application = {EV-0051}. All three come out `NOT_UNIQUE` (`r3_orch.py`). The organizational class drops its records, yet it still changes the application class's status. The docstring says "a class that dropped its records can never change another class's status".

This is inherent to symmetric collisions. A fixpoint over *final* keepers oscillates (service and organizational would each become `ACQUIRED` once the other is excluded). So the behaviour is defensible, and it is fail-closed. Only the "never" overclaims.

**Fix:** Reword the docstring to say "keeper" means "keeper apart from cross-class uniqueness (pass A)". Or record this case under D35-09 and pin it as a `_dropping_cases` entry `transitive-collision`.

### CR35R3-I2: The boundary copy is not faithful for a dict whose keys collapse to the same exact string

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:319-327, 345`

**Issue:** `_plain_key` maps a `str`-subclass key to an exact `str`. A dict holding the real key `"records"` and a `str`-subclass `"records"` with its own `__hash__` keeps both keys. In the copy, the later key wins. The answer the orchestrator judges is therefore not the answer `dict.get("records")` would have read: probed, it changes `ACQUIRED` to `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`, and with the order swapped it would go the other way. Only a hostile seam can do this, and a hostile seam can return any records it likes anyway, so this is Info.

**Fix:** In `_plain`, if a copied key is already present, return `_Unrepresentable` for the whole mapping, so the ambiguity fails closed.

### CR35R3-I3: `test_the_orchestrator_never_calls_a_method_of_a_raw_seam_answer` is a name-only gate

**File:** `tests/test_demo2_evidence_acquisition.py:1393-1420`

**Issue:** The gate flags `repr`, `str`, `ascii` and `format` only when called by bare name. Each of these passed it when planted (`r3_misc.py`):
- `f'{item}'`
- `'%s' % (item,)`
- `item.__repr__()`
- `'{}'.format(item)`

So did a mutant `_call_seam` that calls `_plain(result, 0)` but returns the raw `result`. The behavioural hostile cases (for example `_HostileDict.get` raising) do kill that mutant, so the property is enforced, but by those tests, not by this gate. The docstring at `:76-83` lists this gate as an enforcing check.

**Fix:** Also flag `ast.JoinedStr`/`FormattedValue`, `BinOp(Mod)` with a `str` left operand, `.format` and dunder-method calls. Assert that `_call_seam`'s return expression is `Tuple(Call(_plain), ...)`. Or drop the gate from the docstring's enforcing list.

### CR35R3-I4: R-W4a: the issuer `[uppercase-json-suffix]` case is non-discriminating, and T-35-104 cites R-W4a for it

**File:** `tests/test_demo2_fixture_sweep.py:319-321`; `35-09-PLAN.md:394` (T-35-104 row)

**Assessment (task 3):** this is a redundant-but-harmless test case, not a real coverage gap for the `.lower()` change.
- With both `.lower()` calls reverted, `SUPPLIED.JSON` is routed to the text branch, and `_ISSUER_TEXT_ANY_FORM` matches the pretty-printed `"issuer": "EMS"`. The sweep emits the identical single message, so the node passes under either routing. It tests "an issuer in a `.JSON` file is caught" (true either way), not "a `.JSON` file is parsed as JSON".
- The suffix change itself is covered. `...recognises_an_ems_class_declared_outside_a_json_file[uppercase-json-suffix]` kills each `.lower()` site independently:
  - reverting only the `fixture_sweep_problems` site sends the marked text down the text path, where `_carries_the_marker(None, data)` fails because the data starts with `{`;
  - reverting only the census site gives `json_files` 0, not 1.

The small real residue is on the issuer side. No node distinguishes routing for an issuer that only the JSON path catches. Probed: `{"issuer": "\u0045MS"}` in `A.JSON` is caught today through the JSON branch, but would be missed under the R-W4a mutant. The same text is missed today in a `.jsonl` file (see I5).

The plan's T-35-104 mitigation cell names "R-W4a" as part of its enforcement, but R-W4a does not fail any T-35-104 node. Under CLAUDE.md's threat-model rule, the citation is inaccurate. T-35-104 remains enforced by its other cases and R-W4b.

**Fix:** Change the issuer case's text to the `\u0045MS` escape (or another JSON-only form), so it discriminates routing. Or drop "R-W4a" from T-35-104's cell and keep it under T-35-103.

### CR35R3-I5: Remaining text-path residues in the sweep (fail-open and fail-safe)

**File:** `tests/test_demo2_fixture_sweep.py:54-63, 134-141`

**Issue:** Probed (`r3_sweep.py`).

Fail-open (missed):
- a JSON unicode escape in `.jsonl`: `{"issuer": "\u0045MS"}`
- a UTF-16-encoded `issuer: EMS` in `.txt` (decoded as UTF-8 with replacement)
- kebab-case keys: `evidence-source-class: EMS_EMS_EVIDENCE` and `issued-by: x`. The JSON path normalises only `_` as well.
- a quoted class value with inner padding: `evidence_source_class: " EMS_EMS_EVIDENCE"`. The JSON path strips the padding.

Fail-safe (flagged when it should not be):
- `_ISSUER_TEXT_ANY_FORM` has no word boundary, so `issuer: Emsworth Ltd` is reported as an EMS issuer.
- `_TEXT_KEY` matches prose, so `Signature: none here` in a `.md` is reported.

None of these affect the real tree, which is clean.

**Fix:**
- Add `\b` after the issuer and class values.
- Normalise `-` as well as `_` in both key paths.
- Allow `\s*` inside the opening quote.
- Treat `.jsonl`/`.ndjson` lines as JSON documents.
- Decode with BOM detection.

---

_Reviewed: 2026-10-06_
_Reviewer: Claude (gsd-code-reviewer), round 3_
_Depth: deep_
