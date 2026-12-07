"""The in-repo fixture runs of Phase 76 (D76-15). Not a test file.

Four runs of the existing run service, each into its own subdirectory of the directory it is
given: a plain fixture run over the committed clean corpus, a retained replay of the same corpus
over `run_service_retained_stage1.build_retained_set`, one BLOCKED run (a bound criteria record
with one appended newline in the case repository) and one FAILED run (the clean corpus with its
first supplied entry dropped). Each run's records are read back through the store's public
readers.

It reads only in-repo files (the committed clean corpus, the bound demo3 records copied by
`_case`, and the Phase 30 synthetic transport corpus behind stage 1), and writes only under the
directory it is given. Every repository root is a case directory under that directory, never
the repository root. Nothing outside the repository is read.

`write_matching_record` builds a synthetic authorization record with the seven keys of the
committed one, for the case-c label tests (D76-18); it is written under the given directory.

Reproduction (never a bare interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo5_labels.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import NamedTuple

import run_service_retained_stage1 as stage1
from test_run_service_entry import _case, _planted_unusable_corpus, _run

import hayes_verify.run_service_store as store

CLEAN_MANIFEST_PATH = stage1.BASE_DIRECTORY / "manifest.json"
SYNTHETIC_RECORD_KIND = "DEMO5_SYNTHETIC_AUTHORIZATION_RECORD"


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
        "record_kind": SYNTHETIC_RECORD_KIND,
        "run_id": manifest["run_id"],
        "schema_version": 1,
        "target_repository": manifest["target_repository"],
    }
    path = Path(directory) / "matching_record.json"
    path.write_bytes(json.dumps(record, sort_keys=True, indent=2).encode("utf-8") + b"\n")
    return path.read_bytes()
