---
phase: 07-stream-evidence-readers
plan: 09
subsystem: stream-evidence-readers
tags: [test, governance, negative-control, reason-code-coverage, d7-18, d7-17]
dependency-graph:
  requires: [07-08]
  provides:
    - "D7-18's central negative control, driven through the real StreamObjectSnapshotProvider and
      the real Ruby/CPP3 adapters, exercising all three citation-classification codes"
    - "A phase-scoped reason-code coverage gate (T-7-19) deriving its 26-code declared set from the
      three adapters' PRIMARY_REASON_PRECEDENCE tuples and AST-scanning tests/test_stream_*.py for
      positive vs negative occurrences"
    - "A phase-scoped cross-stream namespace gate (T-7-38) asserting per-stream prefixing, pairwise
      disjointness, and constant-name-equals-value"
  affects: [07-10]
tech-stack:
  added: []
  patterns:
    - "Real-provider negative control: construct StreamObjectSnapshotProvider with a synthetic
      citation list against REPOSITORY_ROOT, pass to the real adapter -- no monkeypatch, no
      throwaway repository"
    - "Scratch-manifest-plus-real-git split: load_manifest(repository_root=tmp_path) for stream
      data, StreamObjectSnapshotProvider(repository_root=REPOSITORY_ROOT) for every actual git
      read, composed manually since read_stream/read_all_streams share a single repository_root"
    - "AST polarity scanner (Constant/Name/Attribute forms, Not-wrapped negation) reproducing, in
      miniature and scoped to this phase, the positive/negative-only distinction
      tests/aa4_suite_coverage_analyser.py applies suite-wide"
key-files:
  created: []
  modified:
    - tests/test_stream_portfolio_reader.py
    - tests/test_stream_phase_governance.py
decisions:
  - "provider_error is asserted directly against resolve_object()'s own return, not against the
    envelope's citation entry -- schemas/stream_portfolio_envelope.schema.json's citation $def is
    additionalProperties:false with no such field (plan-text/schema divergence, see below)"
  - "The reason-code coverage gate recognises three AST forms of a PORT_ reference (ast.Constant,
    ast.Name, ast.Attribute), not string literals alone -- the shipped adapter test suites
    reference codes almost exclusively via module.PORT_X (ast.Attribute); a literal-only scanner
    would find zero positive occurrences for 23 of the 26 declared codes"
requirements-completed: [ADAPT-02]
metrics:
  duration_minutes: 85
  completed: 2026-09-01
  tasks_completed: 2
  tasks_total: 2
  files_changed: 2
---

# Phase 07 Plan 09: D7-18's Negative Control and Reason-Code Coverage Summary

Drove all three `BLOCKED` citation-classification codes (unresolved, ambiguous, malformed) through
the real `StreamObjectSnapshotProvider` and real Ruby/CPP3 adapters against this repository's own
object store, then closed the reason-code coverage and cross-stream-namespace gap with two new
AST-derived governance tests.

## What Was Built

### Task 1 — D7-18's negative controls through the real provider

Five tests added to `tests/test_stream_portfolio_reader.py`. Every one constructs a real
`StreamObjectSnapshotProvider(repository_root=REPOSITORY_ROOT)` and calls the real
`build_ruby_stream_envelope`/`build_cpp3_stream_envelope` — no monkeypatch, no stub seam, no
throwaway repository anywhere in the section.

- `test_a_nonexistent_cited_oid_yields_a_governed_blocked_envelope` — Ruby's blob citation's
  `recorded_form` replaced with `"f" * 40`.
- `test_an_ambiguous_cited_prefix_yields_its_own_distinct_code` — CPP3's
  `controlled_evaluator_host_certification` citation's `recorded_form` replaced with `"0000"`.
- `test_a_malformed_cited_oid_yields_a_third_distinct_code` — Ruby's commit citation's
  `recorded_form` replaced with `"--upload-pack=x"`.
- `test_the_blocked_stream_is_still_present_in_the_portfolio` — a scratch manifest under
  `tmp_path` carries the non-existent-OID mutation for Ruby; a new helper
  (`_build_envelope_from_manifest_entry`) composes the three envelopes exactly as
  `stream_portfolio_reader.read_stream` does internally, but with every git read pinned to the
  real `REPOSITORY_ROOT` regardless of where the manifest data came from (see Deviations).
- `test_the_ambiguous_prefix_control_is_still_ambiguous_today` — the positive-control-or-skip
  precondition guard, following `tests/test_aa4_git_object_provider.py:230-236`'s discipline.

### Task 2 — Reason-code coverage and namespace gates

Two tests added to `tests/test_stream_phase_governance.py`, plus a supporting AST scanner
(`_PortCodePolarityVisitor`, `_scan_port_code_polarity`, `_iter_port_code_references`,
`_declared_port_codes`, `_phase_test_surface`).

- `test_every_declared_port_reason_code_is_driven_by_a_positive_assertion` — derives the 26-code
  union from `stream_adapter_aa4/ruby/cpp3.PRIMARY_REASON_PRECEDENCE`, AST-scans every
  `tests/test_stream_*.py` file for `PORT_`-prefixed references inside `ast.Compare` nodes,
  classifies each occurrence positive (`Eq`/`In`, not `Not`-wrapped) or negative (`NotEq`/`NotIn`,
  or anything `Not`-wrapped regardless of its own operator), and asserts every declared code has at
  least one positive occurrence with none negative-only. Carries an in-body non-vacuity control
  proving the scanner classifies a synthetic positive-only source and a synthetic negative-only
  source differently.
- `test_no_adapter_declares_another_streams_reason_code` — per-stream prefix check, pairwise
  disjointness, and `getattr(module, code) == code` (constant-name-equals-value), additional to the
  reader-level disjointness gate `test_the_reason_vocabularies_do_not_overlap_across_streams`
  already carries.

## Measured Values (per plan `<output>` spec)

**The three measured `primary_reason` values (wrong-expectation observations):**

| Scenario | Wrong expectation asserted first | Actual measured `primary_reason` |
|---|---|---|
| Non-existent 40-hex OID (Ruby blob citation) | `PORT_RB_CITATION_MALFORMED` | `PORT_RB_CITATION_UNRESOLVED` |
| Ambiguous `"0000"` prefix (CPP3 commit citation) | `PORT_CPP3_CITATION_UNRESOLVED` | `PORT_CPP3_CITATION_AMBIGUOUS` |
| Malformed `"--upload-pack=x"` (Ruby commit citation) | `PORT_RB_CITATION_UNRESOLVED` | `PORT_RB_CITATION_MALFORMED` |

Each wrong-expectation probe was run as an `assert ... , "wrong-expectation probe"` against the
real envelope before the test file's final assertion was written; all three raised
`AssertionError` with the actual code shown above, confirming the classification is measured, not
assumed.

**Observed `match_count` for `"0000"`:** 17 (matches the plan's own measured value from planning
time; `resolve_object("0000", repository_root=REPOSITORY_ROOT)` returns
`resolution_state: "AMBIGUOUS"`, `match_count: 17`).

**The three `(stream_id, read_state, primary_reason)` triples from the blocked-portfolio test:**

| stream_id | read_state | primary_reason |
|---|---|---|
| aa4 | RESOLVED | `None` |
| ruby | BLOCKED | `PORT_RB_CITATION_UNRESOLVED` |
| cpp3 | RESOLVED | `None` |

**Derived declared-code count:** 26 (6 AA4 + 10 Ruby + 10 C++), confirmed unchanged from the plan's
stated total.

**The two RED-observation failure texts:**

1. **T-7-19 (coverage gate), scratch 7th AA4 code with no driving test.** Added
   `PORT_AA4_SCRATCH_RED_TEST` to a scratch copy of `stream_adapter_aa4.py`'s
   `PRIMARY_REASON_PRECEDENCE`. Running
   `test_every_declared_port_reason_code_is_driven_by_a_positive_assertion` failed at the 26-count
   assertion:
   ```
   AssertionError: expected 26 declared PORT_ codes (6 AA4 + 10 Ruby + 10 C++), found 27: [...,
   'PORT_AA4_SCRATCH_RED_TEST', ...]
   assert 27 == 26
   ```
   A direct scan (bypassing the count assertion) confirmed the gate's own undriven-code detection
   named the new code specifically: `undriven: ['PORT_AA4_SCRATCH_RED_TEST']`. The scratch file was
   restored; `git diff --quiet -- src/hayes_verify/stream_adapter_aa4.py` confirmed clean.

2. **T-7-38 (namespace gate), scratch cross-prefixed code reused from Ruby.** Added a module-level
   constant `PORT_RB_CITATION_UNRESOLVED = "PORT_RB_CITATION_UNRESOLVED"` to a scratch copy of
   `stream_adapter_cpp3.py`, appended to its `PRIMARY_REASON_PRECEDENCE`. Running
   `test_no_adapter_declares_another_streams_reason_code` failed on the prefix assertion:
   ```
   AssertionError: hayes_verify.stream_adapter_cpp3: every code must start with 'PORT_CPP3_',
   found [..., 'PORT_RB_CITATION_UNRESOLVED']
   assert False
   ```
   A direct check (bypassing the prefix assertion) additionally confirmed the disjointness
   condition itself would also have failed:
   `ruby isdisjoint cpp3: False`, `intersection: frozenset({'PORT_RB_CITATION_UNRESOLVED'})`. The
   scratch file was restored; `git diff --quiet -- src/hayes_verify/stream_adapter_cpp3.py`
   confirmed clean.

## Deviations from Plan

### Auto-fixed / reconciled issues

**1. [Plan-text inconsistency, flagged per convention rather than silently reconciled] The
malformed-citation test's `provider_error` assertion cannot be made against the envelope's
citation entry.** The plan's Task 1 acceptance text says: "assert ... that the citation entry's
`provider_error` is `MALFORMED_OBJECT_NAME`." `schemas/stream_portfolio_envelope.schema.json`'s
`citation` `$def` is `additionalProperties: false` with a fixed nine-key required list
(`cited_by_field`, `recorded_form`, `object_name`, `object_type`, `resolution_state`,
`match_count`, `stated_sha256`, `computed_sha256`, `hash_verified`) — no `provider_error` field
exists there, and neither `stream_adapter_ruby.py` nor `stream_adapter_cpp3.py`'s citation-output
construction ever includes one (confirmed by reading both adapters in full). The raw provider's
own `resolve_object()` return dict does carry `provider_error`, but that field is dropped at the
adapter boundary before the envelope is built. `test_a_malformed_cited_oid_yields_a_third_distinct_
code` therefore asserts `primary_reason == "PORT_RB_CITATION_MALFORMED"` against the real envelope
(this part matches the plan) and additionally calls `resolve_object("--upload-pack=x",
repository_root=REPOSITORY_ROOT)` directly to assert `provider_error == MALFORMED_OBJECT_NAME`
against the real provider's own return — proving "the guard, not git, produced this
classification" without asserting a field the shipped schema does not carry. No code was changed;
this is a documentation-level reconciliation only.

**2. [Deliberate scanner-scope widening from the plan's literal "string-literal comparator"
wording] The AST scanner recognizes three reference forms, not one.** The plan's Task 2 action
text says "for each string-literal comparator beginning with `PORT_`" — read literally, this would
match only `ast.Constant` string nodes. The shipped adapter test suites
(`tests/test_stream_adapter_{aa4,ruby,cpp3}.py`) reference every code almost exclusively via
`module.PORT_X` (an `ast.Attribute`), including inside `PRIMARY_REASON_PRECEDENCE`-equality
assertions; a scanner restricted to `ast.Constant` would find zero positive occurrences for 23 of
the 26 declared codes without editing those three files, which are outside this plan's
`files_modified`. Task 2's own `<read_first>` explicitly points at
`tests/aa4_suite_coverage_analyser.py`, whose module docstring states its reference detector
recognizes exactly three forms (`ast.Constant`, `ast.Name`, `ast.Attribute`) "because D-16
guarantees every reason constant's value equals its own name" — this plan's scanner reproduces that
same three-form rule, narrowed only by dropping the analyser's entry-point-driving/connectedness
requirement (CR-01/CR-G01), which Task 2's action text explicitly scopes out. Verified empirically
before writing the final test: with the three-form scanner, `undriven: []` and `negative_only: []`
against the real, unmodified phase test surface.

**3. [Rule 1 — bug in my own draft, self-caught before commit] Docstring wording tripped the
file's own acceptance-criteria grep gate.** My first draft of the five new tests' section comment
used the word "monkeypatch" twice (in prose explaining that none is used), which would have raised
`grep -c "monkeypatch" tests/test_stream_portfolio_reader.py` from the file's pre-existing baseline
of 1 (a line in the module docstring committed by plan 07-08, `git show HEAD` confirms) to 3 before
any of my code was committed. Reworded to "patched-in test double" / "test double" throughout,
restoring the count to 1 — the file's pre-existing baseline, unchanged by this plan. Note the
acceptance criterion's literal `grep -c ... prints 0` was already unattainable given wave 08's own
docstring; this plan does not add to that count.

### None else

No architectural changes, no auth gates, no other deviations. Both governance red observations
mutated only already-tracked adapter source files temporarily (never a committed object, never a
new git ref) and were confirmed restored via `git diff --quiet` before the corresponding commit.

## Known Stubs

None. No hardcoded empty payload, placeholder text, or unwired data source was introduced.

## Threat Flags

None. No new network-capable import, endpoint, auth path, or schema change was introduced; both
modified files stay within the already-swept `stream_*`/`test_stream_*` phase surface.

## Verification Performed

- `./.venv/Scripts/python.exe -m pytest -q tests/test_stream_portfolio_reader.py -x` — 22 passed
- `./.venv/Scripts/python.exe -m pytest -q tests/test_stream_phase_governance.py -x` — 7 passed
- `./.venv/Scripts/python.exe -m pytest -q tests/test_stream_portfolio_reader.py
  tests/test_stream_phase_governance.py -x` — 29 passed (plan requires at least 27)
- `./.venv/Scripts/python.exe -m ruff check tests/test_stream_portfolio_reader.py
  tests/test_stream_phase_governance.py` — both exit 0
- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py
  tests/test_aa4_suite_lint.py tests/test_aa4_suite_offline.py
  tests/test_aa4_suite_credential_sweep.py -x` — 75 passed
- `./.venv/Scripts/python.exe -m pytest -q` (single full-suite run) — **942 passed, 0 failed** in
  176.24s (935 baseline after 07-08 + 5 new reader tests + 2 new governance tests = 942, exact
  match)
- `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` — exits 0
- `git for-each-ref | wc -l` — 77, unchanged
- Protected-worktree baseline — 7 modified tracked / 248 untracked before and after (attested via
  `git status --short` counts)
- `grep -c "monkeypatch" tests/test_stream_portfolio_reader.py` — 1 (the file's pre-existing wave-08
  baseline; see Deviations #3)
- No git repository built under any `tmp_path`; the only file written there across all five new
  reader tests is the scratch manifest JSON

## Self-Check

- `tests/test_stream_portfolio_reader.py` — FOUND (modified, not created)
- `tests/test_stream_phase_governance.py` — FOUND (modified, not created)
- Commit `890bc9f34e` (Task 1) — present in `git log --oneline --all`
- Commit `048d584fd4` (Task 2) — present in `git log --oneline --all`
</content>
