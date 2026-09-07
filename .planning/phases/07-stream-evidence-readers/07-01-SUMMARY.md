---
phase: 07-stream-evidence-readers
plan: 01
subsystem: stream-portfolio-envelope-and-manifest
tags: [json-schema, governance-record, stream-evidence, D7-06, D7-01, D7-16, D7-17]
requires: []
provides:
  - schemas/stream_portfolio_envelope.schema.json
  - schemas/stream_manifest.json
  - tests/test_stream_portfolio_envelope_schema.py
affects:
  - phase 07 plans 02-10 (the envelope contract every adapter must produce; the manifest every provider/reader cites)
tech-stack:
  added: []
  patterns:
    - "Draft 2020-12 JSON Schema with own $id, $defs/$ref for repeated shapes, allOf/if/then state-to-reason coupling (copied mechanism, not $ref, from schemas/aa4_governed_result.schema.json per D7-06)"
    - "Committed pinned full-SHA governance manifest (D7-01/D6-02 derive-what-is-derivable / pin-what-can-drift discipline)"
key-files:
  created:
    - schemas/stream_portfolio_envelope.schema.json
    - schemas/stream_manifest.json
    - tests/test_stream_portfolio_envelope_schema.py
  modified: []
decisions:
  - "Rewrote the schema's own description field mid-task to remove a literal textual reference to the prior schema's filename, after Task 1's own acceptance criterion ('aa4_governed_result' not in file text) caught it in self-verification -- the design rationale is preserved in prose, only the literal filename string was removed"
requirements-completed: [ADAPT-02]
metrics:
  duration: "~55min"
  completed: "2026-09-01"
  tasks: 3
  files: 3
---

# Phase 7 Plan 01: Portfolio Envelope Schema and Stream Manifest Summary

One-liner: Authored the stream portfolio envelope's own Draft-2020-12 JSON Schema (distinct `$id`,
no `$ref` to the v1.0 AA4 schema) plus its nine-test gate, and pinned the three-stream, nine-citation
committed manifest that anchors every later Phase 7 plan.

## What Was Built

**Task 1 — `schemas/stream_portfolio_envelope.schema.json`.** A new, standalone Draft 2020-12 schema
with `$id` `https://hayes-verify.local/schemas/stream_portfolio_envelope.schema.json`. Eleven
required top-level properties, `additionalProperties: false` at the root, `module` pattern
`^stream_adapter_[a-z0-9_]+$` (no `mode`/`STATIC` const — D7-06's stream-identity boundary). Three
`allOf`/`if`/`then` couplings: `RESOLVED` -> empty `reasons` + null `primary_reason`; `BLOCKED` ->
non-empty `reasons` + string `primary_reason`; `RESOLVED` -> non-empty `stream_recorded_state`
(D7-08's silent-default-record prohibition). Five `$defs` entries (`recorded_state_entry`,
`anchor_status`, `citation`, `cross_stream_assertion`, `reason`, `detail`), each
`additionalProperties: false` except `detail.transcribed_records` and
`detail.blob_sha256_by_artifact`, whose inner shape is the source stream's own (D7-11).

**Task 2 — `tests/test_stream_portfolio_envelope_schema.py`.** Nine tests: schema self-validity,
resolved/blocked positive controls, and five structural rejections (unknown top-level field, a
`BLOCKED` record with empty `reasons`, a `RESOLVED` record carrying a `primary_reason`, a
`RESOLVED` record with empty `stream_recorded_state`, an `aa4_`-prefixed `module`, and an unknown
field nested inside a `citations` entry). Fixture-record-builder and `utf-8-sig` read convention
copied from `tests/test_aa4_governed_result_schema.py`.

**Task 3 — `schemas/stream_manifest.json`.** Committed pinned governance record: `record_kind`
`PORTFOLIO_STREAM_MANIFEST`, three full-40-character stream commits, nine typed citations (0 aa4,
2 ruby, 7 cpp3), six cpp3 abbreviated forms pinned next to their full expansions, and a dated
`anchor` per stream (`TAG`/`v1.0.1` for aa4, `WORKTREE_DETACHED_HEAD` at
`C:/temp/hayes-rb0-benchmark` for ruby and cpp3) carrying the D7-02 design note about why
`anchoring_worktree` is pinned rather than derived.

## Verification Performed

**Full-suite baseline, re-measured before editing:** 778 passed, 0 failed, 0 skipped
(`./.venv/Scripts/python.exe -m pytest -q`, ~60s). **After all three tasks:** 787 passed, 0 failed
(778 + 9 new), full suite re-run once after Task 3 landed. The four-glob sweep gates
(`tests/test_aa4_suite_structural_map.py`, `tests/test_aa4_suite_lint.py`,
`tests/test_aa4_suite_offline.py`) were run explicitly after all three new files existed: 46 passed,
0 failed — confirming the two new `schemas/` files and the one new `tests/` file were not silently
absorbed into a closed phase's golden artifact (T-7-13).

**3 + 9 `git cat-file -t` results** (all resolved with the expected object type):

| Object | Type expected | Type observed |
|---|---|---|
| `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b` (aa4 commit) | commit | commit |
| `01954bdfa33b9413c1c279dd82eee15bc243d0ef` (ruby commit) | commit | commit |
| `b51c050f639b1c8dfe9440296021b928f6f8aec6` (cpp3 commit) | commit | commit |
| `1dec42d374b48f81c0922cf2eb05290f43fe4291` (cpp3 review blob) | blob | blob |
| `19bf5b699a2c85ed001672829dfdf56dc02f6c04` (cpp3 host cert) | commit | commit |
| `7f857e512df684ac7966c9feab9655e10efa1580` (cpp3 exec cert) | commit | commit |
| `4de18ccf11bcb04ffdec815cc78f8c8b213c6584` (cpp3 demo exec auth) | commit | commit |
| `b26268e7729a0afac5fbe602f58a93d276e0cf62` (cpp3 demo attest) | commit | commit |
| `0a08693442c2891275b1e85d7ba2e134f47780ca` (cpp3 demo cert) | commit | commit |
| `a6e9f0fb2bfc5941697892e7d5407bc34da2e73e` (cpp3 handoff accept) | commit | commit |
| `60904eea4668a03259d6cbf2ce0e745f70bf6be8` (ruby published commit) | commit | commit |
| `19dea0ade119f5ae04f29240300bd2177493f38b` (ruby published blob) | blob | blob |

**Six disambiguation results** — every cpp3 abbreviation `git rev-parse --disambiguate=<prefix>`
returned exactly one line, matching the manifest's pinned full expansion:

| Abbreviation | Resolved (1 line) | Matches pinned |
|---|---|---|
| `19bf5b699a` | `19bf5b699a2c85ed001672829dfdf56dc02f6c04` | yes |
| `7f857e512d` | `7f857e512df684ac7966c9feab9655e10efa1580` | yes |
| `4de18ccf11` | `4de18ccf11bcb04ffdec815cc78f8c8b213c6584` | yes |
| `b26268e772` | `b26268e7729a0afac5fbe602f58a93d276e0cf62` | yes |
| `0a08693442` | `0a08693442c2891275b1e85d7ba2e134f47780ca` | yes |
| `a6e9f0fb2b` | `a6e9f0fb2bfc5941697892e7d5407bc34da2e73e` | yes |

**`for-each-ref` and `worktree list` re-verification (D7-02):** `git for-each-ref --contains` on
both `01954bdfa33b9413c1c279dd82eee15bc243d0ef` and `b51c050f639b1c8dfe9440296021b928f6f8aec6`
returned empty (neither is contained by any ref). `git worktree list` still lists
`C:/temp/hayes-rb0-benchmark` at a detached HEAD (`b51c050f63`). `git rev-parse v1.0.1^{commit}`
printed `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b`, matching the pin exactly. No drift found; the
anchor measurement holds today as it did at planning time.

**Five schema rejections, each observed failing against a scratch copy of the schema with its
targeted constraint removed** (ROADMAP criterion 3 / CLAUDE.md's "observed red before believed"
rule) — a throwaway `./.venv/Scripts/python.exe -c` invocation built five scratch copies of the
schema dict, each with one constraint deleted, and re-validated the corresponding otherwise-invalid
record against it:

| Rejection test | Constraint removed | Result without constraint |
|---|---|---|
| `test_blocked_record_without_reasons_is_rejected` | `allOf[1]` (BLOCKED coupling) | Record with `reasons: []` now validates — RED proven |
| `test_resolved_record_carrying_a_primary_reason_is_rejected` | `allOf[0]` (RESOLVED coupling) | Record with a string `primary_reason` now validates — RED proven |
| `test_resolved_record_with_no_recorded_state_is_rejected` | `allOf[2]` (RESOLVED->recorded_state coupling) | Record with `stream_recorded_state: []` now validates — RED proven |
| `test_an_aa4_prefixed_module_name_is_rejected` | `module` pattern widened to `^[a-z0-9_]+$` | `aa4_real_evidence` module now validates — RED proven |
| `test_a_citation_with_an_unknown_field_is_rejected` | `$defs.citation.additionalProperties` deleted | Citation with an extra field now validates — RED proven |

All five proved RED against the un-mitigated schema before being believed against the real one.

**Pin attestations:** `git diff --quiet -- schemas/aa4_governed_result.schema.json` exits 0 (byte-
unchanged, confirmed both before and after this plan's edits). `git diff --quiet -- pyproject.toml
src/hayes_verify/contracts.py` exits 0 (D-01 pin intact — no dependency added). Protected-worktree
baseline: `git status --porcelain | wc -l` measured 256 both before this plan's first edit and after
its last commit (8 modified tracked including the orchestrator's pre-existing `STATE.md`
`state.begin-phase` edit, 248 untracked Wave 2D paths) — unchanged by this plan's own three new,
now-committed files, which contribute nothing to either count once committed.

## Task Commits

| Task | Name | Commit | Files |
|---|---|---|---|
| 1 | Author the portfolio envelope schema | `4b68df5748` | `schemas/stream_portfolio_envelope.schema.json` |
| 2 | Gate the schema with positive records and four structural rejections | `3ffe910324` | `tests/test_stream_portfolio_envelope_schema.py` |
| 3 | Pin the stream manifest | `8d84df8527` | `schemas/stream_manifest.json` |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug] Schema description text failed its own acceptance criterion**
- **Found during:** Task 1's own verification step.
- **Issue:** The schema's `description` field explained the D7-06 design rationale by naming
  `schemas/aa4_governed_result.schema.json` literally in prose, which tripped the task's own
  acceptance criterion (`"aa4_governed_result" not in <file text>`) — the same literal-string check
  that also proves the schema carries no `$ref` across to the v1.0 schema.
- **Fix:** Rewrote the description to describe the prior schema by role ("the prior v1.0 module-
  result schema", "that older schema") rather than by its literal filename, preserving the full
  rationale (module pattern collision, IDENT-03 identity blurring, allOf/if/then mechanism reused
  without `$ref`) without the offending literal string.
- **Files modified:** `schemas/stream_portfolio_envelope.schema.json` (same file, prior to its
  Task 1 commit — no separate commit needed).
- **Commit:** `4b68df5748` (fix landed before the task's own commit, not as a follow-up).

No other deviations. All three tasks executed as the plan specified; no architectural changes, no
package installs, no auth gates encountered.

## Known Stubs

None. Both new files are complete, valid governance artifacts; no placeholder values, no stub data
paths.

## Threat Flags

None. This plan introduces no new network endpoint, auth path, or file-access pattern beyond what
the plan's own `<threat_model>` already registers (T-7-08, T-7-09, T-7-25, T-7-26, T-7-24, T-7-17,
T-7-27, T-7-13), all of which are already disposed with named enforcing checks in `07-01-PLAN.md`.

## Self-Check

- FOUND: `schemas/stream_portfolio_envelope.schema.json`
- FOUND: `schemas/stream_manifest.json`
- FOUND: `tests/test_stream_portfolio_envelope_schema.py`
- FOUND: commit `4b68df5748`
- FOUND: commit `3ffe910324`
- FOUND: commit `8d84df8527`

## Self-Check: PASSED
