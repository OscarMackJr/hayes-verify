# Phase 48: Entry Seal Path - Discussion Log

> **Audit trail only.** Not consumed by downstream agents. Decisions are in `48-CONTEXT.md`.

**Date:** 2026-11-04
**Phase:** 48-entry-seal-path
**Instruction (verbatim):** "/gsd-discuss-phase 48"
**Relay path:** every question was asked through the orchestrator's own `AskUserQuestion` in the main
session (four questions in one call, then four in a second); no subagent sat between any question and
its answer. The orchestrator re-read the cited code at HEAD a066f886d8 before asking.

---

## Call 1

### CR45-W2
**Question as asked:** CR45-W2: _run_opened publishes package.json (run_service_entry.py:1555) before _seal checks the retained binding (:717-723). A binding refusal therefore leaves a package beside a FAILED record, so the run reads STORE_LOG_NOT_INTACT forever with its authorization spent. How should the check move before publish?

| Option | Description | Selected |
|---|---|---|
| Raise in the inner try (Recommended) | After _acquire_document, raise RetainedSetRefusedError(problem), as _retained_target_problem already does at :1505-1508. It routes to the existing SVC_FIXTURE_ASSEMBLY_REFUSED seal site, so there is no new seal site and no new code. _seal's check stays as a backstop. Cost: under a concurrent tree change, the R43-26 bound-files reason wins. | ✓ |
| New seal site before publish | A separate _seal call for the binding refusal, placed before publish_package. Clearest code, but the crash-matrix seal-site pin changes (_run_opened goes from 8 to 9 sites, with a new source key and a new row block). | |
| Let stand, accept | Keep the behaviour, and record the package-beside-FAILED residue as developer-accepted. | |

**Selection (verbatim):** "Raise in the inner try (Recommended)"

### CR43-08
**Question as asked:** CR43-08: a fresh run seals SEALED without comparing the package's bindings.fixture_corpus_sha256 to the manifest (no check between :1539 and :1563), while the resume path does compare it (:1140-1146). How should the fresh path check it?

| Option | Description | Selected |
|---|---|---|
| Before publish, existing code (Recommended) | At the same pre-publish point as CR45-W2: a corpus that differs from _expected_package_corpus seals FAILED SVC_FIXTURE_ASSEMBLY_REFUSED through the existing site. No new code. | ✓ |
| Before publish, new stop code | The same check, but sealing with a new, dedicated reason code. This is a new code, so the code-set pins change. | |
| Let stand, accept | Keep the fresh path as it is, and record the gap as developer-accepted. | |

**Selection (verbatim):** "Before publish, existing code (Recommended)"

### CR43-07
**Question as asked:** CR43-07 has two halves. (1) The coded FAILED seals and the SEALED seal (:1525-1569) run inside the broad except Exception (:1573), so a terminal_record_for failure inside one is re-coded SVC_RUN_RAISED_UNEXPECTEDLY and the real cause is lost. (2) A second failure inside that handler escapes main (:1928-1960 has no catch-all) with a traceback and no JSON envelope, breaking D43-17. How should it be fixed?

| Option | Description | Selected |
|---|---|---|
| Both, new code + exit (Recommended) | (1) Build each terminal record before any publish, outside the handler. (2) Add a guard in main that prints one envelope with a new fixed code and a new exit. The ruled exit table grows from 7 to 8 exits, and the handler-count pin goes from 2 to 3. Both changes are authorized by name if you pick this. | ✓ |
| Both, reuse an existing exit | The same two fixes, but main's guard reuses an existing exit and code. No new code or exit, but that exit's meaning becomes overloaded. | |
| Half 1 only | Fix the re-coding only, and record half 2 (an escape from main) as developer-accepted. | |

**Selection (verbatim):** "Both, new code + exit (Recommended)"

### T-44-136
**Question as asked:** T-44-136: the RAISED-after-publish residue (a package on disk, then an uncoded failure at the SEALED seal) is reached only by a planted in-memory KeyError; no real fault source exercises it. It depends on the CR43-07 outcome above. How should it close?

| Option | Description | Selected |
|---|---|---|
| Make it unreachable (Recommended) | With CR43-07 half 1, the record is built before publish, so no fault after publish can reach RAISED. The existing T5 test becomes a regression guard showing the residue is unreachable. | ✓ |
| Real-fault test | Keep the path, and add a test that reaches it through a real fault source instead of a planted one. | |
| Accept fault-only reach | Record, by your ruling, that this path is reachable only by fault injection. | |

**Selection (verbatim):** "Make it unreachable (Recommended)"

## Call 2

### WR44-03
**Question as asked:** WR44-03: on a resume, VERIFY_PACKAGE_THEN_SEAL (_verified_rebuild, run_service_entry.py:1101-1157) returns None for any refusal, difference or uncoded error, so the run seals FAILED SVC_RUN_INTERRUPTED_AFTER_CONSUMPTION beside a package that may be valid. Causes include a missing or wrong --fixture-dir, a different corpus, or bound-file drift. Every later duplicate then exits 33 (R44-13). This contradicts D44-14's literal text. Which behaviour should hold?

| Option | Description | Selected |
|---|---|---|
| Unbound inputs refuse, run stays open (Recommended) | Tell 'the supplied inputs don't bind to the manifest' apart from 'a manifest-bound rebuild differs'. Unbound inputs return a refusal envelope (exit 33 or 35) and leave the consumed run unsealed for a later invocation. Only a bound rebuild that differs seals FAILED. The crash-matrix verify_failed rows and possibly one seal site change. | ✓ |
| Seal FAILED, distinct cause | Keep sealing FAILED, but with a new cause code saying the inputs were unbound, so the record says why. The package still sits beside FAILED. | |
| Keep it, amend D44-14 | Keep today's behaviour, and change D44-14's text by your ruling to say this is intended. | |

**Selection (verbatim):** "Unbound inputs refuse, run stays open (Recommended)"

### W1
**Question as asked:** W1: the library run() (:1587) trusts the consumed_ids its caller passes; only main reads the ledger (:1934-1938). A library caller passing a stale set gets an opened run that seals BLOCKED SVC_RESUME_AUTHORIZATION_REFUSED instead of a journal entry. Single use still holds through the exclusive link. How should run() treat consumed_ids?

| Option | Description | Selected |
|---|---|---|
| Union with a fresh read (Recommended) | run() also reads the ledger and takes the union with the caller's set. Additive: no caller changes. It adds one ledger read to the crash-matrix boundaries. | ✓ |
| run() reads it itself | Drop the parameter; run() always reads the ledger. One source of truth, but an API change, so every test caller of run() changes. | |
| Document the contract | No behaviour change: run()'s docstring states that the caller must pass a fresh ledger read, and a test pins today's behaviour. | |

**Selection (verbatim):** "Union with a fresh read (Recommended)"

### CR43-09
**Question as asked:** CR43-09: run_service_entry.py's module docstring (:5-8) lists the only files the entry reads itself, but Phase 45 added a read at :420 (retained.INDEX_NAME in _expected_package_corpus) that the list omits. Phase 47 assigned it here as an agent reading. How should it close?

| Option | Description | Selected |
|---|---|---|
| Docstring names the read (Recommended) | Add the retained index read to the :5-8 list, and pin the list with a test that fails if the module reads a file the docstring does not name. | ✓ |
| Docstring only | Correct the docstring, with no new test. | |
| Move it to Phase 49 | Treat it as retained-module hardening, owned by Phase 49 (HRET-03) instead. | |

**Selection (verbatim):** "Docstring names the read (Recommended)"

### Test scope
**Question as asked:** Phase 48 changes src/ on the entry's seal path. Which tests should its phase gate run? The governed six-shard full suite is already planned for the Phase 51 gate.

| Option | Description | Selected |
|---|---|---|
| Run-service files + crash matrix (Recommended) | Every tests/test_run_service_*.py, including the crash matrix, plus the v6 closing packet and gate tests, as one background run at the phase end. The full six-shard suite waits for Phase 51. | ✓ |
| Also a full six-shard run | In addition, run the governed six-shard suite at the end of Phase 48 (about 5.5 hours, in the background). | |

**Selection (verbatim):** "Run-service files + crash matrix (Recommended)"

---

## Claude's Discretion

- Plan split; the new code's spelling and exit number (D48-03); helper sharing; test names.

## Deferred Ideas

- CR45R2-I2, B15, CR45-I3 stay with their Phase 47 owners.
