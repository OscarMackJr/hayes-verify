# Phase 5: Fixture Test Suite & Static Verification - Research

**Researched:** 2026-08-30
**Domain:** Suite-wide test verification gates (AST-based coverage analysis, pytest plugin
mechanics, repository-wide credential sweeping, golden-file structural maps) over an existing
Python 3.12 / pytest / ruff codebase. No new libraries, no live systems, no network.
**Confidence:** HIGH for all four re-measured baselines and all AST/plugin mechanics (everything
below was executed read-only against this tree this session); MEDIUM for the exact analyser/
plugin/regex shapes recommended (Claude's Discretion areas — verified feasible, not yet built);
LOW/flagged-explicitly for one specific claim in 05-CONTEXT.md that this session could not
reproduce (see § A.2, socket-class-replacement failure).

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions (D5-01 … D5-16, verbatim from 05-CONTEXT.md — do not re-litigate)

**The governed-stop coverage gate (TEST-02):**
- **D5-01:** The gate's expected set is derived from each module's own frozen reason vocabulary —
  all 75 codes, not the ~12 conditions the criteria name. Non-vacuity is intrinsic (fails red on
  arrival). Known hole: a governed-stop condition no module ever gave a code to is invisible to it —
  this is exactly what D5-13 covers.
- **D5-02:** A code counts as covered only when it appears inside an `assert` statement in a
  `test_*` function, detected by AST.
- **D5-03:** The analyser is behaviour-coupled — the naming test must ALSO call one of the module's
  public governed entry points. A code counts when some `test_*` function names it in an `assert`
  **or in that function's own `parametrize` decorator**, AND the same function invokes a public
  governed entry point of the owning module. Must separate
  `test_reason_vocabulary_is_internally_consistent` (names 16 codes, drives nothing) from
  `tests/test_aa4_real_evidence.py:301` (names one code via `parametrize`, drives the module).
- **D5-04:** Tests closing red codes go in NEW Phase-5-owned files. Prior-phase test files stay
  byte-unchanged, pinned by an extended `git diff --quiet` command. See D5-16's hard naming
  constraint.

**The ruff gate (TEST-04):**
- **D5-05:** `SIM103` closed with a scoped `# noqa` carrying its rationale in
  `src/hayes_verify/aa4_real_evidence.py`. This is D5-04's one documented exception — a byte-level
  edit to a Phase 3 source file. State the suppression honestly in the SUMMARY.
- **D5-06:** Determinacy from a named command recording the observed ruff version
  (`./.venv/Scripts/python.exe -m ruff --version`) — no `pyproject.toml` edit, D-01 stays intact.
- **D5-07:** Lint surface is the derived AA4 glob covering everything: `src/hayes_verify/aa4_*.py` +
  `tests/test_aa4_*.py` + `tests/fixtures/aa4_*/**/*.py`, with a non-empty assertion and the
  observed file count recorded.

**Proving the suite runs offline (TEST-01):**
- **D5-08:** Two layered mechanisms, each one's hole named: (1) import confinement (subprocess
  channel, extends per-phase Gate F-2), (2) runtime socket block (in-process channel, a
  Phase-5-owned pytest plugin loaded by explicit `-p`). Blocking sockets in-process does not stop a
  subprocess (`aa4_git_object_provider.py` shells to `git`, `pilots/github_collectors.py` shells to
  `gh`) — write both limits down.
- **D5-09:** The blocked run asserts over the WHOLE 554-test suite, not just the 480 AA4 tests.
  **Patch the methods** (`socket.socket.connect`, `connect_ex`) and the module-level functions
  (`socket.create_connection`, `socket.getaddrinfo`) — **never replace the `socket.socket` class
  itself**, per CONTEXT's claim that class replacement breaks collection with
  `TypeError: function() argument 'code' must be code, not str` in
  `tests/test_github_branch_policy_family.py` and `tests/test_github_security_monitoring_family.py`.
  **This session could not reproduce that specific failure — see § A.2 below. The "patch methods,
  not the class" design is unaffected and should still be followed** (it is the locked decision and
  costs nothing extra), but do not cite the TypeError as a freshly-confirmed fact without re-testing
  against whatever exact technique produced it.
- **D5-10:** The blocked run is a named command in each plan's `verify`; a small always-running unit
  test proves the block fires (install → attempt connection → assert raises). Pytest configuration
  stays unmodified — no `addopts` change, no `conftest.py`.

**The credential sweep (TEST-03):**
- **D5-11:** Repository-wide over all tracked-plus-untracked paths (957 in CONTEXT's measurement,
  958 in this session's — see § A.1), with shape-tightened patterns: a token prefix *plus payload
  length* (`gh[ps]_` + ≥36 chars, `github_pat_` + ≥40 chars), and a PEM header *with a matching END*.
- **D5-12:** Exactly three exclusions, each asserted to contain the known synthetic control and
  nothing else matching; the excluded set asserted to be exactly three. Plus the mandatory control:
  a real-shaped key written to a temp path must be reported as an offender. **Re-derive the three at
  plan time — do not copy CONTEXT's list without checking.** (This session re-derived them
  independently and confirmed CONTEXT's list exactly — see § A.4.)
- **D5-13:** Phase 5 carries ONE `checkpoint:human-verify gate="blocking"`, scoped to the vocabulary
  hole D5-01 leaves (does the union of the four modules' reason vocabularies cover every
  governed-stop condition Phases 1-4's success criteria name?). **NOT performed.** Copy
  `tests/test_aa4_run_orchestration_checkpoint_record.py`'s structure exactly — two permissible
  SUMMARY states only (`DEVELOPER RESPONSE (VERBATIM):` or literal `RULING NOT PERFORMED` with a
  reason). Never satisfied by agent-authored text; never auto-approvable.

**Baseline policy, phase record, placement:**
- **D5-14:** A gate and the work that closes it live in the SAME plan. No plan ever ends red. Task 1
  builds the gate and records it failing with the exact red set verbatim in the SUMMARY; later tasks
  close the gap; final `verify` is all-green. 554 is a floor (D3-30), never absorbed.
- **D5-15:** Phase 5 emits a committed structural map, byte-compared by a golden test (D4-03's
  shape). Committed: the 75-code-to-test correspondence, the three sweep exclusions with reasons,
  the derived file surfaces. Volatile (suite count, ruff version, blocked-run result, sweep file
  count) stays in plan SUMMARYs only.
- **D5-16:** Phase-5 support modules live under `tests/`. No Phase 5 file may carry a prior phase's
  name marker (proven by probe, not assumed — see § D below for the re-confirmed marker tables).

**Carried forward, locked, not re-litigated:** D-01 (zero new deps, `pyproject.toml` byte-unchanged,
extended `git diff --quiet` command now covers `pyproject.toml` + `src/hayes_verify/contracts.py`
+ the prior-phase test files D5-04 must prove unchanged); D-02 capability-by-absence; D-05 no
governance condition raises; D-11 distinct "could not verify" seams outrank "verified and failed";
D-16 module-owned frozen vocabularies, no shared registry; D3-30 full-suite-per-plan baseline
policy, 554 is the floor; D3-31 `.pytest-temp/`/`.pytest_cache/` gitignored, must be excluded from
any tree-derived surface; D4-16 no sink test writes to real `evidence/aa4_runs/`; no `conftest.py`
and no `tests/__init__.py` exist anywhere, pytest prepend-mode load-bearing; `assert_pure`/
`import_closure` imported from `tests/test_aa4_launcher_purity.py`, never reimplemented; every gate
ships a non-vacuity control; derivation over enumeration.

### Claude's Discretion (research these, recommend — do not lock)
- The coverage gate's exact analyser design within D5-03's rule: how public governed entry points
  are identified per module; whether the analyser is its own module or lives in the gate's test
  file; how helper indirection beyond `parametrize` is handled.
- The exact naming of every Phase 5 file, subject to D5-16.
- The shape-tightened credential patterns' exact regexes and payload-length thresholds.
- The netblock plugin's exact surface (which functions/methods blocked, exception type), subject to
  the "never replace `socket.socket` itself" constraint.
- The committed map's filename, placement, and format; the golden/SUMMARY split.
- Plan and wave decomposition; how the four gates are distributed across plans (subject to D5-14).
- The `# noqa` comment's exact wording.

### Deferred Ideas (OUT OF SCOPE)
- Pinning `ruff` to an exact version in `pyproject.toml` (D5-06 makes it documentary only; amending
  D-01 would need an explicit, separately recorded reversal).
- Widening `FORBIDDEN_CALLS` with additional filesystem verbs — untouched this phase.
- Making the runtime network block continuous/default (needs `conftest.py`/`addopts`, which TEST-04
  forbids).
- A generated cross-module reason-code index as a standalone artifact (D5-15's committed map
  materially advances this, but judging it as an index is Phase 6's job).
- A live `RunRecordSink`/`AuthorizationProvider`/`EvidenceDispatcher` — no run is authorized.
- Amending the authorization artifact if a grantee of record is ever produced — not licence to fill
  `granted_to`.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| TEST-01 | Each of the four modules has a fixture test suite that passes offline with no network access | § A.1 (554-test baseline re-measured), § B (validation architecture for criterion 1), § C.2 (socket-block plugin mechanics), § A.2 (the one unreproduced claim) |
| TEST-02 | Fixture tests cover the governed-stop path for every fail-closed condition, not only the success path | § A.3 (75-code census, 9 zero-reference codes re-confirmed), § C.1 (AST coverage analyser design, both concrete cases verified empirically), § D (D5-13 checkpoint precedent) |
| TEST-03 | Test fixtures contain no real credentials, tokens, or private-key material | § A.4 (958-path sweep, 19 loose / 3 tightened hits re-measured), § C.3 (regex construction, mandatory control verified) |
| TEST-04 | The suite runs under the project's existing pytest and ruff configuration | § A.1 (ruff SIM103 confirmed at exact line), § B (criterion 4 validation architecture), D5-06/D5-07 (locked) |
</phase_requirements>

## Summary

Phase 5 builds four verification gates over code that already exists and is fully tested at the
per-module level; nothing here writes new production capability. This session re-ran every
drift-prone measurement 05-CONTEXT.md flagged, and **every measurement except one matched
CONTEXT's stated figures exactly** (554 passed AA4=480/Wave2D=74, `git status --porcelain`=255, one
ruff error at the exact cited line, 75 reason codes with exactly the same 9 zero-reference ORCH_
codes, and the credential sweep's 18-loose→3-tightened reduction reproduced with the identical
three excluded files). The one measurement that came out differently — the total tracked+untracked
path count (958 here vs 957 in CONTEXT) and consequently one extra loose credential-pattern hit
(19 vs 18) — is explained: it is 05-CONTEXT.md itself, which discusses the `ghp_` pattern in prose
and did not exist on disk at the moment CONTEXT's own measurement was taken. This is reported, not
harmonized away.

One specific claim in CONTEXT could not be reproduced this session: that replacing the
`socket.socket` **class** (rather than patching its methods) breaks pytest collection with a
`TypeError` in two named Wave 2D test files. Three independent read-only reproduction attempts
(subclass replacement, a non-subclassing duck-typed stub, and a bare `MagicMock()` instance) all
collected and ran cleanly — and the two named files do not currently import `ssl`/`requests`/
`urllib3` even transitively, so there is nothing in the current tree that would trigger the failure
mode described. This does not change the recommended design (patch methods, never the class,
per D5-09 — locked, and free to follow regardless), but the planner should not cite the TypeError as
a fact re-confirmed this session, only as inherited caution from a prior measurement this session
could not independently verify.

**Primary recommendation:** Build all four gates with derivation-over-enumeration and an intrinsic
or explicit non-vacuity control, per plan D5-14's shape (gate first, observed red, then closed in
the same plan). The socket-block plugin lives at `tests/aa4_suite_netblock.py` (or similar,
collision-checked per § D) and is loaded via `-p tests.aa4_suite_netblock` — confirmed empirically
this session to resolve correctly under Python's implicit namespace packages with `tests/` carrying
no `__init__.py`, invoked the project's required way (`./.venv/Scripts/python.exe -m pytest -p
tests.<module_name> ...`) from the repository root.

## Architectural Responsibility Map

Phase 5 has no client/server/database tiers — it is entirely test-and-static-analysis tooling over
an existing single-process Python codebase. The map below is by test-suite layer instead.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Governed-stop coverage census (75 codes) | Static analysis (AST over `tests/`) | Source modules (read-only, for vocabulary extraction) | The gate imports the four modules to read their own constants; it never imports them to execute anything |
| Offline-suite proof (subprocess channel) | Import-closure gate (extends Gate F-2) | `aa4_git_object_provider.py` (the one sanctioned `subprocess` importer) | Static import graph inspection, no process execution needed |
| Offline-suite proof (in-process channel) | pytest plugin (`-p`, socket patch) | Whole 554-test suite (asserts over it) | Runtime patch during test session; scoped to test process only |
| Credential sweep | Filesystem scan (`git ls-files` + `git ls-files --others`) | None | Read-only, no test execution required |
| Coverage-to-test structural map | Committed golden file + byte-compare test | Regeneration script/command | Follows D4-03's existing shape exactly |
| D5-13 vocabulary-completeness judgement | Human checkpoint (`checkpoint:human-verify`) | Prepared recommendation (agent-authored, non-binding) | No test can settle "did the modules name every condition" — it is a judgement on what the code structurally cannot see |

## Standard Stack

### Core
No new dependencies. D-01 (locked, carried through every prior phase) forbids any edit to
`pyproject.toml`. Everything Phase 5 needs is already present:

| Tool | Version (measured this session) | Purpose |
|------|------|---------|
| Python | 3.12 (via `./.venv/Scripts/python.exe`) | Interpreter — never bare `python` (T-1-28) |
| pytest | (project's existing pin, unchanged) | Test runner — `-p` plugin loading, `parametrize` |
| ruff | `0.16.3` (confirmed: `./.venv/Scripts/python.exe -m ruff --version` → `ruff 0.16.3`) | Lint gate |
| `ast` (stdlib) | — | AST-based coverage analyser (D5-02/03) |
| `socket` (stdlib) | — | Runtime network-block plugin (D5-09/10) |
| `re` (stdlib) | — | Shape-tightened credential regexes (D5-11) |
| `json`/`pathlib` (stdlib) | — | Golden-file structural map (D5-15) |

### Supporting
None new. Reused from prior phases: `assert_pure`/`import_closure` (import from
`tests/test_aa4_launcher_purity.py`, never reimplement — D3-24/F-1), the four modules'
`PRIMARY_REASON_PRECEDENCE`/reason-code constants (read, not modified).

### Alternatives Considered
Not applicable — D-01 forecloses adding any library, and every mechanism this phase needs
(AST inspection, socket patching, regex, JSON) is stdlib.

**Installation:** none. Zero packages installed this phase.

**Version verification:**
```
./.venv/Scripts/python.exe -m ruff --version
# ruff 0.16.3
```

## Package Legitimacy Audit

**Not applicable.** Zero external packages are installed or proposed by this phase (D-01, carried
forward unchanged from Phases 1-4). No `slopcheck`/registry verification is required.

## Architecture Patterns

### System Architecture Diagram

```
                         ┌─────────────────────────────────────────┐
                         │   ./.venv/Scripts/python.exe -m pytest   │
                         │        -p tests.aa4_suite_netblock       │
                         └───────────────────┬───────────────────┘
                                              │
                    ┌─────────────────────────┼─────────────────────────┐
                    │                         │                         │
                    ▼                         ▼                         ▼
        ┌───────────────────────┐  ┌─────────────────────┐  ┌──────────────────────┐
        │  socket.socket.connect │  │  554 collected tests │  │ import-closure gate  │
        │  socket.socket.connect_ex│ (480 AA4 + 74 Wave2D)│  │ (extends Gate F-2)   │
        │  socket.create_connection│  each runs against    │  │ static AST import    │
        │  socket.getaddrinfo    │  │  fixtures only        │  │ graph, no execution  │
        │  → raise on call       │  └──────────┬───────────┘  └──────────────────────┘
        └───────────┬────────────┘             │
                    │ in-process channel        │ all 554 must pass
                    │ blocked                    ▼
                    │                  ┌──────────────────────────┐
                    │                  │  Coverage analyser (AST) │
                    │                  │  walks tests/test_*.py   │
                    │                  │  test_* FunctionDefs     │
                    └─────────────────▶│  1. assert-body Constant │
     (subprocess channel NOT blocked;  │     strings              │
      only bounded by F-2 import       │  2. parametrize decorator│
      allowlist + verb allowlist —     │     Constant strings     │
      write this gap down explicitly)  │  3. calls one of the     │
                                       │     module's public       │
                                       │     governed entry points │
                                       └────────────┬─────────────┘
                                                    │
                                                    ▼
                                       ┌──────────────────────────┐
                                       │ 75-code expected set     │
                                       │ (read from the 4 modules'│
                                       │  own LAUNCH_/RUNTIME_/   │
                                       │  EVIDENCE_/ORCH_ consts) │
                                       │ vs. behaviour-coupled    │
                                       │ covered set → red/green  │
                                       └────────────┬─────────────┘
                                                    │
                                                    ▼
                                       ┌──────────────────────────┐
                                       │ Committed golden map      │
                                       │ (D5-15, D4-03's shape):   │
                                       │ code → covering test,     │
                                       │ 3 sweep exclusions,       │
                                       │ derived file surfaces     │
                                       │ byte-compared each run    │
                                       └──────────────────────────┘

  Separately, repository-wide (not suite-scoped):
        ┌────────────────────────────────────────────────┐
        │ git ls-files + git ls-files --others            │
        │  --exclude-standard  →  958 paths                │
        │  scan each for shape-tightened patterns:         │
        │  gh[ps]_{36,} / github_pat_{40,} / PEM+END       │
        │  → 3 hits, all 3 are the known synthetic control │
        │  minus exactly 3 asserted exclusions              │
        └────────────────────────────────────────────────┘
```

### Recommended Project Structure
```
tests/
├── aa4_suite_netblock.py            # D5-09/10: the -p-loaded socket-block plugin
├── aa4_suite_coverage_analyser.py   # D5-01/02/03: AST coverage analyser (or inline in the gate test file — Claude's discretion)
├── test_aa4_suite_coverage.py       # the coverage gate test(s), imports the analyser + all 4 modules
├── test_aa4_suite_offline.py        # the blocked-run named-command test + non-vacuity unit test
├── test_aa4_suite_credential_sweep.py  # D5-11/12: repository-wide sweep + 3-exclusion assertion
├── test_aa4_suite_structural_map.py # D5-15: golden byte-comparison gate
├── test_aa4_suite_checkpoint_record.py  # D5-13: copy of test_aa4_run_orchestration_checkpoint_record.py, Phase-5-scoped
└── fixtures/
    └── aa4_suite_governance_map.json   # D5-15's committed golden structural map (if JSON chosen)
```
All names above use the neutral `aa4_suite_*` stem CONTEXT recommends — see § D for the exact
marker-collision check performed against each proposed name.

### Pattern 1: Behaviour-coupled reason-code coverage (D5-01/02/03)

**What:** A code counts as "covered" only when both hold for some single `test_*` function: (a) the
code's literal string is named in an `assert` statement OR in that function's own
`@pytest.mark.parametrize` decorator argument, AND (b) the same function's body contains a `Call`
node whose target resolves to one of the owning module's public governed entry points.

**When to use:** Exactly this gate — nothing else in the phase needs it.

**Verified empirically this session, both concrete cases:**
```python
# tests/test_aa4_real_evidence.py:916-938 — NOT covered under D5-03's rule.
# _TIER_1_CODES/_TIER_2_CODES/_TIER_3_CODES name 16 codes via getattr(module, code),
# never via assert-on-a-literal-string and never via parametrize; the enclosing test
# calls no acquire_governed_evidence() (no public entry point invoked at all).
_TIER_1_CODES = (
    module.EVIDENCE_AUTHORIZATION_PROVIDER_UNAVAILABLE,
    module.EVIDENCE_AUTHORIZATION_ABSENT,
    ...
)
def test_reason_vocabulary_is_internally_consistent():
    for code in module.ALL_REASON_CODES:
        assert getattr(module, code) == code   # <- asserts equality of module attrs, not a
                                                 #    literal string match against a named code
    enumerated = set(_TIER_1_CODES) | set(_TIER_2_CODES) | set(_TIER_3_CODES)
    assert enumerated == set(module.ALL_REASON_CODES)
    # no call to module.acquire_governed_evidence(...) anywhere in this function

# tests/test_aa4_real_evidence.py:295-320 — covered under D5-03's rule.
@pytest.mark.parametrize(
    ("build_clock_provider", "expected_code"),
    [
        (lambda: _raising_seam(RuntimeError), module.EVIDENCE_CLOCK_UNAVAILABLE),
        (lambda: _fixed_clock(12345), module.EVIDENCE_CLOCK_UNAVAILABLE),
        (lambda: _fixed_clock("NOT-A-DATE"), module.EVIDENCE_CLOCK_MALFORMED),  # line 301
    ],
)
def test_broken_clock_never_reports_unexpired(build_clock_provider, expected_code):
    envelope = _run(clock_provider=build_clock_provider(), evidence_provider=_empty_evidence_seam())
    #          ^-- _run() is defined at tests/test_aa4_real_evidence.py:131 as:
    #          "return module.acquire_governed_evidence(**params)"
    #          module.acquire_governed_evidence is the module's public governed entry point.
    codes = _codes(envelope)
    assert expected_code in codes
```
`EVIDENCE_CLOCK_MALFORMED`'s string appears as a `Constant` inside the `@pytest.mark.parametrize`
decorator's argument list at line 301 (not inside an `assert`), and the test function's body calls
`_run(...)` which is a thin wrapper around `module.acquire_governed_evidence(...)`. Both conditions
of D5-03 hold. This is why the analyser must resolve one level of test-local helper indirection
(`_run` → `module.acquire_governed_evidence`) OR must count `_run`'s own call as sufficient, since
`_run` itself is defined in the same test file and directly calls the entry point. **Recommendation:
do not try to resolve indirection generally — instead, walk each `test_*` function's own AST body
(not helpers it calls) for `Call` nodes, and separately confirm that at least one such `Call`'s
callee ultimately reaches a public entry point by checking one level of local same-file
helper functions (`_run`, `_seal`, etc.) whose own bodies call the entry point.** This is the
smallest rule that gets the two verified cases right without doing general call-graph resolution.

**No `__all__` exists in any of the four modules** (confirmed by grep — zero `__all__` occurrences
across all four). Public governed entry points must be named by an explicit small per-module
allowlist, not derived from `__all__`. Naming conventions are inconsistent across modules
(`build_*`, `evaluate_*`, `seal_*`, `describe_*`, `classify_*`, `aggregate_*`, `reconstruct_*`), and
not every non-underscore top-level function is a governed entry point — e.g.
`describe_frozen_target_binding`/`describe_live_environment_source` in `aa4_live_runtime.py` are
descriptive helpers, not governed-stop-producing entry points. **Verified candidate entry points
per module, by which functions the modules' own existing tests actually invoke to drive a
governed result:**

| Module | Candidate public governed entry point(s) | Call form used in existing tests |
|---|---|---|
| `aa4_github_app_launcher` | `build_github_app_binding` | bare name (`from ... import build_github_app_binding`) |
| `aa4_live_runtime` | `build_ctrl039_runtime_binding`, `reconstruct_frozen_target_binding` | bare name (`from ... import ...`) |
| `aa4_real_evidence` | `acquire_governed_evidence` | attribute (`module.acquire_governed_evidence`) |
| `aa4_run_orchestration` | `seal_blocked_run`, `evaluate_run_authorization`, `classify_upstream_envelope`, `aggregate_underlying_results` | attribute (`module.seal_blocked_run`, etc.) |

The analyser must therefore detect BOTH `ast.Name`-callee calls (bare-import modules) and
`ast.Attribute`-callee calls whose `.attr` matches an allowlisted name (aliased-import modules) —
confirmed by reading each test file's own import block (`aa4_github_app_launcher`/`aa4_live_runtime`
use `from ... import name, name, ...`; `aa4_real_evidence`/`aa4_run_orchestration` use
`from hayes_verify import aa4_X as module`). **`aa4_live_runtime` likely needs more than one
allowlisted entry point** since `reconstruct_frozen_target_binding` (not `build_ctrl039_runtime_binding`)
is what most of its existing tests call directly — verify this at plan time by running the analyser
against the existing 480 AA4 tests and confirming every code judged "covered today" matches manual
inspection, before trusting it against the 9 currently-unreferenced codes.

**Machinery-inside-a-gate risk (explicitly named in D5-03):** keep the analyser to the smallest rule
that separates the two verified cases. Give it its own dedicated tests exercising: (1) a synthetic
fixture test function that names a code only in a docstring/comment (must NOT count), (2) a function
that asserts a code but calls no entry point (must NOT count — this is exactly the false-green
shape), (3) a function that names a code via `parametrize` and calls an entry point via a same-file
helper (must count — the verified real case), (4) a function that asserts a code AND calls an entry
point directly (must count — the simple case).

### Pattern 2: Socket-block pytest plugin (D5-08/09/10)

**What:** A module loaded by `-p <dotted.module.path>` at the pytest command line that, at import
time, monkeypatches the *methods* `socket.socket.connect`/`connect_ex` and the *module-level
functions* `socket.create_connection`/`socket.getaddrinfo` to raise, without ever reassigning
`socket.socket` itself.

**Verified this session — module resolution mechanics:** With no `tests/__init__.py` (confirmed
absent — `ls tests/__init__.py` style check via the existing purity gates' own commentary, and no
such file exists anywhere in this repo per 05-CONTEXT.md's carried-forward note), a plugin file at
`tests/aa4_suite_netblock.py` is loadable via `-p tests.aa4_suite_netblock` — Python's implicit
namespace-package resolution (PEP 420) makes `tests` an importable namespace package the moment the
repository root is on `sys.path`, which it is whenever pytest is invoked as
`./.venv/Scripts/python.exe -m pytest ...` from the repository root (`-m` puts CWD at
`sys.path[0]`). **Reproduced in an isolated scratch repository this session:** a plugin file at
`<root>/tests/aa4_netblock_probe_plugin.py` with no `tests/__init__.py`, loaded via
`-p tests.aa4_netblock_probe_plugin`, imported and executed correctly, and a test asserting the
patched `connect()` raised passed. This confirms the dotted-namespace-package form is the correct
`-p` argument, not a bare filename and not a `sys.path`/`PYTHONPATH` hack.

**Verified this session — the block actually blocks, using methods only (not the class):**
```python
# Prototype verified this session (scratch plugin, then run against this repo's full 554-test suite):
import socket

class _NetworkBlockedError(OSError):
    pass

def _blocked_connect(self, *args, **kwargs):
    raise _NetworkBlockedError("network access blocked by test harness")

def _blocked_connect_ex(self, *args, **kwargs):
    raise _NetworkBlockedError("network access blocked by test harness")

def _blocked_create_connection(*args, **kwargs):
    raise _NetworkBlockedError("network access blocked by test harness")

def _blocked_getaddrinfo(*args, **kwargs):
    raise _NetworkBlockedError("network access blocked by test harness")

socket.socket.connect = _blocked_connect
socket.socket.connect_ex = _blocked_connect_ex
socket.create_connection = _blocked_create_connection
socket.getaddrinfo = _blocked_getaddrinfo
```
Run against the full suite this session (`PYTHONPATH=<scratch> ./.venv/Scripts/python.exe -m pytest
-q -p method_patch_plugin`): **554 passed**, matching the unpatched baseline exactly. Run against a
synthetic non-vacuity test that calls `socket.socket(...).connect(...)`,
`socket.create_connection(...)`, and `socket.getaddrinfo(...)` directly: **all three raised
`OSError` as expected, 1 passed.** This is the mandatory always-running control D5-10 requires.

**On the class-replacement claim — see § A.2. This session could not reproduce the specific
TypeError CONTEXT cites, using three different replacement techniques, against the two named Wave
2D files in the current tree (neither of which currently imports `ssl`/`requests`/`urllib3` even
transitively).** The "patch methods, never the class" design remains the right choice regardless —
it is strictly narrower in effect and is D5-09's locked decision — but do not present the specific
TypeError as reconfirmed. If the planner wants a fresh, current-session confirmation either way, the
read-only command to try is:
```bash
./.venv/Scripts/python.exe -m pytest --collect-only -q -p <scratch-plugin-that-replaces-the-class> \
  tests/test_github_branch_policy_family.py tests/test_github_security_monitoring_family.py
```
run from a `PYTHONPATH`-added scratch directory (never write the probe plugin into the tracked
`tests/` directory).

### Pattern 3: Shape-tightened credential sweep (D5-11/12)

**What:** Regex patterns that require the artefact's actual payload shape, not merely its prefix.

**Verified this session — the exact regexes, and their measured effect:**
```python
import re

TOKEN_PATTERN = re.compile(r"gh[ps]_[A-Za-z0-9]{36,}")           # ghp_/ghs_ + >=36-char payload
FINE_GRAINED_PATTERN = re.compile(r"github_pat_[A-Za-z0-9_]{40,}")  # github_pat_ + >=40-char payload
PEM_PATTERN = re.compile(r"-----BEGIN ([A-Z ]+PRIVATE KEY)-----.*?-----END \1-----", re.S)
```
Applied to all 958 tracked-plus-untracked paths this session: **3 hits**, all three files containing
only the one known synthetic control string
`-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----`
(verified — each of the three files has exactly one PEM-shaped match and zero token/fine-grained
matches). See § A.4 for full detail.

**Mandatory control, verified this session:** a real-shaped key (`-----BEGIN RSA PRIVATE
KEY-----` + 3 lines of 64 `A` characters + `-----END RSA PRIVATE KEY-----`) and a real-shaped token
(`ghp_` + 36 alphanumeric characters) written to a `tempfile.TemporaryDirectory()` path were both
detected by the patterns above (`pem detected: True`, `token detected: True`).

### Pattern 4: Golden byte-comparison structural map (D5-15, D4-03's shape)

**What:** `tests/test_aa4_run_orchestration.py:474-498`
(`test_sealed_record_matches_the_golden_fixture_byte_for_byte`) is the shape to follow: produce the
artifact fresh, compare byte-for-byte against a committed file, and on mismatch report the *first
diverging line* rather than a bare `assert produced == golden`, so a failure is diagnosable. A
second, independent test (`test_golden_record_carries_the_expected_governed_properties`) asserts
structural properties against the *committed file directly*, "independently of any fresh seal," so
a reviewer who runs nothing else still has a self-standing artifact to read.

```python
# Source: tests/test_aa4_run_orchestration.py:474-498 (read this session)
def test_sealed_record_matches_the_golden_fixture_byte_for_byte(tmp_path):
    outcome = _seal(tmp_path=tmp_path)
    produced = sink.serialize_record(outcome.sealed_record)
    golden = GOLDEN_PATH.read_text(encoding="utf-8")
    if produced != golden:
        produced_lines, golden_lines = produced.splitlines(), golden.splitlines()
        first_diff = next(
            (i for i, (a, b) in enumerate(zip(produced_lines, golden_lines)) if a != b),
            min(len(produced_lines), len(golden_lines)),
        )
        raise AssertionError(f"golden fixture diverged at line {first_diff + 1}: ...")
```

**For D5-15, the committed record should hold:** the 75-code-to-covering-test correspondence (code
→ file:function or "UNCOVERED"), the three sweep exclusions with their reasons, and the derived
file surfaces (the AA4 glob file count, per D5-07). **The plan SUMMARYs, not the golden file, should
hold:** the observed suite pass count, the observed ruff version, the blocked-run result, and the
sweep's total scanned-path count — anything a Wave 2D-only commit could change without Phase 5's own
work changing.

### Anti-Patterns to Avoid
- **Lexical (non-behaviour-coupled) coverage counting** — D5-02 rejected this explicitly: it grants
  green to the tautology test at `tests/test_aa4_real_evidence.py:916-938`, verified this session to
  in fact call no entry point.
- **Replacing `socket.socket` the class** rather than patching its methods — the locked decision
  forbids this regardless of whether this session could reproduce the specific breakage.
- **Hand-written expected-set enumeration compared to itself (T-2-43 shape)** — every derived
  surface in this phase (reason-code set, file surface, path list for the sweep) must come from
  walking the tree/module, never from a literal list asserted against itself.
- **A grep gate or AST gate that is only described, not written** — per `CLAUDE.md`, every mitigation
  in this phase's threat model must name a test function or command that a reader can run.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|--------------|-----|
| Purity/import-closure checking | A new AST import-graph walker | `assert_pure`/`import_closure` imported from `tests/test_aa4_launcher_purity.py` | D3-24/F-1 — proved non-vacuous against nine violator fixtures; a pasted local copy is the exact failure mode the analyser-identity pin (`test_purity_analyser_is_the_launcher_gates_analyser`) exists to catch |
| Test discovery/parametrization | A custom test-loop-with-manual-counter | `pytest.mark.parametrize` | Already the project's convention; each parametrized case counts individually toward the plan's "N passed" floor |
| Repository file enumeration | `os.walk` with manual exclusion logic | `pathlib.Path.rglob("*")` filtered by `path.suffix`/`path.parts`, matching the exact shape of the three existing purity gates | Consistency with the proven derivation pattern; `.rglob` is already what all three prior phases use and is proven to reach `tests/fixtures/` (a non-recursive `iterdir` famously missed it in Phase 2 — SEC-14) |
| Credential detection | A general secrets-scanning library | The project's own shape-tightened regex triad | D-01 forbids new dependencies; the existing `_KEY_MATERIAL_PATTERNS` shape in `tests/test_aa4_launcher_purity.py` is the base to extend, not replace |

**Key insight:** every mechanism this phase needs is already proven somewhere in this repository at
smaller scale (Gate F-1/F-2, the per-phase file-surface derivations, the per-phase key-material
sweep, D4-03's golden comparison). Phase 5's job is almost entirely "widen an existing, already-
non-vacuous pattern to the whole tree," not invent new machinery — which is also why the machinery-
inside-a-gate risk (D5-03) is worth taking seriously: the one genuinely new piece (the
behaviour-coupled coverage analyser) is the one place this phase is building something that has no
smaller-scale precedent in this codebase.

## Common Pitfalls

### Pitfall 1: A Phase 5 filename collides with a prior phase's derived-surface marker
**What goes wrong:** A file named e.g. `test_aa4_run_orchestration_coverage.py` matches Phase 4's
`_PHASE_FOUR_NAME_MARKERS` (`"aa4_run_orchestration"` is a substring), so Phase 4's own
`test_phase_four_file_surface_is_derived_from_the_tree` set-equality assertion (line 182) fails —
**not** a Phase 5 test.
**Why it happens:** all three prior gates derive their surface by `marker in path.name` substring
matching, recursively over `schemas/`, `src/hayes_verify/`, `tests/` (and `contracts/` for Phase 4).
**How to avoid:** name every Phase 5 file so it contains none of the eleven confirmed markers (§ D).
**Warning signs:** a test failure whose name says "phase_two"/"phase_three"/"phase_four" appears
during a Phase 5 plan's `verify` run — this is the misdiagnosis CONTEXT explicitly warns about
("reads as Phase 4 broke").

### Pitfall 2: Treating "any reference under tests/" as coverage
**What goes wrong:** grants green to a code named only in a comment explaining why it is *not*
tested (the WR-04 shape) or in a module-level tuple that's never checked against a live call.
**Why it happens:** it's the easiest analyser to write — literally the "9 unreferenced codes"
plain-substring scan this session ran to confirm CONTEXT's floor figure.
**How to avoid:** D5-02/D5-03's assert-or-parametrize-plus-entry-point-call rule, verified this
session against both concrete cases.
**Warning signs:** the coverage gate reports a number close to 75 - 0 = 75 covered with very little
new test-writing needed — that is the tautology-test false green, not real coverage. (This session's
"true floor is 9 unreferenced, but the behaviour-coupled figure is unmeasured and almost certainly
higher than 9" — build the analyser and let it report the real number; do not assume it will land
near 9 or 18.)

### Pitfall 3: The blocked-run's guarantee is opt-in, not automatic
**What goes wrong:** an operator runs `pytest -q` (no `-p`) and believes the offline guarantee
applies.
**Why it happens:** TEST-04 forbids modifying the pytest configuration (`addopts`), so the block
cannot be made default without either an `addopts` edit or a `conftest.py` — both forbidden.
**How to avoid:** state the limit explicitly in the phase record and the SUMMARY, per D5-10's
"acknowledged limit" language — this is not a defect to fix, it's a true narrower claim to write
down (D3-18's discipline).
**Warning signs:** Phase 6's review describing offline operation as unconditional rather than
"true when the named command is run."

### Pitfall 4: Assuming the socket block covers the subprocess channel
**What goes wrong:** describing the suite as "cannot reach the network" without qualification.
**Why it happens:** it reads better, and both `aa4_git_object_provider.py` (shells to `git`) and
`pilots/github_collectors.py` (shells to `gh`) walk straight through an in-process socket patch.
**How to avoid:** D5-08's "write the hole down" requirement — name both channels and which
mechanism covers which, explicitly, in the same record.
**Warning signs:** a threat-model row whose Mitigation Plan cell says "sockets blocked" with no
mention of the subprocess channel.

## Code Examples

### Detecting entry-point calls in both import styles (AST)
```python
# Illustrative — not yet built. Needs verification against the real 480-test AA4 surface
# before being trusted as the analyser's final form (see Pattern 1 above for the nuance around
# aa4_live_runtime's likely-multiple entry points and one-level helper indirection).
import ast

def function_calls_allowlisted_entry_point(
    func_node: ast.FunctionDef, allowlisted_names: frozenset[str]
) -> bool:
    for node in ast.walk(func_node):
        if not isinstance(node, ast.Call):
            continue
        target = node.func
        if isinstance(target, ast.Name) and target.id in allowlisted_names:
            return True
        if isinstance(target, ast.Attribute) and target.attr in allowlisted_names:
            return True
    return False
```

### Deriving the 75-code expected set from the modules themselves (D5-01)
```python
# Verified this session: this exact Final[str]-self-assignment pattern, with the multi-line
# parenthesised form some codes use, recovers all 75 codes across the four modules.
import re

def module_owned_reason_codes(source_text: str, prefix: str) -> tuple[str, ...]:
    pattern = re.compile(
        rf'^({re.escape(prefix)}[A-Z0-9_]+)\s*:\s*Final\[str\]\s*=\s*\(?\s*\n?\s*"\1"',
        re.MULTILINE,
    )
    return tuple(sorted(set(pattern.findall(source_text))))

# module_owned_reason_codes(open("src/hayes_verify/aa4_run_orchestration.py").read(), "ORCH_")
# → 29 codes, matching CONTEXT's cited figure and this session's re-measurement exactly.
```
Note: reading the module's *source text* with a regex (as above) is one option for deriving the
vocabulary; reading the *imported module object*'s attributes (`vars(module)`, filtered by prefix
and by `getattr(module, name) == name`) is the other, and is arguably more robust since it doesn't
need to track the `Final[str]` annotation syntax at all. Either satisfies D5-01's "reads their own
constants" requirement — the module-attribute approach is likely the smaller, more maintainable
choice and is recommended.

## State of the Art

Not applicable in the conventional sense (no external library API is drifting here). The one
"how has this project's own understanding changed" item worth recording:

| Prior approach | Current approach | When changed | Impact |
|---|---|---|---|
| Naive assert-scoped or plain-substring reference counting for coverage | D5-02/D5-03's behaviour-coupled AST rule | This phase's own context-gathering session (2026-08-29/30) | The naive scan reported 18 uncovered, later corrected to 9 (undercounting some codes that ARE covered via `parametrize`) — and even 9 is now understood to be a floor, not the true uncovered figure, since the *true* rule (assert-or-parametrize AND entry-point-call) has not yet been run |

**Deprecated/outdated:** the "18 uncovered" figure cited early in CONTEXT's own provenance note is
explicitly superseded within CONTEXT itself — do not resurrect it.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `aa4_live_runtime`'s complete set of "public governed entry points" is `build_ctrl039_runtime_binding` plus `reconstruct_frozen_target_binding` (not a longer or shorter list) | Pattern 1 / candidate entry-point table | If the allowlist is too short, some RUNTIME_ codes that ARE genuinely behaviour-tested get misjudged as uncovered (false red, wastes planner effort investigating a non-gap); if too long (includes a non-governed helper), a test could get credited for coverage it doesn't provide (false green, reintroducing exactly the risk D5-03 exists to close) |
| A2 | The `TypeError: function() argument 'code' must be code, not str` collection failure CONTEXT.md attributes to replacing `socket.socket` itself is real, but requires a technique or codebase state this session's three reproduction attempts did not hit | § A.2, Pattern 2 | Low risk to the *design* (patching methods instead of the class is free and already locked), but if a planner or executor cites the TypeError as "confirmed this session" that would misrepresent what was actually verified |
| A3 | The recommended `tests/aa4_suite_*.py` filenames (§ D) are collision-free against all eleven confirmed markers | § D | If wrong, a Phase 5 file would break a prior phase's own derived-surface gate, surfacing mid-execution as a false "Phase 2/3/4 broke" diagnosis — CONTEXT's own probe already demonstrated this exact failure mode once |

**If assumptions turn out correct:** no user confirmation is strictly required for A2/A3 (both are
falsifiable by a two-minute read-only command before the relevant plan starts). A1 should be
verified empirically (run a draft analyser against the 480 existing AA4 tests and manually spot-
check a sample of RUNTIME_-code assertions) before the coverage gate's expected-vs-covered
comparison is trusted for a real red/green verdict.

## Open Questions (RESOLVED)

> **Resolved at plan time, 2026-08-30**, and confirmed by `gsd-plan-checker`. Each question is
> discharged by a named plan below. Two further corrections to *this document* were found during
> planning and are recorded at the end of this section — read those before trusting § "Architecture
> Patterns" Pattern 1 or § "Validation Architecture"'s lint command.

1. **RESOLVED by plans 05-02 and 05-03** — the figure is measured, not estimated. Plan 05-03 Task 1
   builds the gate, observes it failing, and records the exact red set verbatim in the SUMMARY (D5-14);
   later tasks in that same plan close it. **What is the true behaviour-coupled coverage figure (vs. the 9-code floor)?**
   - What we know: 9 codes have zero plain-substring reference anywhere under `tests/` (re-confirmed
     this session, all 9 are `ORCH_`, identical set to CONTEXT's).
   - What's unclear: how many additional codes that DO have a substring reference will fail the
     stricter assert-or-parametrize-AND-entry-point-call test (e.g., codes referenced only in a
     comment, or in a module-level tuple like `_TIER_1_CODES`/`_MODULE_TIER_ONE_CODE`, both of which
     exist in this tree today and were both confirmed this session to name codes without exercising
     them via the pattern D5-03 requires).
   - Recommendation: this is explicitly D5-03's own point — build the analyser in the plan's Task 1,
     record the observed red set verbatim (per D5-14), and let that count be the answer. Do not
     estimate it in advance.

2. **RESOLVED by plan 05-02 Task 2** — the allowlist is validated empirically against the existing
   AA4 tests before the gate is trusted, exactly as the recommendation below specifies, rather than
   being assumed. **Exactly which functions in `aa4_live_runtime.py` should the entry-point allowlist include?**
   - What we know: `reconstruct_frozen_target_binding` and `build_ctrl039_runtime_binding` are both
     called directly (bare-name form) by existing tests; `build_live_environment_source` is also
     called but appears to build an input object rather than execute a governed check.
   - What's unclear: whether `build_evidence_request` also needs to be on the allowlist for
     `RUNTIME_EVIDENCE_REQUEST_MALFORMED`/`RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED` to be judged
     covered correctly.
   - Recommendation: before finalizing the allowlist, run the draft analyser against
     `tests/test_aa4_live_runtime.py`'s existing 15 (all-covered, per CONTEXT) `RUNTIME_` codes and
     confirm all 15 come out "covered" — if any come out red against code that's obviously tested by
     inspection, the allowlist is too narrow.

3. **RESOLVED by plan 05-06** — the per-condition table, as recommended below. The recommendation is
   prepared by an agent and remains a recommendation only; the ruling itself is D5-13's blocking human
   checkpoint and has **NOT** been performed. **Should the D5-13 checkpoint's prepared recommendation address all four modules' vocabularies
   together, or per-condition?**
   - What we know: the copied structure (`test_aa4_run_orchestration_checkpoint_record.py`) is
     Phase-scoped by directory glob, so it will accept any shape of recommendation text as long as
     the two-permissible-states rule holds.
   - What's unclear: whether Phase 6's D8 reviewer would be better served by a single yes/no
     judgement or a per-condition table (launcher permission/scope, DPAPI, runtime mismatch/
     non-GET/reviewer-collision, evidence authorization-absent/expired, orchestration expired-reuse/
     gate-stop-trail).
   - Recommendation: prepare the per-condition table — it is strictly more useful to a human ruling
     on it and costs nothing extra; this mirrors CONTEXT's own framing of the six named conditions.

### Two corrections to this document, found at plan time

Both were confirmed independently by the planner and by `gsd-plan-checker`, each by direct read of the
cited source. Correct the reading of this document accordingly; the measurements in § "Detailed
Measurement Log" are unaffected.

- **§ "Architecture Patterns" Pattern 1 and line 351 are wrong about the AST node form.**
  This document states that `EVIDENCE_CLOCK_MALFORMED` appears as an `ast.Constant` in its
  `parametrize` decorator. It does not. `tests/test_aa4_real_evidence.py:301` is
  `module.EVIDENCE_CLOCK_MALFORMED` — an `ast.Attribute` — and `tests/test_aa4_live_runtime.py:281`
  uses a bare `ast.Name`. An analyser matching only `ast.Constant` would report nearly all 75 codes
  uncovered. **Plan 05-02 carries a `<correction_to_research>` block requiring all three node forms**
  (`Constant`, `Attribute`, `Name`). `05-PATTERNS.md:149` repeats the same error.

- **§ "Validation Architecture"'s lint command (line ~727) is missing a fourth pattern.**
  D5-07's three-pattern glob reaches neither `tests/aa4_suite_netblock.py` nor
  `tests/aa4_suite_coverage_analyser.py`, because neither carries the `test_` prefix — so the one
  module carrying the offline guarantee would go unlinted, which D5-16 forbids. **Plan 05-04 adds
  `tests/aa4_*.py`**, verified to be a widening only that cannot reach a Wave 2D path (every Wave 2D
  test file is `test_*.py`), plus a gate asserting the four patterns cover the whole tree-derived AA4
  surface.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | All commands | ✓ | 3.12 (matches T-1-28's binding requirement) | — |
| pytest | Test execution, `-p` plugin loading | ✓ | Project's existing pin (unchanged) | — |
| ruff | Lint gate | ✓ | 0.16.3 (confirmed this session) | — |
| Network access | — | Not required, and not to be used | — | The whole phase is proving its absence is safe to assume |

**Missing dependencies with no fallback:** none.
**Missing dependencies with fallback:** none — this phase adds no new external dependency of any
kind.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest (project's existing pin; version not independently pinned by this phase per D5-06) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` — **byte-unchanged, D-01** |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_*.py` (480 AA4-only, ~11s measured this session) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` (554 total, ~13s measured this session) |
| Offline-proof command | `./.venv/Scripts/python.exe -m pytest -q -p tests.<netblock-plugin-module>` (554, ~11-12s measured this session under a prototype) |
| Lint command | `./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py` |

### Phase Requirements → Test Map
| Req ID | Behaviour | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| TEST-01 | Full suite passes under the socket-block plugin, no unmocked network call | integration (whole-suite) | `./.venv/Scripts/python.exe -m pytest -q -p tests.<netblock-plugin>` — asserts `554 passed` | ❌ plugin does not exist yet — Wave 0 |
| TEST-01 | The block itself actually raises when a connection is attempted | unit | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_offline.py::test_block_fires_on_direct_connection_attempt` | ❌ Wave 0 |
| TEST-02 | Every one of the 75 reason codes is behaviour-coupled-covered or explicitly recorded as an observed gap | static analysis (custom AST gate) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_coverage.py::test_all_reason_codes_are_behaviour_coupled_covered` | ❌ Wave 0 (this is the gate D5-14 requires to be observed failing first) |
| TEST-03 | Repository-wide sweep finds zero non-excluded matches; exactly 3 excluded; each exclusion contains only the synthetic control; a real-shaped key at a temp path is caught | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` | ❌ Wave 0 |
| TEST-04 | `ruff check` on the derived AA4 glob exits 0 after the `# noqa` is added; the pytest config file is byte-unchanged | command + structural | `./.venv/Scripts/python.exe -m ruff check <glob>` exits 0; `git diff --quiet -- pyproject.toml` exits 0 | ✓ command exists; gate test around the noqa comment itself is new — Wave 0 |
| (all) | The committed structural map matches a freshly regenerated one, byte-for-byte | golden comparison | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_structural_map.py::test_structural_map_matches_golden_byte_for_byte` | ❌ Wave 0 |

### Sampling Rate
- **Per task commit:** the scoped command for whatever this task's own gate is (e.g., the coverage
  analyser's own unit tests; the socket-block non-vacuity test) — this should run in well under 30
  seconds per D5-10's "cheap, always-running" design.
- **Per wave/plan merge:** the full 554-test suite (`./.venv/Scripts/python.exe -m pytest -q`), per
  D3-30's carried-forward policy — must show `554 passed` (or the plan's own new tests added on top,
  never fewer).
- **Phase gate:** the offline-proof command (`-p tests.<netblock-plugin>`) plus
  `./.venv/Scripts/python.exe -m ruff check <AA4 glob>` plus the golden byte-comparison, all green,
  before `/gsd:verify-work`.

### Wave 0 Gaps
- [ ] `tests/aa4_suite_netblock.py` — the `-p`-loaded socket-block plugin (D5-08/09/10)
- [ ] `tests/test_aa4_suite_offline.py` — the mandatory non-vacuity unit test plus the named
      whole-suite command's own recording test
- [ ] The coverage analyser itself (module or inlined — Claude's discretion) plus
      `tests/test_aa4_suite_coverage.py`, which is expected to start **red** against real gaps
      (D5-14) — the exact red set is unmeasured (see Open Question 1) and must be recorded verbatim
      in whichever plan's Task 1 builds it
- [ ] `tests/test_aa4_suite_credential_sweep.py` — the repository-wide sweep with its 3-exclusion
      assertion and mandatory real-shaped-key control
- [ ] `tests/test_aa4_suite_structural_map.py` plus the committed golden artifact (D5-15)
- [ ] `tests/test_aa4_suite_checkpoint_record.py` — the D5-13 copy of Phase 4's checkpoint-record
      gate, re-scoped to Phase 5's own `PHASE_DIR`
- [ ] Framework install: none — no new framework needed

## Security Domain

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-------------------|
| V2 Authentication | No | Phase 5 authenticates nothing; it verifies static test/lint state |
| V3 Session Management | No | No sessions exist in this codebase's scope |
| V4 Access Control | No | Not applicable to a static verification phase |
| V5 Input Validation | Partially — the credential-sweep regexes are themselves an input-validation-shaped control | The shape-tightened patterns in Pattern 3 above (payload-length-bound, matched-PEM-END) |
| V6 Cryptography | No new cryptography is introduced or evaluated | — |
| V14 Configuration | Yes — this IS a configuration-conformance phase (ruff/pytest config unmodified) | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py <extended per D5-04>` exits 0 |

### Known Threat Patterns for this stack
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|----------------------|
| A gate whose expected set is enumerated by hand and compared to itself (T-2-43) | Repudiation | Derive every expected set from the tree/module at test time, assert the derivation is non-empty, and assert set equality against a *derived*, not a hand-maintained, comparison target |
| A "mitigation" described in prose with no executable enforcement (T-1-19/T-1-22/T-1-07 pattern, named explicitly in `CLAUDE.md`) | Repudiation | Every Mitigation Plan cell in this phase's threat model must name a `test_*` function or a literal command; `CLAUDE.md`'s rule is binding project-wide |
| Real credential material committed to the repository (any form) | Information Disclosure | The shape-tightened repository-wide sweep (Pattern 3), plus the mandatory real-shaped-key-at-a-temp-path control proving the sweep is not vacuous |
| A subprocess channel that bypasses an in-process network block | Elevation of Privilege (bypassing the intended confinement) | Named explicitly per D5-08: the import-closure gate (extends Gate F-2) bounds who may import `subprocess`, and CR-02/CR-03's verb allowlist + environment allowlist + repository-confinement checks bound what the one sanctioned importer may do — write down that neither alone covers "the suite cannot reach the network" |
| A human checkpoint auto-approved or fabricated by an agent (the 01-06 precedent) | Repudiation / Spoofing of authority | Copy the two-permissible-SUMMARY-states structure exactly (`DEVELOPER RESPONSE (VERBATIM):` or literal `RULING NOT PERFORMED` with reason); never let an agent record a ruling it did not receive |

## Sources

### Primary (HIGH confidence — executed this session, read-only, against this exact tree)
- `./.venv/Scripts/python.exe -m pytest -q` — full-suite baseline
- `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_*.py` — AA4-only baseline
- `git status --porcelain | wc -l` — worktree baseline
- `git ls-files | wc -l` / `git ls-files --others --exclude-standard | wc -l` — path census
- `./.venv/Scripts/python.exe -m ruff --version` and scoped `ruff check` over the D5-07 glob
- Direct `Read`/`Grep` of `src/hayes_verify/aa4_*.py` (all four modules, reason-code constants)
- Direct `Read`/`Grep` of `tests/test_aa4_launcher_purity.py`,
  `tests/test_aa4_live_runtime_purity.py`, `tests/test_aa4_real_evidence_purity.py`,
  `tests/test_aa4_run_orchestration_purity.py`, `tests/test_aa4_run_orchestration_checkpoint_record.py`,
  `tests/test_aa4_run_orchestration.py` (golden comparison)
- Scratch-directory reproductions of the `-p` module-resolution mechanics and the socket-patch
  behaviour (three independent techniques), run against an isolated fake repository and against
  this repository's real test files, never writing into the tracked tree

### Secondary (MEDIUM confidence)
- 05-CONTEXT.md's own citations of `04-08-SUMMARY.md`, `01-06-SUMMARY.md`, `03-08-SUMMARY.md`,
  `04-09-SUMMARY.md` for the human-checkpoint precedent — read directly this session to confirm the
  `PHASE_DIR`/marker claims but not independently re-derived from first principles for every line

### Tertiary (LOW confidence / flagged)
- The specific `TypeError: function() argument 'code' must be code, not str` collection-failure
  claim for `socket.socket`-class replacement — could not be reproduced this session; see § A.2 and
  the Assumptions Log (A2)

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — zero new dependencies, entirely stdlib, verified by direct execution
- Architecture (the four gate designs): MEDIUM-HIGH — mechanics verified empirically (AST case
  extraction, `-p` module resolution, socket patching, regex shapes, golden-file shape); the exact
  analyser allowlist (aa4_live_runtime's entry points) is flagged as needing a dry run before trust
- Pitfalls: HIGH — every named pitfall was either directly observed in the existing tree this
  session (the false-green tautology test, the marker-collision mechanism) or is a locked decision
  from CONTEXT.md

**Research date:** 2026-08-30
**Valid until:** This tree drifts fast (CONTEXT.md's own words) — treat every measured number in
§ A as stale the moment any commit lands; re-run the named commands at plan time rather than citing
this document's numbers.

---

## Detailed Measurement Log

All commands below were run this session (2026-08-30) at HEAD `65d3aac4c3` on branch
`planning/aa4-d8-milestone`, using `./.venv/Scripts/python.exe` exclusively, read-only.

### A.1 — Suite baseline and worktree baseline

```
$ git log -1 --format="%H %ci"
65d3aac4c36734157cd4dc03c01d9dbd9608d3ad 2026-08-29 23:54:06 -0400
```
This is a later commit than CONTEXT's cited `faf428a205` (docs-only commits landed in between —
`5a3d829180`, `65d3aac4c3`, both `.planning/` documentation, per `git log`'s recent-commits summary
in the task's own git status block).

```
$ ./.venv/Scripts/python.exe -m pytest -q
554 passed in 12.98s
```
**Matches CONTEXT's count exactly (554); duration differs (9.50s cited vs 12.98s measured) —
duration is not a stable figure and should never be cited as a threshold.**

```
$ ./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_*.py
480 passed in 11.32s
```
**Matches CONTEXT's AA4-only count exactly (480).** 554 - 480 = 74 Wave 2D, also matching.

```
$ git status --porcelain | wc -l
255
```
**Matches CONTEXT's cited figure exactly (255).**

```
$ ./.venv/Scripts/python.exe -m ruff --version
ruff 0.16.3
```
**Matches CONTEXT's cited version exactly.**

```
$ ./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_*.py tests/test_aa4_*.py tests/fixtures/aa4_*/**/*.py
SIM103 Return the condition `0 <= second <= 59` directly
   --> src\hayes_verify\aa4_real_evidence.py:289:5
Found 1 error.
```
**Matches CONTEXT's cited finding exactly** — one error, `SIM103`, exact line 289, in
`_is_calendar_valid_instant`'s six-clause guard ladder (confirmed by reading the surrounding source:
the flagged span is lines 287-291, the closing `if not 0 <= second <= 59: return False` clause of
the uniform ladder).

### A.2 — The socket-class-replacement claim: reproduction attempted, not reproduced

Read-only confirmation that `ssl.SSLSocket` subclasses `socket.socket` in this environment:
```
$ ./.venv/Scripts/python.exe -c "import ssl, socket; print(issubclass(ssl.SSLSocket, socket.socket))"
True
```

Three independent reproduction techniques were tried, each in an isolated scratch directory added
to `PYTHONPATH` (never written into the tracked `tests/` directory), each run against the two named
files:

1. **Subclass replacement**, patching only `connect`/`connect_ex` on the subclass, class itself
   reassigned:
   ```
   $ PYTHONPATH=<scratch> ./.venv/Scripts/python.exe -m pytest --collect-only -q \
       -p repro_class_replace_plugin tests/test_github_branch_policy_family.py \
       tests/test_github_security_monitoring_family.py
   7 tests collected in 0.14s
   ```
   No error. Also ran the **full suite** under this same replacement: `554 passed in 11.50s`.

2. **Non-subclassing duck-typed stub class** (`socket.socket = _StubSocket`, `_StubSocket` does not
   inherit from `socket.socket` at all):
   ```
   7 tests collected in 0.14s
   ```
   No error.

3. **Bare `MagicMock()` instance** (`socket.socket = MagicMock()`):
   ```
   7 tests collected in 0.07s
   ```
   No error.

Direct check of whether these two files even reach `ssl` transitively in the current tree:
```
$ ./.venv/Scripts/python.exe -c "
import sys
import hayes_verify.evaluator_families.github_branch_policy
import hayes_verify.evaluator_families.github_security_monitoring
print('ssl' in sys.modules, 'requests' in sys.modules, 'urllib3' in sys.modules)"
False False False
```
Neither file's import chain touches `ssl`/`requests`/`urllib3` in the current tree. **This
contradicts 05-CONTEXT.md's specific claim that class replacement produces a `TypeError` collection
failure at these two files.** Two honest explanations are possible: (a) the code in those two files
or their dependency chain has changed since CONTEXT's measurement (unlikely — CONTEXT's own
provenance note says this was measured "the hard way" in the same context-gathering session that
produced the document being read here), or (b) the exact replacement technique that produced the
failure differs from all three tried here (e.g., a specific `unittest.mock.patch("socket.socket",
autospec=True)` invocation with a particular Python/mock-library version interaction not
reconstructed here). Either way: **do not cite the TypeError in a plan's threat model as a
freshly-verified fact.** The "patch methods, not the class" design should still be followed — it
costs nothing and is the locked D5-09 decision — but the specific failure mode should be described
as "documented in prior context, not independently reconfirmed this session" if it needs to be cited
at all.

### A.3 — Reason-code census (all 75 codes, 9 zero-reference)

Extraction pattern (handles both single-line and the parenthesised multi-line `Final[str]` form):
```python
pattern = re.compile(
    r'^(PREFIX[A-Z0-9_]+)\s*:\s*Final\[str\]\s*=\s*\(?\s*\n?\s*"\1"', re.MULTILINE
)
```
Result, run against all four modules this session:

| Module | Prefix | Count | Matches CONTEXT? |
|---|---|---|---|
| `aa4_github_app_launcher.py` | `LAUNCH_` | 15 | Yes |
| `aa4_live_runtime.py` | `RUNTIME_` | 15 | Yes |
| `aa4_real_evidence.py` | `EVIDENCE_` | 16 | Yes |
| `aa4_run_orchestration.py` | `ORCH_` | 29 | Yes |
| **Total** | | **75** | **Yes** |

Plain-substring reference scan across the full text of every file under `tests/` (recursive), for
each of the 75 codes:

**9 codes have zero reference, all `ORCH_`, identical set to CONTEXT's:**
```
ORCH_AUTHORIZATION_PROVIDER_UNAVAILABLE
ORCH_EVIDENCE_ENVELOPE_MALFORMED
ORCH_EVIDENCE_ENVELOPE_PROVIDER_UNAVAILABLE
ORCH_LAUNCHER_ENVELOPE_MALFORMED
ORCH_LAUNCHER_ENVELOPE_PROVIDER_UNAVAILABLE
ORCH_RUNTIME_ENVELOPE_MALFORMED
ORCH_RUNTIME_ENVELOPE_PROVIDER_UNAVAILABLE
ORCH_SINK_UNAVAILABLE
ORCH_UNDERLYING_RESULT_UNRESOLVED
```
**Matches CONTEXT's cited set exactly, including the two named examples
(`ORCH_UNDERLYING_RESULT_UNRESOLVED`, `ORCH_SINK_UNAVAILABLE`).**

Verified the two concrete D5-03 cases by direct source read:
- `tests/test_aa4_real_evidence.py:301` — `EVIDENCE_CLOCK_MALFORMED` appears inside a
  `@pytest.mark.parametrize` argument list (not an `assert`); the enclosing function
  `test_broken_clock_never_reports_unexpired` calls `_run(...)`, and `_run` (defined at line 131) is
  `return module.acquire_governed_evidence(**params)` — the module's public governed entry point.
  **Confirmed: covered under D5-03.**
- `tests/test_aa4_real_evidence.py:916-935` (tuples) / `:938` (the test function) —
  `test_reason_vocabulary_is_internally_consistent` names 16 codes via `getattr(module, code) ==
  code`, never inside a matching `assert`-on-a-named-literal or a `parametrize`, and calls no entry
  point anywhere in its body (confirmed by reading the full function body: only `module.*` attribute
  reads, no `module.acquire_governed_evidence(...)` call). **Confirmed: NOT covered under D5-03 —
  the false green.**

### A.4 — Credential sweep (958 paths this session vs 957 in CONTEXT; 19 loose vs 18; 3 tightened, matching)

```
$ git ls-files | wc -l
686
$ git ls-files --others --exclude-standard | wc -l
272
$ (git ls-files; git ls-files --others --exclude-standard) | sort -u | wc -l
958
```
**One more than CONTEXT's cited 957.** Explanation, verified: `.planning/phases/05-fixture-test-
suite-static-verification/05-CONTEXT.md` — the very document this research reads — is itself now on
disk and untracked, and it discusses the `ghp_` prefix in prose (in its D5-11 decision text). It did
not exist at the moment CONTEXT's own baseline was measured (context-gathering necessarily precedes
its own file being written to disk). This explains both the +1 path count and the +1 loose hit
below. **Not harmonized away — reported as found.**

Loose (unmodified six-pattern) sweep, all 958 paths:
```
19 hits (CONTEXT: 18)
```
The 19th, beyond CONTEXT's 18, is `.planning/phases/05-fixture-test-suite-static-verification/
05-CONTEXT.md` itself (contains `ghp_` in prose). All other 18 hits match CONTEXT's description
(13 Phase 1/4 planning docs, two Wave 2C secret-scan scripts, `scripts/preflight_hayes_verify_
repository.py`, and the two AA4 purity tests' own synthetic controls).

Shape-tightened sweep (`gh[ps]_[A-Za-z0-9]{36,}`, `github_pat_[A-Za-z0-9_]{40,}`,
`-----BEGIN ([A-Z ]+PRIVATE KEY)-----.*?-----END \1-----` with `re.S`), all 958 paths:
```
3 hits (CONTEXT: 3, exact match)
  .planning/phases/04-run-orchestration/04-08-SUMMARY.md    ['PEM-header-with-END']
  tests/test_aa4_launcher_purity.py                          ['PEM-header-with-END']
  tests/test_aa4_run_orchestration_purity.py                 ['PEM-header-with-END']
```
**Matches CONTEXT's three named exclusions exactly, independently re-derived (not copied from
CONTEXT before running the scan).** Per-file match count confirmed as exactly 1 in each of the three
(no token/fine-grained-PAT matches in any of them), and the single PEM match in each is byte-
identical to the known synthetic control:
`-----BEGIN RSA PRIVATE KEY-----\nMIIsyntheticControlOnly\n-----END RSA PRIVATE KEY-----`.

Mandatory control, verified this session: a real-shaped PEM key (3 lines of 64 `A` characters
between real `BEGIN`/`END RSA PRIVATE KEY` markers) and a real-shaped token (`ghp_` + 36
alphanumeric characters) written to a `tempfile.TemporaryDirectory()` path were both detected by the
tightened patterns (`pem detected: True`, `token detected: True`).

### D — D5-16 marker-table re-confirmation (all eleven markers, both cited line numbers)

| Phase | Gate file | Markers (re-read this session) | Set-equality assertion line | `.pytest-temp/` exclusion line |
|---|---|---|---|---|
| 2 | `tests/test_aa4_live_runtime_purity.py` | `aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result` | (Phase 2's own equivalent, not independently re-checked for exact line this session — markers confirmed at the cited `:252` region) | `:265` — `_PHASE_TWO_IGNORED_DIRS = frozenset({"__pycache__", ".pytest-temp", ".venv"})`, confirmed |
| 3 | `tests/test_aa4_real_evidence_purity.py` | `aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization` | around `:106` region, confirmed present | `.pytest-temp` present in `_PHASE_THREE_IGNORED_DIRS`, confirmed |
| 4 | `tests/test_aa4_run_orchestration_purity.py` | `aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record` | **`:182`** — `assert discovered == set(PHASE_FOUR_FILES_OWNED), (...)` — confirmed at this exact line by `grep -n` | `.pytest-temp` present in `_IGNORED_DIRS`, confirmed |

**All eleven markers confirmed identical to CONTEXT's table.** Additionally confirmed (not in
CONTEXT's table, worth carrying forward): Phase 4's gate ALSO derives membership by **fixture-
directory prefix**, independent of name markers —
`tests/fixtures/aa4_run_orchestration/` and `tests/fixtures/aa4_runs/` — so a Phase 5 fixture placed
under either of those two directories would ALSO be pulled into Phase 4's derived surface and its
set-equality assertion, even if its filename carries none of the three name markers. **Proposed
Phase 5 fixture directories must avoid these two paths as well as the eleven name markers.**

Checkpoint-record gate structure (D5-13), confirmed by direct read:
```
$ grep -n "PHASE_DIR =" tests/test_aa4_run_orchestration_checkpoint_record.py
44:PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "04-run-orchestration"
```
Hardcoded to Phase 4's own directory — confirms a Phase 5 copy needs its own `PHASE_DIR` literal
pointing at `.planning/phases/05-fixture-test-suite-static-verification`, and that copying (not
widening) is structurally required — a shared/parameterized version would not match either phase's
existing pinned identity checks. `VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"` and
`NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"` confirmed present at lines 48-49;
`PHASE_DIR.glob("*-PLAN.md")` confirmed at line 69; `PHASE_DIR.glob("*-SUMMARY.md")` confirmed at
line 330.

**Proposed collision-free Phase 5 filenames** (checked against all eleven markers plus the two
fixture-directory prefixes above):

| Proposed name | Checked against | Collision? |
|---|---|---|
| `tests/aa4_suite_netblock.py` | all 11 markers | None — `aa4_suite` is not a substring of any of them |
| `tests/test_aa4_suite_coverage.py` | all 11 markers | None |
| `tests/test_aa4_suite_offline.py` | all 11 markers | None |
| `tests/test_aa4_suite_credential_sweep.py` | all 11 markers | None |
| `tests/test_aa4_suite_structural_map.py` | all 11 markers | None |
| `tests/test_aa4_suite_checkpoint_record.py` | all 11 markers | None |
| `tests/fixtures/aa4_suite_governance_map.json` (if a fixture directory is used) | all 11 markers + the two Phase-4 fixture-dir prefixes (`tests/fixtures/aa4_run_orchestration/`, `tests/fixtures/aa4_runs/`) | None — different directory name |

Each was checked by direct substring inspection against the eleven-marker list above; none contains
`aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result`,
`aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization`,
`aa4_run_orchestration`, `aa4_run_record_sink`, or `aa4_sealed_run_record`. **Re-run this check
again at plan time** — per D5-16's own instruction, this table should be re-verified, not trusted,
before any file is created.

### D-01/D3-28 pin currently holds
```
$ git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py; echo "exit=$?"
exit=0
```
Confirms the existing pin does not cover `aa4_real_evidence.py`, so D5-05's `# noqa` edit there will
not break this command.

### D4-16 preservation currently holds
```
$ ls evidence
ls: cannot access 'evidence': No such file or directory
```
Confirms `evidence/aa4_runs/` remains absent — the real evidence root is untouched by the existing
suite, as D4-16 requires. Phase 5's whole-suite runs (offline-proof command included) must not
change this; re-check after any new plan's `verify` step.
