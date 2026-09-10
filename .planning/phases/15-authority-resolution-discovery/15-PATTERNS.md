# Phase 15: Authority Resolution & Discovery - Pattern Map

**Mapped:** 2026-09-09
**Files analyzed:** 11 (5 new `src/` modules... actually 4 new `src/` modules + 1 optional schema +
1 generated artifact + 5 new test files + 1 modified test file = 11)
**Analogs found:** 11 / 11

**Scope note:** RESEARCH.md § "Architecture Patterns" already names and excerpts this phase's three
governing patterns (copy-and-scope hardened git reader; declare/discover/pin `==`; mutation-kill
harness over a real artifact) in full, with line numbers. This document does not re-derive those —
it maps each concrete new/modified file to its single closest analog and names the specific
structural elements (imports, docstring shape, constant naming, function shape, test-naming
convention) to replicate, so the planner can write file-scoped action sections without re-reading
the analogs itself.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo0_git_reader.py` | utility (I/O, subprocess allowlist) | request-response (subprocess call/return) | `src/hayes_verify/stream_git_object_provider.py` | exact (copy-and-scope, explicitly named by D15-03) |
| `src/hayes_verify/demo0_source_classifier.py` | service (pure function) | transform (facts in, enum out) | `tests/test_governance_coverage_phase_seven_security.py::_block_enforcement_kind`/`_row_enforcement_kind` | role-match (fail-closed multi-state classifier, precedent named by D15-11) |
| `src/hayes_verify/demo0_population_gate.py` | service (pure function, fail-closed gate) | transform (parsed dict in, status+reason out) | `tests/test_governance_gate_mutation_kills.py` gate modules it drives (`test_governance_coverage_phase_fourteen_checkpoint.py` shape) + `demo0_source_classifier.py` (sibling, same phase) | role-match |
| `src/hayes_verify/demo0_component_discovery.py` | service (pure function + filesystem walk) | batch (declare, walk tree, compare) | `tests/test_portfolio_enforced_claim_gate.py::_discovery_drift`/`_swept_module_files` | exact (declare/discover/pin `==`, explicitly named by D15-15) |
| `schemas/demo0_authority_record.schema.json` | config (schema) | — | `schemas/aa4_one_run_authorization.schema.json` | exact (house schema shape) |
| `generated/demo/demo_0_authority_record.json` | config (generated artifact) | batch (assembled once, not incremental) | `generated/aa4/d2-reviewer-authority-preparation/aa4_d1_reviewer_identity_and_access_verification.json` | role-match (`generated/<workstream>/` convention) |
| `tests/test_demo0_git_reader.py` | test | request-response | `tests/test_stream_git_object_provider.py` (cited by name in `stream_git_object_provider.py`'s own docstring, not re-read here — RESEARCH.md's Sources list confirms a full prior read) | exact |
| `tests/test_demo0_source_classifier.py` | test | transform | `tests/test_governance_coverage_phase_seven_security.py` (`test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds`, `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them`) | exact (fail-closed classifier + non-vacuity leg) |
| `tests/test_demo0_population_gate.py` | test | transform | `tests/test_governance_coverage_phase_fourteen_debt_closure.py` (positive-path leg of a gate module — not opened this pass; shape inferred from its sibling `checkpoint_gate` pattern already read via the mutation-kill harness) | role-match |
| `tests/test_demo0_population_gate_mutation_kills.py` | test | batch (mutation sweep) | `tests/test_governance_gate_mutation_kills.py` | exact (explicitly named by D15-08 and RESEARCH.md § Decision-by-Decision Guidance #1) |
| `tests/test_demo0_component_discovery.py` | test | batch | `tests/test_portfolio_enforced_claim_gate.py` | exact |
| `tests/test_portfolio_enforced_claim_gate.py` (MODIFIED) | test (gate widening) | batch | itself — this is an in-place edit, not a new-file analog | exact (self) |

## Pattern Assignments

### `src/hayes_verify/demo0_git_reader.py` (utility, request-response)

**Analog:** `src/hayes_verify/stream_git_object_provider.py` (primary copy source, per D15-03),
with two supplementary reads from `src/hayes_verify/aa4_git_object_provider.py` and
`src/hayes_verify/provenance.py`.

**Module docstring shape to replicate** (source: `stream_git_object_provider.py:1-80`): open by
naming which prior module this one is a scoped copy of and why it is a *new sibling*, not an edit
— state the allowlist as a table of ADDED/DROPPED verbs with one paragraph of justification each,
name the capability controls it carries forward verbatim, and close with a
"`tests/test_<name>.py` names the gate for each control: `::test_x`, `::test_y`, ..." index
sentence. `demo0_git_reader.py`'s docstring should state explicitly that it is scoped to D15-03's
six verbs and does not widen `stream_git_object_provider.py`'s own four-verb allowlist.

**Imports pattern** (source: `stream_git_object_provider.py:82-90`):
```python
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Final
```

**The three capability controls to copy verbatim, adapted only in `ALLOWED_GIT_VERBS`'s contents**
(source: `stream_git_object_provider.py:92-212`):
```python
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)

ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset({...})  # 18-name Windows-aware allowlist

GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)

def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(...)
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        ["git", "-C", str(repository_root), *config_args, verb, *args],
        capture_output=True, check=False, env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")

def repository_root_confirmed(repository_root: Path) -> bool:
    rc, out, _err = _run_git("rev-parse", "--show-toplevel", repository_root=repository_root)
    if rc != 0:
        return False
    reported = out.decode("utf-8", errors="replace").strip()
    if not reported:
        return False
    try:
        return Path(reported).resolve() == Path(repository_root).resolve()
    except OSError:
        return False
```
**Critical difference from the copy source:** `stream_git_object_provider.py`'s `REPOSITORY_ROOT`
constant is hardcoded to this repo's own root (`Path(__file__).resolve().parents[2]`).
`demo0_git_reader.py` must NOT hardcode a root the same way — every function needs a
caller-supplied `repository_root: Path` (already the pattern above), since D15-01/AUTH-01 call this
same module against *two* repository roots (Hayes and `../ems`). Do not add a module-level default
matching this repo's own path.

**The `status` verb's dirty-check shape to copy** (source: `aa4_git_object_provider.py:202-211`,
the `status` verb this reader restores that `stream_git_object_provider.py` deliberately dropped):
```python
def worktree_matches_head(path: str, repository_root: Path) -> bool:
    # Dirty-check only: `git status --porcelain` returns empty output at exit 0 for a
    # nonexistent or gitignored path exactly as it does for a clean tracked one.
    rc, out, _err = _run_git(
        "status", "--porcelain", "--", path, repository_root=repository_root
    )
    if rc != 0:
        return False
    return not out.decode("utf-8", errors="replace").strip()
```
Note the trailing comment's own warning — `git status --porcelain` cannot by itself distinguish
"clean and tracked" from "gitignored" from "does not exist." D15's `demo0_git_reader.py` needs a
richer classification than this boolean (feeding `demo0_source_classifier.py`'s four-state table),
so this shape should be adapted to return a raw porcelain-status string or exit code that the
classifier interprets, not collapsed to a bool the way this analog does — see RESEARCH.md
§ Decision-by-Decision Guidance #5's `check-ignore`/`ls-files` exit-code notes (0/1/128 for
`check-ignore`) before writing the wrapper.

**Minimal cross-repository precedent** (source: `src/hayes_verify/provenance.py:1-16`, full file —
the smallest existing example of a `repository: Path` parameter driving a subprocess call against
an arbitrary caller-supplied repository root, useful as the "this is normal in this codebase"
anchor when documenting why `demo0_git_reader.py` takes `repository_root` rather than hardcoding
one):
```python
def git_commit_sha(repository: Path) -> str:
    cp = subprocess.run(
        ["git", "-C", str(repository), "rev-parse", "HEAD"],
        capture_output=True, text=True, check=True,
    )
    return cp.stdout.strip()
```

**Error handling / classify-never-raise pattern** (source: `stream_git_object_provider.py:236-305`,
`resolve_object`): every public function returns a `dict` with a `provider_error` field defaulting
to `None`; a raised `MalformedObjectNameError`/`UnsupportedGitVerbError` is caught at the function
boundary and converted into a named string in `provider_error`, never propagated to the caller. Any
new object-name-shaped input `demo0_git_reader.py` accepts (the resolved EMS commit) should reuse
`_require_object_name`'s `OBJECT_NAME_PATTERN` regex (`^[0-9a-f]{4,40}$`) unchanged.

**Blob-read shape to reuse without adding a new verb** (source:
`stream_git_object_provider.py:307-341`, `read_blob_bytes_at`): `cat-file blob --` with the whole
`<commit>:<path>` spec after the `--` separator is already allowlisted and already solves D15-01's
dual-read blob-authority need — RESEARCH.md's own recommendation is to reuse this exact call shape
rather than adding a `show` verb.

---

### `src/hayes_verify/demo0_source_classifier.py` (service, transform — pure function)

**Analog:** `tests/test_governance_coverage_phase_seven_security.py::_block_enforcement_kind` /
`_row_enforcement_kind` (lines 723-822) — the closest existing precedent for a fail-closed,
multi-state classifier with a strict precedence order, cited by name in D15-11 ("plan `13-02`'s
enforcement-kind classifier"). This function lives in a test file, not `src/`, so
`demo0_source_classifier.py` is a fresh `src/`-tier module following its *shape*, not an import.

**Function signature and precedence-order pattern to copy** (source:
`test_governance_coverage_phase_seven_security.py:723-785`):
```python
def _block_enforcement_kind(
    block_text: str,
    disposition_cell: str,
    module_stems: frozenset[str],
    collected: frozenset[str],
    declared: frozenset[str],
) -> str:
    """Classifies ... into exactly one of `"test"`, `"command"`, `"accept"`, `"unclassified"`,
    in that precedence order ... This is D13-04's fail-closed rule made executable ..."""
    ...
    if dispositions == {"accept"}:
        return "accept"
    if "accept" in dispositions:
        return "unclassified"          # a compound/ambiguous input fails closed, not a guess
    ...
    if any(name in collected for _, name in citations):
        return "test"
    if any(name in declared for _, name in citations):
        return "unclassified"          # known-but-unresolvable is NOT credited as resolved
    if _cell_has_command_citation(block_text):
        return "command"
    return "unclassified"              # the default arm is always the fail-closed state
```
**Adapt for `demo0_source_classifier.py`:** the four states are `PUBLISHED`/`CANDIDATE`/
`ACTIVATED`/`UNRESOLVED` (D15-06/07/09/11) rather than `test`/`command`/`accept`/`unclassified`,
and the decision table is the one RESEARCH.md § Decision-by-Decision Guidance #6 already derives
in full (read-failure and gitignored checked first, draft-naming overriding the git-clean rule,
`ACTIVATED` reachable by no real-ledger predicate today). Take **inputs as already-resolved facts**
(tracked?, modified?, ignored?, exists?, draft-named?, read-failed?) — a pure function, no
subprocess call inside it — exactly as `_block_enforcement_kind` takes `collected`/`declared` as
parameters rather than re-deriving them, per its own WR-08 docstring note ("No module-level read of
the real document occurs inside this function, so a synthetic caller controls its own ... set").

**Docstring pattern for the "why fail-closed, not a best guess" rationale** (source: same file,
lines 753-758, the WR-03 compound-cell note): every classifier branch that could plausibly guess
instead of refusing should carry its own one-paragraph "why this returns the fail-closed state
rather than falling through" note, matching this file's own convention of naming the specific
input shape (`T-7-21`'s `accept / mitigate` compound cell) that forced the decision.

**Non-vacuity test pattern to copy for the test file** (source: same file, `test_the_enforcement_
kind_classifier_fires_on_each_kind_and_on_none_of_them`, lines 977-1120): drive the classifier over
a battery of hand-built synthetic inputs, one per state, asserting each lands in its own bucket —
this is the direct precedent for `test_demo0_source_classifier.py`'s requirement (RESEARCH.md
Pitfall 3) that the `ACTIVATED` partition-emptiness test be paired with a synthetic input proving
the classifier *can* reach `ACTIVATED` in principle, not merely that it never does on the real
ledger.

---

### `src/hayes_verify/demo0_population_gate.py` (service, transform — pure function, fail-closed
gate)

**Analog:** No single existing `src/` gate module matches this exactly (this repo's fail-closed
gates all live in `tests/`, e.g. `test_governance_coverage_phase_fourteen_checkpoint.py`). Closest
available shape: the same `demo0_source_classifier.py` sibling built in this phase (a pure function
taking a parsed dict, returning a result dict with named fields), plus the *mutant target* shape
`tests/test_governance_gate_mutation_kills.py` expects of the modules it drives (see next entry) —
**this module must expose its checked fields as swappable module attributes**, matching how
`checkpoint_gate`/`debt_closure_gate` expose `_fenced_line_mask` as a plain module-level function
the harness's `apply_mutant` can `setattr` over.

**Function shape to write** (per RESEARCH.md § Decision-by-Decision Guidance #1, D15-05/D15-08):
takes a parsed `control_catalog.yaml` dict and a parsed `wave2d/scope.json` dict — never a file
path, never a live git call inside the function (RESEARCH.md Pitfall 4) — and returns a dict with
`DEMO_0_STATUS`, `BLOCKING_REASON`, `EXPECTED_CONTROL_COUNT`, `DISCOVERED_CONTROL_COUNT`,
`UNIQUE_CONTROL_IDS`, `EMS_CTRL_001_PRESENT`, `EMS_CTRL_080_PRESENT`, `MISSING_CONTROL_IDS`,
`DUPLICATE_CONTROL_IDS` (the exact field set the proposed schema at RESEARCH.md line ~736-751
declares). Field-absence and field-emptiness must be handled as **distinct** branches (D15-08), not
collapsed into one "malformed" catch-all — this is the structural requirement PM-05/PM-06 test for.

**Error/result shape convention to reuse:** the same dict-with-a-named-error-field-defaulting-to-
None convention `demo0_git_reader.py` and `demo0_source_classifier.py` already use (see
`stream_git_object_provider.py`'s `provider_error` field) — apply it here as `BLOCKING_REASON`
defaulting to `None` on the positive path.

---

### `src/hayes_verify/demo0_component_discovery.py` (service, batch — declare/discover/pin)

**Analog:** `tests/test_portfolio_enforced_claim_gate.py::_discovery_drift` / `_swept_module_files`
(lines 89-160) — explicitly named by D15-15 as the pattern to follow, generalized from a two-way
comparison to the three-way (`found`/`moved`/`absent`) comparison D15-15 and SC4 require.

**Declared-constant pattern to copy** (source: `test_portfolio_enforced_claim_gate.py:99-115`):
```python
_SWEPT_MODULE_STEM_GLOBS: Final[tuple[str, str]] = ("portfolio_*.py", "stream_*.py")

_SWEPT_MODULE_STEMS: Final[frozenset[str]] = frozenset(
    {
        "portfolio_certification_gate",
        "portfolio_coverage_matrix",
        ...  # typed out by hand, never derived from a first discovery pass
    }
)
```
**Adapt:** `demo0_component_discovery.py` declares the 17-component table (RESEARCH.md § Decision-
by-Decision Guidance #2/#3) by hand as a `Final` structure mapping component name to its declared
signature (module symbol / schema `$id` / registry key / directory shape) and expected path — typed
independently, per the Anti-Pattern this file's own analog names explicitly ("a derivation that
compared a derivation to itself would prove nothing").

**Discovery-and-vacuity-guard pattern to copy** (source: `test_portfolio_enforced_claim_gate.py:
118-131`):
```python
def _swept_module_files() -> tuple[Path, ...]:
    src_dir = _ENFORCED_CLAIM_REPO_ROOT / "src" / "hayes_verify"
    discovered = set(src_dir.glob("portfolio_*.py")) | set(src_dir.glob("stream_*.py"))
    assert _SWEPT_MODULE_STEM_GLOBS == ("portfolio_*.py", "stream_*.py"), (
        "the two literal glob calls above drifted from the declared _SWEPT_MODULE_STEM_GLOBS tuple"
    )
    files = tuple(sorted(discovered))
    assert files, "swept module surface derivation found nothing -- vacuous derivation"
    return files
```
The "assert the derivation itself matches its own declared glob tuple" line and the "assert
non-empty, vacuous derivation" line are both worth reproducing verbatim in
`demo0_component_discovery.py`'s own discovery function, scoped to whatever glob/search shape each
component's declared signature kind needs.

**Three-way comparison shape (extends the two-way `_discovery_drift`)** — RESEARCH.md already
supplies the exact function to write (§ Decision-by-Decision Guidance #2, `component_discovery_
drift`):
```python
def component_discovery_drift(
    discovered: dict[str, str], expected: dict[str, str]
) -> tuple[frozenset[str], frozenset[str], dict[str, tuple[str, str]]]:
    """(missing_components, unexpected_components, moved)"""
    declared_names = frozenset(expected)
    discovered_names = frozenset(discovered)
    missing = declared_names - discovered_names
    unexpected = discovered_names - declared_names
    moved = {
        name: (expected[name], discovered[name])
        for name in declared_names & discovered_names
        if expected[name] != discovered[name]
    }
    return missing, unexpected, moved
```

---

### `tests/test_demo0_population_gate_mutation_kills.py` (test, batch — mutation sweep)

**Analog:** `tests/test_governance_gate_mutation_kills.py` (full file, 1000+ lines) — explicitly
named by D15-08 and RESEARCH.md § Decision-by-Decision Guidance #1 as the shape to reproduce fresh,
never import.

**`apply_mutant` context manager to copy verbatim** (source: lines 63-77):
```python
@contextlib.contextmanager
def apply_mutant(module: ModuleType, attribute: str, replacement: Callable):
    original = getattr(module, attribute)
    setattr(module, attribute, replacement)
    try:
        yield
    finally:
        setattr(module, attribute, original)
```

**`run_module_tests` to copy verbatim, including the `BaseException` catch** (source: lines
124-161) — the comment block explaining *why* `except BaseException` is required (pytest's own
outcome exceptions, e.g. `pytest.fail.Exception`, derive from `BaseException` not `Exception`) must
be reproduced, not summarized, since it is the exact defect (GE-04) this shape was hardened against:
```python
def run_module_tests(module: ModuleType) -> dict[str, str]:
    fails: dict[str, str] = {}
    for name, candidate in _module_level_zero_arg_tests(module):
        try:
            candidate()
        except pytest.skip.Exception:
            continue
        except AssertionError as exc:
            fails[name] = str(exc)
        except BaseException as exc:  # noqa: BLE001
            fails[name] = f"{type(exc).__name__}: {exc}"
    return fails
```

**`Mutant`/`MutantTarget` dataclass pair to copy** (source: lines 433-446):
```python
@dataclass(frozen=True)
class MutantTarget:
    module: ModuleType
    attribute: str
    replacement: Callable
    killer_test: str
    message_substring: str

@dataclass(frozen=True)
class Mutant:
    mutant_id: str
    name: str
    targets: tuple[MutantTarget, ...]
```
The nine PM-01..PM-09 mutants RESEARCH.md § Decision-by-Decision Guidance #1 already specifies
populate `_MUTANTS: tuple[Mutant, ...] = (...)` in exactly this shape — one entry per row of that
table, each `MutantTarget.replacement` a small module-level factory function like this file's own
`_fence_blind_mask`.

**Driving-test and non-vacuity-test shapes to copy** (source: `test_every_declared_mutant_is_
killed_by_its_named_control`, lines 775-832, and `test_the_mutation_harness_is_not_vacuous_and_
restores_every_module`, ~line 835): collect every survivor into a `problems: list[str]`, assert
empty at the end, naming mutant ID / module / expected killer / actual outcome — never a bare
`assert not fails`. The non-vacuity test asserts the unmutated baseline is green *before and after*
the full sweep and that every swapped attribute is restored `is`-identical afterward.

**Ledger convention** (source: `test_the_mutation_kill_ledger_matches_the_registry`, ~line 945, and
`LEDGER_PATH` constant at line 60): a five-column Markdown table (ID, mutant name, target
module/function, killer test, message substring) at a path this file pins as a constant and parses
back, asserting `==` against `_MUTANTS`. For Phase 15 this is
`.planning/phases/15-authority-resolution-discovery/15-MUTATION-LEDGER.md`, mirroring
`14-MUTATION-LEDGER.md`'s shape exactly.

---

### `tests/test_portfolio_enforced_claim_gate.py` (MODIFIED — gate widening)

**Analog:** itself. This is a two-line, same-commit edit, not a new-file pattern borrow.

**Exact edit locus 1 — widen the glob tuple** (current state, line 99):
```python
_SWEPT_MODULE_STEM_GLOBS: Final[tuple[str, str]] = ("portfolio_*.py", "stream_*.py")
```
must become a 3-tuple including `"demo0_*.py"`, and every place that destructures or type-hints
this as `tuple[str, str]` (the annotation itself, line 99) must be widened to `tuple[str, str,
str]` in the same edit — a stale 2-tuple type hint next to a 3-tuple value is exactly the kind of
drift this gate itself exists to catch elsewhere.

**Exact edit locus 2 — widen the glob call and its self-check** (lines 118-131,
`_swept_module_files`):
```python
discovered = set(src_dir.glob("portfolio_*.py")) | set(src_dir.glob("stream_*.py"))
assert _SWEPT_MODULE_STEM_GLOBS == ("portfolio_*.py", "stream_*.py"), (...)
```
Both the `.glob(...)` union and the tuple-equality assertion string must add the `"demo0_*.py"`
leg, or the widened constant and the actual discovery code silently diverge — this is D15-12's own
named risk ("a task in this phase must widen `_SWEPT_MODULE_STEM_GLOBS`").

**Exact edit locus 3 — widen the declared stem set** (`_SWEPT_MODULE_STEMS`, lines 104-115): add
each new `demo0_*` module stem (`demo0_git_reader`, `demo0_source_classifier`,
`demo0_population_gate`, `demo0_component_discovery`) by hand, and update the `len(discovered_
files) == 8` literal at line ~156 (`test_the_swept_module_surface_equals_the_declared_eight_
modules`) to the new count (8 + 4 = 12) — this count is asserted as a literal, not derived, so it
must be edited by hand in the same commit or the test fails immediately (which is the intended
behavior, not a bug to route around).

**Why this file rather than a new file:** D15-12's own decision text is explicit that widening this
pinned tuple is a "deliberate edit requiring its own test update," not an extension pattern to
borrow elsewhere — this is the one place in the phase where the correct action is "edit the
existing file," not "copy and scope a new one."

---

### `schemas/demo0_authority_record.schema.json` (config, schema)

**Analog:** `schemas/aa4_one_run_authorization.schema.json` (full file, 37 lines) — smallest,
cleanest example of this repo's house schema shape.

**Shape to copy verbatim:**
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/demo0_authority_record.schema.json",
  "title": "...",
  "description": "...",
  "type": "object",
  "additionalProperties": false,
  "required": [ ... ],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "...": { "enum": [...] },
    "...": { "type": ["string", "null"] }
  }
}
```
Every field in `required`, `additionalProperties: false` at the root and at every nested object
(RESEARCH.md's own proposed shape, lines ~681-771, already follows this and should be used as the
starting draft rather than re-derived). `enum` for every closed vocabulary
(`PUBLISHED`/`CANDIDATE`/`ACTIVATED`/`UNRESOLVED`; `found`/`moved`/`absent`;
`READY_FOR_SPECIFICATION`/`BLOCKED`). Nullable-but-required fields use `"type": ["string", "null"]`,
matching `granted_to`/`granted_by`'s pattern in the analog (lines 28-29) — this is the shape
`BLOCKING_REASON` and `discovered_path`/`declared_path` need.

**Where schema validation is invoked (never from `src/`):** confirmed by RESEARCH.md's own
measurement (zero `import jsonschema` hits under `src/`) — any validation of
`demo_0_authority_record.json` against this schema belongs in a `tests/` file (e.g. inside
`test_demo0_*` or a dedicated schema test), following the pattern of the 10+ existing
`test_aa4_*_schema.py` files, not inside `demo0_population_gate.py`/`demo0_component_discovery.py`
themselves.

---

### `generated/demo/demo_0_authority_record.json` (config, generated artifact)

**Analog:** `generated/aa4/d2-reviewer-authority-preparation/` (directory convention) — confirms
the `generated/<workstream>/` shape D15-13 cites. No single sibling file was read in full (this is
a generated data artifact, not a code pattern), but its existence confirms `generated/demo/` as a
new, structurally consistent directory, and that `generated/aa4/`'s own subdirectory naming
(`<workstream>/<artifact>.json`) is a precedent for keeping `generated/demo/` flat at
`demo_0_authority_record.json` (per D15-13's own stated filename) rather than nesting further.

**Assembly convention:** built once, at phase close, from the outputs of the four `demo0_*.py`
modules composed together — never written incrementally field-by-field (D15-13's own explicit
rationale, citing OUT-03's "no field left at its template default" requirement). No existing
`generated/` file in this tree is itself the analog for *how* to assemble it; the assembly script
should follow this phase's own `demo0_*` modules' pure-function-returns-a-dict convention and
`json.dump` the composed dict with `indent=2` (matching the sibling `generated/aa4/*.json` files'
own formatting, confirmed by their being human-readable multi-line JSON, not minified).

## Shared Patterns

### Interpreter binding and subprocess hardening (applies to `demo0_git_reader.py` and every test
that shells to git)
**Source:** `src/hayes_verify/stream_git_object_provider.py:82-234`, `CLAUDE.md` § Environment
invariants
**Apply to:** `demo0_git_reader.py` (the only impure module this phase adds), and any test file
that invokes `./.venv/Scripts/python.exe` directly in a documented command.
```python
env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
env["GIT_CONFIG_NOSYSTEM"] = "1"
env["GIT_TERMINAL_PROMPT"] = "0"
```
Never bare `python`; every command example in every plan must read
`./.venv/Scripts/python.exe -m pytest ...`.

### Classify-never-raise, dict-with-named-error-field
**Source:** `stream_git_object_provider.py::resolve_object` (lines 236-305)
**Apply to:** all four `demo0_*.py` modules — every public function returns a dict carrying its own
named error/reason field defaulting to `None`, rather than raising past its own boundary. A raise
is reserved for the capability boundary only (`UnsupportedGitVerbError`,
`MalformedObjectNameError`-equivalents), always caught at that same function.

### Declare, discover independently, pin `==`, fail on drift both ways
**Source:** `tests/test_portfolio_enforced_claim_gate.py::_discovery_drift` (lines 134-140) and
`_swept_module_files` (lines 118-131)
**Apply to:** `demo0_component_discovery.py` and its test file — every discovery function must
assert its own derivation is non-empty ("vacuous derivation" guard) and its declared expectation
must be typed by hand, never generated from a first discovery pass.

### Mutation-kill proof, never a count of forms
**Source:** `tests/test_governance_gate_mutation_kills.py` (full file)
**Apply to:** `demo0_population_gate.py` via `test_demo0_population_gate_mutation_kills.py` —
absence and emptiness are their own mutation operators (PM-06 vs PM-05), and every mutant's killer
assertion checks both "did the named test fail" and "does its message contain the declared
substring," never a shared pass/fail across multiple mutants.

### Fail-closed classification with an explicit default arm
**Source:** `tests/test_governance_coverage_phase_seven_security.py::_block_enforcement_kind`
(lines 723-785)
**Apply to:** `demo0_source_classifier.py` — every branch that could plausibly guess instead
returns the fail-closed state (`unclassified` there, `UNRESOLVED` here), and the function takes its
inputs as parameters rather than re-deriving them from a live read, so a synthetic test caller can
drive it in isolation.

### House JSON Schema shape
**Source:** `schemas/aa4_one_run_authorization.schema.json` (full file)
**Apply to:** `schemas/demo0_authority_record.schema.json` — draft 2020-12, unique `$id` under
`https://hayes-verify.local/schemas/`, `additionalProperties: false` everywhere, every field
required, `enum` for closed vocabularies, `["string", "null"]` for nullable-but-required fields.

## No Analog Found

None. Every new/modified file in this phase's expected surface has at least a role-match analog in
the existing tree; see the per-file entries above for the two weaker "role-match" rows
(`demo0_population_gate.py`'s analog is itself a sibling pattern rather than a pre-existing gate
module in `src/`, and `test_demo0_population_gate.py`'s positive-path analog was not opened in full
this pass — its shape can be inferred directly from `demo0_source_classifier.py`'s own positive-path
test once that module exists, rather than from an external file).

## Metadata

**Analog search scope:** `src/hayes_verify/` (all files matching `*git*`, `*provenance*`,
`stream_*`, `portfolio_*`, `aa4_*`), `tests/` (files matching `test_governance_*`,
`test_portfolio_*`, `test_lint_*`, `test_stream_*`), `schemas/*.schema.json`, `generated/aa4/**`.
**Files scanned (read in full or targeted, this pass):** `stream_git_object_provider.py` (full),
`aa4_git_object_provider.py` (targeted, lines 195-225 plus grep-located status/allowlist lines),
`provenance.py` (full), `test_portfolio_enforced_claim_gate.py` (lines 1-170), `test_lint_line_
length_regression.py` (lines 100-174), `test_governance_gate_mutation_kills.py` (lines 1-170,
430-480, 775-832), `test_governance_coverage_phase_seven_security.py` (lines 723-798, plus grep
locating classifier functions), `aa4_one_run_authorization.schema.json` (full).
**Pattern extraction date:** 2026-09-09
