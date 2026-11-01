"""D45-09, T-45-12, T-45-14: the retained-set module stays inside the entry closure's boundaries.

What this proves.
* The module's only first-party imports are the fixture-run module and the chain module; every
  member of its first-party closure is in the entry's measured closure (`MEASURED_CLOSURE`); and
  its standard-library tops are a subset of the entry closure's pinned tops (`EXPECTED_TOPS`), so
  the module can be imported by the entry without changing that pinned set. A planted
  `base64` import is reported as a top outside the set.
* It is a member of the `run_service_*` network sweep and reaches no network or process, reads no
  environment variable and no module location, and calls no writing function (`write_problems`).
* It spells no Phase 15 discovery token and no control outcome token.
* Its fourteen cause codes are well-formed: they equal `RETAINED_CAUSE_CODES` in order, each
  full-matches the terminal module's cause-code pattern, none is success-shaped, none is a control
  outcome token, and none is a stop code.
* Every gate is shown to fire on a planted violation written under `tmp_path`; planted text is
  assembled from fragments so this file is never its own offender.

What this does not prove. Behaviour and refusals are `tests/test_run_service_retained.py` and
`tests/test_run_service_retained_refusals.py`. The standard library is not walked. The corpus the
module is exercised against elsewhere is a Phase 30 synthetic one; this file reads source text only.
The origin label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and
is never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_closure.py
"""

from __future__ import annotations

import re
from pathlib import Path

from test_aa4_launcher_purity import import_closure
from test_demo2_layer_confinement import DISCOVERY_TOKENS, network_reach_problems
from test_run_service_chain_gates import first_party_imports
from test_run_service_command import EXPECTED_TOPS
from test_run_service_entry_gates import (
    MEASURED_CLOSURE,
    environment_variable_reads,
    first_party_closure_paths,
    module_location_reads,
    write_problems,
)
from test_run_service_gates import discovery_token_hits, outcome_token_hits, service_modules

from hayes_verify import run_service_retained as retained
from hayes_verify import run_service_terminal as terminal
from hayes_verify.demo1a_contracts import CONTROL_OUTCOMES, is_success_shaped

REPO_ROOT = Path(__file__).resolve().parents[1]
MODULE = REPO_ROOT / "src" / "hayes_verify" / "run_service_retained.py"
MODULE_NAME = "hayes_verify.run_service_retained"
EXPECTED_CODES = (
    "RETAINED_SET_UNREADABLE",
    "RETAINED_RESPONSE_NOT_CONTIGUOUS",
    "RETAINED_BODY_DIGEST_MISMATCH",
    "RETAINED_CONTENT_NOT_UTF8",
    "RETAINED_BLOB_SHA_MISMATCH",
    "RETAINED_RECORD_WITHOUT_RESPONSE",
    "RETAINED_RESPONSE_UNBOUND",
    "RETAINED_SLOT_NOT_DERIVED",
    "RETAINED_CONTENT_DIGEST_MISMATCH",
    "RETAINED_MATERIALISED_MANIFEST_DIFFERS",
    "RETAINED_BASE_FIXTURE_DIFFERS",
    "RETAINED_TARGET_MISMATCH",
    "RETAINED_SET_BINDING_DIFFERS",
    "RETAINED_OUTER_RECORD_ABSENT",
)
_IMPORT: str = "im" + "port "


def _plant(tmp_path: Path, name: str, extra: str) -> Path:
    """The module's own text with `extra` appended, written under `tmp_path`."""
    path = tmp_path / f"{name}.py"
    path.write_bytes(MODULE.read_bytes() + extra.encode("utf-8"))
    return path


def test_the_retained_module_imports_only_inside_the_entry_closure(tmp_path: Path) -> None:
    assert first_party_imports(MODULE) == {
        "hayes_verify.demo3_fixture_run",
        "hayes_verify.run_service_chain",
    }
    closure = first_party_closure_paths(MODULE, MODULE_NAME)
    assert set(closure) - {MODULE_NAME} <= MEASURED_CLOSURE, sorted(closure)
    tops, dynamic = import_closure(MODULE, MODULE_NAME)
    assert tops <= set(EXPECTED_TOPS), sorted(tops - set(EXPECTED_TOPS))
    assert [site for site in dynamic if site[0] == MODULE_NAME] == []
    planted = _plant(tmp_path, "adds_base64", "\n" + _IMPORT + "base" + "64\n")
    plant_tops, _plant_dynamic = import_closure(planted, "hayes_verify.planted_adds")
    assert plant_tops - set(EXPECTED_TOPS) == {"base" + "64"}
    io_plant = _plant(tmp_path, "adds_io", "\nz = op" + "en('f')\n")
    _io_tops, io_dynamic = import_closure(io_plant, "hayes_verify.planted_io")
    assert [site for site in io_dynamic if site[0] == "hayes_verify.planted_io"] == [
        ("hayes_verify.planted_io", "op" + "en")
    ]


def test_the_retained_module_reaches_no_network_process_or_environment(tmp_path: Path) -> None:
    assert (MODULE, MODULE_NAME) in service_modules()
    assert network_reach_problems([(MODULE, MODULE_NAME)]) == []
    paths = {MODULE_NAME: MODULE}
    assert environment_variable_reads(paths) == []
    assert module_location_reads(paths) == []
    os_plant = _plant(tmp_path, "adds_os", "\n" + _IMPORT + "o" + "s\nX = os.envi" + "ron\n")
    socket_plant = _plant(tmp_path, "adds_socket", "\n" + _IMPORT + "sock" + "et\n")
    assert environment_variable_reads({"planted.adds_os": os_plant}) == [
        ("planted.adds_os", "envi" + "ron")
    ]
    problems = network_reach_problems([(socket_plant, "planted.adds_socket")])
    assert any("sock" + "et" in problem for problem in problems), problems
    location_plant = _plant(tmp_path, "adds_location", "\nY = p.res" + "olve()\n")
    assert module_location_reads({"planted.adds_location": location_plant}) == [
        ("planted.adds_location", "res" + "olve")
    ]


def test_the_retained_module_calls_no_writing_function(tmp_path: Path) -> None:
    assert write_problems(MODULE) == []
    write_plant = _plant(tmp_path, "adds_write", "\np.write" + "_bytes(b'x')\n")
    problems = write_problems(write_plant)
    assert problems and problems[-1].endswith("call write" + "_bytes"), problems
    open_plant = _plant(tmp_path, "adds_open", "\nz = op" + "en('f')\n")
    assert write_problems(open_plant)[-1].endswith("call op" + "en")
    mkdir_plant = _plant(tmp_path, "adds_mkdir", "\np.mk" + "dir()\n")
    assert write_problems(mkdir_plant)[-1].endswith("call mk" + "dir")
    tempfile_plant = _plant(tmp_path, "adds_tempfile", "\n" + _IMPORT + "temp" + "file\n")
    assert write_problems(tempfile_plant)[-1].endswith("import temp" + "file")


def test_the_retained_module_spells_no_discovery_or_outcome_token(tmp_path: Path) -> None:
    assert discovery_token_hits([MODULE]) == []
    assert outcome_token_hits([MODULE]) == []
    text = MODULE.read_text(encoding="utf-8")
    assert "live_" + "evaluat" not in text
    assert "run_" + "evaluation" not in text
    token_plant = tmp_path / "token_plant.py"
    token_plant.write_bytes(("# " + DISCOVERY_TOKENS[4] + "\n").encode("utf-8"))
    assert discovery_token_hits([token_plant]) == [f"token_plant.py: {DISCOVERY_TOKENS[4]}"]
    outcome_plant = tmp_path / "outcome_plant.py"
    outcome_plant.write_bytes(('X = "FA' + 'IL"\n').encode("utf-8"))
    assert outcome_token_hits([outcome_plant]) == ["outcome_plant.py: constant " + "FA" + "IL"]


def test_the_cause_codes_are_well_formed() -> None:
    assert retained.RETAINED_CAUSE_CODES == EXPECTED_CODES
    assert len(set(EXPECTED_CODES)) == 14
    for code in EXPECTED_CODES:
        assert getattr(retained, code) == code
        assert re.fullmatch(terminal.CAUSE_CODE_PATTERN, code), code
        assert not is_success_shaped(code), code
        assert code not in CONTROL_OUTCOMES, code
        assert code not in terminal.STOP_CODES, code
