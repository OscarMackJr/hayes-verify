# Phase 89: Server & Preparation Screens - Pattern Map

**Mapped:** 2026-12-17
**Files analyzed:** 12 (2 new src, 2 new tests, 8 modified)
**Analogs found:** 11 / 12 (the `http.server` adapter has no src analog; its test recipe is verified by a research probe)

All line numbers were read this session at HEAD. Python is always `./.venv/Scripts/python.exe`.
Rulings applied: R89-P1 (adapter extra tops pinned to exactly `{"html","http","urllib"}`, disclosed as a departure
from R88-C1/D89-03's two-top wording) and R89-P2 (`secrets.compare_digest`, `hmac` not a top).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `src/hayes_verify/demo6_console.py` (modify: D89-01 fixes, `read_review`, guard) | service (impure core) | file-I/O | itself (`:207-527`) | exact |
| `src/hayes_verify/demo6_console_records.py` (modify, only if new code/detail) | model (pure) | transform | itself (`:35-60`, `:312-314`) | exact |
| `src/hayes_verify/demo6_console_pages.py` (NEW, pin 69 to 70) | utility (renderer) | transform | `demo6_console_records.py` (pure, Final constants, fixed text) | role-match |
| `src/hayes_verify/demo6_console_server.py` (NEW, pin 70 to 71) | controller (HTTP adapter) | request-response | none in src; shape from `demo6_console.start_run` call sites | no analog |
| `tests/test_demo6_console_server.py` (NEW) | test | request-response (socketless) | `tests/test_demo6_console_boundary.py:285-326,481-492` + research probe driver | role-match |
| `tests/test_demo6_console_pages.py` (NEW) | test | transform | `tests/test_demo6_console_records.py` + `tests/test_demo6_console_boundary.py:389-441` | role-match |
| `tests/test_demo6_console_boundary.py` (modify: adapter pin, env sweep, module set) | test | static + recorders | itself | exact |
| `tests/test_demo6_console_core.py` / `_workspace.py` / `_records.py` (modify: D89-01 legs) | test | file-I/O | itself (`core.py:283-297` busy test) | exact |
| `tests/test_demo1a_profile_boundaries.py` (modify, 69 to 70 to 71) | test | static | itself `:1575-1590` | exact |
| `tests/suite_shards.json` (modify) | config | manifest | itself `:340-352` (shard-6 files) | exact |

## Pattern Assignments

### `src/hayes_verify/demo6_console.py` (modify: carried fixes, guard, `read_review`)

**Analog:** itself. Every fix extends an existing function; keep the established shapes.

**Imports/constants to keep** (`:12-59`): `from __future__ import annotations`; stdlib tops
`contextlib, io, json, re, secrets, threading, datetime, pathlib, typing`; first-party `records`, `entry`, `store`.
`_REAL_ROOT` at `:28`. Module-level guards called by bare global name so an in-memory disarm works.

**Stage guard (C7), one per public function** (`:351-352`, copied at `:386-387`, `:489-490`):
```python
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("review", error))
```
New code must not add `# noqa` (D12-08); the existing ones are established, do not extend.

**Refusal helper** (`:203-204`): `return records.ConsoleResult(code, detail, None)`.

**WR-02 target, the malformed branch** (`:469-474`):
```python
    envelope = _envelope_of(buffer.getvalue())
    if envelope is None:
        return _refused(records.CONSOLE_ENVELOPE_MALFORMED)
    return records.ConsoleResult(
        records.CONSOLE_RUN_ANSWERED, "", {"exit_code": code, "envelope": envelope}
    )
```
Fix: malformed returns `records.ConsoleResult(CONSOLE_ENVELOPE_MALFORMED, "", {"exit_code": code, "envelope": None})`.
Test stub to copy: `_StubMain` (`test_demo6_console_boundary.py:304-314`), changed to print two lines.

**WR-03 target, write-once** (`approve_review` `:383-384`; marker `:244-245`):
```python
        path.touch(exist_ok=False)
        path.write_bytes(records.record_bytes(approval))
```
Replace both with `_write_once(path, data)` (open `"xb"`, write, on any exception close + `unlink(missing_ok=True)`, re-raise). Note
the module docstring at `:1-10` and the 88-PATTERNS rule "no `open` call sites" (an `open(` call is a dynamic site in
`import_closure` and changes the pin `"dynamic": {"hayes_verify.aa4_run_record_sink:open"}` at boundary `:110`). Use
`Path.open("xb")` or `os.open` and re-measure the closure pin; a changed `dynamic` set is a pre-registered-figure STOP.

**WR-04 guard target.** `_sandbox_problem(workspace, real_root)` (`:179-200`) is the last leg; `_review_directory`
(`:312-319`) is the id-to-path gate (`re.fullmatch(records.REVIEW_ID_PATTERN, ...)`, `_is_link`, `is_dir`). The new
`_workspace_problem` runs first in `create_review` (`:322`), `approve_review` (`:355`), `start_run` (`:477`),
`list_runs` (`:495`) and `read_review`. `start_run`'s single-flight shape to keep (`:485-492`):
```python
    if not _START_LOCK.acquire(blocking=False):
        return _refused(records.CONSOLE_BUSY)
    try:
        return _start_checked(workspace, review_id, real_root)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("start", error))
    finally:
        _START_LOCK.release()
```

**`read_review` (agent pick, disclose)** copies `approve_review`'s first lines (`:362-368`) and `_start_checked`'s approval
read (`:423-426`): `_review_directory`, `json.loads((directory / REVIEW_FILE_NAME).read_bytes())`,
`records.review_problem`, approval present only if `(directory / APPROVAL_FILE_NAME).is_file()`.

**CR88-IN-03 (half-built detail)** edits `open_workspace` at `:238-239`:
```python
            if any(root.iterdir()):
                return _refused(records.CONSOLE_WORKSPACE_FOREIGN)
```
Return the same code with a fixed detail when the entries are a non-empty subset of `{store, sandbox, reviews}`.

**CR88-IN-02**: `_packed_value` at `:261-273`; `read_commit` at `:274`. Decode per line as bytes.

---

### `src/hayes_verify/demo6_console_pages.py` (NEW; renderer, transform)

**Analog:** `src/hayes_verify/demo6_console_records.py` (pure module: docstring with "Agent pick (Q8)" disclosures, `Final`
constants, no I/O, `ConsoleResult` contract at `:28-33`).

**Header/imports pattern** (`demo6_console_records.py:17-26`):
```python
from __future__ import annotations

import json
import re
from datetime import UTC, datetime, timedelta
from typing import Final, NamedTuple

from hayes_verify import run_service_request as request_contract
```
For pages: `import html` (the only new top), `from typing import Final`, `from hayes_verify import demo6_console_records as records`,
`from hayes_verify import demo5_labels as labels`, `from hayes_verify import run_service_request as request_contract`,
`from hayes_verify import demo3_fixture_run`.

**Result codes to render exhaustively** (`demo6_console_records.py:35-60`): `RESULT_CODES` (22 today; 23 if G2I-02 adds
`CONSOLE_WORKSPACE_NAME_INVALID`, which edits the pin at `tests/test_demo6_console_records.py:379-381`). Build the
code-to-explanation table as a literal dict keyed by these constants; an exhaustiveness test iterates `RESULT_CODES`.

**Sources, single-sourced (never retype):**
- Fixture label: `labels.RUN_LABEL_FIXTURE` (`demo5_labels.py:91`: "Fixture run: no material was retained from the target").
  Retyping it trips the core sweep's `retained` needle (`boundary:153-158`).
- Shape check: `request_contract.TARGET_REPOSITORY_PATTERN` (`run_service_request.py:56-58`),
  `TARGET_REPOSITORY_MAX_LENGTH` (`:59`, 200), `COMMIT_SHA_PATTERN` (`:60`), via `re.fullmatch`. Length rule at `:166-167`:
  `len(value) <= TARGET_REPOSITORY_MAX_LENGTH and _matches(TARGET_REPOSITORY_PATTERN, value)`.
- 21 controls and pin: `request_contract.APPROVED_CONTROL_IDS` (`:78`), `APPROVED_PROFILE_DIGEST` (`:75`),
  `CONFIRMED_EMS_COMMIT` (`:101`).
- Package kind: `demo3_fixture_run.document_kind_of(applicability_records)` (`demo3_fixture_run.py:264`, returns the kind or `None`).

**Escaping (D89-07):** every interpolation, attributes and the exit code included, goes through one
`_e(value) -> html.escape(str(value), quote=True)`.

**C7 form for refusals** (`demo6_console_records.py:312-314`): pages show code + fixed text only, never `detail` raw for
`CONSOLE_STAGE_ERROR` beyond the C7 string, never a path.

**Traps for this file:** no string constant equal to PASS/FAIL/UNSUPPORTED/HUMAN_REVIEW_REQUIRED/AUTHORITY_GAP/NOT_APPLICABLE;
page text must avoid the substrings `retained`, `consumption`, `publish_v67`, `install_network_block` (the explanation for
CONSOLE_AUTHORIZATION_SPENT must be worded around "consumption"); no `getattr/setattr/hasattr` with non-literal names; no
module-level `EXIT_*` ints; line length 100.

---

### `src/hayes_verify/demo6_console_server.py` (NEW; controller, request-response) - NO SRC ANALOG

No `http.server` use exists in `src/`. Use RESEARCH sections "System architecture", "Route table", "Code Examples"
(`bind_address`, `host_allowed`). Anchor on these existing call contracts:

**Core calls and their return contract** (`demo6_console.py:207, 322-324, 355, 477-479, 495`):
```python
console.open_workspace(path: str) -> ConsoleResult   # .value is the Workspace on CONSOLE_OK
console.create_review(ws, *, target_repository, commit_sha, corpus)
console.approve_review(ws, review_id, *, approver)
console.start_run(ws, review_id)        # value {"exit_code": int, "envelope": dict | None} (after WR-02)
console.list_runs(ws)                   # value tuple of row dicts
```
Id gate for URL segments: `re.fullmatch(records.REVIEW_ID_PATTERN, segment)` (`demo6_console_records.py:111`).

**Imports for the server** (tops must equal core tops plus exactly `html`, `http`, `urllib`; R89-P1):
`from http import cookies` / `from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer`,
`from urllib.parse import parse_qs, urlsplit`, `import secrets` (already a core top), `import sys`, `import re`,
plus first-party `demo6_console`, `demo6_console_records`, `demo6_console_pages`. Do NOT import `argparse`, `hmac`, `os`
beyond what the core closure already has (argparse and hmac would add tops and break the pin).

**Token compare (R89-P2):** `secrets.compare_digest(supplied.encode("utf-8"), expected.encode("utf-8"))`; token from
`secrets.token_urlsafe(32)`. Disclose `secrets.compare_digest is hmac.compare_digest`.

**Threading:** `ThreadingHTTPServer` (research Finding 5: a serial server makes CONSOLE_BUSY unreachable). Dispatch via a literal
dict of handlers (crash-matrix pin forbids non-literal `getattr`).

**Header choke point:** override `end_headers`, `send_error`, `version_string`; `log_message` stays on stderr. Test
asserts stdout stays empty because `_start_checked` uses `contextlib.redirect_stdout` (`demo6_console.py:466-468`):
```python
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        code = entry.main(argv)
```
Only `print` allowed: the launch line before `serve_forever`.

**Entry shape:** `def main(argv: list[str]) -> int` returning plain `0` or `2` (no `EXIT_*` module constants), with
`if __name__ == "__main__": raise SystemExit(main(sys.argv[1:]))`, and an injectable `server_factory` so tests never bind.

---

### `tests/test_demo6_console_server.py` (NEW; socketless handler tests)

**Analog (helpers):** `tests/test_demo6_console_boundary.py:285-301` (outside-repo workspace + approved review) and
`tests/test_demo6_console_core.py:283-297` (busy test).

**Workspace/approved helpers to copy** (`boundary:285-301`):
```python
def _workspace(base: str) -> console.Workspace:
    result = console.open_workspace(str(Path(base) / "ws"))
    assert result.code == records.CONSOLE_OK
    return result.value

def _approved(ws, corpus="clean") -> dict:
    created = console.create_review(ws, target_repository=TARGET, commit_sha=TARGET_COMMIT, corpus=corpus)
    ...
    approved = console.approve_review(ws, review["review_id"], approver=APPROVER)
```
Always `tempfile.TemporaryDirectory()`, never `tmp_path` (D88-01 refuses repo-contained workspaces). No `--basetemp`.

**Stub main to keep every start hermetic** (`boundary:304-314`):
```python
class _StubMain:
    def __init__(self) -> None:
        self.calls: list[list[str]] = []
    def __call__(self, argv):
        self.calls.append(list(argv))
        print(json.dumps({key: None for key in entry.ENVELOPE_KEYS}))
        return 0
```
Install with `monkeypatch.setattr(entry, "main", stub)` (`monkeypatch` only as a test parameter, sweep rule (u)).

**Busy test shape** (`core.py:283-297`): hold `console._START_LOCK.acquire()` in `try/finally`, drive the POST, assert the busy page.

**Socketless driver** (RESEARCH "Pattern: socketless handler driver", verified on 3.12.10): `FakeRequest` with `makefile`/`sendall`,
`StubServer` with `server_address`, and `drive(handler_class, raw)` asserting stdout is empty under `redirect_stdout`.
Keep the driver in this file (no new helper module; avoids another governance surface).

**Recorders for the extended journey** (`boundary:233-241`): `_install_recorders(monkeypatch)` stubs `socket.socket.connect`,
`create_connection`, `getaddrinfo`, `urllib.request.urlopen`, `subprocess.Popen`. Extend the existing journey test
(`boundary:481-492`) to drive the same flow through the handler; never call `install_network_block()`.

**Load-bearing leg shape** (88-PATTERNS, `test_v67_consumption_record.py:848-860`; `test_demo5_read_model.py:1631-1645`): plant, assert refused,
disarm in memory with `monkeypatch.setattr(server, "<check>", no_op)`, assert behaviour changes, `monkeypatch.undo()`, assert refused again.
Names: `test_host_check_is_load_bearing`, `test_token_check_is_load_bearing`. RED by AssertionError, never ImportError (create module skeletons first).

---

### `tests/test_demo6_console_pages.py` (NEW)

Structural a11y with `html.parser.HTMLParser` (lang, title, one h1, `label for`); exhaustive code-to-text over
`records.RESULT_CODES`; planted-`<script>` test over approver/target/commit. Planted-source and in-memory load-bearing
shape from `boundary:389-441` (`plant(...)` helper writing under `tmp_path`, fragments like `imp = "im" + "port "` to avoid tripping sweeps).

---

### `tests/test_demo6_console_boundary.py` (modify)

**Module-set pin to extend** (`:54`, `:700-702`):
```python
EXPECTED_MODULES: Final[tuple[str, ...]] = ("demo6_console", "demo6_console_records")
...
    assert sorted(path.stem for path in SRC.glob("demo6_*.py")) == sorted(EXPECTED_MODULES)
    assert set(CLOSURE_PINS) == set(EXPECTED_MODULES)
```
Split: keep the core pair under `network_reach_problems` (`:365-367`, forbids `http`/`urllib`), and add the pages and
server modules to `EXPECTED_MODULES`/`CLOSURE_PINS` with their own pin entries. `test_console_core_closure_reaches_no_network`
loops over `EXPECTED_MODULES` (`:366`), so introduce a separate `CORE_MODULES` tuple for that loop or the server module will fail it.

**Pin entry shape** (`:83-125`): `{"tops": frozenset(...), "first_party": frozenset(...), "dynamic": frozenset(...)}`; server
first_party = core first_party + `hayes_verify.demo5_labels` (+ pages/server). Measure on the final code; pre-register figures.

**New adapter extra-tops pin (D89-03 as ruled by R89-P1):**
```python
ADAPTER_EXTRA_TOPS = frozenset({"html", "http", "urllib"})
# assert measured_closure("demo6_console_server")["tops"] - CLOSURE_PINS["demo6_console"]["tops"] == ADAPTER_EXTRA_TOPS
```
with a `..._is_load_bearing` leg that changes the measured set in memory (pattern `boundary:389-441`, `changed(...)` in 88-PATTERNS).

**Environment sweep (CR88-IN-01):** AST walk using `_flagged_names` (`:249`) style over `first_party_closure(...)`: flag identifiers `environ`, `getenv`, `environb`.

**Denylist** (`:129-144`) must still hold for the adapter: `DIRECT_DENIED_EXACT`, `DENIED_PREFIXES` (`"demo1b" + "_"`, `"aa4_"`), `DENIED_SUFFIXES`; extend `forbidden_reach_problems` sweep (`:670-673`) to the new modules.

---

### `tests/test_demo1a_profile_boundaries.py` (modify, same commit as each module)

**Analog:** itself, `:1575-1590`:
```python
            "demo6_console_records.py",
            "demo6_console.py",
        }
    )
    assert globbed <= all_source
    assert len(outside) == 69
    assert "demo1b_contracts.py" in outside
    assert new_since_phase_23 <= outside
```
Pages commit: add `"demo6_console_pages.py"`, `== 70`. Server commit: add `"demo6_console_server.py"`, `== 71`. The
`len(outside - new_since_phase_23) == 35` line stays. Append a Phase 89 paragraph to the docstring in the Phase 82/88 form. Module and bump in one commit (the test counts tracked modules).

---

### `tests/suite_shards.json` (modify)

**Analog:** itself `:340-352`: shard-6 `files` list holds the four demo6 files in sorted order. Insert
`tests/test_demo6_console_pages.py` (between `_core` and `_records`: sorted order is boundary, core, pages, records, server, workspace) and
`tests/test_demo6_console_server.py` (after `_records`, before `_workspace`). Per file: measure N with `--collect-only -q`,
add N to that shard's `collected` and to `unsharded_collected`; do not touch `seconds` (CR88-IN-04, Phase 91). Commit
test file and manifest together (`test_the_manifest_untracked_files_are_pinned` fails on any untracked manifest file).

## Shared Patterns

### C7 error form
**Source:** `src/hayes_verify/demo6_console_records.py:312-314` (`stage_error`). **Apply to:** core stages, pages (never render raw exceptions or paths).

### Coded refusal
**Source:** `demo6_console.py:203-204` (`_refused`) and the `CONSOLE_*` constants (`records.py:35-56`). **Apply to:** every adapter refusal (host, token, route, method, form); adapter-added codes live in the pages/server modules, not in `RESULT_CODES`.

### Outside-repo workspaces
**Source:** `boundary:285-289`. **Apply to:** every test that opens a workspace. `tempfile.TemporaryDirectory()`; junctions removed with `os.rmdir` (88-PATTERNS, `test_run_service_store.py:74-99`).

### In-memory load-bearing legs
**Source:** `boundary:389-441`, `boundary:495-523`. **Apply to:** every new check (host, token, headers, guard, pin, env sweep).

### Sweep constraints on new src and tests
Line length 100, no tabs, no new `# noqa`; no `run_service_`/`demo5_`/`aa4_` prefix on new modules; no non-literal `getattr/setattr/hasattr`, `vars()`, `locals()`, `__dict__`; never name `_seal`; no module-level `EXIT_*` int; no string containing `v6.7-RISKMVP-CONSUMPTION`; never import `tests`; lint only edited files; run the line-length regression gate.

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| `src/hayes_verify/demo6_console_server.py` | controller | request-response | No `http.server` use anywhere in `src/`; use RESEARCH architecture, route table and the verified socketless driver |
| socketless handler driver | test helper | request-response | No existing test builds a fake request/stub server; copy RESEARCH "Pattern: socketless handler driver" |
| per-IP/HTTP header and cookie checks | test | request-response | New in this phase; RESEARCH "Page and access-control details" |

## Metadata

**Analog search scope:** `src/hayes_verify/demo6_console*.py`, `demo5_labels.py`, `run_service_request.py`, `demo3_fixture_run.py`, `tests/test_demo6_console_*.py`, `tests/test_demo1a_profile_boundaries.py`, `tests/suite_shards.json`
**Files read this session:** 89-CONTEXT, 89-RESEARCH, 89-CHECKPOINT-PLAN-RULINGS, 88-PATTERNS, `demo6_console.py` (1-70, 200-250, 310-527), `demo6_console_records.py` (1-40, 305-326), boundary test (54-173, 226-246, 285-326, 360-405, 478-528, 696-723), `test_demo1a_profile_boundaries.py:1555-1590`, `suite_shards.json:340-355`
**Pattern extraction date:** 2026-12-17
