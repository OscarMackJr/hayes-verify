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

## Task 3 — 13-VALIDATION.md reconciliation record

Task 3 (`.planning/phases/13-governance-coverage/13-09-PLAN.md`) reconciled
`.planning/phases/13-governance-coverage/13-VALIDATION.md`'s Per-Task Verification Map against the
nine plans that actually executed. This section records the specific checks Task 3's acceptance
criteria require. No content above this heading was touched by Task 3; Tasks 1 and 2 remain exactly
as recorded above, under their own already-adjudicated checkpoint ruling.

### Plan/Wave cross-check (Python, against the nine `13-0N-PLAN.md` frontmatter blocks)

```
plan_wave map: {'13-01': 1, '13-02': 2, '13-03': 3, '13-04': 4, '13-05': 5, '13-06': 6, '13-07': 7, '13-08': 8, '13-09': 9}
('13-01 Task 1', '13-01', '1')
('13-02 Task 1', '13-02', '2')
('13-02 Task 1', '13-02', '2')
('13-04 Task 2', '13-04', '4')
('13-04 Task 1', '13-04', '4')
('13-06 Task 1', '13-06', '6')
('13-06 Task 2', '13-06', '6')
('13-06 Task 1', '13-06', '6')
('13-08 Task 1', '13-08', '8')
('13-08 Task 1', '13-08', '8')
('13-09 Task 2', '13-09', '9')
('13-07 Task 2 (manual only — no fixture shipped; see 13-08 Task 1)', '13-07', '7')
('13-09 Task 1', '13-09', '9')
CROSS-CHECK OK: every row's Plan exists on disk and Wave matches frontmatter
```

Every row's `Plan` cell names a plan directory that exists on disk, and every row's `Wave` cell
equals that plan's own `wave:` frontmatter value. Four of the original table's five indicative
wave numbers (1-5, written at validation-authoring time before the phase decomposed into nine
sequential waves) needed correcting: GOV-02's two rows moved from the indicative `3` to the real
`4` (plan `13-04`); GOV-03's three rows moved from the indicative `4` to the real `6` (plan `13-06`,
since plan `13-05` only filled frontmatter and plan `13-06` is where the disclosure/derivation rows'
own work landed); and GOV-04's five rows, indicatively all `5`, split across the real `7`
(plan `13-07`), `8` (plan `13-08`), and `9` (plan `13-09`) — GOV-04 alone spans three plans, so a
single indicative wave number could never have been right for all five of its rows.

### `nyquist_compliant: false` — justified

**Left `false`, not set to `true`.** The Per-Task Verification Map row whose Secure Behavior reads
*"The Phase 13 documents do not re-present a closed judgement (D4-15, D5-13, D7-02 stay terminal)"*
names a Test Type of *"fixture (copy-and-scope re-presentation sweep + three-leg non-vacuity
control)"*. No such fixture exists: `tests/test_governance_coverage_certification_recommendation.py`
carries eight `test_*` functions (verified by
`grep -c "^def test_" tests/test_governance_coverage_certification_recommendation.py` → `8`, and by
listing every one of the eight names — the marker gate, the bound-command gate and its
non-vacuity/malformed-document controls, the seven-control classifier, the checkpoint-plan detector
and its prose-mention control, and the anti-fabrication sweep and its own control), and none of
them sweeps for a re-presented closed judgement. `13-08-SUMMARY.md`'s own `key-decisions` record the
choice explicitly: *"No Phase-13-scoped closed-judgement re-presentation sweep shipped — Phase 13
has no third-party closed judgement of its own that its own document could accidentally represent;
D4-15/D5-13/D7-02 stay Phase 9's own gate's concern and CERT-03 is not a prior closed judgement but
the live question plan 13-09 puts."* That is a real, disclosed, reasoned decision — but it is a
decision not to build the fixture the validation contract's own Test Type column calls for, and
CLAUDE.md's threat-model rule is explicit that a row asserting a control with no named enforcing
check is not a mitigation, however sound the reasoning behind not building one. The row's `Status`
is therefore set `❌ red` in `13-VALIDATION.md`, a Manual-Only row now names the same behavior with
plan `13-08`'s own disclosed rationale, and `nyquist_compliant` stays `false` because of this one
row — every other row measured genuinely `✅ green`.

**A secondary, non-blocking discrepancy is also recorded here rather than smoothed over.** The
GOV-03 row reading *"The seven files where frontmatter now contradicts the body's 'contributes to'
disclaimer are disclosed per file"* names seven as a candidate count from validation-authoring
time (the seven Phase 7 SUMMARYs plan `13-05` Task 1 was scoped to touch). The measured count of
those seven that actually carry the disclaimer text is five (`07-04`, `07-05`, `07-06`, `07-07`,
`07-08` — confirmed independently by both `13-05-SUMMARY.md` and `13-06-SUMMARY.md`'s own
`grep -l "contributes to"` runs), not seven; `07-01` and `07-09` carry no disclaimer at all and
have no in-file contradiction to reconcile. `13-06-SUMMARY.md`'s `13-COVERAGE-RECORD.md` correctly
reconciles all five that do carry it, and this row's `Status` is set `✅ green` on that basis — the
row's behavior (every file that genuinely carries the contradiction is disclosed) holds; only the
row's own candidate-count language, fixed at validation-authoring time, undercounted which of the
seven candidates would actually need reconciling.

### `wave_0_complete: true` — justified

Wave 0's two named test files both exist and are green:
`tests/test_governance_coverage_phase_seven_security.py` (plan `13-02`, confirmed present and
passing per `13-02-SUMMARY.md` and `13-03-SUMMARY.md`'s own re-run) and
`tests/test_governance_coverage_certification_recommendation.py` (plan `13-08`, confirmed present
and green per `13-08-SUMMARY.md`, including its later §1 re-run). GOV-03's SC3-half derivation also
exists, but not as the tracked script file the Wave 0 checklist originally named: per plan `13-06`'s
own environment invariant 3, a new tracked `scripts/*.py` file would move
`test_lint_line_length_regression.py`'s pinned 137/345/94 ungated-surface figures, so the derivation
was shipped instead as a one-shot `./.venv/Scripts/python.exe -c "..."` invocation recorded verbatim
in `13-COVERAGE-RECORD.md` § Coverage arithmetic (plan `13-06` Task 2) — confirmed present by
`grep -c "v2.0-REQUIREMENTS" .planning/phases/13-governance-coverage/13-COVERAGE-RECORD.md`
returning `2`. `13-VALIDATION.md`'s Wave 0 checklist item for this derivation is corrected in place
to describe the one-shot-invocation shape actually shipped, with the reason. All three Wave 0
dependencies being satisfied — two files present and green, one derivation present as a disclosed
substitute for a script file — is why `wave_0_complete` is set `true`.

### Raw-byte line-ending check on `13-VALIDATION.md`

```
before line count 125
after line count 151
before has CR: False
after has CR: False
changed opcodes: [('replace', 5, 6, 5, 6), ('replace', 55, 68, 55, 68), ('replace', 75, 76, 75, 76),
                  ('replace', 78, 79, 78, 79), ('replace', 82, 84, 82, 87),
                  ('insert', 108, 108, 111, 112), ('replace', 113, 122, 117, 141),
                  ('replace', 123, 124, 142, 150)]
OK - all equal-range lines byte-identical, including line endings (both files pure LF, no CR anywhere)
```

Run in Python against `git show HEAD:<path>` at the pre-Task-3 commit (`3c94e74eb1`), splitting on
`b"\n"`, with `difflib.SequenceMatcher` isolating the changed opcode ranges and asserting every
`equal`-range line list is byte-identical between before and after. The file was pure LF before this
task and is pure LF after it — no CR byte anywhere in either version. The eight changed opcode
ranges correspond exactly to: the `wave_0_complete` frontmatter line; the thirteen table rows;
the three Wave 0 checklist lines; the Manual-Only table's new inserted row; and the Validation
Sign-Off block plus Approval line.

### Contract-cell non-modification check (Python, against `git diff` opcodes)

```
contract-cell violations: []
OK: no Requirement/Secure Behavior/Test Type/Automated Command cell changed
```

For every changed opcode range in the table, the old and new `Requirement`, `Secure Behavior`,
`Test Type` and `Automated Command` cells (columns 4, 6, 7, 8 of the pipe-delimited row) were
compared pairwise and found identical in every row. Only `Task ID`, `Plan`, `Wave`, `Threat Ref` and
`Status` were written by this task, per `CLAUDE.md`'s prohibition on rewriting contract text.

### `gsd-sdk` state/phase command re-read check

**No `gsd-sdk` state or phase command was run during Task 3.** This task's only file write was a
direct, targeted Python edit to `13-VALIDATION.md`, staged and committed by explicit path
(`git add .planning/phases/13-governance-coverage/13-VALIDATION.md`). `.planning/STATE.md` and
`.planning/ROADMAP.md` were not touched by this task and this check is therefore vacuously satisfied
— there is no SDK-written value to distrust because no SDK call was made.

### Commit

- `46d2b241e7` — `docs(13-09): reconcile 13-VALIDATION.md against the nine plans that executed`
  (Task 3, staged by explicit path; `git diff --diff-filter=D --name-only HEAD~1 HEAD` empty — no
  file deleted).
