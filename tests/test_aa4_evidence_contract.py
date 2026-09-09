"""Proves `aa4_evidence_contract.py` is a loader over the frozen contracts schemas, not a
parallel one -- the D3-27 pair -- and closes the D3-14 `$ref` vacuity trap in both directions.

The trap, precisely: `Draft202012Validator(evidence_schema).validate(record)` with no registry
*raises* `_WrappedReferencingError: Unresolvable` for any record that reaches the `provenance`
key -- including a well-formed one -- while a record *missing* `provenance` validates cleanly
under that same broken construction. A lazily-written negative test ("a record missing
provenance is rejected") therefore passes against a validator that is structurally broken for
every well-formed record. `test_wellformed_record_validates_with_zero_errors` and
`test_naive_no_registry_form_is_the_trap_this_module_avoids` together close it: the first proves
the positive path returns zero errors under the module's own registry-backed validator, the
second proves the naive no-registry form raises on that exact same record.
"""

from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from referencing import Registry
from referencing.exceptions import Unresolvable

from hayes_verify import aa4_evidence_contract

REPO_ROOT = Path(__file__).resolve().parents[1]
FIRST_PARTY = "hayes_verify"

_DUPLICATE_SEARCH_DIRS = ("schemas", "src", "tests")
# GD-16: only "__pycache__" can actually appear as a path part under any of
# _DUPLICATE_SEARCH_DIRS's three directories today -- ".pytest-temp", ".venv" and ".git" are all
# repo-root siblings and can never occur under "schemas", "src" or "tests". They are kept here
# deliberately, not pruned: forward-looking protection against a future widening of
# _DUPLICATE_SEARCH_DIRS to include a repo-root scan, which would make them reachable. Named
# explicitly, per CLAUDE.md's "a mitigation must name what enforces it" -- the alternative is
# silence a reader could mistake for the entries never having been considered.
_DUPLICATE_IGNORED_DIRS = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git"})
_FORBIDDEN_SCHEMA_IDS = frozenset(
    {
        "wave2d_evidence_record.schema.json",
        "wave2d_provenance_envelope.schema.json",
    }
)
_FORBIDDEN_SCHEMA_TITLES = frozenset(
    {
        "Wave 2D Evidence Record",
        "Wave 2D Provenance Envelope",
    }
)


def _valid_provenance() -> dict:
    """The seven-key contracts-shaped provenance envelope (D3-11), copying
    `github_collectors.build_provenance`'s shape -- never importing that module (D3-21).
    """
    return {
        "collector": "hayes-verify",
        "collector_version": "0.1.0",
        "repository_path_or_url": "C:/repo",
        "repository_commit_sha": "0" * 40,
        "collected_at_utc": "2026-08-29T00:00:00+00:00",
        "command_or_method": "repository inspection",
        "tool_versions": {},
    }


def _valid_record() -> dict:
    """A contract-valid evidence record, copying `github_collectors._evidence()`'s record shape
    (D3-21) -- built locally, never by importing that module or `hayes_verify.provenance`, both
    of which pull `subprocess` into the closure Gate F-2 must prove clean.
    """
    observation = {"branch_protection_enabled": True}
    raw = json.dumps(observation, sort_keys=True).encode("utf-8")
    return {
        "contract_version": aa4_evidence_contract.CONTRACT_VERSION,
        "wave": aa4_evidence_contract.WAVE,
        "evidence_id": "EV-0001",
        "request_id": "REQ-0001",
        "control_id": aa4_evidence_contract.CONTROL_ID_EMS_FORM,
        "target_id": "REPO-001",
        "evidence_type": "branch_protection",
        "source": "fixture:tests/fixtures/aa4_evidence/evidence_branch_protection.json",
        "collected_at_utc": "2026-08-29T00:00:00+00:00",
        "sha256": hashlib.sha256(raw).hexdigest(),
        "observation": json.dumps(observation, sort_keys=True),
        "provenance": _valid_provenance(),
        "sensitive": False,
    }


def _import_targets(source_text: str, *, package: str = FIRST_PARTY) -> set[str]:
    """Every `Import`/`ImportFrom` target string in `source_text` (mirrors
    `tests/test_aa4_live_runtime_purity.py:88-107`).

    GD-04's repair: resolves a non-zero `ast.ImportFrom.level` against `package` before filtering,
    so a relative import is visible to the offender filter rather than escaping it entirely.
    Before this repair, `from . import contracts` (level 1, `module is None`) was discarded by a
    bare truthiness guard and contributed nothing; `from .contracts import CONTRACTS_DIR`
    contributed only the bare name `contracts`, which equals neither `FIRST_PARTY` nor
    `FIRST_PARTY + "."`-prefixed, and so passed the offender filter untouched. Both measured MISSED
    in `<measured_facts>` item 1 of `14-13-PLAN.md`; both are CAUGHT here.
    `test_the_import_target_extractor_resolves_relative_imports` is the direct unit test over all
    five forms, and the named killer of mutant M-08 (`drop_node_level`) in
    `tests/test_governance_gate_mutation_kills.py`.

    **GE-11's stated bound.** `node.level`'s magnitude is ignored -- every relative import (level
    1, 2, 3, ...) resolves against `package` as if it were level 1. Resolution is therefore exact
    for a level-1 import in a module directly under `package`, and is a deliberate
    over-approximation otherwise. This keeps the offender filter fail-closed (an over-resolved
    target can only ADD a false-positive offender candidate, never hide a real one) and is
    accepted rather than fixed: `hayes_verify` is flat, both scanned modules sit directly under
    it, and `<measured_facts>` item 9 of `14-14-PLAN.md` measures no live false positive from it.
    """
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            base = package if node.level else ""
            module = f"{base}.{node.module}" if (base and node.module) else (node.module or base)
            if not module:
                continue
            targets.add(module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{module}.{alias.name}")
    return targets


# ---- The positive path: proves the registry actually resolved (D3-14 half 1) -------------------
def test_wellformed_record_validates_with_zero_errors():
    assert aa4_evidence_contract.evidence_record_errors(_valid_record()) == []


# ---- The naive no-registry form: proves it raises on that exact same record (D3-14 half 2) ------
def test_naive_no_registry_form_is_the_trap_this_module_avoids():
    record = _valid_record()
    evidence_schema = aa4_evidence_contract._load_schema(
        aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    )

    with pytest.raises(Unresolvable, match="Unresolvable"):
        Draft202012Validator(evidence_schema).validate(record)

    # The same record, through this module's registry-backed validator, returns zero errors.
    assert aa4_evidence_contract.evidence_record_errors(record) == []


def test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so():
    """Pins legs (i) and (ii) of the developer's genuine 2026-09-08 ruling on V1-12
    ("Pin by test", recorded verbatim in `14-02-SUMMARY.md` § "Task 3 -- Checkpoint Status"),
    per `14-JUDGEMENT-CALLS.md` § V1-12 option (a). This test does not quote the developer's own
    words -- it cites the record's location instead; this file is not a governance record.

    Leg (i): a contract-valid record raises nothing and returns `None` explicitly (so the leg
    cannot be satisfied by a function changed to return an error list instead of raising).

    Leg (ii): three mutations of `_valid_record()`, each asserted individually so a regression
    names which shape broke, each raising `jsonschema.exceptions.ValidationError` -- never a bare
    `Exception`, so an `Unresolvable` raised in its place would fail this test rather than satisfy
    it.

    Leg (iii) -- proving the `registry=` kwarg is genuinely load-bearing, not merely present --
    lives in the sibling test `test_validate_evidence_records_registry_kwarg_is_load_bearing` and
    its structural companion below. A registry-less validator driven against the `control_id`
    mutation alone also raises a plain `ValidationError` (measured this session), so leg (ii) does
    not by itself prove the kwarg is load-bearing -- that is exactly why leg (iii) is separate.
    """
    valid_record = _valid_record()
    assert aa4_evidence_contract.validate_evidence_record(valid_record) is None

    mutations = [
        (
            # GC-11's material half (`14-REVIEW-GAPCLOSURE.md`): tightened to the fully anchored
            # pattern `test_malformed_record_is_rejected_with_the_specific_message`'s parametrized
            # table already pins below, so the two copies cannot pin different strengths -- the
            # unanchored form dropped the `[0-9]{3}$` suffix, the weaker of the two.
            "control_id",
            {**_valid_record(), "control_id": "CTRL-039"},
            r"does not match '\^EMS-CTRL-\[0-9\]\{3\}\$'",
        ),
        (
            "sha256",
            {**_valid_record(), "sha256": "short"},
            r"does not match '\^\[a-fA-F0-9\]\{64\}\$'",
        ),
        (
            "authorization_id",
            {**_valid_record(), "authorization_id": "AA4-BLUTO-ONE-RUN-002"},
            "Additional properties are not allowed",
        ),
    ]
    for leg_name, mutated_record, expected_substring in mutations:
        with pytest.raises(ValidationError) as excinfo:
            aa4_evidence_contract.validate_evidence_record(mutated_record)
        assert re.search(expected_substring, str(excinfo.value)), (
            f"leg {leg_name!r}: expected ValidationError matching {expected_substring!r}, "
            f"got: {excinfo.value}"
        )


def test_validate_evidence_records_registry_kwarg_is_load_bearing():
    """Closes the v1.0 audit's N4 risk in its own words -- "it would go silent if an edit dropped
    the registry kwarg" -- behaviourally. Covers leg (iii) of the developer's ruled option (a),
    alongside the structural pin below. The behavioural legs here would still fire today if
    someone dropped the kwarg, but they are sensitive to the frozen schema keeping a cross-file
    `$ref`; the structural test below is not, which is why both exist.
    """
    record = _valid_record()

    # Positive anchor: the exact same record every negative leg below is driven against.
    assert aa4_evidence_contract.validate_evidence_record(record) is None

    evidence_schema = aa4_evidence_contract._load_schema(
        aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    )

    # Mutation A: the kwarg omitted entirely.
    with pytest.raises(Unresolvable) as excinfo_a:
        Draft202012Validator(evidence_schema).validate(record)
    assert not isinstance(excinfo_a.value, ValidationError), (
        "mutation A (kwarg omitted) raised Unresolvable but it is also a ValidationError -- "
        "the two exception types must stay distinct for this pin to mean anything"
    )

    # Mutation B: the kwarg present but pointed at an empty registry.
    with pytest.raises(Unresolvable):
        Draft202012Validator(evidence_schema, registry=Registry()).validate(record)

    # The recorded non-proof (measured this session, per this plan's <measured_facts> item 4):
    # a registry-less validator driven against the control_id mutation raises a plain
    # ValidationError, not Unresolvable -- proving leg (ii) alone does NOT establish that the
    # registry kwarg is load-bearing, and mutations A and B above are therefore necessary.
    mutated_record = {**_valid_record(), "control_id": "CTRL-039"}
    with pytest.raises(ValidationError) as excinfo_nonproof:
        Draft202012Validator(evidence_schema).validate(mutated_record)
    assert not isinstance(excinfo_nonproof.value, Unresolvable), (
        "the recorded non-proof mutation was expected to raise a plain ValidationError, not "
        "Unresolvable -- if this changes, the non-proof this test documents no longer holds"
    )


def _assert_constructs_validator_with_live_registry_kwarg(
    function_name: str, *, source_text: str | None = None
) -> None:
    """GC-06's repair (`14-REVIEW-GAPCLOSURE.md`): the AST-walking body shared by both structural
    pins below, parametrised by the function name to inspect. `source_text`, when given, lets a
    caller drive this over an **in-memory mutated copy** of the module's own source without ever
    writing to `src/` -- this plan's own step-0 RED capture (b) does exactly that, replacing the
    `registry=` keyword's value with a literal `None` and confirming the *old*, keyword-name-only
    check did not raise. Two structural conditions beyond the original keyword-name check:

    1. The call's keywords are not hidden behind a `**kwargs` splat (unchanged from the original
       pin).
    2. **New.** The `registry` keyword's value is not itself a constant `None` --
       `registry=None` used to satisfy the original pin, which checked only the keyword's name,
       not its value, and is exactly the mutation the frozen schema's cross-file `$ref` happens
       to catch behaviourally but this structural pin exists specifically to catch without that
       sensitivity.

    **GD-15's narrowing, said plainly.** This structural pin catches exactly three forms: the
    `registry=` keyword ABSENT, hidden behind a `**kwargs` splat, or present with a literal `None`
    value. It does **not** catch `registry=_NO_REGISTRY` where that name is bound to `None`
    elsewhere, or `registry=Registry()` (an empty, non-`None` registry) -- both satisfy this
    structural check while still failing to resolve the frozen schema's cross-file `$ref`.
    `test_validate_evidence_records_registry_kwarg_is_load_bearing`'s Mutations A and B are the
    sole guard for those remaining forms, behaviourally, via the empty-registry and
    kwarg-omitted-entirely legs. The composite guarantee (structural pin plus behavioural test)
    measurably holds today; this docstring states what each half actually catches rather than
    claiming the structural half alone makes the guarantee "not sensitive to what the frozen
    schema happens to require" for every mutation shape -- widening the structural check itself,
    mid-wave, is how wave 12 acquired this exact finding (GD-15) in the first place.
    """
    if source_text is None:
        module_path = Path(aa4_evidence_contract.__file__).resolve()
        source_text = module_path.read_text(encoding="utf-8")
    tree = ast.parse(source_text)

    target = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == function_name:
            target = node
            break
    assert target is not None, f"{function_name} not found in its own module's AST"

    calls = [
        node
        for node in ast.walk(target)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "Draft202012Validator"
    ]
    assert len(calls) == 1, (
        f"{function_name}: expected exactly one Draft202012Validator call, found {len(calls)}"
    )
    call = calls[0]

    assert not any(kw.arg is None for kw in call.keywords), (
        f"{function_name}'s Draft202012Validator call hides its keywords behind a **kwargs "
        f"splat -- the registry pin cannot be satisfied by a construction like this"
    )
    keyword_names = [kw.arg for kw in call.keywords]
    assert "registry" in keyword_names, (
        f"{function_name}'s Draft202012Validator call has no registry keyword "
        f"(found keywords: {keyword_names})"
    )
    registry_kw = next(kw for kw in call.keywords if kw.arg == "registry")
    is_hardcoded_none = (
        isinstance(registry_kw.value, ast.Constant) and registry_kw.value.value is None
    )
    assert not is_hardcoded_none, (
        f"{function_name}: registry= is present but hard-coded to None -- the keyword-name-only "
        f"check this pin used to be would not have caught this"
    )


def test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg():
    """Structural companion to `test_validate_evidence_records_registry_kwarg_is_load_bearing`.
    Closes the v1.0 audit's N4 risk in its own words -- "it would go silent if an edit dropped the
    registry kwarg" -- structurally, by pinning the production function's own AST rather than its
    behaviour, so the pin is not sensitive to what the frozen schema happens to require.

    **This exact name is load-bearing** (`<measured_facts>` item 7): `14-DEBT-CLOSURE.md`'s V1-12
    row cites `tests/test_aa4_evidence_contract.py::test_validate_evidence_record_constructs_its_\
validator_with_the_registry_kwarg` by full `path::name`, resolved by
    `test_governance_coverage_phase_fourteen_debt_closure.py::_resolve_citation`'s module-level
    `ast.FunctionDef` lookup. GC-06 is closed by adding a sibling for `evidence_record_errors`
    below, never by renaming or parametrising this function away.
    """
    _assert_constructs_validator_with_live_registry_kwarg("validate_evidence_record")


def test_evidence_record_errors_constructs_its_validator_with_the_registry_kwarg():
    """GC-06's missing half (`14-REVIEW-GAPCLOSURE.md`): `evidence_record_errors` is the function
    `test_wellformed_record_validates_with_zero_errors`,
    `test_record_missing_provenance_is_rejected_for_the_right_reason`,
    `test_malformed_record_is_rejected_with_the_specific_message` and
    `test_control_id_constant_is_the_contracts_prefix_form` all actually drive, and it carried no
    structural pin at all before this plan -- the sibling pin above's own docstring justification
    ("not sensitive to what the frozen schema happens to require") applies to it identically.
    """
    _assert_constructs_validator_with_live_registry_kwarg("evidence_record_errors")


def test_record_missing_provenance_is_rejected_for_the_right_reason():
    record = _valid_record()
    del record["provenance"]
    errors = aa4_evidence_contract.evidence_record_errors(record)
    assert any("'provenance' is a required property" in message for message in errors)


@pytest.mark.parametrize(
    ("mutate", "expected_substring"),
    [
        (
            lambda record: {**record, "control_id": "CTRL-039"},
            "does not match '^EMS-CTRL-[0-9]{3}$'",
        ),
        (
            lambda record: {**record, "sha256": "short"},
            "does not match '^[a-fA-F0-9]{64}$'",
        ),
        (
            lambda record: {**record, "authorization_id": "AA4-BLUTO-ONE-RUN-002"},
            "Additional properties are not allowed",
        ),
    ],
)
def test_malformed_record_is_rejected_with_the_specific_message(mutate, expected_substring):
    record = mutate(_valid_record())
    errors = aa4_evidence_contract.evidence_record_errors(record)
    assert any(expected_substring in message for message in errors), errors


def test_contracts_provenance_requires_repository_path_or_url():
    assert aa4_evidence_contract.contracts_provenance_errors(_valid_provenance()) == []

    provenance = _valid_provenance()
    del provenance["repository_path_or_url"]
    errors = aa4_evidence_contract.contracts_provenance_errors(provenance)
    assert any(
        "'repository_path_or_url' is a required property" in message for message in errors
    )


def test_evidence_schema_matches_the_contract_freeze_pin():
    evidence_pin = aa4_evidence_contract.pinned_schema_sha256(
        aa4_evidence_contract.EVIDENCE_RECORD_FREEZE_KEY
    )
    provenance_pin = aa4_evidence_contract.pinned_schema_sha256(
        aa4_evidence_contract.PROVENANCE_ENVELOPE_FREEZE_KEY
    )

    evidence_digest = aa4_evidence_contract.frozen_schema_sha256(
        aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    )
    provenance_digest = aa4_evidence_contract.frozen_schema_sha256(
        aa4_evidence_contract.PROVENANCE_ENVELOPE_SCHEMA_NAME
    )

    assert evidence_digest == evidence_pin
    assert provenance_digest == provenance_pin

    # Literal digests recorded in the plan's <interfaces> -- a coordinated edit to both the
    # schema and the freeze file still fails here.
    assert (
        evidence_pin == "6127a651b6d92f0d85a541f0f75e6c72d3ac96ac4fe0c27ac54766d3e9385d52"
    )
    assert (
        provenance_pin == "871fcb9ab2768e73fb1bbb58618542c261c69e51f1b899044f8c5322334318d6"
    )

    resolved_dir = aa4_evidence_contract.CONTRACTS_SCHEMA_DIR.resolve()
    resolved_evidence_path = (
        resolved_dir / aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    ).resolve()
    assert str(resolved_evidence_path).replace("\\", "/").endswith(
        "contracts/schemas/wave2d_evidence_record.schema.json"
    )

    # Inline non-vacuity control (GD-10's repair). The OLD form computed a digest with hashlib
    # directly and compared it to the PIN -- a statement about SHA-256 collision resistance, never
    # touching frozen_schema_sha256, the function whose non-vacuity is at stake. It would have
    # passed unchanged if frozen_schema_sha256 were stubbed to echo the pin back
    # (`return pinned_schema_sha256(freeze_key)`).
    #
    # **Why a plain "recompute and compare" assertion does not by itself kill that stub, measured
    # this session**: because the pin equals the schema file's current, unmutated hash by
    # construction, `frozen_schema_sha256(name)` equalling a freshly-read-and-hashed digest
    # holds whether frozen_schema_sha256 genuinely re-reads the file or merely echoes the pin back
    # -- the two computations coincide today. The control below instead mutates the INPUT the
    # function is supposed to derive from (`_read_schema_bytes`, monkeypatched in-memory, no write
    # to `src/`) and asserts the OUTPUT tracks that mutation. A pin-echoing stub never calls
    # `_read_schema_bytes` at all, so this is what actually fails under it -- confirmed directly in
    # this plan's own SUMMARY.
    orig_read_schema_bytes = aa4_evidence_contract._read_schema_bytes
    real_bytes = orig_read_schema_bytes(aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME)
    mutated_bytes = real_bytes + b" "
    aa4_evidence_contract._read_schema_bytes = lambda name: mutated_bytes
    try:
        mutated_digest = aa4_evidence_contract.frozen_schema_sha256(
            aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
        )
    finally:
        aa4_evidence_contract._read_schema_bytes = orig_read_schema_bytes
    assert mutated_digest == hashlib.sha256(mutated_bytes).hexdigest(), (
        "frozen_schema_sha256 did not track a mutation to _read_schema_bytes' own output -- it "
        "is not deriving its digest from the schema file's current bytes"
    )
    assert mutated_digest != evidence_digest


def _is_forbidden_duplicate(parsed: object) -> bool:
    """The offender predicate: `True` if `parsed` carries either forbidden `$id` or `title`.

    Reused by both the real sweep and its inline synthetic control, so the two cannot drift apart.
    """
    if not isinstance(parsed, dict):
        return False
    return (
        parsed.get("$id") in _FORBIDDEN_SCHEMA_IDS
        or parsed.get("title") in _FORBIDDEN_SCHEMA_TITLES
    )


def test_no_duplicate_contracts_schema_exists_under_schemas_src_or_tests():
    """GC-08 (`14-REVIEW-GAPCLOSURE.md`): renamed from
    `test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle`, which promised a
    repository-wide guarantee this sweep never delivered -- `_DUPLICATE_SEARCH_DIRS` only ever
    searched `("schemas", "src", "tests")`. Confirmed not cited by `14-DEBT-CLOSURE.md`
    (`<measured_facts>` item 7), so the rename breaks no governance citation.

    **The review's own first option (a repository-wide `rglob` with an explicit frozen-bundle
    exclusion) is declined here, in writing.** This working tree carries a large body of unrelated
    Wave 2D material under `generated/`, `registry/` and `scripts/` that `CLAUDE.md` §
    "Environment invariants" protects (`git clean`/`git reset`/repo-wide `ruff` are all forbidden
    here for the same reason); widening a governance sweep across that material mid-milestone
    risks failures this plan has no authority to resolve. The review's second option -- keep
    `_DUPLICATE_SEARCH_DIRS` exactly as it is, and name the test honestly -- is taken instead.

    **Non-vacuity, closed but honestly bounded.** Every directory in `_DUPLICATE_SEARCH_DIRS` is
    now asserted to exist and be walked -- closing the compounding half the review names, where a
    misspelled or removed search directory could silently contribute zero visited files and no
    test would notice. `schemas` and `tests` are additionally held to the stronger bar of having
    contributed at least one *discovered* `.json` file, because they measurably do today. `src` is
    deliberately not held to that stronger bar: measured at plan `14-12` time, `src` contains zero
    `.json` files of any kind, so requiring "at least one file discovered" there would make this
    test permanently fail against a directory that is searched for forward-looking safety (a
    schema duplicate placed there in the future is still caught), not because it holds JSON today.
    """
    discovered_json_files: set[Path] = set()
    offenders: list[Path] = []

    for directory in _DUPLICATE_SEARCH_DIRS:
        directory_path = REPO_ROOT / directory
        assert directory_path.is_dir(), (
            f"searched directory {directory!r} does not exist -- the sweep silently visited "
            f"nothing under it, the exact compounding vacuity GC-08 names"
        )
        for path in sorted(directory_path.rglob("*.json")):
            if any(part in _DUPLICATE_IGNORED_DIRS for part in path.parts):
                continue
            discovered_json_files.add(path)
            try:
                parsed = json.loads(path.read_text(encoding="utf-8-sig"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                continue
            if _is_forbidden_duplicate(parsed):
                offenders.append(path)

    assert offenders == [], (
        f"duplicate contracts schema found outside the frozen bundle: {offenders}"
    )

    # Non-vacuity: schemas and tests must each have contributed at least one discovered file --
    # both measurably do today. src is not held to this bar; see the docstring above.
    for directory in ("schemas", "tests"):
        assert any(
            str(path.relative_to(REPO_ROOT)).replace("\\", "/").startswith(directory + "/")
            for path in discovered_json_files
        ), f"no *.json file discovered under {directory} -- derivation is vacuous"

    # Inline non-vacuity control: a synthetic offender must be reported as one.
    assert _is_forbidden_duplicate({"$id": "wave2d_evidence_record.schema.json"}) is True
    assert _is_forbidden_duplicate({"title": "Wave 2D Provenance Envelope"}) is True
    assert _is_forbidden_duplicate({"$id": "something_else.schema.json"}) is False


@pytest.mark.parametrize(
    ("traversal_payload", "expected_target"),
    [
        # GC-05 (`14-REVIEW-GAPCLOSURE.md`): `../pyproject.toml` -- the review's own original
        # payload -- resolves relative to `CONTRACTS_SCHEMA_DIR` to `contracts/pyproject.toml`, a
        # file that does not exist, and the review's own suggested replacement (`../schemas`)
        # resolves back onto `CONTRACTS_SCHEMA_DIR` itself, which does not raise
        # `SchemaPathOutsideContractsBundleError` at all (verified by direct inspection, not
        # transcribed) -- so neither is used here. `../contract_freeze.json` is a real, existing
        # file genuinely outside the frozen bundle.
        ("../contract_freeze.json", REPO_ROOT / "contracts" / "contract_freeze.json"),
        (
            "../../src/hayes_verify/contracts.py",
            REPO_ROOT / "src" / "hayes_verify" / "contracts.py",
        ),
        (str(Path(__file__).resolve()), Path(__file__).resolve()),
    ],
)
def test_schema_path_outside_the_frozen_bundle_is_refused(traversal_payload, expected_target):
    # GC-05's repair: the target is anchored to REPO_ROOT (or to this test file's own resolved
    # path), never to the process working directory -- this file was otherwise entirely
    # CWD-independent, and the now-deleted fixed pyproject.toml existence check (resolved against
    # the process cwd via a bare relative Path construction) was the one exception. Asserted
    # per-payload, before the refusal is driven, so the refusal is never proved vacuously against
    # a target that was never really there.
    assert expected_target.exists(), (
        f"refusal would be vacuous -- {expected_target} does not exist for payload "
        f"{traversal_payload!r}"
    )

    with pytest.raises(aa4_evidence_contract.SchemaPathOutsideContractsBundleError):
        aa4_evidence_contract._read_schema_bytes(traversal_payload)

    # Positive-reach control: the two legitimate names still return non-empty bytes, so the
    # refusal is proved against a case that reaches rather than against a function that refuses
    # everything.
    assert aa4_evidence_contract._read_schema_bytes(
        aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    )
    assert aa4_evidence_contract._read_schema_bytes(
        aa4_evidence_contract.PROVENANCE_ENVELOPE_SCHEMA_NAME
    )


def test_module_does_not_import_contracts_or_any_first_party_module():
    """GD-11's repair: audits the module the process actually IMPORTED
    (`Path(aa4_evidence_contract.__file__).resolve()`), asserted equal to the repository's
    expected path with a message naming T-1-28 (`CLAUDE.md` § "Environment invariants" -- a
    sibling worktree shadows `hayes_verify` on the system interpreter, under which this gate could
    report clean about a file the session never loaded). Previously read a hardcoded
    `REPO_ROOT / "src" / ...` path with no assertion the two are the same file, and raised a bare
    `FileNotFoundError` rather than a named `AssertionError` if the module were ever moved.
    """
    module_path = Path(aa4_evidence_contract.__file__).resolve()
    expected_path = (REPO_ROOT / "src" / "hayes_verify" / "aa4_evidence_contract.py").resolve()
    assert module_path == expected_path, (
        f"the imported hayes_verify.aa4_evidence_contract is not this repository's copy "
        f"(CLAUDE.md T-1-28 interpreter shadowing): imported {module_path}, "
        f"expected {expected_path}"
    )
    source = module_path.read_text(encoding="utf-8")
    targets = _import_targets(source)
    offenders = {t for t in targets if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
    assert offenders == set(), f"aa4_evidence_contract imports first-party targets: {offenders}"

    # Non-vacuity, mandatory (GD-04's widening): all three import forms -- absolute,
    # bare-relative, dotted-relative -- must each yield a non-empty offender set, naming the
    # failing form in the message.
    for synthetic in (
        "import hayes_verify.contracts\n",
        "from . import contracts\n",
        "from .provenance import build_provenance\n",
    ):
        found = _import_targets(synthetic)
        offenders_found = {t for t in found if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
        assert offenders_found, f"non-vacuity: {synthetic!r} produced no first-party offender"


def test_the_import_target_extractor_resolves_relative_imports():
    """GD-04. Direct unit test over all five forms of `<measured_facts>` item 1 of
    `14-13-PLAN.md`; the named killer of mutant M-08 (`drop_node_level`,
    `tests/test_governance_gate_mutation_kills.py`) -- reverting `_import_targets` to ignore
    `node.level` makes this test fail.

    GE-11's repair: the prior version asserted only `expected <= actual` (a subset), which cannot
    see the over-resolution direction -- an `_import_targets` that unconditionally unioned in
    `{"hayes_verify", "hayes_verify.contracts", ...}` would have passed unchanged. Two more legs,
    each asserted individually: the first-party targets produced beyond `expected` must be empty
    for every case above, and a source of only non-relative stdlib imports must resolve to no
    first-party target at all.
    """
    cases = {
        "import hayes_verify.contracts\n": {"hayes_verify.contracts"},
        "from hayes_verify import contracts\n": {"hayes_verify", "hayes_verify.contracts"},
        "from . import contracts\n": {"hayes_verify", "hayes_verify.contracts"},
        "from .contracts import CONTRACTS_DIR\n": {
            "hayes_verify.contracts",
            "hayes_verify.contracts.CONTRACTS_DIR",
        },
        "from .provenance import build_provenance\n": {
            "hayes_verify.provenance",
            "hayes_verify.provenance.build_provenance",
        },
    }
    for source, expected in cases.items():
        actual = _import_targets(source)
        assert expected <= actual, (
            f"{source!r}: expected {expected} to be a subset of {actual} -- a relative import "
            f"form escaped resolution"
        )
        over = {t for t in actual if t.startswith(FIRST_PARTY)} - expected
        assert not over, (
            f"{source!r}: over-resolved to first-party targets nothing in the source implies: "
            f"{over}"
        )

    stdlib_only = _import_targets("import json\nfrom os import path\n")
    stdlib_first_party = {t for t in stdlib_only if t.startswith(FIRST_PARTY)}
    assert not stdlib_first_party, (
        f"a non-relative stdlib-only source over-resolved to first-party targets: "
        f"{stdlib_first_party}"
    )


def test_control_id_constant_is_the_contracts_prefix_form():
    assert aa4_evidence_contract.CONTROL_ID_EMS_FORM == "EMS-CTRL-039"

    record = _valid_record()
    record["control_id"] = "CTRL-039"
    errors = aa4_evidence_contract.evidence_record_errors(record)
    assert any("does not match '^EMS-CTRL-[0-9]{3}$'" in message for message in errors)
