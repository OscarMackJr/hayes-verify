# Phase 7: Stream Evidence Readers - Pattern Map

**Mapped:** 2026-09-01
**Files analyzed:** 12 (1 impure provider, 3 pure adapters, 2 schema/data artifacts, 6 test files)
**Analogs found:** 12 / 12 (all files have a strong existing analog in this repository)

All illustrative filenames below (`stream_git_object_provider.py`, `stream_adapter_aa4.py`, etc.)
are this document's recommended names, not locked decisions — 07-CONTEXT.md's `<decisions>` §
Claude's Discretion leaves module/schema/test filenames to the planner, subject to the D5-16
collision rule and the four-glob-sweep constraint documented in § Naming Constraint below. Use
these names or substitute equivalents that pass the same two checks.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/stream_git_object_provider.py` | provider (impure) | file-I/O | `src/hayes_verify/aa4_git_object_provider.py` | exact |
| `src/hayes_verify/stream_adapter_aa4.py` | service (pure decision module) | transform | `src/hayes_verify/aa4_real_evidence.py` | exact |
| `src/hayes_verify/stream_adapter_ruby.py` | service (pure decision module) | transform | `src/hayes_verify/aa4_real_evidence.py` | exact |
| `src/hayes_verify/stream_adapter_cpp3.py` | service (pure decision module) | transform | `src/hayes_verify/aa4_real_evidence.py` | exact |
| `schemas/stream_portfolio_envelope.schema.json` | config (JSON Schema) | transform (validation) | `schemas/aa4_governed_result.schema.json` | role-match (deliberately not `$ref`, per D7-06) |
| `schemas/stream_manifest.json` | config (committed data record) | batch (static pinned data) | `schemas/aa4_d8_closure_record.json` + `schemas/aa4_one_run_authorization.json` (committed governance records) | role-match |
| `tests/test_stream_git_object_provider.py` | test | file-I/O | `tests/test_aa4_git_object_provider.py` | exact |
| `tests/test_stream_adapter_aa4_purity.py` | test | transform | `tests/test_aa4_launcher_purity.py` (imports `assert_pure`/`import_closure`, does not copy) | exact |
| `tests/test_stream_adapter_ruby_purity.py` | test | transform | `tests/test_aa4_launcher_purity.py` | exact |
| `tests/test_stream_adapter_cpp3_purity.py` | test | transform | `tests/test_aa4_launcher_purity.py` | exact |
| `tests/test_stream_portfolio_envelope_schema.py` | test | transform (validation) | `tests/test_aa4_governed_result_schema.py` | exact |
| `tests/test_stream_portfolio_reader.py` | test | request-response (reader-level integration) | `tests/test_aa4_git_object_provider.py` (real-git conventions) + `tests/test_aa4_run_orchestration.py` (multi-module composition, cited in RESEARCH.md) | role-match |

## Naming Constraint: the four-glob sweep (read before naming any file)

Four Phase-5 gates derive their surface from bare `aa4_*` / `test_aa4_*` filename prefixes, with
**no phase scoping**. Any new file matching one of these patterns is silently absorbed into a
closed phase's byte-pinned golden artifact and turns that phase's gate red for a reason unrelated
to Phase 7. Confirmed by direct read this session:

| # | Gate | Location | Pattern it globs |
|---|---|---|---|
| 1 | Lint surface derivation | `tests/test_aa4_suite_lint.py:123` `_derive_aa4_lint_surface()`, patterns at `tests/test_aa4_suite_lint.py:101-104` | `src/hayes_verify/aa4_*.py`, `tests/aa4_*.py`, `tests/test_aa4_*.py`, `tests/fixtures/aa4_*/**/*.py` |
| 2 | Coverage-analyser test surface | `tests/aa4_suite_coverage_analyser.py:184-192` `derive_test_surface()` | `tests_dir.rglob("test_aa4_*.py")` |
| 3 | Structural-map golden artifact | `tests/aa4_suite_structural_map.py:71` `GOLDEN_PATH = tests/fixtures/aa4_suite/aa4_suite_governance_map.json`, gated by `tests/test_aa4_suite_structural_map.py::test_structural_map_matches_the_golden_byte_for_byte` | Composes gates 1 and 2 above (imports `_derive_aa4_lint_surface` and `derive_test_surface` directly, `tests/aa4_suite_structural_map.py:61-68`) |
| 4 | Suite-wide network-capable-import confinement | `tests/test_aa4_suite_offline.py:521-553` `_is_aa4_suite_member()` / `_derive_aa4_suite_surface()` | filename starts with `aa4_` or `test_aa4_`, OR sits under a `tests/fixtures/aa4_*/` directory |

**What new files must NOT be named:** anything under `src/hayes_verify/` or `tests/` starting with
`aa4_` or `test_aa4_`, and no new `tests/fixtures/aa4_*/` directory. `schemas/*.json` carries **no**
such sweep (confirmed: none of the four gates reference `schemas/`), so an `aa4_`-prefixed schema
filename remains safe if wanted for directory-convention consistency — though D7-06 already argues
against `aa4_`-prefixing the portfolio schema for a different reason (the `module` pattern
collision), so this document recommends `stream_portfolio_envelope.schema.json` regardless.

**Precedent already shipped for this exact problem:** `tests/d8_closure_structural_map.py:26-35`'s
"F1 naming rationale" — Phase 6 chose `d8_closure_*` for its new `tests/*.py` files while keeping
`aa4_` only on its `schemas/*.json` file, for exactly this reason. Phase 7 should follow the same
shape: a non-`aa4_`-prefixed stem for every new `src/hayes_verify/*.py` and `tests/*.py` file (this
document uses `stream_*`), `aa4_`-prefix optional/discretionary for `schemas/*.json` only.

**Before adding any new filename:** re-run `tests/test_aa4_suite_structural_map.py`,
`tests/test_aa4_suite_lint.py`, and `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`
and confirm they stay green — this is the D5-16 "re-run the prior surface gates" discipline made
concrete for Phase 7 (RESEARCH.md § Common Pitfalls, Pitfall 2).

**D5-16's eleven prior-phase name markers** (also check every new filename against these):
`aa4_ctrl039`, `aa4_live_runtime`, `aa4_git_object_provider`, `aa4_governed_result`,
`aa4_real_evidence`, `aa4_fixture_evidence`, `aa4_evidence_contract`, `aa4_one_run_authorization`,
`aa4_run_orchestration`, `aa4_run_record_sink`, `aa4_sealed_run_record`, plus two fixture-directory
prefixes: `tests/fixtures/aa4_run_orchestration/`, `tests/fixtures/aa4_runs/`. None of this
document's recommended names collide.

---

## Pattern Assignments

### `src/hayes_verify/stream_git_object_provider.py` (provider, impure, file-I/O)

**Analog:** `src/hayes_verify/aa4_git_object_provider.py` (full file read this session, 274 lines)

**Module docstring / rationale pattern** (lines 1-45): explains why this is the *only* module
permitted `subprocess`, names the three capability controls and their enforcing gates by test
function name, and states the no-memoization rule. Copy this shape — a new provider docstring
should likewise name its own enforcing tests up front.

**Capability-control constants to copy verbatim** (lines 55-115):
```python
REPOSITORY_ROOT: Final[Path] = Path(__file__).resolve().parents[2]

ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset({"cat-file", "rev-parse", "status"})

ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset({
    "PATH", "PATHEXT", "SYSTEMROOT", "SystemRoot", "WINDIR", "COMSPEC", "TEMP", "TMP",
    "TMPDIR", "HOME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "APPDATA", "LOCALAPPDATA",
    "PROGRAMDATA", "LANG", "LC_ALL",
})

GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false", "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat", "core.askPass=", "core.sshCommand=false", "credential.helper=",
    "protocol.ext.allow=never",
)

GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30
```

**D7-10 deviation the plan must make deliberately (Pitfall 4, verified against the live file):**
`ALLOWED_GIT_VERBS` on the existing module is exactly `frozenset({"cat-file", "rev-parse",
"status"})`. D7-02's anchor-status field needs `for-each-ref` and `merge-base` — **neither is on
this tuple**. The new provider's own allowlist must add these two, each with its own one-line
read-only justification, as an explicit, named widening — not a silent copy-paste of the Phase 2
three-verb tuple. Document this as its own threat-model row citing the two new verbs.

**Subprocess invocation pattern** (lines 138-156):
```python
def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist "
            f"{sorted(ALLOWED_GIT_VERBS)!r}"
        )
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        ["git", "-C", str(repository_root), *config_args, verb, *args],
        capture_output=True,
        check=False,
        env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")
```

**Environment allowlist pattern** (lines 129-135):
```python
def _git_env() -> dict[str, str]:
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    return env
```

**Confinement check pattern** (lines 159-176) — copy for `repository_root_confirmed`, and reuse the
returned-bool-not-raise shape for the new `resolve_commit`/`object_exists`/reachability functions.

**D-05, classify-never-raise, JSON parse pattern** (lines 254-261):
```python
committed_parsed: dict | None = None
committed_parse_error: str | None = None
if blob_bytes is not None:
    try:
        committed_parsed = json.loads(blob_bytes.decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
        committed_parse_error = type(exc).__name__
        committed_parsed = None
```

**Zero-argument Protocol / construction-time binding shape** (lines 214-230):
```python
class GitObjectSnapshotProvider:
    def __init__(
        self,
        artifact_path: str = DEFAULT_BINDING_ARTIFACT_PATH,
        repository_root: Path = REPOSITORY_ROOT,
    ) -> None:
        self._artifact_path = artifact_path
        self._repository_root = repository_root

    def __call__(self) -> dict:
        # No caching, no module-level mutable state of any kind: every call re-executes git
        # fresh (D2-03).
        ...
```
RESEARCH.md's Assumption A1 (§ Architecture Patterns, Pattern 1): construct one provider instance
per `(commit, path_or_oid)` pair to resolve, keeping this exact zero-argument `__call__` contract
rather than widening the Protocol to accept call-time arguments across nine distinct citations.

**Hash-identity pattern (D7-14) — copy the raw-bytes-in / sha256-out shape, not the
`aa4_run_record_sink.py` serialization shape** (RESEARCH.md § Code Examples, reproduced and
verified this session against RB6G18's live blob):
```python
import hashlib

blob_bytes = read_committed_blob_bytes(...)   # this provider's own function, raw bytes
digest = hashlib.sha256(blob_bytes).hexdigest()
# NOT hashlib.sha256(json.dumps(parsed, sort_keys=True).encode()).hexdigest() -- that is
# aa4_run_record_sink.py's canonical-serialization precedent, the WRONG shape here (RESEARCH.md
# § Don't Hand-Roll: "the wrong precedent... D7-14 needs the hash of the untouched blob bytes").
```

**OID validation pattern to add (Pitfall 1, no existing analog — new code, not copied):** validate
every externally-sourced OID against `^[0-9a-f]{4,40}$` *before* it reaches `subprocess.run`'s
argv, exactly as `UnsupportedGitVerbError` is raised at the capability boundary rather than let
the string reach git. Reproduced this session: `git cat-file -t "--upload-pack=x"` exits 129 with
a different failure shape than a not-found OID (exit 128) — a malformed-citation governed stop
needs its own reason code, not a reused NOT_FOUND one.

---

### `src/hayes_verify/stream_adapter_aa4.py`, `stream_adapter_ruby.py`, `stream_adapter_cpp3.py` (service, pure, transform)

**Analog:** `src/hayes_verify/aa4_real_evidence.py` (full docstring + reason-vocabulary section
read: lines 1-130; envelope-construction section read: lines 727-882)

**Purity-claim docstring pattern** (lines 1-36) — state the import-closure claim, name the
enforcing purity test, and flag the deliberate zero-argument-seam requirement:
```python
"""...
    - This module reaches [providers] only through the injected zero-argument `Protocol` seams
      it defines below. It never imports [the impure provider module] --
      `test_stream_adapter_<stream>_purity.py`'s import-closure assertion is the enforcing check.
    - No governance condition raises. Every outcome -- including every provider exception -- is a
      returned dict (D-05).
    - The purity claim rests on the zero-argument seam contract *together with* the import
      closure, never on the import closure alone: `assert_pure`'s import-closure check does not
      detect an injected `Path` read (measured, D3-18). No seam accepts any argument beyond `self`.
"""

from __future__ import annotations

from typing import Final, NamedTuple, Protocol
```

**Reason-vocabulary pattern (D7-07's per-stream namespace applied here)** (lines 42-116) — each
adapter owns a frozen, `PORT_<STREAM>_`-prefixed vocabulary and an explicit precedence tuple, same
shape as `aa4_real_evidence.py`'s `EVIDENCE_*` constants and `PRIMARY_REASON_PRECEDENCE`:
```python
MODULE_NAME: Final[str] = "stream_adapter_aa4"          # or _ruby / _cpp3
SCHEMA_VERSION: Final[str] = "1.0.0"

PORT_AA4_ARTIFACT_UNRESOLVED: Final[str] = "PORT_AA4_ARTIFACT_UNRESOLVED"        # example
PORT_AA4_CITATION_AMBIGUOUS: Final[str] = "PORT_AA4_CITATION_AMBIGUOUS"          # example
PORT_AA4_CITED_HASH_MISMATCH: Final[str] = "PORT_AA4_CITED_HASH_MISMATCH"        # D7-12/D7-14
# ... (exact code set/precedence is this phase's own design; follow the same three-tier could-not-
# verify / verified-and-failed / derived-consequence discipline aa4_real_evidence.py uses)

PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (...)
```

**`_Message` NamedTuple pattern** (lines 119-126) — copy for `(code, text)` message declarations.

**Envelope construction / state derivation pattern** (lines 838-882) — the exact shape D7-08's two
typed state fields must follow, substituting `RESOLVED`/`BLOCKED` for `READY_STATIC`/`BLOCKED` per
RESEARCH.md's Pattern 4:
```python
reasons = [
    {"code": code, "message": _message(code), "detail": detail_by_code[code]}
    for code in PRIMARY_REASON_PRECEDENCE
    if code in present_codes
]
primary_reason = reasons[0]["code"] if reasons else None
# No special-casing: state is derived solely from whether any reason is present.
read_state = "RESOLVED" if not reasons else "BLOCKED"       # D7-08's read_state field

return {
    "schema_version": SCHEMA_VERSION,
    "module": MODULE_NAME,
    "read_state": read_state,
    "stream_recorded_state": ...,   # D7-08: verbatim per-stream string, never normalized
    "reasons": reasons,
    "primary_reason": primary_reason,
    "detail": envelope_detail,      # D7-11: verbatim transcription lives here, unmodified
}
```

**D7-13's boundary made concrete against this file:** `aa4_real_evidence.py` never asserts
`22 == 22`-style internal consistency anywhere in its 882 lines — it transcribes provider results
and classifies only against its *own* four seams' outcomes, never against the content the fixture
evidence provider hands it. The three new adapters must hold the identical line: read CPP3's
`active_controls`/`expected_records`/`observed_records`/`failure_count` and place them unmodified
in `detail`, never comparing them to each other.

**D7-15's `cross_stream_assertions` field** — no existing analog (new field, this phase's own
design); base its shape on the `envelope_detail` dict pattern above (lines 859-864), adding one
more named key alongside `evidence_records`/`by_code`.

---

### `schemas/stream_portfolio_envelope.schema.json` (config, JSON Schema)

**Analog:** `schemas/aa4_governed_result.schema.json` (full file read, 111 lines) — reproduce the
mechanism, do not `$ref` across (D7-06 is explicit on this point).

**Root shape to copy, module pattern widened per D7-06:**
```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/stream_portfolio_envelope.schema.json",
  "type": "object",
  "additionalProperties": false,
  "required": ["schema_version", "module", "read_state", "stream_recorded_state",
               "reasons", "primary_reason", "detail"],
  "properties": {
    "schema_version": { "const": "1.0.0" },
    "module": { "type": "string", "pattern": "^stream_adapter_[a-z0-9_]+$" },
    "read_state": { "enum": ["RESOLVED", "BLOCKED"] },
    "stream_recorded_state": { "type": "string" }
  }
}
```
(`module` pattern deliberately does NOT reuse `^aa4_[a-z0-9_]+$` — D7-06's stated blocker on
literal reuse.)

**`allOf`/`if`/`then` state-reason coupling to reproduce verbatim in mechanism** (original at
`schemas/aa4_governed_result.schema.json:42-67`):
```json
"allOf": [
  {
    "if": { "required": ["read_state"], "properties": { "read_state": { "const": "RESOLVED" } } },
    "then": { "properties": { "reasons": { "maxItems": 0 }, "primary_reason": { "type": "null" } } }
  },
  {
    "if": { "required": ["read_state"], "properties": { "read_state": { "const": "BLOCKED" } } },
    "then": { "properties": { "reasons": { "minItems": 1 }, "primary_reason": { "type": "string" } } }
  }
]
```

**`$defs`/`$ref` pattern to copy** (`schemas/aa4_governed_result.schema.json:68-110`) — the
`reason` shape (`code`/`message`/`detail`, `additionalProperties: false`) is directly reusable
structure; add new `$defs` entries for `citation` (D7-16: `oid`, `type`, `resolved`,
`hash_verified`) and `anchor_status` (D7-02: `reachable_from_ref`, `is_ancestor_of_head`,
`anchoring_worktree`) following the same `additionalProperties: false` discipline every existing
`$defs` entry uses.

---

### `schemas/stream_manifest.json` (config, committed pinned data)

**Analog:** `schemas/aa4_d8_closure_record.json` / `schemas/aa4_one_run_authorization.json` —
committed governance records, not schemas. No single small excerpt is representative (these are
data records with `$schema_version`-tagged structure specific to their own domain); the reusable
*pattern* is the D6-02 derive/pin discipline itself, stated in `.planning/phases/06-d8-gate-closure/06-CONTEXT.md`
§ D6-02, and D7-01's own measured table in `07-CONTEXT.md:46-50`:

```json
{
  "streams": {
    "aa4":  { "commit": "c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b" },
    "ruby": { "commit": "01954bdfa33b9413c1c279dd82eee15bc243d0ef" },
    "cpp3": { "commit": "b51c050f639b1c8dfe9440296021b928f6f8aec6" }
  }
}
```
Every value is a **full 40-character SHA**, matching D7-01's rule that the manifest carries what
can drift and a gate asserts abbreviated in-record forms expand to exactly these.

---

### `tests/test_stream_git_object_provider.py` (test, file-I/O)

**Analog:** `tests/test_aa4_git_object_provider.py` (full file read, 370 lines)

**Module docstring pattern** (lines 1-21) — states which tests monkeypatch vs. use real git, and
the decoy-repository convention's gitignore/no-tracked-write guarantee. Copy verbatim in shape.

**Verb-refusal test pattern** (lines 57-79):
```python
@pytest.mark.parametrize("verb", ["checkout", "reset", "clean", "stash"])
def test_verb_allowlist_refuses_mutating_verbs(monkeypatch, verb):
    def _fail_if_called(*args, **kwargs):
        pytest.fail(f"subprocess.run must not be invoked for a refused verb: {verb}")
    monkeypatch.setattr(subprocess, "run", _fail_if_called)
    with pytest.raises(UnsupportedGitVerbError, match=verb):
        _run_git(verb, repository_root=REPOSITORY_ROOT)
```
Extend the parametrize list to also cover `for-each-ref` and `merge-base` being refused *before*
Pitfall 4's deliberate widening lands, and confirm the widened allowlist afterward with
`test_allowed_verbs_are_exactly_the_<n>_read_only_verbs` (mirrors line 81-82).

**Environment-allowlist test pattern** (lines 121-145) — copy the `_git_env()`
deny-list-of-attempted-redirects assertion structure verbatim, substituting the new module's
import.

**No-memoization test pattern** (lines 148-165) — copy verbatim, substituting the new provider's
construction call and a call count doubling assertion.

**Decoy-repository CR-02/CR-03 gates** (lines 242-370) — `_decoy_repo`, `_marker_program`,
`test_ambient_git_dir_cannot_redirect_the_binding`,
`test_injected_fsmonitor_config_cannot_execute_a_program`,
`test_confinement_failure_yields_a_governed_snapshot_never_a_binding` — copy the shape verbatim,
including the "positive control that proves the attack fires; a control that does not fire skips
rather than passes" discipline stated at lines 230-236, and the `--basetemp` gitignore note (RESEARCH.md
Pitfall 3: do **not** invent a new throwaway-repo pattern; reuse `_decoy_repo` exactly if any
confinement gate is needed for the new module).

**D7-18's negative control, no monkeypatched provider (explicit deviation from this analog's
default style, per D7-18's own instruction):** drive a fixture stream record citing a
deliberately non-existent OID and an ambiguous prefix through the *real* adapter and *real*
provider against `REPOSITORY_ROOT` — this file's own non-decoy round-trip tests (e.g.
`test_committed_blob_round_trips_from_head`, lines 176-189) are the shape to follow for
"real git, real repository, no monkeypatch."

---

### `tests/test_stream_adapter_aa4_purity.py` (and `_ruby`, `_cpp3`) (test, transform)

**Analog:** `tests/test_aa4_launcher_purity.py` — **import, do not copy**, per RESEARCH.md's Wave 0
Gaps table and the Phase 2 `02-05` precedent it cites.

**Import pattern:**
```python
from tests.test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure
# or, matching this repo's existing sys.path convention for tests/-local support modules:
import sys
sys.path.insert(0, "tests")
from test_aa4_launcher_purity import assert_pure, import_closure, ALLOWED_IMPORTS
```

**Exact signatures to rely on** (`tests/test_aa4_launcher_purity.py:50, 104, 144`):
```python
ALLOWED_IMPORTS = frozenset({"__future__", "typing"})

def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]: ...

def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```

**Driving test pattern** (`tests/test_aa4_launcher_purity.py:233-250`):
```python
def test_launcher_import_closure_is_allowlisted():
    assert_pure(LAUNCHER, "hayes_verify.aa4_github_app_launcher")
```
Substitute the new adapter module's path and dotted name. ROADMAP criterion 4 names `assert_pure`
and `import_closure` by name — this import, not a re-derivation, is what lets the plan cite them
"as written."

---

### `tests/test_stream_portfolio_envelope_schema.py` (test, transform/validation)

**Analog:** `tests/test_aa4_governed_result_schema.py` (partial read, lines 1-90)

**Fixture-record-builder + validation pattern:**
```python
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA = REPO_ROOT / "schemas" / "stream_portfolio_envelope.schema.json"

def _schema() -> dict:
    return json.loads(SCHEMA.read_text(encoding="utf-8-sig"))

def test_schema_is_itself_valid():
    Draft202012Validator.check_schema(_schema())

def test_resolved_record_validates():
    Draft202012Validator(_schema()).validate(_resolved_record())

def test_blocked_record_validates():
    Draft202012Validator(_schema()).validate(_blocked_record())
```
Follow the file's further pattern (not shown here, but present in the full file per RESEARCH.md)
of mutation-based negative tests asserting `additionalProperties: false` rejection and the
`if`/`then` coupling rejection (a `BLOCKED` record with `reasons: []` must fail validation, and a
`RESOLVED` record with a non-null `primary_reason` must fail validation) — the D7-08 analog of
`_mutate_ready_static_carries_reason` at line 90 onward.

---

### `tests/test_stream_portfolio_reader.py` (test, request-response / integration)

**Analog:** `tests/test_aa4_git_object_provider.py`'s real-git conventions (no monkeypatch,
`REPOSITORY_ROOT`-scoped) combined with the multi-seam composition style
`src/hayes_verify/aa4_real_evidence.py:727-882`'s `acquire_governed_evidence` demonstrates for
wiring several pure/impure pieces into one call.

**D7-19's cardinality assertion — no existing analog, new code, describe the shape:**
```python
def test_reader_produces_exactly_three_named_envelopes():
    envelopes = read_all_streams()   # the reader's own entry point
    assert {e["module"] for e in envelopes} == {
        "stream_adapter_aa4", "stream_adapter_ruby", "stream_adapter_cpp3",
    }
    assert len(envelopes) == 3
```

**D7-18's negative control** — see § `test_stream_git_object_provider.py` above; the same real
adapter + real provider + synthetic non-existent/ambiguous-prefix record shape belongs at the
reader level too, asserting the exact `BLOCKED` reason code (never merely `state == "BLOCKED"`).

**REF-01's nine-citation sweep and D7-14's hash-identity gate** — reproduce the exact verified
commands from RESEARCH.md § Code Examples (already measured to hold against the live object store
this session):
```python
import hashlib, subprocess

def test_cited_hash_matches_pinned_object_bytes():
    blob = subprocess.run(
        ["git", "cat-file", "blob", "19dea0ade119f5ae04f29240300bd2177493f38b"],
        capture_output=True, check=True,
    ).stdout
    digest = hashlib.sha256(blob).hexdigest()
    assert digest == "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76"
```
Route this through the new provider's own function, not a bare `subprocess.run` in the test —
the test above is RESEARCH.md's proof-of-concept, not the final call shape.

---

## Shared Patterns

### D-05: classify, never raise
**Source:** `src/hayes_verify/aa4_git_object_provider.py:256-261`, restated as design law in
`src/hayes_verify/aa4_real_evidence.py:1-36` and RESEARCH.md § Architecture Patterns, Pattern 3.
**Apply to:** the impure provider (every git/parse failure) and all three adapters (every
provider-exception path).
```python
try:
    committed_parsed = json.loads(blob_bytes.decode("utf-8"))
except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
    committed_parse_error = type(exc).__name__
    committed_parsed = None
```
The one deliberate exception: `UnsupportedGitVerbError`, raised at the capability boundary because
it is a programming error, not a governance condition (`aa4_git_object_provider.py:118-126`).

### Zero-argument Protocol seam, construction-time binding
**Source:** `src/hayes_verify/aa4_git_object_provider.py:214-230` (provider side),
`src/hayes_verify/aa4_real_evidence.py:727-733` (`acquire_governed_evidence`'s keyword-only seam
parameters — consumer side).
**Apply to:** provider `__call__`, and every adapter's injected provider/protocol argument.
No seam accepts any argument beyond `self` — this is what makes `assert_pure` a sufficient purity
proof (`aa4_real_evidence.py:31-35`'s explicit warning that the import-closure check alone does
not catch an injected `Path` argument).

### Schema `allOf`/`if`/`then` state-reason coupling
**Source:** `schemas/aa4_governed_result.schema.json:42-67`.
**Apply to:** `schemas/stream_portfolio_envelope.schema.json` — reproduce the mechanism with the
new `read_state`/`RESOLVED`/`BLOCKED` vocabulary; do not `$ref` across (D7-06).

### Frozen reason-code precedence tuple, iterated to build `reasons`
**Source:** `src/hayes_verify/aa4_real_evidence.py:94-116` (declaration),
`:836-842` (iteration to build the envelope's `reasons` list — "iterating the frozen precedence
tuple is what makes ordering structural rather than incidental").
**Apply to:** all three adapters, each with its own `PORT_<STREAM>_*`-namespaced tuple (D7-07).

### `hashlib.sha256` over raw bytes, never over a re-serialized/parsed structure
**Source:** `src/hayes_verify/aa4_run_record_sink.py:112-116` is the *wrong* precedent here
(canonical-serialization hash); the *right* one is RESEARCH.md's directly-reproduced
`hashlib.sha256(blob_bytes).hexdigest()` computation, verified this session against RB6G18's own
`raw_git_blob_sha256` field.
**Apply to:** the impure provider's hash computation (D7-14), consumed by all three adapters'
reference-integrity checks (D7-12).

### Real-git-no-monkeypatch integration test convention, decoy repo only when genuinely needed
**Source:** `tests/test_aa4_git_object_provider.py:230-370` — positive controls that prove an
attack fires (skip rather than pass if unprovable), and `_decoy_repo`'s gitignored
`.pytest-temp/`-relative placement.
**Apply to:** the provider's own confinement tests (if any new verb needs one) and D7-18's negative
control, which explicitly must NOT use a decoy/monkeypatch — it drives the real adapter and real
provider against `REPOSITORY_ROOT` with a synthetic *record*, not a synthetic *repository*.

---

## No Analog Found

None — every file this phase adds has at least a role-match analog already read in full or in the
relevant part this session (see table above). Fields with no structural precedent at all
(`cross_stream_assertions`, `anchor_status`) are noted inline in their file's Pattern Assignment
section as new design surface, with the closest adjacent dict-shape pattern named instead of a
false analog.

## Metadata

**Analog search scope:** `src/hayes_verify/` (aa4_git_object_provider.py, aa4_real_evidence.py,
aa4_run_record_sink.py), `schemas/` (aa4_governed_result.schema.json,
aa4_d8_closure_record.json/aa4_one_run_authorization.json referenced), `tests/`
(test_aa4_git_object_provider.py, test_aa4_launcher_purity.py, test_aa4_governed_result_schema.py,
test_aa4_suite_lint.py, aa4_suite_coverage_analyser.py, aa4_suite_structural_map.py,
test_aa4_suite_offline.py, test_aa4_suite_credential_sweep.py, d8_closure_structural_map.py)
**Files scanned (full or targeted read):** 12
**Pattern extraction date:** 2026-09-01
