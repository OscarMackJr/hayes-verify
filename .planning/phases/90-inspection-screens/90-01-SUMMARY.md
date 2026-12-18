---
phase: 90-inspection-screens
plan: 01
subsystem: demo6-console
tags: [RCVIEW-01, D90-01, D90-02, D90-04, CR89G-WR-01, CR89G-WR-02, CR89G-IN-01, CR89G-IN-03, CR89-IN-12, R90-E1]
requires:
  - "89-06: hand-written cookie_token, cookie_name(port), the socketless driver; shard-6 1904 / unsharded 10308"
provides:
  - "src/hayes_verify/demo6_console_server.py: post_origin_allowed, _origin_matches, _fetch_site_same_origin, called before _read_form on every POST; _origin_allowed removed"
  - "tests/test_demo6_console_server.py: request_bytes origin keyword (default same-origin), 5 new tests, 3 new cookie cases; shard-6 1909, unsharded 10313"
affects: [90, 91]
tech-stack:
  added: []
  patterns:
    - "same-origin signal on every POST: Origin equal to http://<Host>, or with no Origin exactly one Sec-Fetch-Site: same-origin"
    - "rule legs called by bare module-global name so each can be disarmed in memory"
key-files:
  created:
    - .planning/phases/90-inspection-screens/90-01-SUMMARY.md
  modified:
    - src/hayes_verify/demo6_console_server.py
    - tests/test_demo6_console_server.py
    - tests/suite_shards.json
key-decisions:
  - "Disclosures 1-6 of 90-01-PLAN.md, each an agent pick (Q8), not a ruling"
  - "R90-E1 (developer ruling): amend Task 1 with an Origin line on the hand-built no_length POST, as its own test commit"
requirements-completed: []
requirements-contributed: [RCVIEW-01]
duration: about 50 min (including the Task 2 STOP and ruling R90-E1)
completed: 2026-12-17
---

# Phase 90 Plan 01: Same-origin POSTs and cookie-parser mutants Summary

Every console POST now needs a same-origin signal, checked before the form is read. That means an Origin equal to
`http://` plus the request's Host, or, when there is no Origin, exactly one `Sec-Fetch-Site: same-origin`. Anything
else gets a 403 `CONSOLE_ORIGIN_REFUSED` and writes nothing. When an Origin is present it decides alone. Each leg of
the rule is proven load-bearing in memory, the cookie parser's `casefold` and `multi_header_join` mutants are killed,
and the two cookie Info items are documented in the `cookie_token` docstring.

BASE = `37dda54ee9d934e75c553ffda2ea832c2f9a8cd4`. Plan commit cc2e57f13d, plan sha256
`73f80e1d442d59c1e8766ecb953b71af23907ddef6433762e15a660b4a5d8f39`.

## Commits

| Commit | Kind | Content |
|---|---|---|
| f556885373 | test (Task 1, RED) | skeleton rule (3 `return True  # 90-01 skeleton`), `request_bytes` default Origin, 5 new tests, 3 new cookie cases, shard row |
| 8e882cf2b0 | docs (orchestrator, not this executor) | 90-CHECKPOINT-EXEC-RULINGS.md, ruling R90-E1 |
| 0b91697d96 | test (Task 1 amendment under ruling R90-E1) | `Origin: http://` + HOST on the hand-built `no_length` POST in `test_an_oversized_or_malformed_body_is_refused` |
| 0bff98099b | fix (Task 2) | the rule wired, `_origin_allowed` removed, docstring pick 5 rewritten, CR89G-IN-01/03 documented |
| (this commit) | docs | 90-01-SUMMARY.md |

`git show --name-status` per commit: f556885373 lists exactly the server module, `tests/suite_shards.json` and the
server test file; 0b91697d96 lists only `tests/test_demo6_console_server.py`; 0bff98099b lists only
`src/hayes_verify/demo6_console_server.py`.

## Ruling applied

**R90-E1** (developer, `90-CHECKPOINT-EXEC-RULINGS.md`, committed alone by the orchestrator at 8e882cf2b0). Selection,
verbatim: "Amend Task 1 (Recommended)". The ruling covers only the one-line Origin header on the `no_length` bytes,
made as its own test commit before Task 2, and the 42-passed green figure. The amendment commit 0b91697d96 is recorded
under this ruling. It is not an agent pick.

## Decisions honoured (verbatim from 90-CONTEXT.md)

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
- **Cookie Info** (D90-04): CR89G-IN-01 (the `value == ""` branch is an equivalent mutant) and CR89G-IN-03 (a quoted
  cookie value is refused, which fails closed) are documented in code comments and the SUMMARY. No behaviour change.

## Agent picks (Q8), not rulings

1. **Origin wins.** This is agent pick (Q8), not a ruling. When an Origin header is present, it alone decides; a
   matching `Sec-Fetch-Site: same-origin` does not rescue a foreign Origin.
2. **Exact rule.** This is agent pick (Q8), not a ruling. With an Origin: exactly one Origin header, equal to
   `"http://" + <the one Host value>`. With no Origin: exactly one `Sec-Fetch-Site` header equal to `same-origin`.
   Anything else is 403.
3. **Three functions.** This is agent pick (Q8), not a ruling. `post_origin_allowed` calls `_origin_matches` or
   `_fetch_site_same_origin` by bare module-global name, so each leg can be disarmed in memory.
4. **Test helper default.** This is agent pick (Q8), not a ruling. `request_bytes` takes `origin: str | None = ""`.
   For a POST, `""` adds `Origin: http://<host>` when `host` is not None and neither Origin nor Sec-Fetch-Site is
   among the given headers. `None` adds nothing, and any other string is sent as the Origin. **This disclosure (and
   research Pitfall 2) was wrong** to claim every existing POST test goes through `request_bytes`. The hand-built
   `no_length` POST in `test_an_oversized_or_malformed_body_is_refused` does not, and the developer ruled the fix
   (R90-E1, above).
5. **Cookie mutants are test-local functions.** This is agent pick (Q8), not a ruling. They are installed with
   `monkeypatch.setattr(server, "cookie_token", mutant)`.
6. **T-89-81 superseded by T-90-03.** This is agent pick (Q8), not a ruling. `89-06-PLAN.md` is not edited.

Executor-level picks (Q8), not rulings:
- a module helper `_origin_refused(handler, raw)`, which the local `refused()` in the load-bearing test wraps;
- the refused and accepted cookie cases as module constants `COOKIE_REFUSED_CASES` / `COOKIE_ACCEPTED_CASES`, with
  `COOKIE_PAIR`;
- the foreign-origin test asserts it holds 11 cases;
- `_origin_matches` also refuses non-list or non-str values (fails closed).

## Threat row T-90-03 (supersedes T-89-81)

| Threat ID | Category | Component | Disposition | Mitigation Plan |
|---|---|---|---|---|
| T-90-03 | Elevation of privilege / Denial of service | supersedes T-89-81: a non-browser loopback service that received the cookie replays it with the right Host and Origin, and can plant a duplicate cookie to lock the reviewer out | accept | Browsers scope cookies by host and path, never port (RFC 6265 section 8.5), and plain-HTTP loopback has no port-scoped cookie. The token is per launch, in memory only, and dies with the process; such a service runs on the reviewer's own machine with the reviewer's rights. What is mitigated is named: browser-made cross-origin POSTs by `::test_a_foreign_origin_or_a_cross_site_fetch_is_refused` and `::test_a_post_without_a_same_origin_signal_is_refused`; a second console clobbering the first by the existing `::test_two_consoles_on_different_ports_keep_separate_cookies`. `89-06-PLAN.md` is not edited. |

## Cookie Info items (documented, no behaviour change)

- **CR89G-IN-01:** the empty-value refusal in `cookie_token` is defence in depth. An empty value can never match a
  token, so that branch is an equivalent mutant. It is kept.
- **CR89G-IN-03:** a quoted cookie value keeps its quotes and fails to match, which fails closed. The console never
  sets a quoted value.

Both sentences are in the `cookie_token` docstring (each id appears once in the module). `cookie_token`'s code is
unchanged.

## Pre-registered figures as checked

| Figure | Pre-registered | Observed |
|---|---|---|
| process check | 0 | 0 before every run |
| porcelain N0 | 266 | 266 at dispatch and after every commit |
| server file collected before / after | 37 / 42 | 37 (collect0) / 42 (collect) |
| shard-6 / unsharded | 1904 / 10308 -> 1909 / 10313 | `shard-6 1909 10313` |
| Task 1 RED run | exit 1, `3 failed, 39 passed` | exit 1, `3 failed, 39 passed in 2.07s`; FAILED 3; non-assertion 0; forbidden grep 0 |
| RED re-run after the R90-E1 amendment (optional) | `3 failed, 39 passed` | exit 1, `3 failed, 39 passed in 1.78s`, the same three tests |
| Task 2 green run | `42 passed` | first attempt `1 failed, 41 passed` (STOP; see Deviations); after R90-E1 exit 0, `42 passed in 1.66s` |
| RED lines at green (5 labels) | each 1 | each 1 |
| `noqa` in server module | 0 / 0 | 0 / 0 |
| `demo6_console_server` closure pin | unchanged, no import added | no import added; the verify set (boundary closure pins) passed |
| module-count pin `len(outside) == 71` | unchanged | the verify set passed |
| skeleton comments Task 1 / Task 2 | 3 / 0 | 3 / 0 |
| `grep -cw _origin_allowed` / `post_origin_allowed(` | 0 / 2 | 0 / 2 |

## Evidence lines

- RED (`C:/temp/v80-p90/90-01-red.txt`, evidence copied by hand to `90-01-red-evidence.txt`):
  - `FAILED tests/test_demo6_console_server.py::test_a_post_without_a_same_origin_signal_is_refused - assert 303 == 403`
  - `FAILED tests/test_demo6_console_server.py::test_a_foreign_origin_or_a_cross_site_fetch_is_refused - AssertionError`
    (the `http://localhost:8080` Origin with Host `127.0.0.1:8080`; `assert 303 == 403`)
  - `FAILED tests/test_demo6_console_server.py::test_the_same_origin_rule_is_load_bearing - AssertionError: assert False`
  - `3 failed, 39 passed in 2.07s`
- post1 (partition, completeness, boundary): exit 0, `34 passed in 25.55s`.
- green: exit 0, `42 passed in 1.66s`; `RED same_origin_rule AssertionError`, `RED same_origin_origin AssertionError`,
  `RED same_origin_fetch_site AssertionError`, `RED cookie_casefold AssertionError`,
  `RED cookie_multi_header_join AssertionError`.
- verify set (13 nodes): exit 0, `293 passed in 70.97s (0:01:10)`. The only failed/error matches are in-memory
  `RED ... AssertionError` leg lines.
- walk: `DANGLING 0`.
- ruff on `src/hayes_verify/demo6_console_server.py` and `tests/test_demo6_console_server.py`: `All checks passed!`
- interpreter: `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`.

## Deviations from Plan

**1. Task 2 green-run STOP, resolved by ruling R90-E1.**
- **Found during:** Task 2 green run.
- **Issue:** the first run gave `1 failed, 41 passed` (exit 1) against the pre-registered `42 passed`.
  `test_an_oversized_or_malformed_body_is_refused` builds its `no_length` POST by hand, so it carried no Origin. With
  the rule wired, it was refused 403 `CONSOLE_ORIGIN_REFUSED` before `_read_form` and never reached the expected 400.
  Disclosure 4 and Pitfall 2 had assumed every POST test goes through `request_bytes`. A grep of
  `tests/test_demo6_console_*.py` found this to be the only hand-built POST.
- **Action:** the executor stopped and committed nothing further. The uncommitted Task 2 edit was saved to
  `C:/temp/v80-p90/90-01-task2-uncommitted.patch`, with a full copy at sha256
  `66bb75b87de96600171925ea9cab7409ea73bdd0c3e3b1569d6df11595328442`. The module was then put back by hand with the
  Edit tool, and `git diff --quiet` exited 0. Porcelain stayed at 266.
- **Resolution:** the developer ruled R90-E1. Commit 0b91697d96 added the Origin line as its own test commit. The
  patch was re-applied with `git apply`, and the file's sha256 matched the saved copy. The green run then gave
  `42 passed`.

No other deviation.

## TDD Gate Compliance

The RED gate is `test(90-01)` f556885373 (3 failed by assertion), plus the ruled `test(90-01)` amendment 0b91697d96.
The GREEN gate is `fix(90-01)` 0bff98099b (42 passed). The TDD-gate tool cannot parse pytest output. The RED evidence
is recorded above and in `C:/temp/v80-p90/90-01-red-evidence.txt`, and the gate was not marked satisfied any other way.

## Known Stubs

None. The Task 1 skeleton bodies were replaced in 0bff98099b (skeleton count 0).

## Self-Check: PASSED

- The files `src/hayes_verify/demo6_console_server.py`, `tests/test_demo6_console_server.py` and
  `tests/suite_shards.json` exist and were modified.
- The commits f556885373, 0b91697d96 and 0bff98099b exist on this branch.
