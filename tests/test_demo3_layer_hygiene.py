"""D36-12 (hygiene half) / S10: the Phase 36 files spell no Phase 15 discovery token, no bare
banned word and, in src and docs, no Hayes-supplied EMS value.

`_phase_36_files` lists exactly the files this phase created (the Phase 35 listing in
`test_demo2_layer_confinement` is not edited). The sweeps are the Phase 35 ones, imported:
`discovery_token_hits` and `BARE_WORD` from `test_demo2_layer_confinement` and
`hayes_ems_value_problems` from `demo3_w1_builder`. Every planted token is built from fragments so
this file never holds a whole token.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo3_layer_hygiene.py
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

import demo3_w1_builder as w
from test_demo2_layer_confinement import BARE_WORD, DISCOVERY_TOKENS, discovery_token_hits
from test_demo3_synthetic_criteria_sweep import (
    sweep_patterns,
    swept_files,
    synthetic_value_problems,
)

REPO_ROOT: Final[Path] = Path(__file__).resolve().parent.parent
SRC: Final[Path] = REPO_ROOT / "src" / "hayes_verify"
TESTS: Final[Path] = REPO_ROOT / "tests"

_SRC_STEMS: Final[tuple[str, ...]] = (
    "demo3_comparison_kinds",
    "demo3_control_collectors",
    "demo3_control_evaluators",
)
_HELPER_STEMS: Final[tuple[str, ...]] = (
    "demo3_applicability_seam",
    "demo3_criteria_builder",
    "demo3_criteria_gate",
    "demo3_degraded_matrix",
    "demo3_evaluator_output_builder",
    "demo3_fixture_content",
    "demo3_post_criteria_builder",
    "demo3_synthetic_criteria",
)
_TEST_STEMS: Final[tuple[str, ...]] = (
    "test_demo3_chain_load_bearing",
    "test_demo3_close_refusals",
    "test_demo3_comparison_kinds",
    "test_demo3_control_collectors",
    "test_demo3_control_evaluators",
    "test_demo3_criteria_gate",
    "test_demo3_criteria_ruling_record",
    "test_demo3_degraded_inputs",
    "test_demo3_evaluator_output",
    "test_demo3_expected_counts_post_criteria",
    "test_demo3_fixture_content",
    "test_demo3_layer_hygiene",
    "test_demo3_module_surface",
    "test_demo3_pregate_refusals",
    "test_demo3_ruled_criteria_regime",
    "test_demo3_seam_isolation",
    "test_demo3_synthetic_criteria_sweep",
)
_SCHEMA: Final[Path] = REPO_ROOT / "docs" / "demo3" / "EVALUATOR_OUTPUT.schema.json"
_RECORD_DOCS: Final[tuple[Path, ...]] = tuple(
    REPO_ROOT / "docs" / "demo3" / name
    for name in (
        "CRITERIA_RULING_RECORD.json",
        "CRITERIA_RULING_RECORD.schema.json",
        "EXPECTED_COUNTS_POST_CRITERIA.json",
        "EXPECTED_COUNTS_POST_CRITERIA.schema.json",
        "EXPECTED_COUNTS_POST_CRITERIA.md",
    )
)


def _src_and_docs_files() -> list[Path]:
    return [SRC / f"{stem}.py" for stem in _SRC_STEMS] + [_SCHEMA, *_RECORD_DOCS]


def _phase_36_files() -> list[Path]:
    files = _src_and_docs_files()
    files += [TESTS / f"{stem}.py" for stem in _HELPER_STEMS]
    files += [TESTS / f"{stem}.py" for stem in _TEST_STEMS]
    return files


def _token_hits(paths: list[Path]) -> list[str]:
    return [hit for hit in discovery_token_hits(paths) if "bare word" not in hit]


def _word_hits(paths: list[Path]) -> list[str]:
    return [
        f"{path.name}: bare word"
        for path in paths
        if BARE_WORD.search(path.read_text(encoding="utf-8"))
    ]


def test_no_discovery_token_in_phase_36_files() -> None:
    files = _phase_36_files()
    assert len(files) == 34 and all(path.is_file() for path in files)
    assert _token_hits(files) == []


def test_no_bare_supported_word_in_phase_36_files() -> None:
    files = _phase_36_files()
    assert len(files) == 34 and all(path.is_file() for path in files)
    assert _word_hits(files) == []


def test_no_phase_36_file_spells_a_hayes_ems_value() -> None:
    files = _src_and_docs_files()
    assert len(files) == 9 and all(path.is_file() for path in files)
    assert w.hayes_ems_value_problems(files) == []


def test_the_phase_36_sweeps_fire_on_planted_files(tmp_path: Path) -> None:
    token = tmp_path / "planted_token.txt"
    token.write_bytes(("x " + DISCOVERY_TOKENS[0] + "\n").encode("utf-8"))
    assert _token_hits([token])
    word = tmp_path / "planted_word.txt"
    word.write_bytes(("a " + "sup" + "ported" + " b\n").encode("utf-8"))
    assert _word_hits([word])
    value = tmp_path / "planted_value.txt"
    value.write_bytes(("HAYES_" + "HYPOTHETICAL_" + "X\n").encode("utf-8"))
    assert w.hayes_ems_value_problems([value])
    clean = tmp_path / "clean.txt"
    clean.write_bytes(b"nothing banned here\n")
    assert _token_hits([clean]) == [] and _word_hits([clean]) == []
    assert w.hayes_ems_value_problems([clean]) == []


def test_no_synthetic_criterion_value_under_docs_demo3() -> None:
    files = swept_files(REPO_ROOT / "docs" / "demo3")
    present = set(files)
    assert all(path in present for path in [_SCHEMA, *_RECORD_DOCS])
    assert synthetic_value_problems(files) == []


def test_the_docs_sweep_fires_on_a_planted_file(tmp_path: Path) -> None:
    source = (REPO_ROOT / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json").read_bytes()
    for index, pattern in enumerate(sweep_patterns()):
        folder = tmp_path / f"planted_{index}"
        folder.mkdir()
        planted = folder / "CRITERIA_RULING_RECORD.json"
        planted.write_bytes(source + b"\n" + pattern.encode("utf-8") + b"\n")
        found = synthetic_value_problems(swept_files(folder))
        assert f"{planted.as_posix()}:{pattern}" in found, pattern
    clean = tmp_path / "clean"
    clean.mkdir()
    (clean / "CRITERIA_RULING_RECORD.json").write_bytes(source)
    assert synthetic_value_problems(swept_files(clean)) == []
