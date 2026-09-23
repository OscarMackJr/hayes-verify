# Phase 26: Assessment Package & Orchestration Entry Point - Research

> ## ⚠ MEASUREMENT CORRECTION — read before acting on any `strict=True` / `RuntimeError` advice below
>
> **Added by the orchestrator on 2026-09-23, after independently reproducing the Pitfall 1 finding.**
> The finding is **half right**, and the half that is wrong is the prescriptive half.
>
> **CONFIRMED:** `Path.resolve()` does not raise on a junction or symlink cycle. A non-existent
> leaf beyond a cycle silently resolves to a truncated, non-existent path. A confinement helper
> relying on non-strict `resolve()` cannot detect a cycle. That part stands.
>
> **REFUTED:** the claim that *"only `Path.resolve(strict=True)` detects it, and it raises
> `RuntimeError`"*. **Neither mode detects a cycle.** Measured on this exact build
> (Python 3.12.10, win32), with both a `_winapi.CreateJunction` cycle and a **true `symlink_to`
> cycle**:
>
> | Path through a two-node cycle | `resolve(strict=False)` | `resolve(strict=True)` |
> |---|---|---|
> | existing dir, 3 hops | returns a real dir, no raise | returns a real dir, no raise |
> | existing dir, **40 hops** | returns a real dir, no raise | returns a real dir, no raise |
> | non-existent leaf | returns truncated path, no raise | **`FileNotFoundError`** (an `OSError`) |
>
> `RuntimeError` was **never raised**, at any depth, for junctions or for real symlinks. The only
> exception observed is `FileNotFoundError`, which fires for *any* absent leaf and therefore says
> nothing about cycles.
>
> **Consequence for planning.** A cycle refusal built on `resolve(strict=True)` + `except
> RuntimeError` would **never fire**. One built on `except OSError` would "pass" on any absent
> path — a vacuous control that reads like a control, which is precisely what CLAUDE.md's
> threat-model rule exists to prevent. Every `RuntimeError` prescription below is **superseded by
> this block**, including Pitfall 1's "How to avoid", the code example, and the threat-model row.
>
> **What PACKAGE-01 actually needs.** The cycle leg cannot be delegated to `resolve()` at all. The
> planner must choose and name an explicit mechanism, and prove it fires with a negative control.
> Candidates, none yet validated in this tree:
> - a bounded traversal with an explicit hop limit, refusing beyond N links;
> - manual walking with `Path.is_symlink()` and a visited set of already-seen real paths;
> - `os.stat()` identity tracking via `st_dev`/`st_ino` (verify these are meaningful on Windows for
>   the relevant path kinds before relying on them — that is unverified here).
>
> **Also measured:** creating a true symlink **succeeded without administrator rights** on this
> account (Developer Mode is evidently enabled). Do not assume that holds for every account or for
> CI. If a symlink-cycle test is written, it needs a skip-or-fail decision for accounts that cannot
> create symlinks — and that decision must be explicit, because a silently-skipped refusal test is
> another vacuous control.
>
> The junction leg is unaffected by the privilege question: `_winapi.CreateJunction` needed no
> elevation here.


**Researched:** 2026-09-23
**Domain:** Atomic, confined filesystem writes on Windows (path traversal / junction / symlink-cycle
refusal); deterministic byte-identical JSON packaging; orchestration composition over five existing
Phase 21-25 seams.
**Confidence:** HIGH for the reusable code precedents (all read at HEAD `2bca79e1a9` and, for the
symlink/junction claims, independently re-measured in this session); MEDIUM-LOW for anything that
depends on real-clock timing (flagged inline); the four D26-01..04 rulings are LOCKED and not
re-researched.

## Summary

This phase has two real risk surfaces, and both already have strong precedent in the tree — but
neither precedent is a drop-in fit, and one of them (the symlink/junction-cycle refusal) has a
**measured, load-bearing gap** that every existing "confinement" helper in this codebase shares.

The **atomic seal** should compose two precedents that today live in different modules and have
never been combined: (1) the `.tmp`-write-plus-`os.replace`-with-unlink-on-failure pattern that
seven `demo0_*`/`demo1a_reconciliation.py` writers already use verbatim, and (2) a confinement
check in the shape of `aa4_run_record_sink._require_in_root` / `demo0_report._citation_resolves_
inside_citable_dir` (`Path.resolve()` + `.parents` membership, never a string-prefix test). Neither
existing confinement helper, however, actually detects a symlink or junction **cycle**: both call
`Path.resolve()` with the Python default `strict=False`, and this session's own measurement (see
Pitfall 1) shows that on this Windows/Python 3.12.10 build, non-strict `resolve()` does **not**
raise on a real two-node cycle — it silently returns a truncated, non-existent path. Only
`Path.resolve(strict=True)` detects it, and it raises `RuntimeError` (not `OSError`), which neither
existing `except` clause catches. PACKAGE-01's writer must add this leg; copying the existing
pattern unchanged would ship a refusal that looks tested but silently never fires for the one
condition it's named for — exactly the CLAUDE.md defect class this milestone exists to catch.

For **determinism**, `demo1a_contracts.canonical_json_bytes`/`document_sha256` already delegate to
`aa4_run_record_sink.serialize_record` (`json.dumps(record, indent=2, sort_keys=True) + "\n"`, D7's
canonical form) — this phase should call these functions, never restate the serializer. The real
exposure is not the serializer; it's (a) forgetting `newline="\n"`/binary-mode when the bytes are
actually written to disk on Windows, and (b) the package schema's `utc_timestamp` format being
**whole-second precision only** (`YYYY-MM-DDTHH:MM:SSZ`, no fractional seconds) — meaning
PACKAGE-03's "non-vacuous volatile allowlist" test cannot safely rely on real wall-clock timing to
prove `started_at_utc`/`finished_at_utc` differ across two runs; it needs an injected/fake clock
seam to force a difference deterministically, mirroring `aa4_run_record_sink.FixedInstantClock`.

**Primary recommendation:** Build a new `demo1a_assessment_package_writer.py` (or similar; naming is
Claude's discretion) that (1) reuses `serialize_record`/`canonical_json_bytes` for content, (2)
reuses the `.tmp`+`os.replace`+unlink-on-failure shape from `demo1a_reconciliation.write_markdown`
in binary mode, and (3) implements its own `_require_in_confined_root` with `Path.resolve(strict=
True)` and an `except (OSError, ValueError, RuntimeError)` — the one addition every existing
precedent is missing. Reuse `strip_volatile_fields` from `demo0_summary.py` by import (a new
pointer tuple, not a new function) for PACKAGE-03. Build the entry point as a thin composition over
five already-shipped seams (target resolution, profile consumption, applicability resolution,
collectors, evaluators) plus the new writer, never touching `cli.py`/`orchestration.py`.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| PACKAGE-01 | Atomic seal under a confined root; refuses path traversal, case-variant junction escape, symlink cycle | § Don't Hand-Roll, Pitfall 1 (measured symlink-cycle gap), Code Examples 1-2 |
| PACKAGE-02 | Golden packages under tracked fixtures path; run output under gitignored `evidence/demo1a_runs/`; credential-sweep coverage test | § Architecture (storage), Pitfall 5 (sweep tuple widening), Pitfall 6 (`.gitattributes` `-text` pin) |
| PACKAGE-03 | Byte-identical canonical JSON except a pinned, non-vacuous volatile allowlist; unsorted-order RED leg | § Determinism inventory, Pitfall 2 (whole-second timestamps), Code Examples 3 |
| ENTRY-01 | One entry point, library fn + `python -m`, JSON to stdout and file; `cli.py`/`orchestration.py` byte-unchanged | § Architecture (pipeline), Code Examples 4 (byte-unchanged pin pattern) |
| ENTRY-02 | Replay re-executes from the manifest and reproduces results under PACKAGE-03's rule | § Architecture, Open Questions 1-2 |
</phase_requirements>

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Package serialization (canonical JSON, digest) | Library (pure function) | — | `demo1a_contracts.canonical_json_bytes`/`document_sha256` already own this; reuse, never restate |
| Atomic, confined filesystem write | New writer module (filesystem-capable, deliberately impure) | — | Mirrors `aa4_run_record_sink.py`'s "single deliberately-impure module" precedent |
| Pipeline composition (contract -> profile -> applicability -> acquisition -> collectors -> evaluators -> seal) | New entry-point module (filesystem/process-capable) | — | Everything it composes already exists; this module adds no new business logic |
| Volatile-field stripping for replay comparison | Library (pure function, imported from `demo0_summary`) | — | `strip_volatile_fields` is generic over any `(record, pointers)`; only the pointer tuple is new |
| `python -m` CLI surface | New entry-point module's `__main__` block | — | D26-02: shares one implementation with the library function |
| Collectors / evaluators (unchanged) | Pure library (no filesystem, no network, no subprocess) | — | Phase 25 OQ1 boundary; this phase must not widen it (§ Pitfall 4) |

## Existing Code Insights (with exact locations)

### The atomic-write precedent (directly reusable shape)

`demo1a_reconciliation.write_markdown` (lines 2097-2119) and the byte-identical pattern in
`demo0_report.py:1083-1094`, `demo0_summary.py:2514-2542`, `demo0_component_reuse_matrix.py:1197-
1218`, `demo0_external_target_criteria.py:535-555`, `demo0_control_support_matrix.py:2161-2181`,
`demo0_execution_path_reconciliation.py:430-444,1811-1830`:

```python
# demo1a_reconciliation.write_markdown, lines 2105-2119 (verified read)
output_path = Path(output_path)
output_path.parent.mkdir(parents=True, exist_ok=True)
data = text.encode("utf-8")           # or serialize_record(...).encode("utf-8") for JSON
tmp_path = output_path.with_name(output_path.name + ".tmp")
try:
    with tmp_path.open("wb") as handle:      # binary mode: no newline translation, ever
        handle.write(data)
    os.replace(tmp_path, output_path)
except BaseException:
    try:
        tmp_path.unlink()
    except FileNotFoundError:
        pass
```

This is a **seven-instance, load-bearing house style** — the writer should copy this shape exactly
(binary-mode write, `.tmp` sibling, `os.replace`, unlink-on-any-exception). It has **no confinement
check of its own** — every existing caller trusts `output_path` because it is built from a fixed,
already-trusted constant, never from external input. PACKAGE-01 needs to add the confinement leg
this pattern has never needed before.

### The confinement precedent (reusable shape, missing one leg)

`aa4_run_record_sink._require_in_root` (lines 83-98) and `demo0_report._citation_resolves_inside_
citable_dir` (lines 336-348) both use `Path.resolve()` (non-strict) plus `.parents` membership —
deliberately **not** a string-prefix test, because a sibling directory whose name textually extends
the confined one (`generated/demo-sibling` vs `generated/demo`) would wrongly pass a prefix check.
Both are read/write-refusal helpers, not just readers — `aa4_run_record_sink` is a **writer**
(`RunRecordSink.__call__`), so this precedent already answers the CONTEXT.md's open question: it
IS reusable in shape for a writer, not merely a reader convention.

```python
# aa4_run_record_sink._require_in_root, lines 83-98 (verified read)
def _require_in_root(candidate: Path, root: Path, error: type[RuntimeError]) -> Path:
    resolved_root = root.resolve()
    resolved_candidate = candidate.resolve()
    if resolved_candidate != resolved_root and resolved_root not in resolved_candidate.parents:
        raise error(...)
    return resolved_candidate
```

**Where it falls short for PACKAGE-01's third leg (symlink cycle) — measured, not assumed.** See
Pitfall 1 below. Both existing helpers must be extended (or a new one written) with `strict=True`
and an added `RuntimeError` catch to actually close the cycle leg.

### The Windows junction/symlink test-construction precedent

`tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_
is_refused` (lines 348-399) is the only place in the tree that creates a real directory link on
Windows for a test, and it is the correct template for PACKAGE-01's three negative controls:

```python
# tests/test_demo0_report.py, lines 365-385 (verified read) — junction first, symlink fallback,
# fail loudly (never skip silently) if neither works.
link = inside_dir / "link"
junction_error: Exception | None = None
symlink_error: Exception | None = None
try:
    import _winapi
    _winapi.CreateJunction(str(sibling_dir), str(link))
except Exception as exc:
    junction_error = exc
    try:
        os.symlink(sibling_dir, link, target_is_directory=True)
    except OSError as exc2:
        symlink_error = exc2
if junction_error is not None and symlink_error is not None:
    pytest.fail(f"could not create a directory link: junction failed with {junction_error!r}, "
                f"symlink failed with {symlink_error!r}")
```

**Why junction-first matters, empirically confirmed this session:** `_winapi.CreateJunction` never
needs elevated privilege on Windows. `os.symlink` succeeded unprivileged in *this* dev environment
(Developer Mode is evidently enabled), but that is an environment property, not a guarantee — a CI
runner without Developer Mode enabled and without admin rights would fail `os.symlink` outright.
The junction-first-fallback-to-symlink-then-fail-loud shape is the only construction in this tree
proven to work across both cases, and PACKAGE-01's tests should copy it exactly rather than
hard-coding one mechanism.

### The canonical-serialization and digest precedent (directly reusable, do not restate)

`demo1a_contracts.py:515-530` (verified read):

```python
def canonical_json_bytes(document: dict) -> bytes:
    """Delegates to aa4_run_record_sink.serialize_record (D21-05)."""
    return serialize_record(document).encode("utf-8")

def document_sha256(document: dict) -> str:
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
```

`aa4_run_record_sink.serialize_record` (lines 101-109) is `json.dumps(record, indent=2, sort_keys=
True) + "\n"`. This is D7's canonical form (`schemas/demo1a_assessment_package.schema.json`'s
`run_manifest.canonical_json_form` is a schema `const`: `"JSON_SORT_KEYS_INDENT_2_LF"` — this is
itself a **non-volatile, constant** field, never on the allowlist). **The package writer and the
replay comparison must both call these two functions, never re-derive serialization.**

### `strip_volatile_fields` — exact signature and behaviour (item 4 of the brief)

`demo0_summary.py:1589-1601` (verified read, full text):

```python
def strip_volatile_fields(record: dict, pointers=VOLATILE_FIELD_POINTERS) -> dict:
    """A deep copy of `record` with each pointer in `pointers` (RFC 6901) removed from the copy.
    Raises Demo0SummaryInvalidError if a pointer does not resolve to a present location."""
    stripped = copy.deepcopy(record)
    for pointer in pointers:
        try:
            _delete_json_pointer(stripped, pointer)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise Demo0SummaryInvalidError(
                f"strip_volatile_fields: pointer does not resolve: {pointer!r}: {exc}"
            ) from exc
    return stripped
```

`pointers` **defaults** to the module-global `VOLATILE_FIELD_POINTERS` (a `demo0`-shaped frozenset:
`/reconciliation_evidence/built_at_utc`, four `ems_dirty_path_count`-shaped pointers, etc. — none of
which exist in an assessment package). **This function is generic over any dict and any pointer
tuple** — `_delete_json_pointer` (lines 1568-1586) does plain RFC 6901 token walking with no
`demo0`-specific assumption. It is directly reusable by calling
`strip_volatile_fields(package, pointers=PACKAGE_VOLATILE_FIELD_POINTERS)` with a **new** tuple:

```python
PACKAGE_VOLATILE_FIELD_POINTERS: Final[frozenset[str]] = frozenset({
    "/run_manifest/run_id",
    "/run_manifest/started_at_utc",
    "/run_manifest/finished_at_utc",
})
```

**Raise behaviour cuts both ways (CONTEXT.md's own flag, confirmed by reading the code):** if the
sealed package ever omits one of these three pointers, `strip_volatile_fields` raises
`Demo0SummaryInvalidError` rather than silently no-oping. This is correct per D3, but it means the
package writer must **always** emit `run_manifest.run_id`, `started_at_utc` and `finished_at_utc` —
which the schema's own `required` list on `run_manifest` (`run_id`, `started_at_utc`,
`finished_at_utc`, `hayes_commit`, `canonical_json_form`) already enforces at the schema level, so
this is belt-and-suspenders rather than a new risk.

**Import-closure cost of reusing this function, disclosed:** `demo0_summary.py` is a heavy module —
its own import block (`demo0_summary.py:37-52`, verified read) includes `argparse`, `os`, `sys`,
`stream_git_object_provider` (a subprocess-capable git reader) and several `demo0_control_support_
matrix` names. Importing `strip_volatile_fields` from it pulls this entire transitive closure into
whichever module imports it. This is **not disqualifying** — `demo1a_contracts.py` already imports
`aa4_run_record_sink` (a different Phase-4 module) for `serialize_record`, so cross-phase reuse of a
non-`demo1a_` verified module is established precedent — but no `demo1a_` module has imported
`demo0_summary` before. If the planner wants a lighter closure, the four-line `_delete_json_pointer`
body could instead be duplicated with attribution rather than imported; either is defensible, and
this is Claude's discretion, not a developer ruling.

### The entry point's composition inputs (five existing seams, all already shipped)

1. `demo1a_target_resolution.require_resolved_target(contract, *, registry)` (`demo1a_target_
   resolution.py:293-305`) — returns `contract` unchanged or raises `TargetResolutionRefusedError`
   carrying an exact refusal code.
2. `demo1a_profile_consumption_gate.require_consumable_profile(profile, *, repository_root,
   reachable_from)` (`:376-389`) — returns `profile` unchanged or raises `ProfileConsumptionRefusedError`.
3. `demo1a_applicability_resolution.resolve_every_control(*, ems_commit, ems_repository_root,
   target_classification=None)` (`:1014-...`) — returns a tuple of applicability records, one per
   EMS control, in document order.
4. `demo1a_control_collectors.assemble_control_evidence(*, profile_provider, target_provider,
   repository_evidence_provider, platform_evidence_provider)` (`:402-459`) — composes
   `demo1a_evidence_acquisition.acquire_repository_evidence` internally and calls each control's
   collector by name; returns `{schema_version, module, mode, acquisition_state,
   acquisition_primary_reason, missing_paths, control_evidence}`.
5. `demo1a_control_evaluators.evaluate_every_control(*, collected, applicability_records)`
   (`:848-919`) — returns `{schema_version, module, control_results, unresolved_conditions,
   input_problems, run_status}`. **`control_results` is already the frozen, schema-shaped
   `control_result` builder's output** (`control_id`, `control_version`, `outcome`, `rationale`,
   `evidence_citations`, `applicability_rule_citations`, `authority_gap_reason`, `provenance`) —
   the writer should pass these through into the package's `control_results` array with **no
   transformation**, per the "frozen control_result builder" note in 26-CONTEXT.md's canonical refs.

`demo1a_evidence_acquisition.acquire_repository_evidence`'s `records` member (`:664-...`, verified
read) is "the merged tuple, repository records first and platform records second... empty whenever
the acquisition is refused" — this maps directly onto the package's `evidence_records` array.

### System Architecture Diagram

```
target contract (input, JSON)          approved profile (Phase 23, on disk)
        |                                        |
        v                                        v
require_resolved_target()  <-- registry   require_consumable_profile()
        |  (raises on refusal)                   |  (raises on refusal)
        |                                         |
        +-------------------+--------------------+
                             |
                    [ENTRY POINT catches refusal here --
                     builds a NO_CONTROL_RESOLVED package
                     with zero control_results, skips the
                     rest of the pipeline]
                             |
                 (only on success, continue)
                             v
       resolve_every_control()  --> applicability_records (per-control tuple)
                             |
                             v
     assemble_control_evidence()  --> collected (acquisition_state, control_evidence)
                             |
                             v
       evaluate_every_control(collected, applicability_records)
                             |
                             v
             {control_results, unresolved_conditions, run_status}
                             |
                             v
         [NEW: package writer] compose run_manifest / target_binding /
         authority_binding / evidence_records / per_state_counts /
         known_limitations  -->  canonical_json_bytes()  -->
         .tmp write (binary) + confinement check (strict=True) + os.replace
                             |
              +--------------+---------------+
              v                               v
   tests/fixtures/demo1a/golden/<n>/    evidence/demo1a_runs/<run_id>/
   package.json  (tracked, committed)   package.json  (gitignored)
```

A reader can trace the primary use case (fixture target -> sealed package) top to bottom by
following the arrows; the bracketed refusal shortcut is the path D26-01's refusal golden exercises.

### Recommended Project Structure

```
src/hayes_verify/
├── demo1a_assessment_package_writer.py   # NEW: atomic seal, confinement, PACKAGE-01
├── demo1a_run_entrypoint.py              # NEW: library fn + __main__, ENTRY-01/02
tests/
├── test_demo1a_assessment_package_writer.py
├── test_demo1a_run_entrypoint.py
├── test_demo1a_phase26_governance.py     # established per-phase governance-test convention
├── fixtures/demo1a/golden/
│   ├── <fixture-repository-scenario>/package.json
│   ├── <second-repository-scenario>/package.json
│   └── <refusal-scenario>/package.json
evidence/demo1a_runs/                     # gitignored (.gitignore:12), created at runtime
```

Exact module/file names are Claude's discretion per 26-CONTEXT.md; the two-module split (writer vs.
entry point) mirrors the existing collectors/evaluators split and keeps the atomic-seal logic
independently testable from the pipeline composition.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Canonical JSON serialization | A new `json.dumps` call anywhere in this phase | `demo1a_contracts.canonical_json_bytes` / `document_sha256` | Already D7-ruled, already delegates to the one sanctioned serializer; a second call site risks silent divergence |
| Volatile-field stripping | A phase-26-specific pointer-deletion function | `demo0_summary.strip_volatile_fields(record, pointers=PACKAGE_VOLATILE_FIELD_POINTERS)` | Generic, already raise-on-unresolved, already the precedent D3's ruling was written against |
| Atomic file write | A bespoke write-then-check | The `.tmp` + `os.replace` + unlink-on-failure shape (7 existing instances) | House style; deviating risks a partial file surviving a crash |
| Import-closure/purity proof | A new AST walker | `test_aa4_launcher_purity.import_closure`/`assert_pure`, reused by identity (as Phase 25 did) | The launcher gate's own analyser is the proven-non-vacuous one; a reimplementation is untested by definition |
| Byte-unchanged pin for `cli.py`/`orchestration.py` | A bare `git diff --quiet -- <paths>` | The `_git_diff_quiet(revision, paths)` shape from `test_demo1a_target_allowlist_pins.py:120-141`, pinned to a **revision before this phase started** | A bare (no-revision) diff compares working tree to index and passes vacuously the moment a change is committed (override 28's own stated rationale) |

**Key insight:** every piece of machinery this phase needs to build already has a working twin
somewhere in this ~25-phase-old codebase. The actual engineering work is composition and closing the
one gap (strict-mode symlink-cycle detection) that no twin currently closes.

## Common Pitfalls

### Pitfall 1: `Path.resolve()` (non-strict) does not detect a symlink/junction cycle — measured

**What goes wrong:** A writer that copies `aa4_run_record_sink._require_in_root` or `demo0_report.
_citation_resolves_inside_citable_dir` verbatim will not refuse a symlink or junction cycle planted
under the confined root. `Path.resolve()`'s default `strict=False` silently returns a truncated,
non-existent path instead of raising.

**Measured this session** (Python 3.12.10, Windows, `./.venv/Scripts/python.exe`):

```
# Two-node symlink cycle: a -> b, b -> a
p = (a / "x")
p.resolve()                    # -> ".../b/x", NO ERROR
p.resolve(strict=True)         # -> RuntimeError: Symlink loop from '.../a/x'

# Two-node junction cycle (via _winapi.CreateJunction): a -> b, b -> a
p = (a / "x")
p.resolve()                    # -> ".../b/x", NO ERROR   (same silent truncation)
p.resolve(strict=True)         # -> RuntimeError: Symlink loop from '.../a/x'
```

**Why it happens:** Neither `aa4_run_record_sink._require_in_root` (`:83-98`) nor `demo0_report.
_citation_resolves_inside_citable_dir` (`:336-348`) passes `strict=True`, and neither's `except`
clause (`(ValueError, OSError)` and `(OSError, ValueError)` respectively) catches `RuntimeError` —
the exception `resolve(strict=True)` actually raises for a loop. Copying either pattern unchanged
would ship a symlink-cycle "refusal" that is never reachable: `_require_in_root`'s own containment
comparison, fed a silently-truncated path, might coincidentally still classify the truncated path as
outside the root (in which case the *wrong* refusal code fires and the test would need to assert
`PATH_OUTSIDE_ROOT`, not a cycle-specific code) — or might not, depending on where the truncation
lands relative to the root.

**How to avoid:** SUPERSEDED — see the MEASUREMENT CORRECTION at the top of this document.
`resolve(strict=True)` does not detect a cycle and never raises `RuntimeError` on this build.
The original, now-refuted advice was to call `candidate.resolve(strict=True)` and
catch `(OSError, ValueError, RuntimeError)`, classifying the `RuntimeError` case as its own named
refusal (distinct from `PATH_OUTSIDE_ROOT`) so the test can assert the *specific* code a cycle
produces, not a coincidental one.

**Warning signs:** A test that asserts only `pytest.raises(SomeError)` with no message/code check
would pass whether or not the cycle was actually detected as a cycle — this is exactly the "disjunction
over refusal codes" mistake `tests/test_aa4_run_record_sink.py:96-106` was rewritten to stop making.
Assert the exact refusal code/message, per that file's own precedent.

### Pitfall 2: The `run_manifest` timestamp fields have whole-second precision only

**What goes wrong:** `schemas/demo1a_contract_defs.schema.json`'s `utc_timestamp` def (`:117-123`,
verified read) pins the pattern to `^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$` with
`minLength`/`maxLength` both 20 — **no fractional seconds, no other timezone form**. A fixture-only
run over small fixtures can plausibly start and finish within the same wall-clock second. If the
PACKAGE-03 "non-vacuous allowlist" test drives two *real* runs back-to-back and hopes the clock rolls
over, it is flaky by construction and could pass or fail depending on machine speed on any given day.

**Why it happens:** Under D26-04, `run_id` is a deterministic digest of inputs and is therefore
**never** expected to differ between two runs over unchanged fixtures. `canonical_json_form` is a
schema `const` and never differs. That leaves only `started_at_utc`/`finished_at_utc` to prove the
allowlist is non-vacuous — and those are the two fields whose real-world granularity is coarsest.

**How to avoid:** Give the entry point an injectable clock seam (mirroring `aa4_run_record_sink.
FixedInstantClock`, `:369-379`) that the production path feeds from `datetime.now(UTC)` but that a
dedicated non-vacuity test feeds two **different, fixed** instants. That test proves the allowlist
mechanism (strip-then-compare) actually discriminates a real difference, deterministically, without
depending on wall-clock timing. Separately, PACKAGE-03's own acceptance test (two real runs, byte-
identical except the allowlist) does not need the clock to actually differ to pass — it only needs
`strip_volatile_fields` applied to both sides before comparison — but that test alone, run against
real timestamps that happen to collide, would be **vacuously green** in the sense CLAUDE.md warns
about (nothing on the allowlist ever needed to differ to pass). The two tests are complementary and
both are needed; do not conflate them.

**Warning signs:** A PACKAGE-03 test that never observes `started_at_utc != started_at_utc'` in any
of its runs and still reports the allowlist "proven non-vacuous" has not proven anything — it has
only proven the comparison logic doesn't crash.

### Pitfall 3: Line-ending translation on Windows text-mode writes

**What goes wrong:** `json.dumps(..., indent=2)` always emits bare `\n` internally regardless of
platform. If the package bytes are ever written via `open(path, "w", encoding="utf-8")` (text mode,
no `newline=` argument) on Windows, Python's universal-newline translation rewrites every `\n` to
`\r\n` on write — producing a CRLF-terminated file whose sha256 will never match a byte-comparison
against an LF-committed golden fixture, and whose two-run "byte-identical" comparison would still
pass (both runs equally mistranslated) while silently failing any comparison against a checked-in
golden.

**Why it happens:** This is exactly WR-02/N1/N2 from `.gitattributes` (three prior incidents in this
repository) and the CRLF-shipped Phase 25 evaluators module (`e16852cadb`) — a recurring defect
class here, not a hypothetical.

**How to avoid:** Follow `aa4_run_record_sink.RunRecordSink.__call__` (`:218`) exactly:
`open(resolved, "x", encoding="utf-8", newline="\n")`, or better, write pre-encoded bytes in binary
mode (`"wb"`) as `demo1a_reconciliation.write_markdown` does — binary mode never translates,
regardless of platform or `newline=` defaults. **`core.autocrlf` is confirmed `false` at the
repository-local `.git/config`** (measured this session: `git config --get core.autocrlf` → `false`;
the *global* gitconfig is `true`, but the local override wins), so committed blobs and working-tree
bytes already agree — the translation risk is specifically at the point this phase's *own* code
writes bytes, not at checkout.

**Also required:** per the 21-DECISION-RECORD.md § D4 measurement (verified read, `.gitattributes:
16,30-31,45-46`), **no golden package at the A1 location carries a `-text` pin today**, and the
record explicitly anticipates this: *"Phase 26's byte-identical replay test over a tracked golden
package will need its own `-text` pin when that phase writes one."* Add one `<path> -text` line per
new golden `package.json`, scoped exactly (never repository-wide, per T-1-11), following the six
existing examples in `.gitattributes`.

### Pitfall 4: Widening the collectors'/evaluators' import closure by accident — and the denylists that would NOT catch it

**What goes wrong:** Phase 25 kept `demo1a_control_collectors.py` and `demo1a_control_evaluators.py`
importing **nothing** beyond `{__future__, typing, hayes_verify.demo1a_evidence_acquisition}`
(collectors) / `{__future__, typing, hayes_verify.demo1a_evidence_acquisition}` (evaluators), proven
by `test_the_collector_import_closure_is_allowlisted` / `test_the_evaluator_import_closure_is_the_
measured_set` (`COLLECTOR_ALLOWED_IMPORTS`/`EVALUATOR_ALLOWED_IMPORTS` — both exactly
`{"__future__", "typing", "hayes_verify"}` at the **top-level-package** granularity). Each test file
also carries an explicit denylist of specific submodule names —
`_FORBIDDEN_PROVIDER_MODULES` in `test_demo1a_control_collectors.py:84-94` and `_FORBIDDEN_MODULES`
in `test_demo1a_control_evaluators.py:71-81` — but **both denylists are fixed, hand-enumerated
tuples that do not and cannot know about a module this phase has not written yet.**

**Concretely:** if a future edit made `demo1a_control_evaluators.py` import the new package writer
or entry point module, `tops <= EVALUATOR_ALLOWED_IMPORTS` would still pass (the top-level package is
still `hayes_verify`), and `_FORBIDDEN_MODULES` would not catch it either, because it does not name
the new module. **No existing test would fire.**

**How to avoid:** If the planner wants this boundary actively enforced (recommended, matching the
discipline Phase 25 itself used against every *other* sibling module), add the two new module names
to both `_FORBIDDEN_PROVIDER_MODULES` (`test_demo1a_control_collectors.py`) and `_FORBIDDEN_MODULES`
(`test_demo1a_control_evaluators.py`) as part of this phase's own task set — this is an edit to two
existing test files, not a new test, and should be scoped as its own task so it's not missed.

**Warning signs:** A code review that asks "does anything import the writer?" and greps only for the
two new module names in `src/` will not see this gap — the gap is that the *test* denylists don't
name them, which is invisible unless you read the denylist tuples themselves (as this research did).

### Pitfall 5: The credential-sweep golden-fixture tuple is hand-pinned to exactly one file today

**What goes wrong:** `tests/test_demo1a_golden_package_sweep_coverage.py`'s `EXPECTED_GOLDEN_FILES`
(`:47-49`, verified read) is currently `("tests/fixtures/demo1a/golden/phase21-sweep-coverage/
package.json",)` — a one-tuple. `test_the_golden_package_root_holds_exactly_the_pinned_fixture_files`
asserts the files **found on disk** under `GOLDEN_PACKAGE_ROOT` equal this tuple **exactly**. Adding
three new golden packages (D26-01) without widening this tuple will make that test fail the moment
the new files exist — not because coverage is missing, but because the pinned set is now wrong in
both directions (files present that aren't named, and vice versa if any is missing).

**How to avoid:** Widen `EXPECTED_GOLDEN_FILES` to include all four golden `package.json` paths
(the existing Phase 21 one plus this phase's three) as one of this phase's own tasks — it is a
one-line edit to an existing test file's constant, not a new mechanism.

**Also note:** `tests/fixtures/demo1a/**/*` is inside `demo1a_adoption_manifest.ADOPTION_SCAN_
GLOBS` (`demo1a_adoption_manifest.py:115-120`, cited in 21-DECISION-RECORD.md § D4) — the new golden
fixtures are also swept by the undeclared-adoption byte-copy scan, not only the credential sweep.
Expect this gate to run over the new files too; it should pass cleanly since the content is
synthetic, but it is a second gate, not a hypothetical one.

### Pitfall 6: `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` must be widened per new tracked file

**What goes wrong:** `demo1a_profile_ancestry.py:200-226` (verified read) pins this frozenset at
exactly **18** members via `_require_cardinality(..., 18)`, which raises `PathSetCardinalityError`
(not an `assert`, per IN-06) if the measured count differs. Every Phase 22-25 plan had to widen this
tuple (13 → 18 across three plans, per the module's own docstring, `:46-53`). Phase 26 will add at
minimum: the writer module + its test, the entry-point module + its test, a new
`test_demo1a_phase26_governance.py`, and the fixture files for the golden packages and any new
target-repository/refusal fixtures — each of these is a new tracked path that must be added to the
frozenset, with the cardinality literal bumped from `18` to `18 + N` in the same edit.

**How to avoid:** Track this as a standing per-plan checklist item (as Phase 25 effectively did),
not a one-time task — every plan in this phase that adds a new tracked `src/hayes_verify/demo1a_*`
or `tests/test_demo1a_*` file, or a new fixture under `tests/fixtures/demo1a/`, must widen this set
in the same commit that adds the file, or the phase-wide ancestry test breaks on a later plan's run
rather than on the plan that actually added the file — making the failure harder to attribute.

**Warning signs:** `PathSetCardinalityError: ... expected 18, found <N>` failing on a plan that
didn't touch `demo1a_profile_ancestry.py` at all — the actual cause is almost always an unlisted new
path from an *earlier* plan in the same phase.

## Determinism Inventory (item 2 of the brief)

Enumerated candidates for what could vary between two runs over unchanged fixtures, beyond the
three D3-allowlisted pointers, with the disposition already engineered into this codebase for each:

| Candidate source of variance | Already closed? | How |
|---|---|---|
| Dict/set iteration order | Yes | `sort_keys=True` in `serialize_record`; `document_sha256` docstring states "insertion-order independent... never from the record's own dict iteration order" |
| Path separators (`\` vs `/`) in recorded paths | Partially — must verify per new field | `aa4_run_record_sink.RunRecordSink.__call__` returns `resolved.relative_to(self._root).as_posix()` (forward slashes always); any NEW path-shaped field this phase adds (e.g. a recorded evidence path) must use `.as_posix()`, never bare `str(Path)` |
| Float formatting | Not applicable here | The package schema carries no float fields in the run manifest/control_result shapes measured; if a future field introduces one, `repr(float)` is deterministic in CPython for a given value but not necessarily across platforms for edge cases — avoid floats in anything canonically compared |
| Unicode normalisation | Closed by construction | `json.dumps` defaults to `ensure_ascii=True` (not overridden by `serialize_record`), so any non-ASCII content is escaped to `\uXXXX` uniformly — normalization form of the *input* string could still matter if the same logical string is composed two different ways (NFC vs NFD) across two runs, which is a genuine but low-probability risk for fixture-sourced content; not measured further this session |
| `json.dumps` separators/`ensure_ascii` | Closed | `serialize_record` fixes `indent=2, sort_keys=True`; default separators for `indent != None` are `(',', ': ')`, deterministic |
| Sort stability | Closed | `_ordered_results` sorts by `control_id` (a string), Python's `sorted` is stable and the key is total; `package_semantic_problems`' own tally recomputation likewise sorts deterministically |
| Line endings | **Open — writer's responsibility, see Pitfall 3** | Must use binary-mode write or `newline="\n"`; no existing writer in this phase's own surface has been built yet |
| Timestamps beyond the two allowlisted | Should not exist | Verify no OTHER field (e.g., a per-evidence-record "collected_at" already fixed by Phase 24's providers, or a to-be-added package-level field) carries a live clock read; Phase 24's `ACQUIRE-03` evidence records already use fixture-recorded, not live, times |
| `run_id` itself | Deliberately **not** volatile under D26-04 | Digest of inputs; two runs over unchanged fixtures produce the same `run_id` — this is a ruled decision, not a bug |

## Non-Vacuity Problem (item 3 of the brief) — see also Pitfall 2

Restated precisely: under D26-04, `run_id` is reproducible and `canonical_json_form` is a schema
`const`, so **the entire burden of proving PACKAGE-03's allowlist is non-vacuous rests on
`started_at_utc`/`finished_at_utc` actually differing** in at least one test. The schema's
`utc_timestamp` def is whole-second precision (`schemas/demo1a_contract_defs.schema.json:117-123`),
so a real two-run test executed back-to-back on fast fixtures has a real, non-hypothetical chance of
landing both timestamps in the same second — measured risk, not assumed: the collectors+evaluators
full glob for Phase 25 ran in the tens-of-seconds-to-minutes range for the *whole suite*, but a
**single** DEMO-1A transaction over two small fixture repositories with no live acquisition could
plausibly complete in well under one second.

**Recommendation:** two distinct tests, not one:
1. A **mechanism test** with an injected clock (two fixed, distinct instants) proving `strip_
   volatile_fields` + comparison genuinely discriminates a real difference in the allowlisted
   fields. This is the test that makes "non-vacuous" true by construction, not by luck.
2. The **acceptance test** PACKAGE-03 actually asks for: two real invocations of the entry point
   over the same fixtures, canonical-JSON-byte-identical after stripping the same three pointers.
   This test does not need the clock to differ to pass, and should not be relied upon to prove
   non-vacuity — that is test 1's job.

## Code Examples

### 1. Confinement check with the missing symlink-cycle leg (recommended shape, not yet in the tree)

```python
# New: demo1a_assessment_package_writer.py (recommended shape; not yet written)
def _require_confined(candidate: Path, root: Path) -> Path:
    resolved_root = root.resolve(strict=False)   # the root itself is created by this writer; ok non-strict
    try:
        resolved_candidate = candidate.resolve(strict=True)
    except FileNotFoundError:
        # A candidate that does not exist yet (the normal case for a not-yet-written seal target)
        # cannot be checked strict=True; resolve its PARENT strict=True instead, then rejoin the leaf.
        resolved_parent = candidate.parent.resolve(strict=True)
        resolved_candidate = resolved_parent / candidate.name
    except RuntimeError as exc:
        raise PackageWriteRefusedError("SYMLINK_CYCLE", detail=str(exc)) from exc
    if resolved_candidate != resolved_root and resolved_root not in resolved_candidate.parents:
        raise PackageWriteRefusedError("PATH_OUTSIDE_ROOT", detail=...)
    return resolved_candidate
```

*Caveat, disclosed:* the `FileNotFoundError` branch above is necessary because the seal target does
not exist before the write — `resolve(strict=True)` raises `FileNotFoundError` for a merely-missing
path, which must be distinguished from the `RuntimeError` a genuine cycle raises. This distinction
was not present in either existing precedent (`aa4_run_record_sink` writes to a path that also does
not yet exist, and handles this today only via its cheaper `(ValueError, OSError)` catch around
non-strict `resolve()` — which, per Pitfall 1, cannot see a cycle at all). The planner should design
and test this branch explicitly rather than assume it falls out of copying the existing shape.

### 2. Atomic write (verified, copy this shape exactly)

```python
# Copied in shape from demo1a_reconciliation.write_markdown:2105-2119 (verified read)
def _atomic_write_bytes(data: bytes, *, output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("wb") as handle:
            handle.write(data)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise
```

### 3. Volatile-field stripping reuse (D3, generic function + new pointer tuple)

```python
from hayes_verify.demo0_summary import strip_volatile_fields, Demo0SummaryInvalidError

PACKAGE_VOLATILE_FIELD_POINTERS: Final[frozenset[str]] = frozenset({
    "/run_manifest/run_id",
    "/run_manifest/started_at_utc",
    "/run_manifest/finished_at_utc",
})

def packages_agree_except_volatile(left: dict, right: dict) -> bool:
    stripped_left = strip_volatile_fields(left, pointers=PACKAGE_VOLATILE_FIELD_POINTERS)
    stripped_right = strip_volatile_fields(right, pointers=PACKAGE_VOLATILE_FIELD_POINTERS)
    return canonical_json_bytes(stripped_left) == canonical_json_bytes(stripped_right)
```

### 4. Byte-unchanged pin for `cli.py`/`orchestration.py` (ENTRY-01), copy this shape

```python
# Shape copied from tests/test_demo1a_target_allowlist_pins.py:120-141,186-193 (verified read)
PHASE_TWENTY_SIX_PIN_REVISION: Final[str] = "<HEAD-of-Phase-25-close, e.g. 0632ad220b, full 40-hex>"
PINNED_ENTRY_POINT_PATHS: Final[tuple[str, ...]] = (
    "src/hayes_verify/cli.py",
    "src/hayes_verify/orchestration.py",
)

def test_the_entry_point_surface_never_touched_cli_or_orchestration() -> None:
    assert _REVISION_RE.fullmatch(PHASE_TWENTY_SIX_PIN_REVISION)
    assert _git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, PINNED_ENTRY_POINT_PATHS) == 0
```

**Do not** use a bare `git diff --quiet -- <paths>` with no revision — per override 28's own stated
rationale (measured and recorded in `test_demo1a_target_allowlist_pins.py`'s own module docstring),
that form compares the working tree to the index and passes vacuously the instant a change is
committed. Pin to a real, resolvable revision from before this phase started (the Phase 25 close
commit is a defensible choice; resolve its full 40-hex SHA with `git rev-parse`, never hand-type a
short form).

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|---|---|---|---|
| Trusting a caller-supplied `read_mode`/provenance label (pre-GC-WR-01) | The gate performs its own read and validates its own input shape before trusting it | Plan 15-18 (GC-WR-01), reused through Phase 22 (plan 22-11) | Not directly applicable to a *writer*, but the underlying discipline ("don't trust what a caller hands you, verify it yourself") generalizes to: don't trust a caller-supplied output path string either — resolve and confine it yourself |
| Non-strict `Path.resolve()` for confinement | Non-strict resolve is sufficient for *escape* detection (traversal, case-variant junction) but not *cycle* detection | Measured this session, 2026-09-23 | This phase is the first to need the cycle leg; no prior phase's writer needed it because no prior phase accepted a caller-influenced write target under a hostile-input threat model the way PACKAGE-01 explicitly does |

**Deprecated/outdated:** none — every precedent cited above is current, in the tree at HEAD, and
none of it is being replaced; this phase adds to it.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The refusal golden's example — target resolution failing — is best realized via `TARGET_REPOSITORY_NOT_REGISTERED` or a similar code reachable through the real entry point on the two registered fixture repositories, rather than reusing `demo1a-substituted-repository`'s own identity (which the fixture file's own `$comment` frames as existing specifically to drive `TARGET_REPOSITORY_SUBSTITUTED`, a different test's concern, not necessarily this phase's refusal golden) | Open Questions 1 | If the planner instead treats `demo1a-substituted-repository` as usable both as a legitimate second-run target AND as the refusal driver, the two roles could collide inside one fixture registry entry; needs an explicit planning decision, not an assumption |
| A2 | Importing `strip_volatile_fields` from `demo0_summary.py` (rather than duplicating its four-line body) is an acceptable import-closure cost for the writer/entry-point modules, which are already filesystem-capable and not subject to the collectors'/evaluators' purity gate | § Existing Code Insights, Don't Hand-Roll | If the planner wants the writer's own import closure kept minimal (e.g., for its own future purity test), duplicating the small function with attribution may be preferable; this is Claude's discretion per CONTEXT.md, not resolved here |
| A3 | The Phase 25 close commit (`0632ad220b` or an ancestor of it) is an appropriate pin revision for ENTRY-01's byte-unchanged check on `cli.py`/`orchestration.py` | Code Examples 4 | Any commit strictly before this phase's first commit and reachable from HEAD works equally well per the established pattern; the exact SHA must be resolved fresh (`git rev-parse`) at plan-writing time since more commits may land before Phase 26 starts |

**None of the four D26-01..04 rulings, the D3/D4/D7 Phase 21 rulings, or any code precedent cited
above is itself tagged `[ASSUMED]`** — every code claim in this document was read directly from the
file and line cited, or independently measured via a throwaway interpreter snippet in this session
(the `Path.resolve()` strict/non-strict behaviour, `core.autocrlf`, and the junction/symlink
creation results). Only the three items above require a planning-time decision rather than being
verifiable facts.

## Open Questions

1. **Which exact refusal code does the refusal golden exercise, and through which fixture?**
   - What we know: D26-01 names "target resolution failing" as the example; `demo1a_target_
     resolution.py` has (per TARGET-01's own requirement text) five codes: `TARGET_REF_MOVED`,
     `TARGET_SHORT_SHA` (checked before any git call), `TARGET_REPOSITORY_SUBSTITUTED`,
     a missing-object code, and `TARGET_REPOSITORY_NOT_REGISTERED`. The fixture registry
     (`tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json`) currently
     registers exactly two repositories, and the second one's own `$comment` frames it as existing
     specifically to drive the *substitution* test.
   - What's unclear: whether the refusal golden should (a) declare a target contract naming an
     unregistered repository (`TARGET_REPOSITORY_NOT_REGISTERED`, no new fixture needed, cleanest),
     or (b) reuse the existing substitution setup, or (c) add a third registration.
   - Recommendation: (a) is the simplest reachable-through-the-real-entry-point refusal that needs
     no new fixture content — the planner should confirm this against D26-01's "reachable through
     the real entry point on fixtures" requirement before committing to a scenario.

2. **Does replay (ENTRY-02) re-invoke the *same* entry-point function with the manifest's recorded
   inputs, or a narrower re-execution path?**
   - What we know: D26-03 rules re-execution of collectors and evaluators from the manifest's
     recorded inputs, compared under PACKAGE-03's byte rule. The manifest carries `run_id`,
     timestamps, `hayes_commit`, and `canonical_json_form` — it does not obviously carry the full
     input tuple (target contract, profile) needed to literally re-run acquisition, since those are
     embedded whole in `target_binding`/`authority_binding`, not summarized in `run_manifest`.
   - What's unclear: whether "replay from the manifest" means literally reading only `run_manifest`
     and re-deriving everything else from the embedded `target_binding`/`authority_binding` sections
     of the *same* package (self-contained replay), or whether it means re-running against the
     *original* target-repository registry and profile file on disk (external-state replay, which
     could diverge if either has since changed).
   - Recommendation: self-contained replay (reading the embedded contract/profile back out of the
     package and feeding them to the same pipeline functions) is more defensible under "the pipeline
     is deterministic" (D26-03's stated rationale) and needs no external registry state to still be
     correct at replay time; the planner should confirm this reading is what "manifest" was intended
     to mean, since the schema's `run_manifest` object itself is narrower than "the whole package."

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | All test/impl work | Yes | 3.12.10 | — |
| `git` (via `demo1a_git_reader`'s four-verb reader) | Applicability resolution, ancestry checks | Yes | repository-standard, already used throughout | — |
| `_winapi.CreateJunction` (Windows-only stdlib) | Symlink/junction-cycle negative-control tests | Yes, unprivileged | stdlib, no version | `os.symlink` (works unprivileged in this dev environment; may require elevation/Developer Mode elsewhere — junction-first-then-symlink-then-fail-loud is the established fallback shape) |
| `os.symlink` on Windows | Same tests, fallback leg only | Yes in this session (Developer Mode apparently enabled) | stdlib | None if both junction and symlink fail — the established pattern (`test_demo0_report.py`) is to `pytest.fail` loudly rather than skip silently |

No live network, live acquisition, or GitHub App dependency exists for this phase (CLAUDE.md § Scope
forbids it outright); nothing in this table blocks execution.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (already configured; `pyproject.toml` is frozen and out of scope this phase) |
| Config file | `pyproject.toml` (frozen; do not edit) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_assessment_package_writer.py tests/test_demo1a_run_entrypoint.py` (background, per the executor-watchdog lesson — do not run foreground) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` (background; historically 8.5-50 minutes on this tree — budget pessimistically) |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| PACKAGE-01 | Atomic seal refuses path traversal | unit | `pytest tests/test_demo1a_assessment_package_writer.py -k traversal -x` | Wave 0 |
| PACKAGE-01 | Atomic seal refuses case-variant junction escape | unit | `pytest tests/test_demo1a_assessment_package_writer.py -k junction -x` | Wave 0 |
| PACKAGE-01 | Atomic seal refuses symlink cycle | unit | `pytest tests/test_demo1a_assessment_package_writer.py -k cycle -x` | Wave 0 |
| PACKAGE-02 | Golden packages under tracked path; credential sweep covers them | integration | `pytest tests/test_demo1a_golden_package_sweep_coverage.py -x` (widened `EXPECTED_GOLDEN_FILES`) | Existing file, needs widening |
| PACKAGE-03 | Two runs byte-identical except allowlist; unsorted-order RED leg | integration | `pytest tests/test_demo1a_run_entrypoint.py -k determinism -x` | Wave 0 |
| ENTRY-01 | `cli.py`/`orchestration.py` byte-unchanged | governance | `pytest tests/test_demo1a_run_entrypoint.py -k byte_unchanged -x` | Wave 0 |
| ENTRY-02 | Replay reproduces results under PACKAGE-03's rule | integration | `pytest tests/test_demo1a_run_entrypoint.py -k replay -x` | Wave 0 |

### Sampling Rate
- **Per task commit:** the quick run command above, backgrounded.
- **Per wave merge:** full suite, backgrounded (30-50 min historically; do not judge pass/fail from a
  piped command's exit code — pipe to a file and read it, per the piped-pytest-exit-code lesson).
- **Phase gate:** full suite green (or only pre-existing DI-25-01/02/03-shaped residuals) before
  `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `tests/test_demo1a_assessment_package_writer.py` — new, covers PACKAGE-01
- [ ] `tests/test_demo1a_run_entrypoint.py` — new, covers PACKAGE-03, ENTRY-01, ENTRY-02
- [ ] `tests/test_demo1a_phase26_governance.py` — new, per-phase governance convention (mirrors
      `test_demo1a_phase24_governance.py`/Phase 25's equivalent)
- [ ] Widen `EXPECTED_GOLDEN_FILES` in `tests/test_demo1a_golden_package_sweep_coverage.py`
- [ ] Widen `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` in `demo1a_profile_ancestry.py` (18 -> 18+N), per plan
- [ ] Add `.gitattributes` `-text` pins for the new golden `package.json` files
- [ ] (Recommended, not required) extend `_FORBIDDEN_PROVIDER_MODULES` / `_FORBIDDEN_MODULES` in the
      Phase 25 test files to name the two new modules

## Security Domain

> `security_enforcement` status not confirmed in `.planning/config.json` during this research
> session (config not read due to scope of the file-read list provided); treating as enabled per the
> template's default.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | No auth surface in this phase |
| V3 Session Management | No | N/A |
| V4 Access Control | Yes | Filesystem confinement (PACKAGE-01) is an access-control boundary; enforced by the confinement helper, never by convention |
| V5 Input Validation | Yes | `demo1a_contracts.assessment_package_problems` (schema + semantic) validates every sealed package before/after write; the writer itself validates `run_id`-shaped path components before building any candidate path (mirroring `aa4_run_record_sink._run_id_is_malformed`) |
| V6 Cryptography | Yes (digest only, not secrecy) | `hashlib.sha256` via `document_sha256`; never hand-roll a digest |
| V12 File and Resources | Yes | This is the phase's core threat surface — path traversal, junction escape, symlink cycle (V12.3-class concerns); mitigated per PACKAGE-01, not by a WAF/framework default since none exists here |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Path traversal (`..` segments, absolute-path override) | Tampering / Elevation of Privilege | `Path.resolve()` + `.parents` membership, never string-prefix (per `_citation_resolves_inside_citable_dir`'s own stated rationale) |
| Case-variant directory-junction escape (Windows) | Elevation of Privilege | Same resolve-based check — `Path.resolve()` normalizes case on Windows through the underlying `GetFinalPathNameByHandleW`-backed resolution, closing the case-variant leg specifically |
| Symlink/junction cycle (denial of service via resource exhaustion, or a confinement bypass if truncated silently) | Denial of Service / Tampering | **MECHANISM NOT YET CHOSEN — see the MEASUREMENT CORRECTION at the top.** `resolve(strict=True)` does NOT detect a cycle (measured: a 40-hop real symlink cycle resolves cleanly, no `RuntimeError` ever). The planner must pick an explicit mechanism (bounded hop count, `is_symlink()` + visited set, or stat-identity tracking) and prove it fires with a negative control. Until then this row names no enforcing check and MUST NOT be written as `mitigate` |
| TOCTOU between confinement check and write | Tampering | The `.tmp`+`os.replace` atomic pattern minimizes but does not eliminate this window; out of scope to fully close given the "fixture-only, no live run" threat model this milestone operates under (CLAUDE.md § Scope) — acceptable residual, should be disclosed as a known limitation in the package's own `known_limitations` array if the planner judges it worth naming |

## Sources

### Primary (HIGH confidence — read directly from the repository at HEAD `2bca79e1a9`, or measured
via a throwaway interpreter snippet in this session)

- `src/hayes_verify/aa4_run_record_sink.py` (full file read) — `_require_in_root`, `RunRecordSink`,
  `serialize_record`, `record_sha256`, `FixedInstantClock`
- `src/hayes_verify/demo0_report.py:300-399` — `_citation_resolves_inside_citable_dir`,
  `resolve_citation`
- `tests/test_demo0_report.py:330-399` — the junction/symlink test-construction precedent
- `src/hayes_verify/demo1a_contracts.py:239-531` — `assessment_package_problems`,
  `package_semantic_problems`, `canonical_json_bytes`, `document_sha256`
- `src/hayes_verify/demo0_summary.py:1554-1601,1975-1994,37-52` — `VOLATILE_FIELD_POINTERS`,
  `_delete_json_pointer`, `strip_volatile_fields`, module import block
- `src/hayes_verify/demo1a_reconciliation.py:2097-2119` — `write_markdown` (atomic write shape)
- `src/hayes_verify/demo1a_control_evaluators.py:817-919` — `run_status_of`, `_ordered_results`,
  `evaluate_every_control`
- `src/hayes_verify/demo1a_control_collectors.py:380-459` — `assemble_control_evidence`
- `src/hayes_verify/demo1a_evidence_acquisition.py:214-701` — Protocol classes,
  `acquire_repository_evidence`
- `src/hayes_verify/demo1a_target_resolution.py:293-305` — `require_resolved_target`
- `src/hayes_verify/demo1a_profile_consumption_gate.py:376-389` — `require_consumable_profile`
- `src/hayes_verify/demo1a_applicability_resolution.py:1014-1039` — `resolve_every_control`
- `src/hayes_verify/demo1a_profile_ancestry.py:40-100,195-286` —
  `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`, `_require_cardinality`, `CAPABILITY_CONTROL_GATES`
- `schemas/demo1a_assessment_package.schema.json` (read in full, key sections) — `run_manifest`,
  `target_binding`, `authority_binding`, `control_result`, `per_state_counts`, root `allOf`
- `schemas/demo1a_contract_defs.schema.json:117-135` — `utc_timestamp`, `run_id` patterns
- `tests/test_aa4_launcher_purity.py:90-164` — `import_closure`, `assert_pure`
- `tests/test_demo1a_control_collectors.py:57-159` — `_NETWORK_CAPABLE_MODULES`,
  `_FORBIDDEN_PROVIDER_MODULES`, `_assert_collector_import_set`
- `tests/test_demo1a_control_evaluators.py:40-113` — the evaluators' equivalent set
- `tests/test_demo1a_golden_package_sweep_coverage.py` (read in full) — `EXPECTED_GOLDEN_FILES`,
  the sweep-coverage tests
- `tests/test_demo1a_target_allowlist_pins.py:28-206` — `_git_diff_quiet`, the byte-unchanged pin
  pattern, its own stated rationale against a bare no-revision diff
- `tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json` (read in full)
- `.planning/phases/21-contracts-the-contracts-review-gate/21-DECISION-RECORD.md:124-183` — § D4, D5
- `.gitattributes` (read in full) — WR-02/N1/N2 precedent, the `-text` pin syntax
- `.planning/STATE.md` `stopped_at` frontmatter field (read in full) — Phase 25 close record, DI-25-04/05
- `.planning/phases/26-assessment-package-orchestration-entry-point/26-CONTEXT.md` (read in full) —
  D26-01..04, derived consequences, canonical refs
- `.planning/REQUIREMENTS.md` (read in full) — PACKAGE-01..03, ENTRY-01..02, and the full v4.0 chain
- `.planning/ROADMAP.md` § Phase 26 (read via `awk`) — the five success criteria
- `./CLAUDE.md` (given in full in the system context) — the threat-model rule, environment
  invariants, § Scope
- Measured this session, via `./.venv/Scripts/python.exe -c ...`: `sys.version` (3.12.10),
  `git config --get core.autocrlf` (`false`, local override of a global `true`), and the four
  `Path.resolve()`/`Path.resolve(strict=True)` symlink-cycle and junction-cycle experiments quoted
  in Pitfall 1

### Secondary / Tertiary

None used — every claim in this document traces to a primary source above.

## Metadata

**Confidence breakdown:**
- Standard stack / reusable code: HIGH — every function cited was read directly, and the one novel
  claim (symlink-cycle detection requiring `strict=True`) was independently measured twice
  (symlink and junction) in this session, not inferred from documentation.
- Architecture: HIGH — the five composed seams and their exact signatures were all read from source.
- Pitfalls: HIGH for 1, 3, 4, 5, 6 (all directly measured or read); MEDIUM for 2 (the whole-second
  timestamp risk is a measured schema constraint, but whether it manifests depends on real
  transaction timing on the eventual execution machine, which was not itself measured).

**Research date:** 2026-09-23
**Valid until:** 14 days (this phase touches fast-moving in-repo state — Phase 25's close commit and
the exact repository HEAD used for the ENTRY-01 pin revision will drift as soon as Phase 26 plans
land; re-verify the pin revision and `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` count at
plan-writing time rather than trusting this document's snapshot).
