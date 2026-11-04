# Phase 48: Entry Seal Path - Context

**Gathered:** 2026-11-04
**Status:** Ready for planning

<domain>
## Phase Boundary

The run entry's seal path (`src/hayes_verify/run_service_entry.py`), fixed in one change at the shared
pre-publish point of `_run_opened` and on the resume path (`_existing_run` / `_verified_rebuild`), with
the crash-matrix seal call-site pin changed once (HSEAL-07). Items: CR45-W2 (HSEAL-01), CR43-08
(HSEAL-02), CR43-07 (HSEAL-03), WR44-03 (HSEAL-04), T-44-136 (HSEAL-05), W1 (HSEAL-06), and CR43-09
(assigned here by Phase 47 as an agent reading). Fixture-only; no run.

</domain>

<decisions>
## Implementation Decisions

All answers below were given by the developer through the orchestrator's own `AskUserQuestion` in the
main session on 2026-11-04, in two calls (verbatim in `48-DISCUSSION-LOG.md`). An option marked
"(Recommended)" was the orchestrator's recommendation; selecting it is the developer's ruling. The
orchestrator re-read the cited code at HEAD a066f886d8 before asking (`run_service_entry.py:179-185`,
`:700-745`, `:1101-1157`, `:1498-1585`, `:1586-1602`, `:1928-1964`).

**Start ruling Q8 applies throughout:** a ruled option authorizes only the codes, counts and assertions
it names; any other code, count or assertion change is a developer stop.

### Pre-publish point of `_run_opened`
- **D48-01 (CR45-W2, HSEAL-01):** "Raise in the inner try (Recommended)". After `_acquire_document`, the
  retained-binding problem (`_retained_package_problem`) raises `retained.RetainedSetRefusedError`
  inside the existing inner `try`, as `_retained_target_problem` already does at `:1505-1508`, so it
  routes to the existing `SVC_FIXTURE_ASSEMBLY_REFUSED` seal site. **No new seal site and no new
  code.** `_seal`'s D45-03 check (`:717-723`) stays as a backstop; its docstring's "designed residue"
  sentence is corrected to match. Accepted cost: under a concurrent tree change the R43-26
  bound-files reason wins over the binding reason.
- **D48-02 (CR43-08, HSEAL-02):** "Before publish, existing code (Recommended)". At the same
  pre-publish point, a package whose `bindings.fixture_corpus_sha256` differs from
  `_expected_package_corpus(manifest, retained_set_directory)` seals FAILED
  `SVC_FIXTURE_ASSEMBLY_REFUSED` through the existing site, mirroring the resume check at
  `:1140-1146`. **No new code.** (B12's T-43-34 moves with this; the Phase 51 packet reports its
  new state.)

### Handler and `main` (CR43-07, HSEAL-03)
- **D48-03:** "Both, new code + exit (Recommended)".
  - Half 1: each terminal record is built before any publish and outside the broad
    `except Exception` (`:1573`), so a coded FAILED cause is never re-coded
    `SVC_RUN_RAISED_UNEXPECTEDLY`.
  - Half 2: `main` gains a guard so that a second failure inside the handler prints exactly one JSON
    envelope with **one new fixed reason code and one new exit**, never a traceback (D43-17).
  - **Authorized by name under Q8:** exactly one new envelope reason code, exactly one new exit
    constant (the ruled exit table grows 7 -> 8), and the handler-count pin `{"exception": 2}` -> 3.
    The planner chooses the code's spelling and the exit's number (not 0, 30-35) and states them;
    nothing else in the exit table changes. Any further code, exit or count change is a stop.
- **D48-04 (T-44-136, HSEAL-05):** "Make it unreachable (Recommended)". With D48-03 half 1, no fault
  after publish can reach RAISED; the existing T5 / 44-24 test becomes a regression guard showing the
  residue is unreachable. (B12's T-43-89 moves with CR43-07; the packet reports it.)

### Resume path (WR44-03, HSEAL-04)
- **D48-05:** "Unbound inputs refuse, run stays open (Recommended)". `_verified_rebuild` (and its
  caller in `_existing_run`) distinguishes **"the supplied inputs do not bind to the manifest"**
  (a missing or wrong `--fixture-dir`, a different corpus, bound-file drift, a retained set that does
  not match) from **"a manifest-bound rebuild differs"**. The unbound case returns a refusal envelope
  (exit 33 or 35, whichever the existing table assigns to the condition) and leaves the consumed run
  unsealed for a later invocation; only a bound rebuild that differs seals FAILED
  `SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION`. The crash-matrix `verify_failed` rows and at most the
  `_existing_run` seal list change, inside the single HSEAL-07 pin edit. **The option names no new
  code:** the refusal envelope must use an existing reason code; if none fits, that is a developer
  stop (Q8). D44-14's text and the code must agree afterwards (roadmap criterion 3), with a named test
  per verify-failure cause.

### Library contract (W1, HSEAL-06)
- **D48-06:** "Union with a fresh read (Recommended)". `run()` keeps its `consumed_ids` parameter and
  also reads the ledger (`store.read_consumed_ids`), using the union. No caller changes. One ledger
  read is added to the crash-matrix boundaries (authorized). A named test passes a stale set and shows
  a spent authorization is journaled, not opened. A ledger read refusal behaves as `main`'s does
  (`:1934-1938`).

### Docstring (CR43-09)
- **D48-07:** "Docstring names the read (Recommended)". The module docstring's list (`:5-8`) names the
  retained index read (`retained.INDEX_NAME`, `:420`), and a test pins the list: it fails if the module
  reads a file the docstring does not name.

### Test scope
- **D48-08:** "Run-service files + crash matrix (Recommended)". The phase gate is one background run
  of every `tests/test_run_service_*.py` (crash matrix included) plus `tests/test_v6_closing_packet.py`
  and `tests/test_v6_closing_gate.py`. The governed six-shard suite waits for Phase 51.

### Claude's Discretion
- Plan split and waves; the new code's spelling and exit number under D48-03; whether D48-01 and D48-02
  share one helper; the exact test names. Every plan names its permitted paths
  (`.planning/v6.1-DISPATCH-RULE.md`).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and contract
- `.planning/v6.1-MILESTONE-START-RULINGS.md` — Q7 (permitted paths), Q8 (what a ruled fork
  authorizes), Q9.
- `.planning/v6.1-DISPATCH-RULE.md` — the v6.1 dispatch rule (Phase 47).
- `.planning/ROADMAP.md` § Phase 48 — five success criteria; `.planning/REQUIREMENTS.md` HSEAL-01..07.
- `.planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md` — CR43-08 and
  CR43-09 owned here; T-43-34 and T-43-89 (B12) move with D48-02/D48-03.
- `CLAUDE.md` — threat-model rule, environment invariants, § Scope.

### Source records of the items
- `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md` § DEBT_CR45_W2,
  § DEBT_CR43_07, § DEBT_T44_136, § DEBT_ALL.
- `.planning/phases/44-idempotency-single-use-resume-crash-matrix/44-RULINGS-REVIEW.md` R44-29
  (WR44-03), R44-13; `44-CONTEXT.md` D44-14; `44-24-SUMMARY.md` (T5).
- `.planning/v6.0-MILESTONE-AUDIT.md` § 6 W1.
- The debt scoping table (session scratchpad `scope61-table.md`, design input only; P1-P8 pinned
  surfaces).

### Code
- `src/hayes_verify/run_service_entry.py` — `_seal` `:695-745`, `_verified_rebuild` `:1101-1157`,
  `_existing_run`, `_run_opened` `:1498-1585`, `run` `:1587`, `main` `:1894-1964`, exit table
  `:179-185`.
- `src/hayes_verify/run_service_retained.py:159` — `RetainedSetRefusedError` subclasses
  `FixtureRunRefusedError`.
- `tests/test_run_service_crash_matrix.py` — `EXPECTED_SEAL_CALL_SITES` / `SEAL_CALL_SITE_SOURCES`
  (around `:4405-4441`), boundary rows, T5.
- `tests/test_run_service_pins.py` — the 45 certified files (must stay byte-unchanged).

</canonical_refs>

<code_context>
## Existing Code Insights

### Established Patterns
- Every seal goes through `globals()["_seal"](...)`; the crash matrix pins each call site by ordinal
  and source text, so seal-site edits are counted. HSEAL-07: one pin edit for the phase.
- Refusals inside the inner `try` raise `FixtureRunRefusedError` subclasses and reach the existing
  `SVC_FIXTURE_ASSEMBLY_REFUSED` site; `StoreRefusedError` always propagates.
- Ruled behaviour changes need a load-bearing leg per changed rule (in-memory
  `test_<rule>_is_load_bearing` is the accepted form, not an on-disk disarm).

### Integration Points
- New exit / code (D48-03) reach `exit_code_of`, the envelope schema if it enumerates codes, and any
  test that pins the exit table or code sets; grep before planning (Q8 stop on anything unnamed).

</code_context>

<specifics>
## Specific Ideas

- Under start ruling Q7 every plan names its exact permitted `src/`, `schemas/` and `tests/` paths.
- Rehearse each plan's end state in memory before editing (Phase 47 caught a self-test that would
  have gone 4/5); measure crash-matrix row counts before and after.
- Never stage CLAUDE.md or `tests/demo3_run_request_draft.py`; porcelain baseline 268.

</specifics>

<deferred>
## Deferred Ideas

- CR45R2-I2 (B21), B15 (GC43-IN-05/07) and CR45-I3 — owned by Phase 49 or the 51 gate per
  `47-DEBT-DISPOSITION.md`; not in this phase.

</deferred>

---

*Phase: 48-entry-seal-path*
*Context gathered: 2026-11-04*
