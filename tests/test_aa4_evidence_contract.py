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


def _import_targets(source_text: str) -> set[str]:
    """Every `Import`/`ImportFrom` target string in `source_text` (mirrors
    `tests/test_aa4_live_runtime_purity.py:88-107`).
    """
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
            "control_id",
            {**_valid_record(), "control_id": "CTRL-039"},
            r"does not match '\^EMS-CTRL-",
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


def test_validate_evidence_record_constructs_its_validator_with_the_registry_kwarg():
    """Structural companion to `test_validate_evidence_records_registry_kwarg_is_load_bearing`.
    Closes the v1.0 audit's N4 risk in its own words -- "it would go silent if an edit dropped the
    registry kwarg" -- structurally, by pinning the production function's own AST rather than its
    behaviour, so the pin is not sensitive to what the frozen schema happens to require.
    """
    module_path = Path(aa4_evidence_contract.__file__).resolve()
    source = module_path.read_text(encoding="utf-8")
    tree = ast.parse(source)

    target = None
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "validate_evidence_record":
            target = node
            break
    assert target is not None, "validate_evidence_record not found in its own module's AST"

    calls = [
        node
        for node in ast.walk(target)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "Draft202012Validator"
    ]
    assert len(calls) == 1, (
        f"validate_evidence_record: expected exactly one Draft202012Validator call, "
        f"found {len(calls)}"
    )
    call = calls[0]

    assert not any(kw.arg is None for kw in call.keywords), (
        "validate_evidence_record's Draft202012Validator call hides its keywords behind a "
        "**kwargs splat -- the registry pin cannot be satisfied by a construction like this"
    )
    keyword_names = [kw.arg for kw in call.keywords]
    assert "registry" in keyword_names, (
        f"validate_evidence_record's Draft202012Validator call has no registry keyword "
        f"(found keywords: {keyword_names})"
    )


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

    # Inline non-vacuity control: a single trailing byte changes the digest.
    schema_bytes = aa4_evidence_contract._read_schema_bytes(
        aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    )
    mutated_digest = hashlib.sha256(schema_bytes + b" ").hexdigest()
    assert mutated_digest != evidence_pin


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


def test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle():
    discovered_json_files: set[Path] = set()
    offenders: list[Path] = []

    for directory in _DUPLICATE_SEARCH_DIRS:
        for path in sorted((REPO_ROOT / directory).rglob("*.json")):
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

    # Non-vacuity: the walk must have visited at least one file under each searched directory.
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
    "traversal_payload",
    [
        "../pyproject.toml",
        "../../src/hayes_verify/contracts.py",
        str(Path(__file__).resolve()),
    ],
)
def test_schema_path_outside_the_frozen_bundle_is_refused(traversal_payload):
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

    # The traversal target genuinely exists -- the refusal is not passing merely because the
    # path was absent.
    assert Path("pyproject.toml").is_file() is True


def test_module_does_not_import_contracts_or_any_first_party_module():
    module_path = REPO_ROOT / "src" / "hayes_verify" / "aa4_evidence_contract.py"
    source = module_path.read_text(encoding="utf-8")
    targets = _import_targets(source)
    offenders = {t for t in targets if t == FIRST_PARTY or t.startswith(FIRST_PARTY + ".")}
    assert offenders == set(), f"aa4_evidence_contract imports first-party targets: {offenders}"

    # Non-vacuity, mandatory: a synthetic source containing the forbidden import must be reported.
    synthetic_source = "import hayes_verify.contracts\n"
    assert "hayes_verify.contracts" in _import_targets(synthetic_source)


def test_control_id_constant_is_the_contracts_prefix_form():
    assert aa4_evidence_contract.CONTROL_ID_EMS_FORM == "EMS-CTRL-039"

    record = _valid_record()
    record["control_id"] = "CTRL-039"
    errors = aa4_evidence_contract.evidence_record_errors(record)
    assert any("does not match '^EMS-CTRL-[0-9]{3}$'" in message for message in errors)
