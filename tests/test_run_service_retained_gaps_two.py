"""CR45R2-C1, W1, W2, W3 (R45-05): the second-round review gaps of the retained path.

What this proves.
* CR45R2-C1 (completes R45-05): every FAILED replay of a manifest that binds a retained set is
  `REPLAY_CORPUS_MISMATCH` unless the supplied set is the bound one, whatever the reason class
  (RUN_RAISED_UNEXPECTEDLY, PACKAGE_PUBLISH_REFUSED, BOUND_FILES_CHANGED_DURING_RUN,
  RUN_INTERRUPTED_AFTER_CONSUMPTION); over the bound set it is `()`. A BLOCKED resume-drift stop
  is not guarded: it replays `()` over the changed set (T-45-64).
* CR45R2-W1 (completes R45-05): the retained-alias check reads `records` and `supplied` and
  normalises a source as the slot check does (prefix without case, `/`-split lower-cased
  segments), so `fixture:Retained/`, `fixture:RETAINED/`, `fixture:./retained/`,
  `fixture:/retained/` and a `supplied` alias are each refused at acceptance, exit 35, nothing
  written.
* CR45R2-W2 (an orchestrator selection, not a developer ruling): a retained set whose index has no
  RETAINED_GITHUB_RESPONSE entry is refused with `RETAINED_RESPONSE_UNBOUND`.
* CR45R2-W3 (an orchestrator selection, not a developer ruling): the verifier turns an uncoded
  read error into `RETAINED_SET_UNREADABLE`, and replay of a fixture-only run given a set is
  `REPLAY_CORPUS_MISMATCH`, never a traceback.
* Five `test_<rule>_is_load_bearing` tests plus the BLOCKED dispatch disarm (S10): the planted case
  is refused; a second `pytest.MonkeyPatch()` rebinds the one rule and the case is not refused;
  the patch is undone in `finally` and the case is refused again. No tracked file is edited.

What this does not prove. It does not prove CR45R2-I1..I3 (carried, not selected), the gate tests
or the set verifier on a good set. It adds no code, count or pin: `RETAINED_CAUSE_CODES` stays 14
and `REPLAY_FINDING_CODES` 13. The corpus under every set is the Phase 30 synthetic corpus
`tests/fixtures/demo1b/transport/recorded_responses.json` (its own `$comment`: authored for
fixture use only, never a live capture). The origin label `RETAINED_GITHUB_RESPONSE` means
"retained through the transport fetch seam", and is never "obtained from GitHub".

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_run_service_retained_gaps_two.py
"""

from __future__ import annotations

import json
import sys
import types
from pathlib import Path
from typing import Final

import pytest
import run_service_retained_stage1 as stage1
from demo3_fixture_run_corpus import CLEAN_DIRECTORY
from test_run_service_entry import _case, _files_under, _run
from test_run_service_replay import _replay
from test_run_service_resume import _next
from test_run_service_retained_recovery import _other_set, _resumed
from test_run_service_retained_recovery import _set as _recovery_set

import hayes_verify.demo3_fixture_run as fixture_run
import hayes_verify.run_service_entry as entry
import hayes_verify.run_service_store as store
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_retained as retained

REFUSED_BEFORE_A_RUN: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE"
CORPUS_MISMATCH: Final[tuple[str, ...]] = ("REPLAY_CORPUS_MISMATCH",)
UNREBUILDABLE: Final[tuple[str, ...]] = ("REPLAY_PACKAGE_UNREBUILDABLE",)
RETAINED_VARIANT_PACKAGE: Final[str] = (
    "32924ff632642a1114e65ad99a2be6fa206963d997bddd922e59c2e7d60c6bf7"
)
ZERO_SET_SHA256: Final[str] = "08276b066e2e5bb4562b6abb26efa56f0b2d827928fe6c4a77a7c931eda8481f"
BLOCKED_SET_SHA256: Final[str] = "97cf9d45282d0a3f96247f40dd5feead5ebb633ede0d9366f97a5ea0dfb95180"

VARIANTS: Final[dict] = {
    "Retained": lambda source: source.replace("fixture:retained/", "fixture:Retained/"),
    "RETAINED": lambda source: source.replace("fixture:retained/", "fixture:RETAINED/"),
    "dot": lambda source: source.replace("fixture:retained/", "fixture:./retained/"),
    "slash": lambda source: source.replace("fixture:retained/", "fixture:/retained/"),
}


def _set(tmp_path: Path, name: str, bindings: object = None) -> Path:
    """A stage-1 set; `bindings` narrows (or empties) the recorded reads."""
    shrink = pytest.MonkeyPatch()
    try:
        if bindings is not None:
            shrink.setattr(stage1, "BINDINGS", bindings)
        return stage1.build_retained_set(tmp_path / name)["root"]
    finally:
        shrink.undo()


def _terminal_cause(envelope: dict, store_root: Path, repository_root: Path) -> str | None:
    _package, terminal_bytes = store.read_sealed_files(
        run_id=envelope["run_id"], store_root=store_root, repository_root=repository_root
    )
    return None if terminal_bytes is None else json.loads(terminal_bytes)["cause_code"]


def _variant_directory(tmp_path: Path, root: Path, name: str) -> Path:
    """A copy of the set's materialised manifest whose retained sources are spelled `name`."""
    directory = tmp_path / ("variant-" + str(len(list(tmp_path.glob("variant-*")))) + "-" + name)
    directory.mkdir()
    manifest = json.loads((root / "materialised" / "manifest.json").read_bytes())
    if name == "supplied":
        for record in manifest["records"]:
            if record["source"].startswith("fixture:retained/"):
                record["source"] = "fixture:" + record["slot_id"].lower()
        manifest["supplied"][0]["source"] = "fixture:retained/x/RESP-0009"
    else:
        for record in manifest["records"]:
            record["source"] = VARIANTS[name](record["source"])
    (directory / "manifest.json").write_bytes(chain.record_bytes(manifest))
    return directory


def _zero_binding_set(tmp_path: Path) -> tuple[Path, dict]:
    shrink = pytest.MonkeyPatch()
    try:
        shrink.setattr(stage1, "BINDINGS", ())
        built = stage1.build_retained_set(tmp_path / "zero")
    finally:
        shrink.undo()
    return built["root"], built["base_manifest"]


def _malformed_set(tmp_path: Path, name: str) -> tuple[Path, dict]:
    """A stage-1 set whose materialised manifest has a non-object record."""
    root = _set(tmp_path, name)
    path = root / "materialised" / "manifest.json"
    manifest = json.loads(path.read_bytes())
    manifest["records"].append("x")
    path.write_bytes(chain.record_bytes(manifest))
    return root, fixture_run.load_fixture(CLEAN_DIRECTORY)


def _refusal_code(root: Path, base: dict) -> str | None:
    try:
        retained.verify_retained_set(root, base)
    except retained.RetainedSetRefusedError as refusal:
        return refusal.code
    return None


# CR45R3-W1 (45-REVIEW-3.md): the eight replacements of `fixture:retained/` that escaped the
# lower-cased segment check. D49-10 refuses each through the allowlist or the normalised segment.
LOOK_ALIKE_VARIANTS: Final[tuple[str, ...]] = (
    "fixture: retained/",
    "fixture:retained /",
    "fixture:retained./",
    "fixture:retained_/",
    "fixture:re-tained/",
    "fixture:retained\u200b/",
    "fixture:ret\u0430ined/",
    "fixture:retained%2F/",
)
ALLOWLIST_TEXT: Final[str] = "fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*"
RUN_FIXTURE_MANIFESTS: Final[tuple[Path, ...]] = tuple(
    Path(__file__).resolve().parent / "demo3_run_fixtures" / name / "manifest.json"
    for name in ("clean", "mismatch")
)


def _look_alike_directory(tmp_path: Path, root: Path, spelling: str) -> Path:
    """A copy of the set's materialised manifest whose `fixture:retained/` prefixes are spelled
    `spelling`, built as `_variant_directory` builds a variant."""
    number = len(list(tmp_path.glob("look-alike-*")))
    directory = tmp_path / f"look-alike-{number}"
    directory.mkdir()
    manifest = json.loads((root / "materialised" / "manifest.json").read_bytes())
    for record in manifest["records"]:
        record["source"] = record["source"].replace("fixture:retained/", spelling)
    (directory / "manifest.json").write_bytes(chain.record_bytes(manifest))
    return directory


def _deep_set(tmp_path: Path, name: str) -> tuple[Path, dict]:
    """A stage-1 set whose materialised manifest nests arrays far past the recursion limit."""
    built = stage1.build_retained_set(tmp_path / name)
    depth = sys.getrecursionlimit() * 100
    nested = ("[" * depth + "]" * depth).encode("ascii")
    (built["root"] / "materialised" / "manifest.json").write_bytes(nested)
    return built["root"], built["base_manifest"]


# ---------------------------------------------------------------------------------------------
# CR45R2-W1: alias spellings and the supplied list
# ---------------------------------------------------------------------------------------------


def test_a_retained_alias_variant_is_recognised(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    assert retained.carries_retained_alias(fixture_run.load_fixture(CLEAN_DIRECTORY)) is False
    for name in (*VARIANTS, "supplied"):
        manifest = fixture_run.load_fixture(_variant_directory(tmp_path, root, name))
        assert fixture_run.source_slot_problems(manifest) == [], name
        assert retained.carries_retained_alias(manifest) is True, name
    for not_a_manifest in (None, [], {"records": "x"}, {"records": [{"source": 1}]}, {}):
        assert retained.carries_retained_alias(not_a_manifest) is False, not_a_manifest
    assert retained.carries_retained_alias({"supplied": [{"source": "fixture:ok/x"}]}) is False


def test_a_fixture_only_run_over_an_alias_variant_is_refused(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    for name in (*VARIANTS, "supplied"):
        directory = _variant_directory(tmp_path, root, name)
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, fixture_directory=directory)
        assert envelope["terminal_state"] is None and envelope["run_id"] is None, name
        assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, (name, envelope)
        assert entry.exit_code_of(envelope) == 35, name
        assert _files_under(store_root) == [], name


def test_source_names_retained_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    directory = _variant_directory(tmp_path, root, "Retained")
    store_root, repository_root = _case(tmp_path)
    refused = _run(store_root, repository_root, fixture_directory=directory)
    assert refused["reason_code"] == REFUSED_BEFORE_A_RUN, refused
    assert _files_under(store_root) == []
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(
            retained,
            "_source_names_retained",
            lambda source: type(source) is str and source.startswith("fixture:retained/"),
        )
        disarmed_store, disarmed_repository = _case(tmp_path)
        disarmed = _run(disarmed_store, disarmed_repository, fixture_directory=directory)
    finally:
        disarm.undo()
    assert disarmed["terminal_state"] == "SEALED", disarmed
    assert disarmed["package_sha256"] == RETAINED_VARIANT_PACKAGE, disarmed
    restored_store, restored_repository = _case(tmp_path)
    restored = _run(restored_store, restored_repository, fixture_directory=directory)
    assert restored["reason_code"] == REFUSED_BEFORE_A_RUN, restored
    assert _files_under(restored_store) == []
    # D49-10 leg: the HEAD body (lower-cased segment equality only) misses a look-alike.
    dotted = _look_alike_directory(tmp_path, root, "fixture:retained./")
    look_alike = fixture_run.load_fixture(dotted)
    assert retained.carries_retained_alias(look_alike) is True
    head_body = pytest.MonkeyPatch()
    try:
        head_body.setattr(
            retained,
            "_source_names_retained",
            lambda source: type(source) is str
            and source.lower().startswith("fixture:")
            and "retained" in {part.lower() for part in source[len("fixture:") :].split("/")},
        )
        assert retained.carries_retained_alias(look_alike) is False
    finally:
        head_body.undo()
    assert retained.carries_retained_alias(look_alike) is True


def test_fixture_source_look_alikes_are_refused(tmp_path: Path) -> None:
    """D49-10, CR45R3-W1: each of the eight look-alike spellings is a retained alias; stage two of
    a fixture-only call raises RETAINED_OUTER_RECORD_ABSENT, and a fresh run answers exit 35 with
    nothing written."""
    root = _set(tmp_path, "set")
    driven = 0
    for spelling in LOOK_ALIKE_VARIANTS:
        directory = _look_alike_directory(tmp_path, root, spelling)
        manifest = fixture_run.load_fixture(directory)
        assert any(spelling in record["source"] for record in manifest["records"]), spelling
        assert retained.carries_retained_alias(manifest) is True, spelling
        with pytest.raises(retained.RetainedSetRefusedError) as raised:
            entry._stage_two_arguments({"fixture_directory": directory})
        assert raised.value.code == "RETAINED_OUTER_RECORD_ABSENT", spelling
        store_root, repository_root = _case(tmp_path)
        envelope = _run(store_root, repository_root, fixture_directory=directory)
        assert envelope["terminal_state"] is None and envelope["run_id"] is None, spelling
        assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, (spelling, envelope)
        assert entry.exit_code_of(envelope) == 35, spelling
        assert _files_under(store_root) == [], spelling
        driven += 1
    assert driven == 8


def test_every_existing_fixture_source_passes_the_allowlist() -> None:
    """D49-10: the 24 distinct `fixture:` sources of the two run-service fixture manifests are
    not retained aliases (case kept: `README.md`, `CODEOWNERS` and `.github/...` pass)."""
    sources = set()
    for path in RUN_FIXTURE_MANIFESTS:
        manifest = json.loads(path.read_bytes().decode("utf-8"))
        for key in ("records", "supplied"):
            for item in manifest.get(key, []):
                source = item.get("source")
                if type(source) is str and source.startswith("fixture:"):
                    sources.add(source)
    assert len(sources) == 24, sorted(sources)
    for source in sorted(sources):
        assert retained._source_names_retained(source) is False, source


def test_the_alias_normaliser_docstring_states_the_allowlist() -> None:
    """D49-10, HRET-02: both docstrings state the allowlist and the normalised-segment rule, and
    neither claims "any spelling"."""
    assert retained._FIXTURE_SOURCE_ALLOWLIST == ALLOWLIST_TEXT
    for function in (retained._source_names_retained, retained.carries_retained_alias):
        text = " ".join(function.__doc__.split())
        assert ALLOWLIST_TEXT in text, function.__name__
        assert "retained" in text, function.__name__
        assert "stripped of `.`, `_` and `-`" in text, function.__name__
        assert "any spelling" not in text, function.__name__


# ---------------------------------------------------------------------------------------------
# CR45R2-W2: a set that serves no record
# ---------------------------------------------------------------------------------------------


def test_a_set_that_serves_no_record_is_refused(tmp_path: Path) -> None:
    root, base = _zero_binding_set(tmp_path)
    assert retained.retained_set_sha256(root) == ZERO_SET_SHA256
    assert _refusal_code(root, base) == "RETAINED_RESPONSE_UNBOUND"
    store_root, repository_root = _case(tmp_path)
    envelope = _run(store_root, repository_root, retained_set_directory=root)
    assert envelope["terminal_state"] is None and envelope["run_id"] is None, envelope
    assert envelope["reason_code"] == REFUSED_BEFORE_A_RUN, envelope
    assert entry.exit_code_of(envelope) == 35
    assert _files_under(store_root) == []


def test_set_serves_a_record_is_load_bearing(tmp_path: Path) -> None:
    root, base = _zero_binding_set(tmp_path)
    assert _refusal_code(root, base) == "RETAINED_RESPONSE_UNBOUND"
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "_set_serves_a_record", lambda _entries: True)
        view = retained.verify_retained_set(root, base)
    finally:
        disarm.undo()
    assert view["retained_set_sha256"] == ZERO_SET_SHA256
    assert _refusal_code(root, base) == "RETAINED_RESPONSE_UNBOUND"


# ---------------------------------------------------------------------------------------------
# CR45R2-W3: a malformed set is a coded refusal
# ---------------------------------------------------------------------------------------------


def test_a_malformed_set_is_a_coded_refusal(tmp_path: Path) -> None:
    root, base = _malformed_set(tmp_path, "bad")
    assert _refusal_code(root, base) == "RETAINED_SET_UNREADABLE"


def test_the_verifier_read_error_conversion_is_load_bearing(tmp_path: Path) -> None:
    root, base = _malformed_set(tmp_path, "bad")
    assert _refusal_code(root, base) == "RETAINED_SET_UNREADABLE"
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "_READ_ERRORS", ())
        with pytest.raises(TypeError):
            retained.verify_retained_set(root, base)
    finally:
        disarm.undo()
    assert _refusal_code(root, base) == "RETAINED_SET_UNREADABLE"


def test_deeply_nested_retained_json_is_unreadable_not_a_traceback(tmp_path: Path) -> None:
    """CR45-I4, CR45R3-I1, D49-11: JSON nested past the recursion limit is
    RETAINED_SET_UNREADABLE."""
    root, base = _deep_set(tmp_path, "deep")
    assert _refusal_code(root, base) == "RETAINED_SET_UNREADABLE"


def test_the_recursion_error_conversion_is_load_bearing(tmp_path: Path) -> None:
    """S9: with `_READ_ERRORS` rebound to the six entries without RecursionError, the deep set
    escapes as RecursionError; restored, it is coded again."""
    root, base = _deep_set(tmp_path, "deep")
    assert _refusal_code(root, base) == "RETAINED_SET_UNREADABLE"
    six = tuple(error for error in retained._READ_ERRORS if error is not RecursionError)
    assert len(six) == 6
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(retained, "_READ_ERRORS", six)
        with pytest.raises(RecursionError):
            retained.verify_retained_set(root, base)
    finally:
        disarm.undo()
    assert _refusal_code(root, base) == "RETAINED_SET_UNREADABLE"


# ---------------------------------------------------------------------------------------------
# CR45R2-C1: every FAILED class of a retained run needs its bound set
# ---------------------------------------------------------------------------------------------


def _failed_retained_run(tmp_path: Path, root: Path, kind: str) -> tuple[Path, Path, dict]:
    """A retained run of the given FAILED class, built by the plants measured at planning."""
    store_root, repository_root = _case(tmp_path)
    patch = pytest.MonkeyPatch()
    try:
        if kind == "raised":

            def boom(**_arguments: object) -> object:
                raise RuntimeError("planted")

            patch.setattr(entry, "_acquire_document", boom)
        elif kind == "publish":

            def refusing(*_arguments: object, **_keywords: object) -> object:
                raise store.StoreRefusedError("STORE_WRITE_FAILED", detail="planted")

            patch.setattr(store, "publish_package", refusing)
        elif kind == "bound":
            original = entry._acquire_document

            def wrapping(**arguments: object) -> object:
                document = original(**arguments)
                patch.setattr(entry, "_bound_files_unchanged", lambda _run: False)
                return document

            patch.setattr(entry, "_acquire_document", wrapping)
        elif kind == "interrupted":
            original_append = store.append_event

            def refusing_acquiring(**keywords: object) -> object:
                if keywords["entered_state"] == "ACQUIRING":
                    raise store.StoreRefusedError("STORE_WRITE_FAILED", detail="planted")
                return original_append(**keywords)

            patch.setattr(store, "append_event", refusing_acquiring)
        envelope = _run(store_root, repository_root, retained_set_directory=root)
    finally:
        patch.undo()
    if kind == "interrupted":
        assert envelope["reason_code"] == "STORE_WRITE_FAILED", envelope
        assert envelope["terminal_state"] is None, envelope
        envelope = _next(store_root, repository_root, retained_set_directory=root)
    return store_root, repository_root, envelope


FAILED_CLASSES: Final[tuple] = (
    ("raised", "SVC_RUN_RAISED_UNEXPECTEDLY", None),
    ("publish", "SVC_PACKAGE_PUBLISH_REFUSED", "STORE_WRITE_FAILED"),
    ("bound", "SVC_BOUND_FILES_CHANGED_DURING_RUN", None),
    ("interrupted", "SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION", None),
)


@pytest.mark.parametrize(("kind", "reason", "cause"), FAILED_CLASSES)
def test_every_failed_class_of_a_retained_run_needs_its_bound_set(
    tmp_path: Path, kind: str, reason: str, cause: str | None
) -> None:
    root = _set(tmp_path, "set")
    other = _set(tmp_path, "other", stage1.BINDINGS[:1])
    empty = tmp_path / "empty"
    empty.mkdir()
    store_root, repository_root, envelope = _failed_retained_run(tmp_path, root, kind)
    assert envelope["terminal_state"] == "FAILED", envelope
    assert envelope["reason_code"] == reason, envelope
    assert _terminal_cause(envelope, store_root, repository_root) == cause
    run_id = envelope["run_id"]
    assert _replay(store_root, repository_root, run_id, retained_set_directory=root) == ()
    for name, found in (
        ("other", _replay(store_root, repository_root, run_id, retained_set_directory=other)),
        ("none", _replay(store_root, repository_root, run_id)),
        ("empty", _replay(store_root, repository_root, run_id, retained_set_directory=empty)),
    ):
        assert found == CORPUS_MISMATCH, (name, found)


def test_the_failed_replay_guard_is_load_bearing(tmp_path: Path) -> None:
    root = _set(tmp_path, "set")
    other = _set(tmp_path, "other", stage1.BINDINGS[:1])
    empty = tmp_path / "empty"
    empty.mkdir()
    store_root, repository_root, envelope = _failed_retained_run(tmp_path, root, "raised")
    run_id = envelope["run_id"]
    refused = _replay(store_root, repository_root, run_id, retained_set_directory=other)
    assert refused == CORPUS_MISMATCH
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_replay_retained_matches", lambda *_a, **_k: True)
        disarmed_other = _replay(store_root, repository_root, run_id, retained_set_directory=other)
        disarmed_empty = _replay(store_root, repository_root, run_id, retained_set_directory=empty)
    finally:
        disarm.undo()
    assert disarmed_other == () and disarmed_empty == ()
    restored = _replay(store_root, repository_root, run_id, retained_set_directory=other)
    assert restored == CORPUS_MISMATCH


# ---------------------------------------------------------------------------------------------
# CR45R2-W3 (replay): a set supplied for a run that binds none
# ---------------------------------------------------------------------------------------------


def _unusable_corpus(tmp_path: Path) -> Path:
    unusable = tmp_path / "unusable"
    unusable.mkdir()
    manifest = json.loads((CLEAN_DIRECTORY / "manifest.json").read_bytes())
    manifest["supplied"] = manifest["supplied"][1:]
    (unusable / "manifest.json").write_bytes(chain.record_bytes(manifest))
    return unusable


def test_a_set_supplied_for_a_fixture_only_run_is_a_corpus_mismatch(tmp_path: Path) -> None:
    good = _set(tmp_path, "good")
    bad, _base = _malformed_set(tmp_path, "bad")
    store_root, repository_root = _case(tmp_path)
    sealed = _run(store_root, repository_root)
    assert sealed["terminal_state"] == "SEALED", sealed
    run_id = sealed["run_id"]
    assert _replay(store_root, repository_root, run_id) == ()
    for found in (
        _replay(store_root, repository_root, run_id, retained_set_directory=good),
        _replay(store_root, repository_root, run_id, retained_set_directory=bad),
        _replay(store_root, repository_root, run_id, retained_set_directory=tmp_path / "nothing"),
    ):
        assert found == CORPUS_MISMATCH, found
    unusable = _unusable_corpus(tmp_path)
    failed_store, failed_repository = _case(tmp_path)
    skip = pytest.MonkeyPatch()
    try:
        skip.setattr(entry, "_pre_run_applicability_refusal", lambda *_a, **_k: None)
        failed = _run(failed_store, failed_repository, fixture_directory=unusable)
    finally:
        skip.undo()
    assert failed["terminal_state"] == "FAILED", failed
    assert failed["reason_code"] == "SVC_FIXTURE_ASSEMBLY_REFUSED", failed
    assert _terminal_cause(failed, failed_store, failed_repository) == "FIXTURE_MANIFEST_UNUSABLE"
    failed_id = failed["run_id"]
    kept = {"fixture_directory": unusable}
    assert _replay(failed_store, failed_repository, failed_id, **kept) == ()
    for directory in (good, bad):
        found = _replay(
            failed_store, failed_repository, failed_id, retained_set_directory=directory, **kept
        )
        assert found == CORPUS_MISMATCH, found


def test_replay_retained_matches_null_binding_is_load_bearing(tmp_path: Path) -> None:
    bad, _base = _malformed_set(tmp_path, "bad")
    store_root, repository_root = _case(tmp_path)
    run_id = _run(store_root, repository_root)["run_id"]
    refused = _replay(store_root, repository_root, run_id, retained_set_directory=bad)
    assert refused == CORPUS_MISMATCH
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "_replay_retained_matches", lambda *_a, **_k: True)
        disarmed = _replay(store_root, repository_root, run_id, retained_set_directory=bad)
    finally:
        disarm.undo()
    assert disarmed == UNREBUILDABLE
    restored = _replay(store_root, repository_root, run_id, retained_set_directory=bad)
    assert restored == CORPUS_MISMATCH


# ---------------------------------------------------------------------------------------------
# T-45-64: a BLOCKED resume-drift stop is not guarded
# ---------------------------------------------------------------------------------------------


def test_a_blocked_retained_replay_is_not_guarded(tmp_path: Path) -> None:
    root = _recovery_set(tmp_path, "set")
    changed = _other_set(tmp_path, "changed")
    envelope, counts = _resumed(tmp_path, root, retained_set_directory=changed)
    store_root, repository_root = envelope["_roots"]
    assert envelope["terminal_state"] == "BLOCKED", envelope
    assert envelope["reason_code"] == "SVC_RESUME_INPUT_CHANGED", envelope
    assert counts == {"_acquire_document": 0, "_rebuild_document": 0}, counts
    assert _terminal_cause(envelope, store_root, repository_root) == "RETAINED_SET_SHA256"
    run_id = envelope["run_id"]
    manifest = json.loads(
        store.read_run(run_id=run_id, store_root=store_root, repository_root=repository_root)[0]
    )
    assert manifest["retained_set_sha256"] == BLOCKED_SET_SHA256
    assert entry._replay_retained_matches(manifest, changed) is False
    honest = _replay(store_root, repository_root, run_id, retained_set_directory=changed)
    assert honest == (), honest
    # The disarm routes BLOCKED through the FAILED dispatch, as a guard extended to BLOCKED would.
    fake = types.SimpleNamespace(
        **{name: getattr(lifecycle, name) for name in dir(lifecycle) if not name.startswith("__")}
    )
    fake.BLOCKED = "NOT_" + lifecycle.BLOCKED
    disarm = pytest.MonkeyPatch()
    try:
        disarm.setattr(entry, "lifecycle", fake)
        disarmed = _replay(store_root, repository_root, run_id, retained_set_directory=changed)
    finally:
        disarm.undo()
    assert disarmed == CORPUS_MISMATCH, disarmed
    restored = _replay(store_root, repository_root, run_id, retained_set_directory=changed)
    assert restored == (), restored
