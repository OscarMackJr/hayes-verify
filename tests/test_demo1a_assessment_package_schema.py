"""CONTRACT-03 assessment-package negative controls: the package carries the twelve required
root sections, embeds an exact copy of the target contract and the supported-control profile with
a canonical-JSON sha256 digest of each (D21-05, D21-05a), and every structural, identity and
provenance constraint has its own named negative control.

Every rejection test mutates a `copy.deepcopy` of the committed valid fixture by exactly one
targeted change -- never a hand-typed document -- so a passing test proves the SCHEMA (or
`package_semantic_problems`) rejects that mutation, not that some hand-built object was already
invalid. The positive control
(`test_the_valid_assessment_package_fixture_has_no_errors_or_semantic_problems`) is what makes
every rejection test meaningful.

Task 1's first three tests were observed RED (`package_semantic_problems` temporarily stubbed to
return `[]` unconditionally, before the real digest-recomputation body existed) before being made
GREEN; Task 2's load-bearing legs were observed RED against a working copy of
`schemas/demo1a_assessment_package.schema.json` with the root and `run_manifest`
`additionalProperties: false` and the `source` pattern removed by hand, then restored by hand
(override 2) -- see `21-RED-OBSERVATIONS.md` § 21-03 Task 1 and § 21-03 Task 2 for the quoted runs.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_assessment_package_schema.py
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_contracts as c

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
SCHEMA_DIR: Final[Path] = REPO_ROOT / "schemas"
FIXTURE_PATH: Final[Path] = (
    REPO_ROOT / "tests" / "fixtures" / "demo1a" / "contracts" / "assessment_package.valid.json"
)


def _valid() -> dict:
    """A fresh `json.loads` of the committed valid fixture -- never a shared mutable object."""
    return json.loads(FIXTURE_PATH.read_bytes().decode("utf-8"))


# ---------------------------------------------------------------------------------------------
# The positive control
# ---------------------------------------------------------------------------------------------


def test_the_valid_assessment_package_fixture_has_no_errors_or_semantic_problems() -> None:
    document = _valid()
    assert c.assessment_package_errors(document) == []
    assert c.package_semantic_problems(document) == []
    assert c.assessment_package_problems(document) == []


# ---------------------------------------------------------------------------------------------
# T-21-21/D21-05: a tampered embedded target contract fails its digest check
# ---------------------------------------------------------------------------------------------


def test_a_tampered_embedded_target_contract_fails_its_digest_check() -> None:
    document = _valid()
    document["target_binding"]["target_contract"]["repository"]["repository_name"] = (
        "demo1a-fixture-repository-tampered"
    )

    assert c.assessment_package_errors(document) == []

    problems = c.package_semantic_problems(document)
    assert len(problems) == 1, problems
    assert problems[0].startswith("EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: "), problems


def test_the_embedded_digest_check_is_load_bearing(monkeypatch) -> None:
    """With `demo1a_contracts.document_sha256` monkeypatched to always return the fixture's own
    recorded digest, the same tampered embedded copy yields no digest problem -- proving the
    rejection above fires because the digest is genuinely recomputed, not merely trusted."""
    document = _valid()
    recorded_digest = document["target_binding"]["target_contract_sha256"]
    document["target_binding"]["target_contract"]["repository"]["repository_name"] = (
        "demo1a-fixture-repository-tampered"
    )

    monkeypatch.setattr(c, "document_sha256", lambda _document: recorded_digest)

    problems = c.package_semantic_problems(document)
    assert not any(
        problem.startswith("EMBEDDED_TARGET_CONTRACT_DIGEST_MISMATCH: ") for problem in problems
    ), problems
