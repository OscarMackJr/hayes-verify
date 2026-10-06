---
phase: 35-acquisition-for-the-four-classes
round: 4
reviewed: 2026-10-06T00:00:00Z
depth: deep
diff_range: b36682b273..HEAD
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
  warning: 2
  info: 4
  total: 6
status: issues_found
---

# Phase 35: Code Review Report, Round 4 (after gap closure 35-10 and 35-11)

**Reviewed:** 2026-10-06
**Depth:** deep
**Files reviewed:** 14. The 35-10/35-11 diff touches 6 of them: both demo2 modules, plus the seam, evidence, sweep and output test files (`git diff --stat b36682b273..HEAD`). The schema, schema builder, fixture corpus and the other four test files are unchanged this round.
**Status:** issues_found
**Finding prefix:** `CR35R4-`. `CR35-*`, `CR35R2-*` and `CR35R3-*` ids appear only as cross-references.

## Method

- Static review plus short probes. No pytest run and no test executed. Test modules were imported only for their scan functions, with `sys.dont_write_bytecode = True`.
- Every probe ran under `./.venv/Scripts/python.exe`, with `src` first on `sys.path`. Each printed a module path under `C:\temp\standars\hayes-verify\src\...` (T-1-28).
- Planted sweep trees were created and removed under the scratchpad. After all probes, `git status --porcelain` still shows 265 lines, which equals N0.
- The pre-35-10 orchestrator was loaded in memory from `git show b36682b273:...`, so old and new behaviour could be compared on the same input.
- Probe scripts, all in the scratchpad:
  - `r4_w1.py` (W1 and memo faithfulness)
  - `r4_fixcheck.py` (the proposed fix, applied in memory)
  - `r4_w2.py` and `r4_subrules.py` (dispatch scan)
  - `r4_w3.py` and `r4_redos.py` (sweep)
  - `r4_threat_audit.py` (STRIDE rows)

## Round-3 closure verdicts (CR35R3-W1..W3, scope of R35-G6)

| Id | Verdict | Evidence |
|----|---------|----------|
| CR35R3-W1 | **Closed** for work and totality, but the fix introduces CR35R4-W1 | The round-3 reproduction is now flat. The shared list DAG `x=[x,x]` on an ignored key of the service envelope gives `ACQUIRED` and a schema-valid output at every n tried (20, 40, 60, 62, 63, 64, 80, 200), each in about 0.0005 s. Round 3 measured 1.09 s at n=20, doubling per level. Further cases: <ul><li>A 63-level DAG as platform `records` gives `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`.</li><li>The same DAG as a declared item gives `SOURCE_UNAVAILABLE ('<list>',)`.</li><li>A 63-level dict DAG gives `ACQUIRED`.</li><li>A 60-node complete cyclic graph (every list holds every list) gives `ACQUIRED` in 7 322 `_plain` calls and 0.006 s.</li></ul> The work bound holds by argument too. A container is copied fresh only while it has no memo entry. All such copies are nested inside one another, so there are at most 64 per container, and work is O(64·edges). `_plain` now sits inside `try/except Exception` (`demo2_evidence_acquisition.py:387-390`), and the five `_COPY_FAILURES` cases exercise it. All outputs validate. |
| CR35R3-W2 | **Closed** (for the shared `state`) | The real source gives `_dispatch_reach_problems(...) == ([], 1)`, and the reach, byte and never-parses gates all return `[]`. Each of round 3's four forms (`globals-namespace-dispatch`, `tuple-index-dispatch`, `module-table-dispatch`, `computed-key-helper`) is now reported by R6 ("state passed outside the chain dispatch"), while the three older gates stay silent, as round 3 found. All 12 planted forms fire. Three further forms are caught by R1: keyword `st=state`, starred `*[state]` and lambda default `s=state`. A `_SEAM_CHECKS = _SEAM_CHECKS + (...)` extension is caught by R1, or else by the real-tree runtime equality in `test_the_artifact_bytes_are_unreachable_through_state_or_self` (static 7 vs runtime 8). The positive control (constant-key registered predicate) reads `([], 1)`. Residue of the same class, not through `state`: CR35R4-W2. |
| CR35R3-W3 | **Closed** | All five round-3 rows are now reported. The JSON and YAML-flow issuer rows give `issuer is EMS`. The JSON and YAML-flow class rows give `EMS-class fixture lacks the marker`, with census `ems_class_fixture_files: 1`. The real tree is still clean, with census `{json_files: 34, ems_class_fixture_files: 2}`. The widened patterns match 0 `.md/.yaml/.yml/.txt/.jsonl/.toml` files anywhere under `tests/`, `docs/` or `src/`. Residue: CR35R4-I3 and CR35R4-I4. |

Recorded debt (CR35R3-I1..I5, CR35R2-I1..I4, CR35-13..17) was not re-reported. The 35-10/35-11 diff does not change CR35R3-I2 (key collapse) or CR35R3-I5 (no word boundary). CR35R4-I3 only notes that 35-11 widened the I5 false-positive surface to later list members.

The STRIDE audit covered the last threat block of each plan: 35-10 has 21 rows (18 mitigate, 3 accept) and 35-11 has 11 rows (9 mitigate, 2 accept). Every `mitigate` row names a test, a test file or a command that exists in the tree. The script's 7 hits are file or glob names (`tests/test_lint_line_length_regression.py`, `test_demo0_*.py` and so on), not missing functions.

## Summary

There are no Critical findings. No seam answer can reach a fail-open path through the round-4 changes:
- The boundary copy is now bounded and total.
- The shared `state` is pinned to the one dispatch.
- The sweep catches list-valued declarations.

There are two new Warnings:
- **W1** is a regression introduced by the 35-10 fix itself. The memo is keyed by identity alone, while `_plain`'s result depends on the depth. A container first reached deep is stored truncated and then reused at depth 1. A legitimate answer's verdict therefore changes from `ACQUIRED` to a refusal, depending only on dict key order. The docstring describes the memo as "at most once per nesting level", which is not what the code does.
- **W2** is the sibling of CR35R3-W2 that the dispatch scan cannot see. The byte scan accepts `{"artifact_bytes": <bytes>}` in any dict literal anywhere. So a predicate or method can re-wrap the bytes and pass them to an unscanned helper that parses them. All four gates stay silent, which falsifies D35-05's enforcing claim. This gap dates from 35-07, not this round.

## Warnings

### CR35R4-W1: The identity-only memo makes the boundary copy depend on traversal order. A legitimate answer is refused when a shared container is first reached deep (new in 35-10)

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:355-369` (`_plain` memo), with docstrings at `:79-80` and `:339-342`. Test: `tests/test_demo2_evidence_acquisition.py:1453-1456` and `:1526-1528` (`cyclic-envelope`).

**Issue:** `_plain(value, depth)` is a function of both arguments. Containers at `depth >= 64` become `_Unrepresentable`. But `copied` is keyed by `id(value)` only, and the first *completed* copy wins:
- A container first copied at depth 63 is stored with its container children truncated to `_Unrepresentable`.
- Reached again at depth 1, it returns that truncated copy.

Measured, comparing against the pre-35-10 module at b36682b273 on the same input (`r4_w1.py`):

| Answer (service class, otherwise valid) | 35-10 | b36682b273 |
|---|---|---|
| envelope holding itself under `annex`, with `annex` inserted **first** | `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` | `ACQUIRED` |
| same, with `annex` inserted **last** (the committed `cyclic-envelope` case) | `ACQUIRED` | `ACQUIRED` |
| ignored key `aaa_note` holding the same `records` tuple 62 lists deep, inserted before `records` | `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` | `ACQUIRED` |
| same ignored key inserted after `records` | `ACQUIRED` | `ACQUIRED` |
| ignored key holding the same `disclosure` dict 62 deep, inserted first | `EVIDENCE_SUPPLIED_METADATA_MALFORMED` | `ACQUIRED` |

All outputs validate against the schema. Each change is fail-closed: the truncation substitutes `_Unrepresentable`, which every check refuses, so no fail-open variant exists. Even so:
1. The copy is no longer faithful: an ignored key changes a class's status.
2. The verdict depends on dict insertion order.
3. The docstrings say "copied fresh at most once per nesting level". That describes an `(id, depth)` memo, not the `id` memo the code has.
4. The committed `cyclic-envelope` case passes only because `annex` is inserted after `records`. Swapping the order turns it red.

**Fix:** Key the memo by `(id(value), depth)`. `_plain` is then a pure function of its key, so memoisation is exactly faithful, and work stays bounded at O(64·edges). Applied in memory (`r4_fixcheck.py`): annex-first `ACQUIRED`; DAG n=63 `ACQUIRED` in under 1 ms; complete graph K=60 `ACQUIRED` in 0.077 s; outputs schema-valid.
```python
key = (id(value), depth)
if key in copied:
    return copied[key]
...
copied[key] = result
```
Then add an `annex`-first variant of `cyclic-envelope` and the `records`-aliased-deep case to `_LEGITIMATE_STATUS_ANSWERS`, expecting `ACQUIRED`. Both must be new cases. Changing an existing assertion is a developer stop under R35-G6.

### CR35R4-W2: The byte scan accepts the `artifact_bytes` dict-literal hand-over anywhere, so a predicate or method can re-wrap the bytes for an unscanned helper (D35-05 claim falsified; pre-existing since 35-07)

**File:** `tests/test_demo2_supplied_artifact_seam.py:316-320` (`_carrier_use_is_allowed`, `ast.Dict` branch) and `:325-326` (`_key_constant_is_allowed`). The claim it falsifies is at `src/hayes_verify/demo2_supplied_artifact_seam.py:14-24`.

**Issue:** The Dict allowance exists to permit the one `state = {"artifact_bytes": self._artifact_bytes, ...}` literal in `SuppliedArtifactSeam.__call__` (`:366-375`). It is not pinned to that site. Any dict literal whose key is the constant `"artifact_bytes"` may carry the bytes. The receiving helper takes the dict under a parameter not named `state` and never spells the key, so R1-R8 do not apply to it and the byte scan sees no carrier in it.

Each of these was planted into the real source and run through all four gates (R6-R8 dispatch, R1-R5 reach, byte scan, never-parses attribute set). Each returned **no problem** (`r4_w2.py`):

| Planted form | Gates |
|---|---|
| registered predicate `return _peek({"artifact_bytes": state.get("artifact_bytes")})` | ALL SILENT |
| registered predicate `blob = state.get("artifact_bytes")`, then `_peek({"artifact_bytes": blob})` | ALL SILENT |
| method `def _planted(self): return _peek({"artifact_bytes": self._artifact_bytes})` | ALL SILENT |

In each case `_peek` was `def _peek(st): return [v for v in st.values() if type(v) is bytes][0][:4] == b"%PDF"`.

Exec'd at runtime, the first planted seam *parses content*. It accepts `b"%PDF-1.7 ..."` (`refused: None`) and refuses `b"plain bytes"` (`refused: X`).

The new 35-10 sentence ("no predicate can reach the bytes except by naming them") is literally still true, because the predicate names the key. But the D35-05 paragraph it extends says the bytes "are hashed and nothing else", and cites `test_artifact_bytes_reach_only_the_digest_and_the_type_check` as enforcing that. This form disproves it. The shape (hand a small context dict to a helper) is an ordinary refactoring idiom, not only an adversarial one. CR35R3-W2 was about bytes reaching an unscanned helper, and this is the remaining door. Under CLAUDE.md's threat-model rule, that is why this is a Warning and not Info.

**Fix:** Pin the Dict allowance to the dispatch state literal. A carrier inside an `ast.Dict` is allowed only when:
- that Dict is the `value` of a single-target `Assign` to `state`;
- that `Assign` sits directly in the body of `SuppliedArtifactSeam.__call__`;
- exactly one such literal exists.

`_is_the_seam_call_method` and `_parent_map` already exist in the same file. Apply the same pin to `_key_constant_is_allowed`'s Dict branch. Add the three forms above to `_PLANTED_ARTIFACT_FORMS` or `_PLANTED_DISPATCH_FORMS`. The real-source count of allowed carriers should not change.

## Info

### CR35R4-I1: The copy's nesting is no longer bounded by 64, and two docstring sentences overclaim

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:77-82`, `:338-339` and `:376-377`

**Issue:**
1. **The depth claim.** "Nesting deeper than 64 levels ... becomes an `_Unrepresentable`" is no longer true of the *copy*. A memo hit returns a complete earlier copy at any depth. Chaining 25 keys, each a 60-deep wrapper around the previous one, gives a copy nested **1 501** levels with no failure (`r4_w1.py`). That is past `json.dumps`'s recursion limit. No current consumer walks the copy recursively: provenance and disclosure are carried only after their exact-shape checks, which admit only strings and code tuples. So there is no current impact, but a future consumer relying on the documented limit would break.
2. **The failure-routing claim.** "Any exception raised while copying makes the class `SOURCE_UNAVAILABLE`" is wrong for the profile and target seams. There a copy failure refuses the run (`EVIDENCE_PROFILE_UNUSABLE` / `EVIDENCE_TARGET_NOT_RESOLVED`). The tests assert exactly that (`_COPY_FAILURES` `memory-error-profile` / `-target`).

CR35R4-W1's `(id, depth)` fix also restores the depth bound.

**Fix:** Apply CR35R4-W1's fix, and reword the routing sentence as "makes that seam's source unavailable: a class reads `SOURCE_UNAVAILABLE`, and the profile or target refuses the run".

### CR35R4-I2: Three R7/R8 sub-rules are the sole detector of a real bypass, but no planted form exercises them

**File:** `tests/test_demo2_supplied_artifact_seam.py:729-792` and `:835-930`

**Issue:** `test_the_dispatch_scan_fires_on_each_helper_reach_form` asserts only `!= []`. It never checks which rule fired, and the R10-W2a/b/c disarms removed each rule *whole*. Each of the following was planted. In each case the one listed sub-rule is the only thing in any gate that fires (`r4_subrules.py`):
- `namespace = {"_artifact_is_bytes": _peek, **{}}` after the real `namespace = globals()`: only "namespace is bound 2 times". This is a working table substitution.
- `from hashlib import sha256 as _artifact_is_bytes`: only "an import binds the registered name".
- `except Exception as _artifact_is_bytes`: only "an except clause binds".

Disarming any one of these sub-rules alone leaves every committed node green. "Namespace read outside the dispatch" only ever co-fires with R6 (`constant-key-at-the-dispatch`).

**Fix:** Add the three forms to `_PLANTED_DISPATCH_FORMS`. Optionally, assert the expected message substring per form, so a planted form cannot pass on an unrelated rule.

### CR35R4-I3: The widened `_VALUE_LEAD` is quadratic on unclosed flow brackets and widens the false-positive surface

**File:** `tests/test_demo2_fixture_sweep.py:57-61`

**Issue:**
- **Quadratic matching.** `\[(?:[^\]]*?,\s*)?` crosses newlines and can only stop at `]`. So every `issuer` occurrence inside an unclosed (or late-closed) bracket region rescans to the end. `_ISSUER_TEXT_ANY_FORM.search` on `"issuer: [a,\n" * n` measured (`r4_redos.py`):

  | n | seconds |
  |---|---|
  | 1 000 | 0.075 |
  | 2 000 | 0.35 |
  | 4 000 | 1.30 |
  | 8 000 | 5.64 |

  The same holds when a single `]` closes the text at the end. A 50 000-line variant did not finish within a 200 s probe budget. The block alternative is linear (200 000 members: 0.30 s).
- **Wider false positives (fail-safe).** These are now reported as `issuer is EMS`:
  - prose bullets `Who is the issuer:\n- the owner\n- EMS staff`
  - `the issuer: [see the table, emsworth ltd]`
  - `co_issuer: [OWNER, EMS]`

  These extend the recorded CR35R3-I5 (no word boundary) to every list member.

Neither affects the real tree: it is clean, with 0 matches outside it. That is why this is Info.

**Fix:** Bound the flow branch to one line and one bracket: `\[(?:[^\]\n]*?,\s*)?`. Add `\b` after the value, as CR35R3-I5 recommends.

### CR35R4-I4: List-valued residue the 35-11 forms do not reach (fail-open)

**File:** `tests/test_demo2_fixture_sweep.py:57-61` (`_VALUE_LEAD`) and `:72-75` (`_names_the_value`)

**Issue:** Each of these was planted, and each gives `[]` with census `ems_class_fixture_files: 0` (`r4_w3.py`):
- `{"issuer": [["EMS"]]}`
- `{"evidence_source_class": [["EMS_EMS_EVIDENCE"]]}`
- `issuer: [[EMS]]`
- `issuer: [OWNER, [x], EMS]`
- a block sequence with a blank line between members: `issuer:\n  - OWNER\n\n  - EMS`
- the same with a comment line between members
- the same with a mapping member: `- name: OWNER\n    note: x`
- `evidence_source_class:\n  - X\n\n  - EMS_EMS_EVIDENCE`

`{"issuer": {"name": "EMS"}}` is also missed, but that is pre-existing.

These are the same class of input as CR35R3-W3, in less ordinary spellings. The real tree is clean, so this is Info.

**Fix:**
- Make `_names_the_value` recurse through nested lists.
- In the block branch, allow blank and `#` lines between members: `(?:-[ \t]+\S[^\n]*\n(?:[ \t]*(?:#[^\n]*)?\n)*[ \t]*)*`.
- Plant one control per row above.

---

_Reviewed: 2026-10-06_
_Reviewer: Claude (gsd-code-reviewer), round 4_
_Depth: deep_
