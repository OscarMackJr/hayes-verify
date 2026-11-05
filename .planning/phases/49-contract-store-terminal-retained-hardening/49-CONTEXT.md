# Phase 49: Contract, Store, Terminal & Retained Hardening - Context

**Gathered:** 2026-11-04
**Status:** Ready for planning

<domain>
## Phase Boundary

Item-by-item hardening of the request contract (`run_service_request.py`, `run_service_lifecycle.py`),
the run store (`run_service_store.py`), the terminal seal cross-check (`run_service_terminal.py`) and
the retained module (`run_service_retained.py`, with the entry's retained seams), plus the Phase 43
test self-evidence items. 32 carried items: WR41-02 (HCON-01); IN41-01/02/03/04/06/07 (HCON-02;
IN41-05 belongs to Phase 50); T-43-64 (HSTO-01); R2-IN42-02 and W2 (HSTO-02); T-43-63 / GC43-IN-06
(HTRM-01); CR43-10, GC43-IN-05/07, GC43B-IN-01/02, GC43C-IN-01..03, GC43D-IN-01..04 (HTRM-02); T-45-62
(HRET-01); CR45R3-W1 (HRET-02); CR45-I1..I5, CR45R3-I1/I2 (HRET-03). Fixture-only, with no run. The
certified demo3 code and the transport stay byte-unchanged.

</domain>

<decisions>
## Implementation Decisions

The developer gave every answer below through the orchestrator's own `AskUserQuestion` in the main
session on 2026-11-04, in four calls; each is quoted verbatim in `49-DISCUSSION-LOG.md`. An option
marked "(Recommended)" was the orchestrator's recommendation, and selecting it is the developer's
ruling. Before asking, the orchestrator re-read the cited code at HEAD bb268b7457.

**Start ruling Q8 applies throughout.** A ruled option authorizes only the codes, counts and
assertions it names. Any other change to a code, count or assertion is a developer stop.

### Request contract
- **D49-01 (WR41-02, HCON-01):** "Reject .git, keep case (Recommended)".
  - `TARGET_REPOSITORY_PATTERN` (`run_service_request.py:53-55`) and the target pattern in all three
    schemas (`run_service_request`, `run_service_authorization` scope, `run_service_manifest`) reject a
    trailing `.git`. The refusal is the existing stage-1 target refusal, and **no new code** is added.
  - Case stays byte-exact. This is recorded as an `accept` threat row whose rationale is the exact
    scope match plus the single-use ledger. Its name must cite the tests that show a case-variant
    request fails the scope match, and that a second run under one authorization is refused.
  - Fixture run ids are measured and recorded **before** the change and again after it (SC1). They
    are expected not to move. If any pinned `SVC-` id moves, that is a developer stop. The pins sit
    in 7 test files: consumption, crash_matrix, identity, ledger, replay, resume and single_use.
  - Named tests drive the case and `.git` variants through `identity_of`, the scope check and each
    schema's pattern.
- **D49-02 (IN41-01/02/03/04/06/07, HCON-02):** "Fix 03, document rest (Recommended)".
  - IN41-03: `is_legal` returns False for non-str states, with a named test. This is the only
    behaviour change.
  - IN41-01: the clause at `:198` is kept, with a belt-and-braces comment.
  - IN41-02: the module docstring says the refusal chains late-bind through `globals()` by design,
    to support the in-memory disarm legs.
  - IN41-04: the `derive_state` docstring says RECEIVED is implicit and never an entered state.
  - IN41-06: the agreement test states that its scope is JSON-native values only.
  - IN41-07: the docstring says `run_id_for` / `request_digest` mint ids for stage-2-refused requests.
  - No code changes and no id moves.

### Store
- **D49-03 (T-43-64, HSTO-01):** "STORE_RECORD_EXISTS (Recommended)".
  - For `package.json` only, `_publish_run_file` (`run_service_store.py:639`, reached through
    `publish_package` at `:653`) refuses with the existing `STORE_RECORD_EXISTS` when `terminal.json`
    is present. **No new code.**
  - The residual race between the check and `_publish_exclusive` is stated in the docstring and in a
    threat row. That row either names its check or carries `accept`.
  - A named test publishes a package into a terminal run and asserts the refusal.
  - The store line pins at `:167/200/317` must not move, since all the edits are below them.
- **D49-04 (R2-IN42-02, HSTO-02):** "Non-file is NOT_INTACT (Recommended)".
  - `_manifest_bytes` (`:451`) returns `STORE_RUN_ABSENT` only when `os.path.lexists` is false. A
    manifest path that exists but is not a file is the existing `STORE_LOG_NOT_INTACT`.
  - `write_manifest`'s `STORE_RECORD_EXISTS` is unchanged.
  - Named tests plant a directory at `manifest.json` and assert the code each reader returns.
  - Any existing test that pins `STORE_RUN_ABSENT` for that plant (for example
    `test_run_service_store_sealed.py:269`, which plants an *absent* manifest) must be checked. A
    pinned assertion that changes beyond the non-file case is a stop.
- **D49-05 (W2, HSTO-02):** "Document as read API (Recommended)". The `read_journal` docstring (`:629`)
  says it is the operator and test read side, with no service consumer by design. A named test
  round-trips a journaled refusal through it. No behaviour change.

### Terminal
- **D49-06 (T-43-63 / GC43-IN-06, HTRM-01):** "New finding code (Recommended)".
  - For SEALED, `seal_problems` (`run_service_terminal.py:577`) requires
    `sha256(package_bytes) == record["package_sha256"]`. On a mismatch it raises **one new finding
    code, `TERMINAL_PACKAGE_CONTENT_MISMATCH`**, placed in `SEAL_FINDING_CODES` directly after
    `TERMINAL_PACKAGE_PRESENCE_MISMATCH`. The tuple goes from 13 to 14.
  - **Authorized by name under Q8:** exactly that one code, the count change 13 -> 14, and whatever
    `tests/v6_closing_packet.py` / `tests/test_v6_closing_packet.py` need in order to follow it.
    Anything else is a stop.
  - The module docstring's "only presence" sentence (`:32-34`) and the `seal_problems` docstring are
    corrected.
  - A named test swaps a SEALED run's package bytes and asserts the new finding. A load-bearing leg
    goes with it.
- **D49-07 (CR43-10, GC43-IN-05, GC43-IN-07, HTRM-02):** "Fix CR43-10, document 05/07 (Recommended)".
  - CR43-10: `_row_value_ok` (`:384`) requires an unresolved condition's `control_id` to equal its
    row's. A mismatch gives the existing malformed finding. `HAND_STRICTER` in
    `tests/test_run_service_terminal.py:402` gains **exactly one label**, with a labelled mutation.
  - GC43-IN-05: the docstring states the precedence of the applicability copy over the store's root
    check. Exits are unchanged.
  - GC43-IN-07: the R43-18 bullet states the two-code split and that DIGEST_MISMATCH also covers an
    absent or unreadable file.
  - No exit or code changes.
- **D49-08 (GC43B-IN-01/02, GC43C-IN-01..03, GC43D-IN-01..04):** "Additive fixes, B-02 replaced
  (Recommended)".
  - B-01: the location gate in `tests/test_run_service_entry_gates.py` also scans `ast.ImportFrom`
    aliases and `getattr` / `__import__` calls with string arguments, and its docstring is qualified
    "by name". **A new hit at HEAD is a developer stop.**
  - B-02: the self-referential `setitem` leg is removed. It is the only removed assertion, and it
    is authorized. It is replaced by a plant matrix over all eight pinned modules.
  - C-01: the three added plants (non-dict binding, non-str sha256, an emptied
    `PINNED_BOUND_FILE_SHA256S`), each asserting False.
  - C-02: the T-43-88 correction is recorded in a Phase 49 record, and the historical `43-13-PLAN.md`
    is not edited.
  - C-03: the description is corrected in the leg's comment or docstring.
  - D-01: leg 6 asserts that demo3 refused, using a counter.
  - D-02: leg 6 iterates over all residuals.
  - D-03: the test also asserts `entry._bound_files_unchanged`.
  - D-04: the docstring gains one sentence naming T-43-95 and legs 5-6.
  - HTST-04 in Phase 50 overlaps these items. Phase 49 owns them (47-DEBT-DISPOSITION owner reading
    3).

### Retained
- **D49-09 (T-45-62, HRET-01):** "RETAINED_SET_UNREADABLE (Recommended)".
  - A provenance record's `method` must be the str `"GET"` exactly. It is checked beside the
    status/error predicate (`run_service_retained.py:502`). A failure is the existing
    `RETAINED_SET_UNREADABLE`, and **no new code** is added.
  - Named tests plant `"POST"`, `"get"` and a non-string, each refused, with a named load-bearing
    leg, while the recorded GET corpus still verifies.
- **D49-10 (CR45R3-W1, HRET-02):** "ASCII allowlist, case kept (Recommended)".
  - In a fixture-only run, a fixture `source` is refused with the existing
    `RETAINED_OUTER_RECORD_ABSENT`, through the existing alias path (`_stage_two_arguments`,
    `run_service_entry.py:379-383`), when either:
    - it does not match `fixture:[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*`, or
    - any of its segments equals `retained` once lowercased and stripped of `.`, `_` and `-`.
  - **No new code.** Case is kept because measured fixture sources include `README.md`, `CODEOWNERS`
    and `.github/...`, which the reviewer's lowercase-only allowlist would refuse.
  - The `_source_names_retained` / `carries_retained_alias` docstrings describe exactly what the tests
    prove.
  - Named tests drive the eight CR45R3-W1 spellings. Every existing fixture source is measured as
    passing before the change, and the 45-file pin test and the transport sha pin still pass.
  - `demo3_fixture_run.source_slot_problems` is not touched.
- **D49-11 (CR45-I1..I5, CR45R3-I1/I2, HRET-03):** "Fix with existing codes (Recommended)". Each item
  gets a named test, and **no new code** is added.

  | Item | Fix |
  |---|---|
  | I1 | The docstring says a `\n` is accepted at any position. |
  | I2 | `type(index["schema_version"]) is int and == 1` (`:458`); otherwise `RETAINED_SET_UNREADABLE`. |
  | I3 | A `None` retained directory raises `RetainedSetRefusedError(RETAINED_SET_BINDING_DIFFERS)` in place of the `Path(None)` TypeError (`run_service_entry.py:487` / `:363`). |
  | I4 and R3-I1 | `RecursionError` is added to the retained module's `_READ_ERRORS` (`:149`), giving `RETAINED_SET_UNREADABLE`. |
  | I5 | `required` in `schemas/run_service_manifest.schema.json:167-168` is alphabetised. |
  | R3-I2 | The `replay` docstring says the null-binding rule is "(SEALED and FAILED only)". BLOCKED replay is unchanged. |

### Test scope
- **D49-12:** "Run-service + v6 + demo0 (Recommended)". The phase gate is one background run of:
  - every `tests/test_run_service_*.py`;
  - `tests/test_v6_closing_packet.py` and `tests/test_v6_closing_gate.py`;
  - every `tests/test_demo0_*.py`.

  The governed six-shard suite waits for Phase 51.

### Claude's Discretion
- How the plans are split and waved, the exact test names, and where each docstring sentence goes.
- Which existing malformed finding CR43-10 reports, which must be one already produced by
  `_row_value_ok`'s failure path.
- Whether D49-09 and D49-11's I2 share a helper.
- Every plan names its permitted `src/`, `schemas/` and `tests/` paths (`.planning/v6.1-DISPATCH-RULE.md`).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings and contract
- `.planning/v6.1-MILESTONE-START-RULINGS.md`: Q7 (permitted paths), Q8 (what a ruled fork
  authorizes), Q9.
- `.planning/v6.1-DISPATCH-RULE.md`: the v6.1 dispatch rule.
- `.planning/ROADMAP.md` § Phase 49: the five success criteria. `.planning/REQUIREMENTS.md`:
  HCON-01..02, HSTO-01..02, HTRM-01..02, HRET-01..03.
- `.planning/phases/47-governance-records-debt-closed-by-record/47-DEBT-DISPOSITION.md`: the 26
  DEBT_ALL ids owned by 49, with owner readings 1-4.
- `CLAUDE.md`: the threat-model rule, the environment invariants and § Scope.

### Source records of the items
- `.planning/phases/41-run-request-contract-pure-lifecycle-core/41-REVIEW.md`: WR41-02 (`:142`) and
  IN41-01..07 (`:202-275`). `41-RULINGS-WR.md`: the deferral of WR41-02 to Phase 44, which Phase 44
  never picked up (`.planning/v6.0-MILESTONE-AUDIT.md`).
- `.planning/phases/42-run-store-persistent-lifecycle/42-REVIEW-2.md:281`: R2-IN42-02.
- `.planning/v6.0-MILESTONE-AUDIT.md` § 6: W2.
- `.planning/phases/43-terminal-records-the-run-entry/43-REVIEW.md:339` (CR43-10);
  `43-REVIEW-GAPCLOSURE.md:229-270` (GC43-IN-05/06/07); `-2.md:193-230` (GC43B);
  `-3.md:169-225` (GC43C); `-4.md:82-131` (GC43D); `43-08-PLAN.md` (T-43-63/64 rows).
- `.planning/phases/45-live-entry-on-recorded-responses-closing-re-measurement/45-REVIEW.md:330-372`
  (CR45-I1..I5); `45-REVIEW-3.md:90-175` (CR45R3-W1, I1, I2); `45-RULINGS-EXECUTE.md` R45-07.
- `.planning/phases/46-closing-gate-review-packet-blocking-ruling/46-REVIEW-PACKET.md`:
  § DEBT_T43_63, § DEBT_T43_64, § DEBT_T45_62, § DEBT_ALL.

### Code
- `src/hayes_verify/run_service_request.py`: pattern `:53-55`, `_control_set_matches` `:194-198`,
  refusal chain `:243`, `identity_of` / `request_digest` / `run_id_for` `:277-304`, scope `:356-363`.
- `src/hayes_verify/run_service_lifecycle.py`: `is_legal`, `derive_state`.
- `src/hayes_verify/run_service_store.py`: codes `:77-99`, `_manifest_bytes` `:451`, `read_journal`
  `:629`, `_publish_run_file` `:639`, `publish_package` `:653`. The line pins at `:167/200/317` must
  not move.
- `src/hayes_verify/run_service_terminal.py`: `SEAL_FINDING_CODES` `:212`, `_condition_ok` `:244`,
  `_row_value_ok` `:384`, `seal_problems` `:577`.
- `src/hayes_verify/run_service_retained.py`: `_READ_ERRORS` `:149`, `_source_names_retained` `:327`,
  `_json_of` `:401`, `schema_version` `:458`, the status predicate `:502`, `verify_retained_set`
  `:611`.
- `src/hayes_verify/run_service_entry.py`: the alias refusal `:379-383`, `_replay_retained_matches`
  `:472`, `_stage_two_keywords` `:487`.
- `schemas/run_service_request.schema.json`, `run_service_authorization.schema.json` and
  `run_service_manifest.schema.json`.
- `tests/test_run_service_pins.py` (the 45 certified files) and the transport sha pin.

</canonical_refs>

<code_context>
## Existing Code Insights

### Established Patterns
- Refusal chains dispatch through `globals()`, and ruled behaviour changes need an in-memory
  `test_<rule>_is_load_bearing` leg. On-disk disarm edits are denied by the classifier.
- Retained refusals raise `RetainedSetRefusedError(code, detail)`. In a fixture-only run they route
  to the `SVC_FIXTURE_ASSEMBLY_REFUSED` seal site.
- Store refusals raise `StoreRefusedError(code, detail=run_id)` and always propagate.

### Integration Points
- `SEAL_FINDING_CODES` is read by `tests/v6_closing_packet.py`. Grep for every reader of it before
  planning D49-06.
- Pinned `SVC-` run ids in 7 test files (D49-01) are measured before any edit.
- A new identifier under `src/hayes_verify` that names a spec token can reclassify an AUTH-04
  component. This is why the gate includes `tests/test_demo0_*.py`.

</code_context>

<specifics>
## Specific Ideas

- Pre-register the fixture run-id baseline and the fixture-source allowlist measurement before
  dispatch, so neither is executor-derived.
- Rehearse each plan's end state in memory before editing. Measure the store line pins and the
  `SEAL_FINDING_CODES` readers before and after.
- Never stage CLAUDE.md or `tests/demo3_run_request_draft.py`. The porcelain baseline is 268.

</specifics>

<deferred>
## Deferred Ideas

- IN41-05 (the pin test checks the working tree, never HEAD): Phase 50, HTST-03.
- Applying the null-binding replay rule on BLOCKED (CR45R3-I2's optional half): not chosen.
- Lowercase identity canonicalisation (WR41-02's alternative): not chosen. Case variants stay
  distinct, and an accept row records why.

</deferred>

---

*Phase: 49-contract-store-terminal-retained-hardening*
*Context gathered: 2026-11-04*
