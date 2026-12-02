"""Phase 69: the v6.6 run package is drafted, checked and applies nothing (DPKG-01, DSYN-01).

* DPKG-01 / SC1: `docs/v66_run_package/RUN_REQUEST_DRAFT.json` validates against the unchanged
  request schema and passes stages 1 and 2; its scope is RiskMVP at 42aa362c under the 2.0.3
  profile, and its values are the module constants.
* D69-01 / SC1: the authorization draft omits both window keys, is invalid under the original
  schema, and valid under a schema derived in memory that drops exactly those two required names;
  the schema file itself is byte-unchanged.
* DPKG-01: the two `!` command lines of RUN_PACKAGE.md parse under the real, pure argument
  parsers of the fetch and the run entry. Neither command is run.
* DPKG-01: the CLAUDE.md amendment draft is not adopted. Only the draft is read, never CLAUDE.md.
* DSYN-01 (D69-02 as narrowed by R69-01) / SC2: the run package, the walkthrough and the terminal
  record (the ruled golden and `terminal_record_for`) each carry `SYNTHETIC_CONTROLS_LABEL`
  verbatim; the label check is load-bearing in memory; RUN_PACKAGE.md states that the assessment
  package.json stays unlabelled (R69-01).

What this does not prove. Nothing here starts a run, a fetch or any network call, and no
credential is read. Whether a later run is authorized is decided outside this file.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_v66_run_package.py
"""

from __future__ import annotations

import copy
import hashlib
import json
import shlex
from pathlib import Path
from typing import Final

from jsonschema import Draft202012Validator

from hayes_verify import riskmvp_fetch as fetch
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_entry as entry
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_terminal as terminal

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PACKAGE_DIR: Final[Path] = REPO_ROOT / "docs" / "v66_run_package"
REQUEST_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_request.schema.json"
AUTH_SCHEMA_PATH: Final[Path] = REPO_ROOT / "schemas" / "run_service_authorization.schema.json"
TERMINAL_GOLDEN_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "run_service" / "TERMINAL_RECORD_GOLDEN.json"
)

AUTH_SCHEMA_SHA256: Final[str] = (
    "670167991158243971f36185bebf024b16d32f3155b5c83cf427fc1d16ff946e"
)
TARGET: Final[str] = "https://github.com/oscarmackjr-twg/RiskMVP"
RSA_ID: Final[str] = "RSA-V66-RISKMVP-42AA362C"
WINDOW_NAMES: Final[tuple[str, str]] = ("window_end_utc", "window_start_utc")
SYNTHETIC_IDS: Final[tuple[str, ...]] = (
    "EMS-CTRL-030",
    "EMS-CTRL-052",
    "EMS-CTRL-062",
    "EMS-CTRL-075",
)
BANNER: Final[str] = "**AGENT DRAFT -- NOT ADOPTED.**"
BYTE_STATEMENT: Final[str] = (
    "past byte 8091 only when a later milestone opens for the run"
)
UNAMENDED_STATEMENT: Final[str] = "Until then CLAUDE.md § Scope governs unamended."
NOT_PART_STATEMENT: Final[str] = "It is not part of CLAUDE.md"
UNBOUND_SLOTS: Final[tuple[str, str]] = (
    "<OWNER APPROVAL as ruled>",
    "<RUN AUTHORIZATION as ruled>",
)
R69_01_SENTENCE: Final[str] = (
    "The assessment package (package.json) built by the run stays unlabelled; the label is "
    "carried by this run package, the terminal record and the walkthrough (R69-01)."
)
# Fixed absolute samples for each `<...>` placeholder of the two command lines.
COMMAND_SAMPLES: Final[dict[str, str]] = {
    "<ABS NEW DIR>": "C:/sample/v66-run-store",
    "<ABS>": "C:/sample/v66-run-inputs",
    "<YYYY-MM-DDTHH:MM:SSZ>": "2027-01-01T00:00:00Z",
    "<40 hex of the Hayes commit>": "0" * 40,
}
PARSERS: Final[dict[str, object]] = {
    "hayes_verify.riskmvp_fetch": fetch._parse_arguments,
    "hayes_verify.run_service_entry": entry._parse_arguments,
}
STAND_IN_HAYES_COMMIT: Final[str] = hashlib.sha1(b"phase 69 stand-in hayes commit").hexdigest()
STAND_IN_CORPUS_SHA256: Final[str] = hashlib.sha256(b"phase 69 stand-in corpus").hexdigest()
STAND_IN_INSTANT: Final[str] = "2027-01-01T00:00:00Z"


def _text(name: str) -> str:
    return (PACKAGE_DIR / name).read_bytes().decode("utf-8")


def _json(path: Path) -> dict:
    return json.loads(path.read_bytes().decode("utf-8"))


def _request() -> dict:
    return _json(PACKAGE_DIR / "RUN_REQUEST_DRAFT.json")


def _authorization() -> dict:
    return _json(PACKAGE_DIR / "RUN_AUTHORIZATION_DRAFT.json")


def derived_schema(original: dict) -> dict:
    """The original authorization schema with exactly the two window names dropped from
    `required` (D69-01). Built in memory; the schema file is never written."""
    derived = copy.deepcopy(original)
    derived["required"] = [name for name in derived["required"] if name not in WINDOW_NAMES]
    return derived


def derived_schema_problems(original: dict, derived: dict) -> list[str]:
    """Each way `derived` differs from `original` other than dropping the two window names."""
    problems = []
    dropped = set(original["required"]) - set(derived["required"])
    if dropped != set(WINDOW_NAMES):
        problems.append(f"dropped required names are {sorted(dropped)}")
    if set(derived["required"]) - set(original["required"]):
        problems.append("derived schema adds a required name")
    restored = copy.deepcopy(derived)
    restored["required"] = list(original["required"])
    if restored != original:
        problems.append("derived schema differs outside `required`")
    return problems


def authorization_problems(authorization: dict, original: dict) -> list[str]:
    """Each way the authorization draft breaks D69-01."""
    problems = [f"window key present: {name}" for name in WINDOW_NAMES if name in authorization]
    if Draft202012Validator(original).is_valid(authorization):
        problems.append("valid under the original schema")
    errors = list(Draft202012Validator(derived_schema(original)).iter_errors(authorization))
    if errors:
        problems.append(f"invalid under the derived schema: {[e.message for e in errors]}")
    return problems


def command_problems(text: str) -> list[str]:
    """Each `!` line that is not exactly one fetch and one run parsing under the real parsers."""
    lines = [line.rstrip("\r") for line in text.split("\n") if line.startswith("! ")]
    problems = []
    modules = []
    for line in lines:
        for placeholder, sample in COMMAND_SAMPLES.items():
            line = line.replace(placeholder, sample)
        argv = shlex.split(line[2:], posix=True)
        if argv[:2] != ["./.venv/Scripts/python.exe", "-m"] or len(argv) < 3:
            problems.append(f"not a venv `-m` command: {line}")
            continue
        module = argv[2]
        modules.append(module)
        parser = PARSERS.get(module)
        if parser is None:
            problems.append(f"unknown module: {module}")
        elif parser(argv[3:]) is None:
            problems.append(f"does not parse: {module}")
    if sorted(modules) != sorted(PARSERS):
        problems.append(f"command modules are {modules}")
    return problems


def label_problems(
    name: str, text: str, label: str = terminal.SYNTHETIC_CONTROLS_LABEL
) -> list[str]:
    """Each way `text` (named `name`) fails to carry a label naming the four controls synthetic."""
    problems = [f"{name}: label lacks {cid}" for cid in SYNTHETIC_IDS if cid not in label]
    if "synthetic" not in label:
        problems.append(f"{name}: label lacks the word synthetic")
    if label not in text:
        problems.append(f"{name}: label not carried verbatim")
    return problems


def _terminal_record() -> dict:
    manifest = chain.manifest_for(
        _request(),
        _authorization(),
        hayes_code_commit=STAND_IN_HAYES_COMMIT,
        fixture_corpus_sha256=STAND_IN_CORPUS_SHA256,
    )
    return terminal.terminal_record_for(
        manifest=manifest,
        manifest_sha256=chain.sha256_hex(chain.record_bytes(manifest)),
        terminal_state=lifecycle.BLOCKED,
        stopped_at=lifecycle.AUTHORIZED,
        reason_code=terminal.SVC_FIXTURE_CORPUS_MISMATCH,
        cause_code=None,
        package=None,
        sealed_at_utc=STAND_IN_INSTANT,
    )


def test_the_request_draft_validates_and_scopes_riskmvp_42aa362c() -> None:
    request = _request()
    schema = _json(REQUEST_SCHEMA_PATH)
    assert [e.message for e in Draft202012Validator(schema).iter_errors(request)] == []
    assert request_contract.check_request(request) is None
    assert request_contract.check_profile_and_control_set(request) is None
    ems_commit, authority_path, authority_blob = request_contract.EMS_PIN_2_0_3
    assert request == {
        "commit_sha": fetch.COMMIT_SHA,
        "control_ids": list(request_contract.APPROVED_CONTROL_IDS),
        "ems_authority_pin": {
            "ems_commit": ems_commit,
            "authority_path": authority_path,
            "authority_blob": authority_blob,
        },
        "profile_digest": request_contract.APPROVED_PROFILE_DIGEST,
        "run_authorization_id": RSA_ID,
        "target_repository": TARGET,
    }
    assert fetch.COMMIT_SHA == "42aa362c76980a934fbaa470e603b48c7ef4b0b7"
    assert len(request["control_ids"]) == 21


def test_the_authorization_draft_validates_under_the_derived_schema_only() -> None:
    authorization = _authorization()
    assert authorization_problems(authorization, _json(AUTH_SCHEMA_PATH)) == []
    assert authorization == {
        "authorization_id": RSA_ID,
        "record_kind": "RUN_SERVICE_AUTHORIZATION",
        "scope": {
            "commit_sha": fetch.COMMIT_SHA,
            "profile_digest": request_contract.APPROVED_PROFILE_DIGEST,
            "target_repository": TARGET,
        },
    }


def test_the_derived_schema_differs_only_in_the_two_window_required_names() -> None:
    original = _json(AUTH_SCHEMA_PATH)
    assert derived_schema_problems(original, derived_schema(original)) == []
    assert set(WINDOW_NAMES) <= set(original["required"])


def test_the_authorization_schema_file_is_byte_unchanged() -> None:
    assert hashlib.sha256(AUTH_SCHEMA_PATH.read_bytes()).hexdigest() == AUTH_SCHEMA_SHA256


def test_the_amendment_draft_is_not_adopted() -> None:
    text = _text("CLAUDE_MD_AMENDMENT_DRAFT.md")
    assert text.split("\n")[0].rstrip("\r") == BANNER
    flat = " ".join(text.split())
    for statement in (NOT_PART_STATEMENT, BYTE_STATEMENT, UNAMENDED_STATEMENT, *UNBOUND_SLOTS):
        assert statement in flat, statement
    for name in WINDOW_NAMES:
        assert name not in text, name
    instants = [
        word
        for word in text.split()
        if len(word.strip("`\",.")) == 20 and word.strip("`\",.")[10::9] == "TZ"
    ]
    assert instants == []


def test_the_fetch_and_run_commands_parse_under_the_real_argument_parsers() -> None:
    text = _text("RUN_PACKAGE.md")
    assert command_problems(text) == []
    assert sum(line.startswith("! ") for line in text.split("\n")) == 2


def test_each_output_labels_controls_030_052_062_075_synthetic() -> None:
    label = terminal.SYNTHETIC_CONTROLS_LABEL
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        assert label_problems(name, _text(name)) == [], name
    golden = _json(TERMINAL_GOLDEN_PATH)
    assert golden["synthetic_controls_label"] == label
    assert label_problems("TERMINAL_RECORD_GOLDEN.json", golden["synthetic_controls_label"]) == []
    record = _terminal_record()
    assert record["synthetic_controls_label"] == label
    assert label_problems("terminal_record_for", record["synthetic_controls_label"]) == []


def test_the_label_check_is_load_bearing() -> None:
    label = terminal.SYNTHETIC_CONTROLS_LABEL
    for name in ("RUN_PACKAGE.md", "WALKTHROUGH.md"):
        text = _text(name)
        assert label in text, name
        assert label_problems(name, text.replace(label, "")) == [
            f"{name}: label not carried verbatim"
        ]
        for cid in SYNTHETIC_IDS:
            short = label.replace(cid, "EMS-CTRL-999")
            assert label_problems(name, text.replace(label, short), short) == [
                f"{name}: label lacks {cid}"
            ], cid


def test_the_run_package_states_the_assessment_package_stays_unlabelled() -> None:
    assert R69_01_SENTENCE in _text("RUN_PACKAGE.md")
