"""The retained-set verifier and materialiser of the run service (D45-02, D45-05..07, D45-09).

What it decides. Given one retained-set directory, `verify_retained_set` decides whether every
evidence record the set presents as retained is bound one to one to a retained response, and
whether two digest equalities hold: the stored body of each response equals its recorded
`body_sha256` (equality 1), and the base64 content decoded from a blob body hashes to the
`content_sha256` the fixture-run code derives from the stored materialised record (equality 2).
It also rebuilds the materialised manifest from the base manifest, the index and the decoded
texts, and demands the stored bytes equal the rebuilt bytes. A blob that does not decode to UTF-8
is refused, never coerced.

What it touches. It reads files only (`Path.read_bytes`, `Path.iterdir`, `is_file`, `is_dir`,
`is_symlink`, `is_junction`). It reads no clock, no environment and no module location, and it
reaches no network, process or writing call. It imports no transport module, and its only
first-party imports are the fixture-run module and the chain module.

The layout of a set `DIR`, exactly these entries and nothing else, with no link anywhere:
`DIR/retained_responses/RESP-nnnn.body` and `RESP-nnnn.json` (written by the retained-response
writer, contiguous from `RESP-0001`), `DIR/retained_index.json` and
`DIR/materialised/manifest.json`. The materialised manifest is part of the set (R45 Q1), so stage 2
writes nothing: `retained_set_sha256` covers the bodies, the provenance json, the index and the
materialised manifest.

Origin labels. The corpus a test set is built from is the Phase 30 synthetic one (its own
`$comment`: authored for fixture use only, never a live capture). The label
`RETAINED_GITHUB_RESPONSE` means "retained through the transport fetch seam" and
never "obtained from GitHub". `FIXTURE_SUPPLIED` marks every record the set does not serve.

Why `decode_base64` is hand-written. The entry's closure pins its standard-library top-level
names, and the base64 and binascii modules are not among them; a change to that pinned set would
be a developer decision. The decoder is strict and is cross-checked against the standard library
in `tests/test_run_service_retained.py`.

Cause codes are `cause_code`s under the existing fixture-assembly refusal reason (R45 Q3); no
reason code is added here.

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained.py tests/test_run_service_retained_refusals.py \\
        tests/test_run_service_retained_closure.py
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Final

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import run_service_chain as chain

RETAINED_RESPONSES_DIRNAME: Final[str] = "retained_responses"
INDEX_NAME: Final[str] = "retained_index.json"
MATERIALISED_DIRNAME: Final[str] = "materialised"
INDEX_RECORD_KIND: Final[str] = "RUN_SERVICE_RETAINED_INDEX"
SET_DIGEST_RECORD_KIND: Final[str] = "RUN_SERVICE_RETAINED_SET_DIGEST"
ORIGIN_RETAINED: Final[str] = "RETAINED_GITHUB_RESPONSE"
ORIGIN_FIXTURE: Final[str] = "FIXTURE_SUPPLIED"
RETAINED_SOURCE_PREFIX: Final[str] = "fixture:retained/"
WORKFLOW_SLOTS: Final[tuple[str, ...]] = (
    "S033_WORKFLOW_BLOB",
    "S039_WORKFLOW_BLOB",
    "S042_WORKFLOW_BLOB",
)
WORKFLOW_PATH_PATTERN: Final[str] = "\\.github/workflows/[^/]+\\.ya?ml"
API_PREFIX: Final[str] = "https://api.github.com/repos/"
TARGET_URL_PREFIX: Final[str] = "https://github.com/"

RETAINED_SET_UNREADABLE: Final[str] = "RETAINED_SET_UNREADABLE"
RETAINED_RESPONSE_NOT_CONTIGUOUS: Final[str] = "RETAINED_RESPONSE_NOT_CONTIGUOUS"
RETAINED_BODY_DIGEST_MISMATCH: Final[str] = "RETAINED_BODY_DIGEST_MISMATCH"
RETAINED_CONTENT_NOT_UTF8: Final[str] = "RETAINED_CONTENT_NOT_UTF8"
RETAINED_BLOB_SHA_MISMATCH: Final[str] = "RETAINED_BLOB_SHA_MISMATCH"
RETAINED_RECORD_WITHOUT_RESPONSE: Final[str] = "RETAINED_RECORD_WITHOUT_RESPONSE"
RETAINED_RESPONSE_UNBOUND: Final[str] = "RETAINED_RESPONSE_UNBOUND"
RETAINED_SLOT_NOT_DERIVED: Final[str] = "RETAINED_SLOT_NOT_DERIVED"
RETAINED_CONTENT_DIGEST_MISMATCH: Final[str] = "RETAINED_CONTENT_DIGEST_MISMATCH"
RETAINED_MATERIALISED_MANIFEST_DIFFERS: Final[str] = "RETAINED_MATERIALISED_MANIFEST_DIFFERS"
RETAINED_BASE_FIXTURE_DIFFERS: Final[str] = "RETAINED_BASE_FIXTURE_DIFFERS"
RETAINED_TARGET_MISMATCH: Final[str] = "RETAINED_TARGET_MISMATCH"
RETAINED_SET_BINDING_DIFFERS: Final[str] = "RETAINED_SET_BINDING_DIFFERS"
RETAINED_OUTER_RECORD_ABSENT: Final[str] = "RETAINED_OUTER_RECORD_ABSENT"

RETAINED_CAUSE_CODES: Final[tuple[str, ...]] = (
    RETAINED_SET_UNREADABLE,
    RETAINED_RESPONSE_NOT_CONTIGUOUS,
    RETAINED_BODY_DIGEST_MISMATCH,
    RETAINED_CONTENT_NOT_UTF8,
    RETAINED_BLOB_SHA_MISMATCH,
    RETAINED_RECORD_WITHOUT_RESPONSE,
    RETAINED_RESPONSE_UNBOUND,
    RETAINED_SLOT_NOT_DERIVED,
    RETAINED_CONTENT_DIGEST_MISMATCH,
    RETAINED_MATERIALISED_MANIFEST_DIFFERS,
    RETAINED_BASE_FIXTURE_DIFFERS,
    RETAINED_TARGET_MISMATCH,
    RETAINED_SET_BINDING_DIFFERS,
    RETAINED_OUTER_RECORD_ABSENT,
)

_RESPONSE_FILE_PATTERN: Final[str] = "RESP-[0-9]{4}\\.(body|json)"
_ARTIFACT_PATTERN: Final[str] = "RESP-[0-9]{4}"
_DIGEST_PATTERN: Final[str] = "[0-9a-f]{64}"
_SHA_PATTERN: Final[str] = "[0-9a-f]{40}"
_NAME_PATTERN: Final[str] = "[A-Za-z0-9._-]+/[A-Za-z0-9._-]+"
_TARGET_PATTERN: Final[str] = "([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+)"
_INDEX_KEYS: Final[frozenset[str]] = frozenset(
    {
        "record_kind",
        "schema_version",
        "target",
        "base_fixture_corpus_sha256",
        "materialised_manifest_sha256",
        "records",
    }
)
_ENTRY_KEYS: Final[frozenset[str]] = frozenset(
    {
        "evidence_record_id",
        "slot_id",
        "origin",
        "artifact_id",
        "body_sha256",
        "fixture_corpus_sha256",
    }
)
_PROVENANCE_KEYS: Final[frozenset[str]] = frozenset(
    {
        "artifact_id",
        "body_byte_count",
        "body_file",
        "body_sha256",
        "error",
        "headers",
        "method",
        "retrieved_at_utc",
        "status",
        "url",
    }
)
_BASE64_ALPHABET: Final[str] = (
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
)
_BASE64_VALUES: Final[dict[str, int]] = {
    character: value for value, character in enumerate(_BASE64_ALPHABET)
}
_FIXTURE_SOURCE_ALLOWLIST: Final[str] = "fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*"
# RecursionError: JSON nested past the recursion limit is a coded refusal (CR45-I4, CR45R3-I1).
_READ_ERRORS: Final[tuple[type[BaseException], ...]] = (
    OSError,
    ValueError,
    KeyError,
    TypeError,
    AttributeError,
    UnicodeError,
    RecursionError,
)


class RetainedSetRefusedError(fixture_run.FixtureRunRefusedError):
    """A refusal of one retained set. `code` is one of `RETAINED_CAUSE_CODES`; the detail is a
    fixed phrase plus an artifact id or slot id, never a path."""


def _refuse(code: str, detail: str) -> RetainedSetRefusedError:
    return RetainedSetRefusedError(code, detail)


# ---------------------------------------------------------------------------------------------
# Decoding
# ---------------------------------------------------------------------------------------------


def decode_base64(text: str) -> bytes | None:
    """The bytes of a strict standard-alphabet base64 text, or None.

    Only `\\n` is removed. The length must be a multiple of 4, every character must be in the
    standard alphabet, at most two `=` may close the text, and the padding bits must be zero.
    A `\\n` is removed wherever it occurs, so `"QQ=\\n="` decodes and a text of only newlines
    decodes to empty bytes (CR45-I1).
    """
    if type(text) is not str:
        return None
    body = "".join(text.split("\n"))
    if len(body) % 4 != 0:
        return None
    padding = len(body) - len(body.rstrip("="))
    if padding > 2:
        return None
    data = body[: len(body) - padding]
    if any(character not in _BASE64_VALUES for character in data):
        return None
    values = [_BASE64_VALUES[character] for character in data]
    decoded = bytearray()
    for start in range(0, len(values) - (4 if padding else 0), 4):
        group = values[start : start + 4]
        number = (group[0] << 18) | (group[1] << 12) | (group[2] << 6) | group[3]
        decoded += bytes([(number >> 16) & 255, (number >> 8) & 255, number & 255])
    if padding:
        group = values[len(values) - (4 - padding) :]
        if padding == 1:
            number = (group[0] << 12) | (group[1] << 6) | group[2]
            if number & 3 != 0:
                return None
            decoded += bytes([(number >> 10) & 255, (number >> 2) & 255])
        else:
            number = (group[0] << 6) | group[1]
            if number & 15 != 0:
                return None
            decoded += bytes([(number >> 4) & 255])
    return bytes(decoded)


# ---------------------------------------------------------------------------------------------
# The predicates; each returns True when its condition holds
# ---------------------------------------------------------------------------------------------


def _is_link(path: Path) -> bool:
    return path.is_symlink() or path.is_junction()


def _names(path: Path) -> list[str] | None:
    try:
        return sorted(child.name for child in path.iterdir())
    except OSError:
        return None


def _layout_is_exact(directory: Path) -> bool:
    root = Path(directory)
    try:
        if _is_link(root) or not root.is_dir():
            return False
        expected = sorted([INDEX_NAME, MATERIALISED_DIRNAME, RETAINED_RESPONSES_DIRNAME])
        if _names(root) != expected:
            return False
        index = root / INDEX_NAME
        if _is_link(index) or not index.is_file():
            return False
        materialised = root / MATERIALISED_DIRNAME
        if _is_link(materialised) or not materialised.is_dir():
            return False
        if _names(materialised) != [fixture_run.MANIFEST_NAME]:
            return False
        manifest = materialised / fixture_run.MANIFEST_NAME
        if _is_link(manifest) or not manifest.is_file():
            return False
        responses = root / RETAINED_RESPONSES_DIRNAME
        if _is_link(responses) or not responses.is_dir():
            return False
        for child in sorted(responses.iterdir()):
            if _is_link(child) or not child.is_file():
                return False
            if re.fullmatch(_RESPONSE_FILE_PATTERN, child.name) is None:
                return False
    except OSError:
        return False
    return True


def _responses_are_contiguous(directory: Path) -> bool:
    names = _names(Path(directory) / RETAINED_RESPONSES_DIRNAME)
    if names is None:
        return False
    bodies = sorted(int(name[5:9]) for name in names if name.endswith(".body"))
    records = sorted(int(name[5:9]) for name in names if name.endswith(".json"))
    return len(bodies) >= 1 and bodies == records == list(range(1, len(bodies) + 1))


def _body_digest_matches(body: bytes, record: dict) -> bool:
    return (
        hashlib.sha256(body).hexdigest() == record["body_sha256"]
        and len(body) == record["body_byte_count"]
    )


def _decodes_as_utf8(data: bytes) -> bool:
    try:
        data.decode("utf-8")
    except UnicodeError:
        return False
    return True


def _blob_sha_matches(data: bytes, url_sha: str, body_sha: object) -> bool:
    digest = hashlib.sha1(b"blob %d\x00" % len(data) + data, usedforsecurity=False).hexdigest()
    return digest == url_sha and digest == body_sha


def _record_has_response(entry: dict, blobs: dict[str, dict]) -> bool:
    held = blobs.get(entry["artifact_id"])
    return held is not None and held["record"]["body_sha256"] == entry["body_sha256"]


def _response_is_bound(blobs: dict[str, dict], entries: list[dict]) -> bool:
    named = [entry["artifact_id"] for entry in entries]
    return all(named.count(artifact_id) == 1 for artifact_id in blobs)


def _slot_is_derived(slot_id: str, blob_sha: str, tree_body: dict) -> bool:
    if slot_id not in WORKFLOW_SLOTS:
        return False
    for node in tree_body["tree"]:
        if (
            isinstance(node, dict)
            and node.get("type") == "blob"
            and node.get("sha") == blob_sha
            and type(node.get("path")) is str
            and re.fullmatch(WORKFLOW_PATH_PATTERN, node["path"]) is not None
        ):
            return True
    return False


def _content_digest_matches(text: str, record: dict) -> bool:
    expected = fixture_run._plain_record(record)["content_sha256"]
    return hashlib.sha256(text.encode("utf-8")).hexdigest() == expected


def _target_matches(repository_name: object, commit_sha: object, target: dict) -> bool:
    return (
        type(repository_name) is str
        and type(commit_sha) is str
        and repository_name == target["repository_name"]
        and commit_sha == target["commit_sha"]
    )


def _source_names_retained(source: object) -> bool:
    """True when a `fixture:` source may name the retained slot (W1, CR45R3-W1, D49-10).

    A non-str, or a source that does not start with `fixture:` once lower-cased, is False. Any
    other source is True when it does not fullmatch `_FIXTURE_SOURCE_ALLOWLIST`
    (`fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*`, ASCII, case kept), or when any `/` segment
    after the `fixture:` prefix equals `retained` once lower-cased and stripped of `.`, `_` and
    `-`. The eight CR45R3-W1 spellings and the four CR45R2-W1 spellings are True; every source of
    the two run-service fixture manifests is False.
    """
    if type(source) is not str or not source.lower().startswith("fixture:"):
        return False
    if re.fullmatch(_FIXTURE_SOURCE_ALLOWLIST, source) is None:
        return True
    for segment in source[len("fixture:") :].split("/"):
        if segment.lower().replace(".", "").replace("_", "").replace("-", "") == "retained":
            return True
    return False


def carries_retained_alias(manifest: object) -> bool:
    """True when a record or a supplied entry has a source `_source_names_retained` holds True:
    one outside `fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*`, or one with a segment that is
    `retained` once lower-cased and stripped of `.`, `_` and `-` (CR45-C1, CR45R2-W1, CR45R3-W1,
    D49-10)."""
    if type(manifest) is not dict:
        return False
    for key in ("records", "supplied"):
        entries = manifest.get(key)
        if type(entries) is not list:
            continue
        for entry in entries:
            if type(entry) is dict and _source_names_retained(entry.get("source")):
                return True
    return False


def _set_serves_a_record(entries: list) -> bool:
    """True when the set serves at least one record (CR45R2-W2, an orchestrator selection)."""
    return len(entries) > 0


def _fixture_entries_match(index: dict) -> bool:
    """Every FIXTURE_SUPPLIED entry names the base fixture the index names (CR45-W3)."""
    return all(
        entry["fixture_corpus_sha256"] == index["base_fixture_corpus_sha256"]
        for entry in index["records"]
        if entry["origin"] == ORIGIN_FIXTURE
    )


def _base_fixture_matches(index: dict, base_manifest: dict) -> bool:
    if index["base_fixture_corpus_sha256"] != fixture_run.fixture_corpus_sha256(base_manifest):
        return False
    if not _fixture_entries_match(index):
        return False
    slots = {
        entry["evidence_record_id"]: entry["slot_id"]
        for key in ("records", "supplied")
        for entry in base_manifest[key]
    }
    held = {entry["evidence_record_id"]: entry["slot_id"] for entry in index["records"]}
    return held == slots


def _materialised_bytes_match(stored: bytes, rebuilt: bytes, index: dict) -> bool:
    return stored == rebuilt and hashlib.sha256(stored).hexdigest() == (
        index["materialised_manifest_sha256"]
    )


def _set_digest_matches(computed: str, recorded: object) -> bool:
    return computed == recorded


def _package_binding_matches(package_digest: object, index_digest: object) -> bool:
    return package_digest == index_digest


# ---------------------------------------------------------------------------------------------
# Reading
# ---------------------------------------------------------------------------------------------


def _json_of(raw: bytes, detail: str) -> object:
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeError, ValueError) as exc:
        raise _refuse(RETAINED_SET_UNREADABLE, detail) from exc


def _read(path: Path, detail: str) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise _refuse(RETAINED_SET_UNREADABLE, detail) from exc


def _set_files(directory: Path) -> list[tuple[str, Path]]:
    root = Path(directory)
    files = [
        (INDEX_NAME, root / INDEX_NAME),
        (
            MATERIALISED_DIRNAME + "/" + fixture_run.MANIFEST_NAME,
            root / MATERIALISED_DIRNAME / fixture_run.MANIFEST_NAME,
        ),
    ]
    names = _names(root / RETAINED_RESPONSES_DIRNAME) or []
    files += [
        (RETAINED_RESPONSES_DIRNAME + "/" + name, root / RETAINED_RESPONSES_DIRNAME / name)
        for name in names
    ]
    return sorted(files)


def _set_digest_of(contents: list[tuple[str, bytes]]) -> str:
    """The set digest over named bytes: one document of `[name, sha256]`, sorted by name."""
    files = [[name, hashlib.sha256(data).hexdigest()] for name, data in sorted(contents)]
    document = {"record_kind": SET_DIGEST_RECORD_KIND, "files": files}
    return hashlib.sha256(chain.record_bytes(document)).hexdigest()


def retained_set_sha256(directory: Path) -> str:
    """The digest of every file of a retained set, by relative posix name, sorted."""
    if not _layout_is_exact(directory):
        raise _refuse(RETAINED_SET_UNREADABLE, "the retained set layout is not exact")
    if not _responses_are_contiguous(directory):
        raise _refuse(RETAINED_RESPONSE_NOT_CONTIGUOUS, "the retained responses are not contiguous")
    contents = [
        (name, _read(path, "a retained file is unreadable")) for name, path in _set_files(directory)
    ]
    return _set_digest_of(contents)


def _is_digest(value: object) -> bool:
    return type(value) is str and re.fullmatch(_DIGEST_PATTERN, value) is not None


def _index_shape_ok(index: object) -> bool:
    if type(index) is not dict or set(index) != _INDEX_KEYS:
        return False
    if index["record_kind"] != INDEX_RECORD_KIND:
        return False
    if not (type(index["schema_version"]) is int and index["schema_version"] == 1):
        return False
    target = index["target"]
    if type(target) is not dict or set(target) != {"repository_name", "commit_sha"}:
        return False
    if type(target["repository_name"]) is not str or type(target["commit_sha"]) is not str:
        return False
    if re.fullmatch(_NAME_PATTERN, target["repository_name"]) is None:
        return False
    if re.fullmatch(_SHA_PATTERN, target["commit_sha"]) is None:
        return False
    if not _is_digest(index["base_fixture_corpus_sha256"]):
        return False
    if not _is_digest(index["materialised_manifest_sha256"]):
        return False
    records = index["records"]
    if type(records) is not list or not records:
        return False
    identifiers = []
    for entry in records:
        if type(entry) is not dict or set(entry) != _ENTRY_KEYS:
            return False
        if type(entry["evidence_record_id"]) is not str or type(entry["slot_id"]) is not str:
            return False
        identifiers.append(entry["evidence_record_id"])
        if entry["origin"] == ORIGIN_RETAINED:
            if type(entry["artifact_id"]) is not str:
                return False
            if re.fullmatch(_ARTIFACT_PATTERN, entry["artifact_id"]) is None:
                return False
            if not _is_digest(entry["body_sha256"]) or entry["fixture_corpus_sha256"] is not None:
                return False
        elif entry["origin"] == ORIGIN_FIXTURE:
            if entry["artifact_id"] is not None or entry["body_sha256"] is not None:
                return False
            if not _is_digest(entry["fixture_corpus_sha256"]):
                return False
        else:
            return False
    return identifiers == sorted(set(identifiers))


def _provenance_reads_ok(record: dict) -> bool:
    """The stage-1 writer records `status` 200 (an int) and `error` None for each kept read (W4),
    and `method` the str `"GET"` exactly (T-45-62, D49-09)."""
    return (
        type(record["status"]) is int
        and record["status"] == 200
        and record["error"] is None
        and type(record["method"]) is str
        and record["method"] == "GET"
    )


def _read_responses(directory: Path) -> list[dict]:
    """Every response, in order: its id, provenance record and stored body, digest-checked."""
    folder = Path(directory) / RETAINED_RESPONSES_DIRNAME
    names = _names(folder) or []
    count = len([name for name in names if name.endswith(".body")])
    responses = []
    for number in range(1, count + 1):
        artifact_id = f"RESP-{number:04d}"
        body = _read(folder / f"{artifact_id}.body", "a retained body is unreadable")
        record_raw = _read(folder / f"{artifact_id}.json", "a provenance record is unreadable")
        record = _json_of(record_raw, f"the provenance record of {artifact_id} is not json")
        shaped = (
            type(record) is dict
            and set(record) == _PROVENANCE_KEYS
            and record["artifact_id"] == artifact_id
            and record["body_file"] == f"{artifact_id}.body"
            and type(record["url"]) is str
            and type(record["body_sha256"]) is str
            and type(record["body_byte_count"]) is int
        )
        if not shaped:
            raise _refuse(RETAINED_SET_UNREADABLE, f"the provenance record of {artifact_id}")
        if not _provenance_reads_ok(record):
            raise _refuse(RETAINED_SET_UNREADABLE, f"the provenance status of {artifact_id}")
        if not _body_digest_matches(body, record):
            raise _refuse(RETAINED_BODY_DIGEST_MISMATCH, f"the stored body of {artifact_id}")
        responses.append(
            {"artifact_id": artifact_id, "record": record, "raw": body, "record_raw": record_raw}
        )
    return responses


def _parsed(held: dict) -> dict:
    body = _json_of(held["raw"], f"the body of {held['artifact_id']} is not json")
    if type(body) is not dict:
        raise _refuse(RETAINED_SET_UNREADABLE, f"the body of {held['artifact_id']} is no object")
    return body


def _named_responses(responses: list[dict]) -> dict:
    """The repository, commit and tree reads and the blob responses of one repository."""
    unbound = _refuse(RETAINED_RESPONSE_UNBOUND, "the first three responses are not one chain")
    if len(responses) < 3:
        raise unbound
    repository_url = responses[0]["record"]["url"]
    first = re.fullmatch(re.escape(API_PREFIX) + "(" + _NAME_PATTERN + ")", repository_url)
    if first is None:
        raise unbound
    name = first.group(1)
    base = re.escape(API_PREFIX + name)
    commit = re.fullmatch(base + "/commits/(" + _SHA_PATTERN + ")", responses[1]["record"]["url"])
    tree = re.fullmatch(
        base + "/git/trees/(" + _SHA_PATTERN + ")\\?recursive=1", responses[2]["record"]["url"]
    )
    if commit is None or tree is None:
        raise unbound
    commit_body = _parsed(responses[1])
    tree_body = _parsed(responses[2])
    commit_block = commit_body.get("commit")
    tree_block = commit_block.get("tree") if type(commit_block) is dict else None
    tree_sha = tree_block.get("sha") if type(tree_block) is dict else None
    if commit_body.get("sha") != commit.group(1) or tree_sha != tree.group(1):
        raise unbound
    if tree_body.get("sha") != tree.group(1) or type(tree_body.get("tree")) is not list:
        raise unbound
    blobs: dict[str, dict] = {}
    for held in responses[3:]:
        found = re.fullmatch(base + "/git/blobs/(" + _SHA_PATTERN + ")", held["record"]["url"])
        if found is None:
            raise unbound
        blobs[held["artifact_id"]] = {**held, "blob_sha": found.group(1)}
    return {
        "repository_name": name,
        "commit_sha": commit.group(1),
        "tree_body": tree_body,
        "blobs": blobs,
    }


def _record_ids(manifest: dict) -> dict[str, dict]:
    return {entry["evidence_record_id"]: entry for entry in manifest["records"]}


# ---------------------------------------------------------------------------------------------
# Materialising and verifying
# ---------------------------------------------------------------------------------------------


def materialise(base_manifest: dict, index: dict, texts: dict[str, str]) -> dict:
    """The base manifest with the index target and the retained records' text and source."""
    rebuilt = json.loads(json.dumps(base_manifest))
    rebuilt["target"] = {
        "repository_name": index["target"]["repository_name"],
        "commit_sha": index["target"]["commit_sha"],
    }
    entries = {entry["evidence_record_id"]: entry for entry in index["records"]}
    for record in rebuilt["records"]:
        entry = entries.get(record["evidence_record_id"])
        if entry is not None and entry["origin"] == ORIGIN_RETAINED:
            record["content_text"] = texts[record["evidence_record_id"]]
            record["source"] = (
                RETAINED_SOURCE_PREFIX + record["slot_id"].lower() + "/" + entry["artifact_id"]
            )
    return rebuilt


def verify_retained_set(directory: Path, base_manifest: dict) -> dict:
    """Verify one retained set against the base manifest. Raises `RetainedSetRefusedError`.

    An uncoded read error of a malformed set is `RETAINED_SET_UNREADABLE` (CR45R2-W3, an
    orchestrator selection); a coded refusal passes through unchanged.
    """
    try:
        return _verified_view(directory, base_manifest)
    except _READ_ERRORS as exc:
        raise _refuse(RETAINED_SET_UNREADABLE, "the retained set shape") from exc


def _verified_view(directory: Path, base_manifest: dict) -> dict:
    if not _layout_is_exact(directory):
        raise _refuse(RETAINED_SET_UNREADABLE, "the retained set layout is not exact")
    if not _responses_are_contiguous(directory):
        raise _refuse(RETAINED_RESPONSE_NOT_CONTIGUOUS, "the retained responses are not contiguous")
    responses = _read_responses(directory)
    root = Path(directory)
    index_raw = _read(root / INDEX_NAME, "the retained index is unreadable")
    index = _json_of(index_raw, "the retained index is not json")
    if not _index_shape_ok(index) or chain.record_bytes(index) != index_raw:
        raise _refuse(RETAINED_SET_UNREADABLE, "the retained index shape")
    named = _named_responses(responses)
    blobs = named["blobs"]
    retained = [entry for entry in index["records"] if entry["origin"] == ORIGIN_RETAINED]
    if not _set_serves_a_record(retained):
        raise _refuse(RETAINED_RESPONSE_UNBOUND, "the set serves no record")
    for entry in retained:
        if not _record_has_response(entry, blobs):
            raise _refuse(
                RETAINED_RECORD_WITHOUT_RESPONSE, f"record {entry['evidence_record_id']}"
            )
    if not _response_is_bound(blobs, retained):
        raise _refuse(RETAINED_RESPONSE_UNBOUND, "a blob response is not named by one record")
    texts: dict[str, str] = {}
    for entry in retained:
        held = blobs[entry["artifact_id"]]
        content = _parsed(held).get("content")
        data = decode_base64(content)
        if data is None:
            raise _refuse(RETAINED_SET_UNREADABLE, f"the content of {entry['artifact_id']}")
        if not _decodes_as_utf8(data):
            raise _refuse(RETAINED_CONTENT_NOT_UTF8, f"the content of {entry['artifact_id']}")
        if not _blob_sha_matches(data, held["blob_sha"], _parsed(held).get("sha")):
            raise _refuse(RETAINED_BLOB_SHA_MISMATCH, f"the blob of {entry['artifact_id']}")
        if not _slot_is_derived(entry["slot_id"], held["blob_sha"], named["tree_body"]):
            raise _refuse(RETAINED_SLOT_NOT_DERIVED, f"slot {entry['slot_id']}")
        texts[entry["evidence_record_id"]] = data.decode("utf-8", errors="replace")
    if not _target_matches(named["repository_name"], named["commit_sha"], index["target"]):
        raise _refuse(RETAINED_TARGET_MISMATCH, "the index target differs from the responses")
    if not _base_fixture_matches(index, base_manifest):
        raise _refuse(RETAINED_BASE_FIXTURE_DIFFERS, "the base fixture differs from the index")
    stored_path = root / MATERIALISED_DIRNAME / fixture_run.MANIFEST_NAME
    stored_raw = _read(stored_path, "the materialised manifest is unreadable")
    stored = _json_of(stored_raw, "the materialised manifest is not json")
    if type(stored) is not dict or type(stored.get("records")) is not list:
        raise _refuse(RETAINED_SET_UNREADABLE, "the materialised manifest shape")
    stored_records = _record_ids(stored)
    for entry in retained:
        record = stored_records.get(entry["evidence_record_id"])
        if record is None:
            raise _refuse(
                RETAINED_MATERIALISED_MANIFEST_DIFFERS, f"record {entry['evidence_record_id']}"
            )
        if not _content_digest_matches(texts[entry["evidence_record_id"]], record):
            raise _refuse(
                RETAINED_CONTENT_DIGEST_MISMATCH, f"record {entry['evidence_record_id']}"
            )
    origins = {entry["evidence_record_id"]: entry["origin"] for entry in index["records"]}
    for record in stored["records"]:
        stray = origins.get(record["evidence_record_id"]) != ORIGIN_RETAINED
        if record["source"].startswith(RETAINED_SOURCE_PREFIX) and stray:
            raise _refuse(
                RETAINED_RECORD_WITHOUT_RESPONSE, f"record {record['evidence_record_id']}"
            )
    rebuilt = chain.record_bytes(materialise(base_manifest, index, texts))
    if not _materialised_bytes_match(stored_raw, rebuilt, index):
        raise _refuse(RETAINED_MATERIALISED_MANIFEST_DIFFERS, "the materialised manifest bytes")
    contents = [
        (INDEX_NAME, index_raw),
        (MATERIALISED_DIRNAME + "/" + fixture_run.MANIFEST_NAME, stored_raw),
    ]
    for held in responses:
        prefix = RETAINED_RESPONSES_DIRNAME + "/" + held["artifact_id"]
        contents += [(prefix + ".body", held["raw"]), (prefix + ".json", held["record_raw"])]
    # The digest is of the bytes verified above, not of a second read of the directory (W1).
    return {
        "retained_set_sha256": _set_digest_of(contents),
        "target": dict(index["target"]),
        "materialised_manifest_sha256": index["materialised_manifest_sha256"],
        "materialised_directory": root / MATERIALISED_DIRNAME,
        "origins": index["records"],
    }


# ---------------------------------------------------------------------------------------------
# Acceptance and the package binding
# ---------------------------------------------------------------------------------------------


def repository_name_of(target_repository: object) -> str | None:
    """`https://github.com/<o>/<n>` as `<o>/<n>`, None for anything else (D45-06)."""
    if type(target_repository) is not str:
        return None
    found = re.fullmatch(re.escape(TARGET_URL_PREFIX) + _TARGET_PATTERN, target_repository)
    if found is None or found.group(2).endswith(".git"):
        return None
    return found.group(1) + "/" + found.group(2)


def acceptance_problem(
    directory: Path, base_manifest: dict, request: object, bound_digest: str | None = None
) -> str | None:
    """The cause of a refusal of the set or of the request's target, else None. Never raises.

    With `bound_digest` the digest of the one verified view must equal it (CR45-W1).
    """
    try:
        view = verify_retained_set(directory, base_manifest)
    except RetainedSetRefusedError as refusal:
        return refusal.code
    except _READ_ERRORS:
        return RETAINED_SET_UNREADABLE
    try:
        name = repository_name_of(request["target_repository"])
        commit_sha = request["commit_sha"]
    except _READ_ERRORS:
        return RETAINED_TARGET_MISMATCH
    if not _target_matches(name, commit_sha, view["target"]):
        return RETAINED_TARGET_MISMATCH
    if bound_digest is not None and not _set_digest_matches(
        view["retained_set_sha256"], bound_digest
    ):
        return RETAINED_SET_BINDING_DIFFERS
    return None


def package_binding_problem(manifest: object, package: object, directory: object) -> str | None:
    """The cause a package is not bound to the manifest's retained set, else None (D45-03)."""
    try:
        package_digest = package["bindings"]["fixture_corpus_sha256"]
        recorded = manifest["retained_set_sha256"]
        if recorded is None:
            if package_digest == manifest["fixture_corpus_sha256"]:
                return None
            return RETAINED_OUTER_RECORD_ABSENT
        if directory is None:
            return RETAINED_SET_BINDING_DIFFERS
        computed = retained_set_sha256(Path(directory))
        if not _set_digest_matches(computed, recorded):
            return RETAINED_SET_BINDING_DIFFERS
        raw = _read(Path(directory) / INDEX_NAME, "the retained index is unreadable")
        index = _json_of(raw, "the retained index is not json")
        if not _package_binding_matches(package_digest, index["materialised_manifest_sha256"]):
            return RETAINED_SET_BINDING_DIFFERS
    except RetainedSetRefusedError as refusal:
        return refusal.code
    except _READ_ERRORS:
        return RETAINED_SET_UNREADABLE
    return None
