---
phase: 62-translation-dispatch-rule-ems-v2-run-records-builder-2-0-3-records-file
reviewed: 2026-11-23T00:00:00Z
depth: standard
files_reviewed: 6
files_reviewed_list:
  - src/hayes_verify/ems_v2_run_records.py
  - tests/test_ems_v2_run_records.py
  - tests/test_ems_v2_run_records_purity.py
  - tests/test_ems_v2_decision_reader_purity.py
  - tests/suite_shards.json
  - docs/ems_v2/ems_v2_run_records_2_0_3.json
findings:
  critical: 0
  warning: 4
  info: 7
  total: 11
status: issues_found
---

# Phase 62: Code Review Report

**Reviewed:** 2026-11-23
**Depth:** standard
**Files Reviewed:** 6
**Status:** issues_found

## Summary

I reviewed the builder, its two new test files, the R62-02 one-line change to the reader's
not-wired gate (diff `f46c390cc9..HEAD`: only line 240 changed), the two R62-01 shard rows (two
consecutive inserts in shard 3, alphabetical), and the staged records file. Both new test files
pass (`22 passed`, run with the `.venv` interpreter under `-p tests.aa4_suite_netblock`). The
in-memory probes were run from a script outside the repository
(`C:/Users/OMack/AppData/Local/Temp/claude/0debfb08ff384206/5cc7d8dd-fec1-4739-b1c0-06fc57b4fd7d/scratchpad/p62/review/probe.py`).

Answers to the focus questions:

- **RESOLVED_APPLICABLE for a non-APPLICABLE decision.** Not reachable on the
  `build_records_bytes` path. `_non_applicable_problems` compares the result exactly, and its
  load-bearing leg disarms only that one rule. The public `translate` does trust whatever
  `DecisionRead` it is given (IN-05).
- **Partial file.** A refused build writes nothing; the bytes are built before the write. The
  write itself is not atomic, though: a truncate-then-write can leave a truncated file if the I/O
  fails partway (WR-03).
- **Wrong blob, commit or path.** The blob is checked against the reader's sidecar-derived
  `authority_blob`, and the reader's DR18 binds that to the content. The commit and the path are
  constants checked against nothing in the input (IN-04).
- **Selection other than the 21.** The builder accepts any non-empty, duplicate-free selection of
  APPLICABLE ids. A subset of one built 733 bytes. Only the tests enforce "exactly the 21", through
  the sha256 pin and the count (IN-03).
- **Vacuous gates.** Two "load-bearing" legs in `test_ems_v2_run_records.py` exercise nothing but
  Python equality (WR-01). Separately, the SC4 claims "no environment" and "only `write_staged`
  touches the filesystem" are not enforced: a planted `Path(...).write_bytes` plus `Path.home()`
  inside `translate` passes every purity, name, sweep and hygiene check (WR-02).
- **Staged-file re-derivation.** This is real. `test_the_staged_records_equal_a_fresh_derivation`
  rebuilds from the vendored inputs through `build_records_bytes`, and it also pins the length and
  the sha256. Only `test_the_serialiser_equals_the_run_service_form` re-serialises the file it
  parsed. That test is acceptable because it cross-checks two other serialisers.

No Critical issue was found.

## Narrative Findings (AI reviewer)

## Warnings

### CR62-WR-01: Two "load-bearing" legs only test Python equality, not any check

**File:** `tests/test_ems_v2_run_records.py:109-113`, `tests/test_ems_v2_run_records.py:130-134`
**Issue:** Each leg mutates a copy and then asserts that the copy differs from the constant:

- `assert hashlib.sha256(bytes(changed)).hexdigest() != STAGED_SHA256`
- `assert other[first]["applicability_rule_citations"] != WANTED_CITATIONS`

Both are true by construction, whatever the builder or the staged file holds. Neither leg runs a
production predicate or the test's own comparison against the mutant, so neither shows that the
check above it can fail. The comments ("The digest is load-bearing", "The citation check is
load-bearing") claim a property that no code supports. This is the vacuous load-bearing-leg pattern
the project's governance rules forbid.
**Fix:** Make each leg run the real comparison against the mutant. For example, factor the
per-record assertions into a `citation_problems(records) -> list[str]` helper and assert
`citation_problems(other) == [first]`. For the digest leg, assert
`rr.build_records_bytes(inputs, APPROVED_CONTROL_IDS) != bytes(changed)`, so the fresh-derivation
comparison itself is shown to reject a one-byte change. Otherwise, delete the two legs and their
comments.

### CR62-WR-02: The SC4 "pure core, only the writer touches the filesystem, no environment" claim is unenforced

**File:** `src/hayes_verify/ems_v2_run_records.py:14-15` (the claim); `tests/test_ems_v2_run_records_purity.py:94-102, 231-232` (the gate); `tests/test_aa4_launcher_purity.py:51-63` (`FORBIDDEN_CALLS`)
**Issue:** The import allowlist admits `pathlib`. `import_closure` flags only the calls in
`FORBIDDEN_CALLS` (`open`, `eval`, `__import__`, ...), and `environment_reach` flags only the
`ENV_NAMES`. So `Path.write_bytes`, `read_bytes`, `unlink`, `mkdir`, `Path.home()`, `Path.cwd()` and
`expanduser()` pass anywhere in the module. A probe inserted
`Path("x.json").write_bytes(b"")` and `Path.home().unlink()` into `translate`. The results were:

- `builder_allowlist_problems == []`
- `environment_reach == []`
- `builder_hygiene_problems == []`
- `sweep_findings` all empty

The module docstring says "Only `write_staged` touches the filesystem", and 62-CONTEXT
(Discretion) says "Only a thin writer touches the filesystem, and no ... environment access happens
anywhere (SC4)". No committed test enforces either statement, so the SC4 mitigation rests on prose.
**Fix:** Add a check, with an in-memory load-bearing leg, that pathlib I/O and environment-reading
attributes occur only inside `write_staged`. For example:

```python
FS_ATTRS = frozenset({"read_bytes", "read_text", "write_bytes", "write_text", "unlink", "mkdir",
                      "rename", "replace", "touch", "rmdir", "home", "cwd", "expanduser",
                      "open", "iterdir", "glob", "rglob", "exists", "stat", "resolve"})
def fs_reach_outside_writer(tree: ast.Module) -> list[str]:
    hits = []
    for top in tree.body:
        if isinstance(top, ast.FunctionDef) and top.name == "write_staged":
            continue
        for node in ast.walk(top):
            if isinstance(node, ast.Attribute) and node.attr in FS_ATTRS:
                hits.append(f"{node.attr}:{node.lineno}")
    return hits
```

Assert that it returns `[]` on the builder. Then show the check can fail by planting
`Path("x").write_bytes(b"")` in `translate`'s text in memory, and assert exactly one hit.

### CR62-WR-03: The staged-file write is not atomic, and no test covers an existing file kept on refusal

**File:** `src/hayes_verify/ems_v2_run_records.py:189-193`; `tests/test_ems_v2_run_records.py:283-293`
**Issue:** `(repo_root / STAGED_PATH).write_bytes(data)` opens the committed staged file with
truncation and then writes it. If the write fails partway (disk full, an interrupted process, an AV
lock on Windows), a truncated `docs/ems_v2/ems_v2_run_records_2_0_3.json` is left. Phase 63 copies
this file over the live records byte for byte. The writer test's refusal leg checks only that a
file which never existed is still absent. It does not show that an existing staged file survives a
refused build unchanged.
**Fix:** Write through a sibling temporary file and rename it. This stays within the pathlib-only
allowlist:

```python
target = repo_root / STAGED_PATH
temporary = target.with_name(target.name + ".tmp")
temporary.write_bytes(data)
temporary.replace(target)
```

In the test, pre-create `refused / rr.STAGED_PATH` holding sentinel bytes. After the refused
`write_staged`, assert that the bytes are unchanged and that no `.tmp` sibling exists.

### CR62-WR-04: R62-02 opens a transitive path around the reader's not-wired gate, and nothing guards the builder itself

**File:** `tests/test_ems_v2_decision_reader_purity.py:240`; `tests/test_ems_v2_run_records_purity.py` (no counterpart)
**Issue:** The reader's Q8 not-wired gate now accepts exactly `[reader, builder]`. It works by a
token search for `ems_v2_decision_reader`. Any `src/hayes_verify` module, including a
`run_service_*` module, could now `import hayes_verify.ems_v2_run_records`, reach the reader
transitively, and still pass that gate, because it never names the reader token. No test asserts
that no other src module names `ems_v2_run_records`. 62-CONTEXT (Integration Points) states
"Phase 62 wires nothing into any `run_service_*` module". In Phase 62 no committed check enforces
this for the builder.
**Fix:** In `test_ems_v2_run_records_purity.py`, add a not-wired test that reuses the token walk,
with the token as a parameter: `files_naming(REPO_ROOT / "src", "ems_v2_run_records") ==
["src/hayes_verify/ems_v2_run_records.py"]`. Give it a `tmp_path` load-bearing leg like
`test_the_not_wired_walk_is_load_bearing`. Phase 63 then widens it under a ruling, as R62-02 did
for the reader.

## Info

### CR62-IN-01: Several refusal branches have no test, and lines 174-185 are unreachable

**File:** `src/hayes_verify/ems_v2_run_records.py:66-67, 80-81, 82-83, 174-185`; `tests/test_ems_v2_run_records.py:260-273`
**Issue:**

- No test exercises "no control id is selected", "more than one decision", or "no control entry"
  on its own. `EMS-CTRL-999` raises both "no decision" and "no control entry", but only the first
  is asserted.
- In `build_records_bytes`, the `parse_problems` branch and the duplicate-control-entry branch
  cannot be reached. `read_decisions` has already parsed the same exact-type, immutable inputs and
  enforced DR16, which requires strictly ascending ids.
- The 62-03 SUMMARY's "each guard can be blinded in memory" evidence for `_selection_problems` and
  `_copied_field_problems` is not a committed test.

**Fix:** Add `translate(read, controls, ())`, a doubled-decision `read._replace(decisions=...)`,
and a `controls` mapping with one approved id deleted, each asserting its named problem. Either
remove the unreachable branches or comment them as defence in depth.

### CR62-IN-02: A reader refusal escapes `build_records_bytes` as a different exception type

**File:** `src/hayes_verify/ems_v2_run_records.py:16, 173`
**Issue:** The docstring says the whole build is refused with every problem listed. In fact a
reader refusal propagates as `DecisionReaderRefusal`, not `RunRecordsRefusal`. The probe
appended one byte to the authority, and DR18 raised `DecisionReaderRefusal`; it is not an instance
of `RunRecordsRefusal`. The behaviour fails closed (both are `ValueError`). However, a Phase 63
caller that catches `RunRecordsRefusal` would not catch it, and no test covers a reader refusal
reaching `write_staged`.
**Fix:** Wrap the call:
`try: read = read_decisions(inputs) except DecisionReaderRefusal as e: raise RunRecordsRefusal(list(e.problems)) from e`.
Alternatively, document both types. Add a writer test that uses tampered authority bytes and
asserts that nothing is written.

### CR62-IN-03: Only the tests enforce "exactly the 21"; the builder accepts any subset and discards order

**File:** `src/hayes_verify/ems_v2_run_records.py:121-125, 189-193`
**Issue:** `build_records_bytes(inputs, APPROVED_CONTROL_IDS[:1])` succeeds (733 bytes).
`write_staged` would write that output over the canonical `STAGED_PATH`. Because of
`sort_keys=True`, the "keyed by id in `control_ids` order" promise in `translate`'s docstring does
not survive into the bytes: a reversed selection gives identical bytes. A superset is impossible
only because the copy has exactly 21 APPLICABLE controls (59 are NOT_YET_DECIDED). This is
acceptable by design, since the ids are a parameter, and the sha256 pin catches drift.
**Fix:** Optionally, have `write_staged` take no `control_ids` and use a module constant checked by
a test against `APPROVED_CONTROL_IDS`. Also correct the docstring to say the file's keys are
sorted.

### CR62-IN-04: The commit and path citations are unverified constants, and the pin-record test is a substring match

**File:** `src/hayes_verify/ems_v2_run_records.py:36-37`; `tests/test_ems_v2_run_records.py:214-216`
**Issue:** `EMS_COMMIT` and `AUTHORITY_PATH_IN_EMS` are cited on every record, but nothing in the
inputs binds them. The only check is that each literal occurs somewhere in
`EMS_2_0_3_PIN_RECORD.md`, which a "superseded" mention would also satisfy.
**Fix:** Match the pin record's specific line (for example
`re.search(rb"^commit\W+1544dc19...$", ..., re.M)`), or parse the sidecar or pin record field that
names the commit.

### CR62-IN-05: `translate` is public and trusts any `DecisionRead` or `controls` pairing

**File:** `src/hayes_verify/ems_v2_run_records.py:121-162`
**Issue:** The probe called `translate` with a `DecisionRead` whose decisions were forged to
`decision_state="NOT_YET_DECIDED"` and `result="APPLICABLE"`. It emitted
`RESOLVED_APPLICABLE` with basis `{NOT_YET_DECIDED, ALWAYS}`, a combination the copy's resolution
table maps to APPLICABILITY_UNRESOLVED. `translate` also does not check that `controls` comes from
the same parse as `read`. The copied fields are accepted as any non-empty str, including LF or `|`.
Only `build_records_bytes` binds these inputs together.
**Fix:** Rename the function to `_translate`, or, in `translate`, refuse any
(decision_state, resolution_condition) pair that does not map to APPLICABLE in
`ems_v2_decision_reader.EXPECTED_RESOLUTION`.

### CR62-IN-06: Gaps in the hygiene predicates (embedded hex, control characters, `EXIT_` names)

**File:** `tests/test_ems_v2_run_records_purity.py:49, 120-124, 127-130, 162-175`
**Issue:** Each of these plants passed `builder_hygiene_problems == []` in memory:

- **Embedded hex.** `HEX40` has no boundaries. A 42-hex literal whose first 40 characters are a
  pinned value is accepted (`rr.EMS_COMMIT + "ab"`).
- **Control characters.** `_ascii_problems` lets through control characters below 0x20, for example
  `\x0b` and `\x0c`. Its `!= "\n"` clause is dead, since LF is below 0x7E.
- **`EXIT_` names.** `_exit_problems` misses module-level `EXIT_` names bound by
  `from json import dumps as EXIT_OK` or inside a top-level `if` block.

**Fix:** Use `(?<![0-9a-f])[0-9a-f]{40,}(?![0-9a-f])` and compare whole runs. Allow only `0x20-0x7E`
plus LF. Walk the module-level `ast.alias` asnames and the nested top-level statements.

### CR62-IN-07: The sweep load-bearing test repeats the reader gate's test verbatim

**File:** `tests/test_ems_v2_run_records_purity.py:266-269`
**Issue:** `test_the_builder_sweeps_see_a_planted_violator` runs `rp.sweep_findings` over
`rp.PLANTED_SWEEPS`. That is exactly the work `test_ems_v2_decision_reader_purity.py:287-289`
already does, and nothing in it is specific to the builder. It is harmless, but it adds no evidence.
**Fix:** Plant each sweep violator into the builder's own text (`_mod_text() + plant`) and assert
that exactly that helper fires. This shows the builder text does not mask the sweep.

---

_Reviewed: 2026-11-23_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
