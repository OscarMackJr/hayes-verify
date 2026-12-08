"""The in-repo fixture runs of Phase 76 (D76-15). Not a test file.

Four runs of the existing run service, each into its own subdirectory of the directory it is
given: a plain fixture run over the committed clean corpus, a retained replay of the same corpus
over `run_service_retained_stage1.build_retained_set`, one BLOCKED run (a bound criteria record
with one appended newline in the case repository) and one FAILED run (the clean corpus with its
first supplied entry dropped). Each run's records are read back through the store's public
readers. A fifth, `partial_retained_run` (76-07, G76-01), is a retained replay over a stage-1 set
narrowed to the S039 binding alone, so only EV-0019 is replaced.

It reads only in-repo files (the committed clean corpus, the bound demo3 records copied by
`_case`, and the Phase 30 synthetic transport corpus behind stage 1), and writes only under the
directory it is given. Every repository root is a case directory under that directory, never
the repository root. Nothing outside the repository is read.

`write_matching_record` builds a synthetic authorization record with the seven keys of the
committed one, for the case-c label tests (D76-18); it is written under the given directory. Its
record_kind is the committed record's (`RECORD_KIND`, G76-04), so a test record has the kind the
run service writes; its authorization id is a synthetic one.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_labels.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import NamedTuple

import pytest
import run_service_retained_stage1 as stage1
from test_run_service_entry import _case, _planted_unusable_corpus, _run

import hayes_verify.run_service_store as store

CLEAN_MANIFEST_PATH = stage1.BASE_DIRECTORY / "manifest.json"
# G76-04 ("Tighten: kind, version, id pattern (Recommended)"): the synthetic test records carry
# the committed v6.7 record's measured record_kind, written here as a literal (not imported from
# demo5_labels, so a wrong accepted kind there cannot pass by construction).
RECORD_KIND = "V67_RISKMVP_CONSUMPTION"
# G76-01: a retained set serving only S039 (EV-0019), a set the run service accepts.
S039_ONLY_BINDINGS: tuple[tuple[str, str, str], ...] = (
    ("RESP-0004", "S039_WORKFLOW_BLOB", "EV-0019"),
)


class RunRecords(NamedTuple):
    """The stored records of one fixture run."""

    package: bytes | None
    manifest: bytes
    terminal: bytes
    events: tuple[tuple[str, bytes], ...]
    fixture_manifest: bytes
    retained: tuple[bytes, bytes] | None


def _records(
    envelope: dict,
    store_root: Path,
    repository_root: Path,
    fixture_manifest: bytes,
    retained: tuple[bytes, bytes] | None,
) -> RunRecords:
    roots = {
        "run_id": envelope["run_id"],
        "store_root": store_root,
        "repository_root": repository_root,
    }
    manifest, events = store.read_run(**roots)
    package, terminal = store.read_sealed_files(**roots)
    assert terminal is not None, envelope
    return RunRecords(
        package=package,
        manifest=manifest,
        terminal=terminal,
        events=tuple(events),
        fixture_manifest=fixture_manifest,
        retained=retained,
    )


def _subdirectory(base: Path, name: str) -> Path:
    directory = Path(base) / name
    directory.mkdir(parents=True)
    return directory


def plain_run(base: Path) -> RunRecords:
    """The committed clean corpus, run with no retained set."""
    store_root, repository_root = _case(_subdirectory(base, "plain"))
    envelope = _run(store_root, repository_root)
    return _records(envelope, store_root, repository_root, CLEAN_MANIFEST_PATH.read_bytes(), None)


def retained_run(base: Path) -> RunRecords:
    """The clean corpus as a retained replay over stage 1's retained set."""
    directory = _subdirectory(base, "retained")
    root = stage1.build_retained_set(directory / "set")["root"]
    store_root, repository_root = _case(directory)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    materialised = (root / "materialised" / "manifest.json").read_bytes()
    index = (root / "retained_index.json").read_bytes()
    return _records(
        envelope,
        store_root,
        repository_root,
        CLEAN_MANIFEST_PATH.read_bytes(),
        (materialised, index),
    )


def partial_retained_run(base: Path) -> RunRecords:
    """The clean corpus as a retained replay over a set that serves only S039 (G76-01).

    Stage 1's `BINDINGS` is narrowed to `S039_ONLY_BINDINGS` on a `pytest.MonkeyPatch()`
    instance and undone in `finally`, the `test_run_service_retained_gaps._set` precedent, so
    only EV-0019 is replaced. EMS-CTRL-033 and EMS-CTRL-042 then cite records whose digests are
    the base fixture's, which G76-01 ("Per record, by digest (Recommended)") labels synthetic
    fixture although the run has a retained set.
    """
    directory = _subdirectory(base, "partial")
    narrow = pytest.MonkeyPatch()
    try:
        narrow.setattr(stage1, "BINDINGS", S039_ONLY_BINDINGS)
        root = stage1.build_retained_set(directory / "set")["root"]
    finally:
        narrow.undo()
    store_root, repository_root = _case(directory)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    materialised = (root / "materialised" / "manifest.json").read_bytes()
    index = (root / "retained_index.json").read_bytes()
    return _records(
        envelope,
        store_root,
        repository_root,
        CLEAN_MANIFEST_PATH.read_bytes(),
        (materialised, index),
    )


def blocked_run(base: Path) -> RunRecords:
    """The clean corpus with one bound record in the case repository changed by one byte."""
    store_root, repository_root = _case(_subdirectory(base, "blocked"))
    bound = repository_root / "docs" / "demo3" / "CRITERIA_RULING_RECORD.json"
    bound.write_bytes(bound.read_bytes() + b"\n")
    envelope = _run(store_root, repository_root)
    return _records(envelope, store_root, repository_root, CLEAN_MANIFEST_PATH.read_bytes(), None)


def failed_run(base: Path) -> RunRecords:
    """The clean corpus with its first supplied entry dropped, refused during assembly."""
    directory = _subdirectory(base, "failed")
    corpus_parent = _subdirectory(directory, "corpus")
    corpus = _planted_unusable_corpus(corpus_parent)
    store_root, repository_root = _case(directory)
    envelope = _run(store_root, repository_root, fixture_directory=corpus)
    return _records(
        envelope, store_root, repository_root, (corpus / "manifest.json").read_bytes(), None
    )


def write_matching_record(records: RunRecords, directory: Path, authorization_id: str) -> bytes:
    """A synthetic authorization record matching the run, written under `directory` (D76-18)."""
    manifest = json.loads(records.manifest)
    record = {
        "authorization_id": authorization_id,
        "commit_sha": manifest["commit_sha"],
        "manifest_sha256": hashlib.sha256(records.manifest).hexdigest(),
        "record_kind": RECORD_KIND,
        "run_id": manifest["run_id"],
        "schema_version": 1,
        "target_repository": manifest["target_repository"],
    }
    path = Path(directory) / "matching_record.json"
    path.write_bytes(json.dumps(record, sort_keys=True, indent=2).encode("utf-8") + b"\n")
    return path.read_bytes()
