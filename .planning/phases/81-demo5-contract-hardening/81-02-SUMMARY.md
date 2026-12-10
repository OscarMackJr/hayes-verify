---
phase: 81-demo5-contract-hardening
plan: 02
subsystem: demo5-labels
tags: [demo5, labels, CLD5-02, IN-01, IN-05, GI-06, GI-05, D81-02, D81-06, D81-08, R81-P2, R81-E2]
requires: [81-01]
provides:
  - "demo5_labels.content_digest(record) -> str (D81-08, consumed by 81-03 CR77-IN-02)"
  - "IN-01 materialised-manifest binding of the retained index (ORIGIN_RETAINED_NOT_BOUND)"
  - "IN-05/GI-06 whole control-id match"
  - "GI-05 non-fetched cited-digest refusal (ORIGIN_RECORD_UNKNOWN)"
affects: [81-03]
key-files:
  created: []
  modified:
    - src/hayes_verify/demo5_labels.py
    - tests/test_demo5_labels.py
decisions:
  - "Agent pick (not a ruling): IN-01 binds by fixture_run.fixture_corpus_sha256(materialised), computed once and reused by the package-binding comparison; key read with .get"
  - "Agent pick (not a ruling): GI-05 compares only entries with a base record; supplied entries and the retained-set derivation are not compared"
metrics:
  completed: 2026-12-09
  tasks: 3
  files: 2
---

# Phase 81 Plan 02: Labels contract hardening (CLD5-02) Summary

The retained index is now bound by its materialised-manifest digest (IN-01, `ORIGIN_RETAINED_NOT_BOUND`). Control ids
are matched whole with `\bEMS-CTRL-[0-9]{3}\b` (IN-05/GI-06). A non-fetched cited digest that differs from its base
record's digest is refused `ORIGIN_RECORD_UNKNOWN` (GI-05, R81-P2). The public `content_digest(record)` is the single
digest formula (D81-08). Every new rule has an in-memory load-bearing leg. The D81-06 early pin probe passed on the
real run: `1 passed`, with the pin unmoved.

## Commits

| Task | Commit | Subject |
|---|---|---|
| 1 | 29733a0cb2 | fix(81-02): bind the retained index by its materialised digest; whole control ids (IN-01, IN-05, GI-06; D81-02) |
| 2 | 680295421f | fix(81-02): content_digest; a non-fetched cited digest must equal its base (GI-05; D81-02, D81-08, R81-P2) |
| 3 | (this commit) | docs(81-02): summary |

BASE is `1882fd23c2970a945b8726226713cf7ea17e85de`, and the plan sha256 `4e4108cb...1232` was verified before any edit.

## Rulings applied (verbatim)

- **D81-02:** Every other new refusal reuses a code that already means the same thing: IN-04: a retained set given for
  a non-SEALED run → `READ_RECORDS_NOT_BOUND`; IN-01: a retained index for another materialised manifest →
  `ORIGIN_RETAINED_NOT_BOUND`; GI-05: a non-fetched cited digest that differs from the base record's digest →
  `ORIGIN_RECORD_UNKNOWN`.
- **D81-06:** The pin test is `tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256`. It
  runs: in the last plan's verify set, as R80-40 ruled; once more, at the end of the labels plan (81-02), as an early
  probe, so that a GI-05/IN-01 trip surfaces in the plan that caused it. The probe adds to R80-40 and does not change
  it. It is the D78-10 exclusion that is overridden, and only for that one test in those two places.
- **D81-08:** (excerpt) 81-02: labels (CLD5-02). IN-01, IN-05/GI-06 and GI-05. It also creates the public
  `content_digest(record)` in `demo5_labels.py` that CR77-IN-02 needs, and runs the early pin probe (D81-06).
- **R81-P2:** Selection "Refuse; amend the leg (Recommended)". The `nulled` leg now expects a refusal with code
  ORIGIN_RECORD_UNKNOWN; its comment and the labels docstring are updated; R76-P3 is superseded for that one leg only.
- **R81-E2:** Selection "Amend Plant 1 inputs (Recommended)". This is applied as the deviation below.

## Agent picks (not rulings)

- **IN-01 digest:** agent pick (not a ruling). It is `fixture_run.fixture_corpus_sha256(materialised)`, computed once
  in `_retained_origins` and reused by the package-binding comparison. The key is read with `.get`, so a missing key
  reads as not bound. The fixture indexes' recorded value equals this digest; the unplanted retained and partial runs
  pass.
- **GI-05 scope:** agent pick (not a ruling). Only entries with a base record are compared (`base_records.get(id)`).
  Supplied entries (EV-0016, EV-0021, EV-0022, EV-0023) and the retained-set derivation are not compared.
- **Refusal details:** agent pick (not a ruling). They name the record id only, never a digest or a path. The tests
  assert that neither digest appears in the message.
- **`\b` with `[0-9]`:** agent pick (not a ruling). A following non-ASCII digit breaks the boundary, and non-ASCII
  digits never form an id.

## Pre-registered vs observed

| Figure | Pre-registered | Observed |
|---|---|---|
| Labels collected after Task 1 | 28 | 28 (RED run: `3 failed, 25 passed`) |
| Labels collected after Task 2 | 30 | 30 (RED run: `3 failed, 27 passed`) |
| Task 1 verify | `36 passed` | `36 passed in 14.01s`, exit 0 |
| Task 2 verify | `45 passed` | `45 passed in 19.80s`, exit 0 |
| Plan verify set | `112 passed` | `112 passed in 135.40s (0:02:15)`, exit 0 |
| Probe | `1 passed`; 6f4cffb1..., 68269 B | `1 passed in 1.29s`, exit 0, no skip; the test asserts `result.sha256 == EXPECTED_RENDER_SHA256` (`6f4cffb19df3c54375b445b7d11948842bd829c4e5ee1f9812d1c30918cf9b16`) and `result.byte_size == EXPECTED_RENDER_BYTES` (68269) |
| Closure tops | unchanged, no import | closure one-liner `[]`; no `import`/`from` line in the labels diff |
| Supplied ids | EV-0016, -0021, -0022, -0023 | consistent: the unplanted plain and retained runs pass GI-05 |
| Index key | `materialised_manifest_sha256` | confirmed at run_service_retained.py:115, :399 |
| Porcelain | 266 | 266 after each commit |

## RED evidence and in-memory flips

- **Task 1 RED** (`3 failed, 25 passed`):
  - `test_a_retained_index_for_another_materialised_manifest_is_refused`: `Failed: DID NOT RAISE <class
    'hayes_verify.demo5_labels.LabelRefused'>`.
  - `test_the_materialised_manifest_binding_is_load_bearing`: `Failed: DID NOT RAISE` at the first `_code_of`. This
    is a real assertion, reached before the monkeypatch.
  - `test_a_control_id_prefix_is_not_a_match`: `AssertionError: EMS-CTRL-0301` /
    `assert [] == ['label omits...EMS-CTRL-030']`.
- **Task 2 RED** (`3 failed, 27 passed`): each of `test_the_phase_75_origin_rule_contrast` (the amended `nulled` leg),
  `test_a_non_fetched_cited_digest_that_differs_from_the_base_is_refused` and
  `test_the_non_fetched_digest_rule_is_load_bearing` failed with `Failed: DID NOT RAISE <class
  'hayes_verify.demo5_labels.LabelRefused'>`.
- **Flips** (all green in the verify runs, all in memory through the `monkeypatch` def parameter):
  - With `_index_names_the_materialised_manifest` replaced by a stand-in returning True, the plant returns the
    unplanted origins. After `undo()`, it is refused `ORIGIN_RETAINED_NOT_BOUND` again.
  - With `_CONTROL_ID_PATTERN` set to the BASE `r"EMS-CTRL-\d{3}"`, the `0301` plant reports `[]`. After `undo()`, it
    reports the omission again.
  - With `_non_fetched_digest_differs` replaced by a stand-in returning False, the plain plant returns origins, with
    EMS-CTRL-033 `synthetic fixture`. After `undo()`, it is refused `ORIGIN_RECORD_UNKNOWN` again.

## Governance

- The Task 3 one-liners printed: `[]`, then `GOV_DIFF=0`.
- `git diff --name-status 1882fd23c2 HEAD -- src tests docs scripts` lists exactly `M src/hayes_verify/demo5_labels.py`
  and `M tests/test_demo5_labels.py`.
- `tests/test_demo5_real_render.py` is unchanged; its pins are unedited.
- Ruff on the two files: `All checks passed!`. Line-length test: pass.
- The Task 2 removed-line audit (`git diff -U0 BASE -- tests/test_demo5_labels.py`, `-` lines) shows only:
  - the R81-E2 Plant 1 call line;
  - the R76-P3 comment's last line;
  - the `nulled = ...` line;
  - its two loop lines.

  No `digest_only` or `flipped` line was removed.
- The `content_digest` grep printed `1`, and the formula grep (non-comment) printed `1`. R81-P2 citations: test 3, src 2.
- STATE.md, ROADMAP.md and REQUIREMENTS.md are untouched. No tracking helper was called and no requirement was ticked.

## Deviations from Plan

**1. [Ruling R81-E2] Plant 1 of `test_a_retained_set_disagreement_is_refused` also rebinds the index (Task 1, 29733a0cb2)**
- **Reason:** IN-01 runs right after the package-binding comparison. Without this change, Plant 1, which rebinds only
  the package, would be refused NOT_BOUND instead of DISAGREES. The developer selected "Amend Plant 1 inputs
  (Recommended)".
- **Before** (BASE :677):
  ```python
      code = _code_of(labels.evidence_origins, bound, manifest, fixture_manifest, (planted, index))
  ```
- **After:**
  ```python
      # R81-E2: the index's materialised digest follows the plant too (IN-01, plan 81-02).
      rebound = copy.deepcopy(index)
      rebound["materialised_manifest_sha256"] = fixture_run.fixture_corpus_sha256(planted)
      code = _code_of(labels.evidence_origins, bound, manifest, fixture_manifest, (planted, rebound))
  ```
- **Effect on acceptance:** the asserted code is still `"ORIGIN_RETAINED_DISAGREES"`, and Plant 2 is unchanged.
  Because of this ruled edit, Task 1's `removed=0` acceptance read `removed=1`; that one line is the line above.

**2. [Process] The Task 1 test block was appended with a quoted bash heredoc, not the Edit tool**
- **Rule broken:** the dispatch rule "write source with the Write/Edit tools, never with a heredoc".
- **What was checked:**
  - The append parsed correctly (`'EOF'`, no expansion), and the file stays LF-only (0 CRLF).
  - The RED run collected the expected 28 tests.
  - Ruff and the line-length test pass.
- **Task 2:** all test text was written with the Edit tool.
- **Disclosure:** this is disclosed, not hidden. The committed bytes are what the Edit tool would have produced.

## Known Stubs

None.

## Self-Check: PASSED

- The commits 29733a0cb2 and 680295421f are both on HEAD's history.
- `src/hayes_verify/demo5_labels.py` and `tests/test_demo5_labels.py` are both modified as described.
- The probe `1 passed` came from a single run, after the verify set.
