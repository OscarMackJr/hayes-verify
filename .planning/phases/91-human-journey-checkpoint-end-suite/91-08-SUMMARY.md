---
phase: 91-human-journey-checkpoint-end-suite
plan: 08
subsystem: DEMO-6 review console / POST same-origin gate
tags: [gap-closure, same-origin, null-origin, referrer-policy, RCEND-01]
requires: [91-03]
provides: [NULL_ORIGIN, browser-shaped form POST proof]
affects: [RCEND-01 re-walk of Journey and Accessibility]
tech-stack:
  added: []
  patterns: ["a single Origin: null counts as no Origin, so Sec-Fetch-Site decides"]
key-files:
  created:
    - .planning/phases/91-human-journey-checkpoint-end-suite/91-08-SUMMARY.md
  modified:
    - tests/test_demo6_console_server.py
    - tests/suite_shards.json
    - src/hayes_verify/demo6_console_server.py
requirements-completed: []
requirements-contributed: [RCEND-01]
key-decisions:
  - "Treat exactly one Origin: null as no Origin instead of changing the referrer policy -- agent pick (not a ruling)"
  - "Test names as given in the plan table -- agent pick (not a ruling)"
metrics:
  duration: "about 20 min"
  completed: 2026-12-18
---

# Phase 91 Plan 08: Browser null-Origin form POST Summary

When a POST carries exactly one `Origin: null` header, the console now treats it as having no Origin. The
existing `Sec-Fetch-Site: same-origin` rule then decides, so Edge can create, approve and start. Cross-site
and duplicated-header posts are still refused.

## Record answered

From `91-CHECKPOINT-RULINGS.md` (committed 2379a4de2d; not edited):

- R91-W02 Journey: **Selection (verbatim):** "We faied at S01"
- R91-W03 Journey (follow-up): **Selection (verbatim):** "Fail-fix"
- R91-W04 Accessibility: **Selection (verbatim):** "Fail-fix"
- R91-W05 Usability: "Pass" stands and is not re-asked.

## Diagnosis

The console sends `Referrer-Policy: no-referrer`. Under that policy the Fetch standard serializes a non-GET
request's origin as `null`. Before this plan, `post_origin_allowed` let any Origin that was present decide
on its own, and `null` never equals `http://<Host>`. So every form POST from a real browser (create, approve,
start) got 403 `CONSOLE_ORIGIN_REFUSED`. The developer's Edge 159 walk stopped at S02 for this reason.

The 91-02 rehearsal table sends no browser Origin; the packet is not edited (its bytes are pinned to C91K);
this plan's first test is the browser-shaped proof.

## Tasks

| Task | Commit | Files |
|------|--------|-------|
| 1 RED tests + shard bump | 8253976e0e | tests/test_demo6_console_server.py, tests/suite_shards.json |
| 2 Fix | 15f80457d7 | src/hayes_verify/demo6_console_server.py |

Step 0 (`C:/temp/v80-p91/plan/91-08-start.txt`): PLAN_BASE 155611e393..., N0 266, PROC 0, COUNT 50,
SHARD6 1982 UNSHARDED 10386, `STEP0 OK`.

### RED evidence (verbatim, 91-08-red.txt, EXIT=1)

```
FAILED tests/test_demo6_console_server.py::test_a_browser_post_with_a_null_origin_and_a_same_origin_fetch_site_is_accepted - assert 403 == 303
1 failed, 62 passed in 4.45s
```

E-line count (ImportError/AttributeError/TypeError/NameError/ERROR): 0. The guard test
`test_a_null_origin_without_one_same_origin_fetch_site_is_refused` passed at RED.

### GREEN, verify set, rehearsal

- GREEN (91-08-green.txt): `EXIT=0`, `63 passed in 4.11s`
- Verify set (91-08-vset.txt): `EXIT=0`, `374 passed in 108.49s (0:01:48)`
- Rehearsal (91-08-rehearse.txt): `EXIT=0`, `REHEARSAL_OK` 1
- `ruff check` on the test file and on the src file: `All checks passed!`
- `NULL_ORIGIN` count in src: 2

### HEADERS (sha256 of repr(SECURITY_HEADERS))

- Before: `49c47f738ff7bbb4616b192712f5ef7fbba8c13cf90079d6523ffb7c0ab5a1b9`
- After:  `49c47f738ff7bbb4616b192712f5ef7fbba8c13cf90079d6523ffb7c0ab5a1b9`

### Shard bump

shard-6 `collected` went from 1982 to 1984, and `unsharded_collected` went from 10386 to 10388. shard-6
`seconds` was not edited.

## Deviations from Plan

**1. [Rule 1 - plan text] Start redirects to the result page, not `/runs/SVC-`.** The plan table says the
start POST answers 303 "to `/runs/SVC-`". The test installs `_StubMain` the same way
`test_approve_and_start_are_separate_posts` does. That stub's envelope has every key set to `None`, so it
has no run id, and the server redirects to `/reviews/<id>/result`. That is also what the existing test
asserts. The new test therefore asserts `Location == _review_path(review_id, "result")`. The plan's real
requirement, a 303 for each POST, is unchanged.

**2. Addition.** The browser test also checks the request bytes: exactly one `Origin:` header, equal to
`null`, and exactly one `Sec-Fetch-Site:` header, equal to `same-origin`.

No existing assertion was removed, merged or weakened (`git diff --quiet HEAD~1 HEAD -- tests` exits 0 on
the fix commit). No new src module, no closure top, no security-header change.

## Deferred / out of scope

`ruff format --check` on the src file flags old code at :850 (`render_coded_refusal` call wrapping), which
this plan did not touch. The plan requires `ruff check` only, so the code was left as it is.

## Self-Check: PASSED

- Files present: tests/test_demo6_console_server.py, tests/suite_shards.json,
  src/hayes_verify/demo6_console_server.py, this SUMMARY.
- Commits present: 8253976e0e, 15f80457d7.
