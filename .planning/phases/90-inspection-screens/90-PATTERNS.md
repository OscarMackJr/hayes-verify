# Phase 90: Inspection Screens - Pattern Map

**Mapped:** 2026-12-17
**Files analyzed:** 15 (1 new src, 2 new tests, 4 modified src, 8 modified tests/config; counted by role below)
**Analogs found:** 14 / 15 (the write-spy has no in-tree analog; its recorder style follows the boundary file)

All line numbers were read this session at HEAD. Python is always `./.venv/Scripts/python.exe`.
Rulings applied: R89-P1 (adapter extra tops stay exactly `{"html","http","urllib"}`), R90-P1
(`unicodedata` in the core; core and downstream pins gain it, named in the plan with the pin figure), R90-P2
(narrow the RCBND-03 needle to exactly the `read_consumption` call site, named call-site test, in-memory leg).
Module split is an agent pick under Q8 (disclose it): research Option B, one new pure module
`demo6_console_views.py`, guarded reads in the core. Pin `== 71` becomes `72`.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `src/hayes_verify/demo6_console_views.py` (NEW, pin 71 to 72) | utility (pure renderer) | transform | `src/hayes_verify/demo6_console_pages.py` | exact |
| `src/hayes_verify/demo6_console.py` (modify: guarded inspection reads, ledger lookup) | service (impure core) | file-I/O | itself `list_runs` `:659-694`, `read_review` `:697-732` | exact |
| `src/hayes_verify/demo6_console_records.py` (modify: `unicodedata` approver check, new codes) | model (pure) | transform | itself `:35-60`, `:324-328` | exact |
| `src/hayes_verify/demo6_console_pages.py` (modify: `render_result` link, Target refusal links, approver text) | utility | transform | itself `:436-476` | exact |
| `src/hayes_verify/demo6_console_server.py` (modify: routes, same-origin, HEAD, Allow, port, bind) | controller | request-response | itself `:219-248`, `:355-422`, `:567-605` | exact |
| `tests/test_demo6_console_views.py` (NEW) | test | transform | `tests/test_demo6_console_pages.py` | role-match |
| `tests/test_demo6_console_inspection.py` (NEW) | test | request-response (socketless) | `tests/test_demo6_console_server.py` (`request_bytes`, `bound`, `drive`) | exact |
| `tests/test_demo6_console_server.py` (modify: `request_bytes` Origin default, same-origin, cookie cases, edges) | test | request-response | itself `:131-196`, `:458-469` | exact |
| `tests/test_demo6_console_boundary.py` (modify: pins, needle narrowing, call-site test) | test | static + recorders | itself `:59-218`, `:251-256`, `:379-388`, `:884-907` | exact |
| `tests/test_demo6_console_core.py` (modify: IN-07..10, D90-03 core leg) | test | file-I/O | itself (busy test, `core.py:283-297`) | exact |
| `tests/test_demo6_console_records.py` (modify: `== 23` pin if new codes) | test | transform | itself `:379-381` | exact |
| `tests/test_demo6_console_pages.py` (modify: explanation-equality unchanged, link tests) | test | transform | itself `:263-276` | exact |
| `tests/test_demo1a_profile_boundaries.py` (modify, 71 to 72) | test | static | itself `:1593-1603` | exact |
| `tests/suite_shards.json` (modify) | config | manifest | itself (shard-6, `:4`, `:378`) | exact |
| Write-open spy (inside `test_demo6_console_inspection.py`) | test helper | event-driven | none in tree; recorder style of boundary `:343-351` | no analog |

## Pattern Assignments

### `src/hayes_verify/demo6_console_views.py` (NEW; pure renderer, transform)

**Analog:** `src/hayes_verify/demo6_console_pages.py` (docstring with "Agent pick (Q8)" disclosures, one escaping home, no I/O).

**Header and imports** (`demo6_console_pages.py:19-31`):
```python
from __future__ import annotations

import html
import re
from typing import Final

from hayes_verify import demo3_fixture_run
from hayes_verify import demo5_labels as labels
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_request as request_contract

FIXTURE_LABEL: Final[str] = labels.RUN_LABEL_FIXTURE
```
For views: import `demo6_console_pages as pages` and call `pages.escape(...)` and the frame helper **at call time**
(research: `test_the_escaping_is_load_bearing` disarms by `monkeypatch.setattr(pages, "escape", str)`; a second
escaping home would survive the disarm). Do not `import html` in views. The frame helpers are private
(`_page`, `_heading`, `_definitions`, `_link`, `_sentence` at `pages:178-250`); the plan adds small public aliases in
pages, or views reaches them as module attributes, a choice the plan names.

**Page frame, fixture label first on every page** (`pages:178-191`):
```python
def _page(title: str, body: str) -> str:
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        ...
        '<p class="fixture-label">' + escape(FIXTURE_LABEL) + "</p>\n" + body + "</body>\n"
        "</html>\n"
    )
```
Every view built through this frame shows the fixture-run label (SC1).

**Escaped-definition-list and link helpers to reuse** (`pages:234-250`):
```python
def _definitions(rows: tuple[tuple[str, object], ...]) -> str:
    items = "".join(
        "<dt>" + escape(term) + "</dt>\n<dd>" + escape(value) + "</dd>\n" for term, value in rows
    )
    return "<dl>\n" + items + "</dl>\n"

def _link(href: str, text: str) -> str:
    return '<p><a href="' + escape(href) + '">' + escape(text) + "</a></p>\n"
```

**Coded-refusal view (D90-10), copy `render_refusal`** (`pages:465-476`):
```python
def render_refusal(code: str, *, exit_code: object = None) -> str:
    explanation = _explanation(code)
    if explanation is None:
        explanation = "The console refused this request."
    body = (
        _heading("Refused") + "<p><code>" + escape(code) + "</code></p>\n" + _sentence(explanation)
    )
```
Views adds: fixed-explanation tables for `READ_*`, `ORIGIN_*`, `LABEL_*`, `SEMANTICS_*`, `REPORT_*`, `CITATION_*` and
`STORE_*` (seventh class), plus links to Run Status and `/runs`. Keep these in a **separate table** from
`pages.EXPLANATIONS` (research Pitfall 3: `test_every_console_code_renders_a_fixed_explanation`,
`tests/test_demo6_console_pages.py:263-276`, asserts `set(pages.EXPLANATIONS) == set(records.RESULT_CODES) |
set(pages.ADAPTER_CODES)`). Texts hold none of `\ / { } < >` or `Traceback`.

**Rules from research Pitfall 8:** render `row["outcome"]` and `row["outcome_display"]` verbatim, never spell `PASS`,
`FAIL`, `AUTHORITY_GAP`, `NOT_APPLICABLE`; no `run_service_*`, `demo5_*` or `aa4_*` module name prefix for this module; no
line over 100 chars; no `# noqa`; no docstring containing `consumption`, `retained`, `publish_v67`.

**Display cap (D90-09):** `json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)`, cut at 4096 characters
(an agent pick, ASCII so bytes == chars), plus a visible "truncated at 4096 bytes" note, inside an escaped `<pre>`.

---

### `src/hayes_verify/demo6_console.py` (modify: guarded reads and demo5 pipeline)

**Analog:** itself. Every new public read copies the `list_runs` / `read_review` shape.

**New imports** (current block `:28-31`): add `demo5_citations`, `demo5_labels`, `demo5_read_model`, `demo5_report`,
`demo5_semantics`. Closure-pin delta for `demo6_console`: first_party gains those five (labels is not in
`_RUN_SERVICE_FIRST_PARTY`, boundary `:72-93`). Tops unchanged (measured subset) unless R90-P1 lands the approver check
in the core module itself (it lands in `demo6_console_records`, so every pin whose closure includes records gains
`unicodedata`).

**Guarded-read shape to copy** (`demo6_console.py:659-694`, `read_review` `:697-732`):
```python
    try:
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
        ...
        return records.ConsoleResult(records.CONSOLE_OK, "", value)
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("listing", error))
```
`# noqa: BLE001 -- D88-07` is the established core precedent; the server stays at zero noqa.

**Store reads for a run** (research, verified): `store.read_run(run_id=..., store_root=workspace.store,
repository_root=workspace.sandbox)` as `list_runs` does at `:675-679`; add `store.read_sealed_files(...)` (same keyword
set) for `(package|None, terminal|None)`. "Sealed" means `terminal is not None`.

**Ledger lookup (D90-06, R90-P2 narrowing):** the one new `consumption` reach, a read-only
`store.read_consumption(authorization_id=..., store_root=workspace.store, repository_root=workspace.sandbox)`; returns
bytes or `None`. This is the only call site the narrowed needle exempts. Do not alias it or assemble the name.

**demo5 call order** (mirror of `scripts/demo5_real_render.py:347-389`, shape only, never imported; research code
example): `build_results(package=, manifest=, terminal=, events=, fixture_manifest=)` then `render_report(...)` then
`claim_mismatches(text, records=, fixture_manifest=)`. Explicit keywords, never `**inputs`, so `retained_set` and
`consumption` never appear. Catch the five refusal classes by module attribute:
```python
_REFUSALS = (report.ReportRefused, read_model.ReadModelRefused, labels.LabelRefused,
             citations.CitationRefused, semantics.UnknownToken)
    except _REFUSALS as refused:
        return ConsoleResult(refused.code, "", None)   # the code only; never str(refused)
```

**Records map for citations** (copy the six lines of `tests/demo5_report_support.py:68-94`, reimplement, do not import
tests):
```python
def _path(run_id: str, file_name: str) -> str:
    return citations.store_citation(run_id, file_name).split("#", 1)[0]

    records: dict[str, bytes] = {_path(run_id, "manifest.json"): manifest}
    if terminal is not None:
        records[_path(run_id, "terminal.json")] = terminal
    if package is not None:
        records[_path(run_id, "package.json")] = package
    for name, data in events:
        records[_path(run_id, "events/" + name)] = data
```

**Fixture manifest choice (Pitfall 4):** read `real_root / "tests" / "demo3_run_fixtures" / <corpus> / "manifest.json"`
for each name in `records.CORPUS_NAMES`; choose the one where `labels.fixture_manifest_bound(manifest_dict, fixture_dict)`
is true. Use `Path.read_bytes()` (the server bans `open`; the core already uses `read_bytes` at `:521`).

**CR89-IN-07/08/09/10 edits (same file):**
- `approve_review` `:525` approver check and `:539` `_write_once` (its `FileExistsError` currently falls into the broad
  `except` as `CONSOLE_STAGE_ERROR`; catch it and return `CONSOLE_APPROVAL_EXISTS`).
- `create_review` `:500`: `(directory / REVIEW_FILE_NAME).write_bytes(records.record_bytes(review))` becomes
  `_write_once(...)`. Re-measure the `dynamic` closure pin (boundary `:121`,
  `{"hayes_verify.aa4_run_record_sink:open"}`); a changed dynamic set is a STOP.
- `read_review` `:709-712`: compare stored `review["review_id"]` to the requested id (IN-10), mirroring the
  approval comparison at `:723-727`.
- `_start_checked` `:586-588` / `:608-611`: refuse the same links `read_review` refuses (IN-08), using `_is_link`.

---

### `src/hayes_verify/demo6_console_records.py` (modify: D90-03 approver check, new codes)

**Analog:** itself.

**Imports** (`:19-24`): add `import unicodedata` (R90-P1: the one new top, named in the plan). Closure pins that gain
`unicodedata`: `demo6_console`, `demo6_console_records`, `demo6_console_pages` (pages imports records), and
`demo6_console_server` (core closure); the new `demo6_console_views`. The adapter's extra tops
(`tops - core's pinned tops`, boundary `:482-488`) stay exactly `{html, http, urllib}`, since core pins gain it.

**Pure helper style to copy** (`:324-328`, `record_bytes`; `stage_error` `:320-321`): a small `Final`-free pure function:
```python
def approver_problem(approver: object) -> bool:
    """True when the approver is not a str with a visible character and no Cc or Cf character."""
    return (type(approver) is not str or re.search(r"\S", approver) is None
            or any(unicodedata.category(ch) in ("Cc", "Cf") for ch in approver))
```
Call it from `approve_review` in place of `:525`'s inline test, by bare global name so an in-memory disarm
(`test_..._is_load_bearing`) reaches it. Field-error text `APPROVER_FIELD_ERROR` (`pages:71`) may need a second fixed
sentence for the control-character case (no echo of the input).

**New codes** (`RESULT_CODES` `:60-84`, pinned `== 23` at `tests/test_demo6_console_records.py:379-381`): any new
`CONSOLE_*` (e.g. `CONSOLE_RUN_NOT_SEALED`, `CONSOLE_RUN_UNKNOWN`, `CONSOLE_CONTROL_UNKNOWN`, `CONSOLE_REPORT_MISMATCH`)
edits that pin; each needs an explanation in `pages.EXPLANATIONS` and a `STATUS_OF` entry. Alternative: adapter codes
in `pages.ADAPTER_CODES` (`:48-57`) which avoids the `== 23` edit. The plan picks one and states it.

---

### `src/hayes_verify/demo6_console_server.py` (modify: routes, same-origin, edges)

**Analog:** itself.

**Route pattern and keys to extend** (`:88-106`, `:219-248`). Existing shape:
```python
def match_route(path: str) -> tuple[str, str | None] | None:
    if path == "/":
        return ("new_review", None)
    ...
    found = re.fullmatch(_REVIEW_ROUTE_PATTERN, path)
    if found is None:
        return None
    return (_REVIEW_KEYS[found.group(2)], found.group(1))
```
Add `runs`, `run_status`, `run_results`, `control_detail`, `run_export`, `report_download`, `results_download`. Build the
patterns from `citations.RUN_ID_PATTERN` and `request_contract.CONTROL_ID_PATTERN`, never retyped. `control_detail` has
two ids: second element becomes a `str` or a `(run_id, control_id)` tuple. `route_path` must learn every new key or the
`?token=` redirect (`:386-387`) falls back to `"/"`. Edit in the same plan: `tests/test_demo6_console_server.py:1105`
(`set(CASE_KEYS) == set(server.ROUTES)`) and `:1121`.

**ROUTES table to extend** (`:595-605`) and handler signature `(handler, review_id, form)`:
```python
ROUTES: Final[dict[tuple[str, str], object]] = {
    ("GET", "new_review"): _get_new_review,
    ...
    ("GET", "result"): _get_result,
}
```

**Handler body pattern, read through the core, refuse or render** (`:466-473`, `:516-521`):
```python
def _review_or_refuse(handler, review_id):
    state = handler.console_state
    read = console.read_review(state.workspace, review_id, real_root=state.real_root)
    if read.code != records.CONSOLE_OK:
        handler._refuse(read.code)
        return None
    return read.value

def _get_plan(handler, review_id, form):
    found = _review_or_refuse(handler, review_id)
    if found is None:
        return
    review, _approval = found
    _html(handler, 200, pages.render_plan(review))
```

**Download responses** reuse `_respond` with `extra` (`:284-297`):
```python
handler._respond(200, body, "application/json; charset=utf-8",
                 (("Content-Disposition", 'attachment; filename="' + run_id + '-results.json"'),))
```
`body = records.record_bytes(results)` (D90-13). Report: `text.encode("utf-8")`, `text/markdown; charset=utf-8`.
`end_headers` (`:259-262`) appends `SECURITY_HEADERS` once on every response.

**D90-01 same-origin rule** replaces `_origin_allowed` (`:355-362`), evaluated at `:403`:
```python
    def _origin_allowed(self, port: object) -> bool:
        origins = self.headers.get_all("Origin")
        if origins is None:
            return True            # <-- the hole: no Origin accepted
        return len(origins) == 1 and origins[0] in (
            f"http://127.0.0.1:{port}", f"http://localhost:{port}")
```
New: Origin present means exactly one header equal to `"http://" + <Host>`; Origin absent means exactly one
`Sec-Fetch-Site` equal to `same-origin`; neither means 403 `CONSOLE_ORIGIN_REFUSED`. ("Origin wins" is an agent pick,
disclose.)

**D90-07 redirect** (`_post_start` `:567-582`, `_run_id_of` `:559-564`): re-validate the run id with
`re.fullmatch(citations.RUN_ID_PATTERN, run_id)` before building `Location`; fall back to the minimal result page.

**HEAD / Allow (IN-01, IN-02):** `_respond` `:297` skips `self.wfile.write(body)` when `self.command == "HEAD"`; the 405
at `:419-421` passes `Allow` built from `sorted(method for method, known in ROUTES if known == key)` through `extra`.
**Port (IN-03):** `parse_arguments` `:187-208`, `if port > 65535 or port == 80: return None`. **Bind (IN-04):** wrap the
`ThreadingHTTPServer(...)` call in `main` (`:630`) in `try/except OSError`, one fixed stderr line, return 2.

**Server source bans** (`tests/test_demo6_console_server.py:505-554`): no `print`, `open`, `getattr`, `setattr`,
`hasattr`, `vars`, `locals`, `globals`; no import of `argparse`, `hmac`, `os`, `socket`, `subprocess`; exactly one
`sys.stdout.write`, inside `main`; zero `noqa`. Closure-pin delta: first_party gains `demo5_citations`,
`demo5_read_model`, `demo5_report`, `demo5_semantics` (labels already there).

---

### `tests/test_demo6_console_inspection.py` (NEW; socketless handler tests)

**Analog:** `tests/test_demo6_console_server.py` helpers, imported not copied (the boundary file already does
`from tests.test_demo6_console_server import request_bytes`).

**Driver and request builder** (`:131-165`):
```python
def request_bytes(method, target, *, host=HOST, token=TOKEN, headers=(), body=b"",
                  content_type=server.FORM_CONTENT_TYPE) -> bytes:
    lines = [f"{method} {target} HTTP/1.1"]
    if host is not None: lines.append(f"Host: {host}")
    if token is not None: lines.append(f"Cookie: {COOKIE_PAIR_NAME}={token}")
    ...
def bound(base: str):
    opened = console.open_workspace(str(Path(base) / "ws"))
    assert opened.code == records.CONSOLE_OK
    state = server.ConsoleState(ws, TOKEN); state.port = PORT
    return server.make_handler(state), ws, state
```
Use `drive(handler, raw)` and `parse_response(...)` (`:108-124`). Build a real clean-corpus run in a
`tempfile.TemporaryDirectory()` workspace outside the repo, then plant by editing store bytes.

**Load-bearing leg style** (`:172-176`, boundary `:890-906`): every check has in-memory
`test_*_is_load_bearing`; RED printed with `_red(capsys, label)`, fails by `AssertionError`, never `ImportError`:
```python
        with pytest.raises(AssertionError):
            assert dropped, needle
        _red(capsys, label)
```
Skeleton-first RED commit (89-03/89-04 pattern): the views module is a stub returning `""` or `None` with the pin bump
and shard row in the same commit (`_tracked_module_names()` counts modules tracked at HEAD,
`tests/test_demo1a_profile_boundaries.py:525-543`).

**Plant discipline** (research): `plant_and_assert(code, mutate)` calls the real demo5 function directly and asserts the
exception's `.code == code` before driving the handler and asserting the body holds the code and fixed explanation.
Injection plants `monkeypatch.setattr(read_model, "build_results", raiser)` raising the real class built from the real
constant, labelled `injection`. Plant table is in 90-RESEARCH.md "Refusal codes per class" (class-to-test map for SC2).

**Write spy (no in-tree analog):** four hooks (`builtins.open`, `io.open`, `os.open`, `io.FileIO`) installed after the
run exists and before the downloads, assert `writes == []`, backstopped by a before/after sha256 listing (extend
`listing(ws)` at `test_demo6_console_server.py:648-650`). Recorder-install style follows boundary `:343-351`.

---

### `tests/test_demo6_console_views.py` (NEW; pure render)

**Analog:** `tests/test_demo6_console_pages.py` (PAGES / PAGE_IDS parametrization, `:263-276` explanation sweep, the
`test_the_escaping_is_load_bearing` disarm `monkeypatch.setattr(pages, "escape", str)`). Tests: every renderer escapes a
planted `<script>`; every demo5 code constant (sweep `vars(module)` for `^(READ|ORIGIN|LABEL|SEMANTICS|REPORT|CITATION)_[A-Z_]+$`)
has a fixed explanation; over-cap value truncated with a note (`cap == 4096`, planted 10,000 bytes).

---

### `tests/test_demo6_console_boundary.py` (modify)

**R90-P2 needle narrowing.** Current (`:251-256`, `:379-388`):
```python
FORBIDDEN_REACH_NEEDLES: Final[tuple[str, ...]] = (
    "retained", "consumption", "publish_v67", "install_network_block",
)
def forbidden_reach_problems(source: str, name: str, needles=FORBIDDEN_REACH_NEEDLES) -> list[str]:
    tree = ast.parse(source)
    return [f"{needle} {name} line {line}"
            for line, text in _flagged_names(tree)
            for needle in needles
            if needle in text]
```
Narrow by exempting exactly the identifier `read_consumption` (exact string match on the flagged text, not a substring
exemption) for the `consumption` needle only; every other hit (`publish_v67_consumption_record`, `consumption=`,
`retained*`) stays refused. Add a named call-site test: the only reach is one `store.read_consumption(...)` call
passing `authorization_id`, `store_root`, `repository_root` and nothing else. Extend the in-memory leg in
`test_the_forbidden_reach_sweep_is_load_bearing` (`:890-906`) with a plant that the narrowing still refuses
(`consumption=`, `x.consumption`) and one that the exempt call passes; its `assert tuple(...) == FORBIDDEN_REACH_NEEDLES`
at `:897` keeps the needle tuple unchanged.

**Module set and pins.** Add `"demo6_console_views"` to `CORE_MODULES` (`:59-63`) and a `CLOSURE_PINS` entry
(`:94-218`); first_party deltas listed under the three src files above; `EXPECTED_MODULES` follows.
**New test:** `test_console_inspection_passes_no_retained_set_and_no_consumption` using recorders on `build_results`,
`render_report`, `claim_mismatches` (recorder style at `:709` `test_console_journey_recorders_are_load_bearing`).

---

### `tests/test_demo6_console_server.py` (modify)

**`request_bytes` Origin default (Pitfall 2).** Before (`:149-155`) POST adds no Origin. After D90-01 every POST gets
403. Edit once: for `POST`, when `headers` has neither `Origin` nor `Sec-Fetch-Site`, append
`Origin: http://<host>` (nothing when `host is None`), with an `origin` keyword to opt out. The foreign-origin test
(`:458-469`) passes an explicit Origin and must not get a second. The plan states whether the default is off in the RED
commit.

Extend `test_exactly_one_exact_name_cookie_pair_counts` with D90-02's three cases; add
`test_the_cookie_parser_mutants_are_killed` (in-memory `casefold` / `multi_header_join` mutants). Add the HEAD, Allow,
port-80 (`parse_arguments(["--workspace","a","--port","80"]) is None`, also `00080`) and bind-failure tests;
`test_the_launch_arguments_line_and_token` (`:567-577`) gets the two new refused values. The bind test monkeypatches
`server.ThreadingHTTPServer` with an `OSError` raiser (this amends agent pick 9, disclose; AST-only is the fallback).
Edit `test_the_result_page_after_a_restart_says_no_result_in_this_launch` (`:834-845`) for D90-06.

---

## Shared Patterns

### One escaping home
**Source:** `src/hayes_verify/demo6_console_pages.py:152-154`
**Apply to:** every renderer in `demo6_console_views.py` and every edited page
```python
def escape(value: object) -> str:
    return html.escape(str(value), quote=True)
```

### Core guard, C7 refusal form
**Source:** `src/hayes_verify/demo6_console.py:659-694` (`_workspace_problem` first, broad `except` last)
**Apply to:** every new core read (inspection reads, ledger lookup)
```python
        refusal = _workspace_problem(workspace, real_root)
        if refusal is not None:
            return _refused(*refusal)
    ...
    except Exception as error:  # noqa: BLE001 -- D88-07: every exception is the C7 form
        return _refused(records.CONSOLE_STAGE_ERROR, records.stage_error("listing", error))
```

### Coded refusal over the wire
**Source:** `src/hayes_verify/demo6_console_server.py:299-302`, status table `:109-121` (default 409)
**Apply to:** every new refusal (404 for unknown run or control, 409 for not sealed and every demo5 or STORE code)
```python
    def _refuse(self, code: str, status: int | None = None, *, exit_code: object = None) -> None:
        shown = STATUS_OF.get(code, _OTHER_STATUS) if status is None else status
        body = pages.render_refusal(code, exit_code=exit_code).encode("utf-8")
        self._respond(shown, body, _HTML)
```

### Canonical JSON
**Source:** `src/hayes_verify/demo6_console_records.py:324-328` (`record_bytes`)
**Apply to:** the results JSON download (D90-13) and the citation display `<pre>`

### Security headers once, every route
**Source:** `demo6_console_server.py:58-64`, `:259-262`; every-route test `test_every_route_response_carries_the_security_headers` is extended with the new routes (edit `_header_cases`, `test_demo6_console_server.py:178-196`)

### Module-add touchpoints (OQ-9)
**Apply to:** the plan that adds `demo6_console_views.py`: (1) `tests/test_demo1a_profile_boundaries.py:1600` `71` to `72`,
a Phase 90 docstring paragraph, `"demo6_console_views.py"` into `new_since_phase_23` (`:1593-1596`);
`len(outside - new_since_phase_23) == 35` stays; (2) boundary `CORE_MODULES` and `CLOSURE_PINS`; (3) both new test files
into shard-6 in `tests/suite_shards.json` with the measured `--collect-only` delta, same delta to
`unsharded_collected`; (4) the file and the bump in the same commit.

### Lint and worktree
Lint only edited files, never `--fix`, never repo-wide; run `tests/test_lint_line_length_regression.py`. Never
`git clean`, `reset`, `stash`, `checkout --`, `restore --`, never `--basetemp`.

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| write-open spy helper | test helper | event-driven | No write-open spy exists in tests; compose from research's four-hook sketch and the boundary recorder style, backed by a digest comparison |

## Metadata

**Analog search scope:** `src/hayes_verify/demo6_console*.py`, `tests/test_demo6_console_*.py`, `tests/demo5_report_support.py`, `tests/test_demo1a_profile_boundaries.py`
**Files scanned:** 12 read (targeted ranges); research and ruling files read in full
**Pattern extraction date:** 2026-12-17
