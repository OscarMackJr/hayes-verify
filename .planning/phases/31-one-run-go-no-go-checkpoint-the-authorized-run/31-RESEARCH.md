# Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run - Research

**Researched:** 2026-09-30
**Domain:** Governance-gated entry-point composition over an already-shipped live pipeline (no new
network capability, no new evaluation logic -- a wiring, gating and record-keeping phase)
**Confidence:** HIGH on code seams and governance-test mechanics (read from source); MEDIUM on the
exact new-module governance edits required (derived from the mechanics, not yet executed); LOW on
nothing load-bearing -- the one open design point ("started") is explicitly deferred to the
developer by CONTEXT, not a research gap.

## Summary

Phase 31 adds exactly one new behavior to a codebase that already contains a complete, offline-proven
live pipeline: a no-argument entry module that supplies `demo1b_evidence_acquisition.
run_live_assessment`'s eight keyword parameters with pinned, real values (not fixture/test doubles),
reads the GitHub credential from `demo1b_github_transport.CREDENTIAL_ENV_VAR_NAME`
(`HAYES_DEMO1B_GITHUB_TOKEN`) as its one and only environment read, and writes a consumption record
before triggering whichever call-order point the developer rules is "started." Everything downstream
of that wiring -- target resolution, evidence acquisition, evaluation, package assembly, retained-
response writing -- is Phase 30 code, unchanged and already proven against a recorded corpus keyed to
the synthetic repository id `999999999`.

The central planning risk is not the entry module's logic (which is thin: read env var, build a
fetch closure, build a `LiveTargetRegistration` keyed on `("github.com", "oscarmackjr-twg",
"RiskMVP")` with `repository_id=1147623580`, load the approved profile and pinned target contract,
call `run_live_assessment`, write the consumption record, print three lines). The risk is that the
new module's mere existence on disk, at a name matching `src/hayes_verify/demo1b_*.py`, trips at
least three glob-driven Phase-30 governance tests that were written as **exact-equality** assertions
over the Phase-30-closed module set, plus the SEC-23-01 module-scope tripwire. Every one of these
must be updated by a task in this phase's own plan, each earning its widening with a named test, in
the same pattern Phase 30 used for its own seven modules (D30-06). This is not optional hardening --
it is required for the suite to stay green, and CLAUDE.md requires every mitigation to name the
enforcing check it satisfies.

The second risk is D31-01/03's consumption record: it must be written atomically (refuse a second
start, refuse a start after v4.1 closes) using a pattern this codebase already has a working
precedent for (`tempfile.mkstemp` `O_CREAT|O_EXCL` + `os.link` publish, in
`demo1a_assessment_package_writer.seal_package`), adapted from a package directory to a single
`.planning` JSON file whose existence-check must also survive being uncommitted.

**Primary recommendation:** Build the entry module as `src/hayes_verify/demo1b_run.py` (a name
Claude's Discretion leaves open, but this document treats it as pinned per D31-03's own suggestion)
with pre-registered SEC-23-01 and phase-30-governance widenings **in the same plan/commit** that adds
the module, exactly as D30-06 required for each of the seven Phase 30 modules; pre-build both
candidate "started" points as named, individually testable functions so the go/no-go ruling selects
between them with zero post-gate code change; and reuse the `mkstemp`+`link` exclusive-publish pattern
for the consumption record.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Live GitHub REST transport (GET, redirect refusal, admission checks) | Backend / library (`demo1b_github_transport.py`) | -- | Already built and offline-proven in Phase 30; Phase 31 does not touch it |
| Target resolution against the pinned repository id | Backend / library (`demo1b_live_target_resolution.py`) | -- | Phase 30; Phase 31 supplies the registry value only |
| Evidence acquisition, evaluation, package assembly | Backend / library (`demo1b_evidence_acquisition.py::run_live_assessment`) | -- | Phase 30; Phase 31 supplies the eight caller-side inputs only |
| Credential acquisition (env var read) | New entry-module (`demo1b_run.py`'s own top level, or `main()`) | -- | P30-H13: the transport and orchestrator are environment-free by construction (a governance test enforces this); the entry module is the *only* place `os.environ` may appear on the whole demo1b surface |
| Preflight (recorded-corpus dry run) | Test suite (a named pytest test, orchestrator-run) | -- | D31-05: no `--dry-run` flag on the real command; the preflight is a *test*, not a code path inside the entry module |
| Consumption record write | New entry-module, at the ruled "started" point | `.planning/` (persistence) | D31-01: a committed `.planning` file, written by the run itself, committed by the orchestrator afterward |
| v4.1-close refusal check | New entry-module (reads a marker file before any GET) | `.planning/` (persistence, future) | D31-02: the marker is a future `.planning/v4.1-MILESTONE-AUDIT.md`-shaped file that does not exist yet; the refusal check is code, the marker's *existence* is a later, unrelated commit |
| Go/no-go packet and blocking checkpoint | Orchestrator (main-session `AskUserQuestion`) | Planning docs (`.planning/phases/31-*/`) | CLAUDE.md § Human checkpoints: never agent-authored, never auto-approved; the Phase 27/29 pattern is the load-bearing precedent |
| Post-run package verification | Orchestrator, code inspection / fixture test | -- | ONERUN-04 / SC4: no live action, checked only by files already on disk after the developer's own run |

## Standard Stack

This phase adds no new third-party dependency. Its entire "stack" is composition of existing,
in-repo modules.

### Core (existing, reused verbatim)

| Module | Purpose | Why it is the standard here |
|---|---|---|
| `hayes_verify.demo1b_evidence_acquisition.run_live_assessment` | The whole run: target resolution -> profile gate -> acquisition -> evaluation -> package assembly -> retained-response write | It is the only implementation of the live run transaction; D30-09/30-07 built it precisely so Phase 31 "adds only the preflight, the consumption record, the go/no-go gate and the run command" (30-CONTEXT.md Addendum) |
| `hayes_verify.demo1b_github_transport.make_fetch` / `.github_get` / `.CREDENTIAL_ENV_VAR_NAME` | Builds the injected `fetch` closure over a real credential and clock; names the one env var to read | D30-01/D30-02; the module's own docstring states "`CREDENTIAL_ENV_VAR_NAME` names the variable Phase 31's own entry script reads, but this module never calls `os.environ`" -- i.e. Phase 30 was built *expecting* this exact Phase 31 consumer |
| `hayes_verify.demo1b_live_target_resolution.LiveTargetRegistration` | The `(repository_host, repository_owner, repository_name, repository_id)` NamedTuple the registry maps to | D31-04 pins `repository_id=1147623580` here; the tuple's other three fields are already the transport's own `REPOSITORY_HOST`/`REPOSITORY_OWNER`/`REPOSITORY_NAME` constants |
| `hayes_verify.demo1a_profile_approval_gate.load_approved_profile` | Loads the developer-approved 21-control profile from the working tree | `[VERIFIED: source]` -- the existing Phase 30 recorded-run test (`tests/test_demo1b_live_assessment_run.py`) already sources its `profile` kwarg this way via `test_demo1a_evidence_acquisition._approved_profile()`, itself a thin wrapper over `load_approved_profile(repository_root=REPO_ROOT, reachable_from=head)` |
| `hayes_verify.demo1a_git_reader.resolve_head_commit` | Supplies the `reachable_from` HEAD commit `load_approved_profile` and `run_live_assessment`'s own internal HEAD read both need | Already imported by `demo1b_evidence_acquisition.py`; reproduce the same read in the entry module rather than inventing a second HEAD-reading path |
| `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` | The frozen, approved live target contract (target id `TARGET-riskmvp-live`, commit `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, `oscarmackjr-twg/RiskMVP`) | Frozen at `9674daa5e1` (WR-01); this is the exact document `target_contract=` must be, byte-for-byte, in both the preflight and the real run |

### Supporting (new, this phase)

| Item | Purpose | When to use |
|---|---|---|
| `tempfile.mkstemp(dir=..., prefix=...)` (O_CREAT\|O_EXCL) + `os.link` + unlink temp | Atomic, exclusive publish of the consumption record on Windows | The consumption-record writer; this is the exact pattern `demo1a_assessment_package_writer.seal_package` already uses for `PACKAGE_ALREADY_SEALED` (lines ~301-399), proven cross-platform in this repo already |
| A new demo1b-scoped pytest governance file, or widened rows in the existing `tests/test_demo1b_phase30_governance.py` | Widens the Phase-30-pinned module-set/env-ban/import-allowlist gates to admit exactly the new entry module | Required the moment `src/hayes_verify/demo1b_*.py` gains an eighth file; see § Governance Gates below |

### Alternatives Considered

| Instead of | Could use | Tradeoff |
|---|---|---|
| Naming the entry module `demo1b_run.py` | A name outside the `demo1b_` prefix (e.g. `live_run_entry.py`) | Escapes every glob-driven demo1b governance test (§ Governance Gates) with zero widening work, but breaks the discoverability convention every other demo1b module follows and contradicts D31-03's own suggested command name (`hayes_verify.demo1b_run`). Not recommended -- the widening work is exactly what D30-06 already established as the expected cost of a new demo1b module, and CLAUDE.md wants named, provable gates, not gates dodged by naming |
| `tempfile.mkstemp`+`os.link` for the consumption record | `pathlib.Path.open(mode="x")` (Python's own exclusive-create mode) | Simpler, but not atomic-publish-after-full-write the way the seal_package pattern is (a partial write on crash would leave a to-be-refused-as-it-exists file with truncated JSON). The mkstemp+link pattern writes and fsyncs a complete temp file *before* the exclusive-create step, so a crash mid-write never leaves a partial record blocking a legitimate retry. Recommended: reuse the proven pattern, not the simpler primitive |
| A brand-new `tests/test_demo1b_phase31_governance.py` | Widening rows directly inside `tests/test_demo1b_phase30_governance.py` | Either works; a new file matching `test_demo1b_*.py` is itself swept into `_derive_demo1b_surface()`'s test-helper-import and netblock-flag checks (§ Governance Gates), so it needs the same netblock-docstring-line discipline every existing demo1b test file has. Recommend a new file for readability (mirrors how Phase 30 and Phase 29 each got their own governance file), but this is Claude's Discretion, not load-bearing |

**Installation:** none. No `pip install`, no new `pyproject.toml` dependency.

**Version verification:** N/A -- no new package. `slopcheck`/registry verification was not run because
this phase installs nothing.

## Package Legitimacy Audit

**Not applicable.** This phase adds zero third-party packages, so the Package Legitimacy Gate
protocol has no subject. No `pip`/`npm` install command appears anywhere in this phase's design.

## Architecture Patterns

### System Architecture Diagram

```
 developer's own shell (! command)
        |
        v
 [entry: demo1b_run.py / -m hayes_verify.demo1b_run]  <-- reads HAYES_DEMO1B_GITHUB_TOKEN (only place)
        |
        |-- build fetch = make_fetch(token_provider, clock=default_clock)
        |-- build registry = {("github.com","oscarmackjr-twg","RiskMVP"):
        |                       LiveTargetRegistration(..., repository_id=1147623580)}
        |-- load target_contract  <- tests/fixtures/demo1b/contracts/live_target_contract.valid.json (frozen)
        |-- load profile          <- demo1a_profile_approval_gate.load_approved_profile(HEAD)
        |-- resolve run_root      <- evidence/demo1a_runs/<run_id-shaped or fixed dir>
        |
        |==[ "started" point: consumption record written here, exclusive-create, refuses if exists ]==
        |         (candidate A: process/credential-read start -- candidate B: pre-first-GET / just
        |          before require_resolved_live_target's first fetch -- ruled by the developer)
        v
 run_live_assessment(target_contract, profile, registry, fetch, repository_acquisition_paths,
                      run_root, clock, ems_repository_root)     [Phase 30 code, unchanged]
        |
        |-- start clock -> live target resolution (1st real GET: GET /repos/.../RiskMVP) -> profile
        |   gate -> repository+platform evidence acquisition (further real GETs) -> 21-control
        |   evaluation -> package assembly -> write_live_package (retained_responses/ + package.json)
        v
 evidence/demo1a_runs/<run>/{retained_responses/*, package.json}   [gitignored, .gitignore:12]
        |
        v
 stdout: exit code, package path, package sha256, consumption-record path
```

A reader tracing the primary use case: developer runs the `!` command -> entry module reads the
token -> writes the consumption record at the ruled point -> hands eight pinned kwargs to
`run_live_assessment` -> that function makes every real network call and writes the sealed package
-> the entry module prints three facts and exits. No branch in this diagram is new evaluation logic;
every box below the "started" marker already exists and is already proven offline.

### Recommended Project Structure

```
src/hayes_verify/
├── demo1b_run.py                      # NEW: no-argument entry module (this phase's only new src/ file)
└── (demo1b_evidence_acquisition.py, demo1b_github_transport.py,
     demo1b_live_target_resolution.py, demo1b_retained_response_writer.py, ... unchanged)

tests/
├── test_demo1b_run.py                 # NEW: unit tests over the entry module's pure/injectable parts
├── test_demo1b_preflight.py           # NEW: D31-05's named preflight test (or folded into test_demo1b_run.py)
├── test_demo1b_consumption_record.py  # NEW: D31-01..03's write/refuse-second-start/refuse-after-close tests
├── fixtures/demo1b/transport/
│   └── recorded_responses_1147623580.json   # NEW: preflight corpus, repository_id 1147623580
│                                              #      (999999999 corpus is UNTOUCHED, D31-04)
└── test_demo1b_phase30_governance.py  # WIDENED: new module added to every relevant pinned set (see below)
```

### Pattern 1: Pin every "started" candidate as its own named, independently callable function

**What:** Rather than branching on a runtime flag, define two (or however many the developer's own
open fork ultimately needs) zero-argument functions in the entry module, each wrapping exactly one
candidate consumption-instant: e.g. `_write_consumption_record_at_process_start()` and
`_write_consumption_record_before_first_fetch()`. Each is unit-testable in isolation (a test can
assert the record file exists after calling one and does not after skipping it). The go/no-go
checkpoint's ruling then selects *which already-built function the entry module's `main()` calls* --
selected by editing one line (a single dispatch), not by writing new logic after the gate.

**When to use:** Exactly here -- CONTEXT's own instruction: "The code must be able to write the
record at whichever point is ruled, or the plan must present the choice so that the ruling selects
among already-built points without a new code change after the gate." This is D31-01/D31-06's
explicit design constraint, not a suggestion.

**Example (illustrative shape, not literal source):**
```python
# Source: pattern derived from CONTEXT.md D31-01 "Not decided here" + demo1a_assessment_package_writer's
# own O_CREAT|O_EXCL publish idiom (src/hayes_verify/demo1a_assessment_package_writer.py:301-399)
def _write_consumption_record(*, point: str, ...) -> None:
    """Exclusive-create only; a FileExistsError here IS the second-start refusal (never caught and
    silently ignored -- it must propagate as CONSUMPTION_RECORD_ALREADY_EXISTS)."""
    fd, tmp_path = tempfile.mkstemp(dir=str(TARGET_DIR), prefix=".consumption-")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(canonical_json_bytes(record))
            handle.flush()
            os.fsync(handle.fileno())
        os.link(tmp_path, str(RECORD_PATH))   # raises FileExistsError if RECORD_PATH already exists
    finally:
        os.unlink(tmp_path)
```

### Pattern 2: Pre-register every new-module governance widening in the plan that adds the module

**What:** Every governance test this module trips (§ Governance Gates below) gets its exact new
count/name pinned in the *same* plan and the *same* commit as the module itself -- the D30-06
pattern, applied one more time.

**When to use:** Mandatory. The alternative -- landing the module and letting the tripwire fire
mid-plan -- stops execution for an unplanned developer ruling (per D30-06's own text: "Any module
not listed still trips the tripwire, and execution stops for the developer's ruling").

### Anti-Patterns to Avoid

- **A `--dry-run`/`--preflight` flag on the entry command:** explicitly forbidden by D31-03/D31-05
  ("No flags... The run command has no dry-run flag, so the only thing it ever does is the real
  run"). The preflight is a *test*, driving the same `run_live_assessment` function directly with an
  injected recorded fetch -- never a flag branch inside the shipped entry module.
- **Reading the credential anywhere but the entry module's own top-level/`main()`:** P30-H13 is
  enforced by a governance test (`test_no_demo1b_module_reads_the_environment_logs_or_prints`) that
  sweeps every `demo1b_*.py` file; if the entry module imports a helper that itself reads
  `os.environ`, that helper module also trips the ban unless it is *also* named in a carve-out. Keep
  the read inline in the entry module, in the smallest possible function.
- **Copying `run_live_assessment`'s internals instead of calling it:** the whole point of D30-09's
  two-part design was that Phase 31 "adds only the preflight, the consumption record, the go/no-go
  gate and the run command" -- reproducing any of its chain logic here would both duplicate
  maintenance and dodge the SEC-23-01 gate's intent (routing outcomes only through the one function
  that owns them).
- **Writing the consumption record with a plain `Path.write_text` existence-check-then-write:**
  TOCTOU-unsafe; two processes (or a retry after a partial write) could both pass the `exists()`
  check. Use the exclusive-create pattern (Pattern 1).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---|---|---|---|
| Live GitHub GET, redirect refusal, header redaction | A second transport client in the entry module | `demo1b_github_transport.make_fetch`/`github_get` | It is the *only* sanctioned network call site on the whole demo1b surface (D30-07's import-confinement gate enforces this structurally); a second call site would need its own netblock proof, its own redirect-following audit (30-SECURITY.md T-30-03's four review rounds), and would violate the gate outright |
| Evidence acquisition / evaluation / package assembly | A simplified "just call the providers directly" composition | `run_live_assessment` | It already carries ~30 named, tested governed-stop branches (target refusal, profile refusal, acquisition refusal, evaluation-incomplete, clock refusal, late-stage-exception recovery) that a hand-rolled composition would silently drop or get wrong |
| Atomic exclusive file publish on Windows | A bespoke `if not path.exists(): path.write_text(...)` check | The `mkstemp`(O_CREAT\|O_EXCL) + `os.link` pattern already proven in `demo1a_assessment_package_writer.seal_package` | TOCTOU-safe, already cross-platform-proven in this exact repository, and its refusal vocabulary (`FileExistsError` -> a named refusal code) is a pattern the plan-checker and security audit will already recognize |
| A recorded-corpus rebuild tool | A hand-edited JSON file with `999999999` search-replaced in place, mutating the frozen file | `copy.deepcopy(tests.demo1b_recorded_github.load_corpus())`, edit only the `repos/.../RiskMVP` entry's `body["id"]`, write to a **new** file | The frozen file (`tests/fixtures/demo1b/transport/recorded_responses.json`) backs Phase 30's own already-passing tests keyed to `999999999`; editing it in place would break those tests and violate "Phase 30's tests and fixtures keep 999999999" (D31-04) |

**Key insight:** almost nothing in this domain should be built from scratch. Phase 30 was explicitly
sequenced to leave Phase 31 "only the preflight, the consumption record, the go/no-go gate and the
run command" (30-CONTEXT.md); any task in this phase's plan that re-derives transport, resolution,
acquisition or evaluation logic is scope creep relative to that design and should be flagged in
review.

## Common Pitfalls

### Pitfall 1: The new module's mere existence breaks Phase-30 exact-equality governance tests
**What goes wrong:** `tests/test_demo1b_phase30_governance.py::test_every_phase_30_module_imports_only_its_pinned_allowlist`
computes `on_disk = {glob("demo1b_*.py") - {"demo1b_contracts.py"}}` and asserts
`set(_PHASE_30_MODULE_IMPORTS) == set(PHASE_30_MODULES_LANDED) == on_disk` (exact set equality, not
subset). The moment `demo1b_run.py` lands on disk, `on_disk` gains a member neither dict/tuple has,
and this test goes red -- along with `test_the_module_scope_figures_are_the_measured_set` (SEC-23-01,
currently pinned at outside-glob count **43**) and `test_no_demo1b_module_reads_the_environment_logs_or_prints`
(which will *additionally* fail on content grounds, not just membership, because the entry module
must read `os.environ`).
**Why it happens:** These tests were written, correctly, as tripwires against silent scope creep on
the demo1b surface -- Phase 30's own docstrings say so explicitly ("each new non-demo1a_ module will
trip SEC-23-01 again, by design" -- STATE.md). They are not bugs; they are the exact mechanism
CLAUDE.md's "a mitigation must name what enforces it" rule wants.
**How to avoid:** In the same plan/commit that adds `demo1b_run.py`, widen, with an explicit rationale
comment citing D31-03:
  1. `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` --
     bump outside-glob count from **43 to 44**; add `"demo1b_run.py"` to a new frozenset analogous to
     `new_since_phase_23` (or extend that same one).
  2. `tests/test_demo1b_phase30_governance.py::test_every_phase_30_module_imports_only_its_pinned_allowlist`
     -- either add a row for `demo1b_run.py` to `_PHASE_30_MODULE_IMPORTS`/`PHASE_30_MODULES_LANDED`
     (functionally correct despite the "Phase 30" name -- these are just Python identifiers) or, if a
     cleaner separation is preferred, exclude `demo1b_run.py` from `on_disk`'s glob the same way
     `demo1b_contracts.py` already is, and cover its import allowlist in a *new*, Phase-31-scoped
     governance test instead. Either choice must be a task in this phase's own plan.
  3. `tests/test_demo1b_phase30_governance.py::test_no_demo1b_module_reads_the_environment_logs_or_prints`
     -- this function currently has **no carve-out mechanism at all** (unlike the network-import gate,
     which has `_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS`). The plan must add an analogous
     `_SANCTIONED_DEMO1B_ENVIRONMENT_READERS: frozenset[str] = frozenset({"src/hayes_verify/demo1b_run.py"})`
     and exclude exactly that entry from the sweep, with a positive control proving the sweep still
     fires on every *other* demo1b module. This is the concrete mechanism P30-H13 was written to
     require ("the transport and orchestrator stay environment-free... it is the one place
     `os.environ` may be read for the token").
  4. `tests/test_demo1b_phase30_governance.py::test_the_demo1b_surface_derivation_is_independent_and_non_vacuous`
     and `test_every_demo1b_test_file_names_the_netblock_flag` will also see the new module/test file
     via the glob; the new test file needs the pinned netblock-reproduction docstring line, matching
     every existing `tests/test_demo1b_*.py` file.
  5. `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (currently 9, `tests/test_demo1a_profile_boundaries.py:540-549`)
     -- verify whether `demo1b_run.py` "assigns an outcome of its own" the way `_gate_bypassing_consumers`
     checks for. Current reading: it does not (it only wires seams and calls `run_live_assessment`,
     never reads a `control_id`/outcome vocabulary itself), so no new exemption should be needed --
     but this must be *verified against the real, planned module body*, not assumed, since a false
     negative here is a silent gate bypass.
**Warning signs:** any of the six governance files above going from green to red after the module
lands and before the widening commit; a plan that adds the module in one task and the governance
widening in a later, separate task (D30-06's own text says the two must land together).

### Pitfall 2: Building a second live network call site by accident
**What goes wrong:** If the entry module imports `urllib` itself (even just for a type hint or a
URL-building helper) rather than going through `demo1b_github_transport`, D30-07's network-import
confinement gate (`_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS`, currently exactly one entry:
`"src/hayes_verify/demo1b_github_transport.py": frozenset({"urllib"})`) fires red on the new module.
**Why it happens:** `make_fetch`/`github_get` already cover every need (building the fetch closure,
issuing the GET); there is no legitimate reason for the entry module to import `urllib`, `http`,
`socket`, `subprocess`, or any of the eleven names in `_NETWORK_CAPABLE_MODULES`
(`tests/test_demo1b_phase30_governance.py:32-46`) directly.
**How to avoid:** The entry module's only `hayes_verify` imports should be
`demo1a_git_reader.resolve_head_commit`, `demo1a_profile_approval_gate.load_approved_profile`,
`demo1b_evidence_acquisition.run_live_assessment`, `demo1b_github_transport.{make_fetch,
CREDENTIAL_ENV_VAR_NAME}`, `demo1b_live_target_resolution.LiveTargetRegistration`, plus whatever JSON
loading (`json`, `pathlib`) and time (`datetime`) the record write needs. No `urllib`, `http`,
`socket`, `os` beyond `os.environ`/`os.link`/`os.fsync`/`os.unlink` for the credential read and the
atomic publish (note: `os` itself is banned by the P30-H13 environment sweep except in the exact
carve-out entry -- see Pitfall 1 item 3).

### Pitfall 3: The frozen fixture bytes get touched while building the preflight corpus
**What goes wrong:** The preflight needs a recorded corpus keyed to `repository_id=1147623580`
instead of the existing `999999999`. Building it by editing
`tests/fixtures/demo1b/transport/recorded_responses.json` in place would (a) violate D31-04's "Phase
30's tests and fixtures keep 999999999," (b) break every existing Phase 30 test that asserts against
that corpus's current bytes, and (c) is **not** actually forbidden by the "frozen demo1b contract
fixtures (frozen at 9674daa5e1)" language, because that freeze applies to the *contract* fixtures
(`tests/fixtures/demo1b/contracts/*.json`, the schemas, and the package/target-contract shapes), not
to this transport-layer recorded-response corpus, which was created and is owned entirely by Phase
30 and carries no WR-01 freeze annotation. The risk is conflating the two and either wrongly touching
a genuinely frozen file, or wrongly treating the transport corpus as untouchable and inventing an
unnecessarily indirect way to parameterize it.
**Why it happens:** Both live under `tests/fixtures/demo1b/`, and both are described loosely as
"demo1b fixtures" in conversation, but only the `contracts/` subtree carries the WR-01 freeze.
**How to avoid:** Build a **new** file, e.g.
`tests/fixtures/demo1b/transport/recorded_responses_1147623580.json`, via
`copy.deepcopy(tests.demo1b_recorded_github.load_corpus())`, mutate only the `repos/.../RiskMVP`
entry's `body["id"]` to `1147623580`, and write it out once (a small one-off script, not committed as
a build tool, or a `conftest`-level fixture that derives it at test-collection time from the existing
corpus -- either is acceptable; deriving it at test time avoids a second file to keep in sync at all
and is the safer choice). Do not touch `tests/demo1b_recorded_github.py`'s own `REPOSITORY_ID = 999999999`
constant (existing Phase 30 tests use it) -- give the preflight its own constant.

### Pitfall 4: The consumption record accidentally becomes writable by a test
**What goes wrong:** A test that exercises the entry module's real code path (rather than a redirected
path) could write into the real `.planning/v4.1-DEMO1B-CONSUMPTION.json` location, corrupting the
actual governance record and potentially tripping the "second start" refusal for the real run before
it has ever happened.
**Why it happens:** The record path is most naturally a module-level constant
(`RECORD_PATH: Final[Path] = REPOSITORY_ROOT / ".planning" / "v4.1-DEMO1B-CONSUMPTION.json"`); a test
that calls the writer function directly, without patching that constant, writes to the real path.
**How to avoid:** The record-writing function must take the target path as an injectable parameter
(or the module must expose a seam a test can monkeypatch/inject), exactly the way `run_root` is
already injectable in `run_live_assessment`. Every test in `tests/test_demo1b_consumption_record.py`
must redirect to a `tmp_path`-scoped location; a code-inspection check (or an AST-based governance
test, following the demo1b_phase30_governance.py style) should assert that no test file's literal
source contains the real `.planning/v4.1-DEMO1B-CONSUMPTION.json` string outside a comment/docstring.

### Pitfall 5: Treating `load_approved_profile`'s working-tree read as something the entry module must re-verify
**What goes wrong:** `load_approved_profile` is explicitly documented as reading the *working tree*,
not a committed object (`demo1a_profile_approval_gate.py:49-50`, "D23-03 and D23-04 bind every other
Phase 23 read to a committed object; this one does not"). A plan that tries to "harden" this for the
live run by re-deriving the profile from a committed ref would diverge from the exact route the
recorded-run test already validated and from what `run_live_assessment`'s own internal
`require_approved_profile` call expects to receive.
**How to avoid:** Call `load_approved_profile(repository_root=REPOSITORY_ROOT,
reachable_from=resolve_head_commit(...))` exactly as the existing test helper does; do not invent a
stricter or different profile-loading path for the live entry module.

## Code Examples

### `run_live_assessment`'s eight keyword parameters (verbatim signature)
```python
# Source: src/hayes_verify/demo1b_evidence_acquisition.py:898-908
def run_live_assessment(
    *,
    target_contract: dict,
    profile: dict,
    registry: Mapping[tuple[str, str, str], object],
    fetch: Callable[[str], object],
    repository_acquisition_paths: tuple[str, ...],
    run_root: Path,
    clock: ClockProvider,
    ems_repository_root: Path,
) -> dict:
    ...
```
No token, credential or environment parameter exists on this signature by design
(`test_the_run_entry_accepts_no_token_or_environment_argument`, cited in the module's own docstring).

### Building the injected `fetch` over the real credential (the transport's own intended composition)
```python
# Source: src/hayes_verify/demo1b_github_transport.py:282-293, :239-279, :53
# CREDENTIAL_ENV_VAR_NAME: Final[str] = "HAYES_DEMO1B_GITHUB_TOKEN"
def make_fetch(*, token_provider, clock, opener=None):
    def fetch(url: str):
        return github_get(url, token_provider=token_provider, clock=clock, opener=opener)
    return fetch
# The entry module's own responsibility (its one os.environ read):
#   token_provider = lambda: os.environ[transport.CREDENTIAL_ENV_VAR_NAME]
```

### The registry entry, keyed by `(host, owner, name)`, with the real repository id
```python
# Source (shape): src/hayes_verify/demo1b_live_target_resolution.py:75-82 and
# tests/test_demo1b_live_assessment_run.py:72-77 (test double shown; production uses the real value)
registry = {
    ("github.com", "oscarmackjr-twg", "RiskMVP"): LiveTargetRegistration(
        "github.com", "oscarmackjr-twg", "RiskMVP", 1147623580  # D31-04, .planning/v4.1-RISKMVP-REPOSITORY-ID.md
    )
}
```

### The atomic exclusive-publish idiom to reuse for the consumption record
```python
# Source: src/hayes_verify/demo1a_assessment_package_writer.py:301-399 (paraphrased for brevity;
# read the real file for the exact confinement/PATH_OUTSIDE_ROOT checks it also performs)
try:
    ...
except FileExistsError as exc:
    raise PackageSealRefusedError(PACKAGE_ALREADY_SEALED, f"{output_path} appeared before publish: {exc!r}")
```
The consumption-record writer should raise its own analogous refusal code (e.g.
`CONSUMPTION_RECORD_ALREADY_EXISTS`) on the same `FileExistsError` from `os.link`.

### The preflight's own kwarg-building convention (already established by Phase 30)
```python
# Source: tests/test_demo1b_live_assessment_run.py:80-97 -- pattern to mirror for the preflight,
# with registry/target_contract keyed to 1147623580 instead of 999999999
def _base_kwargs(tmp_path, **overrides):
    kwargs = {
        "target_contract": _contract(),
        "profile": _approved_profile(),
        "registry": _registry(),
        "fetch": double.RecordedFetch(),
        "repository_acquisition_paths": _ACQUISITION_PATHS,
        "run_root": tmp_path / "run",
        "clock": double.fixed_clock,
        "ems_repository_root": EMS_ROOT,
    }
    unknown = sorted(set(overrides) - set(kwargs))
    assert unknown == [], f"no such run_live_assessment parameter: {unknown}"
    kwargs.update(overrides)
    return kwargs
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|---|---|---|---|
| Fixture-only DEMO-1A run (`demo1a_run_entrypoint.py`, argparse'd `--target-contract`/`--profile`/`--registry`) | Live, argument-free DEMO-1B run (`demo1b_run.py`, everything pinned in code) | Phase 30-31 (2026-09-28..30) | The Phase 31 entry module is *not* a copy of `demo1a_run_entrypoint.main()`'s argparse shape -- D31-03 explicitly forbids flags and pins every input in code. Do not pattern-match the CLI surface, only the underlying composition discipline (seams built at the edge, business logic untouched) |
| Synthetic repository id `999999999` everywhere | Real id `1147623580` for the live run and its matching preflight corpus; `999999999` stays in every existing Phase 30 fixture/test | 2026-09-29 (developer-supplied, `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`) | Two parallel corpora now coexist by design -- this is not technical debt to "clean up," it is D31-04's explicit intent |

**Deprecated/outdated:** nothing in this domain is deprecated; every module this phase touches is
current-session code (Phase 30, closed 2026-09-30).

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|---|---|---|
| A1 | The entry module will be named `demo1b_run.py` / invoked as `-m hayes_verify.demo1b_run` | throughout | Claude's Discretion per CONTEXT; if the planner picks a different name, every governance-widening reference in this document (module-scope figure, network-import allowlist, environment-carve-out) must be re-keyed to that name, but the *mechanics* (which tests fire, why, and how to widen them) are unchanged |
| A2 | `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` does **not** need a new entry for the entry module | Pitfall 1, item 5 | If wrong, the plan needs one more named widening (an earning test proving the entry module assigns no outcome of its own, mirroring `test_the_run_assigns_no_outcome_of_its_own` for `demo1b_evidence_acquisition.py`); low cost to add defensively even if not strictly required |
| A3 | A new governance test file can be named `tests/test_demo1b_phase31_governance.py` without colliding with any existing pinned set | § Recommended Project Structure | Low risk -- purely a naming choice; verified no such file exists today |
| A4 | The recorded-response corpus for id `1147623580` is best derived at test-collection time from the existing corpus rather than committed as a second static JSON file | Pitfall 3 | Low risk either way; a committed second file is slightly more auditable but duplicates ~5 response bodies that must be kept in sync if the frozen corpus ever legitimately changes (it should not, since it is Phase-30-closed) |

**If this table is empty:** N/A -- see rows above. Every other claim in this document was read
directly from source files in this repository at HEAD `a464f97f5b`, not inferred.

## Open Questions (RESOLVED)

1. **What counts as "started" for consumption-record purposes?** (RESOLVED)
   - What we know: CONTEXT.md is explicit that this is "not decided here, by the roadmap's own open
     fork" and is "put to the developer at the go/no-go checkpoint, never inferred." Candidate points
     in `run_live_assessment`'s own call order: (a) entry-module process start / credential read
     (before any code from Phase 30 runs at all); (b) immediately before `RetainingFetch` is built /
     before `resolve_head_commit` (still zero network); (c) immediately before
     `require_resolved_live_target` issues its first real GET (`GET /repos/oscarmackjr-twg/RiskMVP`) --
     the first point genuine network consumption is possible; (d) immediately before the first
     *evidence* GET (post target-resolution, post profile-gate, inside `acquire_live_evidence`'s
     seams). The roadmap's own framing ("whether an authenticated, metadata-only preflight call would
     count") suggests the live candidates worth pre-building are (a)/(b) (pre-GET, unambiguously "not
     yet consumed") and (c) (first-GET, "network access has begun, whatever it returns").
   - What's unclear: which of these the developer will pick, and whether they will pick a single
     point or something conditional (e.g., "started" only if the first GET actually returns, not
     merely attempted).
   - Recommendation: pre-build (a)/(b)-shaped and (c)-shaped functions as two independently testable,
     named units (Pattern 1 above); the plan's go/no-go task presents both, with their exact code
     locations, in the packet; the checkpoint's ruling is a one-line dispatch selection, no new
     logic. Do not pre-build a third, "only if it returns" variant unless the packet explicitly
     offers it as a third option -- that would need its own success/failure branch inside
     `run_live_assessment`'s own try/except structure, which is Phase-30-owned code this phase should
     not need to modify. **Resolution:** two points pre-built as named functions (31-01 Task 1: `consume_before_any_request`, `consuming_fetch`; wired in 31-02 Task 2), `STARTED_POINT` pinned `None`; the developer selects at the go/no-go gate (31-05 Task 2, item STARTED); the one-line edit is 31-06 Task 1, pinned by `test_the_started_point_is_the_ruled_value` (31-04 Task 1); `Other` returns to the developer.

2. **Does `demo1b_run.py`'s body, once actually written, touch anything `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` cares about?** (RESOLVED)
   - What we know: the exemption set (currently 9) exists for modules whose refusal/outcome
     vocabulary is assigned outside the normal Phase-23-gated route, earned by a test proving no
     outcome is assigned independently (the `demo1b_evidence_acquisition.py` precedent).
   - What's unclear: whether the entry module's own consumption-record refusal codes (e.g.
     `CONSUMPTION_RECORD_ALREADY_EXISTS`) could be mis-read by the sweep as a control-outcome
     assignment, since the sweep's exact matching logic was not fully traced in this research pass.
   - Recommendation: the planner should run the existing `_gate_bypassing_consumers`/
     `_fallback_bypasses` sweep functions (`tests/test_demo1a_profile_boundaries.py`) against a draft
     of the real module body as an early planning-time smoke check, before committing to "no widening
     needed" (Assumption A2). **Resolution:** no widening; the module carries no outcome string or consumer name (P31-H13), and 31-01 Task 1 and 31-02 Tasks 1-2 verify it against the real body with `test_the_outside_glob_routing_exemptions_are_the_measured_set` and the acceptance one-liner printing `44 9`.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|---|---|---|---|---|
| `./.venv/Scripts/python.exe` | every test/reproduction command | Yes | confirmed installed (used throughout this research session) | none needed |
| GitHub fine-grained PAT (`HAYES_DEMO1B_GITHUB_TOKEN`) | ONERUN-04, the one live run only | Not present, and must not be set or read by any agent this phase | -- | The developer supplies it in their own shell at `!`-command time (D30-02, Scope amendment "Who starts it"); no fallback needed because no agent action requires it |
| Live network access to `api.github.com` | ONERUN-04 only | Deliberately unavailable / blocked (`-p tests.aa4_suite_netblock` on every test run) | -- | None needed -- every task in this phase except the developer's own one `!` run is offline by design |

**Missing dependencies with no fallback:** none -- the one missing dependency (the live credential)
is *correctly* missing for every agent-run part of this phase; it is supplied only by the developer,
only once, only after the blocking checkpoint.

**Missing dependencies with fallback:** none applicable.

## Validation Architecture

### Test Framework

| Property | Value |
|---|---|
| Framework | pytest (installed; `[tool.pytest.ini_options]` in `pyproject.toml`, `addopts = "--basetemp=.pytest-temp"`) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py` (background if it may run near or over ~1 min) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests` (background always; observed 8.5 min to 7h44m across recent phases per project memory -- never run it in the foreground) |

**Never bare `python`** (T-1-28); **never a second concurrent pytest process** (H5/guard.py deny);
**always background any run that may exceed ~1 minute**, per project memory and CLAUDE.md
Environment invariants.

### Phase Requirements -> Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|---|---|---|---|---|
| ONERUN-01 | Preflight runs the full pipeline over recorded responses (id 1147623580) with no consumption-record write and no authorization consumption, exit 0 / 21 UNSUPPORTED | integration (drives `run_live_assessment` directly) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py -k preflight` | ❌ Wave 0 -- new file |
| ONERUN-02 | Go/no-go packet presents prediction, preflight result, exact command, token permissions; blocking checkpoint records the developer's verbatim ruling incl. "started" | governance / checkpoint (no automated pass/fail beyond the record-shape tests, per the Phase 27/29 pattern) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_review_gate_record.py`-shaped new test, e.g. `tests/test_demo1b_31_gate_record.py` | ❌ Wave 0 -- new file |
| ONERUN-03 | Consumption record written at the ruled instant; second start refused; start-after-close refused | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_consumption_record.py` | ❌ Wave 0 -- new file |
| ONERUN-04 | The developer's one real run produces exactly one sealed, gitignored package plus the consumption record | manual-only (no automated test may perform a live run; CLAUDE.md § Scope forbids it in every phase of this milestone) -- checked by code inspection / file-presence after the fact | `git status --porcelain --untracked-files=all -- evidence` (must show the one run directory, untracked, present) plus `test -f .planning/v4.1-DEMO1B-CONSUMPTION.json` (or the planner's chosen path) | N/A -- post-hoc inspection, not a pytest target |

### Sampling Rate
- **Per task commit:** the quick run command scoped to the file(s) the task touched.
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_run.py tests/test_demo1b_consumption_record.py tests/test_demo1b_phase30_governance.py tests/test_demo1a_profile_boundaries.py` (the governance-adjacent files this phase widens).
- **Phase gate:** full suite green (backgrounded) before `/gsd-verify-work`; the only expected
  failures are the carried, already-disclosed DI-26-01/02 and DI-28-SUITE-01's four (6 total,
  confirmed as of the Phase 30 close commit `675f0fb21c`).

### Wave 0 Gaps
- [ ] `tests/test_demo1b_run.py` -- unit + preflight coverage for the new entry module
- [ ] `tests/test_demo1b_consumption_record.py` -- ONERUN-03's write/refuse/refuse-after-close tests, with a `tmp_path`-redirected record path in every case
- [ ] `tests/fixtures/demo1b/transport/recorded_responses_1147623580.json` (or an equivalent conftest-level deriving fixture) -- the preflight corpus, D31-04
- [ ] A new or widened governance test file covering: SEC-23-01 bump (43->44), the Phase-30-governance module-set/environment-carve-out/import-allowlist widenings (§ Governance Gates / Pitfall 1)
- [ ] `tests/test_demo1b_31_gate_record.py` (or similarly named) -- the go/no-go packet's record-shape tests, mirroring `tests/test_demo1b_review_gate_record.py`'s 19-test structure

*(Framework itself is already installed and configured; no `pip install` needed.)*

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---|---|---|
| V2 Authentication | Yes (the PAT) | Read only from `HAYES_DEMO1B_GITHUB_TOKEN`, never logged/printed/persisted -- `demo1b_github_transport._require_valid_token` already validates shape; the entry module must never `print`/write the raw value anywhere, including exception text (TRANSPORT-04, already enforced transport-side) |
| V4 Access Control | Yes (the "who starts it" boundary) | No agent holds the credential or starts the run (Scope amendment); enforced structurally by never invoking the entry module from any automated task -- only the developer's own `!` command |
| V5 Input Validation | Yes (the pinned target contract / profile) | `demo1b_contracts.live_target_contract_errors` and `demo1a_profile_approval_gate.require_approved_profile` already validate; the entry module supplies fixed, frozen inputs, so no new validation surface is introduced |
| V6 Cryptography | Marginal (sha256 package digest only) | `demo1a_contracts.document_sha256` / the retained-response writer's own hashing -- reused, never hand-rolled |
| V9 Communications | Yes (redirect/host confinement) | Already Phase-30-owned (`_require_admitted`, `_NoRedirectHandler`); this phase adds no new network code path |
| V10 Malicious Code / Config | Yes (single-use authorization consumption) | The consumption record + v4.1-close marker check are exactly this milestone's own "single-use" enforcement mechanism |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---|---|---|
| Credential logged or printed by the entry module on any exit path | Information Disclosure | A named test asserting no captured stdout/stderr across every exit branch (including an exception path) contains the token-shape regex (reuse `demo1b_recorded_github._TOKEN_SHAPE_RE`-style pattern from `test_demo1a_evidence_acquisition.py:56-58`) |
| Second live run against the same authorization | Elevation of Privilege | ONERUN-03's second-start refusal, `FileExistsError`-driven, tested with a planted pre-existing record |
| A run after v4.1 closes | Elevation of Privilege | D31-02's pinned marker-file check, tested by planting the marker in a `tmp_path` and asserting refusal, and by asserting *absence* of refusal when the marker is absent |
| Governance gate silently widened without a named test (the Phase 1 T-1-19/T-1-22/T-1-07 lesson) | Tampering / Repudiation | Every widening in § Common Pitfalls / Pitfall 1 must cite the exact test function it lands in, in the plan itself, not just in this research document |
| Agent-authored or relayed go/no-go ruling | Spoofing | The Phase 27/29 pattern exactly: `checkpoint:human-verify gate="blocking"`, orchestrator-only `AskUserQuestion`, ruling committed alone before any tracking write, pinned question/option-label tests (`tests/test_demo1b_review_gate_record.py`'s own `ITEM_HEADERS`/`QUESTIONS`/`OFFERED_OPTIONS` style) |

## Governance Gates (detail; referenced throughout as "§ Governance Gates")

Every test below is read directly from source at HEAD `a464f97f5b` and will be swept by the new
module's mere presence unless a task in this phase's own plan widens it. All figures are exact as
measured in this research session.

| Test | File | Current figure | What breaks | Required widening |
|---|---|---|---|---|
| `test_the_module_scope_figures_are_the_measured_set` | `tests/test_demo1a_profile_boundaries.py:1048` | outside-glob count **43** | count becomes 44 on disk, assertion `== 43` fails | Bump to 44; add the new module's filename to the pinned `new_since_phase_23`-shaped frozenset |
| `test_the_outside_glob_routing_exemptions_are_the_measured_set` | `tests/test_demo1a_profile_boundaries.py:1039` | `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` count **9** | only if the new module is found to assign outcomes of its own (Open Question 2 / Assumption A2) | If needed: add entry + earning test, D30-11 pattern |
| `test_every_phase_30_module_imports_only_its_pinned_allowlist` | `tests/test_demo1b_phase30_governance.py:617` | exact-equality over 7 modules (`PHASE_30_MODULES_LANDED`) | any 8th `demo1b_*.py` file breaks the equality | Add a pinned import-allowlist row for the new module (or exclude it from the glob the way `demo1b_contracts.py` already is, and cover it in a separate, Phase-31-named governance test) |
| `test_no_demo1b_module_reads_the_environment_logs_or_prints` | `tests/test_demo1b_phase30_governance.py:668` | **no carve-out mechanism exists today** | the new module must read `os.environ`; sweep fails outright with no way to except it without a code change | Add `_SANCTIONED_DEMO1B_ENVIRONMENT_READERS` (or equivalent), following the existing `_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS` carve-out shape exactly, naming only the new module |
| `test_demo1b_network_capable_imports_are_confined` | `tests/test_demo1b_phase30_governance.py:538` | `_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS` has exactly 1 entry (`demo1b_github_transport.py`) | only breaks if the new module imports a network-capable name directly (Pitfall 2) -- should stay clean if `make_fetch` is used correctly | No widening needed if the module imports only `hayes_verify` submodules for network access (verify at write time) |
| `test_every_demo1b_test_file_names_the_netblock_flag` | `tests/test_demo1b_phase30_governance.py:690` | sweeps every `test_demo1b_*.py` | any new `tests/test_demo1b_*.py` file lacking the pinned docstring line fails | Include the exact reproduction line (`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`) as the first line of the new test file's module docstring, verbatim |
| `test_the_test_helper_imports_are_pinned` | `tests/test_demo1b_phase30_governance.py:711` | `_SANCTIONED_TEST_HELPER_IMPORTS` exact set | any new test file importing a sibling `tests/<name>.py` helper (e.g. `demo1b_recorded_github`, `test_demo1a_evidence_acquisition`) must be declared | Add an entry for each new test file naming exactly the sibling helpers it imports |
| `test_aa4_suite_credential_sweep.py`'s fine-grained-PAT sweep | `tests/test_aa4_suite_credential_sweep.py` | matches `github_pat_[A-Za-z0-9_]{40,}` anywhere in the tree | any illustrative token string in a new test/doc (DI-30-SUITE-01 precedent) will false-positive | Build any synthetic token-shaped string at runtime from fragments (never a contiguous literal), following `tests/demo1b_recorded_github.py:37-38`'s own `SYNTHETIC_FINE_GRAINED_TOKEN` pattern |
| `tests/test_lint_line_length_regression.py` | repo-wide | pins the exact E501 carve-out set | a new module/test with a long line not already carved out fails | Keep every new line under the line-length limit; do not add to the pinned carve-out set unless genuinely unavoidable, per `ruff-clean-is-not-the-lint-contract` project memory |

## Sources

### Primary (HIGH confidence -- read directly from repository source at HEAD `a464f97f5b`)
- `src/hayes_verify/demo1b_evidence_acquisition.py` (full file, 1404 lines) -- `run_live_assessment`'s
  exact signature, exit codes, refusal chain, package assembly
- `src/hayes_verify/demo1b_github_transport.py` -- `CREDENTIAL_ENV_VAR_NAME`, `make_fetch`,
  `github_get`, `REQUIRED_TOKEN_PERMISSIONS`
- `src/hayes_verify/demo1b_live_target_resolution.py` -- `LiveTargetRegistration` field order
- `src/hayes_verify/demo1a_run_entrypoint.py` -- the demo1a CLI precedent (explicitly *not* the
  shape to copy for demo1b_run, per D31-03's no-flags rule, but the source of the
  `build_input_digest`/`build_run_id` reuse and the sealed-package publish idiom)
- `src/hayes_verify/demo1a_assessment_package_writer.py` -- the `mkstemp`+`os.link` atomic-publish
  pattern (lines ~301-399)
- `tests/demo1b_recorded_github.py` -- `REPOSITORY_ID = 999999999`, `RecordedFetch`, corpus loader
- `tests/test_demo1b_live_assessment_run.py` -- the `_base_kwargs`/`_registry`/`_approved_profile`
  composition pattern the preflight should mirror
- `tests/test_demo1b_phase30_governance.py` (full file, 717 lines) -- every governance gate cited in
  § Governance Gates, with exact line numbers and current figures
- `tests/test_demo1a_profile_boundaries.py:1000-1090` -- SEC-23-01 module-scope figure (43) and
  routing-exemption count (9)
- `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` -- the frozen approved contract
- `tests/fixtures/demo1b/transport/recorded_responses.json` -- the existing corpus (999999999)
- `.gitignore:12` -- `evidence/` is gitignored, confirmed by direct read
- `.planning/v4.0-MILESTONE-AUDIT.md` -- the precedent shape for what a future
  `.planning/v4.1-MILESTONE-AUDIT.md` (D31-02's suggested close marker) would look like
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` and
  `.planning/phases/29-live-contracts-schema-widening/29-04-PLAN.md` -- the full blocking-checkpoint
  pattern (unruled skeleton, orchestrator-only `AskUserQuestion`, ruling committed alone, never
  auto-approved)
- `.planning/phases/30-live-transport-proven-offline/30-CONTEXT.md`,
  `.planning/phases/30-live-transport-proven-offline/deferred-items.md` -- D30-01..11, DI-30-* rulings
- `.planning/phases/31-one-run-go-no-go-checkpoint-the-authorized-run/31-CONTEXT.md` -- D31-01..06
- `.planning/REQUIREMENTS.md` -- ONERUN-01..04 verbatim
- `.planning/ROADMAP.md` § Phase 31 -- goal, 4 success criteria, open fork
- `.planning/v4.1-MILESTONE-START-RULINGS.md` -- Q1-Q11 verbatim
- `.planning/v4.1-RISKMVP-REPOSITORY-ID.md` -- `1147623580` verbatim, its provenance and its explicit
  non-decisions
- `CLAUDE.md` -- § Threat models, § Human checkpoints, § Environment invariants, § Scope, § Scope
  amendment (read via the system-provided project instructions)
- `.planning/STATE.md` frontmatter (first ~45 lines) -- `stopped_at` narrative confirming Phase 30
  closed and Phase 31 context gathered

### Secondary (MEDIUM confidence)
- The exact governance-widening mechanics for a module not yet written (§ Governance Gates,
  Pitfall 1) are derived by close reading of the existing test bodies against the *planned* module's
  described behavior (per CONTEXT.md), not against the module's actual future source -- correct
  mechanically, but the plan should re-verify against the real body once written, per Open Question 2

### Tertiary (LOW confidence)
- None. Every claim above traces to a file read in this session; nothing rests on WebSearch or
  training-data recall, because this phase's entire domain is in-repository, already-shipped code.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- zero new dependencies; every reused function's signature was read directly
- Architecture: HIGH -- `run_live_assessment`'s full body was read; the entry module's shape follows
  directly from its eight-parameter contract and P30-H13's environment-read constraint
- Pitfalls / governance gates: MEDIUM -- the *existence* and current figures of every gate are HIGH
  confidence (read from source); the *exact* widening a not-yet-written module will need is MEDIUM,
  since it depends on the module's real body, which this research phase does not write

**Research date:** 2026-09-30
**Valid until:** Effectively pinned to the current HEAD (`a464f97f5b`) and to Phase 30's closed
state; any further commit to `tests/test_demo1b_phase30_governance.py` or
`tests/test_demo1a_profile_boundaries.py` before this phase's plan lands should trigger a re-read of
the affected figures. Suggest re-verifying the four pinned counts (43, 9, 7-module exact-equality
sets) immediately before planning if more than a few days elapse.
