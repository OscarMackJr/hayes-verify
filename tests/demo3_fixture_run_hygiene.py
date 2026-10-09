"""Hygiene and evidence-tree state helpers for the Phase 37 fixtures. Not a test file."""

from __future__ import annotations

import re
from pathlib import Path

import demo3_w1_builder as w1_builder
import test_demo2_layer_confinement as confinement

REPO_ROOT = Path(__file__).resolve().parent.parent
SYNTHETIC_PREFIX = "SYNTHETIC" + "_ONLY_"


def hygiene_problems(paths: list[Path]) -> list[str]:
    """One problem per hit of a discovery token, the bare word, a Hayes EMS value or a
    synthetic value in any listed file. The sources are read through their modules at call
    time, so a rebind is observed."""
    problems: list[str] = []
    problems.extend(confinement.discovery_token_hits([Path(p) for p in paths]))
    problems.extend(w1_builder.hayes_ems_value_problems([Path(p) for p in paths]))
    for path in paths:
        data = Path(path).read_bytes()
        if re.search(re.escape(SYNTHETIC_PREFIX.encode("utf-8")), data):
            problems.append(f"{Path(path).as_posix()}: synthetic value")
    return problems


def tree_state(root: Path) -> tuple[tuple[str, str], ...]:
    """Digest-bearing state of `root`: `()` when absent, else each entry's POSIX-relative path
    with a regular file's sha256, `directory`, `link` or `other`. Links are not followed."""
    import test_aa4_run_record_sink as sink_tests

    return sink_tests._evidence_tree_state(Path(root))


def real_evidence_state() -> tuple[tuple[str, str], ...]:
    return tree_state(REPO_ROOT / "evidence")
