---
phase: 32-demo-1-acceptance-certification
reviewed: 2026-10-03T00:00:00Z
depth: deep
round: 2
diff: 7cbc262200..49bc281e08
files_reviewed: 4
files_reviewed_list:
  - tests/test_demo1b_acceptance_gate_record.py
  - tests/demo1b_sealed_package.py
  - tests/test_demo1b_live_package_replay.py
  - tests/demo1b_acceptance_builder.py
findings:
  critical: 1
  warning: 5
  info: 3
  total: 9
status: issues_found
---

# Phase 32: Code Review Report, round 2 (fix diff)

**Reviewed:** 2026-10-03
**Depth:** deep
**Files Reviewed:** 4
**Status:** issues_found

## Summary

This round reviews the four fix commits for round 1's findings:

- `92455e09f9` (CR-01)
- `87f26f39a1` (WR-01)
- `111ab5fd69` (WR-02)
- `49bc281e08` (WR-07)

It covers each fix and the code that directly interacts with it. Round 1's debt items are out of
scope: WR-03 to WR-06, WR-08 to WR-10, and the Info items. Finding IDs use the `R2-` prefix.

How the evidence was gathered:

- Every round-1 input was re-run with `./.venv/Scripts/python.exe` against the fixed functions, by
  importing the real modules from scratch scripts outside the repository.
- `tests/test_demo1b_acceptance_gate_record.py` was run as a whole: `32 passed`.
- The skip-site and run-entry tests in the live-replay file were run with
  `-k "skip_site or skip_in_this_file or run_entry"`: `5 passed`.
- No repository file other than this report was written.

### Answers to the questions asked

**1. Does each fix close its round-1 finding?**

| Round-1 finding | Round-1 input | Result now |
|---|---|---|
| CR-01 | trailing `,` appended | reported (`unparseable json`) |
| CR-01 | mis-encoded bytes | reported |
| CR-01 | `record_kind` `DEMO1_ACCEPTANCE_RECORD_V2` with `ACCEPTED` | reported |
| CR-01 | `_valid_record("Meets")` at `DEMO_1_ACCEPTANCE_RECORD.json` | **the sweep still returns `[]`**. The new ruling test refuses it, but only at that one file name. See R2-CR-01. |
| WR-01 | `raise unittest.SkipTest` | flagged |
| WR-01 | `raise Skipped` | flagged |
| WR-01 | `getattr(pytest, 'sk' + 'ip')` | flagged |
| WR-01 | `if not sealed.SEALED_RUN_DIRECTORY.exists(): return` | flagged |
| WR-02 | aliased import | flagged |
| WR-02 | dotted import | flagged |
| WR-02 | `importlib.import_module(...)` | flagged |
| WR-07 | the builder comment | now accurate. `test_the_ruled_paths_are_the_run_entrys_acquisition_paths` pins four literals, and no test compares against `demo1b_run.REPOSITORY_ACQUISITION_PATHS` (checked with grep). |

So CR-01 is **partially** closed. WR-01 and WR-02 close the **literal** round-1 inputs, but
sibling shapes of the same idioms still pass (R2-WR-01 to R2-WR-03). WR-07 is closed.

**2. Did a fix introduce a new fail-open?**

- **The early-return rule.** Yes, a test can still pass without the sealed package. The rule only
  fires on a `return` inside a function whose own text names `SEALED_RUN_DIRECTORY` or a sealed
  reader. Six ordinary shapes give `[]` (R2-WR-01).
- **`acceptance_record_ruling_problems`.** Yes, it can be satisfied by a record the committed
  checkpoint does not support:
  - the record sits at any other file name in `docs/demo1b/` (R2-CR-01);
  - the checkpoint has an uncommitted working-tree edit (R2-WR-04);
  - the record invents provenance, `ruling_commit`, `sha256_at_ruling_commit`, or Other-notes
    (R2-WR-04).
- **The sweep on the real tree.** It still returns `[]` (reproduced).
- **`{"record_kind": "SOMETHING_ELSE"}`.** Still `[]` (reproduced; the existing assertion is
  unchanged and green).

**3. Did a fix weaken or alter an existing assertion?**

No. The test-file hunks are additions only. In `skip_site_problems`, the new `Raise` / `getattr`
branch is a separate `if` placed before the original chain. The original first branch,
`if isinstance(node, ast.Attribute) and node.attr in _BANNED_SKIP_NAMES`, is still an `if`, so no
original branch is shadowed. The sweep's only behavioural changes report more, never less. The
round-1 control `committed_acceptance_record_problems(valid_dir) == []` for a ruling-free ACCEPTED
record is retained. It encodes the sweep's schema-only scope, and that scope is what R2-CR-01
exploits.

## Narrative Findings (AI reviewer)

## Critical Issues

### R2-CR-01: A fabricated ACCEPTED record under any other file name in `docs/demo1b/` still passes every test

**File:** `tests/test_demo1b_acceptance_gate_record.py:1565-1587` (sweep), `:2465-2473` (the new
ruling test's committed-record branch)

**Issue:** The CR-01 fix binds a record to the checkpoint ruling only at the exact path
`ACCEPTANCE_RECORD_PATH`:

```python
if ACCEPTANCE_RECORD_PATH.exists():
    committed = json.loads(ACCEPTANCE_RECORD_PATH.read_text(encoding="utf-8"))
    assert acceptance_record_ruling_problems(_read_record(), committed) == []
```

The sweep, by its own docstring, treats a record of the kind as governed "whatever its file name".
For a record whose `record_kind` is exactly `DEMO1_ACCEPTANCE_RECORD`, it still applies only the
schema, and the schema admits an ACCEPTED record with no ruling behind it.

Round 1's reproducing input is therefore still live, one rename away. ACCEPT-03 ("never recorded as
accepted without the developer's verbatim ruling") is not enforced for any record outside the one
canonical file name.

**Reproduced** (committed checkpoint unruled; `ruled_selection` is all `None` at HEAD and in the
working tree):

```python
text = g._canonical_text(g._valid_record("Meets"))   # acceptance_state ACCEPTED, ruling_commit "4"*40
# written as <dir>/DEMO_1_ACCEPTANCE_RECORD_FINAL.json
g.committed_acceptance_record_problems(dir)  # -> []
# ACCEPTANCE_RECORD_PATH does not exist, so the ruling test's committed branch never runs
```

Placed at `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD_FINAL.json`, this record passes:

- `test_every_committed_acceptance_record_validates_against_the_closed_schema`;
- `test_the_committed_record_sweep_reports_unparseable_and_variant_kind_records` (tmp-only);
- `test_a_committed_acceptance_record_follows_the_committed_checkpoint_ruling`, whose branch is
  skipped because the canonical file is absent.

The same record at the canonical name is correctly refused by the new test. Note that the sweep
alone still gives `[]` for it.

**Fix:** apply the ruling check to every record of the kind that the sweep finds, and allow exactly
one such record, at the canonical path. Keep the existing tmp-dir schema controls unchanged by
adding a separate always-on test:

```python
def _acceptance_kind_records(directory: Path) -> list[tuple[Path, object]]:
    found = []
    for path in sorted(directory.glob("*.json")):
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue  # reported by committed_acceptance_record_problems
        if isinstance(document, dict) and document.get("record_kind") == ACCEPTANCE_RECORD_KIND:
            found.append((path, document))
    return found


def test_every_acceptance_record_follows_the_ruling_and_sits_at_the_canonical_path() -> None:
    checkpoint = _read_record()
    for path, document in _acceptance_kind_records(DEMO1B_DOCS):
        assert path == ACCEPTANCE_RECORD_PATH, path.name
        assert acceptance_record_ruling_problems(checkpoint, document) == [], path.name
```

Add a tmp-dir control proving that the test fires on the reproducing input above.

## Warnings

### R2-WR-01: The early-return rule closes only the literal round-1 shape; a test still passes without the sealed package

**File:** `tests/demo1b_sealed_package.py:202-220`

**Issue:** `_early_return_problems` has two limits:

- It inspects only functions whose own AST names `SEALED_RUN_DIRECTORY` or a `SEALED_READERS`
  member.
- It only looks for `return` statements.

D32-01's property is "It never passes without the package". The following ordinary shapes all give
`skip_site_problems(...) == []`, and each passes without the package. `S` is
`SEALED_RUN_DIRECTORY`, with the usual `sealed` and `pytest` imports.

1. **Body wrapped in the negated predicate.** No return is needed:
   ```python
   def test_x():
       if not sealed.package_is_absent(sealed.S):
           assert sealed.retained_inventory(sealed.S) == 'x'
   ```
2. **Final conditional-expression return.** It is admitted as "the final statement":
   `return None if sealed.package_is_absent(sealed.S) else _check()`.
3. **Module-level alias:** `RUN = sealed.S`, then `def test_x(): if not RUN.exists(): return`.
4. **Fixture parameter:** a `run_dir` fixture that returns `sealed.S`, then
   `def test_x(run_dir): if not run_dir.exists(): return`.
5. **Helper taking the path as a parameter:** `def _check(d): if not d.exists(): return`, called
   by `test_x` with `sealed.S`.
6. **Swallowed exception:**
   `try: inv = sealed.retained_inventory(sealed.S) except sealed.SealedPackageMalformedError: inv = []`,
   then the assertions run in a `for row in inv` loop that never executes.

The new docstring presents the rule as closing the D32-01 gap. It does not.

**Fix:** Invert the rule. In a scanned file, every module-level `test_*` function, and every fixture
that reaches a sealed reader or a sealed-directory alias, must:

- begin with the sanctioned guard; and
- contain no `If`, `IfExp`, `Try`, `While` or `For` whose test or iterable references the sealed
  directory, `package_is_absent`, `.exists()`, or `SealedPackageMalformedError`.

Resolve aliases by flagging any module-level assignment whose value names `SEALED_RUN_DIRECTORY`,
other than in the sealed helper itself. Add each of the six shapes above to
`_PLANTED_SKIP_SOURCES`.

### R2-WR-02: Common skip routes are still unbanned; the added `skip_test` is not a real API, and `skipTest` is

**File:** `tests/demo1b_sealed_package.py:72-75, 175-185`

**Issue:** The fix banned `skip_test`, which is not a pytest or unittest name. It left these routes
open, each reproduced to give `[]`:

- `self.skipTest('r')` in a `unittest.TestCase`. The camelCase method is the real API.
- `@unittest.skipIf(True, 'r')` and `@unittest.skipUnless(False, 'r')`. The ban holds only the
  lower-case `skipif`.
- `import pytest as pt; getattr(pt, 'sk' + 'ip')('r')`. `_is_getattr_on_pytest` requires the first
  argument to be the literal name `pytest`.
- `vars(pytest)['sk' + 'ip']('r')` and `pytest.__dict__['sk' + 'ip']('r')`.
- `e = getattr(case, 'Skip' + 'Test')('r'); raise e`. A raise of a plain name not ending in `Skip`
  is not inspected.

**Fix:**

- Add `skipTest`, `skipIf` and `skipUnless` to `_BANNED_SKIP_NAMES`. Drop `skip_test`, or keep it
  only as harmless.
- Resolve `import pytest as X` aliases before the `getattr` check, or ban `getattr`, `vars` and
  `__dict__` on any name bound to the `pytest` or `unittest` modules.
- Plant each route above.

### R2-WR-03: `run_entry_reference_problems` is still bypassed through `sys.modules`, `globals()`, `__globals__` on an allowed attribute, and package `getattr`

**File:** `tests/test_demo1b_live_package_replay.py:1034-1088`

**Issue:** The fix bans the round-1 import routes. It does not cover references to the module
object that is already loaded, and the live-replay file loads it at import time. Each of the
following gives `[]` (reproduced):

- `sys.modules['hayes_verify.' + 'demo1b' + '_run'].main()`
- `globals()['demo1b' + '_run'].main()`. This needs only the import the file already has.
- `demo1b_run.assess.__globals__['ma' + 'in']()`. It goes through the **allowed** attribute
  `assess`: the outer `Attribute` has a value whose `attr` is `assess`, not `demo1b_run`, so it is
  never checked.
- `sys.modules[demo1b_run.assess.__module__].main()`
- `getattr(hayes_verify, 'demo1b' + '_run').main()` and `vars(hayes_verify)['demo1b' + '_run']`
- `pkgutil.resolve_name('hayes_verify.' + 'demo1b' + '_run:main')()`

T-32-83's mitigation is "reading `main` is one step from starting a run". The third route reaches
`main` without naming the module anywhere except through an allowed attribute.

**Fix:**

- Flag any `Attribute` whose base chain is rooted at `demo1b_run` and which has more than one
  attribute step. `demo1b_run.assess.__globals__` is two steps.
- Flag dunder attributes (`__globals__`, `__module__`, `__dict__`, `__code__`) anywhere in the
  file.
- Flag `sys.modules`, `globals()`, `vars(` and `getattr(` whose first argument is `hayes_verify`
  or `demo1b_run`, and `pkgutil.resolve_name`.
- Plant each route above.

### R2-WR-04: The ruling-follow check reads the working-tree checkpoint and does not compare provenance, notes, ruling commit or digest

**File:** `tests/test_demo1b_acceptance_gate_record.py:2378-2408, 2465-2473`

**Issue:**

1. **It reads the working tree, not the committed checkpoint.** The test is named
   `..._follows_the_committed_checkpoint_ruling`, but it compares against `_read_record()`, which is
   the working-tree file. Suppose an uncommitted edit to `32-CHECKPOINT-ACCEPTANCE-GATE.md` (any
   agent can write the provenance sentence the shape tests require) is paired with a record. The
   test is then green. In this repository, `gsd-sdk commit` stages only the target document, so
   the record can be committed while HEAD's checkpoint is still unruled. Today the working tree
   equals HEAD (verified), so this is latent.
2. **It compares only `option_selected_verbatim` and `acceptance_state`.** The following was
   reproduced against a faithful record built from a ruled in-memory checkpoint:
   - every item's `provenance` changed to a different date (`2099-12-31`);
   - `checkpoint.ruling_commit` set to `"0"*40`;
   - `checkpoint.sha256_at_ruling_commit` set to `"0"*64`.

   This gives `acceptance_record_ruling_problems(...) == []` and `acceptance_record_problems(...) == []`.
   Changing an `Other` item's `free_text_notes_verbatim` to `"an invented condition"` also gives `[]`
   from both. A record can therefore carry a ruling date and Other-condition text that the developer
   never gave.

The digest and commit binding is explicitly deferred to 32-09. The notes and provenance comparison
needs no git history, though, and belongs to this fix's stated scope ("each item's verbatim
selection is the checkpoint's own").

**Fix:**

- Compare whole items against the transcription:
  `record["items"] == _built(checkpoint_text)["items"]`. `build_acceptance_record` already copies
  selection, notes, provenance, asked and state from the parse.
- In the committed branch, read the checkpoint from HEAD
  (`git show HEAD:<RECORD_PATH relative>`), or better from `record["checkpoint"]["ruling_commit"]`,
  rather than from the working tree. Rename the test if it stays on the working tree.

### R2-WR-05: The sweep's "acceptance-like" heuristic misses wrapped, nested and case-variant records

**File:** `tests/test_demo1b_acceptance_gate_record.py:1576-1584`

**Issue:** Each of the following gives `committed_acceptance_record_problems(dir) == []`
(reproduced):

- `[<valid ACCEPTED record>]`, because a non-dict top level is skipped silently;
- `{"record_kind": "BUNDLE", "record": <valid ACCEPTED record>}`, because nesting is not inspected;
- a record whose `record_kind` is `demo1_acceptance_record_v2` and whose state key is renamed. The
  substring test is case-sensitive, and the `acceptance_state` key test matches only that exact
  key;
- the same record saved as `DEMO_1_ACCEPTANCE_RECORD.jsonc`, because only `*.json` is globbed.

Each still states in committed text that the package was ACCEPTED.

**Fix:**

- Report any non-dict top-level document in `docs/demo1b/*.json`. No committed document there is a
  list today.
- Walk every dict node (`_dict_node_paths` already exists) and report any node carrying
  `record_kind` matching `(?i)acceptance` or an `acceptance_state` key.
- Glob `*.json*`, or report any file in `docs/demo1b/` whose name contains `ACCEPTANCE_RECORD` but
  is neither the record nor its schema.

## Info

### R2-IN-01: The test name still claims the run entry's paths after WR-07 concedes no comparison

**File:** `tests/demo1b_acceptance_builder.py:256-259`; `tests/test_demo1b_acceptance_packet.py:350`

The comment is now accurate. The test it cites, `test_the_ruled_paths_are_the_run_entrys_acquisition_paths`,
still asserts only literals, so the drift risk from round-1 WR-07 remains. Round 1 offered
"otherwise correct the comment", so the finding is closed. Consider renaming the test to
`..._are_the_four_ruled_literals`, or adding the cross-check to `tests/test_demo1b_run.py`, which
already imports the run entry.

### R2-IN-02: The early-return rule also governs non-test helpers, with a misleading message

**File:** `tests/demo1b_sealed_package.py:202-220`

The rule walks every function in the scanned file, including the replay driver's own helpers. In
`test_demo1b_live_package_replay.py` that includes `replay_run_directory`, which calls
`retained_inventory`. A future guard clause in such a helper would be reported as "early return
... lets the function pass without the package". That is a false positive which pressures single-exit
style in governed code. Scope the rule to `test_*` functions and fixtures (see R2-WR-01).

### R2-IN-03: The RED-OBSERVATIONS entry says "three source files scanned by `skip_site_problems`"

**File:** `.planning/phases/32-demo-1-acceptance-certification/32-RED-OBSERVATIONS.md:36`

Only two real files call `skip_site_problems` on their own source:

- `tests/test_demo1b_live_package_replay.py:1202`
- `tests/test_demo1b_acceptance_packet.py:1454`

The remaining callers apply it to planted or in-memory sources. Correct the count, or name the
third file.

---

_Reviewed: 2026-10-03_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
