# Phase 8: Identity Preservation & Non-Substitution - Pattern Map

**Mapped:** 2026-09-01
**Files analyzed:** 13 (2 new, 11 touched)
**Analogs found:** 13 / 13 (one gap explicitly flagged: no throwaway-git-repo-under-`tmp_path`
precedent exists anywhere in this codebase for D8-17 — see § No Analog Found)

This phase (per RESEARCH.md's own § Summary) is a pure extension of Phase 7's shipped patterns:
every mechanism it needs already exists in `src/hayes_verify/stream_*.py` or
`tests/test_stream_*.py`, with one exception (the AST no-arithmetic gate, D8-08/A1) that has no
arithmetic-specific precedent but does have two AST-walker shape precedents. All line numbers below
were read directly this session (2026-09-01) from the current tree state, not copied from
RESEARCH.md — a handful differ by a few lines from RESEARCH.md's own citations (files have moved
slightly since that document was written); treat the numbers in this file as current.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/stream_identity_authority.py` (NEW) | pure decision module | transform (claim → verdict) | `src/hayes_verify/stream_adapter_aa4.py` (pure module shape) + `stream_portfolio_reader.py` (`PortfolioStreamSetError` classification discipline) | role-match — no existing module is a "claim predicate"; shape is a pure sibling adapter |
| `src/hayes_verify/stream_adapter_aa4.py` (touched: `IDENTITY_SOURCES`-shaped constant + `identity` field) | pure adapter | transform (transcribe, never derive) | itself — `RECORDED_STATE_SOURCES` (:150-162) + `_walk_dotted_field` (:165-174) | exact — self-extension of a shipped shape |
| `src/hayes_verify/stream_adapter_ruby.py` (touched: same, plus its own 3-entry identity set) | pure adapter | transform | `stream_adapter_aa4.py`'s `RECORDED_STATE_SOURCES` shape, reapplied at `stream_adapter_ruby.py:199-203` | exact |
| `src/hayes_verify/stream_adapter_cpp3.py` (touched: CR-01 repair at `:473` + identity constant) | pure adapter | transform | `stream_adapter_ruby.py`'s required-evidence-key derivation (the fix pattern: derive from the record, never assume a literal) | exact |
| `src/hayes_verify/stream_portfolio_reader.py` (touched: D8-09 provenance check + new sibling exception) | composition root / reader (impure) | request-response | itself — `PortfolioStreamSetError` (:57-65) and its raise-vs-classify docstring | exact — self-extension |
| `schemas/stream_portfolio_envelope.schema.json` (touched: `identity` `$def`, `1.0.0`→`1.1.0`) | schema/config | validation | itself — `anchor_status` / `cross_stream_assertion` `$defs` (:99-121, :150-160) | exact — self-extension |
| `tests/test_stream_identity_authority.py` (NEW) | test | unit, no git/provider needed | `tests/test_stream_adapters_purity.py` (purity-gate shape) + `tests/test_aa4_launcher_purity.py` (`assert_pure`/`import_closure` source) | role-match |
| `tests/test_stream_adapter_aa4.py` (touched: identity-map tests, D8-03 re-read gate) | test | integration, real git objects | `tests/test_stream_portfolio_reader.py::test_the_carried_payload_reproduces_the_pinned_object_bytes` / `::test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization` (:208-249) | exact |
| `tests/test_stream_adapter_ruby.py` (touched: same, plus D8-12 live-failing-input test) | test | integration | same as above, plus `::test_the_aa4_claim_is_both_carried_verbatim_and_flagged` (:288-300) | exact |
| `tests/test_stream_adapter_cpp3.py` (touched: CR-01 regression extension) | test | integration | itself — `test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges` (:443-459) | exact — self-extension |
| `tests/test_stream_portfolio_reader.py` (touched: D8-06/07/08/09 collapse controls, D8-14/15/17 mutation proof) | test | integration, real git objects | itself (cardinality/hash-identity sections) + `tests/test_stream_adapter_aa4.py::test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked` (D8-07's conflating-variant precedent) + `tests/test_stream_phase_governance.py`'s two AST-walkers and its non-vacuity-control shape | exact / role-match (AST arithmetic gate has no exact precedent — see § No Analog Found) |
| `tests/test_stream_portfolio_envelope_schema.py` (touched: `schema_version` 1.1.0, `identity` negative controls) | test | schema validation | itself — `test_a_citation_with_an_unknown_field_is_rejected` (:150-154) | exact — self-extension |

## Pattern Assignments

### `src/hayes_verify/stream_identity_authority.py` (NEW, pure module, transform)

**Analog:** `src/hayes_verify/stream_adapter_aa4.py` (pure-module shape) + `stream_portfolio_reader.py:57-65` (raise-vs-classify discipline for D8-11's declared-vs-derived divergence)

**Purity contract docstring pattern** (`stream_adapter_aa4.py:1-42`, condensed):
```python
"""The AA4 stream adapter: a pure, capability-free decision module producing one portfolio
envelope (D7-09).

This module's transitive import closure is exactly `{__future__, typing}`, provable by
`assert_pure` verbatim -- the continuous, always-run form of that same claim is
`tests/test_stream_adapters_purity.py::test_stream_adapter_aa4_import_closure_is_allowlisted`...

The purity claim rests on the zero-argument seam contract *together with* the import closure,
never on the import closure alone... No seam declared here accepts anything beyond `self`.
"""

from __future__ import annotations

from typing import Any, Final, NamedTuple, Protocol
```
`stream_identity_authority.py` should open with the same shape: state the import-closure claim,
name the exact test that proves it continuously (a new
`test_stream_identity_authority_import_closure_is_allowlisted` in
`tests/test_stream_identity_authority.py`), and — per D8-13 — the predicate needs **no** injected
seam at all (it is testable "without git, a provider, or the object store"), so its public function
takes the claim + envelope(s) as plain arguments, never a `Protocol` seam.

**D-05 classify-vs-raise pattern, reused for D8-11's divergence** (`stream_portfolio_reader.py:57-65`):
```python
class PortfolioStreamSetError(RuntimeError):
    """Raised, never swallowed, when the manifest or the adapter registry cannot produce exactly
    three envelopes.

    This is the same deliberate exception to D-05 that `UnsupportedGitVerbError` is: a structural
    programming error at a capability boundary, not a governance condition. An unresolvable
    *stream* is a governance condition and must appear as a BLOCKED envelope from its own adapter;
    a *missing stream* is neither, and D7-19 requires it to fail here regardless of cause.
    """
```
D8-10's predicate is the opposite case from `PortfolioStreamSetError`: a claim citing the wrong
stream's authority **is** a governance condition (it is about data, an envelope's `stream_id` vs a
claim's declared authority), so the predicate must return a typed verdict (fail/pass with a reason),
never raise — this is D-05's normal classify-not-raise branch, not the capability-boundary
exception branch `PortfolioStreamSetError` and `UnsupportedGitVerbError` occupy. Cite
`stream_portfolio_reader.py`'s own docstring (lines above) rather than restating the reasoning, per
CONTEXT.md's § Reusable Assets instruction.

**D6-02→D7-01 derive/pin/fail-on-divergence discipline, the shape D8-11 applies to authority
binding** — closest shipped instance is CPP3's citation-set divergence check
(`stream_adapter_cpp3.py:464-483`, excerpted in full under that file's own section below): derive
one value from the record, compare it against a pinned/declared value, fail closed on any
difference. D8-11's predicate does the same shape at claim level: derive an authority stream from
the cited envelope's `stream_id` + D7-07 reason-code namespace, compare against the claim's declared
authority stream, fail on divergence.

**Reason-code namespace derivation the predicate must reuse, never reinvent**
(`tests/test_stream_portfolio_reader.py:158-171`):
```python
def test_the_reason_vocabularies_do_not_overlap_across_streams():
    """D7-07's namespace separation: a Ruby code appearing in an AA4 envelope becomes detectable
    by pattern rather than by inspection."""
    aa4_codes = set(aa4_module.PRIMARY_REASON_PRECEDENCE)
    ruby_codes = set(ruby_module.PRIMARY_REASON_PRECEDENCE)
    cpp3_codes = set(cpp3_module.PRIMARY_REASON_PRECEDENCE)

    assert aa4_codes.isdisjoint(ruby_codes)
    assert aa4_codes.isdisjoint(cpp3_codes)
    assert ruby_codes.isdisjoint(cpp3_codes)

    assert all(code.startswith("PORT_AA4_") for code in aa4_codes)
    assert all(code.startswith("PORT_RB_") for code in ruby_codes)
    assert all(code.startswith("PORT_CPP3_") for code in cpp3_codes)
```
The predicate's "derive an authority stream from the envelope's reason-code namespace" half (D8-11)
is exactly the `PORT_AA4_` / `PORT_RB_` / `PORT_CPP3_` prefix mapping this test already asserts is
disjoint and total — reuse the prefix table, do not build a second one.

---

### `src/hayes_verify/stream_adapter_{aa4,ruby,cpp3}.py` (touched: per-stream identity map, D8-02/D8-05)

**Analog:** `src/hayes_verify/stream_adapter_aa4.py:145-174` (the exact shipped shape RESEARCH.md
also names)

**The constant shape to copy (verbatim precedent):**
```python
# src/hayes_verify/stream_adapter_aa4.py:150-162
RECORDED_STATE_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("schemas/aa4_one_run_authorization.json", "status"),
    ("schemas/aa4_one_run_authorization.json", "consumed"),
    (
        "schemas/aa4_d8_closure_record.json",
        "authorization_ledger.pinned_counters.executions",
    ),
    ("schemas/aa4_d8_closure_record.json", "record_kind"),
    (
        "schemas/aa4_d8_closure_record.json",
        "gap_dispositions.sealed_blocked_record_persistence.disposition",
    ),
)
```
D8-02's identity map is this same shape with a **label** (target/authorization/reviewer/evidence/
certification) attached per pair — e.g. `IDENTITY_SOURCES: Final[tuple[tuple[str, str, str], ...]]`
of `(label, artifact_path, field_path)`, or a label-keyed `dict[str, tuple[str, str]]`; module/key
naming is explicitly the planner's discretion per CONTEXT.md.

**The two-state walker to extend to three states** (`stream_adapter_aa4.py:165-174`):
```python
def _walk_dotted_field(parsed: dict, field_path: str) -> tuple[Any, bool]:
    """Walk `field_path` (dot-separated) through `parsed`. Returns `(value, present)` -- `present`
    is decided by key membership, never by truthiness, so a legitimately falsy value (`False`,
    `0`, `""`) is never misclassified as absent."""
    current: Any = parsed
    for part in field_path.split("."):
        if not isinstance(current, dict) or part not in current:
            return None, False
        current = current[part]
    return current, True
```
RESEARCH.md's own Code Examples section already sketches D8-05's three-state wrapper over this
exact return — reuse `_walk_dotted_field` unchanged and add a thin classifier on top, one per
adapter (each adapter file currently carries its own identical copy of this function — confirmed by
grep; there is no shared helper module today, so the new classifier follows the same per-file
duplication convention rather than introducing a new shared import).

**Where each adapter's own field-path bindings live (identity map content, not shape — A2 in
RESEARCH.md, deliberately left to the planner/executor):**
- AA4: `schemas/aa4_one_run_authorization.json`, `schemas/aa4_d8_closure_record.json` — parsed and
  transcribed at `stream_adapter_aa4.py:256-289`.
- Ruby: `RECORDED_STATE_SOURCES` at `stream_adapter_ruby.py:199-203`, and its own cross-stream
  assertion source at `stream_adapter_ruby.py:209-211` (see the Ruby-specific section below).
- CPP3: see the CR-01 section below — the record's own field derivation at `stream_adapter_cpp3.py:
  464-483` is the closest in-file precedent for deriving rather than assuming a field.

**Docstring precedent for stating the non-curation rule** (`stream_adapter_aa4.py:24-32`):
```python
**ADAPT-03's proving discipline, stated once so it need not be re-argued at each call site.** Five
named `(artifact_path, field_path)` pairs are transcribed verbatim from the AA4 records the
provider hands this module through the snapshot -- never recomputed, never compared to one
another, never internally validated for consistency (D7-13).
```
Reuse this framing (not the literal text) when documenting the new `IDENTITY_SOURCES` constant on
each adapter — D8-05's `DECLARED_NULL`/`NOT_DECLARED` states must be documented with the same
"this adapter forms no view about the value" discipline the existing constant's comment already
states at `stream_adapter_aa4.py:145-149` and `stream_adapter_ruby.py:195-198`.

---

### `src/hayes_verify/stream_adapter_cpp3.py` (touched: CR-01 repair at `:473`, D8-01)

**Analog:** the shipped defect site itself is its own best analog for the repair shape — compare it
against `required_evidence_commits`' own derivation two lines above it in the same block.

**The defect, read directly this session** (`stream_adapter_cpp3.py:469-483`):
```python
if isinstance(primary_record, dict):
    required_evidence_commits = primary_record.get("required_evidence_commits")
    if not isinstance(required_evidence_commits, dict):
        required_evidence_commits = {}
    declared_fields = {"review_git_blob_oid"} | {
        f"required_evidence_commits.{key}" for key in required_evidence_commits
    }
    if declared_fields != pinned_fields:
        _record(
            codes,
            detail_by_code,
            PORT_CPP3_CITATION_SET_DIVERGED,
            declared_only=sorted(declared_fields - pinned_fields),
            manifest_only=sorted(pinned_fields - declared_fields),
        )
```
`"review_git_blob_oid"` is an unconditional literal, never checked against `primary_record`'s actual
keys — the fix D8-01 specifies is to make it conditional on presence, mirroring how
`required_evidence_commits` keys are already derived from the record (`for key in
required_evidence_commits`) rather than assumed. Concretely: replace the literal set with something
that includes `"review_git_blob_oid"` only if `"review_git_blob_oid" in primary_record` (or
equivalent), reusing the same "derive from the record, never assume" pattern already present two
lines above it in this exact function.

**The regression test to extend** (`tests/test_stream_adapter_cpp3.py:443-459`):
```python
def test_a_citation_the_manifest_pins_but_the_record_no_longer_declares_diverges():
    snapshot = _good_snapshot()
    parsed = snapshot["artifacts"][module.ARTIFACT_PATHS[0]]["parsed"]
    # The manifest-pinned citation list (snapshot["citations"]) still carries all seven original
    # citations, but the record no longer declares one of the six required-evidence keys.
    del parsed["required_evidence_commits"]["demonstration_handoff_acceptance"]
    envelope = module.build_cpp3_stream_envelope(snapshot_seam=lambda: snapshot)
    assert envelope["primary_reason"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    reason = next(
        r for r in envelope["reasons"] if r["code"] == module.PORT_CPP3_CITATION_SET_DIVERGED
    )
    manifest_only = reason["detail"]["manifest_only"]
    assert any(
        "required_evidence_commits.demonstration_handoff_acceptance" in entry
        for entry in manifest_only
    )
    _validator().validate(envelope)
```
D8-01 requires extending this test with a second deletion — `del
parsed["review_git_blob_oid"]` — and asserting the gate fires for *that* deletion too, **observed
RED against the unrepaired code before the repair lands**, per CLAUDE.md's threat-model rule and
this project's own "observed red before believed" discipline.

---

### `src/hayes_verify/stream_portfolio_reader.py` (touched: D8-09 provenance check + new sibling exception)

**Analog:** itself — `PortfolioStreamSetError` (`:57-65`) is both the exception-shape precedent and
the classification-discipline precedent for the new sibling error.

```python
# stream_portfolio_reader.py:57-65
class PortfolioStreamSetError(RuntimeError):
    """Raised, never swallowed, when the manifest or the adapter registry cannot produce exactly
    three envelopes.

    This is the same deliberate exception to D-05 that `UnsupportedGitVerbError` is: a structural
    programming error at a capability boundary, not a governance condition. An unresolvable
    *stream* is a governance condition and must appear as a BLOCKED envelope from its own adapter;
    a *missing stream* is neither, and D7-19 requires it to fail here regardless of cause.
    """
```

**Where the check must be inserted** — `read_all_streams` (`:149-174`), immediately after the
existing cardinality/module-name checks:
```python
def read_all_streams(*, repository_root: Path = REPOSITORY_ROOT) -> tuple[dict, ...]:
    envelopes = tuple(
        read_stream(stream_id, repository_root=repository_root) for stream_id in STREAM_IDS
    )
    if len(envelopes) != len(STREAM_IDS):
        raise PortfolioStreamSetError(...)
    modules = {envelope.get("module") for envelope in envelopes}
    if len(modules) != len(STREAM_IDS):
        raise PortfolioStreamSetError(...)
    return envelopes
```
D8-09's provenance check is a third loop over `envelopes` in the same function, checking each
identity entry's `declared_by` is in that adapter's own `ARTIFACT_PATHS`, each value re-reads from
that stream's own pinned commit (D8-03's mechanism, reused not reinvented), and no envelope carries
a reason code from another stream's namespace (reuse the `PORT_AA4_`/`PORT_RB_`/`PORT_CPP3_`
disjointness check pattern from `tests/test_stream_portfolio_reader.py:158-171`, cited above) —
raising the new sibling exception, never emitting a `BLOCKED` reason code, per D8-09's
classification (cross-contamination can only arise from code, never from data).

---

### `schemas/stream_portfolio_envelope.schema.json` (touched: `identity` `$def`, D8-04)

**Analog:** itself — the existing `$defs` entries are the shape precedent; `additionalProperties:
false` + `required` at both the document root and every `$def` is the load-bearing convention.

**Root-level required-list pattern** (`:6-20`):
```json
"type": "object",
"additionalProperties": false,
"required": [
  "schema_version", "module", "stream_id", "read_state", "stream_recorded_state",
  "anchor_status", "citations", "cross_stream_assertions", "reasons", "primary_reason", "detail"
],
```
D8-04 adds `"identity"` as a 12th entry here, and a `"identity": { "$ref": "#/$defs/identity" }`
property (mirroring how `"anchor_status"` and `"detail"` are declared at `:30` and `:49`).

**`$def` shape to copy for the new `identity` definition** — closest existing `$def` is
`cross_stream_assertion` (`:150-160`), because it is the other place a `(declared_by/asserted_by,
key, value)`-shaped record already exists in this schema:
```json
"cross_stream_assertion": {
  "type": "object",
  "additionalProperties": false,
  "required": ["asserted_by_stream", "about_stream", "key", "value"],
  "properties": {
    "asserted_by_stream": { "type": "string" },
    "about_stream": { "type": "string" },
    "key": { "type": "string" },
    "value": true
  }
}
```
And `recorded_state_entry` (`:89-98`) for the `(declared_by, field_path, value)` shape
`stream_recorded_state` already uses — D8-05's three-state presence
(`DECLARED`/`DECLARED_NULL`/`NOT_DECLARED`) needs a `"presence": { "enum": [...] }` property added
to whichever of these two shapes the identity entry copies from, plus a `label` enum constrained to
the five names (target/authorization/reviewer/evidence/certification).

**`schema_version` bump — the two literals that must move together** (Pitfall 1 in RESEARCH.md,
confirmed still current):
```json
"schema_version": { "const": "1.0.0" }   // schema line :22, becomes "1.1.0"
```
```python
# tests/test_stream_portfolio_envelope_schema.py:41 and :63 — both inline fixture literals, no golden
"schema_version": "1.0.0",   # _resolved_record()
...
"schema_version": "1.0.0",   # _blocked_record()
```
Both fixture literals must move to `"1.1.0"` in the same commit as the schema edit, and both
`_resolved_record()`/`_blocked_record()` fixtures need an `"identity"` entry added or the schema
gate goes red on the missing required field (Pitfall 2).

---

### `tests/test_stream_identity_authority.py` (NEW — D8-13's predicate module's own test file)

**Analog:** `tests/test_stream_adapters_purity.py` (full file, 159 lines) for the purity-gate shape;
`tests/test_aa4_launcher_purity.py:104-151` for the two functions to import verbatim.

**Import-verbatim pattern, never reimplement** (`test_stream_adapters_purity.py:33-49`):
```python
from __future__ import annotations

import ast
from pathlib import Path

import pytest
from test_aa4_launcher_purity import ALLOWED_IMPORTS, assert_pure, import_closure

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC = REPO_ROOT / "src" / "hayes_verify"
READER = SRC / "stream_portfolio_reader.py"

ADAPTERS: tuple[tuple[Path, str], ...] = (
    (SRC / "stream_adapter_aa4.py", "hayes_verify.stream_adapter_aa4"),
    (SRC / "stream_adapter_ruby.py", "hayes_verify.stream_adapter_ruby"),
    (SRC / "stream_adapter_cpp3.py", "hayes_verify.stream_adapter_cpp3"),
)
```
D8-13's test adds `stream_identity_authority.py` to a similar tuple/list — either extending
`ADAPTERS` in `test_stream_adapters_purity.py` itself (the module "joins that gate's subject list"
per CONTEXT.md's § Reusable Assets), or a dedicated test in the new file mirroring
`test_stream_adapter_aa4_import_closure_is_allowlisted` (`:78-81`):
```python
def test_stream_adapter_aa4_import_closure_is_allowlisted():
    """The AA4 stream adapter's transitive import closure is exactly `{__future__, typing}`,
    proved by `assert_pure` imported verbatim (D7-09)."""
    assert_pure(SRC / "stream_adapter_aa4.py", "hayes_verify.stream_adapter_aa4")
```

**The `test_the_helpers_are_imported_not_copied` self-check pattern** (`:57-72`) — copy this
discipline into the new test file too if the new module gets its own purity test file rather than
joining `test_stream_adapters_purity.py`'s existing `ADAPTERS` tuple; either placement is a
legitimate planner choice.

**`assert_pure` / `import_closure` themselves** (`tests/test_aa4_launcher_purity.py:144-151`):
```python
def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```
`ALLOWED_IMPORTS = frozenset({"__future__", "typing"})` at `:50` is the exact set the new module
must be held to.

**The predicate's own claim-vs-real-envelope test — D8-12's live failing input.** No purity-test
precedent covers *behavior*, only import closure; for the predicate's actual pass/fail behavior the
closest analog is the adapter-level live-data assertion pattern at
`tests/test_stream_adapter_ruby.py:288-300` (excerpted in full in that file's own section below) —
build the real Ruby envelope via `build_ruby_stream_envelope`, construct a claim citing
`cross_stream_assertions[0]` as AA4 authority, and assert the predicate fails, observed red.

---

### `tests/test_stream_adapter_{aa4,ruby,cpp3}.py` (touched: identity-map tests, D8-03's independent re-read)

**Analog:** `tests/test_stream_portfolio_reader.py:208-249` — the exact shipped precedent RESEARCH.md
names (line numbers now `:208-249`, not `:220-249` as RESEARCH.md cited — file has shifted slightly).

**Leg 2 (hash comparison), reused verbatim as D8-03's second leg:**
```python
# tests/test_stream_portfolio_reader.py:227-249
def test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization(envelopes):
    json_artifacts = _json_artifacts_by_stream()
    envelope_by_stream = {envelope["stream_id"]: envelope for envelope in envelopes}

    for stream_id, commit, artifact_path in json_artifacts:
        raw_bytes = read_blob_bytes_at(commit, artifact_path, repository_root=REPOSITORY_ROOT)
        assert raw_bytes is not None
        raw_sha256 = hashlib.sha256(raw_bytes).hexdigest()

        carried_hash = envelope_by_stream[stream_id]["detail"]["blob_sha256_by_artifact"][
            artifact_path
        ]
        assert carried_hash == raw_sha256

        parsed = json.loads(raw_bytes)
        reserialized_sha256 = hashlib.sha256(
            json.dumps(parsed, sort_keys=True).encode("utf-8")
        ).hexdigest()
        assert carried_hash != reserialized_sha256
```
The final `!=` assertion is the non-circularity guard: it proves the carried hash is over raw
bytes, not a re-derived parse. D8-03 leg 2 must keep this guard.

**Leg 1 (value equality via independent re-read) — the pattern to add, following
`test_the_carried_payload_reproduces_the_pinned_object_bytes` (`:208-224`) as the closest shape
precedent for "read independently, then compare to the carried value":**
```python
# tests/test_stream_portfolio_reader.py:208-224
def test_the_carried_payload_reproduces_the_pinned_object_bytes(envelopes):
    json_artifacts = _json_artifacts_by_stream()
    assert len(json_artifacts) == 4, "expected exactly four JSON artifacts across the three streams"

    envelope_by_stream = {envelope["stream_id"]: envelope for envelope in envelopes}
    for stream_id, commit, artifact_path in json_artifacts:
        raw_bytes = read_blob_bytes_at(commit, artifact_path, repository_root=REPOSITORY_ROOT)
        assert raw_bytes is not None, f"{stream_id}:{artifact_path} did not resolve"
        independently_parsed = json.loads(raw_bytes)

        carried = envelope_by_stream[stream_id]["detail"]["transcribed_records"][artifact_path]
        assert carried == independently_parsed
        _assert_key_sets_match(independently_parsed, carried)
```
D8-03 leg 1 is this same shape narrowed to one field: `read_blob_bytes_at` the pinned artifact,
`json.loads` it, walk `independently_parsed` with the identity map's own `field_path` (never
`carried["field_path"]` re-read from the envelope — that would be circular), and assert the walked
value equals the envelope's carried identity value for that label. This must live in each adapter's
own test file (`test_stream_adapter_aa4.py` / `_ruby.py` / `_cpp3.py`) since the identity map's
field-path bindings are per-stream, not in `test_stream_portfolio_reader.py` where the shipped
precedent above happens to live today (that file's own precedent tests all four JSON artifacts in
one loop; D8-03 is scoped per adapter per CONTEXT.md's per-file plan/wave decomposition).

**Import block to copy** (`tests/test_stream_portfolio_reader.py:19-45`):
```python
from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from hayes_verify import stream_adapter_aa4 as aa4_module
from hayes_verify import stream_adapter_cpp3 as cpp3_module
from hayes_verify import stream_adapter_ruby as ruby_module
from hayes_verify.stream_git_object_provider import (
    ALLOWED_GIT_VERBS,
    MALFORMED_OBJECT_NAME,
    REPOSITORY_ROOT,
    StreamObjectSnapshotProvider,
    anchor_status,
    read_blob_bytes_at,
    resolve_object,
)
```
Any adapter test file adding D8-03's re-read gate needs `hashlib`, `json`, and
`read_blob_bytes_at`/`REPOSITORY_ROOT` from `stream_git_object_provider` — never a new git-reading
helper (see § Don't Hand-Roll in RESEARCH.md, confirmed unchanged this session).

---

### `tests/test_stream_adapter_ruby.py` (touched: D8-12's live-failing-input test for IDENT-03)

**Analog:** itself — `test_the_aa4_claim_is_both_carried_verbatim_and_flagged` (`:288-300`), the
exact shipped test confirming RB6G18's claim is both carried and typed:
```python
def test_the_aa4_claim_is_both_carried_verbatim_and_flagged():
    envelope = module.build_ruby_stream_envelope(snapshot_seam=_real_seam())
    assertions = envelope["cross_stream_assertions"]
    assert len(assertions) == 1
    assert assertions[0] == {
        "asserted_by_stream": "ruby",
        "about_stream": "aa4",
        "key": "negative_invariants.aa4_state_remains_frozen",
        "value": True,
    }

    transcribed = envelope["detail"]["transcribed_records"][module.ARTIFACT_PATHS[0]]
    assert transcribed["negative_invariants"]["aa4_state_remains_frozen"] is True
```
D8-12's new test (in this file, or in `test_stream_identity_authority.py` — planner's discretion,
but the real Ruby envelope must be built via `_real_seam()` exactly this way) constructs a claim
citing `assertions[0]` as AA4 authority and asserts `stream_identity_authority`'s predicate fails
it, observed red against the real envelope. `_real_seam()` itself (defined near the top of this
test file — grep confirmed present, used at `:206`, `:215`, `:228`, `:289` and throughout) is the
seam-construction helper to reuse rather than rebuilding.

**Where the source field/adapter constant lives** (`stream_adapter_ruby.py:205-211`):
```python
# Exactly one pinned (field_path, about_stream) pair (D7-15): RB6G18's own claim about AA4. A
# missing pinned cross-stream field is NOT a reason code here -- it is a change in the source
# record, and the completeness gate for that lives in Task 2's own test, not in this adapter's
# verdict.
CROSS_STREAM_ASSERTION_SOURCES: Final[tuple[tuple[str, str], ...]] = (
    ("negative_invariants.aa4_state_remains_frozen", "aa4"),
)
```

---

### `tests/test_stream_portfolio_reader.py` (touched: D8-06/07/08/09 collapse controls, D8-14/15/17 mutation proof)

**D8-07's conflating-variant offender — analog is a precedent about methodology, not a literal
test to copy.** `tests/test_stream_adapter_aa4.py:205-211`:
```python
def test_the_recorded_state_being_blocked_does_not_make_the_read_state_blocked():
    envelope = module.build_aa4_stream_envelope(snapshot_seam=_real_seam())
    status_entry = next(
        entry for entry in envelope["stream_recorded_state"] if entry["field_path"] == "status"
    )
    assert status_entry["value"] == "expired"
    assert envelope["read_state"] == "RESOLVED"
```
As currently shipped, this test does **not** contain a live conflating-variant construction in its
body — its own module docstring (`stream_adapter_aa4.py:34-41`) records that it "was observed red
against a deliberately conflating variant of this module before being believed," which is the
07-08/07-10 in-place-mutation-and-restore mechanics D8-07 explicitly rejects for Phase 8. So the
**precedent to reuse is the discipline** ("observed red against a deliberately-broken variant, then
restored to green"), not this test's current body. D8-07's actual offender must be built the way
RESEARCH.md's own Pattern 3 specifies: a **second, test-local function defined inside the test file
itself** — e.g. a copy of `build_ruby_stream_envelope`'s logic with one field-path constant pointed
at another stream's namespace — driven through the **real** `StreamObjectSnapshotProvider`, never a
monkeypatched one and never an in-place edit to a tracked adapter file. `StreamObjectSnapshotProvider`
is already imported in this file (`:36`) for exactly this kind of real-provider construction.

**D8-08's AST no-arithmetic gate — two shape precedents, neither an arithmetic-specific one (RESEARCH.md's own A1, confirmed still true this session — grepped `ast.BinOp` across `tests/`, zero
matches).**

Precedent 1, import-target walker (`tests/test_stream_adapters_purity.py:111-141`):
```python
def _import_targets(source_text: str) -> set[str]:
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            targets.add(node.module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{node.module}.{alias.name}")
    return targets


def test_the_adapters_do_not_import_the_provider():
    for path, module_name in ADAPTERS:
        source = path.read_text(encoding="utf-8")
        targets = _import_targets(source)
        offenders = targets & _PROVIDER_TARGETS
        assert offenders == set(), f"{module_name} imports the provider: {offenders}"

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "from hayes_verify import stream_git_object_provider\n"
    assert "hayes_verify.stream_git_object_provider" in _import_targets(synthetic_source)
```
Precedent 2, `ast.NodeVisitor` with polarity tracking and its own non-vacuity control
(`tests/test_stream_phase_governance.py:261-297, 323-344`):
```python
class _PortCodePolarityVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.positive: set[str] = set()
        self.negative: set[str] = set()
        self._not_depth = 0

    def visit_UnaryOp(self, node: ast.UnaryOp) -> None:
        if isinstance(node.op, ast.Not):
            self._not_depth += 1
            self.generic_visit(node)
            self._not_depth -= 1
        else:
            self.generic_visit(node)

    def visit_Compare(self, node: ast.Compare) -> None:
        codes = set(_iter_port_code_references(node))
        if codes:
            has_negative_op = any(isinstance(op, (ast.NotEq, ast.NotIn)) for op in node.ops)
            has_positive_op = any(isinstance(op, (ast.Eq, ast.In)) for op in node.ops)
            inside_not = self._not_depth > 0
            is_negative = has_negative_op or inside_not
            is_positive = has_positive_op and not inside_not
            for code in codes:
                if is_negative:
                    self.negative.add(code)
                elif is_positive:
                    self.positive.add(code)
        self.generic_visit(node)
```
```python
# test_every_declared_port_reason_code_is_driven_by_a_positive_assertion, :333-344 —
# the non-vacuity-control shape D8-08 must copy for its own synthetic offender:
positive_source = "assert result == PORT_SYNTHETIC_CONTROL\n"
negative_source = "assert result != PORT_SYNTHETIC_CONTROL\n"
positive_positive, positive_negative = _scan_port_code_polarity(positive_source)
negative_positive, negative_negative = _scan_port_code_polarity(negative_source)
assert "PORT_SYNTHETIC_CONTROL" in positive_positive
assert "PORT_SYNTHETIC_CONTROL" not in positive_negative
assert "PORT_SYNTHETIC_CONTROL" in negative_negative
assert "PORT_SYNTHETIC_CONTROL" not in negative_positive
```
D8-08's `_ArithmeticVisitor` (RESEARCH.md's own sketch, § Architecture Patterns Pattern 4) should
follow this same construction: a `NodeVisitor` subclass collecting `ast.BinOp` nodes whose `.op` is
one of `ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow`, with a mandatory
non-vacuity assertion against a synthetic offender string built in the test body — driven and shown
to fire **before** it is trusted against the real three adapter source files. RESEARCH.md flags this
as the phase's one LOW-confidence design area; there is no exact precedent, only these two shape
precedents.

**D8-08's vocabulary-disjointness (COLLAPSED) control — direct extension of a shipped test**
(`tests/test_stream_portfolio_reader.py:158-171`, quoted in full above under the
`stream_identity_authority.py` section). D8-08 needs the same `isdisjoint` pattern applied to
`stream_recorded_state` **values** (not reason codes) — CPP3's `status: COMPLETE` vs RB6G18's
`status: CERTIFIED`/`result: PASS` vs AA4's `expired`/`closed` must never collapse onto a shared
enum.

**D8-14/15/17 mutation proof — no exact precedent for the scratch-git-repo half; see § No Analog
Found below.** The object-hashing half of D8-14 (leg 1: recompute `sha256` of every object the layer
reads, before/after) reuses `hashlib.sha256` and `read_blob_bytes_at` exactly as
`test_the_carried_hash_is_the_hash_of_the_raw_object_not_of_a_reserialization` (`:227-249`, quoted
above) already does — call it once before `read_all_streams()`, once after, over the 18-object list
D8-15 specifies, and assert the two hash sets are equal.

**`_run_git`'s confinement discipline** for driving `git init`/`git commit` against D8-17's scratch
repo (`src/hayes_verify/stream_git_object_provider.py:194-212`):
```python
def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(...)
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
`ALLOWED_GIT_VERBS` (`:96-98`, read directly this session) is
`frozenset({"cat-file", "rev-parse", "for-each-ref", "merge-base"})` — **no write verb, and no
`status`** (the shipped comment at `:94-95` records `status` was deliberately dropped from the
Phase 2 tuple). This is D8-16's capability leg, already shipped and provable by inspection alone;
cite it, do not re-derive it. The scratch repo's own `git init`/`git commit` calls (needed only
inside D8-17's test fixture, never inside shipped runtime code, since the provider itself never
writes) should follow the same explicit `-C <root>`, no-ambient-`GIT_DIR` discipline this function
demonstrates, even though `git init`/`commit` are not verbs the shipped provider itself ever calls.

---

### `tests/test_stream_portfolio_envelope_schema.py` (touched: `1.1.0`, `identity` negative controls)

**Analog:** itself — the file's own existing negative-control shape, e.g.
`test_a_citation_with_an_unknown_field_is_rejected` (`:150-154`):
```python
def test_a_citation_with_an_unknown_field_is_rejected():
    record = copy.deepcopy(_blocked_record())
    record["citations"][0]["extra_field"] = "should not be here"
    with pytest.raises(ValidationError, match="Additional properties are not allowed"):
        Draft202012Validator(_schema()).validate(record)
```
D8-04's `identity` `$def` negative control follows this exact shape: `copy.deepcopy` one of the two
existing fixtures, mutate the new `identity` field with an unknown key or a missing required key,
assert `ValidationError` with the same `"Additional properties are not allowed"` match string (for
the `additionalProperties: false` case) or a `pytest.raises(ValidationError)` with no match string
(for the `required` case, mirroring `test_blocked_record_without_reasons_is_rejected` at
`:122-126`).

**Fixture-builder pattern to extend** (`:17-36`):
```python
def _anchor_status(*, reachable: bool, anchoring_worktree: str | None) -> dict:
    return {...}

def _detail(*, pinned_commit: str) -> dict:
    return {...}
```
Add a sibling `_identity(...)` builder function following this same keyword-only-argument shape,
called from both `_resolved_record()` (`:39-58`) and `_blocked_record()` (`:61-100`) once the schema
requires it.

## Shared Patterns

### Purity proof — `assert_pure` / `import_closure`, imported verbatim
**Source:** `tests/test_aa4_launcher_purity.py:50, 104-151`
**Apply to:** `src/hayes_verify/stream_identity_authority.py` and its test file. Never
reimplemented — `tests/test_stream_adapters_purity.py::test_the_helpers_are_imported_not_copied`
(`:57-72`) is the existing enforcing check against exactly that hand-roll, and ROADMAP criterion 4
names both functions "as written."
```python
ALLOWED_IMPORTS = frozenset({"__future__", "typing"})
...
def assert_pure(source: Path, module_name: str) -> None:
    tops, dynamic = import_closure(source, module_name)
    problems: list[str] = []
    if not tops <= ALLOWED_IMPORTS:
        problems.append(f"disallowed imports: {sorted(tops - ALLOWED_IMPORTS)}")
    if dynamic:
        problems.append(f"dynamic/IO call sites: {dynamic}")
    assert not problems, f"{module_name}: " + "; ".join(problems)
```

### D-05 classify-never-raise, with its one deliberate exception class
**Source:** `src/hayes_verify/stream_portfolio_reader.py:57-65` (docstring), `stream_git_object_
provider.py:150-156` (`UnsupportedGitVerbError`)
**Apply to:** every adapter's `build_*_stream_envelope` (unchanged — still never raises), and to
D8-09's new sibling exception in `stream_portfolio_reader.py` and D8-10/11's predicate in
`stream_identity_authority.py` (which classifies, does not raise — see that section's discussion of
which side of D-05 the predicate sits on).

### Byte-hash identity, one mechanism for the whole layer
**Source:** `src/hayes_verify/stream_git_object_provider.py:307-318, 382` (`read_blob_bytes_at`,
`hashlib.sha256` over raw bytes)
**Apply to:** D8-03 leg 2 (adapter test files), D8-14 leg 1 (portfolio reader test file). Never a
second hashing helper or a parallel git-reading function — both are already proven, confined, and
documented at this one seam.

### Reason-code namespace disjointness, `PORT_AA4_` / `PORT_RB_` / `PORT_CPP3_`
**Source:** `tests/test_stream_portfolio_reader.py:158-171`, mirrored at module level in
`tests/test_stream_phase_governance.py:364-393` (`test_no_adapter_declares_another_streams_reason_
code`)
**Apply to:** D8-06's provenance binding (no envelope may carry another stream's namespace), D8-08's
COLLAPSED control (extend the same `isdisjoint` pattern to `stream_recorded_state` values), D8-11's
derived-authority half of the predicate (derive an authority stream from an envelope's reason-code
prefix).

### Non-vacuity control before trusting an absence-asserting gate
**Source:** `tests/test_stream_phase_governance.py:556-595` (`test_the_anchor_recommendation_
records_no_ruling`, its fragment-assembled marker tokens and mandatory synthetic-offender check) and
`tests/test_stream_adapters_purity.py:133-146` (`test_the_adapters_do_not_import_the_provider`'s
one-line synthetic-source check)
**Apply to:** every absence gate this phase adds — D8-07's offenders, D8-08's AST no-arithmetic gate,
D8-17's mutation comparator. CLAUDE.md's own threat-model rule and RESEARCH.md's Pitfall 4 both name
this as mandatory, not optional.

## No Analog Found

| File / Mechanism | Role | Data Flow | Reason |
|---|---|---|---|
| D8-17's throwaway git repository under `tmp_path` (REF-03's mutation proof) | test fixture | file-I/O + event-driven (git subprocess) | Confirmed by direct grep this session (`git init` / `subprocess.run(["git", ..., "init"]` / `git", "init"` across `tests/`) — **zero matches anywhere in this codebase.** `tests/test_stream_portfolio_reader.py::test_a_manifest_missing_a_stream_raises_rather_than_returning_two` (`:79-93`) writes a scratch **manifest file** under `tmp_path` but never runs `git init`. The closest available precedent for the git-subprocess-invocation *conventions* to reuse (never as a functional substitute) is `stream_git_object_provider.py:194-212`'s `_run_git` (excerpted above) — its explicit `-C <root>`, rebuilt-environment, no-ambient-`GIT_DIR` discipline. The planner/executor must design the scratch-repo fixture from these primitives; RESEARCH.md's own § Architecture Patterns Pattern 5 reaches the identical conclusion. |
| The AST no-arithmetic gate's exact node-visitor shape (D8-08's AVERAGED control) | test / static gate | transform (AST analysis) | Two shape precedents exist (`_import_targets` in `test_stream_adapters_purity.py:111-130`; `_PortCodePolarityVisitor` in `test_stream_phase_governance.py:261-297`) — both excerpted above — but neither inspects `ast.BinOp` or any arithmetic operator; confirmed by grep (`ast.BinOp` — zero matches in `tests/`). RESEARCH.md's own Assumption A1 names this as the phase's one LOW-confidence area. Build from the two shape precedents' conventions, not from a third arithmetic-specific precedent that does not exist. |

## Metadata

**Analog search scope:** `src/hayes_verify/stream_*.py` (5 files, all read in full or by targeted
non-overlapping range), `tests/test_stream_*.py` (8 files, targeted ranges), `tests/test_aa4_
launcher_purity.py` (targeted range for `assert_pure`/`import_closure`), `schemas/stream_portfolio_
envelope.schema.json` (read in full), plus two `grep`-only searches confirming absence (`ast.BinOp`,
`git init`/`subprocess.*init`) across the whole `tests/` directory.
**Files scanned:** 15 (13 classified + 2 read only to confirm shared-pattern excerpts:
`stream_git_object_provider.py`, `test_aa4_launcher_purity.py`)
**Pattern extraction date:** 2026-09-01
