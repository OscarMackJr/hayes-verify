# Phase 59: Verify and Vendor - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in 59-CONTEXT.md -- this log preserves the alternatives considered.

**Date:** 2026-11-20
**Phase:** 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record
**Areas discussed:** the terminal paste as EVER-01; which EMS clone the tests read; how the bytes get in; the form of
the verify check

Asked through the orchestrator's own `AskUserQuestion` in the main session. There were two calls: first the area
selection (`multiSelect` true, all four selected), then the four questions in one call (`multiSelect` false). No
subagent sat between any question and its answer. The option marked "(Recommended)" was the orchestrator's
recommendation.

---

## Area selection

**Question as asked:** Phase 59 Verify and Vendor (EGOV-01, EVER-01, EPIN-01). The milestone start rulings Q5, Q6, Q9, Q10 and Q11 already decide what it delivers. Which of these 'how' questions do you want to rule on?

**Selected (verbatim):** "Your terminal paste as EVER-01, Which EMS clone the tests read, How the bytes get in, Verify check form"

## D59-01 -- Paste

**Question as asked:** D59-01: You ran the three EMS verify steps in your own PowerShell in C:\Users\OMack\ems and pasted the terminal text: (a) --validate --at-pin gave PASS, mode AT_PIN, one deferred item PUBLICATION_RECORD_BINDING; (b) --validate at 87a46d147413 gave PASS; (c) the notice builder --validate on the feature branch gave PASS. Q10 said 'your pasted `!` output'. How should the EVER-01 record treat this paste?

| Option | Description | Selected |
|--------|-------------|----------|
| The paste counts, disclose it (Recommended) | The record commits your paste byte for byte from the saved copy, and states that it came from your own terminal in C:\Users\OMack\ems rather than through `!`. You ran it and you supplied it, which is the substance of Q10. The check asserts (a) PASS + AT_PIN + exactly one deferred item, then (b) PASS, then (c) PASS. | ✓ |
| Re-run the steps with `!` | You re-run the three steps with `!` in this session, so their output lands here directly. The paste is set aside. | |

## D59-02 -- EMS clone

**Question as asked:** D59-02: Hayes tests read EMS at ../ems = C:\temp\standars\ems (REPO_ROOT.parent / 'ems'), but your verify steps ran in C:\Users\OMack\ems. The guard stops me checking whether ../ems holds 1544dc19. EPIN-01's test checks the copied file against the EMS clone at the pin. Which clone should that test read?

| Option | Description | Selected |
|--------|-------------|----------|
| ../ems, you fetch the pin (Recommended) | Same as every existing Hayes test. You run `! git -C ../ems fetch origin feature/ems-aa3-archive-applicability-authority`, then `! git -C ../ems cat-file -t 1544dc19ba235d732c832d1651895550ed5a265d`, and it must print 'commit'. That output is recorded. HEAD is not moved: the reader reads objects, and HEAD doesn't matter. | ✓ |
| Point at C:\Users\OMack\ems | The new test reads the clone the steps ran in, through a new path setting. That is a new pattern; every other test uses ../ems. | |

## D59-03 -- Bytes in

**Question as asked:** D59-03: How does the 2.0.3 authority file get into tests/fixtures/ems_v2/ byte-exact? This repo has core.autocrlf false, and no .gitattributes rule covers that path, so committed bytes stay as written.

| Option | Description | Selected |
|--------|-------------|----------|
| You copy it with cmd redirection (Recommended) | First you run `! git -C ../ems ls-tree -r 1544dc19ba235d732c832d1651895550ed5a265d -- registry/` to show the path and blob id. Then `! cmd /c "git -C ..\ems cat-file blob <blob id> > tests\fixtures\ems_v2\<name>"`; cmd writes the raw bytes. I then check that `git hash-object` of the file equals the blob id you showed. No byte passes through model text. | ✓ |
| Paste the contents | You paste the file text and the orchestrator writes it. Line endings and exact bytes can change, so the blob id may not match. | |

## D59-04 -- Check form

**Question as asked:** D59-04: What form should Q10's 'committed check' of the verify record take?

| Option | Description | Selected |
|--------|-------------|----------|
| pytest test, tests/test_ems_v2_* (Recommended) | A tests/test_ems_v2_verify_record.py test reads the committed verify record and asserts the three results and the pin sha, with an in-memory mutant leg for each assertion, armed, disarmed and restored. It sits beside EPIN-01's blob-id tests and runs in each phase's targeted run. | ✓ |
| .py.txt record check | As in v6.3: a committed `59-VERIFY-CHECK.py.txt` in the phase directory, run by hand, with a self-test. It is not part of the pytest runs. | |

**Free-text notes (verbatim):** none on any question.

## Claude's Discretion

- File names inside the permitted paths, and the shape of the pin record. The pin record must say that the v1 chain
  still resolves at 62a8955.
- How the baseline run is split, within the project's pytest rules.

## Deferred Ideas

- Rewiring the v1 run-service chain to 2.0.3 needs a later ruling (Q5).
- The EMS session's other offers feed no v6.4 requirement.
