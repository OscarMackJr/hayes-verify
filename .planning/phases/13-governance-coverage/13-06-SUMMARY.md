---
phase: 13-governance-coverage
plan: 06
subsystem: governance-records
tags: [gov-03, coverage-arithmetic, requirements-completed, d13-11, d13-12, d13-17, disclosure]

# Dependency graph
requires:
  - phase: 13-05
    provides: >-
      The per-file evidence capture (REQ-IDs written, passage rested on, disclaimer verbatim where
      present, empty-field reasons) across all 24 v2.0 SUMMARYs -- this plan's raw material
provides:
  - "`13-COVERAGE-RECORD.md` -- the standalone, citable GOV-03 disclosure: per-file Before/After for
    all 16 files plan 13-05 touched or evaluated, the five D13-17 disclaimer-versus-frontmatter
    reconciliations, the six deliberately-empty files named with what each delivered instead, the
    provides_requirements third-key non-conflict, the plain no-gate-checks-this statement, and the
    named-and-run no-collateral-change proof"
  - "The one-shot coverage-arithmetic derivation: all 14 v2.0 REQ-IDs, read out of
    `v2.0-REQUIREMENTS.md` by regex, appear across the 24-SUMMARY set with none orphaned and none
    undefined -- both difference sets measured empty, non-vacuously"
  - "`REQUIREMENTS.md`'s GOV-03 bullet and `ROADMAP.md`'s Phase 13 SC3 corrected to the real
    `requirements-completed` field spelling, with SC3's non-empty demand replaced by the
    evidence-gated form and its load-bearing all-14/none-orphaned clause left byte-identical"
affects: [13-07, 13-08, 13-09 (GOV-04's plans; do not need this plan's output, but share the phase)]

tech-stack:
  added: []
  patterns:
    - "Raw-byte, binary-mode Python verification of every requirement-document edit against
       `git show HEAD:<path>`, using `difflib.SequenceMatcher` to isolate exactly the changed
       opcode range and assert every 'equal' range is byte-identical -- confirms no unrelated line,
       and no line's terminator (CRLF on ROADMAP.md, LF on REQUIREMENTS.md), silently moved"
    - "Coverage-arithmetic derivation as a one-shot recorded invocation, never a new script file or
       pytest fixture, to avoid moving `test_lint_line_length_regression.py`'s pinned
       137/345/94 ungated-surface figures"

key-files:
  created:
    - .planning/phases/13-governance-coverage/13-COVERAGE-RECORD.md
  modified:
    - .planning/REQUIREMENTS.md
    - .planning/ROADMAP.md

key-decisions:
  - "GOV-03's ROADMAP/REQUIREMENTS checkboxes deliberately NOT ticked by this plan -- no task
    instructs it, and CLAUDE.md's own governing constraint #9 (from this plan's own context) says
    GOV-03 may be marked complete only if a task says so. This plan's own `requirements-completed:
    [GOV-03]` frontmatter field follows the local phase convention (13-01/02/03/04 all name their
    own REQ-ID in this field even before every contributing plan lands), and is a different
    bookkeeping surface than the ROADMAP/REQUIREMENTS checkbox, which was left untouched"
  - "07-03-SUMMARY.md and 07-10-SUMMARY.md are outside 13-05's files_modified and this record's
    Section 2 for the same reason: both were already confirmed byte-identical, their only
    candidate REQ-IDs (ADAPT-01/REF-01) already homed non-empty in 07-02-SUMMARY.md"

requirements-completed: [GOV-03]

# Metrics
duration: ~50min
completed: 2026-09-07
---

# Phase 13 Plan 06: GOV-03's Disclosure Record and Coverage Arithmetic Summary

**`13-COVERAGE-RECORD.md` written as an eight-section standalone disclosure naming every one of 16
touched-or-evaluated v2.0 SUMMARYs, all five D13-17 disclaimer-versus-frontmatter contradictions
reconciled per file, the six genuinely-empty files named with what they delivered instead — and a
one-shot, regex-derived proof that all 14 v2.0 REQ-IDs appear across the 24-SUMMARY set with none
orphaned, closing the disagreement this plan was asked to re-derive rather than transcribe.**

This is GOV-03's second half. Plan `13-05` filled the frontmatter; this plan discloses what was
filled, what was deliberately left empty, and proves — independently, not by quoting `13-05`'s own
claim — that the requirement's load-bearing arithmetic holds.

## Performance

- **Duration:** ~50 min
- **Tasks:** 2
- **Files created:** 1 (`13-COVERAGE-RECORD.md`)
- **Files modified:** 2 (`REQUIREMENTS.md`, `ROADMAP.md`)

## Re-derivation, not transcription

Per the prior-wave context's explicit instruction, both of `13-05`'s headline claims were
independently re-checked rather than copied:

**Claim 1 — the deliberately-empty list.** Re-read directly from `09-02-SUMMARY.md` and
`09-06-SUMMARY.md` (not from `13-05-SUMMARY.md`'s own transcription): `09-02`'s only body-level
`CERT-01` passage states *"CERT-01 is not yet fully discharged; plans 09-03 and 09-04 still owe the
fusion/vocabulary gates..."* — a genuine non-completion. `09-06`'s only `CERT-03` occurrence anywhere
in the file is inside its `tags:` frontmatter list; no body sentence names it. Both confirmed correct
to leave `[]`. The honest list is not softened: `13-COVERAGE-RECORD.md` Section 3 names both, plus
`07-03`/`07-10` (never in `13-05`'s edit scope at all, already homed elsewhere) and `08-01`/`08-02`
(no REQ-ID anywhere in body).

**Claim 2 — all 14 REQ-IDs, none orphaned.** Independently re-run (not trusted from `13-05`'s own
"24 files, all carry the key" statement):

```
./.venv/Scripts/python.exe -c "import re,glob,pathlib; fs=sorted(glob.glob('.planning/phases/07-stream-evidence-readers/07-*-SUMMARY.md')+glob.glob('.planning/phases/08-identity-preservation-non-substitution/08-*-SUMMARY.md')+glob.glob('.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-*-SUMMARY.md')); assert len(fs)==24,len(fs); milestone=pathlib.Path('.planning/milestones/v2.0-REQUIREMENTS.md').read_text(encoding='utf-8'); defined=set(re.findall(r'(?:ADAPT|IDENT|REF|CERT)-0[0-9]', milestone)); assert defined; claimed=set(); [claimed.update(re.findall(r'(?:ADAPT|IDENT|REF|CERT)-0[0-9]', re.search(r'^requirements-completed:\s*(\[.*?\])', re.match(r'^---\n(.*?)\n---\n', pathlib.Path(f).read_text(encoding='utf-8'), re.S).group(1), re.M).group(1))) for f in fs]; assert claimed; orphans=defined-claimed; undefined=claimed-defined; print('defined size', len(defined)); print('claimed size', len(claimed)); print('orphans', sorted(orphans)); print('undefined', sorted(undefined))"
```
→
```
defined size 14
claimed size 14
orphans []
undefined []
```

**Set size (14) read from `v2.0-REQUIREMENTS.md` by regex, never hand-listed** — confirmed by a
separate one-liner before this derivation was written: `sorted(set(re.findall(r'(?:ADAPT|IDENT|REF|CERT)-0[0-9]',
t)))` on the milestone file alone prints exactly `['ADAPT-01', ..., 'REF-03']`, 14 entries. Both
`assert defined`/`assert claimed` guards mean an empty-both-sides false pass could not have produced
this output silently — it would have raised first. This plan's own re-derivation **agrees** with
`13-05`'s claim; the two did not diverge, and that agreement — not a repeated assertion — is what is
recorded.

## Measured facts recorded for the disclosure record's own acceptance criteria

- **Disclaimer-carrying files that received a fill, measured directly against the real files (not
  quoted from `13-05-SUMMARY.md`):** `grep -l "contributes to"` over the 16-file target set returns
  exactly 5 — `07-04`, `07-05`, `07-06`, `07-07`, `07-08` — matching `13-05-SUMMARY.md`'s own
  measured count exactly.
- **`13-05-PLAN.md`'s own `files_modified` count, extracted programmatically:** 16 (not 14 — the
  list includes `09-02-SUMMARY.md`/`09-06-SUMMARY.md`, which plan `13-05` visited and evaluated but
  did not edit). `13-COVERAGE-RECORD.md` Section 2 carries one `### ` entry per file in that list of
  16, confirmed by direct count.
- **`07-VERIFICATION.md` mentions in the record:** 8 (≥ the measured disclaimer-fill count of 5).
- **`provides_requirements` mentions:** 6 (≥ 2 — both `08-06`/`08-07` named, per Section 4).
- **The no-collateral-change proof, re-run against the commit range `4ef5cad225..6cc8dfe253`**
  (the parent of plan `13-05`'s first commit through its last): `git diff -U0` over the three phase
  directories shows 14 added lines, 5 removed lines, every one containing the literal substring
  `requirements-completed`; zero non-matching added/removed lines. Matches `13-05-SUMMARY.md`'s own
  `git diff --stat` figure (14 files, 14 insertions, 5 deletions) exactly.

## Raw-byte line-ending verification, both requirement documents

Run in Python against `git show HEAD:<path>`, split on `b"\n"`, `difflib.SequenceMatcher` isolating
the changed opcode range:

**`.planning/REQUIREMENTS.md`:**
```
changed opcodes: [('replace', 84, 86, 84, 93)]
OK - all equal-range lines byte-identical, including line endings
```
Only the two-line `GOV-03` spelling-and-note block changed (replaced by nine lines: the corrected
spelling plus the appended dated note). Every other line in the file — content and line ending
(this file is pure LF throughout) — confirmed identical to `HEAD`.

**`.planning/ROADMAP.md`:**
```
changed opcodes: [('replace', 315, 317, 315, 319)]
OK - all equal-range lines byte-identical, including line endings (CRLF preserved)
SC3 load-bearing half confirmed present, byte-identical wording
```
Only SC3's first two lines changed (replaced by four lines: the corrected field name plus the
evidence-gated form, citing `13-COVERAGE-RECORD.md`). SC3's third line — *"confirms all 14 v2.0
REQ-IDs (ADAPT/IDENT/REF/CERT) appear across the set with none orphaned."* — sits in the
"equal"-range and is therefore confirmed byte-identical, including its trailing `\r` (this file is
CRLF throughout, the exact hazard CLAUDE.md names and a prior wave already hit once). This is the
mandatory proof that SC3's load-bearing half was not merely left alone in intent, but is provably
unmoved at the byte level.

**A caught-and-fixed self-check, disclosed as a Rule 1 deviation below:** my first draft of the
`REQUIREMENTS.md` dated note literally contained the substring `requirements_completed` (naming the
underscore spelling by writing it out), which would have tripped this plan's own acceptance
criterion requiring `grep -c "requirements_completed" .planning/REQUIREMENTS.md` to return `0`. The
note was rewritten to describe the slip ("the underscore-joined spelling this bullet previously
used") without reproducing the literal substring, and the file was re-verified byte-identical
elsewhere before committing.

## Task Commits

1. **Task 1: Write `13-COVERAGE-RECORD.md`, all eight sections** — `aa142f50a6` (docs)
2. **Task 2: Derive the 14 REQ-IDs, prove none orphaned; correct `REQUIREMENTS.md` and ROADMAP SC3**
   — `4ed74683b9` (fix)

Both `git diff --diff-filter=D --name-only HEAD~1 HEAD` checks after each commit returned empty —
no file was deleted by either commit.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 1 - Bug, self-caught pre-commit] Dated note in `REQUIREMENTS.md` initially reproduced the
literal `requirements_completed` substring it was disclosing as wrong**
- **Found during:** Task 2, immediately after the first edit script ran, before running the
  raw-byte verification.
- **Issue:** the note's first draft wrote `` `requirements_completed` above was a transcription
  slip `` — literally containing the underscore spelling — which would have made
  `grep -c "requirements_completed" .planning/REQUIREMENTS.md` return `1`, failing this plan's own
  acceptance criterion (`returns 0`).
- **Fix:** rewrote the note to describe the slip by reference ("the underscore-joined spelling this
  bullet previously used above") rather than reproducing the literal string, then re-ran the
  raw-byte comparison to confirm no other line moved.
- **Files modified:** `.planning/REQUIREMENTS.md` (already the plan's own intended target; no
  additional file touched).
- **Commit:** folded into `4ed74683b9` (the offending draft was never committed).

**2. [Rule 3 - Blocking issue, tooling choice] Both requirement-document edits and the record's own
creation used Python binary-mode I/O and `git show HEAD:<path>` byte comparison instead of the Edit
tool's own diff-based verification, following `13-05`'s own precedent and this plan's explicit
environment invariant 5.**
- Not a deviation from the plan's text (the plan itself names this exact raw-byte discipline as
  mandatory), recorded here only to confirm it was followed with no exception: neither
  `REQUIREMENTS.md` nor `ROADMAP.md` was edited via the Edit tool's own text-mode replace; both were
  read and written in binary mode via a Python script, then independently re-verified in a second,
  separate Python invocation.

**Total deviations:** 1 auto-fixed (1 self-caught Rule 1 bug, corrected before commit).
**Impact on plan:** None on scope. The corrected note describes the same fact (the underscore
spelling was a transcription slip) without tripping the plan's own literal-absence check.

## Issues Encountered

None beyond the self-caught deviation above.

## User Setup Required

None — no external service configuration required.

## Next Phase Readiness

GOV-03's write-side work is complete: the 24 v2.0 SUMMARYs carry the correct field, the disclosure
record exists and is standalone/citable, and the coverage arithmetic is independently proven, not
merely asserted. **This plan deliberately does not tick GOV-03's checkbox in either
`REQUIREMENTS.md` or `ROADMAP.md`** — no task in this plan instructs that, and per this plan's own
governing constraint, GOV-03 may be marked complete only if a task says so. Whether GOV-03 is
"done" in the project's own bookkeeping sense is left for whatever phase-verification step next
examines Phase 13 as a whole — the same deferral Phase 7's own SUMMARYs used for their REQ-IDs,
now applied one level up.

GOV-04 (plans `13-07`/`13-08`/`13-09`) does not depend on this plan's output and may proceed
independently; the two-halves distinction (write vs. verify) that governed GOV-01 is not repeated
here structurally, but the same caution applies: this plan's artifacts are ready to be verified,
not yet verified.

## Self-Check: PASSED

- `.planning/phases/13-governance-coverage/13-COVERAGE-RECORD.md` — FOUND, 8 `## ` sections, 18
  `### ` entries (≥16 required)
- `.planning/REQUIREMENTS.md` — FOUND, `requirements-completed` present (2 occurrences),
  `requirements_completed` absent (0 occurrences)
- `.planning/ROADMAP.md` — FOUND, `all 14`/`appear across the set`/`none orphaned` all present,
  `13-COVERAGE-RECORD` cited, `requirements_completed` absent (0 occurrences)
- Commit `aa142f50a6` — FOUND in `git log --oneline`
- Commit `4ed74683b9` — FOUND in `git log --oneline`
- `./.venv/Scripts/python.exe -m pytest -q -x tests/test_lint_line_length_regression.py` — ran,
  `8 passed`
- `git diff --quiet -- pyproject.toml tests/ src/` — exit 0
- `git diff --quiet -- CLAUDE.md` — exit 0

---
*Phase: 13-governance-coverage*
*Completed: 2026-09-07*
