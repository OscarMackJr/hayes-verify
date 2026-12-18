---
phase: 91-human-journey-checkpoint-end-suite
reviewed: 2026-12-18T18:31:07Z
depth: standard
files_reviewed: 9
files_reviewed_list:
  - src/hayes_verify/demo6_console_records.py
  - src/hayes_verify/demo6_console_server.py
  - src/hayes_verify/demo6_console_views.py
  - src/hayes_verify/demo6_console_pages.py
  - tests/test_demo6_console_records.py
  - tests/test_demo6_console_core.py
  - tests/test_demo6_console_inspection.py
  - tests/test_demo6_console_server.py
  - tests/test_demo6_console_views.py
findings:
  critical: 0
  warning: 2
  info: 5
  total: 7
status: issues_found
---

# Phase 91: Code Review Report (plan 91-01, D91-13 single round)

**Reviewed:** 2026-12-18T18:31:07Z
**Depth:** standard
**Files Reviewed:** 9
**Status:** issues_found

## Summary

Scope: `git diff 42547d1ee5 7de5cd7db8` over the nine listed files only. No commit-message or Tier-3
fallback was used. I read the full files for context. The findings are about the change.

Checked and found sound:

- **Defaults are byte-stable.** `render_coded_refusal` (self link, then `links`, then Runs),
  `render_run_status(result_path=None)`, `pages._run_line(..., run_explanation=None)`,
  `render_authorize` and `render_result` all give the old output under their defaults.
  `render_export(report_code=None)` also takes the same branch as before. The executor's EXPORT_DEFAULT
  sha256 is unchanged.
- **`_held_result_path`** (server.py:849-861) holds the non-reentrant `results_lock` only while it
  iterates `state.results`. `_get_run_status` does not already hold the lock when it calls it.
  `route_path` runs outside the lock and re-validates the review id. The helper touches no store,
  ledger or core. The "most recent wins" claim holds, because `_post_start` pops and re-inserts.
- **No echo.** Every new link path comes from `route_path` or `_run_path`, which rebuild it from
  full-matched ids, and `_link` and `_sentence` escape it. The explanations are fixed table text.
- **Security headers.** Every changed response still goes through `_respond`, then `end_headers`,
  which sends `SECURITY_HEADERS` (the one choke point).
- **RED tests.** Against the pre-fix code, each of the 8 new tests and the ruled :1040 change fails
  by assertion. I checked each by reading the code path, and the result matches the SUMMARY's RED
  lines.
- **Ruled change.** The :1040 change matches ruling R91-F01 (a) exactly.

The two Warnings are about what the fix leaves open:

- **WR-01:** the stored-approval character check misses lone surrogates. A lone surrogate is the one
  character class that actually crashes the server.
- **WR-02:** the run-id filter in `_held_result_path` is not pinned by any test.

## Warnings

### CR91-WR-01: The stored-approval check refuses Cc/Cf but lets a lone surrogate (Cs) through, and a surrogate crashes the Authorization page

**File:** `src/hayes_verify/demo6_console_records.py:250, :290` (render path
`src/hayes_verify/demo6_console_pages.py:439-441`, `src/hayes_verify/demo6_console_server.py:623-624`)

**Issue:** CR90-IN-05's fix is meant to make `approval_problem` refuse a planted approval that the
typing path could never produce. `_REFUSED_CATEGORIES` is `{"Cc", "Cf"}`. A planted `approval.json`
can still carry an approver such as `"Ada\ud800"`, written as a JSON `\ud800` escape:
`json.loads` decodes it to a lone surrogate of category Cs. I measured this with venv Python:
`approver_problem` returns None for it and `_has_control_or_format` returns False, so
`approval_problem` returns None. The typing path can never produce one, because `_read_form` decodes
with `errors="strict"`.

**Failure scenario:**

1. A planted approval holds `"approver": "Ada\ud800"`.
2. `read_review` accepts it (demo6_console.py:786-787).
3. `GET /reviews/<id>/authorize` renders the approver into the `<dd>`.
4. `_html` calls `page.encode("utf-8")`, which raises `UnicodeEncodeError` (measured). No route
   catches it. `socketserver` drops the connection with no response and writes a traceback to stderr,
   which breaks the console's one-line `console <status>` log discipline.

`GET /reviews/<id>/result` does not show the approver, so it is unaffected. The same planted file
with a Cf character is now refused cleanly. So the change hardens the harmless categories and leaves
open the one that breaks the server.

**Fix:** refuse the categories that cannot be encoded or have no meaning in the stored-approval check.
Either widen the set, which is safe for the typing check too because surrogates cannot arrive through
the strict form decode:

```python
_REFUSED_CATEGORIES: Final[frozenset[str]] = frozenset({"Cc", "Cf", "Cs"})
```

Or add an explicit encodability check to `approval_problem` after the Cc/Cf check:

```python
try:
    approver.encode("utf-8")
except UnicodeEncodeError:
    return "the approver is not encodable"
```

Add `"Ada" + chr(0xD800)` to the loop in
`test_an_approval_with_a_control_or_format_approver_is_a_problem`.

### CR91-WR-02: No test pins the run-id match in `_held_result_path`

**File:** `src/hayes_verify/demo6_console_server.py:857`; test
`tests/test_demo6_console_inspection.py` `test_run_status_links_back_to_the_held_start_result`

**Issue:** `test_run_status_links_back_to_the_held_start_result` holds exactly one start result and
only visits that same run. Every other Run Status test builds its run with `_sealed` or `_started`,
which call `console.start_run` directly, so `state.results` is empty in those tests. So a mutant that
drops `and outcome[2] == run_id`, or one that returns `route_path("result", next(iter(state.results)))`,
passes the whole suite. That condition is the helper's only discriminating logic.

**Failure scenario:**

1. In the walk, the developer starts review A through the console. Run Status for run A then holds a
   correct Start result link.
2. The developer opens any other run, for example one listed on Runs, or a run started for review B.
3. Under the regressed filter, that page links "Start result" to review A's result page. The page
   shows another review's start result as if it belonged to this run, and no test fails.

**Fix:** add a negative leg to the test, or a sibling test. After the handler start, create a second
run through the core (`_started(ws)`, or a second `_core_approved` plus `console.start_run`), GET
`/runs/<second_run_id>` and assert that `'/result"'` is not in the body. To also pin the 409 branch,
repeat with the `read_run` refusal planted.

## Info

### CR91-IN-01: The non-fixture refusal's `links=links` is untested

**File:** `src/hayes_verify/demo6_console_server.py:883-885`

**Issue:** The ruled test (`test_a_non_fixture_run_status_is_refused_without_its_manifest`) uses
`_sealed`, which holds no start result. Dropping `links=links` from the `CONSOLE_RUN_NOT_FIXTURE`
branch survives. The SUMMARY claims the link on "both refusal branches", but only the
`status.code != OK` branch is exercised.

**Fix:** in `test_run_status_links_back_to_the_held_start_result`, add a leg with
`_install_unmatched_label(monkeypatch)` that asserts 409, the Start result link, and no self link.

### CR91-IN-02: The explanation on the Start result page's held-outcome branch is untested

**File:** `src/hayes_verify/demo6_console_pages.py:522`

**Issue:** `test_the_ledger_run_line_explains_a_refused_ledger_read` GETs `/result` with no held
outcome, so only the `outcome is None` branch (:503) is covered. If `run_explanation` is reverted at
:522, the test still passes. A refused ledger read after a console start would then show the bare
code again, which is the CR90-IN-06 complaint.

**Fix:** in the same test, POST start through the handler before planting the
`read_consumption` refusal (or seed `state.results[review_id]`), then assert the explanation on
`/result`.

### CR91-IN-03: The explained CONSOLE_RUN_UNKNOWN return in server `_run_line` is unreachable through the core, and its text does not fit

**File:** `src/hayes_verify/demo6_console_server.py:782-786`

**Issue:** `console.review_run_id` already turns a malformed ledger run id into the refused code
`CONSOLE_RUN_UNKNOWN` (demo6_console.py:1106-1107). That code reaches the first return (:777), not
:782-786. So the newly explained second return is dead code unless `_run_id_problem` and `_is_run_id`
diverge, and no test reaches it. On either path, the explanation shown is "No run with this id is in
this workspace's store.", which misdescribes a ledger entry holding a malformed run id on the
Authorization page.

**Fix:** either leave the defensive return unexplained and comment why it is unreachable, or
accept and disclose the generic wording as an agent pick in the packet.

### CR91-IN-04: The comment on the CR90G-IN-03 branch describes behaviour the code does not have

**File:** `src/hayes_verify/demo6_console_server.py:743`

**Issue:** The comment reads "an approval stored since the refusal is shown, not an empty form". The
code renders a 409 `CONSOLE_APPROVAL_EXISTS` refusal with an Authorization link. It does not show the
approval.

**Fix:** reword it to "a 409 CONSOLE_APPROVAL_EXISTS page with the Authorization link answers, never
the empty form".

### CR91-IN-05: For a planted invalid approval, the new Authorization link leads to a dead end

**File:** `src/hayes_verify/demo6_console_server.py:708-715` with `src/hayes_verify/demo6_console_records.py:290`

**Issue:** `approve_review` answers `CONSOLE_APPROVAL_EXISTS` for any existing path
(demo6_console.py:582-583), including a planted Cf approval. Since CR90-IN-05, `read_review` refuses
that same file as `CONSOLE_APPROVAL_INVALID`.

**Failure scenario:**

1. A POST approve on such a review now gets the CR90G-IN-02 page with an "Authorization" link.
2. Following the link reaches `_review_or_refuse`.
3. That answers a bare `handler._refuse(read.code)` with no links.

Before the change, the Authorization page displayed the approval. It is a dead end only for a planted
file, so it is unlikely to come up in the walk.

**Fix:** none is required for the walk. Disclose it in the packet, or give the `_review_or_refuse`
refusal the Runs and New review links in a later phase.

---

_Reviewed: 2026-12-18T18:31:07Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
