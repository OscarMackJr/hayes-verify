---
phase: 90
reviewed: 2026-12-18T04:34:27Z
depth: standard
files_reviewed: 14
files_reviewed_list:
  - src/hayes_verify/demo6_console.py
  - src/hayes_verify/demo6_console_pages.py
  - src/hayes_verify/demo6_console_records.py
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_views.py
  - tests/suite_shards.json
  - tests/test_demo1a_profile_boundaries.py
  - tests/test_demo6_console_boundary.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_inspection.py
  - tests/test_demo6_console_pages.py
  - tests/test_demo6_console_records.py
  - tests/test_demo6_console_server.py
  - tests/test_demo6_console_views.py
findings:
  critical: 0
  warning: 3
  info: 9
  total: 12
status: issues_found
---

# Phase 90: Code Review Report

**Reviewed:** 2026-12-18T04:34:27Z
**Depth:** standard
**Files Reviewed:** 14
**Status:** issues_found

## Narrative Findings (AI reviewer)

## Summary

Scope: `git diff 37dda54ee9 645649b8ab` over the 14 files named by the orchestrator, plus their immediate
callees (`run_service_store.read_consumption`, `demo5_citations.resolve_store_citation`, `pages._page`,
`pages._link` and `pages.render_authorize`). I read 90-CONTEXT.md (D90-01..13), the R90-P1/P2 and R90-E1 rulings,
and the 90-09 SUMMARY deviations.

The security of the loopback console holds up under adversarial reading:

- **Same-origin POST rule.** It runs before routing and before the body is read. The Origin must equal
  `"http://" + <the one Host value>`, and the Host value has already been exact-matched against the bound port.
  With no Origin header, exactly one `Sec-Fetch-Site: same-origin` is required. Duplicate, `null`,
  trailing-slash and cross-host Origins are refused. The three in-memory disarm legs in
  `test_the_same_origin_rule_is_load_bearing` patch the module globals that `post_origin_allowed` actually calls,
  so they do disarm what they claim.
- **Cookie parser.** It is exact-name and single-header. The casefold and multi-header-join mutants are killed.
- **Shape checks before store reads.** Route patterns full-match run and control ids before any store read, and
  the core re-checks `_run_id_problem`.
- **Escaping.** Every view value goes through `pages.escape`. That covers the `<pre>` capped JSON, the truncation
  note and every link href; I found no unescaped interpolation.
- **Downloads.** `Content-Disposition` uses only the two fixed filenames. The downloads open nothing for writing,
  and the spy has a positive control.
- **Error handlers.** No detail, path or traceback reaches a page. The connection is HTTP/1.0, so a body left
  unread after a 403 cannot desync the next request.
- **R90-P2 exemption.** It is exact-pair (`("consumption", "read_consumption")`). The pin test asserts one
  attribute, one call, a `store.` receiver, and exactly the three keywords, and it has an un-exempted red leg.
- **Approval race.** It now maps `FileExistsError` to `CONSOLE_APPROVAL_EXISTS`.

**Threat-model audit:** I parsed the last `<threat_model>` block of each of the nine PLAN.md files with a script,
covering 77 rows (T-90-01..77).

- Every `mitigate` row names either a `test_` function that exists in `tests/`, or a concrete verify command
  (porcelain count, `git show --name-status`, shard one-liner, non-assertion count).
- The script's only "missing" hits were module names, such as `test_demo6_console_server::`, not functions.
- No row asserts a gate that does not exist.

I found no Critical. I reproduced the three Warnings with a scratch script that drove the real handler over a real
sealed fixture run, using `./.venv/Scripts/python.exe`. The results are listed under each Warning.

### Orchestrator-flagged items

- **(a) Views module: 5 case-insensitive RETAINED/CONSUMPTION hits.** The hits are
  `labels.ORIGIN_RETAINED_WITHOUT_DIGEST`, `ORIGIN_RETAINED_NOT_BOUND`, `ORIGIN_RETAINED_DISAGREES`,
  `report.REPORT_RETAINED_DIGEST_DIFFERS` and `labels.LABEL_CONSUMPTION_TARGET_DIFFERS`.
  - These are refusal-code constants, used only as keys of the explanation table D90-10 requires. They are not
    a reach: nothing is called, and no replay-set or ledger value flows.
  - They pass only because the RCBND-03 needle match is case-sensitive. I judge this acceptable as code, but it
    exposes a sweep blind spot (IN-01).
- **(b) 90-09 Disclosure 4: Start result page bytes changed in the no-result and malformed cases.** The change is
  required by D90-07 ("with a link to /runs"). No pages or server test pins those bytes; I checked
  `test_demo6_console_pages.py` and `test_demo6_console_server.py`.
  - The change contradicts only the plan's own sentence "defaults leave every existing page byte-identical", and
    the SUMMARY discloses that.
  - I judge it acceptable. One residue remains, noted in IN-02: the `render_refusal` branch for
    `CONSOLE_ENVELOPE_MALFORMED` still shows the run-listing sentence without the link.

## Warnings

### CR90-WR-01: The Export page is offered for a sealed run whose results step refuses

**File:** `src/hayes_verify/demo6_console_server.py:842-851`

**Issue:** `_get_run_export` checks only `status.code == CONSOLE_OK` and `status.value["sealed"] is True`.
`console.run_status` returns `CONSOLE_OK` even when the results step refuses; it only records the refusal in
`results_code`. So for any sealed run whose results refuse, `/runs/<id>/export` answers 200 with the Export page
and both download links, and then both downloads refuse 409. That covers every `READ_*`, `ORIGIN_*`, `LABEL_*`,
`SEMANTICS_*`, `CONSOLE_RUN_NOT_FIXTURE` and `STORE_*` code from the results step.

Run Status itself hides the Export link in exactly this case (`views.render_run_status` checks
`type(label) is dict`), so the two screens disagree. The 200 page also hides the refusal code behind an offer.

**Failure scenario (reproduced):** On a sealed fixture run, I relabelled `build_results` to the unmatched case, as
`test_a_non_fixture_run_label_is_refused` does. The results were:

| Request | Status | Page shows |
|---|---|---|
| `GET /runs/<id>` | 200 | `CONSOLE_RUN_NOT_FIXTURE`, no Export link |
| `GET /runs/<id>/export` | 200 | "offers report.md" and results.json links |
| `GET .../export/results.json` | 409 | refusal |
| `GET .../export/report.md` | 409 | refusal |

**Fix:** Refuse the Export page with the results step's code, the same way the downloads refuse:

```python
    if status.value["sealed"] is not True:
        _refuse_view(handler, records.CONSOLE_RUN_NOT_SEALED, subject)
        return
    if status.value["results_code"] != records.CONSOLE_OK:
        _refuse_view(handler, status.value["results_code"], subject)
        return
```

Add a named test that plants a results refusal and asserts `/export` is 409 with that code.

### CR90-WR-02: A run the core classifies as not a fixture run is shown under the fixture-run banner

**File:** `src/hayes_verify/demo6_console_views.py:268-297` (and `pages._page`, `demo6_console_pages.py:211`)

**Issue:**
- **What the code does.**
  - Every view is framed by `pages._page`, which prints `labels.RUN_LABEL_FIXTURE` ("Fixture run: no material was
    retained from the target") unconditionally.
  - When the core decides `CONSOLE_RUN_NOT_FIXTURE` (SC1, `_label_problem`), Run Status still answers 200.
  - That page shows the run's manifest (target repository, commit, control count) and its event list beneath the
    fixture banner. The runs index, the coded-refusal view and the `CONSOLE_RUN_NOT_FIXTURE` refusal page carry
    the same banner.
- **Why it matters.**
  - The page asserts the very label the core has just refused, next to the explanation "The run's label is not
    the fixture-run label".
  - A store-backed manifest of a non-fixture run is presented as a fixture run.
  - In practice the console passes no replay set and no ledger entry value, so the read model labels fixture runs
    only. This is defence in depth, but the SC1 refusal exists exactly for the case where that assumption breaks.

**Failure scenario (reproduced):** With `build_results` relabelled to `RUN_CASE_UNMATCHED`:
- `GET /runs/<id>` answers 200.
- The body contains both `pages.escape(RUN_LABEL_FIXTURE)` and `CONSOLE_RUN_NOT_FIXTURE`, plus the manifest's
  target and commit.

**Fix:** Pick one of two approaches:
- When `results_code == CONSOLE_RUN_NOT_FIXTURE`, render Run Status as the coded-refusal view only, with no
  manifest rows. The core could also return the refusal directly from `run_status` in that case.
- Alternatively, give `pages._page` a `label` parameter, so an inspection screen of a run whose label is not proven
  fixture shows a neutral "Run label not established" line in place of the fixture banner.

Either way, add a named test asserting that a `RUN_NOT_FIXTURE` run never renders its manifest under
`RUN_LABEL_FIXTURE`.

### CR90-WR-03: An invalid or blank approver posted to an already-approved review hides the recorded approval

**File:** `src/hayes_verify/demo6_console.py:579-584` and `src/hayes_verify/demo6_console_server.py:703-717`

**Issue:**
- `approve_review` runs `records.approver_problem(approver)` before it checks whether `approval.json` exists. On a
  review that already has an approval, a Cc/Cf approver (new in D90-03) or a blank approver therefore returns
  `APPROVER_INVALID` or `APPROVER_MISSING`, not `CONSOLE_APPROVAL_EXISTS`.
- `_post_approve` then re-reads the review but discards the approval it read (`review, _approval = read.value`).
  It renders `pages.render_authorize(review, None, ...)` with status 422.
- The resulting Authorization page shows the empty approve form with a field error. It does not show the recorded
  approver and approval time, and it omits the D90-06 run line.
- The console therefore tells the reviewer the review is unapproved when a write-once approval of record exists. A
  second, valid approve then gets 409 `CONSOLE_APPROVAL_EXISTS`.
- The blank-approver half predates Phase 90; D90-03 extends it to a new code path.

**Failure scenario (reproduced):** With an approved review, `POST /reviews/<id>/approve` and body `approver=%01`
answer 422. The body contains the `name="approver"` form and no "Approved at" row.

**Fix:** Check existence first in the core, so a recorded approval always wins:

```python
        path = directory / APPROVAL_FILE_NAME
        if path.is_symlink() or path.exists():
            return _refused(records.CONSOLE_APPROVAL_EXISTS)
        approver_code = records.approver_problem(approver)
        if approver_code is not None:
            return _refused(approver_code)
```

Or, in `_post_approve`, render `render_authorize(review, approval, ...)` with the run line when `approval is not
None`. Add a named test covering both the blank and the Cc/Cf approver on an approved review.

## Info

### CR90-IN-01: The RCBND-03 forbidden-reach needles are case-sensitive and miss `consumed`

**File:** `tests/test_demo6_console_boundary.py:335-347, 467-479`

**Issue:** `forbidden_reach_problems` tests `needle in text` against lowercase needles. Two kinds of reach pass
the sweep:
- Any upper-case identifier passes. The 5 `*_RETAINED_*` and `*_CONSUMPTION_*` constants in
  `demo6_console_views.py` are benign, but `store.CONSUMED_DIRECTORY_NAME` would pass too.
- Ledger reaches spelled `consumed` also pass, such as `store.read_consumed_ids` or `CONSUMED_DIRECTORY_NAME`,
  because "consumed" does not contain "consumption".

The R90-P2 pin test proves `read_consumption` is the only `consumption` hit, but it cannot see a second ledger
reach under the other spelling.

**Fix:** Match needles case-insensitively and add a `consumed` needle. Exempt the five refusal-code constants
explicitly by exact pair, as R90-P2 did, so each exemption is named.

### CR90-IN-02: The `render_refusal` branch for `CONSOLE_ENVELOPE_MALFORMED` is now unreachable and inconsistent

**File:** `src/hayes_verify/demo6_console_pages.py:532-534`

**Issue:** `_post_start` holds `CONSOLE_ENVELOPE_MALFORMED` in `_HELD_CODES` and always redirects to the result
page, so no route calls `_refuse` with that code. The branch still shows `RUN_LISTING_POINTER` without the `/runs`
link that Disclosure 4 adds "wherever the run-listing sentence is shown". This is the only residue of
orchestrator item (b).

**Fix:** Remove the dead branch, or add `_link(RUNS_PATH, "Runs")` to it so that the two places stay consistent.

### CR90-IN-03: The truncation note hard-codes 4096 apart from `CAP_BYTES`

**File:** `src/hayes_verify/demo6_console_views.py:43-46`

**Issue:** If `CAP_BYTES` changes, `TRUNCATED_NOTE` silently reports the wrong figure, and the note would be untrue
on every truncated value.

**Fix:** Write `TRUNCATED_NOTE = f"Value truncated at {CAP_BYTES} bytes; ..."`, or add a one-line assertion
binding the two values.

### CR90-IN-04: The per-citation coded row cannot fire on real store bytes

**File:** `src/hayes_verify/demo6_console.py:1121-1146`

**Issue:** `_cited_entries` builds each citation from `package["controls"][position]["cited_records"][index]`.
It then resolves that citation against a records map holding the same package bytes. The resolution is
self-referential, so the D90-09 "a citation that fails to resolve gets its own coded row" path is reachable only
by monkeypatching `resolve_store_citation`, as `test_control_detail_resolves_each_citation_over_http` does.

The resolved value is also the package's cited-record descriptor, not the evidence record it names. That is
consistent with the report's citation form, but it is a weaker reading of "the value it resolves to" than a
reviewer may expect.

**Fix:** Record this as an agent pick in the SUMMARY or in the code. If the evidence record content is wanted,
resolve the descriptor's `evidence_record_id` against the run's evidence sources instead.

### CR90-IN-05: A planted approval with Cc/Cf characters is still accepted by the start

**File:** `src/hayes_verify/demo6_console_records.py:250-269`

**Issue:** `approver_problem` runs only in `approve_review`. Neither `approval_problem`, which validates the stored
`approval.json` in `_start_checked` and `read_review`, nor `build_authorization` re-checks Cc/Cf. A hand-planted
approval with an RLO or a zero-width approver therefore flows into the authorization record.

**Fix:** Have `approval_problem` call `_has_control_or_format` on the stored approver, with a named test.

### CR90-IN-06: The ledger run line shows a bare code with no explanation

**File:** `src/hayes_verify/demo6_console_server.py:734-746`, `src/hayes_verify/demo6_console_pages.py:459-466`

**Issue:** On a store refusal, for example `STORE_LEDGER_NOT_INTACT`, the Authorization and Result pages show
"Run: STORE_LEDGER_NOT_INTACT" with no explanation. The views module already holds `STORE_EXPLANATIONS` for this
code. Every other refusal on the console follows the code-plus-explanation form (D89-08 and D90-10); this line
does not.

**Fix:** Render `run_note` codes with `views.explanation(code)` beside them, or map them in the server before
rendering.

### CR90-IN-07: The inspection no-replay-set test checks keyword arguments only

**File:** `tests/test_demo6_console_boundary.py:866-912`

**Issue:** `test_console_inspection_passes_no_retained_set_and_no_consumption` asserts
`keywords.get(forbidden) is None`, but never asserts `arguments == ()`. A future positional pass of a replay set to
`build_results` or `render_report` would slip through. The same check would also pass an explicit
`retained_set=None`, which is harmless.

**Fix:** Add `assert _arguments == ()` beside the keyword loop.

### CR90-IN-08: The shard-6 seconds figure was not re-measured after 64 new tests

**File:** `tests/suite_shards.json:380-381`

**Issue:** `collected` moved from 1904 to 1968, but `seconds` stays 1747.43. The figure is carried to Phase 91 as
CR89-IN-13, so this is a reminder only: the governed-suite plan should not trust the shard-6 time.

**Fix:** Re-measure in Phase 91 as already carried.

### CR90-IN-09: After a Start redirect, nothing on the run screens links back to the held start result

**File:** `src/hayes_verify/demo6_console_server.py:764-769`; `src/hayes_verify/demo6_console_views.py:226-236`

**Issue:** D90-07 redirects a Start with a well-formed run id to `/runs/<run_id>`. The start's code and exit code
are held only at `/reviews/<id>/result`, and neither Run Status nor the coded-refusal view links there. If that run
then answers `CONSOLE_RUN_UNKNOWN` or a `STORE_*` code, the reviewer sees a refusal with no route back to what the
start answered.

**Fix:** This is optional. One option is to carry the review's result path in the 303 page body. Another is to
link the run back to its review through the ledger, using the same read-only `read_consumption` that R90-P2
already exempts.

---

_Reviewed: 2026-12-18T04:34:27Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
