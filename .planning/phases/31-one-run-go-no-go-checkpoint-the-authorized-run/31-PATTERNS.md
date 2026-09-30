# Phase 31: One Run -- Go/No-Go Checkpoint & The Authorized Run - Pattern Map

**Mapped:** 2026-09-30
**Files analyzed:** 7 new files (+ up to 6 widened governance files)
**Analogs found:** 7 / 7

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo1b_run.py` (entry module, D31-03) | controller / entrypoint | request-response (wraps one composed transaction) | `src/hayes_verify/demo1a_run_entrypoint.py` (`main`, lines 919-1035) | role-match (same "compose seams, call one function, print outcome" shape; **not** the same input-sourcing shape -- see Design Question below) |
| Consumption-record writer (inside `demo1b_run.py` or a helper it calls; D31-01/03) | utility (atomic file publish) | file-I/O, exclusive-create | `src/hayes_verify/demo1a_assessment_package_writer.py::seal_package`/`_atomic_write_bytes`/`_publish` (lines 298-412) | exact (identical `mkstemp` O_CREAT\|O_EXCL + fsync + `os.link` idiom; only the payload shape and root differ) |
| `tests/test_demo1b_run.py` (unit + preflight, D31-05) | test | request-response / integration | `tests/test_demo1b_live_assessment_run.py` (`_base_kwargs`, lines 80-97) | exact (same eight-kwarg composition the preflight must mirror, keyed to `1147623580` instead of `999999999`) |
| `tests/test_demo1b_consumption_record.py` (D31-01..03) | test | file-I/O | `tests/test_demo1a_assessment_package_writer.py` (exercises `seal_package`'s own `PACKAGE_ALREADY_SEALED`/atomic-publish behavior) | role-match (same exclusive-create/refuse-on-exists assertion shape, applied to a single JSON file instead of a package tree) |
| `tests/test_demo1b_31_gate_record.py` (or similarly named; ONERUN-02 go/no-go packet) | test | request-response / governance record | `tests/test_demo1b_review_gate_record.py` (full file, 1187 lines) + `.planning/phases/29-live-contracts-schema-widening/29-04-PLAN.md` (Task 2) + `29-CHECKPOINT-CONTRACTS-GATE.md` | exact (this is the load-bearing precedent for the blocking-checkpoint shape; reuse `_item_sections`/`_option_lines`/`ruled_selection` etc. the way 29's file imports them from `test_demo1a_certification_gate_record`) |
| `tests/fixtures/demo1b/transport/recorded_responses_1147623580.json` (or conftest-derived, D31-04) | fixture / test data | batch (static corpus) | `tests/demo1b_recorded_github.py` (`load_corpus`, `deep_copy_corpus`, lines 41-44, 152-156) + `tests/fixtures/demo1b/transport/recorded_responses.json` | exact (same corpus shape; derive by `copy.deepcopy` + mutate `body["id"]`, never edit the frozen `999999999` file in place) |
| Governance widening rows (SEC-23-01 count, module-set equality, environment carve-out, netblock-flag check, test-helper-import pins) | config / governance test | transform (AST sweep) | `tests/test_demo1b_phase30_governance.py` (full file, 716 lines) + `tests/test_demo1a_profile_boundaries.py:1039-1090` | exact (these are the literal gates that must be widened, not merely analogous to them) |

## Pattern Assignments

### `src/hayes_verify/demo1b_run.py` (entry module, request-response)

**Analog:** `src/hayes_verify/demo1a_run_entrypoint.py`

**What to copy — module-execution surface shape** (`demo1a_run_entrypoint.py:919-1035`):
```python
def main(argv: list[str] | None = None) -> int:
    ...
    result = run_assessment(...)
    if result["sealed"]:
        data = contracts.canonical_json_bytes(result["package"])
        sys.stdout.flush()
        sys.stdout.buffer.write(data)
        sys.stdout.buffer.flush()
    else:
        marker = {"sealed": False, "exit_code": result["exit_code"], ...}
        print(json.dumps(marker, sort_keys=True), file=sys.stderr)
    return result["exit_code"]

if __name__ == "__main__":
    raise SystemExit(main())
```
Do **not** copy the `argparse` surface (lines 928-952) — D31-03 forbids flags. `demo1b_run.py` takes
no `argv` parsing at all; every input (target contract, profile-loading HEAD, registry, run root) is
pinned in code or derived, per D31-03's "Pinned in code: the target, SHA, repository id, profile and
run directory."

**Credential read — the one legitimate `os.environ` site** (composition per
`demo1b_github_transport.py:53,239-293`):
```python
# CREDENTIAL_ENV_VAR_NAME: Final[str] = "HAYES_DEMO1B_GITHUB_TOKEN"   (demo1b_github_transport.py:53)
# make_fetch(*, token_provider, clock, opener=None) -> Fetch            (demo1b_github_transport.py:282-293)
# github_get(url, *, token_provider, clock, opener=None, method="GET")  (demo1b_github_transport.py:239-279)
token_provider = lambda: os.environ[transport.CREDENTIAL_ENV_VAR_NAME]
fetch = transport.make_fetch(token_provider=token_provider, clock=default_clock)
```
This read must live inside `demo1b_run.py`'s own top level/`main()` only — no helper module may read
`os.environ` (P30-H13; see Governance widening #3 below, which has **no existing carve-out
mechanism** and must be added by this phase's own plan).

**Registry entry — the real repository id (D31-04)** (`demo1b_live_target_resolution.py:75-82`):
```python
class LiveTargetRegistration(NamedTuple):
    repository_host: str
    repository_owner: str
    repository_name: str
    repository_id: int

registry = {
    ("github.com", "oscarmackjr-twg", "RiskMVP"): LiveTargetRegistration(
        "github.com", "oscarmackjr-twg", "RiskMVP", 1147623580
    )
}
```
`REPOSITORY_HOST`/`REPOSITORY_OWNER`/`REPOSITORY_NAME` are already transport constants
(`demo1b_github_transport.py:40-44`) — reuse them, do not re-type the literals.

**Core call — the eight-kwarg composition** (verbatim signature,
`demo1b_evidence_acquisition.py:898-908`):
```python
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
) -> dict: ...
```
No token/credential/environment parameter exists on this signature by design — the entry module
supplies only these eight, never re-implements any of the chain inside them.

**Error/exit-code handling:** `run_live_assessment` never raises for a governed refusal — it returns
a result dict whose `exit_code`/`sealed`/refusal fields the entry module reports, exactly as
`demo1a_run_entrypoint.main()` does at lines 1014-1035. Do not wrap the call in a bare `try/except`
that could swallow an unclassified exception silently.

---

### Consumption-record writer (utility, file-I/O / exclusive-create)

**Analog:** `src/hayes_verify/demo1a_assessment_package_writer.py::_atomic_write_bytes`/`_publish`
(lines 298-374) and `seal_package` (lines 377-412)

**Exclusive-publish idiom to reuse verbatim in shape** (`demo1a_assessment_package_writer.py:298-374`):
```python
fd, tmp_name = tempfile.mkstemp(prefix=".package-", suffix=".tmp", dir=parent)
...
handle.write(data)
handle.flush()
os.fsync(handle.fileno())
...
try:
    os.link(tmp_name, output_path)
except FileExistsError as exc:
    raise PackageSealRefusedError(
        PACKAGE_ALREADY_SEALED, f"{output_path} appeared before publish: {exc!r}"
    ) from exc
except OSError as exc:
    raise _write_failed("publish", output_path, exc) from exc
```
Adapt this to a single `.planning` JSON file (not a package tree under a confined root): the
consumption-record writer needs its own refusal code (e.g. `CONSUMPTION_RECORD_ALREADY_EXISTS`) on
the same `FileExistsError` branch, and — per Pitfall 4 in RESEARCH.md — the record path must be an
injectable parameter, not a bare module constant a test could write through to the real
`.planning/v4.1-DEMO1B-CONSUMPTION.json`. `demo1a_assessment_package_writer.py`'s own existence
pre-check (`seal_package` lines 391-399: fast-path check, then atomic enforcement at publish) is the
two-layer pattern to reuse: existence check up front for a clear error message, `os.link`'s own
atomicity as the actual enforcement.

**What NOT to copy:** the confinement/junction-walk machinery (`_confined_target`, `_require_confined`,
the link-cycle walk documented at lines 19-45) — that defends a *directory tree under a governed
root* against a planted junction mid-path. A single `.planning/*.json` file at a fixed, repo-relative
path has a much smaller attack surface; copying the full walk would be over-engineering unless the
plan's own threat model calls for it explicitly.

---

### `tests/test_demo1b_run.py` (test, request-response / integration — preflight, D31-05)

**Analog:** `tests/test_demo1b_live_assessment_run.py:80-97`

```python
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
The preflight test mirrors this exactly, with `registry`/`target_contract` re-keyed to
`repository_id=1147623580` (a new corpus, not the existing `999999999` one) and driving the real
`demo1b_run` entry path (not just `run_live_assessment` directly) so it proves the actual production
composition, per D31-05: "asserts that no consumption record is written, and that the result is exit
0 with 21 UNSUPPORTED."

**Docstring requirement (Governance widening #5):** the file's own module docstring must start with
the netblock reproduction line, matching every existing `tests/test_demo1b_*.py` file
(`test_demo1b_phase30_governance.py:14-16`, `demo1b_recorded_github.py:10-12`):
```
Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \
        tests/test_demo1b_run.py
```

---

### `tests/test_demo1b_consumption_record.py` (test, file-I/O — D31-01/02/03)

**Analog:** `tests/test_demo1a_assessment_package_writer.py` (exercises the same
`mkstemp`+`os.link` exclusive-publish/`PACKAGE_ALREADY_SEALED` behavior `seal_package` implements)

Reuse its structure: a fixture that redirects the write target under `tmp_path`, a positive case
(record written once, file exists, fields present), a refusal case (write attempted a second time
over an already-existing record → the named refusal code, never a silent overwrite), and — new to
this file, per D31-02 — a v4.1-close-marker case (plant the marker file, assert refusal; assert
absence of refusal when the marker is absent). Per RESEARCH.md Pitfall 4: every test must redirect
the record path via an injectable parameter, never call the writer against the real
`.planning/v4.1-DEMO1B-CONSUMPTION.json` path.

---

### Go/no-go packet + blocking checkpoint record (ONERUN-02)

**Analog:** `tests/test_demo1b_review_gate_record.py` (full mechanics) +
`.planning/phases/29-live-contracts-schema-widening/29-04-PLAN.md` (Task 1/Task 2 shape) +
`.planning/phases/29-live-contracts-schema-widening/29-CHECKPOINT-CONTRACTS-GATE.md` (record shape)

**Pinned gate-constants pattern to copy** (`tests/test_demo1b_review_gate_record.py:76-90`):
```python
ITEM_IDS: Final[tuple[str, ...]] = ("LIVE_TARGET", "LIVE_PACKAGE")
ITEM_HEADERS: Final[dict[str, str]] = {"LIVE_TARGET": "Live target", ...}
ITEM_TITLES: Final[dict[str, str]] = {...}
QUESTIONS: Final[dict[str, str]] = {...}
```
For Phase 31 this becomes a single item (or however many the packet's own design needs — CONTEXT.md
frames ONERUN-02 as one packet, not necessarily multiple independent items like Phase 29's two
contracts) presenting: the pre-registered prediction, the preflight result, the exact `!` command,
every token permission, and what the run can/cannot conclude (verbatim CONTEXT.md D31-… "The go/no-go
packet" section).

**Blocking-task shape to copy exactly** (`29-04-PLAN.md` Task 2, lines 120-215):
- `<task type="checkpoint:human-verify" gate="blocking">`
- An executor reaching it does nothing but confirm Task 1's ledger commit and return
  `## CHECKPOINT REACHED` — it never calls `AskUserQuestion`, never edits the record.
- The orchestrator alone asks through its own `AskUserQuestion`, writes `**Question as asked:**`,
  `**Options offered, in order:**`, `**Option selected (verbatim):**`,
  `**Free-text notes (verbatim):**`, `**Provenance:** Asked by the orchestrator's own
  AskUserQuestion in the main session on <date>; not relayed through any subagent.`
- The ruling record is committed **alone**, before any tracking write (`git rev-list --count
  "$K..$T"` must print `0` immediately before the commit).
- Additionally for Phase 31, per D31-06/CONTEXT.md: the record must capture **what counts as
  "started"** verbatim as part of the ruling — this is new relative to Phase 29's shape (which had
  no comparable open fork) and needs its own explicit question/answer slot in the packet.

**Committed-record skeleton to copy** (`29-CHECKPOINT-CONTRACTS-GATE.md:1-75` in full): the
"written by an agent; every unasked/unruled field is unruled on purpose" framing, the "only the
orchestrator writes a ruling field" framing, and the per-item `## <ID> — <title>` / `**Presented
in:**` / `**Question as asked:**` / `**Options offered, in order:**` / `### Developer Ruling` grammar
are all directly reusable verbatim structure.

---

### `tests/fixtures/demo1b/transport/recorded_responses_1147623580.json` (fixture / test data)

**Analog:** `tests/demo1b_recorded_github.py` (lines 1-44, 152-156) +
`tests/fixtures/demo1b/transport/recorded_responses.json`

```python
_FIXTURE_DIR: Final[Path] = Path(__file__).resolve().parent / "fixtures" / "demo1b" / "transport"
CORPUS_PATH: Final[Path] = _FIXTURE_DIR / "recorded_responses.json"
REPOSITORY_ID: Final[int] = 999999999

def load_corpus() -> dict:
    return json.loads(CORPUS_PATH.read_bytes().decode("utf-8"))

def deep_copy_corpus() -> dict:
    return copy.deepcopy(load_corpus())
```
Per RESEARCH.md Pitfall 3 and D31-04: never edit `recorded_responses.json` in place. Either derive
the `1147623580` corpus at test-collection time via `copy.deepcopy(load_corpus())` + mutate only the
`repos/.../RiskMVP` entry's `body["id"]`, or write a second static file the same way; give the
preflight its **own** `REPOSITORY_ID = 1147623580` constant, never touching
`demo1b_recorded_github.REPOSITORY_ID`.

---

## Shared Patterns

### Interpreter and process discipline
**Source:** CLAUDE.md § Environment invariants; every `src/hayes_verify/demo1b_*.py` docstring's
reproduction line (e.g. `demo1b_github_transport.py:22`, `demo1a_run_entrypoint.py:104`)
**Apply to:** every new/modified file in this phase
```
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <path>
```
Never bare `python`; never a second concurrent pytest process; background any run that may exceed
~1 minute.

### Atomic exclusive-publish (write-then-link)
**Source:** `src/hayes_verify/demo1a_assessment_package_writer.py:298-412`
**Apply to:** the consumption-record writer, and any other new file this phase adds that must refuse
a second write rather than silently overwrite.

### Governance-gate widening, landed in the same commit as the module that trips it
**Source:** `tests/test_demo1b_phase30_governance.py` (full file) +
`tests/test_demo1a_profile_boundaries.py:1039-1090`
**Apply to:** `src/hayes_verify/demo1b_run.py` and any new `tests/test_demo1b_*.py` file. Every row
below is a named, currently-passing test this phase's plan **must** widen in the same commit that
adds the new module (D30-06 pattern; CLAUDE.md "a mitigation must name what enforces it"):

| Test | File:line | Current figure | Widening needed |
|---|---|---|---|
| `test_the_module_scope_figures_are_the_measured_set` | `tests/test_demo1a_profile_boundaries.py:1048` | outside-glob count **43** | bump to 44; add `demo1b_run.py` to the pinned `new_since_phase_23`-shaped frozenset |
| `test_every_phase_30_module_imports_only_its_pinned_allowlist` | `tests/test_demo1b_phase30_governance.py:617` | exact-equality over 7 modules | add a pinned import-allowlist row for `demo1b_run.py`, or exclude it from the glob the way `demo1b_contracts.py` already is (`test_every_phase_30_module_imports_only_its_pinned_allowlist`, line 621) and cover it in a new governance test instead |
| `test_no_demo1b_module_reads_the_environment_logs_or_prints` | `tests/test_demo1b_phase30_governance.py:668-682` | **no carve-out mechanism exists** (`assert offenders == {}` with nothing to except) | add `_SANCTIONED_DEMO1B_ENVIRONMENT_READERS`, mirroring the shape of `_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS` (line 52-54) exactly, naming only `src/hayes_verify/demo1b_run.py` |
| `test_demo1b_network_capable_imports_are_confined` | `tests/test_demo1b_phase30_governance.py:538-562` | `_SANCTIONED_DEMO1B_NETWORK_CAPABLE_IMPORTS` has exactly 1 entry | no widening expected if the new module imports network access only through `demo1b_github_transport.make_fetch` — verify at write time |
| `test_every_demo1b_test_file_names_the_netblock_flag` | `tests/test_demo1b_phase30_governance.py:690-700` | sweeps every `test_demo1b_*.py` | new test files need the pinned docstring line (see per-file sections above) |
| `test_the_test_helper_imports_are_pinned` | `tests/test_demo1b_phase30_governance.py:711` | `_SANCTIONED_TEST_HELPER_IMPORTS` exact dict (lines 200-228) | add one row per new test file naming exactly the sibling `tests/<name>.py` helpers it imports |
| `test_the_outside_glob_routing_exemptions_are_the_measured_set` | `tests/test_demo1a_profile_boundaries.py:1039-1045` | `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` count **9** (listed at lines 540-552) | only if `demo1b_run.py` is found to assign a control outcome of its own — verify against the real module body before assuming no widening is needed (RESEARCH.md Open Question 2 / Assumption A2) |

---

## Design Question for the Planner: does the entry module read a file under `tests/`?

**RESEARCH.md's proposal:** the production entry module (`demo1b_run.py`) should load the approved
live target contract from `tests/fixtures/demo1b/contracts/live_target_contract.valid.json`, hardcoded
in code (no `--target-contract` flag, per D31-03's no-flags rule).

**What the codebase actually does, checked directly:**

1. **No `src/hayes_verify/*.py` module imports the `tests` Python package.** `grep -rn "^import
   tests\|^from tests\|import tests\." src/hayes_verify/*.py` returns nothing. There is no precedent
   for `src/` importing `tests/`-namespaced code.

2. **There IS precedent for `src/` modules reading a *file path* under `tests/fixtures/` at
   runtime** — but only inside modules whose entire declared purpose is to be a "deliberately impure
   fixture provider," never a module that also does anything else:
   - `src/hayes_verify/aa4_fixture_evidence_provider.py:53`:
     `EVIDENCE_FIXTURE_DIR: Final[Path] = REPOSITORY_ROOT / "tests" / "fixtures" / "aa4_evidence"`
   - `src/hayes_verify/aa4_run_record_sink.py:57`:
     `RUN_FIXTURE_DIR: Final[Path] = REPOSITORY_ROOT / "tests" / "fixtures" / "aa4_run_orchestration"`
   - `src/hayes_verify/demo1a_platform_evidence_provider.py:64-66`:
     `PLATFORM_FIXTURE_DIR: Final[Path] = REPOSITORY_ROOT / "tests" / "fixtures" / "demo1a" / "platform"`
   Each of these modules' own docstring frames itself explicitly as "the single deliberately-impure
   module" for its phase (`aa4_fixture_evidence_provider.py:1-2`) or the phase's dedicated,
   `demo1a_`-namespace fixture seam (`demo1a_platform_evidence_provider.py:1-4`), confined by a
   resolve-and-contain check (`_require_in_fixture_dir` / the module's own containment walk), and its
   every output is explicitly tagged fixture-sourced (`FIXTURE_SOURCE_PREFIX: Final[str] =
   "fixture:"` in both `aa4_fixture_evidence_provider.py:57` and
   `demo1a_platform_evidence_provider.py:68`). These modules exist so that *other* code can treat
   "real" and "fixture" evidence uniformly while being honest, in the data itself, about which is
   which.

3. **`demo1a_run_entrypoint.py` — the closest role-analog to `demo1b_run.py` — does *not* hardcode a
   `tests/fixtures/` path for its target contract at all.** It takes `--target-contract` as a
   required CLI argument (`demo1a_run_entrypoint.py:931-933`) and loads whatever path is given
   (`target_contract = json.loads(Path(args.target_contract).read_bytes().decode("utf-8"))`, line
   959). The entry module itself is fixture-agnostic; it is the **caller** (a test, a script, a
   human) that happens to point it at a `tests/fixtures/demo1a/contracts/target_contract.valid.json`
   path when that's what's being run. Nothing in `demo1a_run_entrypoint.py` itself knows about
   `tests/`.

**The tension this creates for `demo1b_run.py`:** D31-03 forbids a `--target-contract` flag (no
flags at all — everything pinned in code), so `demo1b_run.py` cannot follow `demo1a_run_entrypoint`'s
literal shape of "the caller supplies the path." But if the *pinned* path is
`tests/fixtures/demo1b/contracts/live_target_contract.valid.json`, `demo1b_run.py` would be the
**first** module in this codebase where a `src/` file both (a) reads a file under `tests/` at
runtime, in a **production, live-network-consuming code path**, not a fixture-provider role, and (b)
is not itself named/framed as a fixture provider — it is the one module in the whole demo1b surface
that makes real GitHub API calls.

**Recommendation for the planner, not a ruling:**
- The structural mechanism (a `REPOSITORY_ROOT / "tests" / "fixtures" / ... ` constant behind a
  resolve-and-contain guard) is an established, codebase-native pattern and is safe to reuse
  mechanically — reusing `_require_in_fixture_dir`-shaped confinement is *more* rigorous than
  inventing a new path-reading idiom.
- However, the **semantic labeling** matters: every existing instance of this pattern is inside a
  module whose whole job is "serve fixture data, tagged as fixture data." `demo1b_run.py` is not
  that — it is the live entry point. If the plan keeps the frozen contract at
  `tests/fixtures/demo1b/contracts/live_target_contract.valid.json` (which WR-01 already freezes at
  `9674daa5e1`, so moving it is out of scope), the plan should make explicit, in the module's own
  docstring, why a live production entry point reads from a path visually under `tests/` — namely
  that "frozen, approved, byte-pinned contract fixture" and "test fixture" are the same document by
  design (WR-01), not a fixture standing in for one. A one-line docstring note citing WR-01 and this
  precedent table closes the gap a reviewer would otherwise flag.
- Do not copy `aa4_fixture_evidence_provider.py`'s `FIXTURE_SOURCE_PREFIX` tagging idiom into
  `demo1b_run.py` — that idiom exists to distinguish fixture evidence from live evidence inside a
  package that might carry either; `demo1b_run.py`'s package is always live (D30-…, this phase), so
  tagging the *contract read* as `"fixture:"` would be actively misleading.

## No Analog Found

None outright — every file this phase adds has at least a role-match or exact analog in the table
above. The one open item is not a missing analog but the semantic tension documented above.

## Metadata

**Analog search scope:** `src/hayes_verify/`, `tests/` (root-level test modules and
`tests/fixtures/demo1b/`, `tests/fixtures/demo1a/`), `.planning/phases/29-live-contracts-schema-widening/`,
`.planning/phases/30-live-transport-proven-offline/`
**Files scanned directly (read or targeted-grepped):** `demo1a_run_entrypoint.py` (full),
`demo1a_assessment_package_writer.py` (docstring + lines 280-412), `demo1b_evidence_acquisition.py`
(signature only, per RESEARCH citation), `demo1b_github_transport.py` (constants + lines 239-293),
`demo1b_live_target_resolution.py` (lines 75-84), `tests/demo1b_recorded_github.py` (full, 156
lines), `tests/test_demo1b_phase30_governance.py` (lines 1-250, 500-716), `tests/test_demo1a_profile_boundaries.py`
(lines 520-560, 1000-1090), `tests/test_demo1b_review_gate_record.py` (lines 1-90),
`.planning/phases/29-live-contracts-schema-widening/29-04-PLAN.md` (full),
`29-CHECKPOINT-CONTRACTS-GATE.md` (full), `aa4_fixture_evidence_provider.py` (lines 1-65),
`demo1a_platform_evidence_provider.py` (lines 1-75)
**Pattern extraction date:** 2026-09-30
