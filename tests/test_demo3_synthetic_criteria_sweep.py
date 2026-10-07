"""Phase 36 plan 03: no synthetic criterion value reaches `src` (D36-07).

Every synthetic criterion value carries the prefix `SYNTHETIC_ONLY_` and lives only under `tests/`.
The sweep reads every file under `src/` (leaving out only compiled `__pycache__` copies of sources
it already reads) and reports any synthetic value or the prefix itself, with a planted negative
control. The record half of D36-07 is added in 36-10, once the ruled record exists.
"""

from __future__ import annotations

from pathlib import Path

import demo3_synthetic_criteria as sc

REPO_ROOT = Path(__file__).resolve().parent.parent
SRC = REPO_ROOT / "src"
PHASE_36_MODULES = (
    "src/hayes_verify/demo3_comparison_kinds.py",
    "src/hayes_verify/demo3_control_collectors.py",
    "src/hayes_verify/demo3_control_evaluators.py",
)


def sweep_patterns() -> tuple[str, ...]:
    """The synthetic values and the sentinel prefix, in a fixed order."""
    return (*sc.SYNTHETIC_VALUES, sc.SENTINEL_PREFIX)


def swept_files(root: Path) -> list[Path]:
    return sorted(
        path for path in root.rglob("*") if path.is_file() and "__pycache__" not in path.parts
    )


def synthetic_value_problems(files: list[Path]) -> list[str]:
    """One `path:pattern` entry per file and pattern found in the file's raw bytes."""
    problems: list[str] = []
    for path in files:
        data = path.read_bytes()
        for pattern in sweep_patterns():
            if pattern.encode("utf-8") in data:
                problems.append(f"{path.as_posix()}:{pattern}")
    return problems


def test_no_synthetic_criterion_value_in_src() -> None:
    files = swept_files(SRC)
    assert files
    assert synthetic_value_problems(files) == []


def test_the_synthetic_sweep_fires_on_a_planted_file(tmp_path: Path) -> None:
    for index, pattern in enumerate(sweep_patterns()):
        planted = tmp_path / f"planted_{index}.txt"
        planted.write_bytes(f"value = '{pattern}'\n".encode())
        assert f"{planted.as_posix()}:{pattern}" in synthetic_value_problems([planted]), pattern
    clean = tmp_path / "clean.txt"
    clean.write_bytes(b"value = 'SYNTHETIC'\n")
    assert synthetic_value_problems([clean]) == []
    assert synthetic_value_problems([]) == []


def test_the_sweep_covers_every_synthetic_value() -> None:
    patterns = sweep_patterns()
    assert set(patterns) == set(sc.SYNTHETIC_VALUES) | {sc.SENTINEL_PREFIX}
    assert sc.SENTINEL_PREFIX == "SYNTHETIC_ONLY_"
    assert sc.SYNTHETIC_VALUES
    assert all(value.startswith(sc.SENTINEL_PREFIX) for value in sc.SYNTHETIC_VALUES)
    declared = {
        value
        for name, value in vars(sc).items()
        if name.startswith("SYNTHETIC_ONLY_") and isinstance(value, str)
    }
    assert declared == set(sc.SYNTHETIC_VALUES)

    relative = {path.relative_to(REPO_ROOT).as_posix() for path in swept_files(SRC)}
    assert relative
    assert set(PHASE_36_MODULES) <= relative
