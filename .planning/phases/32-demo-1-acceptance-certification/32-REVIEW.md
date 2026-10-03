---
phase: 32-demo-1-acceptance-certification
reviewed: 2026-10-03T17:57:10Z
depth: deep
files_reviewed: 10
files_reviewed_list:
  - tests/demo1b_sealed_package.py
  - tests/test_demo1b_live_package_replay.py
  - tests/demo1b_acceptance_builder.py
  - tests/test_demo1b_acceptance_packet.py
  - tests/test_demo1b_acceptance_gate_record.py
  - tests/test_demo1b_consumption_record.py
  - tests/test_demo1b_phase30_governance.py
  - docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.schema.json
  - docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.schema.json
  - docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.schema.json
findings:
  critical: 1
  warning: 10
  info: 6
  total: 17
status: issues_found
---

# Phase 32: Code Review Report

**Reviewed:** 2026-10-03T17:57:10Z
**Depth:** deep
**Files Reviewed:** 10
**Status:** issues_found

## Summary

Deep review of the Phase 32 governed test code: the sealed-package helper and its AST checks, the
replay driver and record, the packet builder, sweeps and renderer, the acceptance-gate record
tests, the acceptance-record derivation and schema, and the two Phase 30/31 governance edits.

Most of it holds up. Several things were traced and found sound:

- `acceptance_state_of` reads only the ACCEPTANCE selection.
- `phase_may_close` is exact.
- `build_acceptance_record` cannot produce ACCEPTED from limb rulings, from a duplicated
  ACCEPTANCE heading (`_item_sections` drops it, giving NOT_RULED), from a greedy two-label
  selection line (raises), or from "Other" with "Meets" typed in its notes.
- The record schema's four-branch `oneOf` ties `acceptance_state` to item 3's state.
- The packet schema anchors every non-disclosure string.
- The rebuild and body-sweep tests compare digests only, so a failure prints no content.
- The Phase 31 `_RUN_BINDING_TEST_MODULES` addition is correct and tightens rule (r).
- The five Phase 30 helper-import rows match each file's actual sibling imports.

The single Critical is structural. No always-on check binds a committed acceptance record to the
developer's ruling. The schema, and the sweep over `docs/demo1b/*.json`, both accept a fabricated
ACCEPTED record while the checkpoint is unruled. The binding test is planned for 32-09 but does not
exist in the tree.

The warnings are mostly fail-open blind spots in the AST and schema guards. Each claims a
property that a short, concrete input defeats; every one below was reproduced with
`./.venv/Scripts/python.exe` against the real functions, from scratch scripts outside the repo.

## Narrative Findings (AI reviewer)

## Critical Issues

### CR-01: An ACCEPTED acceptance record with no ruling behind it passes every acceptance-record test

**File:** `tests/test_demo1b_acceptance_gate_record.py:1565-1578, 1985-2014`; `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.schema.json:104-126`

**Issue:** ACCEPT-03 requires that a sealed package is never recorded as accepted without the
developer's verbatim ruling. Today the only checks applied to a committed record are:

- `committed_acceptance_record_problems`, which validates the schema only;
- the schema, which checks `checkpoint.ruling_commit` and `sha256_at_ruling_commit` by pattern
  only.

Nothing checks that the ruling commit exists or touched the checkpoint, that the digest equals the
checkpoint blob at that commit, or that `items` equal `ruled_selection` of that blob. The test file
itself proves the hole: it writes `_valid_record("Meets")` (ruling commit `"4"*40`, digest
`"5"*64`) to a directory and asserts `committed_acceptance_record_problems(...) == []`.

The sweep has three more fail-open paths:

- it skips any file that does not parse (`except ValueError: continue`);
- it skips any file whose `record_kind` differs from the exact constant;
- `UnicodeDecodeError` is a `ValueError`, so a mis-encoded record is skipped too.

**Reproduced:** the committed checkpoint is unruled (`ruled_selection` is
`{'ACCOUNTED': None, 'TRACEABLE': None, 'ACCEPTANCE': None}`). Writing
`g._canonical_text(g._valid_record("Meets"))` as `DEMO_1_ACCEPTANCE_RECORD.json` gives
`committed_acceptance_record_problems(dir) == []`. The same happens with a trailing `,` appended,
and with `record_kind` set to `"DEMO1_ACCEPTANCE_RECORD_V2"` and `acceptance_state` set to
`ACCEPTED`. Placed at `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json`, such a record passes every test
in this file.

32-09-PLAN Task 1 plans the missing binding as
`test_the_acceptance_record_binds_to_the_ruling_commit_the_packet_and_the_replay_record`
(T-32-68). Until it exists, the structural claim ACCEPT-03 rests on is not enforced.

**Fix:** add the 32-09 binding test before, or in the same commit as, any acceptance record. Close
the sweep's own fail-opens now:

```python
for path in sorted(directory.glob("*.json")):
    raw = path.read_bytes()
    try:
        document = json.loads(raw.decode("utf-8"))
    except ValueError:
        if b"DEMO1_ACCEPTANCE" in raw or path.name == ACCEPTANCE_RECORD_PATH.name:
            problems.append(f"{path.name}: unparseable acceptance record")
        continue
    kind = document.get("record_kind") if isinstance(document, dict) else None
    if path.name == ACCEPTANCE_RECORD_PATH.name or (
        isinstance(kind, str) and "ACCEPTANCE_RECORD" in kind
    ):
        problems.extend(f"{path.name}: {p}" for p in acceptance_record_problems(document))
```

The binding test should then require the committed bytes to equal
`canonical_json(build_acceptance_record(<blob at ruling_commit>, ...))`, as 32-09 plans.

## Warnings

### WR-01: `skip_site_problems` misses every skip route except the named pytest spellings, and misses an early `return`

**File:** `tests/demo1b_sealed_package.py:172-209`

**Issue:** The docstring says a skip is admitted "in exactly one form" (D32-01: "It never passes
without the package"). The check bans only the names `skip`, `skipif`, `importorskip`, `xfail` and
`pytestmark`.

**Reproduced (each gives `[]`):**

- `raise unittest.SkipTest('r')`
- `from _pytest.outcomes import Skipped; raise Skipped('r')`
- `getattr(pytest, 'sk' + 'ip')('r')`
- `if not sealed.SEALED_RUN_DIRECTORY.exists(): return`

The last one is a plain early return: the test passes without the package, which is the exact
failure D32-01 forbids. The check does not see it.

**Fix:**

- Ban `SkipTest`, `Skipped`, `skip_test` and `getattr(pytest, ...)` with a folded-constant
  argument.
- In each function that references `SEALED_RUN_DIRECTORY` or a sealed reader, flag any `return`
  that precedes the first reader call and is not the sanctioned guard.

### WR-02: `run_entry_reference_problems` (T-32-83) is bypassed by an import alias, a dotted import or importlib

**File:** `tests/test_demo1b_live_package_replay.py:980-1011`

**Issue:** The check matches only `Attribute(value=Name("demo1b_run"))` and only `ImportFrom`
modules ending in `demo1b_run`.

**Reproduced (each gives `[]`):**

- `from hayes_verify import demo1b_run as entry\nentry.main()`
- `import hayes_verify.demo1b_run\nhayes_verify.demo1b_run.main()`
- `importlib.import_module('hayes_verify.' + 'demo1b' + '_run').main()`

The mitigation it is named for, "reading `main` is one step from starting a run", is therefore not
enforced.

**Fix:**

- Flag any `alias` whose name is `demo1b_run` and that carries an `asname`.
- Flag any `ast.Import` of `hayes_verify.demo1b_run`.
- Flag any `Attribute` chain whose dotted text contains `demo1b_run.` followed by an attribute
  outside `RUN_ENTRY_ALLOWED_ATTRIBUTES`.
- Flag any call to `import_module` or `__import__`.

### WR-03: The leak-scope rules miss the common output routes and the fragment idiom this phase uses itself

**File:** `tests/demo1b_sealed_package.py:223-449`

**Issue:** T-32-76 accepts that the check is structural. These gaps, though, defeat its stated
rules with ordinary code, not exotic code.

**Reproduced (each gives `[]` with `governed_functions=None`):**

- **L1:** `logging.warning(x)`, `sys.stdout.write(x)` and `warnings.warn(x)` are not output
  routes to the check. Neither is `e = ValueError(x); raise e`, because a raise of a Name is not
  inspected.
- **L3:** `json.load(h)` is not in `_LOADER_NAMES`. Neither is a key read through `body.get('k')`
  outside the wrapper, nor a tuple-unpacked parse (`a, b = json.loads(p), 1`) followed by `a['k']`.
- **L2c:** `root / 'evidence' / ('demo1a' + '_runs')` is not seen. The helper already has
  `_folded_constant` but uses it only for `getattr`. Lines 137-138 of the replay test use exactly
  this fragment idiom (P32-H14) to keep needles out of planted sources, so it is a known way
  around the check.
- **L2a:** a local function named after a reader, for example `def retained_inventory(d):
  print((d/'package.json').read_bytes())`, satisfies the exemption whenever `governed_functions`
  does not name it. With `governed_functions=frozenset({"f"})` this gives `[]`. The exemption
  trusts the callee's last name only.

**Fix:**

- Fold `+` constants in L2c (`_folded_constant(node)`).
- Add `load` to the loaders and treat `.get(` on a parsed name like a subscript.
- Treat `logging.*`, `warnings.warn`, `*.write` and `raise <Name>` as L1 routes.
- Require the L2a reader to resolve to the sealed helper or the builder: either an `Attribute`
  on the `sealed`/`builder` module alias, or a `def` that is itself in the governed set.

### WR-04: The replay record schema does not tie a digest pair to its equality flag

**File:** `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.schema.json:27, 79-81, 100-106`; `tests/test_demo1b_live_package_replay.py:1198-1246, 1392-1407`

**Issue:**

- `package_bytes_equal` is `const: true`, but `sealed_package_sha256` and
  `replayed_package_sha256` are independent `pattern`s. The same holds for every artifact's
  `json_bytes_equal` and `body_bytes_equal` against their digest pairs.
- No always-on test checks `output.sealed_package_sha256 == SEALED_PACKAGE_SHA256`, or that the
  two halves of any pair are equal.
- `test_the_replay_record_is_pinned_to_the_printed_report` checks only that `output_sha256` hashes
  the record's own `output`, so it is self-consistency.
- `pytest_summary_line`'s pattern `^[0-9]+ passed` is unanchored at the end; only the test's
  `_SUMMARY_LINE_RE.fullmatch` refuses trailing text.

As a result, on a tree without the package (D32-04: "the committed digest record is what survives
its loss"), a record that says `package_bytes_equal: true` with differing digests passes the
schema and every always-on test. Today the packet's `replay_record.sha256` pins the record's bytes
transitively, so a later edit would be caught. The schema constraints themselves carry no weight
on this point.

**Fix:** add an always-on test:

```python
out = _load_record()["output"]
assert out["sealed_package_sha256"] == sealed.SEALED_PACKAGE_SHA256 == out["replayed_package_sha256"]
for a in out["artifacts"]:
    assert a["sealed_json_sha256"] == a["replayed_json_sha256"]
    assert a["sealed_body_sha256"] == a["replayed_body_sha256"]
assert [a["artifact_id"] for a in out["artifacts"]] == [f"RESP-{i:04d}" for i in range(1, 13)]
```

Also anchor `pytest_summary_line` with `$`, and `const` the sealed digest in the schema.

### WR-05: The "tightly constrained string" guard accepts `^.*$` and unanchored patterns

**File:** `tests/test_demo1b_acceptance_packet.py:1040-1076, 1125-1146`

**Issue:** `_unconstrained_string_pointers` counts any `pattern` as a constraint.
`_letter_class_problems` inspects only bracket classes and skips every escape, so `.`, `\w` and
`\S` pass. jsonschema applies `pattern` with `re.search`, so an unanchored pattern admits any
string containing a match.

**Reproduced:**

- Setting `subject.run_id` to `{"type":"string","pattern":"^.*$"}` passes both helpers.
- Setting it to `"[0-9a-f]{8}"` also passes both, and that pattern admits
  `"README excerpt deadbeef more text"`.

Every pattern in the current schema is anchored. The guard is what would let a future widening
through.

**Fix:**

- Require every pattern to start with `^` and end with `$`.
- Reject `.`, `\w`, `\W`, `\S`, `\s` and `\D` outside a class.
- Optionally match with `\Z` semantics, since `$` admits a trailing `\n` (see IN-02).

### WR-06: A disclosure source may cite any file on disk, including the gitignored sealed package, or a path with `..`

**File:** `tests/test_demo1b_acceptance_packet.py:603-629, 704`

**Issue:** `_disclosure_problems` and the test accept any `source["path"]` for which
`(root / path).is_file()` holds. The only free-text subtree of the packet is the disclosures, which
are excluded from the string-constraint guard. That subtree can therefore cite and quote (verbatim,
checked) from `evidence/demo1a_runs/.../retained_responses/RESP-nnnn.body`.

The body sweep catches a quote only if it is 32 characters or longer, and only when the package is
present. A shorter quote from a retained body becomes committed text.

**Reproduced:** setting a source path to `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json`
gives `_disclosure_problems(...) == []`.

**Fix:** require every cited path to be tracked (`git ls-files --error-unmatch`, or
`blob_at_commit(HEAD, path)` not None), to stay under the repository root after `resolve()`, and to
lie outside `evidence/`.

### WR-07: The builder says a test pins `RULED_ACQUISITION_PATHS` to the run entry's constant; none does

**File:** `tests/demo1b_acceptance_builder.py:256-263`; `tests/test_demo1b_acceptance_packet.py:350-359`

**Issue:** The comment reads "equal to the run entry's `REPOSITORY_ACQUISITION_PATHS` (a test pins
the equality)". The test compares against a literal tuple instead, and its own comment says the run
module is deliberately not imported.

If `demo1b_run.REPOSITORY_ACQUISITION_PATHS` changes, the packet's ruled-path rows (D32-09) silently
stop being the paths the run was given.

**Fix:** `test_demo1b_live_package_replay.py` already imports `demo1b_run`. Add
`assert builder.RULED_ACQUISITION_PATHS == demo1b_run.REPOSITORY_ACQUISITION_PATHS` there. That file
cannot import the builder's sibling under the binding-reach rules, so compare against a shared
literal in both places, or add the assertion to `test_demo1b_run.py`. Otherwise correct the comment.

### WR-08: The retained-set identity of D32-03 is anchored only to itself

**File:** `tests/test_demo1b_live_package_replay.py:535-648`

**Issue:** The replay compares each re-retained file against `sealed.retained_inventory(source)`,
read from the same directory at replay time. `RetainedResponseReplay` checks each body against its
own `.json` `body_sha256`. Neither is pinned to anything the run printed: 31-06 recorded only the
package sha256.

Suppose a `.json`/`.body` pair is changed consistently, for a response whose content does not
reach `package.json` (for example, a commit or tree body field the package does not carry). The
replay then reproduces that tampered pair byte for byte, and `identity_holds` is True.

The committed replay record now freezes the 12 digests going forward. The window between the run
and the recording is not covered, and the record's claim "all 24 retained files byte for byte"
proves reproduction of the set present, not of the set the run retained.

**Fix:** state this in `what_this_does_not_prove` or the ONE_COPY or REPLAY_INJECTED_INPUTS
disclosure. Also cross-check every `evidence_records[].content_sha256` in the sealed package against
the bodies it was derived from, so the package-bound subset is anchored by the pinned package
sha256.

### WR-09: The "no source changed" check misses the working tree and inputs outside three prefixes

**File:** `tests/test_demo1b_live_package_replay.py:1286-1291, 1410-1429`

**Issue:** `governed_paths_changed` diffs commit `hayes_commit` against commit `measured_at_head`
for `src/`, `schemas/` and `tests/fixtures/demo1b/` only. The certifying replay imports `src/` from
the working tree, and this worktree is documented to carry uncommitted modified tracked paths.
Nothing recorded or tested shows that `src/` was clean at measurement. `pyproject.toml` and
`registry/` are also outside the governed set.

**Fix:**

- Record `git diff --quiet HEAD -- src schemas tests/fixtures/demo1b` (exit 0) as a field of the
  replay record, and have the certifying test assert it before replaying.
- Widen `_GOVERNED_PREFIXES` to cover every path the run reads at import time.

### WR-10: The review packet carries per-status row tallies although D32-10 rules out any summary

**File:** `tests/test_demo1b_acceptance_gate_record.py:480-485, 520-523` (expected figure lines); `.planning/phases/32-demo-1-acceptance-certification/32-ACCEPTANCE-REVIEW-PACKET.md:104-107`

**Issue:** `expected_review_figure_lines` makes the review packet state "per-control rows EQUAL:
`84`", "NOT_CARRIED_BY_THE_PACKAGE: `42`", "run-level rows EQUAL: `7`" and so on. These lines are
derived and the test enforces them.

D32-10 says the comparison has "no summary verdict". The builder's own docstring says "There is no
summary verdict and no tally anywhere in the output". D32-08 part 3 confines numbers to per-state
counts and listed totals.

A count of EQUAL rows, shown at the acceptance gate, works as a match tally. The sentence "A count
is not a verdict." does not change that. 32-10-PLAN planned it, so this is a drift from the ruled
decision text rather than an executor deviation.

**Fix:** do not change it by agent. Put the question to the developer: keep it as presented, or
drop the status-count lines and keep only the per-control status lines. Either way, record the
ruling.

## Info

### IN-01: `identity_holds` ignores the netblock, the clock count and the HEAD injection

**File:** `tests/test_demo1b_live_package_replay.py:426-443`

`identity_holds` returns True for a report with `netblock_installed: False`,
`clock_readings_consumed: 0` and `injected_inputs.head_injected: False` (reproduced). The
certifying test and the record schema assert these separately, so nothing fails open today. The
predicate's name and docstring claim more than it checks. Add the three conjuncts.

### IN-02: Every `^...$` schema pattern admits a trailing newline

**File:** all three schemas

jsonschema uses Python `re.search`, where `$` matches before a final `\n`. `"a"*64 + "\n"`
validates against `^[0-9a-f]{64}$` (reproduced). The builder produces no such value. Use `\Z`, or
add `maxLength`, where exact length matters.

### IN-03: The body sweep cannot see a slice shorter than 32 characters or a re-wrapped one

**File:** `tests/demo1b_acceptance_builder.py:1185-1291`

`BODY_SWEEP_WINDOW = 32` is the design, and the planted test proves the 31-character miss. A short
excerpt, or lines joined with different whitespace or case, escapes the sweep. Make sure the
packet's disclosures and the threat register name this limit. Today it is guarded only by the
schema closure, which excludes disclosures (WR-06).

### IN-04: `row_state` uses Python `==`, so `0 == False` and `1 == 1.0` compare EQUAL

**File:** `tests/demo1b_acceptance_builder.py:121-134`

`replay_run_directory`'s `differing_pointers` checks `type(left) is type(right)`; `row_state` does
not. The packet schema's row patterns refuse `false` or `1.0` in the rendered text, so the
committed packet is safe. The two comparison rules are inconsistent, though. Compare with
`canonical_text(predicted) == canonical_text(observed)` for `EQUALS`.

### IN-05: A killed replay leaves private content in `%TEMP%`, and the leftover test then fails for every later session

**File:** `tests/test_demo1b_live_package_replay.py:569-571, 914-922`

`TemporaryDirectory(ignore_cleanup_errors=True)` holds re-retained bodies. If the process is killed
(the executor watchdog kills at 600 s), the directory survives outside every sweep. After that,
`test_the_replay_output_root_is_outside_the_repository_and_leaves_nothing_behind` fails until
someone removes it. That is fail-closed, but name the cleanup path in the disclosure or the runbook.

### IN-06: The sealed helper's docstring says "three pure source checks" and lists two

**File:** `tests/demo1b_sealed_package.py:6-13`

The list holds only `skip_site_problems` and `leak_scope_problems`. Correct the count.

---

_Reviewed: 2026-10-03T17:57:10Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
