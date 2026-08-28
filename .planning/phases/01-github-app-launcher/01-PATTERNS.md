# Phase 1: GitHub App Launcher - Pattern Map

**Mapped:** 2026-08-27
**Files analyzed:** 13 new (1 module, 1 schema, 3 test files, 8 fixture modules) / 0 modified
**Analogs found:** 6 with matches / 13
**Project instructions:** none — `CLAUDE.md` does not exist; `.claude/` contains only
`settings.local.json`, no `skills/` [VERIFIED: `ls`, `find .claude -maxdepth 2`]

---

## Reading Order for the Planner

This phase's deliverable is mostly **provable absence**. Two sections carry the most weight:

1. **§ Shared Patterns → Negative-Assertion Idiom** — how this project currently asserts
   "this never happens," and exactly where D-19 departs from it.
2. **§ First-Use Notice** — `Protocol`, `Final`, `frozenset` constants, direct `jsonschema`
   use in a test, and a `tests/` subdirectory are all **first occurrences** in this codebase.
   There is no analog to copy; the plan must state the new convention explicitly.

---

## File Classification

| New File | Role | Data Flow | Closest Analog | Match Quality |
|----------|------|-----------|----------------|---------------|
| `src/hayes_verify/aa4_github_app_launcher.py` | service (pure verifier) | transform (dict-in / dict-out, no I/O) | `src/hayes_verify/evaluator_families/repository_filesystem.py` (`evaluate_rule`, lines 86-162) | role-match — exact on check-aggregation flow, divergent on I/O and raise-vs-return |
| `schemas/aa4_governed_result.schema.json` | config / contract | validation | `schemas/aa4_release_approver_authority.schema.json` | **exact** |
| `tests/test_aa4_github_app_launcher.py` | test (behavioural) | request-response | `tests/test_pilot_semantics.py` | **exact** |
| `tests/test_aa4_governed_result_schema.py` | test (schema conformance) | validation | `tests/test_contracts.py` + `src/hayes_verify/contracts.py:6,26-31` | partial — no existing test calls `jsonschema` directly |
| `tests/test_aa4_launcher_purity.py` | test (structural / static analysis) | batch (AST over source files) | **none** — see § No Analog Found | none |
| `tests/fixtures/aa4_purity/clean_control.py` | test fixture (analysis subject) | — | **none** — `tests/` has no subdirectories today | none |
| `tests/fixtures/aa4_purity/violator_toplevel_network.py` | test fixture | — | **none** | none |
| `tests/fixtures/aa4_purity/violator_function_local_subprocess.py` | test fixture | — | **none** | none |
| `tests/fixtures/aa4_purity/violator_transitive_first_party.py` | test fixture | — | `src/hayes_verify/collectors.py:6` (the real transitive-`subprocess` path it should imitate) | partial |
| `tests/fixtures/aa4_purity/violator_aliased_from_import.py` | test fixture | — | **none** | none |
| `tests/fixtures/aa4_purity/violator_dynamic_import.py` | test fixture | — | `src/hayes_verify/evaluator_registry.py:58` (only real `importlib.import_module` site) | partial |
| `tests/fixtures/aa4_purity/violator_logging.py` | test fixture | — | **none** — `logging` appears nowhere in `src/` or `tests/` | none |
| `tests/fixtures/aa4_purity/violator_file_write.py` | test fixture | — | `src/hayes_verify/evaluator_registry.py:25` (`.read_text`) / `tests/test_evaluator_registry.py:11` (`.write_text`) | partial |

**Modified files: none.** `pyproject.toml`, `[tool.ruff]`, `[tool.pytest.ini_options]`,
`.github/workflows/ci.yml` all stay byte-unchanged (D-20 / TEST-04).

---

## First-Use Notice (no analog exists — the plan must define the convention)

Surveyed all of `src/hayes_verify/` for `typing` / `Protocol` / `Final` / `frozenset` /
`@dataclass` / `TypedDict` [VERIFIED: Grep across `src/`].

| Construct D-03/D-04 needs | Existing occurrences in this codebase | Consequence for the plan |
|---|---|---|
| `typing.Protocol` | **zero** | The three seams are the **first** Protocols in the repo. No idiom to match; adopt the shape in RESEARCH.md § Pattern 2 verbatim and note it as new. |
| `typing.Final` | **zero** | First use. All 11 `typing` imports in `src/` are `from typing import Any` and nothing else. |
| `frozenset` literal / constant | **zero** | First use. |
| `TypedDict` | **zero** | Not needed; do not introduce. |
| `@dataclass(frozen=True)` | **one** — `src/hayes_verify/evaluator_registry.py:10` (`EvaluatorBinding`) | Confirms D-20's "one dataclass total" claim. D-01 keeps dicts; do **not** add a second dataclass. |
| Module-level constant table | `repository_filesystem.py:66-70` (`CHECKS`, a plain mutable dict); `github_collectors.py:12` (`_DEFAULT_BRANCH_CACHE`, a mutable module global) | The only existing constant idiom is a **mutable** module-level dict. D-03's frozen `Final` constants are a deliberate strengthening — say so in the plan so a reviewer does not read it as inconsistency. |
| A subdirectory under `tests/` | **zero** — `tests/` is 20 flat `test_*.py` files, no `__init__.py`, no `conftest.py` anywhere in the repo [VERIFIED: `find . -name conftest.py`] | `tests/fixtures/aa4_purity/` is the first. Confirm no `__init__.py` is added (the analyser reads by path — Pitfall 10). |
| A test importing `jsonschema` | **zero** — `Draft202012Validator` is used only in `src/hayes_verify/contracts.py:6` | `tests/test_aa4_governed_result_schema.py` is the first direct-validator test. Copy the call form from `contracts.py:27`, not from a test. |

---

## Pattern Assignments

### `src/hayes_verify/aa4_github_app_launcher.py` (service, transform)

**Primary analog:** `src/hayes_verify/evaluator_families/repository_filesystem.py`
(closest existing "run N named checks → per-check verdict records → one aggregated result
dict" flow). **Header analog:** `src/hayes_verify/provenance.py`.
**Anti-analog:** `src/hayes_verify/pilots/github_collectors.py` — see below.

**Module header — copy exactly** (`src/hayes_verify/provenance.py:1-5`,
`src/hayes_verify/contracts.py:1-6`; blank line after `__future__` is required by ruff's
`I001`, which is active on the installed ruff 0.16.3):

```python
from __future__ import annotations

from typing import Final, Protocol
```

Every non-empty module in `src/hayes_verify/` carries the `__future__` line; the only three
without it are the empty `__init__.py` files [VERIFIED: `grep -L`]. Stdlib imports come first,
then a blank line, then first-party `from hayes_verify...` — the launcher has no first-party
imports, so its block ends at `typing`.

**Core pattern — named check helpers returning verdicts, aggregated without short-circuit**
(`repository_filesystem.py:94-117`). This is the D-07 / D-08 / D-17 shape already in the
codebase:

```python
    for check in rule["checks"]:
        handler = CHECKS.get(check["type"])
        if handler is None:
            raise ValueError(f"Unsupported repository filesystem check type: {check['type']}")
        passed, detail = handler(repository_path, check)
        observations["checks"].append(
            {
                "assertion_id": check["assertion_id"],
                "type": check["type"],
                "passed": passed,
                **detail,
            }
        )
        assertions.append(
            {
                "assertion_id": check["assertion_id"],
                "result": "PASS" if passed else "FAIL",
                "detail": json.dumps(detail, sort_keys=True),
            }
        )

    results = [a["result"] == "PASS" for a in assertions]
    policy = rule.get("pass_policy", "ALL")
    passed = all(results) if policy == "ALL" else any(results)
```

**Copy:** the `assertions` list of `{id, "PASS"/"FAIL", detail}` objects → D-17's `checks[]`
entries of `{check, verdict, reason_codes}`. The `"PASS" if passed else "FAIL"` ternary is the
project's verdict idiom and should appear verbatim.
**Do not copy:** the `raise ValueError` on line 97 (D-05 forbids raising) or the
`json.dumps(detail, sort_keys=True)` stringification (needs `json`, outside the allowlist —
D-17's `reason_codes` is a plain list of strings instead).

**Check-helper signature pattern** (`repository_filesystem.py:19-25`) — private `_check_*`
functions returning `(verdict, detail)`:

```python
def _check_any_exists(root: Path, check: dict[str, Any]) -> tuple[bool, dict[str, Any]]:
    found = []
    for rel in check["paths"]:
        p = root / rel
        if p.exists():
            found.append(_norm(p.relative_to(root)))
    return bool(found), {"matched_paths": found}
```

Match the `_check_<name>(...) -> tuple[...]` naming and the leading-underscore privacy
convention. RESEARCH.md § "Check semantics" returns `list[str]` of reason codes instead of
`bool` — that is the correct adaptation; the *shape* (private helper, tuple return, named
detail dict) is what carries over.

**Aggregated result-record pattern** (`repository_filesystem.py:146-161`) — a flat dict of
scalar state fields built in one literal, returned directly:

```python
    result = {
        "contract_version": "1.0",
        "wave": "2D",
        "evaluation_state": "COMPLETE",
        "evidence_state": "SUFFICIENT",
        "result_state": "PASS" if passed else "FAIL",
        "evaluated_at_utc": observed_at,
        "evidence_ids": [evidence_id],
        "rationale": (...),
        "assertions": assertions,
        "promotion_state": "NOT_PROMOTED",
    }
    return evidence, result
```

**Copy:** the leading version/identity fields (`contract_version`/`wave` → D-15's
`schema_version`/`module`/`mode`), the named-state field, the nested per-check array, and the
single-literal construction.
**Do not copy:** `evaluated_at_utc` — computing a timestamp needs `datetime` (see
`repository_filesystem.py:6,119`), which is outside the `{__future__, typing}` allowlist. The
injected `provenance` dict (D-14) carries time instead. RESEARCH.md Open Question 3 makes the
same point.

**Deterministic ordering pattern** — `sorted()` on every set-derived list, already the project
norm at `repository_filesystem.py:34,63` and `github_collectors.py:147,224`:

```python
    found = sorted(set(found))                      # repository_filesystem.py:34
    "keys": sorted(payload.keys()) if api_success else [],   # github_collectors.py:147
```

Mandatory for D-10's four deviation lists — Phase 4 seals these records.

**Fail-closed default pattern** (`github_collectors.py:92-105`) — on any failure the observation
is built with every field explicitly falsified, never omitted:

```python
        observation = {
            "api_success": False,
            "api_status": "ERROR",
            "default_branch_discovery_success": False,
            "default_branch": None,
            ...
            "protected": False,
            "raw_summary": {"keys": []},
        }
```

This is the existing expression of "a failure record is fully populated, not truncated" — it
directly supports D-17 (report passes *and* failures) and D-11 (a distinct, explicit
`..._UNAVAILABLE` record rather than a missing field).

**Deliberate divergence — raising vs returning (D-05).** The existing engine raises on
governance conditions in three places:

```python
# src/hayes_verify/orchestration.py:10-11
    if request["applicability_state"] != "APPLICABLE":
        raise ValueError("Hayes Verify only accepts EMS-authorized APPLICABLE requests.")

# src/hayes_verify/evaluator_registry.py:51-53
        raise ValueError(f"Unregistered Wave 2D control: {control_id}")
        raise ValueError(f"Evaluator not implemented for control: {control_id}")
```

The launcher must **not** follow this. D-05 requires a returned governed dict so Phase 4 can
seal it. Record this as an intentional departure in the plan.

**Anti-analog — `_run_gh` (`src/hayes_verify/pilots/github_collectors.py:15-22`):**

```python
def _run_gh(args: list[str]) -> tuple[int, str, str]:
    cp = subprocess.run(
        ["gh", *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return cp.returncode, cp.stdout, cp.stderr
```

This is how every other GitHub-touching module in the repo reaches GitHub. The launcher has no
equivalent **by design** (D-01/D-02). The plan must state this explicitly so a reviewer does not
read the absence of `_run_gh` as an oversight. Note also `github_collectors.py:12`
(`_DEFAULT_BRANCH_CACHE`, mutable module global) — the launcher must have no mutable module
state either, or the "frozen constants" claim weakens.

**Transitive-import hazard, measured in this repo** (`src/hayes_verify/collectors.py:6`):

```python
from hayes_verify.provenance import build_provenance
```

`collectors.py` contains no `import subprocess`, yet its closure includes it solely because of
this line (`provenance.py:3` is `import subprocess`). This is the concrete D-14 hazard and is
the real-source anchor for `violator_transitive_first_party.py`.

---

### `schemas/aa4_governed_result.schema.json` (config, validation)

**Analog:** `schemas/aa4_release_approver_authority.schema.json` — **exact match**, the only
existing AA4 schema.

**Full convention block to mirror** (lines 1-21):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://hayes-verify.local/schemas/aa4_release_approver_authority.schema.json",
  "title": "AA4 release approver authority",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "artifact_id",
    "version",
    "status",
    "target",
    "operator",
    "reviewer",
    "separation_of_duty",
    "approval",
    "operational_effect"
  ],
  "properties": {
    "artifact_id": { "const": "EMS-AA4-RELEASE-APPROVER-AUTHORITY-1.0.0" },
    "version": { "const": "1.0.0" },
    "status": { "enum": ["PROPOSED_FOR_HUMAN_APPROVAL", "APPROVED_AND_PUBLISHED"] },
```

Conventions to copy, item by item:
- `$schema` draft 2020-12 (matches `Draft202012Validator` at `contracts.py:6`)
- `$id` host `https://hayes-verify.local/schemas/<filename>` — filename must equal the `$id` tail
- `title` in sentence case, prefixed `AA4 `
- `"type": "object"` + `"additionalProperties": false` at **every** object level (lines 6, 24, 35, 44)
- an explicit `required` array listing every property, one per line
- `{ "const": ... }` for frozen values, `{ "enum": [...] }` for closed vocabularies
- one-line `{ "type": "string" }` property bodies; two-space indent
- lowercase `snake_case` property names throughout

**Divergence to note:** the existing schema uses no `$defs`/`$ref` and no `allOf`/`if`/`then`.
RESEARCH.md's envelope introduces both. Both are valid draft-2020-12 and verified working
against `jsonschema` 4.26.0; the plan should record the divergence as a DRY choice for the
four-module shared envelope (D-15), or inline the two `$defs` for strict visual parity.

**Do not copy the `target` object** (lines 22-32). It carries `OscarMackJr/bluto` and
`immutable_repository_revision` — Phase 2's frozen tuple (RESEARCH.md Pitfall 6). Only
`"repository_registry_identity": { "const": "REPO-001" }` (line 27) is in Phase 1's frozen set,
and it lives in the module constants, not in the envelope schema.

---

### `tests/test_aa4_github_app_launcher.py` (test, behavioural)

**Analog:** `tests/test_pilot_semantics.py` — **exact match** (private builder helpers +
`parametrize` + assertions on a named state string).

**Header pattern** (`tests/test_pilot_semantics.py:1-10`):

```python
import json

import pytest

from hayes_verify.contracts import ContractBundle
from hayes_verify.pilots.github_evaluators import (
    evaluate_branch_protection,
    evaluate_pr_review,
    evaluate_secret_scanning,
)
```

Note: **test files do not carry `from __future__ import annotations`.** Only 2 of 20 test files
have it (`test_github_api_invocation.py`, `test_default_branch_discovery.py`) [VERIFIED:
`grep -l`]. D-20's header rule is a *module* rule, satisfied by `src/`. Either is lint-clean;
matching the 18-file majority (omit it in tests) is the closer analog.

**Private fixture-builder pattern** (`tests/test_pilot_semantics.py:13-26`) — the direct model
for RESEARCH.md's `_state()` / `state_provider()` / `credential_provider()` stubs:

```python
def _request(control_id: str) -> dict:
    return {
        "contract_version": "1.0",
        "wave": "2D",
        "request_id": f"REQ-{control_id}",
        "control_id": control_id,
        "target_id": "REPO-001",
        ...
    }
```

Module-local, leading underscore, returns a plain dict literal, no mocking library. Keep helpers
**inside the test file** — there is no `conftest.py` in this repo and RESEARCH.md § Wave 0 Gaps
warns that adding one would apply globally to the untouched Wave 2D tests.

**Parametrize pattern** (`tests/test_pilot_semantics.py:53-60, 118-121`) — tuple-of-names form
for multi-arg, bare-string form for single-arg:

```python
@pytest.mark.parametrize(
    ("control_id", "evaluator"),
    [
        ("EMS-CTRL-009", evaluate_branch_protection),
        ("EMS-CTRL-010", evaluate_pr_review),
        ("EMS-CTRL-018", evaluate_secret_scanning),
    ],
)

@pytest.mark.parametrize(
    ("status", "expected"),
    [("enabled", "PASS"), ("disabled", "FAIL"), (None, "FAIL")],
)
```

Use this for `test_permission_deviation_classes`, `test_scope_refusals`, and
`test_all_failure_codes_block_identically`.

**Fail-closed assertion pattern** (`tests/test_pilot_semantics.py:61-73`) — the existing
"error input must never yield a pass" test, structurally identical to the D-11 / LAUNCH-06
requirements:

```python
def test_api_error_never_passes(control_id, evaluator):
    bundle = ContractBundle.discover()
    result = evaluator(...)
    bundle.validate_result(result)
    assert result["result_state"] != "PASS"
    assert result["promotion_state"] == "NOT_PROMOTED"
```

Note the idiom of **validating the record against its schema inside the behavioural test**
(`bundle.validate_result(result)` on line 71) before asserting on fields. Worth reproducing:
validate against `aa4_governed_result.schema.json` in the behavioural tests too, not only in
`test_aa4_governed_result_schema.py`.

**Exception-assertion pattern** (`tests/test_evaluator_registry.py:44,50`) — for the fixture
non-vacuity tests (`pytest.raises(AssertionError)`):

```python
    with pytest.raises(ValueError, match="not implemented"):
        registry.require_supported("EMS-CTRL-999")
```

The `match=` argument is the project's convention — prefer
`pytest.raises(AssertionError, match="disallowed imports")` over a bare `pytest.raises`, so a
violator rejected for the *wrong* reason still fails.

---

### `tests/test_aa4_governed_result_schema.py` (test, validation)

**Analog:** `tests/test_contracts.py` (partial — path/root idiom only) plus
`src/hayes_verify/contracts.py` (the validator call form). No existing **test** imports
`jsonschema`.

**Repo-root discovery from a test file** (`tests/test_contracts.py:16`):

```python
    root = Path(__file__).resolve().parents[1]
    payload = json.loads((root / "examples" / "evaluation_request.json").read_text())
```

`parents[1]` from `tests/`. (The `src/` form is `parents[2]` — `contracts.py:20`.)

**Validator call form — copy from src, not from a test** (`src/hayes_verify/contracts.py:6,22-27`):

```python
from jsonschema import Draft202012Validator

    def _load_schema(self, name: str) -> dict:
        return json.loads((self.schemas / name).read_text(encoding="utf-8-sig"))

    def validate_request(self, payload: dict) -> None:
        schema = self._load_schema("wave2d_evaluation_request.schema.json")
        Draft202012Validator(schema).validate(payload)
```

Two things to carry over:
1. `from jsonschema import Draft202012Validator` — bare-name import, not `import jsonschema`.
2. **`encoding="utf-8-sig"`** on every JSON `read_text`. This is consistent across
   `contracts.py:15,23`, `evaluator_registry.py:25`, and `repository_filesystem.py:55,78`.
   `test_contracts.py:17` omits the encoding — that is the outlier; follow `src/`.

**Divergence:** `ContractBundle` reads `contracts/schemas/`, a different directory from the root
`schemas/`. There is currently **no test validating anything in root `schemas/`**, so this test
is genuinely new — do not try to route it through `ContractBundle`.

---

### `tests/test_aa4_launcher_purity.py` (test, structural)

**Analog:** none for the mechanism. `tests/test_github_api_invocation.py` is the reference for
the *intent* (assert a negative) and is the file D-19 explicitly departs from — see
§ Shared Patterns → Negative-Assertion Idiom below. Build the analyser from RESEARCH.md
§ Pattern 5 (measured against this repo's real source).

**Two real call sites the analyser's `FORBIDDEN_CALLS` list must be able to see** — useful for
sanity-checking the analyser against production source:

```python
# src/hayes_verify/evaluator_registry.py:58 — the repo's only importlib.import_module
        module = importlib.import_module(binding.module_name)

# src/hayes_verify/evaluator_registry.py:25 — a real read_text call site
        self.document = json.loads(path.read_text(encoding="utf-8-sig"))
```

Note `read_text`/`write_text` are `Path` **methods**, not builtins — the analyser's
`getattr(node.func, "attr", None)` branch catches them; `pathlib` being outside the allowlist is
the primary defence.

---

### `tests/fixtures/aa4_purity/*.py` (test fixtures, analysis subjects)

**Analog:** none — `tests/` has no subdirectories and no `__init__.py`.

**Lint constraint is real and CI-enforced** [VERIFIED this session]:

```
.github/workflows/ci.yml:19    - run: ruff check src tests
```

CI lints `tests/` **repo-wide**, so `tests/fixtures/aa4_purity/` is in scope. A violator with an
unused `import socket` fails `F401`; an unsorted import block fails `I001`. Follow RESEARCH.md
Pitfall 8: make each violator *use* its forbidden import (`def _f(): return socket`) rather than
adding `# noqa`.

**Pre-existing repo-wide lint failure, reproduced this session:**

```
F401 [*] `pathlib.Path` imported but unused
 --> tests\test_repository_filesystem_registry_promotion.py:2:21
Found 1 error.
```

`ruff check src tests` exits non-zero **today**, before this phase adds anything. The file is
outside Phase 1's boundary and the preservation constraint forbids touching it. The plan's
verification step must be the scoped form:

```
python -m ruff check src/hayes_verify/aa4_github_app_launcher.py tests/test_aa4_*.py tests/fixtures/aa4_purity/
```

and must record the pre-existing finding explicitly (RESEARCH.md Pitfall 7, Assumption A7).

**`.gitignore` check:** excludes `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/`,
`dist/`, `build/`, `*.egg-info/`, `.env`, `.pytest-temp/`, `generated/`, `evidence/`. Nothing
under `tests/fixtures/` is ignored — the violator modules will be committed and linted, as
intended.

---

## Shared Patterns

### Negative-Assertion Idiom — and Phase 1's deliberate divergence
**Source:** `tests/test_github_api_invocation.py:15-41`
**Applies to:** `tests/test_aa4_launcher_purity.py` (as the pattern being **replaced**)

The project's one existing "prove this never happens" test:

```python
def test_run_gh_never_appends_repo(monkeypatch):
    captured = {}

    def fake_run(cmd, capture_output, text, check):
        captured["cmd"] = cmd
        ...
        return DummyCompleted()

    monkeypatch.setattr(subprocess, "run", fake_run)

    rc, out, err = github_collectors._run_gh(["api", "repos/OscarMackJr/bluto"])

    assert captured["cmd"] == ["gh", "api", "repos/OscarMackJr/bluto"]
    assert "--repo" not in captured["cmd"]
    assert captured["check"] is False
```

Three properties worth carrying forward: (a) a hand-rolled stub class (`DummyCompleted`,
lines 8-12) instead of `unittest.mock`; (b) a `captured` dict recording what actually happened;
(c) a **positive** assertion (`captured["cmd"] == [...]`) paired with the negative
(`"--repo" not in ...`) — the positive is what makes the negative non-vacuous. That pairing is
the same instinct as RESEARCH.md's two-sentinel design and the clean-control/violator pair.

**Divergence (D-19):** this idiom is unavailable to Phase 1. `monkeypatch.setattr(subprocess,
"run", ...)` requires a call site to patch; the launcher has none, and creating one would
contradict D-02. The plan must state that the substitution of an import-graph assertion for the
monkeypatch idiom is a deliberate strengthening, not an unfamiliarity with the existing pattern.

**Note:** `unittest.mock` / `MagicMock` appear **nowhere** in `tests/` — the codebase already
prefers plain stubs, which matches RESEARCH.md § Don't Hand-Roll.

### `from __future__ import annotations` header
**Source:** `src/hayes_verify/provenance.py:1`, and every other non-empty module in `src/`
**Applies to:** `src/hayes_verify/aa4_github_app_launcher.py` (required, D-20); the eight
fixture modules (required — the analyser expects `__future__` in the allowlist and the measured
violator outputs all show `tops=['__future__', ...]`); test files (optional — 18 of 20 omit it)

### `utf-8-sig` on every JSON read
**Source:** `src/hayes_verify/contracts.py:15,23`; `evaluator_registry.py:25`;
`repository_filesystem.py:55,78`
**Applies to:** `tests/test_aa4_governed_result_schema.py`

```python
json.loads(path.read_text(encoding="utf-8-sig"))
```

BOM-tolerant, five call sites, zero exceptions in `src/`. Never appears in the launcher itself —
it has no file I/O.

### Deterministic ordering on set-derived output
**Source:** `repository_filesystem.py:34,63`; `github_collectors.py:147,224`
**Applies to:** the launcher's four permission-deviation lists and the `repositories` comparison

```python
    found = sorted(set(found))
    "keys": sorted(payload.keys()) if api_success else [],
```

### Named verdict strings, never booleans, in records
**Source:** `repository_filesystem.py:110,151`; `github_collectors.py:126`
**Applies to:** the launcher's `state`, `checks[].verdict`

```python
        "result": "PASS" if passed else "FAIL",
        "result_state": "PASS" if passed else "FAIL",
        "api_status": "SUCCESS" if api_success else "ERROR",
```

Directly supports D-06's `READY_STATIC` / `BLOCKED` and D-17's `PASS` / `FAIL` — the project
already prefers a citable name over an inferred boolean.

### Lint / formatting envelope
**Source:** `pyproject.toml:29-30`, `.github/workflows/ci.yml:15,19`
**Applies to:** all new files

| Setting | Value |
|---|---|
| `[tool.ruff] line-length` | `100` (the only project override) |
| ruff target version | resolves to `3.11` — avoid PEP 695 `type` aliases and `class Foo[T]` |
| `requires-python` | `>=3.11` (CI pins `python-version: "3.12"`) |
| `[tool.pytest.ini_options]` | `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` — **do not modify** |
| CI lint command | `ruff check src tests` — repo-wide, currently red on a pre-existing `F401` |

---

## No Analog Found

The planner should use RESEARCH.md's measured patterns for these, and state in the plan that
they are new conventions rather than matches:

| File / construct | Role | Data Flow | Reason |
|---|---|---|---|
| `tests/test_aa4_launcher_purity.py` (AST import-closure analyser) | test (structural) | batch | No static-analysis test exists in this repo. Use RESEARCH.md § Pattern 5 verbatim — it was executed against five real `hayes_verify` modules and seven fixtures. |
| Two-sentinel canary + `logging.Logger.handle` interceptor | test (structural) | event-driven | `logging` appears nowhere in `src/` or `tests/`; `caplog`/`capfd`/`capsys` appear nowhere in `tests/`. No capture idiom exists to copy. |
| `tests/fixtures/aa4_purity/` (directory) | test fixture | — | `tests/` has 20 flat files, no subdirectories, no `__init__.py`, no `conftest.py`. First subdirectory in the suite. |
| `typing.Protocol` seams (×3) | type contract | — | Zero `Protocol` usages in the codebase. Use RESEARCH.md § Pattern 2 (keyword-only, no `@runtime_checkable`). |
| `typing.Final` frozen constants | config | — | Zero `Final` usages. The nearest existing constant is a *mutable* module dict (`repository_filesystem.py:66`). |
| Schema `$defs` / `$ref` / `allOf`-`if`-`then` | config | validation | The existing AA4 schema uses none of these; all are verified working under `jsonschema` 4.26.0. |

---

## Cross-Cutting Warnings for the Planner

1. **Do not let a plan task run `ruff check --fix src tests` or `ruff check src tests` as a
   gate.** The former silently rewrites protected Wave 2D-adjacent work; the latter is red today
   for an unrelated reason. Use the scoped command in § `tests/fixtures/aa4_purity/`.
2. **Do not add `tests/conftest.py`.** No conftest exists anywhere in the repo; one added at
   `tests/` applies globally to the 20 pre-existing test files.
3. **Do not add `tests/fixtures/__init__.py` or `tests/fixtures/aa4_purity/__init__.py`.** The
   analyser reads violators by path so they never execute (Pitfall 10); package-ifying them
   invites import and defeats that.
4. **Do not import `hayes_verify.provenance`** from the launcher — `collectors.py:6` is the
   measured proof of why (its closure gains `subprocess` from that one line).
5. **Do not copy `OscarMackJr/bluto` or `immutable_repository_revision`** from
   `schemas/aa4_release_approver_authority.schema.json:28-29` into this phase (Pitfall 6).
6. **Do not add a second dataclass.** `EvaluatorBinding` (`evaluator_registry.py:10`) is the
   codebase's only one, and D-01/D-20 keep the launcher on dicts.

---

## Metadata

**Analog search scope:** `src/hayes_verify/` (all 6 flat modules + `evaluator_families/` ×9 +
`pilots/` ×3), `tests/` (all 20 files), `schemas/` (all 8), `pyproject.toml`,
`.github/workflows/ci.yml`, `.gitignore`, `.claude/`
**Files scanned:** 47
**Files read in full or in targeted ranges:** 14
**Live verifications this session:** `ruff check src tests` (reproduced the pre-existing `F401`),
`CLAUDE.md` absence, `.claude/skills/` absence, `conftest.py` absence repo-wide,
`Protocol`/`Final`/`TypedDict` absence in `src/`, `__future__` header coverage in `src/` and `tests/`
**Pattern extraction date:** 2026-08-27
**Files modified by this agent:** this file only. No source file was read-modified, formatted,
cleaned, or staged.
