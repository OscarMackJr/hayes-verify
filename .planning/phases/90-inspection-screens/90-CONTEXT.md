# Phase 90: Inspection Screens - Context

**Gathered:** 2026-12-17
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 90 adds the four inspection screens to the Phase 89 adapter (`src/hayes_verify/demo6_console_server.py`,
`demo6_console_pages.py`) over the Phase 88 core (`demo6_console.py`, `demo6_console_records.py`):
- Run Status;
- Results;
- Control Detail;
- Export.

They render from the workspace store, the demo5 read model (`build_results`), the label and citation helpers
(`demo5_labels`, `demo5_citations`) and the report (`render_report`, `claim_mismatches`). Every screen shows the
fixture-run label. Every read-model and report refusal renders a coded-refusal view, never a traceback.
Requirements: RCVIEW-01 and RCVIEW-02 (SC1-SC3).

Before the screens, the phase settles the Phase 89 findings carried into it by R89-C3 (CR89G-WR-01/02,
CR89G-IN-01..05), plus the CR89-IN items the developer folded in here (D90-04).

The real-browser journey checkpoint and the governed suite are Phase 91.

Unchanged by this phase:
- `cli.py` and `pyproject.toml` (RCSRV-01);
- the authorization schema;
- the run service and the store;
- the demo5 read model, labels, citations and report modules;
- CLAUDE.md § Scope. Every run evaluates the fixture corpus.

</domain>

<decisions>
## Implementation Decisions

Every decision below is a developer selection from this discussion (2026-12-17), and every one was the Recommended
option. The binding rulings already on record are not restated as new decisions:
- Q2: stdlib server.
- Q3: all eight screens, fixture runs only.
- Q5: fixture-only, enforced by test.
- OQ-1: sandbox root.
- OQ-4: separate approval record.
- OQ-7: the default is refusal of any store without a console marker.
- OQ-9: bump the module-count pin per plan and name each module.

They are recorded in `.planning/v8.0-MILESTONE-START-RULINGS.md` and `.planning/v8.0-RESEARCH-RULINGS.md`. These still
stand:
- Phase 88's D88-01..15;
- Phase 89's D89-01..13, R89-P1/P2 and R89-C1..C3.

In particular:
- consumption= and retained_set_directory are never passed (RCBND-03);
- the adapter's extra closure tops stay exactly `{"html", "http", "urllib"}` (R89-P1). A new top is a STOP, not a pick.

### Carried Phase 89 findings (R89-C3)
- **D90-01: CR89G-WR-01. Require same-origin on every POST, and rewrite T-89-81.**
  - Every POST must carry either `Origin` equal to the console's own origin (`http://127.0.0.1:<bound port>` or
    `http://localhost:<bound port>`, matching the Host the request used), or `Sec-Fetch-Site: same-origin`. A POST
    with neither gets a coded 403 refusal page, before routing. This closes CR89-IN-12 for browser requests.
  - Tests:
    - the reviewer's no-Origin reproduction (POST /reviews and /approve with the cookie and no Origin) is now refused;
    - a correct Origin is accepted, and so is `Sec-Fetch-Site: same-origin`;
    - a foreign Origin and `Sec-Fetch-Site: cross-site` are refused.

    Each check has an in-memory load-bearing leg.
  - T-89-81 is superseded by a Phase 90 threat row. Its rationale states what is accepted:
    - a non-browser loopback service that has received the cookie can replay it with the right Host and Origin;
    - such a service can deny service by planting a duplicate cookie.

    The row names the enforcing tests for what is mitigated. 89-06-PLAN.md is not edited.
- **D90-02: CR89G-WR-02. Add the reviewer's three cookie cases** to `test_exactly_one_exact_name_cookie_pair_counts`:
  - `(pair, "theme=dark")`, two headers with one console pair: refused;
  - the upper-cased name alone (`COOKIE_PAIR_NAME.upper() + "=" + TOKEN`): refused;
  - an upper-cased junk pair followed by the real pair: accepted (200).

  The `casefold` and `multi_header_join` mutants are proved killed in memory.
- **D90-03: CR89G-IN-02. The approver check refuses** any character whose `unicodedata.category` is `Cc` or `Cf`
  (for example zero-width space, RLO, `\x01`). The refusal is a field error beside the input. Named test, RED first.
- **D90-04: Folded Info items** (the developer selected all four groups):
  - **CR89G-IN-05.** The Target refusal page (pinned copy unreadable) gets a link back to the review and the runs
    index. It still fails closed.
  - **Server edges:**
    - CR89-IN-01: HEAD gets no 501 body;
    - CR89-IN-02: 405 carries an `Allow` header;
    - CR89-IN-03: `--port` refuses a value whose URL no browser request could pass the Host check with (the planner
      names the exact rule);
    - CR89-IN-04: a bind failure gives a coded message and non-zero exit, not a traceback.
  - **Core records:**
    - CR89-IN-07: two concurrent approvals give APPROVAL_EXISTS, not 500;
    - CR89-IN-08: `start_run` refuses the links that `read_review` refuses;
    - CR89-IN-09: `review.json` is write-once through `_write_once`;
    - CR89-IN-10: `read_review` checks that the stored id equals the requested id.
  - **Cookie Info:** CR89G-IN-01 (the `value == ""` branch is an equivalent mutant) and CR89G-IN-03 (a quoted cookie
    value is refused, which fails closed) are documented in code comments and the SUMMARY. No behaviour change.
  - Each behaviour fix has a named test, RED first.

  Still carried:
  - to the v8.0 close: CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04;
  - to Phase 91: CR89-IN-13 (shard-6 re-measure), the browser journey (D89-09) and the governed suite (Q7).

  An agent pick extends the every-route security-header test to the new routes (D90-05).

### Run addressing (RCVIEW-01)
- **D90-05: Store-backed run routes.**
  - `/runs` is the index, built from `list_runs`. A run the store refuses is listed with its code, never hidden.
  - `/runs/<run_id>`: Run Status.
  - `/runs/<run_id>/results`: Results.
  - `/runs/<run_id>/controls/<control_id>`: Control Detail.
  - `/runs/<run_id>/export`, plus the two downloads (D90-11).

  A run id and a control id are shape-checked by the route pattern before any store read. A control id must be one of
  the run's manifest controls. Every new route goes into `ROUTES`, and the every-route security-header test covers
  it. GET never changes state.
- **D90-06: A review finds its run from the store ledger.**
  - The review pages read the store's consumed record for the review's `authorization_id`, through the store reader,
    never by a raw path. The record holds the `run_id`, so the review links to Run Status.
  - There is no new console record, and no review-to-run state held in memory. This survives a restart.
  - With no ledger entry, the review shows "not started".
- **D90-07: The Phase 89 result page now redirects.**
  - When the envelope carries a run id, POST Start 303-redirects to `/runs/<run_id>`.
  - Otherwise (a refused start, or CONSOLE_ENVELOPE_MALFORMED), the minimal result page remains. It shows the code,
    the exit code and "consult the run listing", with a link to `/runs`.
  - This is the replacement D89-12 planned for.
- **D90-08: An unsealed run** (no package or terminal yet, for example after a crash mid-run):
  - Run Status shows the manifest, the events recorded so far with their lifecycle states, and a coded "run not
    sealed" notice.
  - Results, Control Detail and Export refuse it with that code.
  - There is no polling, because start blocks (D89-12).

### Control Detail and refusals (RCVIEW-01)
- **D90-09: Control Detail resolves each citation.**
  - The page shows the `build_results` row:
    - outcome and display;
    - condition codes;
    - mismatch detail;
    - applicability source;
    - accounting state and reason;
    - origin.
  - Then, for each cited record:
    - its citation;
    - its origin from `cited_record_origins`;
    - the value it resolves to through `resolve_store_citation`.
  - A citation that fails to resolve gets its own coded row, and the rest of the page still renders.
  - **Display:** each resolved value is JSON with sorted keys, indented, in an escaped `<pre>`. It is capped at a fixed
    byte size, the planner names the figure, and a visible "truncated at N bytes" note is shown. The full value is in
    the results JSON export.
- **D90-10: The coded-refusal view shows the code and a fixed explanation** (the same form as D89-08). Every refusal
  class has a fixed, plain explanation: `READ_*`, `ORIGIN_*`, `LABEL_*`, `SEMANTICS_*`, `REPORT_*` and `CITATION_*`,
  plus the console's own codes. The view also shows:
  - the fixture-run label;
  - links to Run Status and the runs index.

  It shows no detail text, path, raw value or traceback. SC2 is proved by a planted refusal for each class, and the
  plan names the class-to-test map.

### Export (RCVIEW-02)
- **D90-11: An Export page with two downloads.**
  - `GET /runs/<id>/export` is a page with two links.
  - `GET .../export/report.md` serves the `render_report` bytes unaltered, as `text/markdown; charset=utf-8` with
    `Content-Disposition: attachment`.
  - `GET .../export/results.json` serves the `build_results` output.
  - No file is written. A test spies on file opens for writing during both downloads.
  - The security headers apply to both downloads.
- **D90-12: A claim mismatch refuses only the report.**
  - `claim_mismatches(...)` runs before the report is served. A non-empty result refuses the report download with a
    coded view that shows the mismatch count, not the lines.
  - The results JSON is still offered, because `build_results` checked its own schema.
  - Refusal is per download.
- **D90-13: The results JSON is canonical.** The `build_results` dict is serialized as UTF-8 JSON with sorted keys, in
  the same form as the console's other records, so two downloads of one run are byte-equal. A test pins this.

### Claude's Discretion (agent picks under Q8, recorded as picks, not rulings)
- **Module split.** Whether the inspection rendering goes into `demo6_console_pages.py` or into a new module (for
  example `demo6_console_views.py`), and whether the store-reading for inspection goes into the core or into a new
  read module. Each new module is named in the plan and bumps the `tests/test_demo1a_profile_boundaries.py` pin (now
  `== 71`) in the same plan (OQ-9). Use no `run_service_`, `demo5_` or `aa4_` prefix. The RCBND-01 closure and
  denylist must still hold.
- **The plan order.** The carried-findings plan (D90-01..04) comes first, as in D89-01. The order after it is an agent
  pick.
- Test file names and shard placement (RCBND-04).
- The display cap figure (D90-09).
- The fixed explanation texts (D90-10).
- The Run Status layout of events and lifecycle states.
- How refusals are planted in tests: corrupt store bytes in a `tmp_path` workspace, or in-memory inputs, per class.
  The planner states which for each class and proves each plant reaches the intended code.
- The exact `--port` rule for CR89-IN-03 (D90-04).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings
- `.planning/v8.0-MILESTONE-START-RULINGS.md`: Q1-Q9 (Q3 screens, Q5 boundary, Q7 close, Q8 unattended pace).
- `.planning/v8.0-RESEARCH-RULINGS.md`: OQ-1, OQ-4, OQ-9.
- `.planning/phases/89-server-preparation-screens/89-CHECKPOINT-CLOSE.md`: R89-C1..C3. R89-C3 carries CR89G to
  Phase 90.
- `.planning/phases/89-server-preparation-screens/89-CHECKPOINT-PLAN-RULINGS.md`: R89-P1 (adapter tops pin) and
  R89-P2.

### Requirements and roadmap
- `.planning/REQUIREMENTS.md`: RCVIEW-01/02 (lines 85-91).
- `.planning/ROADMAP.md` § Phase 90: SC1-SC3.

### Carried findings (full text and suggested fixes)
- `.planning/phases/89-server-preparation-screens/89-REVIEW-GAPS.md`: CR89G-WR-01/02 and CR89G-IN-01..05.
- `.planning/phases/89-server-preparation-screens/89-REVIEW.md`: CR89-IN-01..13.
- `.planning/phases/89-server-preparation-screens/89-06-PLAN.md`: T-89-81 and T-89-82, the rows D90-01 supersedes.
  Do not edit this file.

### Research
- `.planning/research/v8.0/RESEARCH.md`:
  - § 2: the read-model, labels, semantics, report and citation surfaces, and their refusal codes;
  - § 4: what backs Run Status, Results, Control Detail and Export, and the never-call list;
  - § 5.4: socketless testing.
- `.planning/phases/89-server-preparation-screens/89-CONTEXT.md` and
  `.planning/phases/88-console-core-fixture-only-boundary/88-CONTEXT.md`.

### Project rules
- `CLAUDE.md`: threat-model rule, interpreter binding, protected worktree, § Scope.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo6_console.list_runs`: rows of `run_id` plus the manifest and event count, or a refusal code. It goes through
  `store.read_run`.
- `run_service_store`:
  - `read_run` (`:620`): the manifest and events;
  - `read_journal` (`:635`);
  - `read_sealed_files` (`:700`): the package and terminal, each None until published;
  - `read_consumption` (`:857`) and `read_consumed_ids` (`:882`): the ledger entry (holding `run_id`) for D90-06.
- `demo5_read_model.build_results(*, package, manifest, terminal, events, fixture_manifest)`: never pass
  `retained_set` or `consumption`.
- `demo5_report.render_report(...)` and `claim_mismatches(text, *, records, fixture_manifest)`. `run_inputs(records)`
  maps the records.
- `demo5_labels.run_label` (the fixture case whenever no retained set is passed) and `cited_record_origins`.
- `demo5_citations.resolve_store_citation`.
- `scripts/demo5_real_render.py:347-360` (`render_checked`) shows the call order and the refusal tuple. The console
  must not import it: it imports `tests` helpers.
- `demo6_console_server`:
  - `ROUTES`, `match_route` and `route_path`;
  - `SECURITY_HEADERS`;
  - `_refuse` and `_html`;
  - `_post_start` and `_get_result` (D90-07);
  - `_origin_allowed` (`:403`, used today only when Origin is present: D90-01).
- `demo6_console_pages`: `render_result`, the refusal page and the escaping helpers.

### Established Patterns
- Socketless handler tests use `request_bytes` and a stub server. `main` is never started in tests.
- Every check has an in-memory `test_*_is_load_bearing` leg. RED fails by AssertionError. A disarm happens in memory
  only. Pre-registered figures, and a mismatch is a STOP.
- The RCBND-01 closure and tops pin, the module-set pin (`test_the_demo6_module_set_is_the_expected_one`) and the
  denylist are in `tests/test_demo6_console_boundary.py`.
- `ruff`: lint only the edited files. Run the line-length regression gate.

### Integration Points
- `tests/test_demo1a_profile_boundaries.py:1600` (`len(outside) == 71`) is bumped by each plan that adds a module.
- `tests/suite_shards.json`: shard counts and `unsharded_collected` (shard-6 is now 1904, unsharded 10308).

</code_context>

<specifics>
## Specific Ideas

- After a restart, a review still links to its run, because the store's ledger is the authority (D90-06). The
  console holds no run state of its own.
- A report download is never offered unless every claim re-resolves (D90-12). The results JSON stands on its own
  schema check.

</specifics>

<deferred>
## Deferred Ideas

- CR89-IN-05, IN-06 and IN-11, and CR89G-IN-04, are carried to the v8.0 close.
- To Phase 91:
  - CR89-IN-13 (the shard-6 re-measure);
  - the real-browser journey, keyboard and contrast checks (D89-09);
  - the governed suite (Q7).
- Polling or a background run thread is not planned: start blocks (D89-12).

</deferred>

---

*Phase: 90-inspection-screens*
*Context gathered: 2026-12-17*
