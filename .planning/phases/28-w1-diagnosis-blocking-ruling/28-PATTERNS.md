# Phase 28: W1 Diagnosis & Blocking Ruling - Pattern Map

**Mapped:** 2026-09-27
**Files analyzed:** 6 new/modified files (Wave 0 gaps from 28-RESEARCH.md § Wave 0 Gaps; no new
`src/hayes_verify/*.py` module is structurally required per research's own recommendation)
**Analogs found:** 6 / 6

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/test_demo1a_w1_diagnosis.py` (fixture-only reach + counterfactual-leg test) | test | transform (pure resolver call over a fixed EMS pin, in-memory counterfactual legs) | `tests/test_demo1a_applicability_resolution.py` (`_load_bearing_pair`, `EMS_ROOT` pattern) | exact |
| New test in `tests/test_demo1a_profile_records.py` (register-coverage assertion, DIAG-02) | test | CRUD-read (loads two committed JSON records, asserts containment) | `tests/test_demo1a_profile_records.py::test_every_ems_owned_gap_of_every_control_has_a_request_row` (same file, sibling test) | exact |
| `tests/test_demo1a_phase28_governance.py` (AST no-write sweep, DIAG-02) | test | transform (AST walk over declared source files) | `tests/test_aa4_launcher_purity.py` (`import_closure`, `assert_pure`, `FORBIDDEN_CALLS`) | exact |
| same file, prediction digest pin (DIAG-03) | test | transform (sha256 over canonical JSON bytes) | `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest` | exact |
| same file, commit-order test (DIAG-03/D28-09) | test | event-driven (git ancestry walk, positive/negative throwaway-repo control pair) | `tests/test_demo1a_profile_ancestry.py` (`test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported` / `test_commits_after_the_profile_ruling_are_not_reported`), composing `src/hayes_verify/demo1a_checkpoint_ancestry.py::pre_ruling_phase_artifact_commits` | exact |
| same file, checkpoint structural tests (DIAG-04) | test | request-response (text-structure assertions on a committed skeleton/ruled record) | `tests/test_demo1a_certification_gate_record.py` (skeleton/no-label/packet-fidelity family) + `27-CHECKPOINT-DEMO1B-GATE.md` / `27-REVIEW-PACKET.md` shape | exact |
| `docs/demo1a/DEMO_1A_W1_DIAGNOSIS.md` (or `docs/demo1b/`, per Claude's Discretion) — written path-table + chain-position record (DIAG-01/02) | config (written record, not code) | transform (renders measured facts into prose/table) | `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` (rendered-record shape); `.planning/research/v4.1/ARCHITECTURE.md` Part 1 (Path A-D table this corrects) | role-match |
| Prediction JSON + short prose record (DIAG-03) | model (committed data record) | batch (one-time, pre-registered, never edited) | `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json` (a derived-and-never-authored committed JSON record) + its regeneration test in `tests/test_demo1a_profile_records.py` | role-match |
| `28-REVIEW-PACKET.md` (DIAG-04) | config (checkpoint packet, agent-authored, rules on nothing) | request-response | `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` | exact |
| `28-CHECKPOINT-W1-GATE.md` (DIAG-04) | config (checkpoint record, orchestrator-only writes) | request-response | `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` | exact |

## Pattern Assignments

### `tests/test_demo1a_w1_diagnosis.py` (test, transform — resolver reach + counterfactual legs)

**Analog:** `tests/test_demo1a_applicability_resolution.py`

**Imports pattern** (`tests/test_demo1a_profile_records.py:33-49`, same shape applies):
```python
from __future__ import annotations

import collections
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_git_reader as reader
```

**EMS_ROOT pattern** (`tests/test_demo1a_applicability_resolution.py:53`, and identically
`tests/test_demo1a_profile_records.py:48-49`):
```python
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"
```
Every resolver call in the new test must use this exact pattern (`ems_commit=r.CONFIRMED_EMS_PIN,
ems_repository_root=EMS_ROOT`) — never name `../ems` as a literal string in a shell command (guard.py
denies it); this Python-level `Path` composition is what the codebase already uses instead.

**Core reach-test pattern, calling the resolver as-is** (`src/hayes_verify/
demo1a_applicability_resolution.py:911-`, called at
`tests/test_demo1a_applicability_resolution.py:295,313,1591`):
```python
from hayes_verify import demo1a_applicability_resolution as r

records = r.resolve_every_control(
    ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT
)
# or per-control:
r.resolve_control_applicability(
    "EMS-CTRL-009", ems_commit=r.CONFIRMED_EMS_PIN, ems_repository_root=EMS_ROOT,
    target_classification=None,
)
```
Assert the code, never only "position 4" (CLAUDE.md § Threat models): `record["code"] ==
r.EMS_NOT_APPLICABLE_RULE_ABSENT`.

**In-memory counterfactual-leg pattern (T-22-23 shape), the mechanism D28-02's two legs must use**
(`tests/test_demo1a_applicability_resolution.py:1101-1123`, `_load_bearing_pair`):
```python
def _load_bearing_pair(
    monkeypatch: pytest.MonkeyPatch,
    predicate_name: str,
    *,
    entry: dict,
    document: dict,
    replacement: Callable[..., bool] = _always_passes,
    target_classification: dict[str, str] = _SYN_WHEN,
) -> tuple[str | None, str | None]:
    """The real `applicability_refusal` answer for `entry`/`document`, then the same call with the
    named check predicate neutralised in memory (monkeypatched to always pass) -- never an edit to
    a committed file (T-22-23)."""
    real = r.applicability_refusal(
        entry, document=document, target_classification=dict(target_classification)
    )
    monkeypatch.setattr(r, predicate_name, replacement, raising=True)
    neutralised = r.applicability_refusal(
        entry, document=document, target_classification=dict(target_classification)
    )
    return real, neutralised
```
For DIAG-01's Leg 2 (a *value* mutation, not a predicate monkeypatch), the research's own verified
shape (28-RESEARCH.md § Code Examples) is the one to copy instead — `copy.deepcopy` the admitted
document, mutate the copy's entry, call the pure `applicability_refusal(entry, document=...,
target_classification=...)` directly. **Never call `resolve_control_applicability` /
`resolve_every_control` for a mutated leg** — both always read git; only the pure `applicability_refusal`
call stays genuinely in-memory (Pitfall 4, 28-RESEARCH.md).

**The precedence-walk functions being measured, never edited** (`src/hayes_verify/
demo1a_applicability_resolution.py:802-856`):
```python
def _document_refusal(document: object) -> str | None:
    if not _document_readable(document):
        return EMS_SOURCE_DOCUMENT_UNREADABLE
    semantics_problems = ems_semantics_problems(document)
    if semantics_problems:
        return semantics_problems[0]
    return None


def _entry_refusal(
    entry: object, *, document: object, target_classification: dict[str, str] | None
) -> str | None:
    if not _control_entry_well_formed(entry):
        return EMS_CONTROL_ENTRY_MALFORMED
    if _control_id_shared(entry, document):
        return EMS_CONTROL_ENTRY_AMBIGUOUS
    if not _control_default_applicability_recognised(entry):
        return EMS_CONTROL_DEFAULT_APPLICABILITY_UNRECOGNISED
    if not _not_applicable_rule_present(entry):
        return EMS_NOT_APPLICABLE_RULE_ABSENT
    # ... positions 5-9, see src file lines 834-856
    return None
```
This is the exact function whose "position 4" this phase's test must assert by code
(`EMS_NOT_APPLICABLE_RULE_ABSENT`), not by paraphrase.

**Constants to import, never redefine:**
- `CONFIRMED_EMS_PIN` — `src/hayes_verify/demo1a_applicability_resolution.py:97`
- `CLASSIFICATION_KNOWN_TRUE` — `:110`
- `RECOGNISED_NOT_APPLICABLE_RULE_KIND` — `:128` (`"HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1"`,
  the D22-08 hypothetical rule shape Leg 2 injects)

---

### New test in `tests/test_demo1a_profile_records.py` (test, CRUD-read — register coverage, DIAG-02)

**Analog:** the sibling test in the same file, `test_every_ems_owned_gap_of_every_control_has_a_request_row`
(`tests/test_demo1a_profile_records.py:475-501`)

**Loader pattern already in this file, reuse as-is** (`tests/test_demo1a_profile_records.py:63-67`):
```python
def _load_record(path: str) -> dict:
    """A committed JSON record, read as bytes and parsed strictly (override 29)."""
    document = conditions.load_json_strictly((REPO_ROOT / path).read_bytes())
    assert isinstance(document, dict), path
    return document
```
`MAP_PATH` and `CANDIDATE_PATH` module constants (`:54-55`) are already defined; the new test
should use them, not new literals.

**Register-coverage assertion pattern** (28-RESEARCH.md § Code Examples, modelled on this file's
own `conditions.ems_authority_request_rows` usage at `:481,486-488`):
```python
from hayes_verify import demo1a_profile_conditions as conditions

committed_map = _load_record(MAP_PATH)
candidate = _load_record(CANDIDATE_PATH)
rows = list(conditions.ems_authority_request_rows(committed_map, candidate))
applic_ids = {row["control"] for row in rows if row["request_id"] == "EMSREQ-APPLIC-RULES"}
profiled_ids = {c["control_id"] for c in _approved_profile()["controls"]}
assert profiled_ids <= applic_ids  # measured true: missing == set()
```
Each register row uses the key `"control"`, not `"control_id"` (measured this session, worth
getting right on the first pass — see `tests/test_demo1a_profile_records.py:341-342` for the same
key usage in the existing test's own `_register_row_problems` helper).

---

### `tests/test_demo1a_phase28_governance.py` (test, transform — AST no-write sweep, DIAG-02/D28-06)

**Analog:** `tests/test_aa4_launcher_purity.py`

**Imports pattern** (`tests/test_aa4_launcher_purity.py:27-44`):
```python
import ast
import importlib.util
import json
import logging
import os
import sys
import uuid
from pathlib import Path

import pytest
```

**Forbidden-call frozenset pattern, adapt to a write/subprocess-verb set** (`tests/
test_aa4_launcher_purity.py:50-63`):
```python
ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
FORBIDDEN_CALLS = frozenset(
    {
        "__import__", "import_module", "eval", "exec", "compile",
        "open", "print", "input", "breakpoint",
    }
)
```
D28-06's own version needs `open`, `write_text`, `write_bytes`, and any `subprocess.run`/
`subprocess.Popen`-shaped call whose argv contains a git verb outside `demo1a_git_reader.
ALLOWED_GIT_VERBS`'s read-only set (`{cat-file, rev-parse, for-each-ref, merge-base}`,
`src/hayes_verify/demo1a_git_reader.py:56-102` per research citation) — mirror this file's own
`ast.Call` shape, not a bespoke regex/grep gate (the exact failure mode T-1-19 names and CLAUDE.md
warns against).

**The AST-walk mechanism itself, copy the shape** (`tests/test_aa4_launcher_purity.py:104-141`):
```python
def import_closure(source: Path, module_name: str) -> tuple[set[str], list[tuple[str, str]]]:
    ...
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            ...
        elif isinstance(node, ast.Call):
            fn = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            if fn in FORBIDDEN_CALLS:
                dynamic.append((name, fn))
    return tops, dynamic


def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```
D28-06's test does not need the full import-allowlist half (this phase's new files legitimately
import much more than `__future__`/`typing`) — only the `ast.Call` forbidden-call-site half is the
relevant piece to copy; scope it to a **declared frozenset of phase-owned paths**, mirroring
`PHASE_FILES_OWNED` (`tests/test_aa4_launcher_purity.py:303-318`) rather than a glob.

**Non-vacuity pattern — the gate must reject a synthetic positive control** (`tests/
test_aa4_launcher_purity.py:154-173`):
```python
@pytest.mark.parametrize(("fixture_name", "expected_match"), [...])
def test_purity_assertion_rejects_known_violation(fixture_name, expected_match):
    with pytest.raises(AssertionError, match=expected_match):
        assert_pure(FIXTURES / f"{fixture_name}.py", f"fixtures.{fixture_name}")
```
D28-06's own test needs at minimum one positive control (a fixture or in-memory synthetic source
string containing `open(..., "w")` or a forbidden git verb) proving the gate actually fires, and one
negative control (the real in-memory counterfactual legs, T-22-23 style, which mutate only a
`copy.deepcopy`'d document) proving the gate does not fire on the legitimate mechanism.

---

### `tests/test_demo1a_phase28_governance.py` (test, transform — prediction digest pin, DIAG-03/D28-08)

**Analog:** `tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest`

**Digest-pin pattern** (`tests/test_demo1a_certification_gate_record.py:1539-1544`):
```python
computed = hashlib.sha256(contracts.canonical_json_bytes(output) + b"\n").hexdigest()
assert replay["output_sha256"] == computed
...
golden = json.loads((REPO_ROOT / scenario["golden_path"]).read_bytes().decode("utf-8"))
assert scenario["golden_canonical_sha256"] == contracts.document_sha256(golden)
```
Copy `contracts.canonical_json_bytes` / `contracts.document_sha256` from `src/hayes_verify/
demo1a_contracts.py` (already imported throughout `tests/test_demo1a_profile_records.py:43` as
`contracts`) — never hand-roll canonicalization or hashing. The prediction JSON's own sha256 pin
should read the committed prediction file's bytes and assert the stored digest equals the freshly
computed one, exactly this shape.

---

### `tests/test_demo1a_phase28_governance.py` (test, event-driven — commit-order test, DIAG-03/D28-09)

**Analog:** `tests/test_demo1a_profile_ancestry.py` (positive/negative throwaway-repo pair),
composing `src/hayes_verify/demo1a_checkpoint_ancestry.py::pre_ruling_phase_artifact_commits`

**The generic, caller-supplied ancestry function to compose (never re-derive)**
(`src/hayes_verify/demo1a_checkpoint_ancestry.py:202-275`):
```python
def pre_ruling_phase_artifact_commits(
    *,
    repository_root: Path,
    base_commit: str,
    ruling_commit: str,
    head_commit: str,
    pinned_paths: frozenset[str] = PHASE_TWENTY_AND_TWENTY_ONE_DEMO1A_PATHS,
) -> tuple[dict, ...]:
    """Walk from `head_commit` back to `base_commit` through commit parents, reporting every
    commit that is not a descendant of `ruling_commit` and whose first-parent diff touches a
    Phase 22-27 path... Raises `AncestryPreconditionError` unless `base_commit` is an ancestor of
    `ruling_commit` and `ruling_commit` is an ancestor of `head_commit`."""
```
D28-09's test composes this with `ruling_commit` bound to **the prediction's own commit** (not the
Phase 23 profile ruling) and a **new**, explicitly named path-pattern constant for "transport/live
module path" (e.g. `TRANSPORT_LIVE_MODULE_PATH_PATTERNS`), following exactly the composition
`demo1a_profile_ancestry.py` already performs over this same function.

**Throwaway-repo history-building helpers to reuse, never re-derive**
(`tests/test_demo1a_profile_ancestry.py:34,86-125`):
```python
from test_demo1a_profile_consumption_gate import _commit_files_in_throwaway, _init_throwaway

def _history(
    tmp_path: Path, *, before: tuple[str, ...], after: tuple[str, ...]
) -> tuple[Path, dict[str, str]]:
    """B -> X -> R -> Y in a throwaway repository: X adds `before` (absent when empty), R adds a
    synthetic ruling record, Y adds `after`."""
    repo = _init_throwaway(tmp_path, "throwaway")
    ...
```

**Positive/negative control pair to mirror exactly, substituting "prediction commit" for "profile
ruling" and "transport/live module path" for "Phase 24 directory"**
(`tests/test_demo1a_profile_ancestry.py:133-150`):
```python
def test_a_phase_24_directory_commit_before_the_profile_ruling_is_reported(
    tmp_path: Path,
) -> None:
    """B -> X -> R -> Y, X adding a Phase 24 directory path: exactly X is reported, naming that
    one path."""
    repo, commits = _history(tmp_path, before=(_PHASE_TWENTY_FOUR_PATH,), after=())
    assert _walk(repo, commits) == (
        {"commit": commits["before"], "paths": (_PHASE_TWENTY_FOUR_PATH,)},
    )


def test_commits_after_the_profile_ruling_are_not_reported(tmp_path: Path) -> None:
    """B -> R -> Y, Y adding the same Phase 24 path and a new `demo1a_` path after the ruling:
    nothing is reported."""
    repo, commits = _history(
        tmp_path, before=(), after=(_PHASE_TWENTY_FOUR_PATH, _NEW_DEMO1A_PATH)
    )
    assert _walk(repo, commits) == ()
```
No git write verb is spelled directly in this file — everything routes through `_init_throwaway`/
`_commit_files_in_throwaway`, which themselves refuse to touch this repository's own root (see that
module's docstring). D28-09's test must hold vacuously today (no transport/live path exists yet) and
its negative control is what proves the mechanism, not the vacuous pass.

---

### `28-REVIEW-PACKET.md` + `28-CHECKPOINT-W1-GATE.md` (config, request-response — checkpoint packet/record, DIAG-04)

**Analogs:** `.planning/phases/27-certification-the-closing-review-gate/27-REVIEW-PACKET.md` and
`27-CHECKPOINT-DEMO1B-GATE.md`

**Packet header pattern — "prepared by an agent, rules on nothing"** (`27-REVIEW-PACKET.md:1-16`):
```
**Prepared by an agent. It rules on nothing.** This is Phase 27's review packet for the DEMO-1B
closing review gate: every decision the developer must rule on...
...
**No option label carries a recommendation.** Every option is yours to choose; none is preferred,
suggested or defaulted.
...
**The gate is reached, not performed, until the developer rules.** This checkpoint carries
gate="blocking" and is never auto-approved: not by workflow.auto_advance, not by
workflow._auto_chain_active, not by workflow.human_verify_mode, and not by the standing unattended
ruling (2026-09-17: run continuously, stop only at blocking gates), which stops at this gate.
```
Phase 28's packet needs the equivalent for its two items (transport go/no-go; per-control
pass-criterion authority), each with concrete, measured-consequence options and no recommendation
label (D28-11), asked and recorded independently (D28-12).

**Per-item "Questions as they will be asked" shape** (`27-REVIEW-PACKET.md:31-38`, one item shown):
```
### CERT

**Header:** Cert package

**Question:** Do you accept the DEMO-1A certification package (...)? ... (27-REVIEW-PACKET.md § CERT)

- Accept as build record -- Accepted as a record of the verified DEMO-1A build; not a compliance
  claim about any target.
- Reject -- Recorded verbatim; say why in the notes. Every other item is still asked (D27-03, D27-04).
```
This is the pattern for each of D28-04's two gate items: a short header (`test_every_header_is_at_most_
twelve_characters` per 28-RESEARCH.md's cited structural test family enforces a length cap — check
this pin before writing headers).

**Checkpoint-record skeleton pattern — "written by an agent; every unasked or unruled field is
unruled on purpose"** (`27-CHECKPOINT-DEMO1B-GATE.md:1-16,56-68`):
```
**Written by an agent; every unasked or unruled field is unruled on purpose.** Every field below
reading `NOT YET ASKED` or `NOT YET RULED` was left that way deliberately by the executor that
wrote this skeleton. Nothing here is a developer ruling, an approval, a rejection, an inference or
a default...

## CERT — Acceptance of the DEMO-1A certification package

**Presented in:** 27-REVIEW-PACKET.md § CERT

**Question as asked:** [verbatim, or NOT YET ASKED]

**Options offered, in order:** [verbatim, or NOT YET ASKED]

### Developer Ruling

**Option selected (verbatim):** [verbatim, or NOT YET RULED]
**Free-text notes (verbatim):** [verbatim, or NOT YET RULED]
**Provenance:** [naming the orchestrator's own AskUserQuestion, explicitly "not relayed through
any subagent"]
```
D28-13's own record needs exactly two items in this shape (transport go/no-go; pass-criterion
authority), each independent (D28-12), and the file's own header block must restate: never
auto-approved by `workflow.auto_advance`/`workflow._auto_chain_active`/`workflow.human_verify_mode`
and not by D28-14 either (28-CONTEXT.md § D28-13 explicitly names this last point, which Phase 27's
own text does not need to say since no unattended-run ruling covered Phase 27 the same way).

**Structural test family to mirror, scoped to Phase 28's two items** (named in
28-RESEARCH.md § Checkpoint-Record Machinery Precedent, sourced from
`tests/test_demo1a_certification_gate_record.py`):
`test_the_phase_twenty_one_parser_reads_exactly_the_unruled_items_as_not_yet_ruled`,
`test_no_option_label_carries_a_recommendation`, `test_every_header_is_at_most_twelve_characters`,
`test_the_packet_fidelity_check_fires_on_a_dropped_or_altered_row`.

---

### `docs/demo1a/DEMO_1A_W1_DIAGNOSIS.md` (config/written-record, transform — DIAG-01/02)

**Analog:** `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md`, rendered and proven equal to its
regeneration by `tests/test_demo1a_profile_records.py::test_the_ems_request_register_equals_its_regeneration`
(`:466-472`):
```python
def test_the_ems_request_register_equals_its_regeneration() -> None:
    """D23-20, T-23-20: the committed register is the rendering of the committed map and
    candidate."""
    committed_map = _load_record(MAP_PATH)
    candidate = _load_record(CANDIDATE_PATH)
    rendered = conditions.ems_authority_requests_markdown(committed_map, candidate)
    assert _committed_text(REQUESTS_PATH) == rendered
```
Since 28-RESEARCH.md's own "Don't Hand-Roll" table recommends **zero new `src/hayes_verify/*.py`
modules** for this phase (avoiding the `test_demo1a_phase_governance.py` module-count-pin bump), the
diagnosis record most likely will **not** have a pure-rendering-function counterpart the way this
analog does — it can be written prose/tables directly, provided every prose claim cites the specific
named test that proves it (CLAUDE.md § Threat models), exactly the discipline this analog's own test
demonstrates for a different record. If a rendering function does end up needed, this
`rendered == committed_text` equality-to-regeneration pattern is the one to copy.

---

### Prediction JSON + prose record (model, batch — DIAG-03)

**Analog:** `docs/demo1a/DEMO_1A_PROFILE_CANDIDATE.json`, "derived and never authored" (override 32,
`tests/test_demo1a_profile_records.py:1-31` module docstring), proven equal to its regeneration
(`:155-165`):
```python
def test_the_committed_candidate_equals_its_regeneration_from_the_committed_map() -> None:
    """PROFILE-02, T-23-20: the committed candidate is `candidate_record` of the committed map,
    and it binds that map by digest."""
    committed_map = _load_record(MAP_PATH)
    committed = _load_record(CANDIDATE_PATH)
    assert _canonical(conditions.candidate_record(committed_map)) == committed
    assert committed["record_kind"] == conditions.CANDIDATE_RECORD_KIND
    assert committed["condition_map_sha256"] == contracts.document_sha256(committed_map)
```
The prediction JSON should carry an analogous `record_kind` field and, per D28-08, a self-referential
sha256 pin asserted by a named test (see the digest-pin pattern above). Per D28-07, its shape needs
both a per-control section (21 entries: predicted terminal state, reason code, refusal position) and
a run-level section (`per_state_counts`, expected exit code, falsification conditions) — model the
per-control section's shape on `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`'s own
per-control entries, and the run-level section on `tests/fixtures/demo1a/golden/
phase26-fixture-repository-run/package.json`'s `per_state_counts` field.

## Shared Patterns

### `../ems` access — always through the git-reader, never a literal path in a command
**Source:** `tests/test_demo1a_applicability_resolution.py:53`, `tests/test_demo1a_profile_records.py:48-49`
```python
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
EMS_ROOT: Final[Path] = REPO_ROOT.parent / "ems"
```
**Apply to:** every new test file this phase adds. guard.py denies any *command string* naming
`../ems`; this `Path`-composition pattern is how every existing DEMO-1A test reaches the sibling
repository without ever spelling the literal path in a shell invocation.

### In-memory counterfactual neutralisation (T-22-23) — never a write, not even to `tmp_path`
**Source:** `tests/test_demo1a_applicability_resolution.py:1101-1123` (`_load_bearing_pair`) and
28-RESEARCH.md's own verified Leg 2 code example (`copy.deepcopy` + direct `applicability_refusal`
call).
**Apply to:** both of D28-02's legs and D28-05's Path B counterfactual. D28-02's own wording
("neither writes any EMS file") is stricter than `test_a_synthetic_rule_reaches_not_applicable`'s
existing `tmp_path` throwaway-git-repo pattern — that pattern is not `../ems` but is still a write,
and is the wrong one to copy here (Pitfall 4, 28-RESEARCH.md).

### AST-based structural gates over regex/grep gates
**Source:** `tests/test_aa4_launcher_purity.py:50-151` (`import_closure`, `assert_pure`,
`FORBIDDEN_CALLS`)
**Apply to:** D28-06's no-write sweep. CLAUDE.md's own governing incident (T-1-19, a described-but-
never-built grep gate) is the explicit reason a bespoke regex/grep gate must not be substituted here.

### Raise, never assert, for load-bearing preconditions; every pin has a negative control
**Source:** `src/hayes_verify/demo1a_checkpoint_ancestry.py:173-176` (`AncestryPreconditionError`)
and `src/hayes_verify/demo1a_applicability_resolution.py:883-908` (`_require_valid_target_classification`)
**Apply to:** any new module-level function this phase adds (the research's recommendation is zero,
but if the commit-order path-pattern constant needs an importable home, this precondition-raising
discipline applies to it).

### Checkpoint-record discipline — orchestrator-only writes, never agent-authored, never auto-approved
**Source:** `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`
§ header (lines 1-46); CLAUDE.md § Human checkpoints
**Apply to:** `28-CHECKPOINT-W1-GATE.md`. The executor that reaches the checkpoint task halts and
returns; it does not call `AskUserQuestion` and does not write to that file (Pitfall 5,
28-RESEARCH.md).

### Committed-record-equals-its-regeneration
**Source:** `tests/test_demo1a_profile_records.py:138-165` (map and candidate regeneration tests)
**Apply to:** the prediction JSON (D28-10: committed once, digest-pinned, never edited — a changed
prediction is a new, separately committed record).

## No Analog Found

None. Every file this phase's Wave 0 gaps name has a strong, directly-citable analog already in this
repository — consistent with 28-RESEARCH.md's own framing that this phase writes tests and records
against already-shipped code, not new functionality.

## Metadata

**Analog search scope:** `tests/test_aa4_launcher_purity.py`, `src/hayes_verify/
demo1a_checkpoint_ancestry.py`, `src/hayes_verify/demo1a_applicability_resolution.py`, `src/hayes_verify/
demo1a_profile_approval_gate.py`, `tests/test_demo1a_certification_gate_record.py` (targeted ranges),
`tests/test_demo1a_applicability_resolution.py` (targeted ranges), `tests/test_demo1a_profile_records.py`
(full), `tests/test_demo1a_profile_ancestry.py` (targeted range), `.planning/phases/
27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` and `27-REVIEW-PACKET.md`
(full).
**Files scanned:** 9 (read in full or via targeted non-overlapping ranges).
**Pattern extraction date:** 2026-09-27.
