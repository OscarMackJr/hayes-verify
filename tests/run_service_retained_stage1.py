"""Stage 1 of the retained replay, for tests only (D45-01, D45-08). Not a test file.

It composes the byte-pinned transport `make_fetch` with an injected `RecordedOpener`, wraps the
result in `RetainingFetch`, and runs the six reads of the ruled order: the repository, the
commit, the tree, and the ci.yml blob three times (once per workflow slot, R45 Q4). Only the
socket call is replaced by the opener; the request building, the header allowlist and the
retention are the shipped code. Every response is written under `root/retained_responses/` as
`RESP-0001` to `RESP-0006`. The driver then writes `retained_index.json` and the materialised
manifest, so a set is complete for stage 2 (R45 Q1). Stage 1 lives in tests only: no shipped
module imports it, and it is never run outside pytest under the network block.

The corpus is `tests/fixtures/demo1b/transport/recorded_responses.json`, a Phase 30 synthetic
corpus (its own `$comment`: authored for fixture use only, never a live capture). The origin
label `RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam", and is
never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained.py
"""

from __future__ import annotations

import json
from pathlib import Path

import demo1b_recorded_github as double

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import demo1b_github_transport as transport
from hayes_verify import demo1b_retained_response_writer as writer
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_retained as retained

BASE_DIRECTORY = Path(__file__).resolve().parent / "demo3_run_fixtures" / "clean"

# The written-down binding rule (D45-05, D45-06): a blob the retained tree lists under
# `.github/workflows/*.yml` serves a workflow slot. Response number to record id.
BINDINGS: tuple[tuple[str, str, str], ...] = (
    ("RESP-0004", "S033_WORKFLOW_BLOB", "EV-0017"),
    ("RESP-0005", "S039_WORKFLOW_BLOB", "EV-0019"),
    ("RESP-0006", "S042_WORKFLOW_BLOB", "EV-0020"),
)


def _write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def build_index(base_manifest: dict, texts: dict[str, str], bodies: dict[str, str]) -> dict:
    """The index over every record id of the base manifest, sorted by id."""
    base_digest = fixture_run.fixture_corpus_sha256(base_manifest)
    bound = {record_id: (artifact_id, slot) for artifact_id, slot, record_id in BINDINGS}
    slots = {
        entry["evidence_record_id"]: entry["slot_id"]
        for key in ("records", "supplied")
        for entry in base_manifest[key]
    }
    records = []
    for record_id in sorted(slots):
        if record_id in bound:
            artifact_id = bound[record_id][0]
            records.append(
                {
                    "evidence_record_id": record_id,
                    "slot_id": slots[record_id],
                    "origin": retained.ORIGIN_RETAINED,
                    "artifact_id": artifact_id,
                    "body_sha256": bodies[artifact_id],
                    "fixture_corpus_sha256": None,
                }
            )
        else:
            records.append(
                {
                    "evidence_record_id": record_id,
                    "slot_id": slots[record_id],
                    "origin": retained.ORIGIN_FIXTURE,
                    "artifact_id": None,
                    "body_sha256": None,
                    "fixture_corpus_sha256": base_digest,
                }
            )
    return {
        "record_kind": retained.INDEX_RECORD_KIND,
        "schema_version": 1,
        "target": {
            "repository_name": transport.REPOSITORY_OWNER + "/" + transport.REPOSITORY_NAME,
            "commit_sha": double.COMMIT_SHA,
        },
        "base_fixture_corpus_sha256": base_digest,
        "materialised_manifest_sha256": "0" * 64,
        "records": records,
    }


def build_retained_set(root: Path, *, base_directory: Path | None = None) -> dict:
    """Run stage 1 into `root` and write the index and the materialised manifest."""
    root = Path(root)
    base_manifest = fixture_run.load_fixture(base_directory or BASE_DIRECTORY)
    opener = double.RecordedOpener()
    fetch = transport.make_fetch(
        token_provider=lambda: double.SYNTHETIC_CLASSIC_TOKEN,
        clock=double.fixed_clock,
        opener=opener,
    )
    retaining = writer.RetainingFetch(fetch, root=root)
    reads = [transport.read_repository(retaining)]
    reads.append(transport.read_commit(retaining, commit_sha=double.COMMIT_SHA))
    tree_sha = reads[1].value["commit"]["tree"]["sha"]
    reads.append(transport.read_tree(retaining, tree_sha=tree_sha))
    for _ in BINDINGS:
        reads.append(transport.read_blob(retaining, blob_sha=double.CI_BLOB_SHA))
    problems = [read.read_error for read in reads if read.read_error is not None]
    if problems:
        raise RuntimeError(f"stage 1 read failed: {problems}")
    texts = {
        record_id: reads[3 + number].value.decode("utf-8")
        for number, (_artifact, _slot, record_id) in enumerate(BINDINGS)
    }
    bodies = {
        artifact_id: writer_record["body_sha256"]
        for artifact_id, writer_record in _provenance(root, retaining.artifact_ids).items()
    }
    index = build_index(base_manifest, texts, bodies)
    materialised = retained.materialise(base_manifest, index, texts)
    materialised_bytes = chain.record_bytes(materialised)
    index["materialised_manifest_sha256"] = chain.sha256_hex(materialised_bytes)
    _write(root / retained.MATERIALISED_DIRNAME / fixture_run.MANIFEST_NAME, materialised_bytes)
    _write(root / retained.INDEX_NAME, chain.record_bytes(index))
    return {
        "root": root,
        "artifact_ids": list(retaining.artifact_ids),
        "opener_requests": list(opener.requests),
        "index": index,
        "base_manifest": base_manifest,
    }


def _provenance(root: Path, artifact_ids: list[str]) -> dict[str, dict]:
    folder = root / retained.RETAINED_RESPONSES_DIRNAME
    return {
        artifact_id: json.loads((folder / f"{artifact_id}.json").read_bytes().decode("utf-8"))
        for artifact_id in artifact_ids
    }
