# Phase 78: The One Real Render - Research

**Researched:** 2026-12-08
**Domain:** one read-only, in-place render of the real v6.7 store + retained set through the Phase 77 pure renderer; hashes-only record; skip-when-absent re-render test
**Confidence:** HIGH (every fact below was measured in this tree this session; no external library involved)

## Summary

The Phase 77 renderer is a pure function over bytes (`render_report`, `src/hayes_verify/demo5_report.py:356`). Every input the real render needs exists, is readable through the store's public readers, and passes the read model and the D77-03 re-verification when evaluated in memory. No refusal is expected on the real data. [VERIFIED: in-memory probe of `demo5_read_model.build_results`, `demo5_labels.evidence_origins`, `demo5_report._reverify` over the real bytes, nothing written, `render_report` itself not called]

The work is small: one `scripts/` driver (reads, renders twice, checks equal, runs every detector, writes once outside the repo), one new test file (pinned path constants, skip-when-absent, pinned sha256 constant), one record, and shard/estimate bookkeeping. The risk is not the render. The risk is the repository-wide sweeps that a new `scripts/*.py` and a new `tests/*.py` must pass: the ungated-scripts E501 pin, the v6.7 consumption-reach sweep, the demo1b path-fragment sweep, the credential sweep, and the shard partition/count tests (section "Tests that turn red").

Three facts differ from `78-CONTEXT.md` and must be planned around (see Pitfalls 1-3): the retained set is one directory deeper than CONTEXT says; there is no ready-made "control membership" detector (it must be written new, from the read model); and `claim_mismatches` needs a records map that the driver can build from the store readers but must never be cited as proof (CR77-WR-01).

**Primary recommendation:** Write `scripts/demo5_real_render.py` that imports (never retypes) `tests/demo5_report_support.py`, `tests/test_demo5_report.py` and `tests/test_demo5_results_schema.py` helpers via `sys.path.insert(0, tests/)`, keeps every line at or below 100 characters, and writes nothing on any refusal or detector hit. Pre-register the ground truth from the read model before the render (table below).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
- **D78-01: Agent executor.** The executor runs the render inside a plan task. The render needs no credential and makes no network call; it only reads local trees and writes outside the repo. Around it, the task takes: the porcelain count, before and after; the sha256 listing of `store/` and `retained-parent/`, before and after.
- **D78-02: Driver under `scripts/`.** A small driver, suggested name `scripts/demo5_real_render.py`, reads the store run files, the retained set (materialised manifest and retained index, as `render_report`'s `retained_set` tuple expects), the in-repo fixture manifest and `.planning/v6.7-RISKMVP-CONSUMPTION.json`; it calls `render_report` and writes the output. It is not a `demo5_` src module, so src still never reads `.planning/`. No new closure pin or crash-matrix exposure arises. The lint gate covers `scripts/`: lint only the files the task edits (CLAUDE.md T-1-11).
- **D78-03: Output location.** The render is written under `C:/temp/v70-render/`, outside the repo and outside `C:/temp/v67-run/store` and `C:/temp/v67-run/retained-parent`, whose listings must stay unchanged.
- **D78-04: Full digest set.** The written record, suggested name `78-RENDER-RECORD.md`, cites: the render's sha256 and byte size; the per-file sha256 listing of `store/` and `retained-parent/`, before and after, with one digest of each listing; the manifest's `retained_set_sha256`; the sha256 of the consumption record and of the fixture manifest; the HEAD the render ran at; the porcelain count, before and after.
- **D78-05: Hashes only, never text.** No render text or excerpt is ever committed (Q2). Counts may appear in the record only as re-derived from the read model, never pasted from the render.
- **D78-06: STOP and ask.** The executor stops and asks the developer for a ruling when `render_report` refuses (for example `REPORT_RETAINED_DIGEST_DIFFERS` or a read-model refusal) or any post-render detector fires on the real text. The STOP report gives the refusal code and the detector hits as counts and classes, never as record text. The developer then rules: a gap plan, accept, or record. Nothing is patched to make the real data pass without a ruling.
- **D78-07: Detectors in the driver and the test.** The driver runs every check over the real text and writes nothing on a hit: redaction (absolute path, store root, token shape); no percentage; section presence and order; the ruled limitation sentences, verbatim; control membership. Detectors are imported, never retyped. Sources: `tests/demo5_report_support.py` (`redaction_problems`, `section`, `headings` and the rest), the Phase 77 percentage sweep, and `tests/test_aa4_launcher_purity.py::_KEY_MATERIAL_PATTERNS`. The skip-when-absent test re-runs every check. The record lists each check with its zero-hit result. `claim_mismatches == []` is never cited as proof of re-verification (CR77-WR-01); D77-03 holds because `render_report` refuses at render time.
- **D78-08: Pinned path constants.** The store and retained-set paths are constants, as in `tests/test_v67_outcome_record.py`. The test skips with a stated reason when they are absent. It reads no environment variable.
- **D78-09: Expected sha256 as a test constant.** The constant is pinned after the one render, in the same plan. A separate assertion checks that the sha256 cited in the record equals the constant. The test does not parse `.planning/` in order to obtain the expected value.
- **D78-10: Shard yes, verify sets no.** The test file is assigned to a shard in `tests/suite_shards.json` (D5GOV-01). Following R75-01b, it stays out of every verify set after the plan that pins it. It re-runs in the full suite on any machine that has the store.

### Claude's Discretion
- The driver's exact name and argument shape; it may import from `tests/` helpers or existing sweep modules, but must not retype a pattern.
- The listing format (path-sorted `sha256  relpath` lines, LF) and its digest.
- The plan split. Suggested: one plan for the driver, test scaffold and detectors; then one plan for the render, record, pin and SC checks. A shorter route is acceptable under Q4.
- Whether the record is committed alone, and its exact headings.
- The shard placement, by measured duration (P4).

### Deferred Ideas (OUT OF SCOPE)
- Fixes for carried cleanup-list items that break no requirement stay on `.planning/v7.0-CLEANUP-LIST.md`.
- The v7.0 milestone close follows Phase 78, by hand.
- Review supplements: DEMO-7 (Q3).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| D5REAL-01 | One read-only render of the v6.7 store and retained set written outside the repo; record cites render sha256 and input digests; porcelain equal before/after; store/retained listing unchanged; no store byte in repo; named skip-when-absent test re-renders and compares sha256 | Sections "render_report contract", "Real store layout", "Driver design", "Skip-when-absent test", "Validation Architecture" |
| D5GOV-01 (carried) | New test file assigned to a shard by the creating plan; no pinned prefix; existing pin tests in verify sets of the plan that adds the file | "Tests that turn red" (shard rows) |
| D5RED-01 / D5DET-01 (carried, already ticked) | Redaction and determinism applied to the real text, not only fixtures (CR77-WR-02) | "Detectors to import" |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- Python only as `./.venv/Scripts/python.exe` (T-1-28). Measured: venv is Python 3.12.10, ruff 0.16.3.
- Never `git clean`, `reset`, `stash`, `checkout --`, `restore --`; never `ruff --fix`; lint only files the task edits (T-1-11). Never `--basetemp` (pyproject owns it).
- Threat model rule: every `mitigate` row names an executable check (test function, schema constraint, or a command with its assertion) or is `accept`; a check the plan needs must be created by a task in that same plan, and the cell names the task. A human checkpoint is never agent-satisfied or auto-approved. Plan-checker must audit every row (memory: plan-checker samples rows; threat audit must exclude the threat block itself and parse the last `<threat_model>` block).
- Scope: no run, fetch, network access, push, merge, dispatch, activation or promotion. Every success criterion checkable by fixture test, code inspection or written record. The v6.7 amendment expired; the v7.0 render reads the store only by Q2/Q10.
- Guard hook (`scripts/claude_hooks/guard.py:21-40`) denies bare python/pytest, banned git verbs, `--basetemp`, `../ems`, `gsd ... state./roadmap./requirements./phase.` verbs, and a second concurrent pytest. [VERIFIED: file read]

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Render bytes to Markdown | `src/hayes_verify/demo5_report.py` (pure) | none | Already built; unchanged in this phase |
| Read real files, write output, hash listings | `scripts/demo5_real_render.py` | none | Only a driver may touch `C:/temp/*`; src must not read `.planning/` or the store (D76-06, `report_source_problems`) |
| Detectors over real text | `tests/` helpers imported by the driver and the test | none | Single source of each pattern; retyping is a drift hazard (T-77-62) |
| Expected sha256 pin and skip-when-absent re-render | `tests/test_demo5_real_render.py` | `.planning/phases/78-*/78-RENDER-RECORD.md` (cites the same value) | D78-08/09 |
| Before/after porcelain and listing evidence | executor task (Bash) + record | driver may emit listing text to stdout | Porcelain needs git; keep the driver free of `subprocess` |

## Standard Stack

No external package is installed or added. All dependencies are already in the venv. [VERIFIED: probes ran under `./.venv/Scripts/python.exe`]

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| `hayes_verify.demo5_report` | in-repo | `render_report`, `LIMIT_*` constants, `category_heading`, `ORIGIN_COUNT_ORDER` | The renderer under test |
| `hayes_verify.demo5_read_model` | in-repo | `build_results` for pre-registered counts and membership | Read-model truth source (not the render) |
| `hayes_verify.run_service_store` | in-repo | `read_run`, `read_sealed_files` (read-only), `V67_CONSUMPTION_RECORD_NAME` | Public readers; measured byte-equal to direct file reads |
| `pytest` 8.x | venv | test file | Project standard (`pyproject.toml:18`) |
| `hashlib`, `json`, `pathlib`, `sys` | stdlib | driver | Nothing else is needed |

### Package Legitimacy Audit
No external packages are recommended. slopcheck not run (nothing to check). Packages removed: none. Packages flagged: none.

## Architecture Patterns

### System Architecture Diagram

```
 C:/temp/v67-run/store/runs/<run_id>/{manifest,package,terminal}.json, events/*.json   (read-only)
 C:/temp/v67-run/retained-parent/retained-riskmvp-42aa362c/{materialised/manifest.json, retained_index.json}  (read-only)
 tests/demo3_run_fixtures/clean/manifest.json (in repo, fixture manifest)
 .planning/v6.7-RISKMVP-CONSUMPTION.json (in repo, consumption bytes)
        |
        v
 scripts/demo5_real_render.py
   1. listing(before)  -> sha256 listing of store/ and retained-parent/
   2. read bytes (store readers -> records map; retained tuple (materialised, index))
   3. render_report(...) x2  -> assert byte-equal (D5DET-01 on real data)   -- refusal => STOP (D78-06), write nothing
   4. detectors over the text  -> any hit => STOP, write nothing
   5. write C:/temp/v70-render/<name>.md  (single write, outside repo)
   6. listing(after) == listing(before)
        |
        v
 stdout: sha256 + byte size + listing digests + detector zero-hit lines (hashes and counts only)
        |
        v
 executor: porcelain before/after; record 78-RENDER-RECORD.md; pin RENDER_SHA256 in tests/test_demo5_real_render.py
        |
        v
 tests/test_demo5_real_render.py (skip when store absent): re-run the same pipeline in memory -> sha256 == pinned constant; record cites the same constant
```

### Recommended file set
```
scripts/demo5_real_render.py          # new; every line <= 100 chars (ungated E501 pin)
tests/test_demo5_real_render.py       # new; assigned to shard-1; not in later verify sets (D78-10)
tests/suite_shards.json               # edit: add file, bump shard-1 collected and unsharded_collected
tests/suite_estimates.json            # edit (precedent a05498dffd): add an estimate entry
.planning/phases/78-the-one-real-render/78-RENDER-RECORD.md   # hashes only
```

### Pattern 1: Imports from tests/ in a scripts/ driver
**What:** `tests/` has no `__init__.py` and `scripts/` has none; pytest uses rootdir-relative top-level imports (`import demo5_report_support as support`, `tests/test_demo5_report_hygiene.py:41`). A script gets the same by `sys.path.insert(0, str(REPO_ROOT / "tests"))`. [VERIFIED: probes 3 and 4 imported `demo5_report_support`, `test_demo5_results_schema` this way from a script run by `./.venv/Scripts/python.exe`]
**Cost to know:** importing `demo5_report_support` imports `demo5_run_fixtures`, which imports `pytest`, `run_service_retained_stage1` and `test_run_service_entry`, and `test_aa4_launcher_purity`, `test_aa4_suite_credential_sweep` (measured `sys.modules`: those five test modules load). It works and writes nothing, but it is heavy; import lazily inside the check function so the render path stays light.
**No existing precedent:** zero tracked `scripts/*.py` import `tests/` helpers (grep of `sys.path` and `tests` in `scripts/*.py` found none; only `suite_shard_tools.py` and one patch script mention `sys.path`). Tests load scripts with `runpy.run_path(str(ROOT / "scripts" / "suite_shard_tools.py"))` (`tests/test_suite_shard_six_measurement.py:43`, `six_tools.py:45`). The new test should do the same, so the driver needs no package import path.
**Shadow check (T-1-28):** the driver should assert `hayes_verify.__file__` resolves under the repository `src/` and refuse otherwise (cheap, executable, nameable in a threat row).

### Pattern 2: Records map for the real store
`tests/demo5_report_support.py:89` `store_records(store_root, repository_root, run_id)` reads through `store.read_run` and `store.read_sealed_files` and returns the store-relative map. Measured against the real store: 10 entries (manifest, package, terminal, 7 events), every value byte-equal to a direct `Path.read_bytes`. `_require_root` demands `repository_root` be a directory with `.git` and the store root be outside the protected trees and not the repo root (`src/hayes_verify/run_service_store.py:258-300, 337`); pass the real repo root `C:/temp/standars/hayes-verify`. The readers only read (`read_run:620`, `read_sealed_files:700`). [VERIFIED]
`demo5_report.run_inputs(records)` (`:563`) turns the map into `package/manifest/terminal/events`.

### Anti-Patterns to Avoid
- Retyping a token substring, percentage word list, or limitation sentence (T-77-62 identity check `test_the_sweep_helpers_are_imported_not_copied`, `tests/test_demo5_report_hygiene.py:295-307` fails on `def percent_problems(` etc. only in that file and `demo5_report_support.py`, but the rule applies to the new files in spirit and D78-07 locks it).
- Citing `claim_mismatches(...) == []` as proof of re-verification or of structure (CR77-WR-01/03, VER77-W-1: it returned `[]` for four structural edits).
- Writing any rendered text, excerpt, or per-control value into the record, a test message, a log line or a STOP report (Q2, D78-05). Counts of detector hits by class only.
- Putting `C:/temp/v70-render` or any real path in a string that a sweep reads (see Pitfall 5).

## `render_report` contract (measured)

Signature (`src/hayes_verify/demo5_report.py:356-365`), all keyword-only:

| Parameter | Type | Real-run source |
|-----------|------|-----------------|
| `package` | `bytes \| None` | `store/runs/<id>/package.json` bytes |
| `manifest` | `bytes` | `.../manifest.json` bytes (`manifest_sha256` is sha256 of these exact bytes, `demo5_read_model.py:374`) |
| `terminal` | `bytes` | `.../terminal.json` bytes |
| `events` | `Sequence[tuple[str, bytes]]` | the 7 `(name, bytes)` from `events/`, sorted by name (`0001-RECEIVED.json` .. `0007-SEALED.json`) |
| `fixture_manifest` | `bytes` | `tests/demo3_run_fixtures/clean/manifest.json` bytes (committed, clean at HEAD) |
| `retained_set` | `tuple[bytes, bytes] \| None` | `(materialised/manifest.json bytes, retained_index.json bytes)`, in that order (`tests/demo5_run_fixtures.py:105-112`, `demo5_read_model.py:417-418`) |
| `consumption` | `bytes \| None` | bytes of `.planning/` + `store.V67_CONSUMPTION_RECORD_NAME` |

Returns `str`; LF line endings only, trailing `\n` (`"\n".join(lines) + "\n"`, `:555`). Encode UTF-8 for the sha256 (the hygiene child process does `text.encode("utf-8")`, `test_demo5_report_hygiene.py:76`). Write bytes, not text mode, so Windows does not translate newlines (`Path.write_bytes(text.encode("utf-8"))`).

**Refusal codes** raised as `ReportRefused(code, detail)` (`:86-90`, `:162`): `REPORT_VALUE_UNSAFE` (value holds a backtick or `**`), `REPORT_DISPLAY_UNFILLED`, `REPORT_DERIVATION_UNKNOWN`, `REPORT_RECORDS_NOT_ONE_RUN` (from `run_inputs`/checker only), `REPORT_RETAINED_DIGEST_DIFFERS` (D77-03 re-verification, `:278-305`). Upstream refusals propagate: `ReadModelRefused` codes `READ_OUTPUT_INVALID`, `READ_RECORDS_NOT_BOUND`, `READ_CONTROL_SET_DIFFERS`, `READ_ACCOUNTING_DISAGREES`, `READ_PLACEHOLDERS_DISAGREE`, `READ_CONTROL_RESULT_ABSENT` (`demo5_read_model.py:120-125`) and `LabelRefused` codes `LABEL_CONSUMPTION_TARGET_DIFFERS`, `ORIGIN_*` (`demo5_labels.py:125-132`). Every one carries a `.code` and a path-free message; the STOP report may print `code` only.

**Determinism:** pure, reads no clock/env/network, writes nothing (module docstring `:66-68`; pinned by `tests/test_demo5_purity.py`). Two calls over the same bytes are byte-equal (`test_two_renders_of_the_same_inputs_are_byte_identical`, hygiene). The driver must still render twice on the real bytes and compare before writing (CONTEXT specifics, D5DET-01 on real data).

**Run id:** the real run id is the value in manifest; the store directory name equals it (`SVC-51a57738...3833`).

### Measured: no refusal expected on the real data
In-memory, nothing written, `render_report` not called: [VERIFIED]
- `demo5_labels.fixture_manifest_bound(manifest, fixture)` is True (fixture corpus digest binds).
- `build_results` succeeds with the retained pair and the consumption bytes (21 rows, label case `authorized`; consumption `manifest_sha256` equals sha256 of the stored manifest bytes).
- `evidence_origins` with the retained pair agrees with the fixture-only origins (no `ORIGIN_RETAINED_DISAGREES`); index base digest equals the manifest's `fixture_corpus_sha256`; materialised corpus digest equals the package binding.
- `_reverify` passes: 3 cited target-fetched records, each cited digest equals sha256 of the materialised `content_text` (no `REPORT_RETAINED_DIGEST_DIFFERS`).
- No record string value holds a backtick, `**`, `%`, `<`, a newline, a redaction-pattern hit (any class, with both real roots as store roots) or the banned word (scan of every string in manifest, package, terminal, events). So `REPORT_VALUE_UNSAFE` and `REPORT_DISPLAY_UNFILLED` are not expected, and no redaction/percentage/banned-word hit is expected on the verbatim record text. Residual risk: the rendered claim citations (store-relative paths, JSON pointers) were swept only on fixtures, where they pass (`test_no_render_carries_a_path_a_store_root_or_a_token`).

## Pre-registered ground truth (derive from the read model, never from the render)

All figures below were measured from the real bytes through the read model, and the origin split independently from the committed fixture by `tests/test_demo5_disclosure_record.py::test_the_committed_fixture_derives_the_pre_registered_split` (`:334-376`, `derive_origins`). Pre-register them in the plan before dispatch (memory: pre-register ground truth). A render whose counts differ is a STOP (D78-06).

| Figure | Value | Where derived |
|--------|-------|---------------|
| Terminal state | `SEALED` | `terminal.json` `terminal_state`; `demo5_read_model.SEALED` (`:115`) |
| Control count | 21 (all `EVALUATED`) | `manifest.control_ids`; `tests/test_demo5_report.py:61` `CONTROL_COUNT = 21` |
| Origin split | synthetic fixture 14, target-fetched 2, mixed 1, supplied placeholder 4 | `demo5_labels.evidence_origins` (`:448`), read-model step 4 (`demo5_read_model.py:413-419`); order in the limitation sentence is `ORIGIN_COUNT_ORDER` = synthetic, target, mixed, placeholder, so the filled counts are 21, 14, 2, 1, 4 |
| Target-fetched controls / mixed / placeholders | 033, 042 / 039 / 030, 052, 062, 075 | `test_demo5_disclosure_record.py:358-376` |
| Category counts (table order) | criterion matched 10, unresolved 5, unsupported 5, failed 1 (other table categories 0) | `build_results` rows (read model) |
| Outcome counts | PASS 10, HUMAN_REVIEW_REQUIRED 5, UNSUPPORTED 5, FAIL 1 | read model rows; matches `OUTCOME_LINE` in `test_demo5_disclosure_record.py:62-64` |
| Run label case | `authorized` | `labels.run_label`; consumption matches manifest digest |
| Events | 7 | store listing |
| Known limitations | 2 | `terminal.json` |
| Cited target-fetched records re-verified | 3 | `labels.cited_record_origins` |

Do not paste the category *words* into plan text as record text; they are table constants, not record text, so they may appear, but keep the record to counts and hashes.

## Real store layout (read-only measurement)

| Tree | Files | Listing digest (path-sorted `sha256  relpath`, LF, trailing LF; sha256 of that blob) |
|------|-------|-----------------------------------------------------------------|
| `C:/temp/v67-run/store` | 11 | `94f2367a9dbce1caf843752e0a7c5c69d04bd0d6f2f9f1fe08e403072960707f` |
| `C:/temp/v67-run/retained-parent` | 14 | `3f836dc2b0a896e0ad72f50180aa04aed7fa90756344429bd4d8ea22933b31f0` |

These are baselines measured 2026-12-08 as a pre-registration of "before"; the executor recomputes before and after, and both must equal each other (and, as a sanity pin, these). Zero symlinks in either tree. [VERIFIED: `rglob` + sha256, read-only]

- `store/consumed/RSA-V67-RISKMVP-42AA362C.json` (1 file) and `store/runs/SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833/` holding `manifest.json`, `package.json`, `terminal.json`, `events/0001-RECEIVED` .. `0007-SEALED` (`.json`): 1 + 3 + 7 = 11.
- **Retained set is nested one level deeper than CONTEXT says:** `retained-parent/retained-riskmvp-42aa362c/{materialised/manifest.json, retained_index.json, retained_responses/RESP-0001..0006.{body,json}}` = 1 + 1 + 12 = 14. The driver must read `retained-parent/retained-riskmvp-42aa362c/materialised/manifest.json` and `.../retained_index.json`. Pin that child name as a constant (planner: confirm it is not derived by globbing, so a second child cannot silently change the input). The `retained_responses/` bodies are not render inputs; they are covered by the listing only.
- Manifest `retained_set_sha256` = `aca80fe1f0b257fc995e3eee504015dd756c5ad543b25aa8fca691d41b7a3e5d` (top-level key of `manifest.json`; also `run["retained_set_sha256"]` in the read model, `demo5_read_model.py:399`, and cited by the renderer at `demo5_report.py:457`). It is NOT the sha256 of `retained_index.json` (measured False); it is the run service's whole-set digest. Cite it from the manifest field, do not recompute.
- Fixture manifest `tests/demo3_run_fixtures/clean/manifest.json`: sha256 `37ef4b68ddb855b01913059dd53bd384acfbe33773671a606f318cf5ebe63f31` (equals the manifest's `fixture_corpus_sha256`); tracked, clean at HEAD. [VERIFIED]
- Consumption record `.planning/v6.7-RISKMVP-CONSUMPTION.json` sha256 `4f51dab4a0421555fbadd4b68f1a68da37ef6b3b1ef175824f54482976d45477` (matches STATE "record sha256 4f51dab4...").
- HEAD at research time `a7524d6d65d2db92ef0fce8b0e977bcd7ca4ee05`; porcelain count 266. The executor must take its own HEAD and count at dispatch.
- `C:/temp/v70-render/` does not exist yet (the driver creates it, `mkdir(parents=True, exist_ok=False)` is safer: refuse if it already holds a file, so "once" is mechanical).

## Detectors to import (never retype)

| Check | Import | Signature / note |
|-------|--------|------------------|
| Redaction (path, store root, token) | `demo5_report_support.redaction_problems(text, *, store_roots=[Path(store), Path(retained_parent)])` (`tests/demo5_report_support.py:224`) | returns class names only, never matched text. Pass both real roots in native, posix and JSON-escaped forms (it builds the forms itself, `:219-221`). It also carries `_KEY_MATERIAL_PATTERNS` (imported there from `test_aa4_launcher_purity`), `TOKEN_PATTERN`, `FINE_GRAINED_PATTERN`, `PEM_PATTERN` (from `test_aa4_suite_credential_sweep`) |
| No percentage | `test_demo5_results_schema.percent_problems(text)` (`tests/test_demo5_results_schema.py:149`) | the Phase 77 sweep; returns messages containing offsets and the word, no record text |
| Banned word | `test_demo5_semantics_table.banned_word_problems({name: text})` (`:202`) | same sweep as hygiene test 6 |
| Sections presence and order | `test_demo5_report.section_problems(text)` (`tests/test_demo5_report.py:206`) | uses module constant `CONTROL_COUNT` = 21; expects title, run, summary, 7 category headings (table order), detail, 21 `### Control` blocks, limitations, record-text heading |
| Category order / empty sections / header order | `order_problems(text, categories)`, `empty_section_problems(text)`, `header_order_problems(text)` (`:229, :238, :247`) | `categories = list(semantics.load_table()["categories"])` |
| Limitation sentences verbatim | `limitation_problems(claim_values(text), sentence)` (`:283`) with `sentence = LIMIT_ORIGIN_COUNT_FRAGMENTS[0] + "".join(count + fragment ...)` over pre-registered `[21, 14, 2, 1, 4]` (same construction as `_filled_origin_sentence`, `:181-186`) | the four statements come from `demo5_report.LIMIT_NOT_PROMOTED`, `LIMIT_KEYLESS_CHAIN`, `LIMIT_ARTIFACT_PRESENCE` (`:135-154`) which are the ruled D77-05..09 text, defined only in src; the test file also asserts src sentences equal the discussion-log rows (`test_the_limitation_sentences_are_the_ruled_ones`, `:569`) |
| Re-verification state lines | assert, per target-fetched evidence row, exactly the string `demo5_report.REVERIFIED` is present (3 rows) and `NOT_REVERIFIED` is absent | new, from `demo5_report` constants (VER77-W-1 (A)) |
| Claim extraction helpers | `support.claim_values`, `support.claim_free`, `support.section`, `support.headings` (`:165-194`) | |
| Control membership | **no existing detector** | write new in the driver (or a small helper in the new test imported by both is NOT possible: the driver imports from tests, so put it in the driver and load it via `runpy` in the test). Derive from `read_model.build_results` rows: for each row, its control id claim must appear exactly once inside `support.section(text, "## " + report.category_heading(row["category"]["category"]))`, and in no other category section; and `derived('category_count', word)` printed counts equal the row counts. This closes VER77-W-1 (B) |
| Checker (secondary only) | `report.claim_mismatches(text, records=store_map, fixture_manifest=..., retained_set=..., consumption=...)` (`:587`) | may be run as an additional defence; it is NOT cited as proof (CR77-WR-01/03); a `[]` result is not recorded as an assurance in the record |
| No claim-free digits | `claim_free(text)` has no digit (existing test `test_no_number_stands_outside_a_claim`, `:490`) | optional extra over the real text; check the helper at `:490-495` before reusing |

Source-of-truth caveats: `percent_problems`, `banned_word_problems`, `label_text_problems` live in test modules; import them (`from test_demo5_results_schema import percent_problems`), as hygiene does (`:45-47`). Importing a test module is safe (no side effects beyond pytest import); fixtures there are inert outside pytest.

## Tests that turn red when `scripts/demo5_real_render.py` and `tests/test_demo5_real_render.py` are added

Measured by reading each candidate. "Red unless" names the action the plan must take.

| # | Test (file::name) | Why it reads the new files | Red unless |
|---|-------------------|----------------------------|------------|
| 1 | `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` (`:338`) | disk discovery of `tests/test_*.py` (and the shard file's sortedness) must equal the union of shard lists | the new test is in exactly one shard, list sorted. In shard-1 the correct slot is between `tests/test_demo5_read_model.py` and `tests/test_demo5_report.py` (`"read_model" < "real_render" < "report"`) |
| 2 | `tests/test_suite_shard_partition.py::test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` (`:392`) | `sum(shard.collected) == unsharded_collected`, and each shard's `collected >=` AST floor of its files (`count_problems`, `:180-195`) | bump shard-1 `collected` by the new file's collected node count and `unsharded_collected` by the same (precedent `a05498dffd`: 275 to 286, 9931 to 9942). Current values: shard-1 286, unsharded 9942 (so after N tests: 286+N, 9942+N). The AST floor counts test functions, so `collected` must be at least that; collected with parametrization is larger |
| 3 | `tests/test_suite_shard_partition.py::test_every_measured_shard_is_under_the_sixty_minute_ceiling` (`:407`) | shard-1 is 2992.53 s measured; the manifest `seconds` field is not re-measured per precedent (a05498dffd left it unchanged) | leave `seconds` unchanged; a new test of a few seconds is far from the 3600 s ceiling |
| 4 | `tests/test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` (`:263`) | only if `tests/suite_estimates.json` is edited: entries must be in the manifest, sorted by path, `seconds` equal to the figure in `summary_line` (regex `_FINAL_RE`, `scripts/suite_shard_tools.py:123`; allowed words include `passed`, `skipped`) | follow precedent a05498dffd: add `{"path": "tests/test_demo5_real_render.py", "seconds": X, "summary_line": "N passed in X.XXs"}` in sorted position, after the file is in the manifest; entry needs at least one `passed`. If the store is present at measurement the summary line is `N passed in X.XXs` (a skip-only run would be rejected: "not a passing run") |
| 5 | `tests/test_lint_line_length_regression.py::test_the_gate_surface_and_the_ruff_config_reach_agree` (`:744`) | **pins the exact count of over-length lines and files under tracked `scripts/*.py`** (`_PINNED_UNGATED_E501_LINE_COUNT`, `_PINNED_UNGATED_E501_FILE_COUNT`), and requires the ungated remainder to be entirely under `scripts/` | the new `scripts/demo5_real_render.py` has NO line over 100 characters (single-token lines excepted), after it is tracked. Lint only that file: `./.venv/Scripts/python.exe -m ruff check scripts/demo5_real_render.py` (E501 selected, `pyproject.toml:29-33`, line-length 100, ruff 0.16.3). Also: no `.py` file may be added under `.planning/` (memory: `.planning/*.py` breaks the lint gate) |
| 6 | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` (named in 77-04 plan as T-77-LL) | gated surface is tracked `src/` + `tests/` `.py` | the new test file has no line over 100 characters, and is tracked (run after the commit) |
| 7 | `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record` (`:746`) | rglob over every `tests/**/*.py`: rule (a) no string constant (or `+`-folded string) containing `v6.7-RISKMVP-CONSUMPTION` or `v6.7-MILESTONE-AUDIT`; (b) no read of fetch real-path attributes; (c) no call of `publish_v67_consumption_record`; (d) no `run/main/replay/publish` call with `repository_root=REPO_ROOT`; (e) unparseable | the new test builds the consumption path as `".planning/" + store.V67_CONSUMPTION_RECORD_NAME` (precedent `tests/test_v67_outcome_record.py:24`; the BinOp with an attribute does not fold, so rule (a) is silent); no literal of the record's name; do not call a function named `run`, `main`, `replay` with `repository_root=REPO_ROOT` (call the driver's functions by other names, e.g. `build_render`) |
| 8 | `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (`:1197`) | rglob over `tests/**/*.py`; rule (q) at `:890-899`: a string constant containing `CONSUMPTION.json` or `AUDIT.md` is refused unless the file is one of its two measured homes, and the fragment `demo1b-riskmvp-` is refused outside four named homes | no string constant in the new test contains the fragments `CONSUMPTION.json`, `AUDIT.md`, `demo1b-riskmvp-` (build the path from `store.V67_CONSUMPTION_RECORD_NAME`; do not put the file name in a docstring-adjacent constant either). Rule (l) (dynamic constructs: `exec/eval/compile/__import__/globals/locals/runpy/importlib/subprocess/sys.modules`) fires only "in a source that binds the run module or carries its name in a string constant" (`:713-715`); the new test should not name `demo1b_run`. Using `runpy` in the new test to load the driver is therefore allowed (precedent `test_suite_shard_six_*`), but keep the test free of the run-module name |
| 9 | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` (`:351`) | scans `git ls-files` union untracked-not-ignored, i.e. the driver, the test, and the record | no token-shaped literal anywhere: do not type `ghp_`-style or `-----BEGIN` shapes; import patterns; the record holds only 64-hex digests and counts (a 64-hex string is not a token shape) |
| 10 | `tests/test_run_service_pins.py`, `tests/test_run_service_crash_matrix.py`, `tests/test_demo0_component_discovery.py`, `tests/test_demo5_purity.py` | pinned prefixes `aa4_ demo1a_ demo1b_ demo2_ demo3_` (`test_run_service_pins.py:36`) apply to `src/hayes_verify/<prefix>*.py`; crash matrix pins `run_service_*` src module names; component discovery walks only `src/hayes_verify`, `schemas`, `contracts`, `generated` (`demo0_component_discovery.py:118-123`); demo5 purity pins the five `EXPECTED_MODULES` | **not affected**: no src file is added and neither new file is in a searched root. D5GOV-01 lists these as the verify-set members for any plan adding a module or test; run them once anyway, the cost is small |
| 11 | `tests/test_suite_shard_completeness_bound.py::test_every_touched_pre_existing_file_and_node_is_on_the_signed_list` | compares `OPENING_COMMIT..BOUND` only (`BOUND = e052f461...`); edits after BOUND are invisible | not affected (Phase 77 edited `suite_shards.json` after BOUND with no change to this test) |
| 12 | `tests/test_demo5_report_hygiene.py::test_the_report_tests_name_no_v67_run_path` (`:277`) and `tests/test_demo5_disclosure_record.py` `FOREIGN_NEEDLES` (`:132`) | apply to named files only (seven report files; the disclosure test's own source) | not affected, because the new test is not in those lists. Do NOT add the new test to either list. Do not edit `tests/demo5_report_support.py` unless needed; if you do, remove nothing and note `report_source_problems` is not run on it |
| 13 | `tests/test_aa4_suite_offline.py` (network-capable imports) and `tests/test_aa4_suite_lint.py` | discover only `aa4_`/`test_aa4_` names | not affected |
| 14 | `tests/test_demo0_summary.py` provenance, byte-pin tests (`test_ems_v2_output_regen.py`), `suite_shards` six-measurement tests | pinned to named files / frozen commits | not affected |

Also required by the carried obligation (not a red test): `tests/test_suite_shard_partition.py` is `TOOLS`-driven and does not read `scripts/demo5_real_render.py`.

No sweep forbids reading `.planning/v6.7-RISKMVP-CONSUMPTION.json` from `scripts/`: every consumption-name sweep enumerates `tests/**` only (`test_v67_consumption_record.py:728-733`, `test_demo1b_consumption_record.py:1176-1181`). No sweep forbids an absolute `C:/temp` path in `scripts/`. In `tests/`, the only absolute-path precedent is `tests/test_v67_outcome_record.py:106` (`"C:/temp/v67-run/store/runs/..."` inside a string); it passes every sweep above. Per-file sweeps with `FOREIGN_NEEDLES` (`"v67" + "-run"`, `"C" + ":/"`, `"retained" + "-parent"`) cover only `test_demo5_disclosure_record.py`'s own source and the seven report files, none of which is new. [VERIFIED: grep of `rglob`, `iterdir`, `ls-files` over `tests/` and read of each sweep's population]

Memory-recorded traps that still apply: "Verification digest stales on shared files" (REQUIREMENTS.md tick before final verifier run), "Consumption-record sweep refuses monkeypatch rebinding" (rule (l) sources: avoid `monkeypatch`, `sys.modules`, `globals`, `importlib` in the new test beside the consumption/run-module names), "In-repo basetemp trips the credential sweep" (never create an in-repo temp dir for the render; the output is `C:/temp/v70-render`), "pytest fixed basetemp collides" (one pytest at a time), "Executor watchdog kills foreground long pytest" (background anything over about a minute; the new test file itself is short).

## Lint contract for scripts/

- Config: `pyproject.toml` `[tool.ruff] line-length = 100`, `[tool.ruff.lint] extend-select = ["E501"]` (default rules plus E501). ruff 0.16.3. [VERIFIED]
- Gated surface: tracked `src/` and `tests/` `.py` files, enforced by the pure-Python sweep `tests/test_lint_line_length_regression.py` (not by ruff). `scripts/` is the "ungated remainder" whose E501 line and file counts are pinned exactly (item 5 above). A new tracked scripts file with any over-length multi-token line raises the pinned count and turns `test_the_gate_surface_and_the_ruff_config_reach_agree` red.
- The memory note "ruff clean is not the lint contract" applies: run `tests/test_lint_line_length_regression.py` after lint, in the plan that commits the driver (after the `git add` so `git ls-files` sees it).
- Lint command for the task: `./.venv/Scripts/python.exe -m ruff check scripts/demo5_real_render.py tests/test_demo5_real_render.py` (explicit files only; never `src tests`, never `--fix`).

## Skip-when-absent test (pattern)

Pattern from `tests/test_v67_outcome_record.py:195-215`: derive the store root, `if not store_root.is_dir(): pytest.skip(f"the local store root {store_root} is absent; it lives outside the repository (D74-08)")`. Constants at module top via `Final`. No environment read.

Plan for `tests/test_demo5_real_render.py`:
- Constants: `STORE_ROOT`, `RETAINED_PARENT`, `RETAINED_CHILD` (`retained-riskmvp-42aa362c`), `RUN_ID`, `EXPECTED_RENDER_SHA256` (pinned after the render, same plan), `EXPECTED_RENDER_BYTES`.
- Committed-tree legs that run anywhere (no skip): the record text cites `EXPECTED_RENDER_SHA256` exactly once (D78-09 separate assertion); the consumption record exists and equals the sha256 the record cites; detector load-bearing plants (membership, re-verification line, limitation, one planted hit per class built at run time; a fixture render must still pass); the driver module loads with `runpy.run_path` and its line-length is fine.
- Store leg (skips with a stated reason when absent): run the driver's pure `build_render(...)` function in memory (no file write), assert two calls are byte-equal, all detectors return `[]`, `sha256 == EXPECTED_RENDER_SHA256`, and (separately) the listing digest of both trees equals the pinned before-values read-only.
- A mutation-style "load-bearing" test for the new membership detector (an in-memory moved control row must be reported; a forged `re-verified` line on a non-set render must be reported). Per CLAUDE.md and memory ("classifier denies on-disk disarm legs"): in-memory only.
- No `pytest.skip` in committed-tree legs (a skip leg elsewhere would hide a red).
- The skip means `test_the_real_render_*` shows `skipped` on machines without the store; the shard run is "N passed, 1 skipped" there, which `_FINAL_RE`/`load_estimates` accept if at least one passes.

## Driver design (what the plan should specify)

1. `build_render(store_root, retained_parent, repository_root) -> RenderResult` pure-ish: reads, renders twice, returns `text`, `sha256`, `byte_size`, `detector_problems` (dict class to count; never text), and `inputs` digests. No write, no subprocess, no environment read. The test calls this.
2. `listing(root) -> str` and `listing_digest(text) -> str`: path-sorted `sha256  relpath` lines (posix relative paths), LF, trailing LF; digest is sha256 of the UTF-8 blob (the same format used for the baselines above, so they are directly comparable).
3. `main(argv)`: refuses unless the output directory does not exist or is empty; computes listing before; calls `build_render`; on any `ReportRefused`/`ReadModelRefused`/`LabelRefused` prints only the code and exits non-zero without writing (D78-06); on any detector hit prints class counts and exits non-zero without writing; writes `C:/temp/v70-render/<name>.md` once with `write_bytes(text.encode("utf-8"))`; recomputes the listing and exits non-zero if it differs; prints sha256, size, both listing digests, and one zero-hit line per check. Avoid `monkeypatch`-style patching and avoid naming the function `run`/`main` in the test's calls with `repository_root=REPO_ROOT` (rule (d)); call it by `build_render`.
4. Output file name: a fixed constant (agent pick). D78-03 only fixes the directory.
5. Porcelain: taken by the executor with `git status --porcelain | wc -l` before and after (current 266). The driver writes nothing in the repo, so the count must be unchanged until the executor itself adds files (take "after" before the first plan commit, then again after the commits with the expected delta named).
6. Interpreter: the driver must be started as `./.venv/Scripts/python.exe scripts/demo5_real_render.py`; it should insert `src` is unnecessary (package is installed editable; measured working) but should assert the shadow check above.
7. The driver must not copy any store byte into the repo: no temp files in the repo, no `--basetemp`, no output under `generated/`, `evidence/`, `.planning/`.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Token/path/store-root detection | new regexes | `redaction_problems` (imports `_KEY_MATERIAL_PATTERNS` and the three credential-sweep regexes) | T-77-62: patterns drift when retyped |
| Percentage and banned-word sweeps | new word lists | `percent_problems`, `banned_word_problems` | The Phase 77 sweep is the ruled one (R76-P4) |
| Section/limitation checks | string searches | `section_problems`, `order_problems`, `limitation_problems`, `empty_section_problems`, `header_order_problems` | Already exercised by 6 fixture runs |
| Reading the store | direct directory walk with filtering | `store.read_run` + `store.read_sealed_files` via `store_records` | Link-free guard, manifest-names-run check; measured byte-equal |
| Hashing | n/a | `hashlib.sha256` | stdlib |
| Re-verification of retained digests | recompute in the driver | rely on `render_report`'s refusal (`_reverify`) plus assert the three `REVERIFIED` rows exist | CR77-WR-01: never cite `claim_mismatches == []` |

## Common Pitfalls

### Pitfall 1: CONTEXT says the retained parent holds `materialised/` directly
**What goes wrong:** the driver reads `retained-parent/materialised/manifest.json`, which does not exist, or globs the child.
**Measured:** the set is `retained-parent/retained-riskmvp-42aa362c/`. **Avoid:** a pinned child constant; test asserts the child directory name; listing covers the whole parent.

### Pitfall 2: Treating `claim_mismatches == []` as assurance
Covered above (CR77-WR-01/03, VER77-W-1). The membership check, re-verification-line check, limitation check and section check over the real text are what closes W-1; the record must list those checks, not the checker result.

### Pitfall 3: No membership detector exists
D78-07 names "control membership" but nothing in tests implements it (grep of `tests/test_demo5_report*.py` helper list shows none). It is new code and therefore needs its own load-bearing test (a moved row reported; a control missing from every section reported). It must derive truth from the read model, not from the render's own placement.

### Pitfall 4: Over-length line in the new script
A tracked `scripts/*.py` with one 101-character multi-token line changes the pinned ungated E501 counts and reddens `test_the_gate_surface_and_the_ruff_config_reach_agree` with a message about "new E501 debt entered scripts/". Check with ruff on that file and run the gate after `git add`.

### Pitfall 5: Real-path or record-name literals in tests/
`test_v67_consumption_record.py` rule (a) and `test_demo1b_consumption_record.py` rule (q) each read every `tests/**/*.py` string constant. Build the consumption path from `store.V67_CONSUMPTION_RECORD_NAME`; never write `CONSUMPTION.json`, `AUDIT.md`, `v6.7-RISKMVP-CONSUMPTION`, `demo1b-riskmvp-` as a literal.

### Pitfall 6: Windows text-mode newline on write
`Path.write_text` on Windows translates `\n` to `\r\n`, so the written file's sha256 would differ from the in-memory text's. Write bytes. The record's sha256 is of the written file; assert `sha256(read_bytes(output)) == sha256(text.encode("utf-8"))` after writing.

### Pitfall 7: "Hashes only" breached by diagnostics
A detector message that echoes the matched text, an assertion message with `{text!r}`, or a `pytest` failure diff of the render would put record text into logs and, if committed, into the repo. Assert on `problems == []` where problems are class names (as `redaction_problems` already guarantees) and never include `text` in an assertion message.

### Pitfall 8: Import side effects
Importing `demo5_report_support` loads other test modules and `pytest`; under `-p tests.aa4_suite_netblock` nothing here opens a socket. Do not import them at module top of the driver if it will be loaded by `runpy` in the test (import lazily inside functions), so the test's collection stays cheap.

### Pitfall 9: Memory-listed environment traps
Interpreter binding (never bare `python`); Git Bash can crash at start-up (exit 5, nothing ran: confirm the output file, use PowerShell); a Bash `cd` persists across calls (use absolute paths); `git show text=True` decodes cp1252 (compare bytes); `gsd-sdk commit` with empty `--files` stages all of `.planning/` (always pass explicit paths, audit `git show --name-status`); `state.*`/`roadmap.*`/`requirements.*`/`phase.*` verbs are denied by the guard (tick REQUIREMENTS D5REAL-01 by hand after the final verifier run, with the derivation).

## Code Examples

### Sorted listing and digest (stdlib; format matches the baselines above)
```python
# Source: this research's probe5; format is an agent pick under D78 "Claude's Discretion"
import hashlib
from pathlib import Path

def listing(root: Path) -> str:
    rows = [
        hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.relative_to(root).as_posix()
        for p in sorted(x for x in root.rglob("*") if x.is_file())
    ]
    return "\n".join(rows) + "\n"

def listing_digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()
```

### Inputs to `render_report` for the real run
```python
# Source: tests/demo5_report_support.py:89-112, tests/demo5_run_fixtures.py:99-113 (patterns), measured on the real store
records = support.store_records(STORE_ROOT, REPO_ROOT, RUN_ID)          # read-only readers
inputs = report.run_inputs(records)                                      # package/manifest/terminal/events
retained = (
    (CHILD / "materialised" / "manifest.json").read_bytes(),
    (CHILD / "retained_index.json").read_bytes(),
)
text = report.render_report(
    **inputs,
    fixture_manifest=(REPO_ROOT / "tests/demo3_run_fixtures/clean/manifest.json").read_bytes(),
    retained_set=retained,
    consumption=(REPO_ROOT / ".planning" / store.V67_CONSUMPTION_RECORD_NAME).read_bytes(),
)
assert text == report.render_report(**inputs, fixture_manifest=..., retained_set=retained, consumption=...)
```
(In the driver the file reads are plain `Path.read_bytes`; the `scripts/` driver is outside every sweep that bans file calls, `report_source_problems` is applied to `demo5_report.py` and `demo5_citations.py` only, `test_demo5_report_hygiene.py:246-250`.)

## State of the Art

| Old Approach | Current Approach | Impact |
|--------------|------------------|--------|
| Checker-only assurance (Phase 77) | Render-time refusal (D77-03) plus independent structural detectors over the written text | Closes CR77-WR-01/03 and VER77-W-1 on real data |
| Real values trusted from fixtures | Fixtures shaped from measured real values (memory) | The real run should reproduce 14/2/1/4 and SEALED; any difference is a STOP |

## Runtime State Inventory
Not a rename/refactor/migration phase. Omitted.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Output file name is a fixed constant of the driver's choosing (agent pick) | Driver design | None; D78-03 fixes only the directory |
| A2 | Adding a suite_estimates entry is expected (precedent a05498dffd) though no test requires it | Tests that turn red #4 | Low: an omitted entry is not asserted red by any test found; `assign` only refuses untimed files with no estimate |
| A3 | `seconds` of shard-1 stays unchanged (precedent) | Tests that turn red #3 | Low |
| A4 | Pinned unmodified lists in `tests/test_demo5_report_hygiene.py` and `test_demo5_disclosure_record.py` need not name the new files | #12 | Low: read, both lists are explicit |
| A5 | I did not run `render_report`, so rendered-claim citations on real data (store-relative paths, JSON pointers) are unchecked against redaction/percent detectors beyond the fixture runs | Measured: no refusal expected | Medium-low: a hit is a STOP under D78-06, not a plan defect |
| A6 | Full-suite behaviour of the new test file in a shard run was not measured (full suite is hours; one pytest at a time) | Validation | Low |

All other claims in this document were measured or read this session.

## Open Questions (RESOLVED)

1. **Shard-1 vs a lighter shard.**
   - What we know: shard-1 is 2992.53 s of 3600 s; the new file is seconds.
   - What's unclear: whether the developer prefers it with the other `demo5` tests.
   - Recommendation: shard-1, after `test_demo5_read_model.py` (alphabetical, grouped with demo5); agent pick, P4. RESOLVED: adopted as AP78-06 (78-01-PLAN.md): shard-1, between `test_demo5_read_model.py` and `test_demo5_report.py`.
2. **Where the membership helper lives.**
   - What we know: the driver can import from `tests/`, but a `tests/` helper must not import the driver (circular/awkward) and tests cannot `import scripts`.
   - Recommendation: define it in the driver (`runpy`-loaded by the test), with its load-bearing test in `tests/test_demo5_real_render.py`. RESOLVED: adopted in 78-01 Task 1/2 (helper defined in the driver; in-memory load-bearing test).
3. **`claim_mismatches` as an extra defence.** Running it is harmless (needs `store_map` that `support.store_records` already provides) but must never be recorded as assurance. Recommendation: run it, assert `[]`, and do not list it among the record's evidential checks. RESOLVED (recommendation not adopted): AP78-03 (78-01-PLAN.md), the checker is not run at all, so it cannot be cited as proof (CR77-WR-01); D77-03 rests on `render_report`'s render-time refusal.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | driver, tests | yes | 3.12.10 | none (T-1-28) |
| ruff | lint of two files | yes | 0.16.3 | none |
| `C:/temp/v67-run/store` | real render | yes | 11 files | none (render cannot proceed) |
| `C:/temp/v67-run/retained-parent` | real render | yes | 14 files | none |
| `.planning/v6.7-RISKMVP-CONSUMPTION.json` | label case | yes | sha256 `4f51dab4...5477` | none |
| `C:/temp/v70-render/` | output | no (created by the driver) | none | create at render time |
| git | porcelain/HEAD | yes | HEAD `a7524d6d65`, porcelain 266 | none |

**Missing, blocking:** none. Network access: none needed or permitted.

## Validation Architecture

(`.planning/config.json` has no `workflow.nyquist_validation` key, so the section is enabled.)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.x (`pyproject.toml:18`), run as `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>` |
| Config file | `pyproject.toml` (`testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"`; never pass `--basetemp`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_real_render.py` |
| Full suite command | not run in this phase (hours; Q4 short route, Phase 76/77 precedent); background only, one pytest at a time |

### Phase Requirements to Test Map
| Req ID / SC | Behavior | Test Type | Automated Command | File Exists? |
|-------------|----------|-----------|-------------------|-------------|
| D5REAL-01 / SC2 | re-render matches pinned sha256 when the store is present; skip with stated reason otherwise | integration (store leg) | `... -m pytest -q -p tests.aa4_suite_netblock tests/test_demo5_real_render.py::test_the_real_render_matches_the_pinned_sha256` | no, Wave 0 |
| D5REAL-01 / SC2 | the record cites exactly the pinned sha256 (one occurrence) and the cited input digests equal the live ones where present | unit over committed text | `...::test_the_record_cites_the_pinned_render` | no, Wave 0 |
| D5REAL-01 / SC1 | listing digests of store and retained set unchanged by the render | store leg | `...::test_the_inputs_are_unchanged_by_the_render` (skip when absent) | no, Wave 0 |
| D5REAL-01 / SC1 | porcelain count equal before/after; no store byte in repo | executor task command + named assertion | `git status --porcelain` count equality asserted in the task; `git diff --quiet -- src tests/suite_shards.json`-style audit of staged names (exact path list) | n/a (command) |
| D5REAL-01 / SC3 | no fetch, run, network, push, merge, dispatch, activation or promotion | code inspection + sweeps | `tests/test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`; `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`; the driver imports no network module (a test asserts the driver's import set is a subset of an allowlist, loaded by `runpy`) | existing + new |
| CR77-WR-02 / D5RED-01 on real data | redaction and no-percentage detectors, each with a planted control | unit | `...::test_each_detector_fires_on_a_plant_and_passes_the_fixture_renders` | no, Wave 0 |
| VER77-W-1 | section, limitation, membership, re-verification-line detectors, each load-bearing in memory | unit | `...::test_the_membership_check_is_load_bearing` etc. | no, Wave 0 |
| D5DET-01 on real data | two renders byte-equal | store leg | `...::test_two_real_renders_are_byte_identical` (skip when absent) | no, Wave 0 |
| D5GOV-01 | new file in exactly one shard, counts sum, estimates closed | existing | `tests/test_suite_shard_partition.py` + `tests/test_suite_shard_six_tools.py::test_the_estimates_file_is_closed_and_each_seconds_matches_its_summary_line` | yes |
| Lint | no over-length line in new files; ungated pin intact | existing | `tests/test_lint_line_length_regression.py` (after the commit) + `ruff check` on the two files | yes |

### Sampling Rate
- Per task commit: the new test file plus the shard partition file (`tests/test_suite_shard_partition.py`), the estimates test, and the two consumption sweeps (`test_v67_consumption_record.py::test_no_test_writes_the_real_v67_record`, `test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`) and the credential sweep.
- Per wave merge: add `tests/test_lint_line_length_regression.py`, `tests/test_run_service_pins.py`, `tests/test_demo0_component_discovery.py`, `tests/test_demo5_purity.py`, `tests/test_demo5_report_hygiene.py` (once; the render-reading test then drops out of later verify sets per D78-10 / R75-01b).
- Phase gate: the verify set above green; the one real render performed by the executor with the before/after evidence; `78-VERIFICATION.md` by the verifier (remember: verifier probes values, not missing fields; do not let it be the only audit). Full suite deferred (disclosed), as in Phases 76/77.

### Wave 0 Gaps
- [ ] `scripts/demo5_real_render.py`: driver (create)
- [ ] `tests/test_demo5_real_render.py`: constants, skip-when-absent legs, load-bearing plants, record-citation test (create)
- [ ] `tests/suite_shards.json`: add the file in shard-1 sorted position; bump `collected` (shard-1) and `unsharded_collected`
- [ ] `tests/suite_estimates.json`: estimate entry (precedent)
- [ ] Pre-registered figures recorded in the plan before the render (table above)
- [ ] Framework install: none

## Security Domain

`security_enforcement` is not set to false in config; included.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential is held or used; the render makes no network call |
| V3 Session Management | no | none |
| V4 Access Control | yes (local FS) | read-only access to the two trees; assert unchanged listings; output outside both trees and outside the repo |
| V5 Input Validation | yes | the read model/labels/report refuse malformed or unbound inputs by code; driver does not parse record text itself |
| V6 Cryptography | yes (integrity) | sha256 over bytes via `hashlib`; no key material; chain is keyless by design (ruled limitation) |

### Known Threat Patterns for this phase

| Pattern | STRIDE | Standard Mitigation (name the enforcing check in the plan) |
|---------|--------|---------------------|
| Store bytes or record text copied into the repo or record | Information disclosure | `tests/test_demo5_real_render.py::test_the_record_holds_hashes_and_counts_only` (to be created by the test-scaffold task: record contains only 64-hex digests, integers, fixed headings; no claim pattern, no `` ` ``-delimited store citation) plus the executor's `git show --name-status` audit |
| Absolute path / store root / token in the render | Information disclosure | `redaction_problems` on the real text (driver) and `...::test_each_detector_fires_on_a_plant_and_passes_the_fixture_renders` |
| Input mutation by the render | Tampering | listing digest equality before/after in the driver (non-zero exit) and `...::test_the_inputs_are_unchanged_by_the_render` |
| Shadowed `hayes_verify` (T-1-28) | Spoofing | driver asserts `hayes_verify.__file__` is under the repo `src/`; `./.venv/Scripts/python.exe` only; test `...::test_the_driver_refuses_a_shadowed_package` (in-memory) |
| Render writes only when every check is clean | Tampering/Repudiation | `...::test_the_driver_writes_nothing_on_a_refusal_or_a_hit` (in-memory with a temp output dir under pytest `tmp_path`, never in repo; D78-06) |
| Output dir holds an earlier file (second render) | Repudiation | driver refuses a non-empty output dir; named test with a planted file |
| New file unassigned/stale counts; over-length line | DoS/Tampering | `test_every_test_file_is_assigned_to_exactly_one_shard`, `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor`, `test_the_gate_surface_and_the_ruff_config_reach_agree` |
| Protected worktree disturbed (T-1-11) | Tampering | porcelain count before/after asserted equal in the executor task; explicit-path commits and `git show --name-status` audit |

Human checkpoint: D78-06's STOP-and-ask is a developer ruling; it is never auto-approved and never recorded unperformed (CLAUDE.md § Human checkpoints).

## Sources

### Primary (HIGH confidence, all read or measured in this session)
- `src/hayes_verify/demo5_report.py` (:1-620), `demo5_read_model.py` (:96-125, :354-455), `demo5_labels.py` (:96-473), `run_service_store.py` (:258-340, :620-716)
- `tests/demo5_report_support.py`, `tests/demo5_run_fixtures.py`, `tests/test_demo5_report.py` (:160-300), `tests/test_demo5_report_hygiene.py`, `tests/test_demo5_disclosure_record.py` (:60-135, :289-376), `tests/test_v67_outcome_record.py`, `tests/test_v67_consumption_record.py` (:560-845), `tests/test_demo1b_consumption_record.py` (:660-900, :1160-1210), `tests/test_lint_line_length_regression.py` (:740-846), `tests/test_suite_shard_partition.py`, `tests/test_suite_shard_six_tools.py`, `tests/test_suite_shard_completeness_bound.py`, `tests/suite_shards.json`, `tests/suite_estimates.json`, `scripts/suite_shard_tools.py` (:123, :395-425), `scripts/claude_hooks/guard.py`, `src/hayes_verify/demo0_component_discovery.py` (:118-123), `pyproject.toml`
- `git show a05498dffd` (Phase 77 plan 04 precedent for shard/estimate edits)
- Real store, read-only: `C:/temp/v67-run/store`, `C:/temp/v67-run/retained-parent` (listing, hashes, in-memory read-model and re-verification probes; scratch scripts under the session scratchpad, not in the repo)
- `.planning/phases/78-the-one-real-render/78-CONTEXT.md`, `.planning/REQUIREMENTS.md`, `.planning/v7.0-MILESTONE-START-RULINGS.md` (Q2, Q10), `.planning/v7.0-CLEANUP-LIST.md` (CR77-WR-01..03, VER77-W-1), `77-VERIFICATION.md` (W-1), `77-04-PLAN.md` (threat-model precedent)

### Secondary / Tertiary
- None. No web or library documentation was needed.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, no external packages, all in-repo APIs read.
- Architecture: HIGH, driver/test design follows measured patterns and precedents.
- Pitfalls and red-test list: HIGH for the tests read and named; MEDIUM for completeness over the whole ~600-file `tests/` tree (I enumerated every population sweep found by grep of `rglob`, `iterdir`, `ls-files`; a sweep I did not find would only surface in the full suite, which this phase does not run, so the plan's per-wave verify set should include the named sweeps).
- Real-data refusal risk: HIGH that the read model and re-verification accept the real data; MEDIUM on the rendered claim text against the detectors (not rendered here by instruction).

**Research date:** 2026-12-08
**Valid until:** until the store, the renderer, or the sweeps change (renderer/sweeps are frozen by Phase 77 close; treat as valid for this milestone)
