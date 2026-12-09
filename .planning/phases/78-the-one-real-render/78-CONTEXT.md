# Phase 78: The One Real Render - Context

**Gathered:** 2026-12-08
**Status:** Ready for planning

<domain>
## Phase Boundary

The Phase 77 renderer (`demo5_report.render_report`) is run once over the real v6.7 store and retained set:
- the store is `C:/temp/v67-run/store`;
- the retained set is `C:/temp/v67-run/retained-parent/`, holding `materialised/`, `retained_index.json` and
  `retained_responses/`.

Both are read in place and read-only. The output is written outside the repository. A written record cites the
render's sha256 and the input digests. A named skip-when-absent test re-renders and matches that sha256 when the
store is present.

Requirement: D5REAL-01 (ROADMAP Phase 78, SC1-SC3).

Carried obligations. The Phase 77 close recorded these as agent picks on `.planning/v7.0-CLEANUP-LIST.md`:
- CR77-WR-01: never cite `claim_mismatches == []` as proof that re-verification held;
- CR77-WR-02: run the redaction and no-percentage detectors over the real render;
- VER77-W-1: run section, limitation and membership checks over the real text.

Out of bounds: no run, no fetch, no network access, push, merge, workflow dispatch, binding activation or evidence
promotion (CLAUDE.md § Scope; SC3). No store byte enters the repository. The renderer's ruled wording (D77-05..09,
D76-09..14) is not changed here.

</domain>

<decisions>
## Implementation Decisions

Every decision below is the developer's answer. Each was given through the orchestrator's own `AskUserQuestion` in
this discussion on 2026-12-08, and each took the Recommended option. They are recorded verbatim in
`78-DISCUSSION-LOG.md`.

### Who runs the render
- **D78-01: Agent executor.** The executor runs the render inside a plan task. The render needs no credential and
  makes no network call; it only reads local trees and writes outside the repo. Around it, the task takes:
  - the porcelain count, before and after;
  - the sha256 listing of `store/` and `retained-parent/`, before and after.
- **D78-02: Driver under `scripts/`.** A small driver, suggested name `scripts/demo5_real_render.py`, does the work:
  - it reads the store run files, the retained set (materialised manifest and retained index, as `render_report`'s
    `retained_set` tuple expects), the in-repo fixture manifest and `.planning/v6.7-RISKMVP-CONSUMPTION.json`;
  - it calls `render_report` and writes the output.

  It is not a `demo5_` src module, so src still never reads `.planning/`. No new closure pin or crash-matrix exposure
  arises. The lint gate covers `scripts/`: lint only the files the task edits (CLAUDE.md T-1-11).

### Output and record
- **D78-03: Output location.** The render is written under `C:/temp/v70-render/`. That folder is outside the repo,
  and outside `C:/temp/v67-run/store` and `C:/temp/v67-run/retained-parent`, whose listings must stay unchanged.
- **D78-04: Full digest set.** The written record, suggested name `78-RENDER-RECORD.md`, cites:
  - the render's sha256 and byte size;
  - the per-file sha256 listing of `store/` and `retained-parent/`, before and after, with one digest of each listing;
  - the manifest's `retained_set_sha256`;
  - the sha256 of the consumption record and of the fixture manifest;
  - the HEAD the render ran at;
  - the porcelain count, before and after.
- **D78-05: Hashes only, never text.** No render text or excerpt is ever committed (Q2). Counts may appear in the
  record only as re-derived from the read model, never pasted from the render.

### If the real render refuses
- **D78-06: STOP and ask.** The executor stops and asks the developer for a ruling when either of these happens:
  - `render_report` refuses (for example `REPORT_RETAINED_DIGEST_DIFFERS` or a read-model refusal);
  - any post-render detector fires on the real text.

  The STOP report gives the refusal code and the detector hits as counts and classes, never as record text. The
  developer then rules: a gap plan, accept, or record. Nothing is patched to make the real data pass without a
  ruling.
- **D78-07: Detectors in the driver and the test.** The driver runs every check over the real text and writes
  nothing on a hit:
  - redaction (absolute path, store root, token shape);
  - no percentage;
  - section presence and order;
  - the ruled limitation sentences, verbatim;
  - control membership.

  Detectors are imported, never retyped. The sources are `tests/demo5_report_support.py`
  (`redaction_problems`, `section`, `headings` and the rest), the Phase 77 percentage sweep, and
  `tests/test_aa4_launcher_purity.py::_KEY_MATERIAL_PATTERNS`. The skip-when-absent test re-runs every check. The
  record lists each check with its zero-hit result. `claim_mismatches == []` is never cited as proof of
  re-verification (CR77-WR-01); D77-03 holds because `render_report` refuses at render time.

### Skip-when-absent test
- **D78-08: Pinned path constants.** The store and retained-set paths are constants, as in
  `tests/test_v67_outcome_record.py`. The test skips with a stated reason when they are absent. It reads no
  environment variable.
- **D78-09: Expected sha256 as a test constant.** The constant is pinned after the one render, in the same plan. A
  separate assertion checks that the sha256 cited in the record equals the constant. The test does not parse
  `.planning/` in order to obtain the expected value.
- **D78-10: Shard yes, verify sets no.** The test file is assigned to a shard in `tests/suite_shards.json`
  (D5GOV-01). Following R75-01b, it stays out of every verify set after the plan that pins it, so routine runs do
  not re-read the real store. It re-runs in the full suite on any machine that has the store.

### Claude's Discretion
These are agent picks, not rulings.
- The driver's exact name and its argument shape. The driver may import from `tests/` helpers or from the existing
  sweep modules; the planner decides, but must not retype a pattern.
- The listing format (path-sorted `sha256  relpath` lines, LF) and its digest.
- The plan split. Suggested: one plan for the driver, test scaffold and detectors; then one plan for the render,
  record, pin and SC checks. A shorter route is acceptable under Q4.
- Whether the record is committed alone, and its exact headings.
- The shard placement, by measured duration (P4).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Binding rulings and requirements
- `CLAUDE.md`: § Scope (no run, fetch or promotion), the threat-model rule (every mitigate row names its check),
  interpreter binding (`./.venv/Scripts/python.exe`), and the protected worktree (no `git clean/reset/stash/checkout
  --`).
- `.planning/REQUIREMENTS.md`: D5REAL-01, D5GOV-01, D5RED-01 and D5DET-01.
- `.planning/ROADMAP.md`, § Phase 78: the goal and SC1-SC3.
- `.planning/v7.0-MILESTONE-START-RULINGS.md`:
  - Q2: a real render that is read-only and in place, with only hashes in the repo;
  - Q10: the store plus the retained set, read-only;
  - Q4: the short-route done rule.
- `.planning/phases/77-markdown-report-citations-limitations-redaction-determinism/77-CONTEXT.md`: D77-01..17, the
  renderer contract. The limitations wording D77-05..09 is ruled and must not change.
- `.planning/v7.0-CLEANUP-LIST.md`: rows CR77-WR-01, CR77-WR-02, CR77-WR-03 and VER77-W-1, the Phase 78
  obligations. Append a row for any new carried item.
- `.planning/phases/77-markdown-report-citations-limitations-redaction-determinism/77-VERIFICATION.md` (W-1) and
  `77-REVIEW.md` (CR77-WR-01..04).

### Precedent
- `.planning/phases/75-disclosure-semantics-gate/` and STATE: R75-01b. The store reader is dropped from later
  verify sets; its read is hash-only and disclosed.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/demo5_report.py`:
  - `render_report(package, manifest, terminal, events, fixture_manifest, retained_set, consumption)` (:356) is a
    pure function that returns text;
  - `run_inputs(records)` (:563) builds the run inputs from a store-relative records map;
  - `claim_mismatches` (:587) is the checker, which is not proof of re-verification (WR-01).
- `tests/demo5_report_support.py`:
  - `store_records(store_root, repository_root, run_id)` (:89);
  - `render`;
  - `redaction_problems(text, store_roots=...)` (:224);
  - `section`, `headings`, `claim_free` and `claim_values`.
- `tests/test_v67_outcome_record.py`: the pattern for pinned v6.7 store paths and skip-when-absent.
- `tests/test_aa4_launcher_purity.py::_KEY_MATERIAL_PATTERNS`: the token shapes.
- `tests/demo5_run_fixtures.py`: the fixture shapes measured from the real package, which the real render should
  match: SEALED, split 14/2/1/4.

### Facts measured at discussion time
- The store holds `runs/<run_id>/` with `manifest.json`, `package.json`, `terminal.json` and `events/`.
- The retained parent holds `materialised/`, `retained_index.json` and `retained_responses/`.
- `.planning/v6.7-RISKMVP-CONSUMPTION.json` exists.
- The run's `fixture_statement` says "not a live assessment" (run_service_terminal.py:157). The report quotes it
  verbatim, per D77-09. It is record text and is not edited (P1).

### Integration Points
- The driver sits between `render_report` and the real inputs. Its output file is the one D5REAL-01 artefact.

</code_context>

<specifics>
## Specific Ideas

- Pre-register the expected figures before the render, per the memory note "pre-register ground truth": the 14/2/1/4
  origin split, SEALED, and the 21 controls. A render whose counts differ is a STOP under D78-06.
- Do D5DET-01 on real data: render twice in the driver and assert byte-equality before the output is written.

</specifics>

<deferred>
## Deferred Ideas

- Fixes for the carried cleanup-list items that break no requirement stay on `.planning/v7.0-CLEANUP-LIST.md`.
- The v7.0 milestone close follows Phase 78 and is done by hand, per precedent.
- Review supplements: DEMO-7 (Q3).

</deferred>

---

*Phase: 78-the-one-real-render*
*Context gathered: 2026-12-08*
