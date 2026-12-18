---
phase: 90-inspection-screens
plan: 90-10
review_kind: gap-closure re-review
diff: 872f168785..07b1f1fac0
reviewed: 2026-12-18T13:46:24Z
depth: standard
files_reviewed: 6
files_reviewed_list:
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console.py
  - tests/test_demo6_console_inspection.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_server.py
  - tests/suite_shards.json
findings:
  critical: 0
  warning: 2
  info: 3
  total: 5
status: issues_found
---

# Phase 90: Gap-Closure Code Review Report (plan 90-10)

**Reviewed:** 2026-12-18T13:46:24Z
**Depth:** standard
**Files Reviewed:** 6
**Status:** issues_found

## Summary

This review covers the diff `872f168785..07b1f1fac0` (plan 90-10, R90-C1). The diff changes two source files:

- `_get_run_export` now refuses when the results step refuses (CR90-WR-01).
- `_get_run_status` now refuses a `CONSOLE_RUN_NOT_FIXTURE` run (CR90-WR-02).
- `approve_review` now checks for a recorded approval before it checks the approver (CR90-WR-03).

It also adds four tests and moves the shard counts by +4.

The four new tests pass, together with `test_a_report_refusal_renders_the_coded_view`: 5 passed, run with
`./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock`. Each code change does what its plan disclosure
says.

**Verdict per original finding:**

| Finding | Verdict |
|---|---|
| CR90-WR-01 | **Closed for its scope.** The Export page offered downloads while the results step refused. It now refuses with that step's code, for every non-OK results code and for both downloads. The Export page still offers report.md when only the report step refuses. That is outside WR-01's failure scenario and is raised separately as CR90G-WR-01. |
| CR90-WR-02 | **Partly closed.** The reproduced failure scenario (Run Status, 200, the manifest under the fixture banner) is closed. The finding's own Issue text also names the runs index, and its "why it matters" applies there: a store-backed manifest of a non-fixture run is presented as a fixture run. The index still does exactly that (reproduced). See CR90G-WR-02. |
| CR90-WR-03 | **Closed.** A blank, whitespace, Cc or Cf approver posted to an approved review now answers 409 `CONSOLE_APPROVAL_EXISTS`, and the approval bytes are unchanged. The console no longer tells the reviewer the review is unapproved. The residual items are Info only: CR90G-IN-02 and CR90G-IN-03. |

**The plan's two § Not changed items, judged independently:**

- **`report_download` refusing while the results step answers OK.** This is a defect: CR90G-WR-01. CONTEXT § Specific
  Ideas says "A report download is never offered unless every claim re-resolves (D90-12)". The plan also added a
  module docstring claiming the Export page "never offers a download that would refuse", and that claim is false. It
  falls **outside** CR90-WR-01's failure scenario, which was a results-step refusal. It is in the same class: an
  offered download that then refuses.
- **The runs index under the fixture label.** This is a defect: CR90G-WR-02. It falls **within** CR90-WR-02's Issue
  text, which names the runs index. It falls **outside** that finding's reproduced Failure scenario, which was Run
  Status only.

CR90-IN-01..09 are out of scope and are not re-raised.

## Narrative Findings (AI reviewer)

## Warnings

### CR90G-WR-01: The Export page still offers report.md when the report step refuses, and the new docstring says it never does

**File:** `src/hayes_verify/demo6_console_server.py:57-58`, `src/hayes_verify/demo6_console_server.py:851-866`

**Issue:**
- `_get_run_export` decides whether to offer downloads from `console.run_status`. `run_status` runs only
  `_build_results`.
- `report_download` (`demo6_console.py:1012-1047`) refuses on more than that:
  - a render refusal from `render_report`, such as `REPORT_VALUE_UNSAFE`;
  - `CONSOLE_REPORT_MISMATCH`, when a claim does not re-resolve.

  Both can happen while `_build_results` answers `CONSOLE_OK`.
- In that case the Export page answers 200 with a `Report (report.md)` link, and following the link answers 409.
- This contradicts 90-CONTEXT.md § Specific Ideas: "A report download is never offered unless every claim
  re-resolves (D90-12)".
- The docstring paragraph added by this plan (lines 57-58) says the Export page "never offers a download that would
  refuse (CR90-WR-01, D90-11)". That is untrue. A false invariant in a docstring misleads the next reviewer in the
  same way an unbacked threat mitigation does.

**Reproduced:** I used the existing `test_a_report_refusal_renders_the_coded_view` plant (`_store_plant` with
`_edited(_backtick_statement)`):
- `GET /runs/<id>/export` answers **200**, and its body contains `/export/report.md`.
- `GET /runs/<id>/export/report.md` answers **409** (`REPORT_VALUE_UNSAFE`).

**Scope:** This is outside CR90-WR-01's failure scenario, which was a results-step refusal. It is the same failure
class.

**Fix:** Pick one of two approaches.

1. **Have the Export page ask the report step too.** The Export page calls `console.report_download` and offers
   report.md only when that answers `CONSOLE_OK`. When it refuses, the page shows the refusal code and the mismatch
   count in place of the report link and still offers results.json, as D90-12 requires. For example:
   ```python
   report_answer = console.report_download(state.workspace, subject, real_root=state.real_root)
   _html(handler, 200, views.render_export(subject, report_code=report_answer.code,
                                           count=report_answer.value if report_answer.code == records.CONSOLE_REPORT_MISMATCH else None))
   ```
   `render_export` would then render the report link only for `CONSOLE_OK`, and otherwise the code block.
   Add a test that plants the backtick statement and asserts `/export/report.md` is absent from the Export page,
   while `/export/results.json` is present.
2. **Keep the behaviour and correct the record.** Narrow the docstring to "never offers a download while the results
   step refuses", and have the developer rule on the D90-12 "never offered" wording.

### CR90G-WR-02: A non-fixture run's manifest is still shown under the fixture-run label wherever the label was never checked

**File:** `src/hayes_verify/demo6_console_server.py:803-809` (runs index) and `:818-823` (Run Status, other codes);
`src/hayes_verify/demo6_console.py:953-980`

**Issue:**
- The fix refuses Run Status only when `results_code == CONSOLE_RUN_NOT_FIXTURE`.
- That code exists only after `_build_results` has succeeded: `_label_problem` runs last
  (`demo6_console.py:926-928`).
- Every screen that shows the manifest without a successful results build therefore still presents it under
  `labels.RUN_LABEL_FIXTURE`, whatever the run's real label is:
  - **The runs index** (`GET /runs`). `list_runs` never runs the results step (D90-05), and `_index_item` prints
    each run's target repository, commit and event count inside the page frame's fixture banner. CR90-WR-02's Issue
    text names the runs index, and its "why it matters" ("a store-backed manifest of a non-fixture run is presented
    as a fixture run") applies here unchanged.
  - **Run Status, when the results step refuses for any other reason.** Examples are `CONSOLE_RUN_NOT_SEALED`, any
    `READ_*`, `ORIGIN_*` or `STORE_*` code. A non-fixture run with a second defect is rendered 200 with its manifest
    and events under the fixture banner. Disclosure 2 kept these inline deliberately, but nothing establishes the
    label first.

**Reproduced:** with `_install_unmatched_label` active:
- `GET /runs` answers **200**. The body contains the escaped `RUN_LABEL_FIXTURE`, `<dt>Target repository</dt>` and the
  run id.
- `GET /runs/<id>` answers 409, as the fix intends.

**Scope:** The index is **within** CR90-WR-02's Issue text and **outside** its reproduced Failure scenario.
CR90-WR-02 is therefore only partly closed. The original finding called this defence in depth: the console passes
no replay set or ledger value, so in practice every stored run is labelled fixture. That is why this is a WARNING
and not a BLOCKER.

**Fix:** Pick one of three approaches.
- Have the index (and Run Status for non-OK results codes) carry a neutral line in place of the fixture banner
  whenever the label is unproven. That needs the `label` parameter on `pages._page` that Disclosure 2 rejected, and
  hence a developer ruling against RCVIEW-01 and D90-10.
- Have `list_runs` derive each row's label, and drop or refuse the manifest rows of any run whose label is not the
  fixture label.
- Have the developer rule that an unproven label under the fixture banner is accepted, and record that against
  CR90-WR-02.

Whichever is chosen, add a test that installs `_install_unmatched_label` and asserts what `GET /runs` shows.

## Info

### CR90G-IN-01: The Run Status refusal of a non-fixture run links to itself

**File:** `src/hayes_verify/demo6_console_server.py:818-820`; `src/hayes_verify/demo6_console_views.py:232-234`

**Issue:** `render_coded_refusal` always adds a "Run status" link for a well-formed run id. On the new
`/runs/<id>` refusal, that link points to `/runs/<id>`, the page that just refused. I reproduced this: the 409 body
contains `href="/runs/<id>"`. Following the link reloads the same 409 page.

**Fix:** Pass `run_id=None` to `_refuse_view` from `_get_run_status`, so only the Runs link is rendered. Or give
`render_coded_refusal` a flag that drops the self-link.

### CR90G-IN-02: The 409 page for a refused approver on an approved review has no way back to the approval

**File:** `src/hayes_verify/demo6_console_server.py:710-712`

**Issue:** After the core fix, `_post_approve` answers with `handler._refuse(CONSOLE_APPROVAL_EXISTS)`, and the
links are empty (`links=()`). The page states that the review is already approved. It does not show the recorded
approver or approval time, it has no D90-06 run line, and it has no link to `/reviews/<id>/authorize`, where those
are shown. CR90-WR-03 listed those omissions. The misleading part, an empty approve form on an approved review, is
fixed. A second valid approve already got this same page before Phase 90.

The new server test's docstring says "the recorded approver stays shown". That is proved only by a separate GET of
the authorization page, not by the 409 response.

**Fix:** Pass `links=((route_path("authorize", review_id), "Authorization"),)` on the `CONSOLE_APPROVAL_EXISTS`
refusal. Reword the test docstring to say the approver is shown on the Authorization page.

### CR90G-IN-03: The 422 path still discards a just-read approval

**File:** `src/hayes_verify/demo6_console_server.py:713-724`

**Issue:** The server is a `ThreadingHTTPServer`, so two approve requests can run at once. Take a request with a bad
approver whose `approve_review` runs before a concurrent valid approve writes `approval.json`. It still reaches
`console.read_review`, binds the approval to `_approval`, and then renders `render_authorize(review, None, ...)`.
That is the WR-03 symptom: an empty approve form while an approval of record exists. The window is narrow. The
remaining cause is in the adapter, which the plan left unedited.

**Fix:** If `_approval is not None`, answer `handler._refuse(records.CONSOLE_APPROVAL_EXISTS)` (or render the
approved Authorization page) and do not render the empty form.

---

_Reviewed: 2026-12-18T13:46:24Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
