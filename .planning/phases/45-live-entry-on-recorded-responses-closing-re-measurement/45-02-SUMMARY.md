---
phase: 45-live-entry-on-recorded-responses-closing-re-measurement
plan: 02
subsystem: run-service
tags: [retained-set, stage-1, stage-2, base64, tripwire, D45-02, D45-05, D45-09]
requires: ["45-01"]
provides:
  - "src/hayes_verify/run_service_retained.py: verify_retained_set, retained_set_sha256, acceptance_problem, package_binding_problem, materialise, decode_base64, RetainedSetRefusedError, 14 cause codes"
  - "tests/run_service_retained_stage1.py: build_retained_set, the tests-only stage-1 driver"
affects: [45-03, 45-04]
key-files:
  created:
    - src/hayes_verify/run_service_retained.py
    - tests/run_service_retained_stage1.py
    - tests/test_run_service_retained.py
    - tests/test_run_service_retained_refusals.py
    - tests/test_run_service_retained_closure.py
  modified:
    - tests/test_demo1a_profile_boundaries.py
    - tests/suite_shards.json
    - tests/suite_estimates.json
requirements-completed: []
completed: 2026-11-01
---

# Phase 45 Plan 02: the retained-set verifier and its stage-1 driver Summary

One pure module (`run_service_retained.py`) now reads a retained set, checks both digest equalities,
derives which slots a retained response may serve, rebuilds the materialised manifest byte for byte,
and refuses everything else under 14 `RETAINED_*` cause codes; the tests-only driver builds such a
set by running the byte-pinned `make_fetch` with an injected `RecordedOpener` under the netblock.
Every pre-registered figure reproduced on the first run.

## Facts

- N0 (full `git status --porcelain | wc -l`) = 268 at start and after the commit.
- Source commit: `894ff8cf0d`
  `feat(45-02): retained-set verifier and materialiser with its stage-1 driver; tripwire 59 -> 60 (D45-09)`.
  `git show --name-status`: `A` module, driver and the three test files; `M` boundaries file and both
  shard files. `git diff --quiet -- pyproject.toml contracts .gitignore` EXIT=0.
- Boundaries file numstat: 7 added, 1 removed (the `59` -> `60` line only).
- Tripwire: `len(outside) == 60`, `len(outside - new_since_phase_23) == 35`, `run_service_retained.py`
  added to `new_since_phase_23` after `run_service_recovery.py`, one D45-09 docstring paragraph.

## Pre-registered ground truth, as confirmed

| Figure | Registered | Measured |
|--------|-----------|----------|
| artifact ids | RESP-0001..RESP-0006 | same |
| sha256(RESP-0004.body) | 56e756d3...9429 | same (full literal pinned in a test) |
| decoded ci.yml text | the 6-line workflow | same |
| index entries / RETAINED | 24 / 3 (EV-0017, EV-0019, EV-0020) | same |
| materialised manifest sha256 | cd3baac8...8395 | same |
| index sha256 | e3b4c84b...b3a7 | same |
| retained_set_sha256 | 97cf9d45...5180 | same |
| package sha256 over `DIR/materialised` | 89c5f652...49d6 | same |
| tripwire | 59 -> 60, 35 unchanged | same |

## Verification (summary lines verbatim)

| Run | Line |
|-----|------|
| `tests/test_run_service_retained.py` (single file) | `9 passed in 48.13s` |
| `tests/test_run_service_retained_closure.py` | `5 passed in 1.14s` |
| `tests/test_run_service_retained_refusals.py` | `25 passed in 2.00s` |
| `tests/test_demo1a_profile_boundaries.py` | `23 passed in 2.90s` |
| pre-commit verify (sweep node, closure, boundaries, gates, pins) | `49 passed in 30.15s` |
| post-commit: line-length regression, shard partition, shard six tools, run_service gates and pins, phase30 governance, layer confinement, boundaries, sweep node | `110 passed in 41.55s` |
| DEMO-0 targeted, before any plan file existed | `2 failed, 103 passed in 909.01s (0:15:09)` |
| DEMO-0 targeted, after the commit | `2 failed, 103 passed in 907.16s (0:15:07)` |

DEMO-0 comparison (`diff` of sorted FAILED/ERROR ids, before vs after) printed nothing, `EXIT=0`. Both
runs fail exactly `test_every_provenance_entry_resolves_to_the_emitted_value` and
`test_a_stale_provenance_value_is_detected` in `tests/test_demo0_summary.py`: the known EMS-HEAD
provenance pair, present before the plan. No new id.

Lint: `ruff check` on the five new files and the boundaries file, no `--fix`: All checks passed.

## What was built

- `decode_base64`: strict hand-written decoder (no `base64`, no `binascii`; the entry closure's pinned
  stdlib tops are unchanged). Agreement with the standard library is tested over the two corpus
  contents, 256 random byte strings (`random.Random(45)`) and more than 300 malformed variants.
- `verify_retained_set`: layout and contiguity, body digest (equality 1), index shape, response chain,
  record/response binding both ways, base64 -> UTF-8 -> git blob sha -> slot derivation, target, base
  fixture, content digest (equality 2), stray `fixture:retained/` sources, byte-for-byte rebuild.
- `acceptance_problem` and `package_binding_problem` never raise; `repository_name_of` normalises the
  request URL explicitly (D45-06).
- Fourteen predicates each have a `test_<predicate>_is_load_bearing` test: refused, disarmed on a second
  `pytest.MonkeyPatch()` (the disarmed result is pinned to the specific next code or to `None`),
  restored in `finally`, refused again. No tracked file is edited to disarm anything.

## Deviations from Plan

1. **[Interpretation, not a rule change] `package_binding_problem` has no `base_manifest` argument.**
   The contract says a non-null manifest digest yields "the verify cause". The plan's signature
   `(manifest, package, directory)` carries no base manifest, so the helper recomputes
   `retained_set_sha256(directory)` (which raises the layout and contiguity causes) and reads
   `materialised_manifest_sha256` from the index. The full verification stays in
   `acceptance_problem`/`verify_retained_set`, which plan 45-03 runs at accept; the set digest covers
   every byte, so a set that verified at accept and has the same digest verifies now. Plan 45-04 calls
   the three-argument form as written.
2. **[Stricter than the contract] `_record_has_response` also requires the index entry's
   `body_sha256` to equal the response's recorded `body_sha256`.** The non-UTF-8 and blob-sha plants
   therefore rewrite the index entry as well as the body and its provenance json ("rewritten to
   match"); otherwise they would reach `RETAINED_RECORD_WITHOUT_RESPONSE` first.
3. **[Rule 3] `str.replace` avoided in the module.** `tests/test_run_service_entry_gates.py`
   `write_problems` flags any call named `replace`; `decode_base64` uses `"".join(text.split("\n"))`.
4. **[Test-side] The dynamic-site assertion in the closure test is restricted to the module's own
   sites.** `import_closure` walks into `aa4_run_record_sink`, which already has an `open` call; the
   module's own sites are asserted empty and a planted `open` is shown to be reported.
5. **The package in `test_package_binding_problem_reads_the_outer_record` is the single field the helper
   reads (`bindings.fixture_corpus_sha256`), not a built document.** The real package digest
   `89c5f652...` is asserted in `test_verify_returns_the_set_view` over `build_document`.
6. **Plan acceptance wording.** The plan names `tests/run_service_retained_stage1.py` as a helper that is
   not collected and gets no shard row; it has none.

Auto-fix attempts: none beyond items 3 and 4 above; no S15 stop.

## Corpus disclosure (R45-03, S16)

`tests/fixtures/demo1b/transport/recorded_responses.json` is a Phase 30 synthetic corpus (its own
`$comment`: authored for fixture use only, never a live capture). The origin label
`RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", never "obtained from
GitHub". The module docstring, the driver docstring and the three test docstrings say so; the
negative grep for "from github" lines lacking "never" prints `0`.

## Known Stubs

None.

## Threat Flags

None. The module adds no network, environment, write or process surface; the closure test proves it.

## Self-Check: PASSED

Commit `894ff8cf0d` exists; the five created files and three modified files are in it; the porcelain
count is 268 after the commit; no STATE.md, ROADMAP.md or REQUIREMENTS.md edit.
