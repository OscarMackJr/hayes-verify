# Phase 89: Server & Preparation Screens - Context

**Gathered:** 2026-12-17
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 89 delivers a stdlib `http.server` adapter, started as `./.venv/Scripts/python.exe -m hayes_verify.<module>`, over
the Phase 88 core (`src/hayes_verify/demo6_console.py`, `demo6_console_records.py`). It serves four preparation
screens: New Review, Target/Classification, Review Plan and Authorization. The adapter is bound to loopback, checks the
Host header and a per-launch token, and escapes every value. Requirements: RCSRV-01..03, RCPREP-01, RCPREP-02. SC5 says
the Phase 88 boundary tests (RCBND-01) still pass with the adapter in place.

Before the adapter, the phase fixes the Phase 88 findings carried into it (D89-01). Run Status, Results, Control
Detail and Export are Phase 90. The real-browser journey checkpoint and the governed suite are Phase 91.

Unchanged by this phase:
- `cli.py` and `pyproject.toml` (RCSRV-01);
- the authorization schema;
- the run service;
- CLAUDE.md § Scope. Every run evaluates the fixture corpus.

</domain>

<decisions>
## Implementation Decisions

Every decision below is a developer selection from this discussion (2026-12-17), and every one was the Recommended
option. The binding rulings already on record are not restated as new decisions:
- Q2: stdlib server, no new dependencies.
- Q3: all eight screens, fixture runs only.
- Q5: fixture-only, enforced by test.
- OQ-1: sandbox root, tested.
- OQ-4: a separate console record; approve and start are two requests.
- OQ-9: bump the module-count pin per phase and name each module.

They are recorded in `.planning/v8.0-MILESTONE-START-RULINGS.md` and `.planning/v8.0-RESEARCH-RULINGS.md`. Phase 88's
D88-01..15 still stand (`88-CONTEXT.md`).

### Carried Phase 88 findings (R88-C1, R88-C4, R88-C7, R88-C8)
- **D89-01: Fix the core items first.** The first plan fixes these, before any adapter code. Each fix is RED-first,
  and each has a named test.
  - **CR88-WR-02.** A malformed capture still returns the run service's exit code, and the result says that `main`
    was called. Correct T-88-45's wording ("the start may have run; consult `list_runs`"). The renderer (D89-08) points
    the reviewer to the run listing for this code.
  - **CR88-WR-03.** Write-once records (the approval and the marker) are created and written in one exclusive handle.
    A failed write removes the partial file. A test makes the write raise once, then shows that a second approve
    succeeds.
  - **CR88-WR-04.** One guard, called at the top of `create_review`, `approve_review`, `start_run` and `list_runs`. It
    checks:
    - the type;
    - that the layout is the one derived from `root`;
    - the marker bytes;
    - `_sandbox_problem`.

    Tests: a junction-swap leg for `reviews`, and a hand-built foreign-store `Workspace` leg for `start_run`.
  - **CR88-IN-01.** A recorder for environment reads (`os.getenv` and `os.environ` access), or an AST sweep over the
    core's first-party closure, so that "no environment reads" is enforced.
  - **CR88-IN-02.** `packed-refs` is decoded per line, as bytes. One non-ASCII line no longer breaks `read_commit`.
  - **CR88-IN-03.** An unmarked directory that holds only console layout names gets a distinct coded detail, "half-built
    workspace", rather than CONSOLE_WORKSPACE_FOREIGN. The adapter can then tell the developer what to remove. Choosing
    between this detail and a cleanup on failure is a planner pick, and the cleanup must be non-recursive and
    per-entry.
  - **G2W-01.** A test that reaches `_identity`'s own narrow `except` (for example, a stat that raises
    `PermissionError`) and proves it fails closed. A mutant that widens or removes the narrowing must turn it red.
  - **G2W-02.** A bare alias-root case: the repository root's own UNC alias is refused by the pure guard, which kills
    the mutant that drops the "candidate itself" leg.
  - **G2I-01.** A test for the "unidentifiable root counts as overlapping" pick.
  - **G2I-02.** An invalid or over-long workspace name is refused with its own reason, not "overlaps the repository".
- **D89-02: Still carried.**
  - **CR88-IN-04** (the shard-6 `seconds` figure) is re-measured at the Phase 91 governed suite.
  - **G2I-03** (a false refusal when two cloned volumes share a serial) stays a reasoned, accepted risk, carried to
    the v8.0 close.
- **D89-03: The RCBND-01 tops pin (R88-C1)** is added in the plan that creates the adapter. It pins the adapter's
  extra closure tops to exactly `{"http", "urllib"}`, beside the existing core pin in
  `tests/test_demo6_console_boundary.py`, with a load-bearing leg.

### Access control (RCSRV-02, OQ-8)
- **D89-04: The token is given once in the URL, then kept in a cookie.**
  - At launch the server prints `http://127.0.0.1:<port>/?token=<token>`. The token comes from `secrets` and is new at
    each launch.
  - The first request with a valid token sets an `HttpOnly; SameSite=Strict` cookie, then 303-redirects to the same
    path without the query, so the token leaves the address bar.
  - Every later request, GET or POST, needs the cookie. A missing or wrong token gets a coded refusal page. That page
    echoes no input.
  - Compare tokens with `hmac.compare_digest`.
- **D89-05: The Host header must equal `127.0.0.1:<bound port>` or `localhost:<bound port>` exactly.** Anything else
  is refused before routing, which guards against DNS rebinding.
- **D89-06: A `--port` flag, default 0.** The OS picks a free port and the printed URL shows it. The Host check uses the
  bound port.
  - A pure bind-policy function returns `("127.0.0.1", port)` and refuses any other host. It is tested directly.
  - `main` is never started in tests. The netblock blocks `bind`.

### Pages (RCSRV-03)
- **D89-07: No JavaScript, and a strict set of security headers.**
  - Pages are plain HTML forms. Every response carries:
    - `Content-Security-Policy` with `default-src 'none'`, plus only what the stylesheet route needs (for example
      `style-src 'self'`; `form-action 'self'`);
    - `X-Frame-Options: DENY`;
    - `Cache-Control: no-store`;
    - `X-Content-Type-Options: nosniff`.
  - A test asserts these headers on every route's response.
  - Escape every record value with `html.escape(..., quote=True)`. The planted `<script>` fixture test
    (`test_console_escapes_every_record_value`) covers every page that renders a record value.
- **D89-08: Coded refusals render as a page.** Every `ConsoleResult` code from the core renders as a page that shows
  the code and a fixed, plain explanation. It shows no traceback, path or raw value (C7 form, D88-07). For
  CONSOLE_ENVELOPE_MALFORMED it also shows the exit code and points to the run listing (D89-01, WR-02).
- **D89-09: Accessibility checks are automated where they are structural.** Tests parse each page with
  `html.parser` and assert:
  - `<html lang>` and a `<title>`;
  - exactly one `<h1>`;
  - every input has a `<label for>`;
  - field errors appear as text beside the field.

  Real-browser use, keyboard flow and contrast are judged by the developer at the Phase 91 human checkpoint. No test
  stands in for that.

### Target/Classification (RCPREP-01, OQ-5)
- **D89-10: A shape check plus a notice.**
  - Validate the typed target repository and commit against `run_service_request`'s `TARGET_REPOSITORY_PATTERN` and
    `COMMIT_SHA_PATTERN`.
  - Show the package kind from `demo3_fixture_run.document_kind_of` over the pinned applicability records.
  - Show a prominent notice that the fixture corpus is evaluated whatever target is typed (`run_service_entry.py:32`, "No request-target versus fixture-target check"; the
    research cites it as `:30-31`).
  - Claim nothing about the target itself. Call no subprocess classifier: `demo0_external_target_criteria` and
    `demo1a_target_resolution` reach `subprocess`.
  - The fixture-run label "Fixture run: no material was retained from the target" (`demo5_labels.py:91`) appears on
    every preparation screen.
- **D89-11: The Review Plan is read-only.** It shows the 21 controls of the 2.0.3 approved profile and the pin. There
  is nothing to choose.

### Start (RCPREP-02)
- **D89-12: Start blocks, then redirects.**
  - `POST` Start calls `start_run` under the core's single-flight lock and waits for the fixture run to seal.
  - It then 303-redirects to a minimal result page that shows the code, the exit code and the run id. Phase 90
    replaces this page with Run Status.
  - A start that arrives while a run is in progress gets the coded busy refusal (D88-06).
  - There is no polling and no background thread.
- **D89-13: Approve and Start are separate POSTs.** Each POST needs the token cookie. A test proves that a start without
  an approval record is refused. GET never changes state.

### Claude's Discretion (agent picks under Q8, recorded as picks, not rulings)
- **Module names and split.** For example `demo6_console_server.py` for the adapter, and an optional
  `demo6_console_pages.py` for rendering. Each module is named in the plan, and the
  `tests/test_demo1a_profile_boundaries.py` pin (now `== 69`) is bumped in the same plan (OQ-9). Use no `run_service_`,
  `demo5_` or `aa4_` prefix, and no subpackage.
- **The route table and URL shapes.** POST-redirect-GET for every state change.
- **The stylesheet:** one static route that serves fixed bytes.
- **The order of plans after the D89-01 fix plan, test file names and shard placement.** Each new test file goes in
  exactly one shard of `tests/suite_shards.json` (RCBND-04).
- **The cookie name, the token length (at least 32 bytes from `secrets.token_urlsafe`), and the refusal codes the
  adapter adds.**
- **Whether CR88-IN-03 is fixed by a distinct detail or by cleanup on failure** (D89-01).
- **Where the server's access log goes.** `BaseHTTPRequestHandler.log_message` writes to stderr. It must never write to
  stdout, because `main`'s envelope capture uses a process-global `redirect_stdout` (CR88-WR-02). A test asserts this.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings
- `.planning/v8.0-MILESTONE-START-RULINGS.md`: Q1-Q9 (Q2 stack, Q3 screens, Q5 boundary, Q8 unattended pace).
- `.planning/v8.0-RESEARCH-RULINGS.md`: OQ-1 sandbox root, OQ-4 approval record, OQ-9 module pin.
- `.planning/phases/88-console-core-fixture-only-boundary/88-CHECKPOINT-CLOSE.md`: R88-C1 (tops pin to Ph 89),
  R88-C4 (WR-02..04 and IN-01..04 carried).
- `.planning/phases/88-console-core-fixture-only-boundary/88-CHECKPOINT-GAPS2.md`: R88-C7/C8 (G2W, G2I carried).

### Requirements and roadmap
- `.planning/REQUIREMENTS.md`: RCSRV-01..03, RCPREP-01/02 (lines 66-82), RCBND-01..04 (lines 45-63).
- `.planning/ROADMAP.md` § Phase 89: SC1-SC5. SC1's `<v8.0-open>` is the v8.0 base. The v7.2 close is `31bd327fdd`
  (tag `v7.2`), and the v8.0 start rulings are at `310fc6bf5d`. The planner picks and names the base.

### Carried findings (full text and suggested fixes)
- `.planning/phases/88-console-core-fixture-only-boundary/88-REVIEW.md` § CR88-WR-02..04, CR88-IN-01..04.
- `.planning/phases/88-console-core-fixture-only-boundary/88-REVIEW-GAPS2.md` § G2W-01/02, G2I-01..03.

### Research
- `.planning/research/v8.0/RESEARCH.md`:
  - § 4: what backs each screen, and the never-call list;
  - § 5.1: placement;
  - § 5.4: socketless testing;
  - § 6: Q5 enforcement;
  - § 7: governance sweeps a new module or test trips;
  - Risks and pitfalls.
- `.planning/phases/88-console-core-fixture-only-boundary/88-CONTEXT.md`: D88-01..15, the core's contract.

### Project rules
- `CLAUDE.md`: threat-model rule, interpreter binding, protected worktree, § Scope.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `src/hayes_verify/demo6_console.py`: `open_workspace`, `create_review`, `approve_review`, `start_run`, `list_runs`
  and `read_commit`. Each returns a `records.ConsoleResult`.
- `src/hayes_verify/demo6_console_records.py`: the review, approval, request and authorization builders,
  `spent_id_problem`, `stage_error` (the C7 form) and the `CONSOLE_*` codes.
- `run_service_request.TARGET_REPOSITORY_PATTERN` and `COMMIT_SHA_PATTERN`: the target shape check.
- `demo3_fixture_run.document_kind_of` and `docs/run_service/PINNED_APPLICABILITY_RECORDS.json`: the package kind.
- `docs/run_service/RUN_SERVICE_APPROVED_PROFILE_2_0_3.json`: the Review Plan.
- `demo5_labels.py:91`: the fixture-run label.

### Established Patterns
- The Phase 88 boundary tests (`tests/test_demo6_console_boundary.py`):
  - a static closure pin with `tops` and a denylist;
  - journey recorders on connect, `create_connection`, `getaddrinfo`, `urlopen` and `Popen`;
  - every check has an in-memory `test_*_is_load_bearing` leg;
  - `test_the_demo6_module_set_is_the_expected_one` pins the demo6 module set and must name the new modules.
- Socketless adapter tests drive `BaseHTTPRequestHandler` with `rfile`/`wfile` `io.BytesIO` objects and a stub server
  (research § 5.4).
- RED fails by AssertionError. A disarm happens in memory only. Pre-registered figures, and a mismatch is a STOP.
- `ruff`: lint only the edited files. Run the line-length regression gate.

### Integration Points
- The adapter imports only the core, the records module, and the read-only helpers above. The closure test must still
  exclude the RCBND-01 denylist (`riskmvp_fetch`, `demo1b_*`, `aa4_*`, `fixture_package_launcher`, git readers,
  `provenance`, `cli`, `run_service_retained`).
- `tests/test_demo1a_profile_boundaries.py:1590` (`len(outside) == 69`) is bumped by each plan that adds a module.
- `tests/suite_shards.json`: shard counts and `unsharded_collected`.

</code_context>

<specifics>
## Specific Ideas

- The launch line printed to the console is the only place the token appears in the open.
- The result page after Start is deliberately minimal (code, exit code, run id), so that Phase 90's Run Status
  replaces it rather than competing with it.

</specifics>

<deferred>
## Deferred Ideas

- Run Status polling and the inspection screens belong to Phase 90.
- Real-browser, keyboard and contrast checks belong to the Phase 91 human checkpoint.
- CR88-IN-04 is re-measured at the Phase 91 suite, and G2I-03 is carried to the v8.0 close (D89-02).
- A run-service seam to capture the envelope without `sys.stdout` (CR88-WR-02's "better fix") is out of scope under
  OQ-1. It is noted for the developer and not planned.

</deferred>

---

*Phase: 89-server-preparation-screens*
*Context gathered: 2026-12-17*
