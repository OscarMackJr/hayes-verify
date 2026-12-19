# Phase 92: Address Tech Debt: v8.0 Carried Findings - Research

**Researched:** 2026-12-19
**Domain:** test-and-governance debt disposal in a Python console; no new libraries, no live access
**Confidence:** HIGH (every claim below was read from the tree or measured with `./.venv/Scripts/python.exe`; tags `[VERIFIED: codebase]` unless stated)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
Every decision D92-01..D92-13 in `92-CONTEXT.md` is binding (developer selections, all "Recommended"). In short:
- **D92-01** add `Cs` to `_REFUSED_CATEGORIES` (`demo6_console_records.py:250`); a named planted-lone-surrogate test, seen RED first; Co/Cn not added; schema docstring and D88-10/D91-11 comments must stay true.
- **D92-02** name the `demo6_console.py -> run_service_entry` reach in `TRACKED_SRC_ENTRY_REACH`; in-memory load-bearing proof, no on-disk disarm; supersedes R91-E03 for this node.
- **D92-03** one gsd-code-review over 15f80457d7 (`demo6_console_server.py`) plus every Phase 92 src/test change; Critical gets a gap plan; Warning/Info disclosed and carried under R86-STOP-01; no further round.
- **D92-04** named test that `_held_result_path` does not show a held result for another run id; a bug found is fixed in the same plan.
- **D92-05** the 18 CHECK91 findings accepted (checker spent); no CHECK91 byte edited.
- **D92-06** 15 console Info items triaged; FIX items fixed with a named test (or named inspection command for comment-only/dead-code); proposed ACCEPTs go to ONE blocking sitting, one question per item, by the orchestrator's own AskUserQuestion; an agent never records an accept; a partial ruling closes only the items it names. CR89-IN-06 must be sized.
- **D92-07** G2I-03 stays accepted (D89-02).
- **D92-08** R7-IN-01..06 and the 43 section-E ids accepted and closed; no cited file edited.
- **D92-09** RCKEY-02 Carried list (9 rows) pinned by a named test, not fixed; `demo5_read_model.py` not changed.
- **D92-10** disposition table + a named command deriving the id list from the audit frontmatter; no new self-tested checker script.
- **D92-11** AUD80-4/AUD80-5 only listed in the table with destination "v8.0 close note"; nothing edited.
- **D92-12** re-run only touched shards (D86-06) at a frozen commit; classify against FROZEN1 641da05b57 (FINDINGS 0, RULED 3); background launch, keep-awake, 600 s silence budget.
- **D92-13** one Phase 92 ruling record quoting the D92-05/D92-08 accepts verbatim from `92-DISCUSSION-LOG.md`, committed alone; the D92-06 sitting gets its own record, committed alone.

Standing rulings not restated: v8.0 Q5 fixture-only, Q7 suite, Q8 unattended-stop-at-gates; R86-STOP-01; D86-06; CLAUDE.md Scope / Environment invariants / Threat models.

### Claude's Discretion
Plan split and wave order (suggested: 1 code+tests D92-01/02/04/09; 2 D92-06 triage, sitting, FIX plan; 3 D92-03 review; 4 D92-12 shards; 5 D92-10 table, verify, close by hand). The exact shape of the RCKEY-02 pin test and of the disposition-table command.

### Deferred Ideas (OUT OF SCOPE)
The v8.0 milestone close itself (close rulings incl. AUD80-4/5 notes, archive, tag). Any successor end-suite checker (D92-05).
</user_constraints>

## Summary

Phase 92 is almost entirely test work plus six small src touches. Three findings change how the plans must be written, and the first is a blocker-class planning risk the CONTEXT does not mention.

1. **BLOCKER-class risk (D92-02): editing `tests/test_run_service_crash_matrix.py` will turn `tests/test_ems_v2_output_regen.py` red.** The crash matrix is one of 19 "candidate paths" whose current bytes `admitted_tree_problems` compares to a frozen expected tree (`output_problems({path: _tree_bytes(path)...}, final)`, line ~1513). `ADMISSION_CHAIN` rows are applied *before* `frozen_67_step`/`phase_69_step` (lines 1502-1507), and `frozen_67_step` overwrites the crash-matrix entry with its START_COMMIT_69 bytes, so a Phase 92 row appended to `ADMISSION_CHAIN` cannot work. No candidate path has been edited since 69-07 (`git diff --name-only f3eb710b1d HEAD -- tests` intersected with the 19 candidates is empty), so there is no precedent. D92-02 therefore needs a second, governance edit in `tests/test_ems_v2_output_regen.py` (a post-69 chain step) and a ruling heading. See "Pinned files" and Open Question 1.
2. **CR90-IN-07's stated fix is wrong as written:** `report.claim_mismatches` is called with one positional argument (`text`) at `demo6_console.py:1035`, so `assert _arguments == ()` for all three targets would fail on the real code. The fix must be per-target.
3. **CR90-IN-01's `consumed` needle trips on legitimate code:** `read_consumed_ids` at `demo6_console.py:607` (the D88-09 spent-id check) contains "consumed". A named exemption is needed, which widens the R90-P2 exemption set; flag it in the sitting.

CR89-IN-06 sizes at roughly 12 src lines, 3-4 new tests, 2 edited existing tests (AST composition test and bind-failure test); recommend FIX, bundled with CR89-IN-05 on one server subclass. Triage result: **14 FIX, 1 proposed ACCEPT** (CR91-IN-05).

**Primary recommendation:** Plan D92-01/04/09 and the test-only FIX items first (low risk), treat D92-02 as a two-file change (crash matrix + regen post-69 chain) with its own ruling heading, and ask the developer in the D92-06 sitting both the ACCEPT (CR91-IN-05) and the three flagged sub-decisions (CR90-IN-01 exemption, CR89-IN-06 behaviour change, regen post-69 chain).

## Project Constraints (from CLAUDE.md)

- Interpreter: only `./.venv/Scripts/python.exe` (T-1-28); the guard hook denies bare `python` (observed in this session).
- Protected worktree (T-1-11): never `git clean/reset/stash/checkout --/restore --`; never `ruff check --fix` or repo-wide ruff; lint only edited files. Also never `git merge-base` (guard denies).
- Scope: no live run, fetch, persistence, GitHub App use, dispatch, push, merge, activation; every success criterion checkable by fixture test, inspection or written record. The v4.1/v6.7 one-run amendments are consumed or expired.
- Threat-model rule: every STRIDE row's Mitigation Plan must name the executable check (test function, schema constraint, or command), or carry `accept` with rationale; a gate a plan describes must be created by a task in that same plan; `checkpoint:human-verify` is never agent-satisfied or auto-approvable.
- Critical anti-patterns: substitute `./.venv/Scripts/python.exe` for any `python -m ...` a workflow step hands you; scope gsd-code-review explicitly (git-diff fallback returns a 1.1 MB list here); use absolute paths in verification commands (cwd persists).
- Memory-derived rules that bind plans: `.planning/*.py` breaks the lint gate (scratch scripts under `C:/temp/v80-p92/`); no `--basetemp`; background pytest only; executors reach for forbidden git undo (name the hand-revert path in the plan); the plan-checker samples threat rows (demand an every-row audit); a threat audit must exclude the threat block from the text it scans; tdd-red-evidence gate cannot parse pytest (record real evidence); executors substitute ImportError for RED (make per-check disarm/restore a hard acceptance); porcelain baseline 266 (compare the full count after each plan).

<phase_requirements>
## Phase Requirements

No requirement ids are mapped (tech debt; REQUIREMENTS.md unchanged). The authoritative id list is AUD80-1..6 in `.planning/v8.0-MILESTONE-AUDIT.md`; the derived list (45 ids plus two group rows) is in "Code Examples".
</phase_requirements>

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Approver character check (Cs) | Core records module (`demo6_console_records.py`) | Core `read_review` / `start_run` consumers; server page render | One set drives typing and stored-approval checks; the server only renders what core accepts |
| Surrogate crash prevention | API/Backend (core refusal) | Frontend server (`_html` encode) | Refusal at read time keeps the page from being rendered at all |
| Crash-matrix reach pin | Test governance (`tests/`) | Regen admission chain (`test_ems_v2_output_regen.py`) | Pure test-tree invariants |
| Held start result lookup | Frontend server state (`ConsoleState.results`) | Views/pages (links) | Launch memory only, by design (R90-P2) |
| Bind / thread lifecycle (CR89-IN-05/06) | Frontend server `main()` | stdlib `ThreadingHTTPServer` | Process-level, no network allowed in tests |
| RCKEY-02 pin | Read model (`demo5_read_model.py`, `demo5_labels.py`, `demo5_report.py`) read-only | Test tier | Behaviour pinned by test; no src change |
| Disposition proof | Planning records + scratch command | - | Written record + command, no checker script |

## Standard Stack

No new packages. Everything runs on the existing venv: Python 3.12.10, pytest 8.4.2 (from `tests/__pycache__` tag `pytest-8.4.2`) [VERIFIED: codebase], `jsonschema` (Draft202012Validator, already used by `test_demo6_console_records.py`). `## Package Legitimacy Audit`: not applicable (no install); slopcheck not run.

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| New checker script (D92-10) | Inline `./.venv/Scripts/python.exe -I` script in `C:/temp/v80-p92/` | CONTEXT forbids a self-tested script; a scratch command with its sha256 recorded in the table is the Phase 91 `$SR` precedent |
| Subclass for server (IN-05/06) | Set `daemon_threads`/`block_on_close` on the instance after construction | Instance assignment fixes IN-06 without renaming the called class, but cannot fix IN-05 (`allow_reuse_address` is read in the constructor's bind); subclass fixes both |

## Architecture Patterns

### System Architecture Diagram (what Phase 92 touches)

```
planted approval.json --(json.loads)--> approval_problem()/_has_control_or_format --[Cs added D92-01]--> CONSOLE_APPROVAL_INVALID
        |                                                                                    |
        +--> read_review --> server _review_or_refuse --> _html(page.encode utf-8)           +--> coded refusal page (409), no crash
   (before fix: Cs passes -> render_authorize -> UnicodeEncodeError, connection dropped)

demo6_console.py "from hayes_verify import run_service_entry as entry" --> crash-matrix AST sweep (_entry_reach)
        --> found == TRACKED_SRC_ENTRY_REACH (D92-02)  --> regen admitted_tree_problems compares crash-matrix BYTES (governance edit needed)

POST /reviews/<id>/start --> state.results[review_id]=(code, exit, run_id) --> _held_result_path(state, run_id) --> Run Status link (D92-04 negative test)

demo5_read_model / labels / report raw KeyError/TypeError sites --> RCKEY-02 pin tests (D92-09, behavioural)

disposition table (92-DISPOSITION.md) <-- compared by scratch command --> audit frontmatter ids (D92-10)
touched shards 3,4,6 --> background pytest at a frozen commit --> classify against 91-CLASS-END.txt (D92-12)
```

### Recommended file touches (expected)
```
src/hayes_verify/demo6_console_records.py   D92-01 (set + docstrings + detail text)
src/hayes_verify/demo6_console.py           D92-01 docstring :565; CR90-IN-04 docstring
src/hayes_verify/demo6_console_server.py    CR91-IN-03/04 comments; CR89-IN-05/06 subclass + main
src/hayes_verify/demo6_console_pages.py     CR89-IN-11 / CR90-IN-02 comments
src/hayes_verify/demo6_console_views.py     CR90-IN-03 (f-string)
tests/test_demo6_console_{records,core,server,inspection,boundary,views,pages}.py
tests/test_demo5_read_model.py              D92-09 pin (already in shard-6; no new file)
tests/test_run_service_crash_matrix.py      D92-02 (shard-4)
tests/test_ems_v2_output_regen.py           D92-02 governance step (shard-3)
tests/suite_shards.json                     only if a NEW test file is created (not recommended)
```

### Anti-Patterns to Avoid
- **On-disk disarm legs** (the classifier denies them): use `monkeypatch.setattr(module, name, stub)` plus `pytest.raises(AssertionError)` plus `_red(capsys, label)`, as `test_the_stored_approval_character_check_is_load_bearing` does.
- **ImportError as RED:** the surrogate test's RED must be an `AssertionError` on a returned value. In the server leg, `drive(...)` lets `UnicodeEncodeError` propagate out of the handler constructor, so wrap with a helper returning `type(error).__name__` (the `_outcome` pattern in `test_demo5_read_model.py:1600`) and assert `== (409, ...)`.
- **Editing a pinned test without the regen step** (see D92-02).
- **Hard-coding research line numbers in plan tasks** (memory: the checker's drift detection trips); cite function names plus the line as "at HEAD f89e1bedaa".

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Planting a stored approval | Hand-written JSON bytes | `records.build_approval(...)` + `records.record_bytes(...)` (ASCII-escapes `\ud800`) | Proven by `_planted_format_approval` (`test_demo6_console_core.py:938`) |
| Missing-key plants for RCKEY-02 | New fixture builders | `runs.plain_run`, `_package`, `_rebound`, `_dumps`, `_outcome` already in `tests/test_demo5_read_model.py` | Same mechanics as the Phase 87 plants |
| Comment-only proof | Reading diffs by eye | AST-equality command (below) | Executable, named |
| Id-list derivation | Manual transcription | scratch command (below) | The D92-10 requirement |

## Runtime State Inventory

Not a rename/refactor/migration phase; omitted. (No stored data, service config, OS registration, secrets or build artifacts carry any renamed string.)

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none needed |
| git (read-only verbs) | review scoping, ancestry | yes | - | - |
| `C:/temp/v80-p91/run/91-keepawake.ps1` | D92-12 keep-awake | yes (exists) | - | copy to `C:/temp/v80-p92/run/` |
| Network / sockets | none permitted | blocked by `-p tests.aa4_suite_netblock` | - | fixture-only |

No blocking missing dependency.

## D92-06 Triage (15 console Info items)

Line numbers are as at HEAD `f89e1bedaa` (re-read this session). "Still true" = the code is as the finding describes. Proposals only; the developer rules on every ACCEPT in the sitting.

| # | Id | Finding (quoted) | Where now | Still true? | Proposal | Proof | Files touched |
|---|----|------------------|-----------|-------------|----------|-------|---------------|
| 1 | CR91-IN-01 | "The non-fixture refusal's `links=links` is untested" | `demo6_console_server.py:889-892` (`_refuse_view(..., links=links, self_link=False)`) | yes | **FIX** (test) | new `test_a_non_fixture_run_status_keeps_the_held_start_result_link` (sibling of `test_run_status_links_back_to_the_held_start_result`, inspection:820): hold a start result, `_install_unmatched_label(monkeypatch)` (inspection:999), assert 409, the `/result` link, no self link. Mutant: drop `links=links` in memory via monkeypatching `_refuse_view` wrapper -> RED | `tests/test_demo6_console_inspection.py` |
| 2 | CR91-IN-02 | "The explanation on the Start result page's held-outcome branch is untested" | `demo6_console_pages.py:522` (`body += _run_line(run_link, run_note, run_explanation)`) | yes | **FIX** (test) | new `test_the_start_result_page_explains_a_refused_ledger_read_after_a_start`: POST start via handler (stub main) then plant the `read_consumption` refusal; GET `/result`; assert `pages.escape(views.explanation(code))` present. Load-bearing: monkeypatch `pages._run_line` to ignore the explanation arg -> RED | `tests/test_demo6_console_inspection.py` (next to :794) |
| 3 | CR91-IN-03 | "The explained CONSOLE_RUN_UNKNOWN return in server `_run_line` is unreachable through the core, and its text does not fit" | `demo6_console_server.py:788-793`; `console.review_run_id` (`demo6_console.py:1106`) and `_is_run_id` (`:367`) use the same regex `citations.RUN_ID_PATTERN` | yes, confirmed unreachable | **FIX** (comment only) | comment above the last return: unreachable while `_run_id_problem` and `_is_run_id` agree; wording is the generic code explanation. Inspection command: AST-equality (below) exits 0 for `demo6_console_server.py` HEAD vs worktree | `src/.../demo6_console_server.py` |
| 4 | CR91-IN-04 | "The comment on the CR90G-IN-03 branch describes behaviour the code does not have" | `demo6_console_server.py:750` ("an approval stored since the refusal is shown, not an empty form") | yes | **FIX** (comment only) | reword to "a 409 CONSOLE_APPROVAL_EXISTS page with the Authorization link answers, never the empty form"; same AST-equality command plus `grep -c "never the empty form" ...` = 1 | `src/.../demo6_console_server.py` |
| 5 | CR91-IN-05 | "For a planted invalid approval, the new Authorization link leads to a dead end" | `demo6_console_server.py:634-640` `_review_or_refuse` -> bare `handler._refuse(read.code)` | yes | **ACCEPT (proposed)** | Reason: only a hand-planted file reaches it; it fails closed with a coded 409; the review itself says "none is required for the walk"; a fix gives every `_review_or_refuse` page links and collides with `tests/test_demo6_console_pages.py:289` (`'href="/runs"' not in render_refusal(STAGE_ERROR)`) and the plain-refusal expectations. Cs now refused makes the planted-Cs case a clean refusal instead of a crash, which narrows the harm | one sitting question |
| 6 | CR90-IN-01 | "The RCBND-03 forbidden-reach needles are case-sensitive and miss `consumed`" | `tests/test_demo6_console_boundary.py:334-347` needles; `:467-479` `forbidden_reach_problems` (`needle in text`) | yes. Measured over the five demo6 modules: case-insensitive matching adds 5 hits in `demo6_console_views.py` (`ORIGIN_RETAINED_WITHOUT_DIGEST` :105, `ORIGIN_RETAINED_NOT_BOUND` :108, `ORIGIN_RETAINED_DISAGREES` :111, `LABEL_CONSUMPTION_TARGET_DIFFERS` :114, `REPORT_RETAINED_DIGEST_DIFFERS` :130); the new `consumed` needle adds 1 hit, `read_consumed_ids` at `demo6_console.py:607` (D88-09 spent-id ledger read) | **FIX** (test) with a flagged sub-decision | lower-case both sides (`needle in text.lower()`), add `"consumed"` to `FORBIDDEN_REACH_NEEDLES`, add six exact-pair exemptions to `FORBIDDEN_REACH_EXEMPT` (5 constants + `("consumed","read_consumed_ids")`); extend `test_the_forbidden_reach_sweep_is_load_bearing` (:1043 pins `plants` equal to the needle tuple, so a `consumed` plant is mandatory) and add a case-spelling plant (`x.RETAINED_SET`). Named test: the extended `test_the_forbidden_reach_sweep_is_load_bearing` plus `test_console_core_never_names_the_forbidden_reach` | `tests/test_demo6_console_boundary.py` only. **Flag:** exempting `read_consumed_ids` widens the set R90-P2 ruled ("exactly `read_consumption`"); put it in the sitting as a disclosure question, or fall back to ACCEPT if the developer declines |
| 7 | CR90-IN-02 | "The `render_refusal` branch for `CONSOLE_ENVELOPE_MALFORMED` is now unreachable and inconsistent" | `demo6_console_pages.py:541-543`; only caller passing `exit_code` is `_refuse` (`server:473`), which no route calls with it; reached only by `tests/test_demo6_console_pages.py:294` | yes | **FIX** (comment only; same commit as #14) | comment documenting the branch as defensive, exercised by `test_the_malformed_envelope_page_shows_the_exit_code_and_points_to_the_run_listing`, and why it has no Runs link (unreachable from the server). Removing it would need `render_refusal`/`_refuse` signature edits and a pages test edit; not worth it | `src/.../demo6_console_pages.py` |
| 8 | CR90-IN-03 | "The truncation note hard-codes 4096 apart from `CAP_BYTES`" | `demo6_console_views.py:46-49` | yes | **FIX** (src + test) | `TRUNCATED_NOTE = f"Value truncated at {CAP_BYTES} bytes; the full value is in the results JSON export."` (identical text, so no page test moves). Named test `test_the_truncation_note_names_the_cap`: `assert str(views.CAP_BYTES) in views.TRUNCATED_NOTE`, plus in-memory load-bearing leg that monkeypatches `views.CAP_BYTES` and re-evaluates the note's source expression via `ast`/`eval` of the module assignment to show it follows. Existing `views.CAP_BYTES == 4096` (views test :335) stays | `src/.../demo6_console_views.py`, `tests/test_demo6_console_views.py` |
| 9 | CR90-IN-04 | "The per-citation coded row cannot fire on real store bytes" (self-referential resolution; value is the package descriptor) | `demo6_console.py:1113-1150` `_cited_entries` | yes | **FIX** (comment only) | add to the existing "Agent picks (Q8)" docstring: the citation is resolved against a map holding the same package bytes, so the coded row is reachable only by monkeypatching `resolve_store_citation`; the value is the package's cited-record descriptor, not the evidence record. AST-equality inspection command | `src/.../demo6_console.py` |
| 10 | CR90-IN-07 | "The inspection no-replay-set test checks keyword arguments only" | `tests/test_demo6_console_boundary.py:866-912`; real calls: `build_results(...)` and `render_report(...)` all keywords, `claim_mismatches(text, records=..., fixture_manifest=...)` has ONE positional (`demo6_console.py:918-924, 1028-1036`) | yes, but the review's fix would fail on `claim_mismatches` | **FIX** (test, corrected) | per-target expectation: `{"build_results": 0, "render_report": 0, "claim_mismatches": 1}` positional args; for `claim_mismatches` also assert the one positional is a `str` (the rendered text). Extend the existing test `test_console_inspection_passes_no_retained_set_and_no_consumption`; add an in-memory leg: wrap the real function with a recorder that moves a keyword into a positional and show the new assertion fires | `tests/test_demo6_console_boundary.py` |
| 11 | CR90G2-IN-02 | "The mismatch-count assertion is loose, and the generic report-step refusal path has no test" | `tests/test_demo6_console_inspection.py:954, 1197, 1204` (`">2<" in body`); markup is `pages._definitions` -> `"<dt>Mismatched claims</dt>\n<dd>2</dd>"` (`pages.py:256-260`) | yes | **FIX** (test) | assert the adjacent pair `"<dt>Mismatched claims</dt>\n<dd>2</dd>"` on the Export page leg; add a third case monkeypatching `report.render_report` to raise: assert 200, `CONSOLE_STAGE_ERROR`, the exception text absent, results link present. Named: extended `test_the_export_page_shows_the_mismatch_count_in_place_of_the_report_link` plus new `test_the_export_page_withholds_the_report_on_a_generic_report_step_error` | `tests/test_demo6_console_inspection.py` |
| 12 | CR89-IN-05 | "`HTTPServer.allow_reuse_address = 1` sets `SO_REUSEADDR` on Windows" | `main` builds `ThreadingHTTPServer(address, ...)` at `demo6_console_server.py:1012`; venv `TCPServer.server_bind` sets `SO_REUSEADDR` when `allow_reuse_address` (measured: `HTTPServer.allow_reuse_address == 1`) | yes | **FIX** (bundled with #13) | subclass `_ConsoleServer(ThreadingHTTPServer)` with `allow_reuse_address = False`; named test asserts the attribute on the class `main` constructs (AST: `main` calls the subclass name). No bind in tests (netblock). `SO_EXCLUSIVEADDRUSE` needs the `socket` import, which `test_main_composition...` bans (`banned_imports` includes `socket`); do not add it | `src/.../demo6_console_server.py`, `tests/test_demo6_console_server.py` |
| 13 | CR89-IN-06 | "Ctrl-C during a start kills the run thread, and the process exits 0" | `main` :1019-1025: `except KeyboardInterrupt: ... "console stopped"`, `finally: httpd.server_close()`, `return 0`; `ThreadingHTTPServer.daemon_threads is True`, `ThreadingMixIn.block_on_close is True` (measured) | yes | **FIX** (see sizing below) | see sizing | `src/.../demo6_console_server.py`, `tests/test_demo6_console_server.py` |
| 14 | CR89-IN-11 | "Two dead branches in the pages module" (`render_target` field-problem branch; `render_refusal` ENVELOPE branch) | `demo6_console_pages.py:339-342` (`if problems:` in `render_target`) and `:541-543`; the server hunk `:287-290` in the finding no longer maps to dead code | yes for both pages branches | **FIX** (comment only; one commit with #7) | comments marking both as defensive and naming the tests that exercise them (`test_demo6_console_pages.py`); AST-equality command | `src/.../demo6_console_pages.py` |
| 15 | CR89G-IN-04 | "The header test covers every route key but not every response kind" | `tests/test_demo6_console_server.py:1169-1227` `test_every_route_response_carries_the_security_headers` | yes: still no start-500, malformed-envelope result page, or approve 400 | **FIX** (test) | add three `check(...)` legs: start 500 (entry stub raising so `start_run` returns `CONSOLE_STAGE_ERROR`), result page after a `_MalformedMain` start (200), approve with an extra field (400). Keep `driven` / `CASE_KEYS` logic additive; the final `assert set(driven) == set(CASE_KEYS)` still holds | `tests/test_demo6_console_server.py` |

**Counts: FIX 14 (7 test-only, 5 comment-only, 2 src+test), proposed ACCEPT 1 (CR91-IN-05).** Note items #3, #4, #7, #9, #14 are comment-only: the named inspection command is the AST-equality check in "Code Examples". Items touching src make Phase 92 the first change to console src since the walked commit d3507359ea; the v8.0 close note should record that D91-16's "no src difference" holds only up to FROZEN1 (Open Question 4).

### CR89-IN-06 sizing and recommendation

What a fix takes [VERIFIED: codebase, measured stdlib attributes]:
- **Cause.** `serve_forever()` runs on the main thread; request threads are daemon (`ThreadingHTTPServer.daemon_threads = True`). With daemon threads, `ThreadingMixIn.server_close` has nothing to join, so after Ctrl-C the interpreter exits while `start_run` still holds `_START_LOCK` mid-run, and `main` returns 0.
- **Src (about 12 lines, one file):** a module-level `class _ConsoleServer(ThreadingHTTPServer): allow_reuse_address = False; daemon_threads = False` (`block_on_close` is already True), `main` constructs `_ConsoleServer`, and the `except KeyboardInterrupt` branch would return a non-zero code if the developer rules so (the finding suggests it; a new exit constant is forbidden by agent pick #10, see the exit-code choice below).
- **Tests (3-4 new + 2 edited):**
  1. New: class attributes (`_ConsoleServer.daemon_threads is False`, `block_on_close is True`, `allow_reuse_address is False`).
  2. New: `main` with `server._ConsoleServer` replaced in memory by a fake whose `serve_forever` raises `KeyboardInterrupt` and whose `server_close` records; assert `server_close` called once, stderr is exactly `console stopped\n`, return code is the chosen non-zero value.
  3. New in-memory load-bearing leg: restore `daemon_threads = True` on the class and show test 1 fails.
  4. Edit: `test_main_composition...` (`tests/test_demo6_console_server.py:~519-560`) lists `"ThreadingHTTPServer"` among names `main` must call; it becomes `"_ConsoleServer"`.
  5. Edit: `test_a_bind_failure_is_coded_and_non_zero` (:1538-1555) replaces `server.ThreadingHTTPServer` by a raiser; it must replace `server._ConsoleServer`, otherwise `main` would really bind (blocked by netblock, but wrong).
  - Also the module docstring agent picks #1, #9 and #10 mention `ThreadingHTTPServer` and "main is called in one test only"; they must be reworded to stay true.
- **Fixture-only testability:** yes for everything except the actual "run survives Ctrl-C" behaviour, which is covered only by the class-attribute test (a real interrupt of a real run cannot be tested without a bind or a process).
- **Risk:** (a) behaviour change: after Ctrl-C the process now waits for an in-flight start to finish before exiting; a second Ctrl-C during that join surfaces a traceback (stdlib behaviour) and the non-daemon thread still keeps the interpreter alive until it ends; (b) the Phase 91 journey packet (`91-JOURNEY-PACKET.md`, committed, line ~45) says Ctrl-C "prints `console stopped`"; the line is still true, the exit code is not mentioned, and no committed record is to be edited; (c) it is the one FIX that changes runtime behaviour, not just tests or text.
- **Exit-code choice:** `main` returns `2` for every launch refusal (agent pick #10). Using `2` for an interrupted shutdown conflates "refused to start" with "stopped by the operator". Recommend asking the developer in the sitting: keep `0` for an operator Ctrl-C with no run in flight and non-zero only when `_START_LOCK` was held, or return a fixed non-zero for every interrupt. Without a ruling, the minimal and most defensible fix is the subclass (daemon_threads False) and **leave the exit code unchanged**, then disclose that "non-zero after an interrupt" was not done. That is a partial fix of the finding; say so.
- **Recommendation: FIX** the thread and bind attributes (items #12 and #13 together on one subclass); put the exit-code question in the sitting. If the developer prefers the smallest possible change, the fallback is ACCEPT for IN-06 only (IN-05 would still be fixable by the same subclass with `allow_reuse_address = False`).

## D92-01: surrogate refusal

[VERIFIED: codebase + measured]
- `_REFUSED_CATEGORIES = frozenset({"Cc", "Cf"})` at `demo6_console_records.py:250`; `_has_control_or_format` :253-255; both `approver_problem` (:258-269, returns `CONSOLE_APPROVER_INVALID`) and `approval_problem` (:277-293, detail `"the approver holds a control or format character"`, :291) call it. `unicodedata.category("\ud800") == "Cs"` and `_has_control_or_format("Ada\ud800")` is currently False (measured).
- **How a lone surrogate reaches the Authorization page.** `records.record_bytes` uses `json.dumps(..., ensure_ascii=True)`, so a planted file holds the ASCII escape `\ud800`; `json.loads` in `read_review` (`demo6_console.py:786-787`) decodes it to a lone surrogate; `approval_problem` returns None today; `GET /reviews/<id>/authorize` -> `_get_authorize` -> `pages.render_authorize` puts the approver in a `<dd>`; `_html` calls `page.encode("utf-8")` -> `UnicodeEncodeError` (reproduced in a scratch run), unhandled in the handler, connection dropped. `GET .../result` does not show the approver.
- **After the fix:** `read_review` returns `CONSOLE_APPROVAL_INVALID` with the fixed detail; `_review_or_refuse` -> `handler._refuse(code)`; `STATUS_OF` has no entry for it, so `_OTHER_STATUS` 409; the body carries `CONSOLE_APPROVAL_INVALID` and its explanation (`pages.py:118`). `start_run` refuses with the same code before `main` is called.
- **Model tests (CR90-IN-05 / D91-11):** `tests/test_demo6_console_core.py:938` `_planted_format_approval`, `:957` `test_a_planted_approval_with_a_format_character_is_refused_by_the_start`, `:970` `test_the_stored_approval_character_check_is_load_bearing` (disarms `records._has_control_or_format` in memory with `_no_control_or_format`, `pytest.raises(AssertionError)`, `_red`); `tests/test_demo6_console_records.py:161` `test_an_approval_with_a_control_or_format_approver_is_a_problem`; `tests/test_demo6_console_core.py:903/917` for the typing path.
- **Tests to add (3 legs, all must be RED before the one-line change):**
  1. records: `test_an_approval_with_a_lone_surrogate_approver_is_a_problem` (`approval_problem({**VALID_APPROVAL, "approver": "Ada" + chr(0xD800)}) is not None`; `approver_problem("Ada" + chr(0xD800)) == records.CONSOLE_APPROVER_INVALID`). Keep it out of `AGREEMENT_CASES` (the schema `\S` pattern cannot express it, like Cc/Cf).
  2. core: parameterise `_planted_format_approval` with an `approver` argument (additive: default keeps the Cf value) or add `_planted_surrogate_approval`; test `test_a_planted_approval_with_a_lone_surrogate_is_refused_by_the_start_and_the_read` asserting `start_run` and `read_review` both return `CONSOLE_APPROVAL_INVALID` and `_StubMain.calls == []`; plus an in-memory `..._is_load_bearing` that monkeypatches `records._REFUSED_CATEGORIES` back to `{"Cc","Cf"}` (the frozenset is read at call time by `_has_control_or_format`) and expects `AssertionError`.
  3. server (the crash itself): `test_a_planted_lone_surrogate_approval_is_refused_not_a_dropped_connection` in `tests/test_demo6_console_server.py`: `bound(base)`, plant through the core, `get(handler, _review_path(review_id, "authorize"))` wrapped so a raised exception becomes a comparable value (see Anti-Patterns), assert status 409 and `CONSOLE_APPROVAL_INVALID` in the body and the surrogate absent. RED today because the call raises `UnicodeEncodeError`.
- **Docstrings/comments that must be updated to stay true** (all say "Cc or Cf"): `demo6_console_records.py:60` (comment), `:254` (`_has_control_or_format` docstring), `:262` (`approver_problem` docstring), `:279` (`approval_problem` docstring: "`\\S` pattern cannot express Cc/Cf"), `:291` (detail text; recommend "the approver holds a control, format or surrogate character"; no test pins the old text, grep of `tests/` found none), `demo6_console.py:565` (`approve_review` docstring), test docstrings at `test_demo6_console_core.py:904, :1473`, `test_demo6_console_records.py:162, :407` (leave test docstrings that describe tests that still only test Cc/Cf; only edit where they claim completeness). The user-facing `pages.APPROVER_CHARACTER_ERROR` ("control or invisible formatting characters", pages.py:73) is only reachable by typing, which cannot carry Cs; leave it. D88-10 ("stored exactly as given", records.py:240) stays true: nothing is stripped or escaped, a refused value is simply not stored.

## D92-02: crash-matrix pin

[VERIFIED: codebase + measured]
- `TRACKED_SRC_ENTRY_REACH: Final[tuple[tuple[str, str, str, str], ...]] = ()` at `tests/test_run_service_crash_matrix.py:8866`; test `test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals` at :8936-8963; assertion at :8960 `assert found == list(TRACKED_SRC_ENTRY_REACH), ("update TRACKED_SRC_ENTRY_REACH deliberately", found)`. `found` rows are `(relative, owner, kind, text)` with `relative` = path under `src/` (posix).
- I ran the same sweep (`_entry_reach` over every `git ls-files` src file) in a scratch script: exactly one site in the whole tree:
  `("hayes_verify/demo6_console.py", "<module>", "import", "from hayes_verify import run_service_entry as entry")`.
  Use exactly that tuple: `TRACKED_SRC_ENTRY_REACH = (("hayes_verify/demo6_console.py", "<module>", "import", "from hayes_verify import run_service_entry as entry"),)`. Other uses of the alias (`entry.main`, `entry.V67_RUN_AUTHORIZATION_ID`) are not sites (the sweep flags the import, any attribute/name literally `run_service_entry`, and stores to entry globals), which is why one row suffices.
- **Comments/docstrings that say the allowlist is empty and must be reworded:** :8859 ("The allowlist is empty."), :8864 ("the (empty) allowlist"), :8945 ("(the allowlist is empty)"). Lines 6629, 7823, 7841, 7931, 9110 belong to other sweeps (44-18/44-20/PR44-01) and stay.
- **In-memory load-bearing design** (`test_the_entry_reach_allowlist_is_load_bearing`, additive; leave the original test body untouched):
  1. `monkeypatch.setattr(sys.modules[__name__], "TRACKED_SRC_ENTRY_REACH", ())`, then `with pytest.raises(AssertionError): test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals()`; `_red(capsys, "entry_reach_allowlist_emptied")`; `monkeypatch.undo()` and the test passes again. Proves the one entry is required.
  2. Same with an extra phantom row appended: raises. Proves the allowlist must equal the found set, so a removed reach also fails.
  3. Pure leg over `_entry_reach` on in-memory source strings, no file I/O: for a second module (`"hayes_verify/other.py"`) planting `from hayes_verify import run_service_entry` / `import hayes_verify.run_service_entry as e` / `entry.main = 1` (global-store) / `setattr(m, "main", 1)`, assert `(rel, *site)` is **not** in `TRACKED_SRC_ENTRY_REACH` for every site found; and that the same text planted in `demo6_console.py` with a different kind or text (e.g. a second import line) is also not allowlisted. Proves the entry is exact to that module, kind and text, so any other module's reach still fails.
- No on-disk disarm: nothing in the repository is edited by the test.
- **Pinned-file consequence (blocker-class, see next section):** the file edit must be accompanied by the regen step.

## Pinned files: which test and src files are safe to edit

[VERIFIED: codebase]

| File | Pin | Verdict |
|------|-----|---------|
| `tests/test_run_service_crash_matrix.py` | One of 19 candidate paths in `tests/test_ems_v2_output_regen.py` (`_WHOLE_OWNER ∪ module_paths() ∪ {ENTRY_SOURCES} ∪ GEN2_CANDIDATES`; list printed by scratch script, includes this file). `admitted_tree_problems` (:1492-1513) requires every candidate path's tree bytes to equal the frozen tree: chain rows -> `frozen_67_step` (overwrites with START_COMMIT_69 bytes) -> `phase_69_step`. Editing it fails every test that calls `admitted_tree_problems(fresh, ADMISSION_CHAIN)` (`test_every_admitted_output_equals_a_fresh_regeneration` :3514, and the load-bearing/frozen tests at :4572, :4642, :4796, :4806, :5315-5330). | **NOT safe without a regen step.** An `ADMISSION_CHAIN` row (the documented mechanism, "each future ruled edit of a candidate path adds one row", lines 180-185) does not work for this path: rows are applied before the frozen Phase 67 step, which reasserts START_COMMIT_69 bytes, and `admission_chain` also checks the row's parent bytes equal the previous row's blob (the edc3132a R65-01 blob), not the Phase 69 tree. |
| `tests/test_ems_v2_output_regen.py` | Not a candidate path. Edited at 71-08, 72-07 (history). | Editable. Required edit (proposed): a `POST_69_CHAIN` tuple of `(path, full commit hash, ruling id)` rows applied by the same `admission_chain` function to the `final` dict after `phase_69_step` (`final, step = admission_chain(final, POST_69_CHAIN)` in `admitted_tree_problems`), a `RULING_FILES` entry for the new ruling id, and tests binding the new row (subject names the ruling id, commit changes the path, parent bytes equal the Phase 69 tree; ruling is a `##`/`###` heading of its file at HEAD). Reuse `row_binding_problems` and `_is_ruling_heading` as they are. `admission_chain` takes `expected` as a parameter, so no change to it is needed. |
| `tests/test_demo5_read_model.py` | not a candidate path; edited at 87-01/02 (`40a64434e8`, `d4b9f6d188`) | safe |
| `tests/test_demo6_console_*.py` (records, core, server, inspection, boundary, pages, views, workspace) | not candidates; the boundary file pins the five demo6 module *names* (`test_the_demo6_module_set_is_the_expected_one`) and module-count `outside == 72` (`test_demo1a_profile_boundaries.py:~1601`), not file bytes | safe; fixes must stay additive (D91-11 rule: removing/merging an assertion is a STOP) |
| `tests/suite_shards.json` | `test_suite_shard_partition.py`: every test file on disk is in exactly one shard; `sum(shard collected) == unsharded_collected`; each shard `collected >= AST floor` (measured floors 798/872/1122/1198/828/1269 are far below the recorded counts) | Adding tests to existing files needs no edit. A NEW test file must be added to a shard (D91 rule), and counts must stay summed consistently (91-08 precedent bumped both by +2). Recommendation: no new test file; put every new test in an existing file already in shard-6. |
| `src/hayes_verify/demo6_console*.py` | no byte pin in tests (grep of `tests/` for the Phase 91 commits and for src hashes: none beyond names). `test_every_swept_src_file_matches_its_head_blob` (crash matrix) compares tracked src to HEAD blobs, so src edits must be committed before any suite run (freeze). | safe; no new src module (module-count pin would bump) |
| `CLAUDE.md`, `.gitignore`, `pyproject.toml`, `src/hayes_verify/cli.py` | byte pins since v7.2 (`git diff --quiet v7.2..HEAD -- ...`) | do not touch |
| Existing `test_*` functions at Phase 40 opening commit `409ceff8a2` | `test_suite_shard_completeness` "removed_tests" standing check: no top-level `def test_*` may disappear | no renames, no deletions |
| `.planning/phases/91-*/` records, `91-REVIEW-CHECK91*.md`, CHECK91 | D92-05: no byte edited | read-only |

**Safe new test names:** any new function names inside existing files are safe. The crash matrix pins `run_service_*` module-name lists (memory: 4 lists turn red on a new `run_service_*` src module); Phase 92 adds no src module, so this does not trigger. No new test file is needed anywhere; if the planner wants one, name it outside `run_service_*` and add it to `tests/suite_shards.json`.

**Ruling-heading requirement for the regen step.** The new admission row's ruling id must match `R[0-9]+(?:\.[0-9]+)?-E?[0-9]+` (e.g. `R92-02`), must appear as a `##`/`###` heading in a committed ruling file named in `RULING_FILES`, and the edit commit's subject must name it word-bounded (e.g. `test(92-0N): ... (R92-02, D92-02)`). D92-13 says the planner writes one Phase 92 ruling record quoting the accepts from the discussion log; D92-02's selection ("Update the pin (Recommended)") is also a verbatim developer selection and should be quoted there under an `### R92-02` heading, committed BEFORE the edit commit (the heading is read from HEAD). Whether the developer's D92-02 selection covers the extra regen-governance edit is a scope question (Open Question 1); the safe route is to ask it in the D92-06 sitting.

## D92-04: `_held_result_path`

[VERIFIED: codebase]
- Defined at `demo6_console_server.py:856-870`: reads `state.results` (dict review_id -> `(code, exit_code, run_id)`) under `state.results_lock`, keeps entries where `type(outcome) is tuple and len(outcome) == 3 and outcome[2] == run_id`, returns `route_path("result", held[-1])` or None. Only caller: `_get_run_status` (:883). Writers: `_post_start` (:805-810, pops then re-inserts so the latest is last; capped at `RESULTS_LIMIT` 64).
- **Would the current code pass a run-id-mismatch test? Yes.** The filter exists; the finding is a coverage gap (a mutant dropping `outcome[2] == run_id`, or returning `next(iter(state.results))`, passes the whole suite). So no bug is expected; the test is a pin. If it unexpectedly fails, fix in the same plan (D92-04).
- **Design (two tests, both fixture-only):**
  1. Unit test with no HTTP: `state = server.ConsoleState(ws, TOKEN)` (see `bound` :167-174); set `state.results = {"REVIEW-A": ("CONSOLE_RUN_ANSWERED", 0, RUN_A), "REVIEW-B": ("CONSOLE_RUN_ANSWERED", 0, RUN_B)}`; assert `_held_result_path(state, RUN_B) == route_path("result", "REVIEW-B")`, `_held_result_path(state, RUN_C) is None`, two held for the same run id returns the latest, and a non-3-tuple entry is ignored. Name: `test_a_held_result_for_another_run_id_is_not_shown`.
  2. HTTP leg in `tests/test_demo6_console_inspection.py` (the review's proposal): start review A through the handler (303 to `/runs/<A>`), then create a second sealed run through the core (`_started(ws)` or a second `_core_approved` plus `console.start_run`), `_get` `/runs/<B>`, assert `'/result"'` not in the body and the held link only on A; repeat with `store.read_run` refused (409 branch, as in the existing test :833-839). Name: `test_run_status_does_not_link_another_runs_held_start_result`.
  3. Load-bearing (in memory, per project pattern): monkeypatch `server._held_result_path` with the two mutants (`lambda state, run_id: route_path("result", next(iter(state.results)))` and a copy without the equality) and expect the HTTP leg to raise `AssertionError`; `_red(capsys, ...)`. The unit leg is the first line of defence and can call the mutants directly.

## D92-09: RCKEY-02 Carried list and pin test

[VERIFIED: codebase + measured]
Source: `87-01-SUMMARY.md` § Carried (9 rows, the file:lines after fb4a0975d8) and `87-RESEARCH.md` § "Residue beyond the 11". The read model, labels and report are unchanged since (git log: last read-model change fb4a0975d8). All rows were re-read at HEAD and still hold.

| # | Residue site | file:line now | Measured behaviour (plain run) |
|---|---|---|---|
| 1 | `evaluator_output["control_result"]` | `demo5_read_model.py:366` (`_package_outcome`), `:378` (`_require_control_result`) | deleting the key -> `KeyError 'control_result'` |
| 2 | `evaluator_output["unresolved_condition"]` | `:326` (`_check_binding`), `:459` (`_evaluated_row`) | `KeyError 'unresolved_condition'` |
| 3 | `evaluator_output["mismatch_detail"]` | `:460` | `KeyError 'mismatch_detail'` |
| 4 | `evaluator_output["input_problem"]` | `:448` (and `:461`) | `KeyError 'input_problem'` |
| 5 | `evaluator_output["applicability_source"]` | `:449` (and `:462`) | `KeyError 'applicability_source'` |
| 6 | non-last event `entered_state` | `:561` (`build_results`); only the last event uses `.get` at `:307` | event 0 without `entered_state` -> `KeyError 'entered_state'`; last event without it -> coded `READ_RECORDS_NOT_BOUND` |
| 7 | cited entry `evidence_record_id` | `demo5_labels.py:278` (`_cited_ids`) | `KeyError 'evidence_record_id'` through `build_results` |
| 8 | `run_inputs` indexing a missing manifest or terminal | `demo5_report.py:609-610` (`records[prefix + _MANIFEST]`, `records[prefix + _TERMINAL]`) | `KeyError 'runs/SVC-.../manifest.json'` and `.../terminal.json` |
| 9 | (D87-06) present but wrong-typed value of any of the 11 keys | the 11 checks in `_records_shape_problem` | measured per key: `evaluator_output` = 5 or [1] -> `TypeError`, = `{"a":1}` -> `KeyError`; `cited_records` = 5/[1]/{"a":1} -> `TypeError` (these two escape uncoded). The other nine keys wrong-typed (5, [1], {"a":1}) give `ReadModelRefused` (`READ_OUTPUT_INVALID` / `READ_ACCOUNTING_DISAGREES` / `READ_RECORDS_UNREADABLE`) or `semantics.UnknownToken` (code `SEMANTICS_UNKNOWN_TOKEN`), both of which the console maps to codes (`_REFUSALS`, `demo6_console.py:132-138`). |

Note for the planner: row 9 as worded in the audit ("any of the 11 keys, escapes uncoded") overstates today's behaviour. Pin what was measured (two keys escape as raw `TypeError`/`KeyError`); do not widen. This is a finding to disclose in the disposition table, not a src change.

**Pin-test design (behavioural, in `tests/test_demo5_read_model.py`, already in shard-6; no new file):**
- `RCKEY02_CARRIED: Final[tuple[...]]` listing the 8 site rows plus the two measured wrong-typed plants, each as `(label, plant_builder_name, expected_exception_name, expected_key_text)`.
- One parametrised test `test_the_rckey02_carried_sites_still_escape_uncoded[label]`: build the plant with the existing helpers (`_package`, `copy.deepcopy`, `_rebound`, `_dumps`, `records._replace`; for row 6 rewrite event 0's JSON; for row 8 call `demo5_report.run_inputs` on a store-relative map built with `demo5_citations.store_citation(run_id, name).split("#",1)[0]`); call through `_outcome(...)`; assert the outcome is exactly the pinned exception class name (`KeyError`/`TypeError`) and, for KeyError, that `repr`/`args[0]` equals the key. **Fails if a row is fixed**, because the call then returns or raises `ReadModelRefused`/`ReportRefused`.
- **New uncoded site appears:** add `test_every_unguarded_key_deletion_is_coded_or_pinned`: a deletion sweep over the keys of the plain-run `terminal`, accounting rows, package controls, `evaluator_output`, cited records and manifest (iterate dict keys of the real JSON, delete one at a time, `_outcome(_build, ...)`), classify each as coded (`ReadModelRefused` or `UnknownToken`) or raw (`KeyError`/`TypeError`/other); assert the set of `(record, key)` pairs with raw outcomes equals the pinned set derived from rows 1-7. A new uncoded read of an existing key makes the set grow; a fix makes it shrink; both fail. (Run the sweep once in a scratch probe first to freeze the exact set; I measured only the rows above, not the whole sweep, so treat the full set as to be measured.)
- **Load-bearing:** in-memory only: monkeypatch `read_model._records_shape_problem` ... no; instead monkeypatch `read_model._package_outcome` with a version using `.get` (a "fixed" row) and show the parametrised test for row 1 turns red. (Two rows suffice to prove the mechanism; the sweep test's load-bearing leg injects a synthetic new raw site by wrapping `build_results`.)
- An AST variant (count `ast.Subscript` with a constant-str slice) was measured and **rejected**: `demo5_read_model.py` has 92 such sites, of which most are guarded by the 11 presence checks; pinning the whole inventory is brittle and says nothing about which are uncoded.
- `demo5_read_model.py`, `demo5_labels.py`, `demo5_report.py` are not edited (D92-09).

## D92-10: disposition table command

Id list is derived from the audit frontmatter, 45 ids: AUD80-1..6; CR91-WR-01/02, CR91-IN-01..05; CR91C-WR-01..03, CR91C-IN-01..05; CR91R-WR-01/02, CR91R-IN-01..05; CR90-IN-01..04, CR90-IN-07; CR90G2-IN-02; CR89-IN-05/06/11; CR89G-IN-04; G2I-03; R7-IN-01..06. The audit does not enumerate the 43 section-E ids or the 9 RCKEY-02 rows, so the table carries two **group rows** (`SECTION-E` with the count 43, `RCKEY-02` with the count 9 and a sub-list). AUD80-4's three sub-items (a)(b)(c) and AUD80-5 get one row each under their AUD80 id with destination "v8.0 close note". Script text is in Code Examples. Put it in `C:/temp/v80-p92/92-disposition-check.py` (never under `.planning/`), record its sha256 in the table, and run:

`./.venv/Scripts/python.exe -I C:/temp/v80-p92/92-disposition-check.py C:/temp/standars/hayes-verify/.planning/v8.0-MILESTONE-AUDIT.md C:/temp/standars/hayes-verify/.planning/phases/92-address-tech-debt-v8-0-carried-findings/92-DISPOSITION.md` -> must print `MISSING 0 EXTRA 0` and exit 0. A scratch copy of the derivation half (`C:/Users/OMack/AppData/Local/Temp/claude/s/977430295583/scratchpad/ids.py`) printed exactly the 45 ids above against the real audit (verified).

Table column contract: first cell is the bare id (no backticks needed; the script strips them); then Disposition (FIXED / ACCEPTED / NOTED); Evidence (commit and named test, or ruling id such as `D92-05`, `D92-08`, `D89-02`, a sitting record id `R92-S-nn`); for the CR91-WR-01/AUD80-2 rows state the supersession ("R91-E03 accept superseded for this node").

## D92-12: touched shards

[VERIFIED: codebase]
Shards are the six-way partition in `tests/suite_shards.json` (`manifest_version 1, measured true, unsharded_collected 10408`; recorded 1194/1272/2290/2401/1247/2004). Launch mechanics (91-RUN-RECORD, `C:/temp/v80-p91/run/91-commands.txt`): for each shard `./.venv/Scripts/python.exe -m pytest -q -rA --no-fold-skipped --durations=0 --junitxml=<P>/shard-N.xml -p tests.aa4_suite_netblock $(cat <P>/files-N.txt) > <P>/shard-N.txt 2>&1; echo EXIT=$? > <P>/shard-N.exit`, preceded by `./.venv/Scripts/python.exe -B scripts/suite_precheck.py <frozen sha> <N0>` printing `PRECHECK_OK` (checks head sha, no other venv python, porcelain == N0, no working-tree diff of the pinned pathspec, no conftest, no dangling `.pytest-temp`), and a whole-tree + per-shard `--collect-only` plus `scripts/suite_shard_tools.py collect-check`. No `--basetemp`, no selection flags. Run by the orchestrator only (never an executor: the executor watchdog kills a foreground pytest after 600 s of silence, and shards take 33-41 minutes), each through Bash `run_in_background` with output to files; one process at a time; confirm the output file exists and is non-empty and a live process exists after launch; keep-awake `91-keepawake.ps1` (SetThreadExecutionState 0x80000003 every 50 s, process-scoped, stopped by task id after the last test process; copy it to `C:/temp/v80-p92/run/`); Kernel-Power 506/507 read after every shard; a cut-off output (no final summary line) is never a result; freeze = no repo edit or commit between first launch and the end of the last shard. Use `--pass-number 2` records next to pass 1 (D86-06). Precedent seconds: shard-3 1969, shard-4 2443, shard-6 1954 (all under 3600).

| Expected touched file | Shard |
|---|---|
| `tests/test_demo6_console_{records,core,server,inspection,boundary,pages,views}.py`, `tests/test_demo5_read_model.py` | 6 |
| `src/hayes_verify/demo6_console*.py` (tests that read it: shard-6 files; `test_lint_line_length_regression.py` is also shard-6) | 6 |
| `tests/test_run_service_crash_matrix.py` (also sweeps all tracked src and HEAD blobs) | 4 |
| `tests/test_ems_v2_output_regen.py`; `tests/test_planning_record_frontmatter.py` (new `.planning` records) | 3 |
| `tests/test_demo1a_profile_boundaries.py` (names only) | 1, not touched (no new src module) |
| `tests/suite_shards.json` | only if a new test file or a count bump: then also every test in `test_suite_shard_*` (shards by file, check) |

**Re-run shards 3, 4 and 6** (about 1.8 h serial). Baseline for classification is `91-CLASS-END.txt` (FINDINGS 0, RULED 3, nodes 10408). Expected outcome per shard: shard-4: `test_demo0_source_classifier...` stays PRE (R66-C01) and the crash-matrix node must now PASS; shard-3: the four PRE reds (R66-C09..C12 readonly_proof / reconciliation) recur; shard-6: the two R91-E01/E02 `test_demo0_summary` reds recur and stay RULED; every other node PASSED. Node counts will exceed 10408 by the number of new tests (use a whole-tree collect-only at the new frozen commit as the reference). CHECK91 is spent (D92-05), so classification is by hand against `91-CLASS-END.txt` (a written record, not a new checker); the shard-6 wrapper facts (`91-06-record.py`) are the precedent for writing the run record by code.

## D92-03: review scope

[VERIFIED: codebase]
- `git show 15f80457d7` changes only `src/hayes_verify/demo6_console_server.py` (+9/-2): adds `NULL_ORIGIN: Final[str] = "null"` after `SECURITY_HEADERS`; in `post_origin_allowed(origins, hosts, fetch_sites)` adds `if origins == [NULL_ORIGIN]: origins = None` ahead of the `_origin_matches` / `_fetch_site_same_origin` decision; rewords docstring item 5 and the function docstring. Its tests were added by `8253976e0e` (RED, `tests/test_demo6_console_server.py` +75 and `suite_shards.json`): `test_a_browser_post_with_a_null_origin_and_a_same_origin_fetch_site_is_accepted` (:1389) and `test_a_null_origin_without_one_same_origin_fetch_site_is_refused` (:1433). Related gate test `test_the_same_origin_rule_is_load_bearing` (:1341).
- **Explicit scope for gsd-code-review (pass `--files`, do not use the git-diff fallback):** `src/hayes_verify/demo6_console_server.py`, and every other file Phase 92 changes (the list in "Recommended file touches": the five src files and the eight to ten test files), plus the two 91-08 test locations above. The diff basis is `15f80457d7^..15f80457d7` for the server hunk and `<Phase-92 base commit>..<Phase-92 head>` for the rest, enumerated from the Phase 92 plan commits (`git log --format=%H <base>..HEAD` then `git diff --name-only`), never from commit-message grep. Review focus for the 91-08 hunk: exactly one `Origin: null` (list equality, so two Origin headers still fall to `_origin_matches`), the `Sec-Fetch-Site` single-value rule, and that `Referrer-Policy: no-referrer` is unchanged.
- One round only (R86-STOP-01); record the findings in a new `92-REVIEW.md` (code review overwrites a cited REVIEW.md, memory: do not re-review a file whose finding ids a table cites).

## Common Pitfalls

### Pitfall 1: regen pin goes red after the crash-matrix edit
**What goes wrong:** the D92-02 edit alone makes `test_ems_v2_output_regen.py` fail (shard-3) with `tests/test_run_service_crash_matrix.py: ... is not ...`. **Why:** candidate-path byte comparison; the documented `ADMISSION_CHAIN` mechanism cannot carry a post-69 edit. **How to avoid:** land the regen post-69 step in the same plan, with the ruling heading committed first; verify with `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` (one background run; it is long). **Warning sign:** any `output_problems` line naming the crash matrix.

### Pitfall 2: RED that is not an assertion
`UnicodeEncodeError` out of `drive(...)` or `ImportError` from a helper not yet written reads as RED but proves nothing. Require the RED line to be an `AssertionError` on a returned value (the existing `_red` helpers print `RED <label> AssertionError`).

### Pitfall 3: the `consumed` needle flags `read_consumed_ids`
Do not add the needle without the exact-pair exemption, and do not widen the exemption silently (R90-P2). Run the sweep against all five modules before committing.

### Pitfall 4: bind and AST-composition tests pin `ThreadingHTTPServer`
`test_main_composition...` requires `main` to call the name `ThreadingHTTPServer`, and `test_a_bind_failure_is_coded_and_non_zero` replaces that module attribute. A subclass that `main` calls under a new name breaks both until they are edited in the same commit; a mis-edited bind-failure test would make `main` attempt a real bind.

### Pitfall 5: f-string in a swept module
`TRUNCATED_NOTE` as an f-string is a `JoinedStr`; the boundary sweeps flag names/constants, not f-strings, but run `tests/test_demo6_console_boundary.py` and `test_demo6_console_views.py` after the change.

### Pitfall 6: Phase 92 records trip the planning-record tests
New `.planning` records (RESEARCH, ruling records, `92-DISPOSITION.md`, `92-REVIEW.md`) are read by `tests/test_planning_record_frontmatter.py` (shard-3): `verified:`/`reviewed:` instants must be real and not in the future relative to the commit (memory: closing activates these; the reviewer writes midnight placeholders; set the commit instant). The test_planning tests of the audit file passed 15/15 at the audit.

### Pitfall 7: porcelain count
Baseline 266 (untracked Wave 2D files). Scratch files must live under `C:/temp/v80-p92/` or the session scratchpad, never in the repo or `.pytest-temp`. Compare the full `git status --porcelain | wc -l` after each plan (memory: tracked-only comparison misses executor scratch files).

## Code Examples

### AST-equality inspection (comment-only items)
```bash
# exits 0 when the worktree file differs from HEAD only in comments, docstring-free whitespace and comments
./.venv/Scripts/python.exe -I -c "import ast,subprocess,sys; p=sys.argv[1]; old=subprocess.run(['git','show','HEAD:'+p],capture_output=True,check=True).stdout.decode('utf-8'); new=open(p,encoding='utf-8').read(); strip=lambda t: ast.dump(ast.parse(t)); sys.exit(0 if strip(old)==strip(new) else 1)" src/hayes_verify/demo6_console_server.py
```
`ast.dump` ignores comments but includes docstring constants, so a docstring edit (CR90-IN-04, D92-01 docstrings) needs the variant that blanks docstrings (set `Expr(Constant(str))` bodies to `pass`) before comparing; the planner should write that variant into the plan's verify step and name it.

### Disposition id derivation and comparison (`C:/temp/v80-p92/92-disposition-check.py`)
```python
import re, sys
audit, table = sys.argv[1], sys.argv[2]
text = open(audit, encoding="utf-8").read()
frontmatter = text.split("---", 2)[1]
ruling = frontmatter.split("needs_developer_ruling:")[1].split("nyquist:")[0]
ids = set(re.findall(r"AUD80-\d", ruling))
pattern = re.compile(r"\b((?:CR\d+[A-Z]*\d*|G2I|R7)-(?:(?:WR|IN|CR)-)?)(\d+)((?:\.\.\d+)|(?:/\d+)*)")
for m in pattern.finditer(ruling):
    prefix, first, tail = m.groups()
    numbers = [int(first)]
    if tail.startswith(".."):
        numbers = list(range(int(first), int(tail[2:]) + 1))
    elif tail:
        numbers += [int(x) for x in tail.split("/") if x]
    ids |= {f"{prefix}{n:02d}" for n in numbers}
expected = ids | {"SECTION-E", "RCKEY-02"}
rows = {}
for line in open(table, encoding="utf-8"):
    if line.startswith("|"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows[re.sub(r"[`* ]", "", cells[0])] = line
idlike = re.compile(r"(AUD80-\d|(CR\d+[A-Z]*\d*|G2I|R7)-.*\d|SECTION-E|RCKEY-02)$")
missing = sorted(expected - rows.keys())
extra = sorted(r for r in rows.keys() - expected if idlike.match(r))
counts_ok = "43" in rows.get("SECTION-E", "") and "9" in rows.get("RCKEY-02", "")
print("IDS", len(ids), "MISSING", len(missing), missing, "EXTRA", len(extra), extra, "COUNTS", counts_ok)
sys.exit(0 if not missing and not extra and counts_ok else 1)
```
Verified this session: the derivation half prints exactly 45 ids against the real audit (the `CR90G2` prefix needed `\d*` after the letters; a first draft without it missed CR90G2-IN-02).

### Planted lone-surrogate approval (core level; mirrors `_planted_format_approval`)
```python
approval = records.build_approval(
    approver="Ada" + chr(0xD800),               # record_bytes ASCII-escapes it as \ud800
    approved_at=records.instant_text(datetime.now(UTC)),
    review_id=review["review_id"],
    authorization_id=review["authorization_id"],
)
(ws.reviews / review["review_id"] / console.APPROVAL_FILE_NAME).write_bytes(records.record_bytes(approval))
```

### Crash-matrix entry
```python
TRACKED_SRC_ENTRY_REACH: Final[tuple[tuple[str, str, str, str], ...]] = (
    ("hayes_verify/demo6_console.py", "<module>", "import",
     "from hayes_verify import run_service_entry as entry"),
)
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Empty crash-matrix allowlist | One named reach (demo6 console imports the entry) | 88-02 added the import (8a233fc8b7); D92-02 names it | pin goes green, still fails on any other reach |
| Carry findings indefinitely | Fix, accept by ruling, or note at close | v7.2 C5/C8 pattern, D92-05/08/11 | closes the carry chains |

**Deprecated/outdated:** none relevant.

## Validation Architecture

(`workflow.nyquist_validation` is absent from `.planning/config.json`, so enabled.)

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2, Python 3.12.10, `jsonschema` Draft202012Validator |
| Config file | pinned pytest configuration in `pyproject.toml` (do not touch); `config.json` test_command `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_records.py` (seconds) |
| Full suite command | not run in this phase; touched shards 3, 4, 6 only (D92-12), background |

### Decision -> Test Map
| Decision | Behavior | Test type | Automated command | File exists? |
|----------|----------|-----------|-------------------|--------------|
| D92-01 | `Cs` refused by both checks, no crash | unit + core + server | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo6_console_records.py tests/test_demo6_console_core.py tests/test_demo6_console_server.py -k "surrogate"` (selection allowed for ad-hoc runs; forbidden only in governed shard runs) | Wave 0 (new tests) |
| D92-02 | allowlist has the one entry; load-bearing in memory | AST sweep | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock "tests/test_run_service_crash_matrix.py::test_no_other_tracked_src_module_reaches_entry_or_stores_its_globals" "tests/test_run_service_crash_matrix.py::test_the_entry_reach_allowlist_is_load_bearing"` | node exists, load-bearing is Wave 0 |
| D92-02 (regen) | candidate bytes still equal the frozen tree plus the post-69 row | governance | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_output_regen.py` (long; background) | exists; edit is Wave 0 |
| D92-03 | review round | written record | scoped gsd-code-review with `--files`; `92-REVIEW.md` exists; no Critical open | n/a |
| D92-04 | other run's held result not linked | unit + HTTP | `... tests/test_demo6_console_server.py tests/test_demo6_console_inspection.py -k "held"` | Wave 0 |
| D92-05 | no CHECK91 byte edited | command | `git diff --quiet f89e1bedaa -- .planning/phases/91-human-journey-checkpoint-end-suite/91-REVIEW-CHECK91.md .planning/phases/91-human-journey-checkpoint-end-suite/91-REVIEW-CHECK91-R2.md` exits 0 | ok |
| D92-06 FIX items | per row in the triage table | tests / AST-equality | rows 1-4, 6-15 above | Wave 0 |
| D92-06 ACCEPT | developer ruling | blocking checkpoint | orchestrator's AskUserQuestion; record `R92-S-*` committed alone | n/a |
| D92-07 | G2I-03 cites D89-02 | table row | disposition command | n/a |
| D92-08 | no cited file edited | command | `git diff --quiet f89e1bedaa -- <files named by R7-IN/section-E>` | ok |
| D92-09 | RCKEY-02 rows pinned | behavioural | `... tests/test_demo5_read_model.py -k "rckey02"`; plus `git diff --quiet f89e1bedaa -- src/hayes_verify/demo5_read_model.py src/hayes_verify/demo5_labels.py src/hayes_verify/demo5_report.py` exits 0 | Wave 0 |
| D92-10 | table matches audit ids | command | the disposition check command above, `MISSING 0 EXTRA 0` | table is Wave 0 |
| D92-11 | AUD80-4/5 listed only | table | same command; `git diff` shows no edit to cited records | n/a |
| D92-12 | touched shards re-run | suite | `scripts/suite_precheck.py <sha> 266` then the shard commands for shards 3, 4, 6 (background, keep-awake) | n/a |
| D92-13 | ruling records committed alone | command | `git show --stat --format=%h <commit>` lists exactly one path each | n/a |
| Lint contract | no new lint regression | lint | `./.venv/Scripts/python.exe -m ruff check <each edited file only>` and `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_lint_line_length_regression.py` | ok |

### Sampling Rate
- **Per task commit:** the new/edited test file(s) only, one pytest process at a time, no `--basetemp`, no pipe to `tail` (memory: piped pytest exit code is `tail`'s).
- **Per wave merge:** all `tests/test_demo6_console_*.py` and `tests/test_demo5_read_model.py` (shard-6 files that exist for this phase), in the background if over 600 s.
- **Phase gate:** touched shards 3, 4, 6 green against the FROZEN1 classification, then gsd-verifier, then by-hand close.

### Wave 0 Gaps
- [ ] New tests listed above (surrogate x3, held-result x2 plus mutants, crash-matrix load-bearing, RCKEY-02 pins, per-item FIX tests) in existing files; none requires a new file.
- [ ] `tests/test_ems_v2_output_regen.py` post-69 chain step and its tests (D92-02).
- [ ] `C:/temp/v80-p92/92-disposition-check.py` and `92-DISPOSITION.md`.
- [ ] Ruling record(s) with `### R92-nn` headings committed before the crash-matrix edit.

## Security Domain

`security_enforcement` is absent from config, so included.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V5 Input Validation | yes | `_REFUSED_CATEGORIES` set, `approval_problem` hand check, named tests (D92-01) |
| V7 Error Handling and Logging | yes | no unhandled exception in a handler; one-line `console <status>` log discipline (D92-01 test asserts the page, not a traceback) |
| V13 API / Web Service (CSRF origin) | yes | `post_origin_allowed` same-origin rule, reviewed under D92-03 |
| V2/V3/V6 | no new surface | token and cookie logic untouched |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation (name the check) |
|---------|--------|--------------------------------------|
| Planted approval with a lone surrogate crashes the Authorization page | Denial of service | `test_a_planted_lone_surrogate_approval_is_refused_not_a_dropped_connection` (new, D92-01) |
| Planted approval with Cc/Cf approver | Tampering | existing `test_a_planted_approval_with_a_format_character_is_refused_by_the_start` |
| Cross-site form POST with `Origin: null` | Spoofing/CSRF | `test_a_null_origin_without_one_same_origin_fetch_site_is_refused` (:1433) and `test_the_same_origin_rule_is_load_bearing` (:1341) exist; D92-03 review |
| Local socket hijack via `SO_REUSEADDR` (Windows) | Spoofing | CR89-IN-05 class-attribute test (new) if FIXed; else `accept` with rationale in the sitting record |
| Interrupted run leaves a half-run store | Tampering/Repudiation | CR89-IN-06 class-attribute and in-memory `main` tests if FIXed |
| Console reach into retained set/ledger | Information disclosure | `test_console_core_never_names_the_forbidden_reach` (strengthened by CR90-IN-01) |

Per CLAUDE.md, every `mitigate` row in a plan's threat model must name one of those tests (or a command) and a task in the same plan must create it; D92-03's review and the D92-06 sitting are `checkpoint:human-verify`-class gates and may never be satisfied by agent text.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | A post-69 chain step added to `admitted_tree_problems` will satisfy the regen tests without further changes (not executed; I did not edit or run an edited tree) | Pinned files | The plan under-sizes D92-02; run `test_ems_v2_output_regen.py` early in that plan |
| A2 | Exit code for Ctrl-C: whether to change it, and to what | CR89-IN-06 | developer preference; sitting question |
| A3 | Whole-tree key-deletion sweep for the RCKEY-02 "new site" leg will classify cleanly (only rows 1-8 were probed) | D92-09 | the pinned set must be measured in the plan's first task |
| A4 | The developer's D92-02 selection covers the extra regen-governance edit | Pinned files | may need a sitting question |
| A5 | Touched-shard set {3,4,6} is complete (derived from file-to-shard map, not from a dependency trace of src into every test) | D92-12 | if a plan touches an extra src module, add its readers' shards |

## Open Questions

1. **Does D92-02 authorise the regen-governance edit?** The crash-matrix edit alone breaks `test_ems_v2_output_regen.py`; the fix is a post-69 chain step plus an `R92-02` heading. Recommendation: put it to the developer in the D92-06 sitting as an explicit question, alongside quoting the D92-02 selection in the ruling record. If declined, the alternative is to keep the node red (the CONTEXT's declined option), so the question is real.
2. **CR90-IN-01 exemption of `read_consumed_ids`** (widens R90-P2): ask in the sitting; fallback ACCEPT for that item.
3. **CR89-IN-06 exit code after Ctrl-C** (unchanged vs non-zero, and which value): ask in the sitting; default recommendation is to fix threading/bind and leave the exit code, disclosed.
4. **D91-16 / walk provenance:** after Phase 92 the console src differs from the walked commit `d3507359ea` (D91-16 held only up to FROZEN1 `641da05b57`). The v8.0 close note should say so; no record is edited by Phase 92 (D92-11 pattern).
5. **Row 9 of RCKEY-02 overstates the behaviour** (only `evaluator_output` and `cited_records` escape uncoded when wrong-typed). Disclose in the table; do not alter the Phase 87 records.

## Sources

### Primary (HIGH confidence, all this tree at HEAD f89e1bedaa)
- `src/hayes_verify/demo6_console_records.py`, `demo6_console.py`, `demo6_console_server.py`, `demo6_console_pages.py`, `demo6_console_views.py`, `demo5_read_model.py`, `demo5_labels.py`, `demo5_report.py` (read at the cited lines).
- `tests/test_run_service_crash_matrix.py` (:8849-8963), `tests/test_ems_v2_output_regen.py` (:150-215, :1296-1513, :2357-2420, :2903-2960), `tests/test_demo6_console_*.py`, `tests/test_demo5_read_model.py`, `tests/test_suite_shard_partition.py`, `tests/suite_shards.json`.
- `.planning/v8.0-MILESTONE-AUDIT.md`, `92-CONTEXT.md`, `92-DISCUSSION-LOG.md`, `91-REVIEW.md`, `90-REVIEW.md`, `90-REVIEW-GAPS2.md`, `89-REVIEW.md`, `89-REVIEW-GAPS.md`, `87-RESEARCH.md`, `87-01-SUMMARY.md`, `91-RUN-RECORD.md`, `91-CLASS-END.txt`, `91-RUN-RULINGS.md`, `91-CONTEXT.md`, `86-CONTEXT.md`, `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, `C:/temp/v80-p91/run/91-commands.txt`.
- Measured with `./.venv/Scripts/python.exe -I` scratch scripts in the session scratchpad: `needles.py`, `reach.py`, `cand.py`, `floor.py`, `subs.py`, `probe87.py`, `ids.py`; stdlib attributes (`HTTPServer.allow_reuse_address == 1`, `ThreadingHTTPServer.daemon_threads is True`, `ThreadingMixIn.block_on_close is True`) read from the venv's Python 3.12.10.
- `git show 15f80457d7`, `git show --stat 8253976e0e`.

### Secondary / Tertiary
None used. No web search was needed; no library documentation was consulted (stdlib only, read from the venv).

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH (no new packages).
- Architecture / file targets: HIGH (read and measured).
- Pitfalls: HIGH for the regen, positional-argument and needle findings (each reproduced or read in code); MEDIUM for the CR89-IN-06 runtime behaviour (stdlib semantics read, not exercised, because no bind is allowed).

**Research date:** 2026-12-19
**Valid until:** until the next commit touching the listed files (line numbers are as at f89e1bedaa).
