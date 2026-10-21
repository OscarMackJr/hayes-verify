# Phase 43: Terminal Records & the Run Entry - Pattern Map

**Mapped:** 2026-10-20
**Files analyzed:** 20 (2 new src modules, 1 new schema, 2 new committed docs files, 6 new test files,
9 ruled edits to existing files)
**Analogs found:** 20 / 20. Every file has an in-tree analog. The pinned-records file and the terminal
golden are role-matches only, because no committed real-authority record file exists yet.

Binding inputs: D43-01..17 (`43-CONTEXT.md`), R43-01..13 (`43-RULINGS-RESEARCH.md`, which override
`43-RESEARCH.md` where they differ), and `43-RESEARCH.md`. Rulings that change what a pattern says
are flagged **[R43-xx]** inline. Names marked * are discretion recommendations from RESEARCH. They
are not rulings.

---

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/run_service_terminal.py` (NEW, pure) | pure core: builder, accounting, code table, validator | transform (manifest + events + package → record dict; record → findings) | `src/hayes_verify/run_service_chain.py` | exact (same family, same purity contract) |
| `src/hayes_verify/run_service_entry.py` (NEW, impure) | orchestrator + `-m` command + replay | request-response (argv → one JSON line + exit code); drives store file-I/O | `src/hayes_verify/fixture_package_launcher.py` (main/argparse/`__main__`) + `run_service_store.submit_request` `:633-696` (flow) | exact per concern |
| `schemas/run_service_terminal_record.schema.json` (NEW) | contract | closed `oneOf` by `terminal_state` | `schemas/run_service_event.schema.json` (closed `oneOf`) + `schemas/run_service_manifest.schema.json:22-45` (21-id const) + `docs/demo3/EVALUATOR_OUTPUT.schema.json` `$defs/unresolved_condition` | exact |
| `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`* (NEW) | committed pinned data | file-I/O (read-only, digest-pinned) | `docs/demo3/FIXTURE_RUN_PACKAGE.json` (committed canonical record) + `fixture_package_launcher.BOUND_AUTHORITY_BLOB` `:43-45` (pinned constant + "a test compares the two") | role-match |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json`* (NEW) **[R43-09]** only golden added | committed golden | file-I/O | `docs/demo3/FIXTURE_RUN_PACKAGE.json` + `tests/test_demo3_fixture_run_goldens.py` | role-match |
| `tests/test_run_service_terminal.py`* (NEW) | test (unit + schema agreement) | transform | `tests/test_run_service_chain.py` | exact |
| `tests/test_run_service_terminal_gates.py`* (NEW) | test (gate) | static AST | `tests/test_run_service_chain_gates.py` | exact |
| `tests/test_run_service_applicability_pin.py`* (NEW) | test (pin + drift) | file-I/O + local read-only git | `tests/test_demo3_fixture_run_end_to_end.py:123-126` (module-scoped real records) + `tests/test_demo3_fixture_run_goldens.py` | role-match |
| `tests/test_run_service_entry.py`* (NEW) | test (integration, tmp store) | request-response + file-I/O | `tests/test_run_service_store_records.py:79-124` (`_store`, `_submit`) + `tests/test_demo3_fixture_run_launcher.py:104-120` (`_argv`, `_run` over `main`) | exact |
| `tests/test_run_service_entry_gates.py`* (NEW) | test (gate) | static AST + runtime recorder | `tests/test_run_service_store_gates.py:981-992, 1067-1090, 1944-1992` + `tests/test_demo1b_run.py:292-310` + `tests/test_demo3_fixture_run_launcher.py:638-645` | exact per gate |
| `tests/test_run_service_replay.py`* (NEW) | test (integration + golden) | file-I/O | `tests/test_demo3_fixture_run_goldens.py` | exact |
| `schemas/run_service_manifest.schema.json` (RULED EDIT, D43-02) | contract | n/a | itself: the `request_record_sha256` property `:111-117` | exact (self-precedent) |
| `src/hayes_verify/run_service_chain.py` (RULED EDIT, D43-02) | pure core | transform | itself: `MANIFEST_FIELDS` `:102-116`, `manifest_for` `:173-201`, `manifest_is_well_formed` `:320-356` | exact |
| `src/hayes_verify/run_service_store.py` (RULED EDIT, D43-02 + **R43-01**) | impure store | file-I/O | itself: `submit_request` `:633-673`, `append_event` `:567-607`, `read_run` `:610-622` | exact |
| `tests/test_run_service_chain.py` (RULED EDIT, D43-02) | test | n/a | itself | exact |
| `tests/test_run_service_store.py`, `tests/test_run_service_store_records.py` (RULED EDIT, D43-02) | test | n/a | themselves | exact |
| `tests/test_demo1a_profile_boundaries.py` (RULED EDIT, D43-15) | tripwire | n/a | itself: Phase 42 paragraph `:1106-1110`, set `:1114-1143` | exact |
| `tests/suite_shards.json`, `tests/suite_estimates.json` (RULED EDIT, D40-12) | governance data | n/a | themselves: shard-6 `files` `:287-298`, `entries` `:10-69` | exact |

---

## Pattern Assignments

### `src/hayes_verify/run_service_terminal.py` (pure core, transform)

**Analog:** `src/hayes_verify/run_service_chain.py` (560 lines).

**Module docstring** (`run_service_chain.py:1-30`): say what the module builds, cite the D-ids, and
end with the no-I/O claim. This docstring must also state these points:
- **[R43-05]** the head anchor is a *named cross-check*, not a field. Terminal present ⇔ the last
  event is the single final event citing its sha; `reason_code` is equal; `sealed_at_utc ==
  entered_at_utc`. This closes R42-04's "anchor in 43" (`run_service_chain.py:26-28`).
- **[R43-02]** the TERM-03 masking under real authority (21 × `EVALUATOR_NOT_INVOKED`).
- **[R43-13]** both `known_limitations` texts.

**Imports** (copy `run_service_chain.py:32-40` and add one first-party line):
```python
from __future__ import annotations

import hashlib            # only if the module hashes itself; else drop (closure pin must match)
import json
import re
from typing import Final

from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
```
- Closure = `CHAIN_TOPS` exactly (`tests/test_run_service_chain_gates.py:37-39`). `datetime` arrives
  through `run_service_request:36`.
- Never import `demo3_fixture_run`. Its closure brings in `jsonschema`, `os` and `tempfile`.
- Never call `open`, `print` or `re.compile`. `FORBIDDEN_CALLS` (`tests/test_aa4_launcher_purity.py:51-63`)
  matches by bare name *or* attribute. Use `re.fullmatch(pattern, value)` as
  `run_service_chain.py:131-132` does.
- Never name a function or call `now`, `today`, `time` or `utcnow`. `clock_reads`
  (`tests/test_run_service_authorization.py:782-806`) flags any call whose name or attr is in
  `CLOCK_CALLS`.

**Code constants** (`run_service_chain.py:42-73`): every code is a `Final[str]` equal to its name,
and every kind is a `Final[str]`.
```python
TERMINAL_RECORD_KIND: Final[str] = "RUN_SERVICE_TERMINAL_RECORD"
EVALUATED: Final[str] = "EVALUATED"
NOT_EVALUATED: Final[str] = "NOT_EVALUATED"
SVC_APPLICABILITY_NOT_BOUND: Final[str] = "SVC_APPLICABILITY_NOT_BOUND"         # * BLOCKED
SVC_FIXTURE_MANIFEST_UNREADABLE: Final[str] = "SVC_FIXTURE_MANIFEST_UNREADABLE" # * BLOCKED (and exit-35 envelope, R43-03)
SVC_FIXTURE_CORPUS_MISMATCH: Final[str] = "SVC_FIXTURE_CORPUS_MISMATCH"         # * BLOCKED
SVC_FIXTURE_ASSEMBLY_REFUSED: Final[str] = "SVC_FIXTURE_ASSEMBLY_REFUSED"       # ruled example, FAILED
SVC_PACKAGE_PUBLISH_REFUSED: Final[str] = "SVC_PACKAGE_PUBLISH_REFUSED"         # * FAILED
SVC_RUN_RAISED_UNEXPECTEDLY: Final[str] = "SVC_RUN_RAISED_UNEXPECTEDLY"         # * FAILED, R43-04
```
- **[R43-08]** there is no separate evaluator code. `RESULT_COUNT_UNEXPECTED` and
  `DOCUMENT_SCHEMA_INVALID` arrive as `cause_code` under `SVC_FIXTURE_ASSEMBLY_REFUSED`.
- Codes must pass `REASON_CODE_PATTERN` (`run_service_chain.py:46`, `SVC_[A-Z0-9_]{1,60}`), because
  the final event carries the same code (`event_for` `:237-238`).
- `is_success_shaped` (`demo1a_contracts.py:321-325`) is a substring test over `SUCCESS_SHAPED_WORDS`
  (`:301-318`: PASS, OK, COMPLETE, DONE, READY, VALID, …). Apply the new test to the new codes only.
  Eleven existing `SVC_*` codes already fail it.

**Hand-written code table** (pattern: `run_service_lifecycle.py:43-60`, "written out by hand, no
loop or comprehension"; shape: `run_service_chain.py:90-95`):
```python
STATE_OF_CODE: Final[dict[str, str]] = {
    SVC_APPLICABILITY_NOT_BOUND: lifecycle.BLOCKED,
    SVC_FIXTURE_MANIFEST_UNREADABLE: lifecycle.BLOCKED,
    SVC_FIXTURE_CORPUS_MISMATCH: lifecycle.BLOCKED,
    SVC_FIXTURE_ASSEMBLY_REFUSED: lifecycle.FAILED,
    SVC_PACKAGE_PUBLISH_REFUSED: lifecycle.FAILED,
    SVC_RUN_RAISED_UNEXPECTEDLY: lifecycle.FAILED,
}
```

**Builder pattern** (`run_service_chain.py:173-201` `manifest_for`, `:204-251` `event_for`):
- Validate every input and raise `ValueError` on a caller error. Never return a partial record.
- Build rows from `manifest["control_ids"]` in order, never from the package's `controls` (TERM-02).
- For SEALED, raise if the package's control ids in order differ from the manifest's.
- Under SEALED, copy each row's values from the package without reading them:
  - `outcome` from `controls[i]["evaluator_output"]["control_result"]["outcome"]`, or None when
    `control_result` is None (`tests/test_demo3_fixture_run_end_to_end.py:79-80` shows the
    nullable `control_result`);
  - `unresolved_condition` from `controls[i]["evaluator_output"]["unresolved_condition"]`.

  The package shape was measured from `docs/demo3/FIXTURE_RUN_PACKAGE.json`: control keys
  `{cited_records, control_id, evaluator_output}`, and `evaluator_output` keys include
  `control_result`, `unresolved_condition`, `input_problem` and `mismatch_detail`.
- The key string `"outcome"` is safe. `outcome_token_hits` (`tests/test_run_service_gates.py:60-72`)
  and `_assigns_an_outcome` (`tests/test_demo1a_profile_boundaries.py:563-584`) fire only on a
  constant *equal to* an outcome token, or on the collection names.
- The digests are `chain.sha256_hex(chain.record_bytes(...))` (`run_service_chain.py:139-146`).
  Never add a second serializer.
- **[R43-13]** limitation item 1 is a *copy* of `demo3_fixture_run.FIXTURE_STATEMENT`
  (`demo3_fixture_run.py:41-44`), split with implicit concatenation under 100 columns (E501 pin).
  A test asserts the copy equals the original. Item 2 is the R43-13 sentence verbatim.

**Validator pattern** (`run_service_chain.py:320-356` `manifest_is_well_formed`, and the total
verifiers `:438-498`):
- The validator takes `(record, manifest)` and returns findings. It is total and never raises.
- It checks exactly the field set, the row ids equal to `manifest["control_ids"]`, the
  `stopped_at`/`terminal_state` pairing (BLOCKED ∈ {RECEIVED, VALIDATED, AUTHORIZED}, FAILED ∈
  {CONSUMED, ACQUIRING, EVALUATING}; mirror `lifecycle.LEGAL_TRANSITIONS:53-58`), and the
  `STATE_OF_CODE[reason_code] == terminal_state` mapping.
- Finding codes use their own prefix, `TERMINAL_*`*, in the `CHAIN_*` style of `:55-73`.

**Cross-check [R43-05]** (`run_service_chain.current_state` `:543-560`, `verify_chain` `:438-498`):
- The pure check takes `(manifest_bytes, events, terminal_bytes)` and returns a findings tuple.
- **[R43-12]** replay and the SC1 checker share it.
- `stopped_at == chain.current_state(events[:-1])` (D43-11).

---

### `src/hayes_verify/run_service_entry.py` (impure orchestrator + `-m` command)

**Analog A (command shape):** `src/hayes_verify/fixture_package_launcher.py` (166 lines).

**Docstring** (`fixture_package_launcher.py:1-20`):
- Start with the start command, using `./.venv/Scripts/python.exe -m hayes_verify.run_service_entry ...`.
- State the fixture-only scope, that no network is opened, that the output carries codes only and
  never a path, and the no-env/no-clock/no-git claim (SC5).

**Imports** (launcher `:22-35`, minus the resolver, plus the service modules):
```python
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Final

import hayes_verify.demo3_fixture_run as fixture_run
from hayes_verify import run_service_chain as chain
from hayes_verify import run_service_lifecycle as lifecycle
from hayes_verify import run_service_request as request_contract
from hayes_verify import run_service_store as store
from hayes_verify import run_service_terminal as terminal
```
- **Never import** `fixture_package_launcher` or `demo1a_applicability_resolution`. Their closure
  reaches `subprocess` (`tests/test_demo3_fixture_run_launcher.py:283`), so
  `test_every_run_service_module_closure_is_network_free` (`tests/test_run_service_gates.py:103-110`)
  goes red, because it auto-globs `run_service_*.py`.
- **Never import** `os`, `tempfile`, `shutil` or `io`. All writes go through the store (D43-01).
- The entry must spell neither `CONTROL_OUTCOMES` nor any outcome literal (the same sweep).

**What not to copy from the launcher:** `REPOSITORY_ROOT = Path(__file__)...` (`:40`) and the
`REPOSITORY_ROOT.parent / "ems"` default (`:144-148`). D43-16 requires every root as an explicit
flag, and `environment_reads` (`tests/test_run_service_store_gates.py:981-992`) flags `__file__`.

**Parser** (launcher `build_parser` `:48-62`, hardened per **[R43-07]** and RESEARCH Pitfall 1):
```python
class _FixedWidthFormatter(argparse.HelpFormatter):   # avoids shutil.get_terminal_size -> os.environ
    def __init__(self, prog: str) -> None:
        super().__init__(prog, width=100)

def build_parser() -> argparse.ArgumentParser:
    parser = _Parser(prog="run_service_entry", add_help=False, allow_abbrev=False,
                     formatter_class=_FixedWidthFormatter)
    for flag in ("--request", "--authorization", "--fixture-dir", "--store-root",
                 "--repository-root", "--now", "--hayes-commit"):
        parser.add_argument(flag, required=True)
    return parser
```
- `_Parser.error` raises a private usage error and never calls `sys.exit(2)`. The result is exit
  35 with `SVC_ARGUMENTS_REFUSED` **[R43-06]**.
- **[R43-07]** an unreadable or undecodable `--request`/`--authorization` file is exit 35, and
  nothing is written. A JSON `null` authorization still reaches `SVC_AUTHORIZATION_ABSENT`, which is
  journaled with exit 32.

**`main` + guard** (launcher `:136-165`):
```python
def main(argv: list[str] | None = None) -> int:
    args = globals()["build_parser"]().parse_args(argv)   # globals() lookup = in-memory disarm seam
    ...
    sys.stdout.write(json.dumps(envelope, sort_keys=True) + "\n")   # one line, every outcome
    return exit_code

if __name__ == "__main__":
    raise SystemExit(main())
```
- The file must *end* with exactly those two lines. The launcher test asserts the ending
  (`tests/test_demo3_fixture_run_launcher.py:644`).
- Stop using the launcher's stderr `_refusal_line` (`:132-133`). D43-17 sends one JSON object to
  **stdout** for every outcome.

**Exit table** (style `demo1b_run.py:154-163`; `Final[int]` named `EXIT_*`):
```python
EXIT_RUN_SEALED: Final[int] = 0      # names are discretion; values are ruled (D43-17)
EXIT_RUN_BLOCKED: Final[int] = 30
EXIT_RUN_FAILED: Final[int] = 31
EXIT_REQUEST_JOURNALED: Final[int] = 32
EXIT_STORE_REFUSED: Final[int] = 33
EXIT_APPLICABILITY_FILE_REFUSED: Final[int] = 34
EXIT_ARGUMENTS_REFUSED: Final[int] = 35
```

**Envelope values [R43-06]:**
- `journal_entry` is the entry *file name* `NNNNNN-<CODE>.json`, the second element of
  `submit_request`'s `(SUBMISSION_JOURNALED, name)` (`run_service_store.py:696`).
- `submission` takes the store's own `SUBMISSION_RUN_OPENED`/`SUBMISSION_JOURNALED`
  (`run_service_store.py:118-119`), or null.
- Exit 33 carries the `STORE_*` code verbatim, from `StoreRefusedError.code` (`run_service_store.py:126-135`).
- Exit 34 carries one of `SVC_APPLICABILITY_FILE_UNREADABLE`, `_DIGEST_MISMATCH` or `_NOT_BOUND`.
- The envelope has no schema file.

**Analog B (run flow):** `run_service_store.submit_request` (`run_service_store.py:633-673`) and the
store's first-match chain `_first_refusal` (`:319-325`).

**Input-check chain** (copy the `(CODE, predicate_name)` + `globals()` shape from
`run_service_store.py:79-86, 319-325` or `demo3_fixture_run.py:64-73, 501-506`):
```python
_INPUT_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (terminal.SVC_APPLICABILITY_NOT_BOUND, "_applicability_bound"),
    (terminal.SVC_FIXTURE_MANIFEST_UNREADABLE, "_fixture_readable"),
    (terminal.SVC_FIXTURE_CORPUS_MISMATCH, "_corpus_matches"),
)
```
- `_applicability_bound` is a copy of `fixture_package_launcher._citations_bound` (`:75-91`),
  because the entry cannot import the launcher. Its `wanted` dict uses
  `request_contract.CONFIRMED_EMS_COMMIT`, `AUTHORITY_PATH` and `CONFIRMED_AUTHORITY_BLOB`
  (`run_service_request.py:61, 90-91`). Note the citation keys are `ems_commit`, `path` and `blob`
  (measured in the package), not the manifest's `authority_path`/`authority_blob`.
- Add a test showing the copy and the launcher's original agree on planted cases.
- Also require `fixture_run.document_kind_of(records) == fixture_run.PACKAGE_KIND`, so seam-stamped
  records are refused (RESEARCH Don't Hand-Roll).
- **[R43-03]** an unreadable fixture manifest *before* acceptance is exit 35 with
  `SVC_FIXTURE_MANIFEST_UNREADABLE`, and nothing is written. The BLOCKED unreadable and mismatch
  legs are reached only by in-memory rebinding of the predicate through the `monkeypatch`
  **fixture parameter**. Never write `with ... as monkeypatch:`.

**Acceptance digest:** `fixture_run.fixture_corpus_sha256(fixture_run.load_fixture(dir))`
(`demo3_fixture_run.py:149-157`). It hashes the parsed and re-serialised manifest, not the raw
bytes.

**Event order (discretion, RESEARCH order B):**
1. `store.append_event` for CONSUMED, ACQUIRING and EVALUATING.
2. `fixture_run.build_document(...)` (`demo3_fixture_run.py:509-560`, writes nothing).
3. Publish the package.
4. Publish the terminal record.
5. `store.append_event(entered_state=SEALED, terminal_record_sha256=..., reason_code=None)`.

`append_event`'s signature is at `run_service_store.py:567-576`.

**Error handling:**
- `except fixture_run.FixtureRunRefusedError as exc` → FAILED `SVC_FIXTURE_ASSEMBLY_REFUSED`,
  `cause_code=exc.code` (`demo3_fixture_run.py:134-141`).
- `except store.StoreRefusedError as exc` on the package publish → FAILED
  `SVC_PACKAGE_PUBLISH_REFUSED`, `cause_code=exc.code`.
- **[R43-04]** `except Exception` (never `BaseException`) only after CONSUMED → FAILED
  `SVC_RUN_RAISED_UNEXPECTEDLY`, `cause_code=None`.
- A refusal of the terminal write or the final-event write → exit 33. The run stays unsealed, which
  is an `accept` threat row for the Phase 44 crash matrix.
- Use one `_seal(...)` function, looked up through `globals()`, on every stop. The SC1 load-bearing
  test rebinds it.

**Replay** **[R43-12]**:
- Signature: `replay(run_id, *, request, authorization, applicability_records, fixture_directory,
  store_root, repository_root) -> tuple[str, ...]` of `REPLAY_*` codes, `()` when both files match.
- It writes nothing.
- Replay of a BLOCKED or FAILED run rebuilds and compares only the terminal record.
- `sealed_at_utc` comes from the final event's `entered_at_utc`, and the Hayes commit from the
  manifest.

---

### `src/hayes_verify/run_service_store.py` (RULED EDIT: D43-02 keyword + R43-01 three public functions)

**Analog:** itself.

**`submit_request` keyword** (`:633-663`):
- Add `fixture_corpus_sha256: str` as a **required keyword-only argument with no default**.
- Validate it as a caller error before anything is written, in the R42-02 class. Copy the
  `hayes_code_commit` check at `:656-660` with `request_contract.DIGEST_PATTERN`.
- Pass it into `chain.manifest_for(..., fixture_corpus_sha256=...)` at `:663`.
- It is a digest **argument**, not a fixture directory. A directory would force a demo3 import and
  change `STORE_TOPS`/`STORE_FIRST_PARTY` (`tests/test_run_service_store_gates.py:69-89`), which is a
  developer stop.

**Three public functions [R43-01]** (copy the body shape of `append_event` `:583-607` and `read_run`
`:610-622`):
```python
PACKAGE_FILE_NAME: Final[str] = "package.json"      # * discretion
TERMINAL_FILE_NAME: Final[str] = "terminal.json"    # ruled D43-09

def publish_package(data: bytes, *, run_id: str, store_root: Path, repository_root: Path) -> str:
    root = _require_root(store_root, repository_root)
    run_directory = _run_directory(root, run_id)
    record_path = run_directory / PACKAGE_FILE_NAME
    _require_link_free(root, run_directory / MANIFEST_FILE_NAME, record_path)
    _manifest_bytes(run_directory / MANIFEST_FILE_NAME, run_id)    # the run must exist
    _publish_exclusive(data, record_path=record_path)                # the link is the enforcement
    return PACKAGE_FILE_NAME
```
- Each new function **must** call `_publish_exclusive`. It must never repeat the mkstemp loop.
  `record_mutation_problems` (`tests/test_run_service_store_gates.py:900-978`) requires exactly
  **one** `os.unlink` site and exactly **one** `_remove_temporary` call site (`:943-977`).
- Add no `mkdir`: `runs/<run_id>/` already exists.
- Add no new `os.*` attribute outside `OS_ATTRIBUTE_ALLOWLIST` (`:126-128`).
- Add no import inside a function (rule (g), `:995-1024`).
- No new public function may reference `_write_manifest`. `test_write_manifest_is_not_public`
  (`tests/test_run_service_store.py:364-382`) pins `reaching == {"submit_request"}`.
- Roots stay keyword-only with no default. `PUBLIC_FUNCTIONS` (`tests/test_run_service_store.py:329-335`)
  is pinned. Covering the new functions by *editing that tuple* is a pinned-assertion edit and may
  be a developer stop under D43-15. The safer route is to assert the same property for the three
  new names in a new test file.
- The read-back function returns `(package_bytes | None, terminal_bytes | None)`. A read failure
  raises `StoreRefusedError(STORE_LOG_NOT_INTACT)` with only the type name, copying `_read_failed`
  (`:424-426`) and `_manifest_bytes` (`:447-454`).

---

### `src/hayes_verify/run_service_chain.py` + `schemas/run_service_manifest.schema.json` (RULED EDIT, D43-02)

**Analog:** themselves.
- Add `"fixture_corpus_sha256"` to `MANIFEST_FIELDS` (`run_service_chain.py:102-116`).
- Add a required keyword `fixture_corpus_sha256: str` to `manifest_for` (`:173`). Validate it with
  `_matches(request_contract.DIGEST_PATTERN, ...)`, as `:186-187` does for the commit.
- Emit it in the dict at `:189-201`.
- Add `and _matches(digest, document["fixture_corpus_sha256"])` to `manifest_is_well_formed`
  (`:334-356`).
- Schema: copy the property `request_record_sha256` (`schemas/run_service_manifest.schema.json`,
  `description`/`maxLength 64`/`minLength 64`/`pattern ^[0-9a-f]{64}$`/`type string`) under the new
  key. Add the key to `required` in sorted position. The file must stay canonical, because
  `text == schema_canonical_text(schema)` (`tests/test_run_service_chain.py:169`) is checked.

**Named Phase 42 breakages** (the plan must list them, per D43-02):

| File | Site | Why it breaks |
|---|---|---|
| `tests/test_run_service_chain.py` | `MANIFEST_KEYS` `:80-94` | key set |
| | `_manifest()` `:113-114`, `MANIFEST_BYTES` `:117` | new required kwarg |
| | `manifest_for` calls `:187, :209, :216, :229, :244, :247, :250` and later (RESEARCH lists `:323, :359`) | new required kwarg |
| | `test_the_manifest_builder_agrees_with_its_schema` `:253-293` | **`assert len(mutations) == 11 + 1 + 8 + 2 + 1 + 1 + 1 + 1` at `:293`**, a pinned count that changes with one more `removed:` key (and more if `MANIFEST_DIGEST_KEYS` `:95-100` grows) |
| `tests/test_run_service_store.py` | `_manifest()` `:321-322`; `submit_request` calls (RESEARCH: `:817, :956, :970, :1066-1067, :1122, :1131`) | new required kwarg |
| `tests/test_run_service_store_records.py` | `_manifest` `:106-107`; `_submit` `:110-118` (the `arguments` dict) | new required kwarg; `test_run_service_store_journal.py` imports `_submit`, so it needs no edit of its own |

---

### `schemas/run_service_terminal_record.schema.json` (contract, closed `oneOf`)

**Analog:** `schemas/run_service_event.schema.json` (186 lines). It has a root `$comment`, `$id`,
`$schema` and `description`, then `oneOf` of three fully closed objects. Each branch has
`additionalProperties: false` and `required` == every property, and each re-declares its shared
properties.
```json
{
  "$comment": "Closed variants (D43-09, D43-14, D41-14); one branch per terminal_state.",
  "$id": "https://hayes-verify.local/schemas/run_service_terminal_record.schema.json",
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "description": "...",
  "oneOf": [ { "additionalProperties": false, "...SEALED..." }, { "...BLOCKED..." }, { "...FAILED..." } ]
}
```
- **Per-field patterns to copy:**
  - `run_id` (`^SVC-[0-9a-f]{64}$`, min/max 68) and the 64-hex digest shape come from the event
    schema.
  - `sealed_at_utc` takes the `entered_at_utc` node (min/max 20, Z pattern).
  - `control_id` is `^EMS-CTRL-[0-9]{3}$`, length 12, from `run_service_manifest.schema.json` `control_ids.items`.
- **Rows:** use Draft 2020-12 `prefixItems`, with 21 entries whose `control_id` is a `const` in the
  order of the manifest's `const` list (`run_service_manifest.schema.json` `control_ids.const`).
  Add `items: false` and `minItems` = `maxItems` = 21.
- **`unresolved_condition`:** copy the closed shape of `docs/demo3/EVALUATOR_OUTPUT.schema.json`
  `$defs/unresolved_condition` (`condition_code`/`control_id`/`detail`, all required,
  `additionalProperties: false`). Use `condition_code` = `^[A-Z][A-Z0-9_]{2,63}$`, length 3..64, and
  `detail` = `^\S(?:[^\r\n\t]*\S)?$`. Make it nullable through `oneOf` or `type: [object, null]`.
  Every string node needs a `pattern`, so that `unconstrained_string_pointers == []`.
- **`outcome`:** `{"type": ["string","null"], "pattern": "^[A-Z][A-Z0-9_]{0,63}$"}`. Never
  enumerate outcome tokens in the schema.
- **Schema test template:** `tests/test_run_service_chain.py:161-177`. It asserts
  `open_object_problems`, `unconstrained_string_pointers`, `name_shape_problems`,
  `discovery_id_problems` == [], canonical text, the `$id` form, no `result`/`evidence` in the
  `$id`, and `check_schema`.

---

### `tests/test_run_service_terminal.py` (unit + schema agreement)

**Analog:** `tests/test_run_service_chain.py`.
- **Imports block** (`:22-59`): `demo3_schema_checks` helpers, `Draft202012Validator`, and
  `NOW`/`VALID_AUTHORIZATION`/`VALID_REQUEST` from `test_run_service_authorization`
  (`:85, :89, :102`), plus `CONTROL_OUTCOMES` from `hayes_verify.demo1a_contracts`.
- **Builder/schema agreement by mutation list** (`:253-293`):
  - start from a valid record and build a labelled mutation list (removed key per field, extra key,
    20 rows, 22 rows, reordered rows, a planted `score` at the root and in a row, wrong kind);
  - assert `accepted == []`;
  - pin `len(mutations)`.

  This is the SC2/SC4 negative-control shape.
- **Stand-in digests** (`:75-79`): `hashlib.sha1(b"stand-in ...").hexdigest()` for the Hayes commit.
- **[R43-02] (ii):** the pure builder over a stand-in artifact document shows
  `EVIDENCE_MISSING`/`EVIDENCE_INSUFFICIENT` copied untouched. The stand-in records come from
  `tests/demo3_applicability_seam.py` (`seam.seam_applicability_records(CONTROL_IDS)`, see
  `tests/test_demo3_fixture_run_end_to_end.py:129-131`). `build_document` returns the test-only
  kind, which the builder accepts only in this test path.
- **Quarantine (D43-09):** `schemas/aa4_sealed_run_record.schema.json` has `record_kind` const
  `SEALED_RUN_RECORD`, `additionalProperties: false`, and requires `execution_state`/`result_state`/…
  (measured). Assert `Draft202012Validator(that).is_valid(terminal_record) is False`.

---

### `tests/test_run_service_terminal_gates.py` (gate, static AST)

**Analog:** `tests/test_run_service_chain_gates.py` (197 lines). Copy it section by section:
- **Imports** (`:21-30`): import `closure_problems`, `first_party_imports` (from
  `test_run_service_chain_gates`), `import_closure`, `network_reach_problems`, `clock_reads`,
  `discovery_token_hits` and `outcome_token_hits`. None is copied.
- `test_the_helpers_are_imported_not_copied` (`:111-126`).
- Exact closure (`:129-133`) with `TERMINAL_TOPS = CHAIN_TOPS`.
- First-party pin (`:136-138`) with `TERMINAL_FIRST_PARTY = {run_service_chain, run_service_lifecycle,
  run_service_request}`. `first_party_problems` (`:82-90`) hard-codes `CHAIN_FIRST_PARTY`, so write
  the terminal comparison inline over `first_party_imports`.
- Planted impure controls (`:93-108` `_chain_import_lines`/`_plant`, `:141-161` `_IMPURE_PLANTS`).
  Each plant is the module's own import lines plus one extra line. Build all planted text from
  fragments (`"im" + "port "`).
- Network sweep membership (`:164-173`), clock (`:176-183`) and tokens (`:186-197`).

---

### `tests/test_run_service_applicability_pin.py` (pin + drift)

**Analogs:**
- `tests/test_demo3_fixture_run_end_to_end.py:123-126` (a module-scoped `real_records` fixture);
- `fixture_package_launcher.BOUND_AUTHORITY_BLOB` `:43-45` (pinned constant plus "a test compares
  the two");
- `tests/test_demo3_fixture_run_goldens.py` (committed bytes equal a fresh build).

What to copy and how:
- Resolve **once per module**, at about 62 s. Call
  `fixture_package_launcher.resolve_real_applicability(ems_repository_root=REPO_ROOT.parent / "ems")`.
  The test may import the launcher; the entry may not.
- Compare `chain.record_bytes(resolved)` with the committed file bytes.
- The pinned sha constant is pre-registered by RESEARCH as `149c4187faf3df6f8d30adefb2ebc1adfb686e0461eb5cc21845727ef53ed61d`
  (13711 bytes, "canonicalised"). The executor must re-measure it with `chain.record_bytes` before
  writing the constant, and must write it split across lines to stay under 100 columns.
- The file must not live under `evidence/` or `generated/`, and `.gitignore` is not edited.
- If EMS HEAD has moved, the DEMO-0 provenance failures are already in `EXPECTED_FAILED_IDS`.

---

### `tests/test_run_service_entry.py` (integration, tmp store)

**Analogs:**
- `tests/test_run_service_store_records.py:79-124` for the store and fake repository;
- `tests/test_demo3_fixture_run_launcher.py:104-120` for driving `main` in-process.

Patterns:
- **Store pair** (`test_run_service_store_records.py:79-91` `_store`): fresh `case<N>/store` and
  `case<N>/repo` under `tmp_path`, with an empty `.git/` (WR42-02).
- **Bound records:** `build_document` needs the bound records under `repository_root`
  (`demo3_fixture_run.py:50-54`, `BOUND_INPUT_UNREADABLE` at `:516-518`). Either:
  - copy `docs/demo3/{PER_CONTROL_DESIGN_RECORD,DESIGN_RULING_RECORD,CRITERIA_RULING_RECORD}.json`
    plus the two schemas into the fake repo, byte for byte; or
  - pass the real `REPO_ROOT` as `repository_root` with the store root under `tmp_path`, which the
    demo3 tests already do (`tests/test_demo3_fixture_run_end_to_end.py:112`).

  The planner must pick one. The fake-repo route keeps the Phase 42 rule that "a broken refusal can
  never write into the real tree" (`tests/test_run_service_store.py:3-5`).
- **Fixture corpus:** `demo3_fixture_run_corpus.CLEAN_DIRECTORY` / `MISMATCH_DIRECTORY`
  (`tests/demo3_fixture_run_corpus.py:21-22`).
- **Driving `main`** (`tests/test_demo3_fixture_run_launcher.py:108-112`):
```python
def _run(capsys: pytest.CaptureFixture, argv: list[str]) -> tuple[int, str, str]:
    capsys.readouterr()
    status = entry.main(argv)
    captured = capsys.readouterr()
    return status, captured.out, captured.err
```
  `capsys` is allowed here. The `capsys` ban (`tests/test_aa4_launcher_purity.py:635-650`) covers
  only `_PHASE_TEST_SOURCES`, which are Phase 1 files. Never start a subprocess and never use
  `runpy`.
- **Load-bearing legs** (`tests/test_run_service_store.py:12-13`, the docstring rule):
  - rebind one predicate or `_seal` on the module through the `monkeypatch` fixture parameter;
  - show what follows;
  - undo it and show the refusal again.

  This is the `test_the_sealing_check_is_load_bearing` shape. Disarm in memory only.
- **[R43-11] SC1 two-class reading:**
  - Pre-run refusals assert zero `runs/` directories, plus exactly one journal entry (exit 32) or no
    file at all (exits 33-35).
  - Post-acceptance stops assert exactly one `terminal.json`, checked by the R43-05 cross-check.
- **[R43-02] (i) and (iii):**
  - (i) each missing-source plant through `run()` is SEALED with 21 rows, each with a non-null
    `unresolved_condition` and an outcome outside {PASS, FAIL};
  - (iii) a dropped supplied class gives FAILED with `cause_code == "FIXTURE_MANIFEST_UNUSABLE"`.
- **Second seal:** a republish gives `STORE_RECORD_EXISTS`, an append after a final event gives
  `STORE_TRANSITION_ILLEGAL` (`lifecycle.LEGAL_TRANSITIONS` has no edge out of a final state,
  `run_service_lifecycle.py:45-60`), and the same request again gives exit 33.
- Spell expected codes and file names literally, never from module constants
  (`tests/test_run_service_store_records.py:17-19`).

---

### `tests/test_run_service_entry_gates.py` (gate)

**Analogs and excerpts:**
- **Closure (no subprocess):** `tests/test_run_service_store_gates.py:1067-1072`
  (`assert "subprocess" not in tops`).
- **Env-read AST helper:** import `environment_reads` (`tests/test_run_service_store_gates.py:981-992`,
  names `ENVIRONMENT_NAMES` `:171-173`: getcwd, cwd, environ, getenv, home, expanduser; and
  `__file__` `:174`). Apply it to both new modules (`== []`). Plant the
  `test_the_store_discovers_no_root_from_file_cwd_or_environment` cases (`:1982-1992`).
- **Closure-wide env walk (new):**
  - walk the first-party closure with `_spec_path`/`_targets` (`tests/test_aa4_launcher_purity.py:76-101`,
    same loop as `import_closure` `:104-141`);
  - count environment-variable names (`environ`, `environb`, `getenv`, `getenvb`, `putenv`,
    `unsetenv`, all assembled from fragments);
  - pin the module-location reads to exactly `{aa4_run_record_sink: __file__, demo1a_contracts: __file__}`
    (RESEARCH finding 3).
- **Runtime recorder [Pitfall 1]:** run `main(argv)` with `os.environ` replaced through the
  `monkeypatch` **fixture** by a recording mapping. The recorder stays empty.
- **Exit disjointness:**
  - the precedent `tests/test_demo1b_run.py:292-310` gathers `EXIT_*` ints through `vars(module)`;
  - widen it to an AST sweep of `src/hayes_verify/*.py` minus `run_service_entry.py`;
  - assert `{30..35}` is disjoint from every value. The measured set is {0, 2-14, 20-27}.
- **One `-m` command:**
  - `tests/test_demo3_fixture_run_launcher.py:638-645`: `find_spec`, and the file ends with
    `if __name__ == "__main__":\n    raise SystemExit(main())`;
  - assert by AST that exactly one `run_service_*.py` carries a `__main__` guard.
- **No-write gate:** no `os`/`tempfile`/`shutil`/`io` import, no `BANNED_CALLS`
  (`tests/test_run_service_store_gates.py:90-105`), and no write-mode `open`. **Do not** apply
  `record_mutation_problems`, which needs exactly one unlink and fails by construction on the entry.
- **Clock:** `clock_reads` (`tests/test_run_service_authorization.py:787-806`) == [] on both modules.
- **SC5 command:** `git -C C:/temp/standars/hayes-verify diff --quiet -- pyproject.toml` exits 0.

---

### `tests/test_run_service_replay.py` (integration + golden)

**Analog:** `tests/test_demo3_fixture_run_goldens.py`. A fresh in-process run into `tmp_path` must
equal the committed file byte for byte. The comparison helper is shown to report a planted
difference.
- **[R43-09]** the package compares against the existing `docs/demo3/FIXTURE_RUN_PACKAGE.json`, the
  same object as `driver.PACKAGE_GOLDEN_PATH` (`:37`). Only the terminal golden is new.
- The package's own `bindings.fixture_corpus_sha256` (`demo3_fixture_run.py:492`) must equal the
  manifest's. This is a free cross-check.
- Replay writes nothing. Snapshot the store before and after, using the `_tree_state`-style sorted
  `(relative, size, mtime_ns)` list (`tests/test_run_service_store.py:~290-301`).
- **[R43-12]** a BLOCKED or FAILED run compares only the terminal record, and the findings are a
  tuple of `REPLAY_*` codes.

---

### `tests/test_demo1a_profile_boundaries.py` (tripwire, D43-15)

**Analog:** itself, `:1106-1143`. For each module commit:
- add one docstring paragraph in the Phase 42 form;
- add the module name to `new_since_phase_23` (`:1114-1138`);
- bump `assert len(outside) == 56` (`:1140`) to 57 with `run_service_terminal.py` and to 58 with
  `run_service_entry.py`.

`assert len(outside - new_since_phase_23) == 35` (`:1143`) does not change.
```
    Phase 43 (D43-15, developer selection 2026-10-20, ...): the pure terminal module
    run_service_terminal.py and the impure entry module run_service_entry.py ... count goes from 56
    to 57 with the terminal module (plan 43-0x) and from 57 to 58 with the entry module (plan
    43-0y); the count outside new_since_phase_23 stays 35.
```
Also unchanged: `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` stays at 10 (`:1047-1053`), and neither new module
may assign an outcome (`_assigns_an_outcome` `:563-584`).

### `tests/suite_shards.json` / `tests/suite_estimates.json` (D40-12)

Add each new test file to the shard-6 `files` list in sorted position (`suite_shards.json:287-298`).
Add one estimate entry `{"path", "seconds", "summary_line": "N passed in S.SSs"}`
(`suite_estimates.json:10-69`), measured from the file's own single-file run. Leave the shard-6
`collected`/`seconds` unchanged, as Phase 42 did.

---

## Shared Patterns

### First-match refusal chain, looked up by name
**Source:** `src/hayes_verify/run_service_store.py:79-86, 319-330`; `run_service_request.py:241-247`;
`demo3_fixture_run.py:64-73, 501-506`.
**Apply to:** the entry's input checks and applicability-file checks.
```python
def _first_refusal(checks: tuple[tuple[str, str], ...], *arguments: object) -> str | None:
    namespace = globals()
    for code, predicate_name in checks:
        if not namespace[predicate_name](*arguments):
            return code
    return None
```

### Canonical bytes and digests (one serializer)
**Source:** `run_service_chain.py:139-146` → `run_service_request.canonical_text` `:272-274`.
**Apply to:** the terminal record, the package bytes, the pinned-records file and both goldens.
`json.dumps(indent=2, sort_keys=True) + "\n"` is the same form as demo3's `serialize_record`
(measured byte-equal to `FIXTURE_RUN_PACKAGE.json`).

### Roots and instants injected, never discovered
**Source:** `run_service_store.py:25-27, 328-337, 649-660`.
**Apply to:** every entry function and `main`.
- `store_root` and `repository_root` are required keyword-only arguments.
- `now` is checked by `request_contract.is_utc_instant` (`run_service_request.py:260-269`).
- The Hayes commit is checked by `COMMIT_SHA_PATTERN` (`:57`).
- No `__file__`, cwd, environ or clock.

### Refusal errors carry codes, never paths
**Source:** `StoreRefusedError` `run_service_store.py:126-139`; `FixtureRunRefusedError`
`demo3_fixture_run.py:134-141`.
**Apply to:** the envelope (codes only, D43-17) and `cause_code` (copied untouched from `exc.code`).

### Gate files import helpers, never copy them
**Source:** `tests/test_run_service_chain_gates.py:111-126`, `tests/test_run_service_store_gates.py:1045-1064`.
**Apply to:** both new gate files. The `def ` + name absence check is assembled from fragments, plus
`helper.__module__ == "<origin>"`. Build every planted text from fragments.

### In-memory disarm through the fixture parameter
**Source:** `tests/test_run_service_store_gates.py:122-124` ("only `test_..._is_load_bearing` clears
it, in memory, through the `monkeypatch` fixture"); `tests/test_run_service_store.py:12-13`.
**Apply to:** every load-bearing leg: `_seal`, the input predicates, the pinned-file checks and the
env recorder.
- Never write `with ... as monkeypatch:`. A v4.1 sweep refuses it.
- Never disarm on disk.

### Docstring reproduction line
**Source:** `tests/test_run_service_chain_gates.py:16-18`.
**Apply to:** every new test file:
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/<file>.py`.

---

## No Analog Found

None outright. These parts have only a partial analog. The planner should lean on RESEARCH for
them:

| File / part | Role | Data Flow | Reason |
|---|---|---|---|
| closure-wide env-variable walk in `test_run_service_entry_gates.py` | gate | static AST over closure | `environment_reads` is per-file only; the closure walk is new (reuse `_spec_path`/`_targets`). |
| runtime recording-environ test | gate | runtime | No existing test replaces `os.environ`; the only check that sees stdlib reads (argparse → `shutil.get_terminal_size`). |
| `prefixItems` per-position const rows in the terminal schema | contract | n/a | No in-tree run_service schema uses `prefixItems`; confirm `open_object_problems`/`unconstrained_string_pointers` (`tests/demo3_schema_checks.py:107-140`) walk `prefixItems` entries, or the closedness check is vacuous for rows. |
| `docs/run_service/` directory | committed data | n/a | New directory; RESEARCH verified no collision on `origin/main`. |

## Metadata

**Analog search scope:** `src/hayes_verify/run_service_*.py`, `demo3_fixture_run.py`,
`fixture_package_launcher.py`, `demo1a_contracts.py`, `demo1b_run.py` (exit table); `schemas/run_service_*.json`,
`schemas/aa4_sealed_run_record.schema.json`, `docs/demo3/{FIXTURE_RUN_PACKAGE.json,EVALUATOR_OUTPUT.schema.json}`;
`tests/test_run_service_*.py`, `tests/test_aa4_launcher_purity.py`, `tests/test_demo3_fixture_run_{launcher,end_to_end,goldens}.py`,
`tests/test_demo1b_run.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/suite_{shards,estimates}.json`.
**Files scanned:** 24.
**Pattern extraction date:** 2026-10-20.
