---
phase: 13-governance-coverage
plan: 09
subsystem: governance
tags: [governance-record, checkpoint, human-verify, cert-03, blocking-gate, validation-contract]

# Dependency graph
requires:
  - phase: 13-08
    provides: >-
      tests/test_governance_coverage_certification_recommendation.py's four-state classifier and
      RULING_HEADING constant, and 13-CERTIFICATION-RECOMMENDATION.md complete with its §1
      full-suite figure
provides:
  - >-
    The Phase 13 CERT-03 checkpoint record, under its own ruling heading, classified by
    tests/test_governance_coverage_certification_recommendation.py into exactly one state
  - >-
    13-VALIDATION.md reconciled against the nine plans that actually executed
affects: []

# Tech tracking
tech-stack:
  added: []
  patterns:
    - "Blocking human checkpoint held inline by the orchestrating session, never dispatched to a
      subagent -- the developer's words cross into the written record without an intermediate
      paraphrase"
    - "Machine-classified checkpoint record: the state is not asserted in prose, it is computed
      from the record's own shape by an independent gate"

key-files:
  created:
    - .planning/phases/13-governance-coverage/13-09-SUMMARY.md
  modified:
    - .planning/phases/13-governance-coverage/13-VALIDATION.md

key-decisions:
  - "The CERT-03 question was genuinely put at a blocking checkpoint on 2026-09-07 and a response
    was given; it is recorded verbatim below and was not paraphrased, summarised, completed, or
    relayed through any subagent"
  - "The response carried a second, volunteered clause authorising durable anchors. That clause is
    outside CERT-03's scope, was not acted on in this phase, and is recorded as a standing
    authorisation for separately-scoped work rather than folded into the ruling"

requirements-completed: [GOV-04]

# Metrics
duration: ~25min
completed: 2026-09-07
---

# Phase 13 Plan 09: CERT-03 re-put at a blocking human checkpoint Summary

**The CERT-03 question was put to the developer at a real blocking checkpoint, held inline in the
orchestrating session, and the response they gave is recorded below verbatim. The classifier
returns `RULED`.**

## Performance

- **Duration:** ~25 min
- **Completed:** 2026-09-07T19:57Z
- **Tasks:** 3 (Task 1 human checkpoint, Tasks 2-3 automated)
- **Files modified:** 2 (1 created, 1 edited)

## Checkpoint — Phase 13 CERT-03 re-put (blocking human ruling on the prepared, non-binding recommendation)

DEVELOPER RESPONSE (VERBATIM):

> accept BLOCKED as v2.0's terminal record — and separately authorize making the two floating anchors durable.

The question in §5 of `13-CERTIFICATION-RECOMMENDATION.md` was presented to the developer in the
orchestrating session on 2026-09-07, together with §1's re-measured figures, §4's statement of what
a response here does and does not settle, and an explicit statement that declining was a complete
and correct outcome carrying no penalty. No default was offered and no preference was recorded on
the developer's behalf. The words quoted above are the developer's own, reproduced unedited and
unabridged, including punctuation.

Classifier state, recorded here alongside the command that produced it:

```
./.venv/Scripts/python.exe -c "import sys,pathlib;sys.path.insert(0,'tests');import test_governance_coverage_certification_recommendation as r;print(r._summary_state(pathlib.Path('.planning/phases/13-governance-coverage/13-09-SUMMARY.md').read_text(encoding='utf-8')))"
RULED
```

**Agent reading, labelled as an agent reading and not attributed to the developer:** the first
clause answers §5's question in the direction of the first of its two named alternatives — that
`BLOCKED` stands as v2.0's terminal portfolio-certification record. The developer did not restate
§5's question or its alternatives in their response, and nothing beyond the words quoted above is
attributed to them. Whether the second clause bears on CERT-03 at all is addressed in its own
section below, where it is also labelled as an agent reading.

**Context a future auditor is entitled to have, recorded because it bears on how these words
should be weighed.** Before ruling, the developer asked this session to explain the decision in
plain terms and to state what the real choice and recommendation were, supplying a constraint not
present in the prepared document: a two-week deadline for a durable working demo, and a preference
not to lose useful work. This session gave a recommendation in reply, and that recommendation
argued for the direction the developer's response then took, in closely similar wording. The
response above is nevertheless the developer's own typed words at the blocking gate, given after
the question and the recommendation were both in front of them. This paragraph is recorded so that
the resemblance between the recommendation's phrasing and the response's phrasing is visible in the
record rather than discoverable only from the session transcript. No part of the response was
drafted, completed, or reconstructed by an agent.

## The separate authorisation, recorded and not executed in this phase

The second clause of the response — `and separately authorize making the two floating anchors
durable` — is recorded here as given.

**Agent reading, labelled as such:** this session reads that clause as a standing authorisation for
work outside CERT-03's scope, not as part of the certification judgement, on the grounds that the
developer's own word for it was `separately`. Nothing was done about it in this phase. Specifically:

- No git ref was created, no anchor was made durable, and no stream's recorded state was altered.
- No live run, evidence acquisition, result persistence, GitHub App use against the target
  repository, workflow dispatch, push, merge, or binding activation occurred.
- The two anchors in question remain, as §1 measured them on 2026-09-07,
  `(reachable_from_ref=False, is_ancestor_of_head=False)`.

The authorisation is therefore live and unconsumed. Acting on it requires its own scoped work with
its own record; this plan's `files_modified` covers this SUMMARY and `13-VALIDATION.md` only, and
widening it to touch refs would have put an unplanned, unreviewed repository mutation inside a
checkpoint-recording plan. That the work is authorised is the developer's statement; that it has
not been done is this record's statement.

## Prior judgements, closed

`D4-15`, `D5-13` and `D7-02` are terminal exactly as recorded, and were not re-presented at this
checkpoint. The scope put to the developer was CERT-03 alone. None of the three was re-opened,
re-ruled, re-verified, or treated as suspect at any point in this phase, and each is cited here
solely to record that it was excluded from the question. `git diff --quiet` confirms
`09-07-SUMMARY.md`, `02-06-SUMMARY.md`, the whole Phase 9 phase directory, and the three prior
checkpoint-classifier copies are byte-identical to their pre-phase state.

## Deviation record

**Task 1 was held inline by the orchestrating session and was never dispatched to `gsd-executor` or
any other subagent, per D13-16.** The reason is mechanical rather than stylistic: the developer's
response exists only in this session's transcript, and any paraphrase introduced in transit is
indistinguishable from an invention. `CLAUDE.md` § "Never re-open a genuinely-performed checkpoint"
records the concrete instance — a genuine developer response was relayed into a subagent's prompt,
appeared nowhere in that agent's own transcript, and was consequently flagged by a subagent monitor
as fabricated. That flag was a false positive, and the mechanism that produced it is exactly what
holding this task inline avoids.

The checkpoint was not auto-approved. `workflow.auto_advance` resolved to `false` for this session
in any case, but the gate is not auto-approvable at any setting, and this is recorded so that the
configured value is not mistaken for the reason.

**Wave 8 defect caught downstream of its own plan.** Plan `13-08` shipped a gate and then tripped it
with its own SUMMARY, which quoted `RULING_HEADING`'s literal value; the gate sweeps every Phase 13
`*-SUMMARY.md` for that literal. It was caught by the orchestrator's post-return spot-check, not by
the plan's own verification, and was fixed in commit `34f7e40126` by amending the document rather
than the gate. Recorded here because this plan's own record is written under that same gate.

## Verification

| Check | Command | Result |
|---|---|---|
| Classifier state is one of the three real states, never `DEFECT` | `python.exe -c "... r._summary_state(...)"` | `RULED` |
| Ruling heading matches the imported constant byte-for-byte | `python.exe -c "... assert r.RULING_HEADING in t"` | pass |
| Heading occurs exactly once | `grep -c "^## Checkpoint — Phase 13 CERT-03 re-put"` | `1` |
| Phase 13 gate green, no skip naming this SUMMARY | `python.exe -m pytest -q -rs -x tests/test_governance_coverage_certification_recommendation.py` | pass, skip gone |
| Phase 9's own gates still green | `python.exe -m pytest -q -x tests/test_portfolio_certification_record.py` | pass |
| No prior checkpoint record or prior copy touched | `git diff --quiet -- .planning/phases/09-.../ .planning/phases/02-.../02-06-SUMMARY.md tests/test_portfolio_certification_record.py tests/test_d8_closure_checkpoint_d4_15.py tests/test_d8_closure_checkpoint_d5_13.py` | exits 0 |
| Closed judgements bounded to one section | Python split on level-two headings | single section |

Exact invocations and their captured output are reproduced in the phase record; each command above
is re-runnable as written under `./.venv/Scripts/python.exe`.
