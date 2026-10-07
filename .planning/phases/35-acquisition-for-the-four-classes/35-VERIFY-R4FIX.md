---
phase: 35-acquisition-for-the-four-classes
kind: targeted-verification (R35-G8; not a review round)
reviewed: 2026-10-06
scope: [80fa5c7551 (CR35R4-W1), edddee0359 (structural D35-05, R35-G9/G10)]
base: a20802c832
findings:
  critical: 0
  warning: 0
  info: 2
  total: 2
status: issues_found
verdicts:
  CR35R4-W1: closed
  structural-D35-05: closed
---

# Phase 35 round-4 fix verification

Interpreter: `./.venv/Scripts/python.exe` (3.12.10), with `src` first on sys.path. Every probe asserts that `__file__` is under `C:\temp\standars\hayes-verify\src`. No pytest was run and nothing was written inside the repository; `git status --porcelain | wc -l` read 265 before and after.

Probes (in the scratchpad):
- `r4_w1.py` (rerun unchanged)
- `v4fix_w2.py`
- `v4fix_w1_idreuse.py`

## Item 1: CR35R4-W1 is CLOSED

The memo key is now `(id(value), depth)` (`demo2_evidence_acquisition.py:364-377`).

**The round-4 reproductions.** Each is now `ACQUIRED`, gives the same status for either key order, matches b36682b273, and validates against the schema (`errs == []`):

| Reproduction | Result |
|---|---|
| Self-holding envelope, `annex` first | ACQUIRED |
| Self-holding envelope, `annex` last | ACQUIRED |
| Records tuple aliased 62 deep, key first | ACQUIRED |
| Records tuple aliased 62 deep, key last | ACQUIRED |
| Disclosure aliased 62 deep, key first | ACQUIRED, primary_reason None |

**Bounded work.** Nothing raised:

| Input | Result |
|---|---|
| DAG, n = 20..200 (63 included) | ACQUIRED in under 1 ms |
| Dict DAG, 63 deep | ACQUIRED |
| `records = dag(63)` | Fails closed with `EVIDENCE_RECORD_NOT_FIXTURE_MARKED` |
| Declared item `dag(63)` | SOURCE_UNAVAILABLE |
| Complete cyclic graph, K = 60 | 0.09 s, 223 262 `_plain` calls (about 60 × 60 × 62, within the 64-per-container bound), ACQUIRED |

All outputs validate against the schema. The 25 × 60 chained-wrapper case that reached 1 501 levels in round 4 now reaches at most 64.

**The memo cannot alter a legitimate answer.** Two equal-valued distinct records and one record aliased twice both give `EVIDENCE_RECORD_ID_NOT_UNIQUE`, the same as the old module. Shared containers reached at two depths are the reproductions above.

## Item 2: structural D35-05 is CLOSED

**The seam holds no reference to the bytes.**
- After construction, `vars(instance)` holds no bytes.
- `state` has no bytes key.
- The envelope holds no bytes.
- `sys.getrefcount(artifact)` is the same before and after construction and call (3 → 3).
- The real-source scan returns `([], 2)`, and the only tainted name is `set()`. The two allowed carriers are both in `__init__`: line 353 `type(artifact_bytes) is bytes` and line 356 `hashlib.sha256(artifact_bytes)`. No closures, default arguments, class attributes or module globals carry the bytes. The refcount equality covers all of these at run time.

**PF-1, PF-2, the review's three forms and the two construction forms.** All 7 FIRE, each with its expected message.

**Status equivalence versus a20802c832.** I ran 20 cases across all four classes, comparing whole envelopes for equality: 0 differences. The cases were:
- valid input
- int, None, bytearray (with and without its own digest), memoryview, str
- a bytes subclass
- empty bytes and 1-byte bytes
- digest mismatch, uppercase digest, short digest, non-str digest
- provenance None or missing a field, empty issuer
- a bad class, a bad record id

**Test diff.** `git diff -U0 a20802c832 HEAD -- tests` removes exactly one line: `-    assert allowed >= 6, allowed`, replaced by `assert allowed == 2, allowed`. Every test name the new docstrings cite exists.

**The refcount assertion is not flaky for the test's actual input.**
- `bytes(bytearray(GOOD_BYTES))` is a fresh object of 28 bytes. It is not the cached empty or single-byte singleton, and bytes are never interned. On 3.12 it is not immortal (refcount 3).
- It takes part in no reference cycle, so `gc.collect()` cannot move its refcount. Five repetitions with an explicit `gc.collect()` all gave 3 == 3.
- Both measurements happen while `arguments` holds its reference. Pytest's assertion rewriting creates temporaries only for call results (the sha256 objects), and those do not reference the input.
- Residual risk: the guarantee belongs to CPython 3.12. A future interpreter with borrowed stack references (3.14 `LOAD_FAST_BORROW`) would shift both readings equally. Not a defect.

## Findings

### CR35V-I1 (Info): the static byte scan is blind to `locals()` and frame capture, so the run-time test is the only guard against such a stash, on one input

**File:** `tests/test_demo2_supplied_artifact_seam.py:338-369` (`_scan_artifact_bytes`, which recognises carriers by name).

**Reproduction (`v4fix_w2.py`):** I planted each of these after `_INIT_FACT_LINE`:
- `self._ctx = dict(locals())`
- `self._ctx = sys._getframe().f_locals`

For both, the static scan is SILENT and `allowed` stays 2. `test_the_seam_holds_no_bytes_after_construction_or_call` catches both: the refcount changes and `vars` holds `_ctx`. It runs on one input, though, so a stash guarded by a condition the fixture never meets would pass both tests.

By contrast, `global _STASH; _STASH = artifact_bytes` is static-SILENT but makes `allowed` 4, so the exact `== 2` count catches it.

Nothing in the shipped source does this. The finding is the enforcement margin of the new docstring sentence "no predicate or method can reach them".

**Fix (optional):** extend `_carrier_assignment_target_problems`, or add one small rule, to forbid calls to `locals`, `vars`, `globals` and `sys._getframe`/`inspect.currentframe` inside `SuppliedArtifactSeam.__init__`. Give it a planted form for each.

### CR35V-I2 (Info): "a memo hit returns exactly what a fresh copy at that depth would" can be falsified by mid-copy mutation, because the memo does not keep its source alive

**File:** `src/hayes_verify/demo2_evidence_acquisition.py:345-347` (docstring) and `:364-377`.

**Reproduction (`v4fix_w1_idreuse.py`):**
1. A metaclass `__name__` property, reached through `_type_name_of` for an ignored `hostile` key, frees the already-copied `answer["a"][0]`.
2. It puts a new same-size list into `answer["b"][0]`, and CPython reuses the id (`id reused: True`).
3. The memo hit then returns the freed container's copy: `copy of b: [['ORIGINAL-A', 'x']]`, while the live value is `[['NEW-B', 'y']]`.

There is no fail-open: the copy is still plain values, and a hostile seam could return that value directly. The id-only memo had the same exposure, so this is not a regression. It is an overclaim in the new docstring.

**Fix:** keep a strong reference to the source in the memo so its id cannot be reused during the copy: `copied[memo_key] = (value, result)`, and return `entry[1]` on a hit. Alternatively, soften the sentence to exclude answers that mutate themselves during the copy.

No Critical or Warning defects were found in either fix.
