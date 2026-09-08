---
phase: 14-v1-0-debt-triage
reviewed: 2026-09-08T17:53:12Z
depth: standard
files_reviewed: 8
files_reviewed_list:
  - src/hayes_verify/aa4_github_app_launcher.py
  - tests/test_aa4_github_app_launcher.py
  - tests/test_aa4_real_evidence.py
  - tests/test_aa4_run_orchestration.py
  - tests/test_aa4_suite_analyser.py
  - tests/test_d8_closure_structural_map.py
  - tests/test_governance_coverage_phase_fourteen_checkpoint.py
  - tests/test_governance_coverage_phase_fourteen_debt_closure.py
findings:
  critical: 1
  warning: 2
  info: 1
  total: 4
status: issues_found
---

# Phase 14: Code Review Report

**Reviewed:** 2026-09-08T17:53:12Z
**Depth:** standard
**Files Reviewed:** 8
**Status:** issues_found

## Summary

Scope was pinned to `git diff a258fcf737..HEAD` for each of the eight required-reading files, per
the review's own scope note. The only production change is the `CHECK_NAMES` derivation in
`aa4_github_app_launcher.py` — a mechanical refactor (four hard-coded dict literals replaced by a
`zip(CHECK_NAMES, codes, strict=True)` comprehension) that is behaviourally identical to what it
replaced; I traced it against the callers and found no regression.

The bulk of this phase's surface is new governance-gate and coverage-gate test code whose entire
purpose is closing "mitigation with no named enforcing check" findings from `14-DEBT-TRIAGE.md`.
I read every new/changed test against the production code and fixtures it claims to gate, with
particular attention to the failure modes named in the task brief: vacuous assertions, subset-vs-
equality claims, interlock pins, AST-vs-behaviour split, citation-resolver circularity, and fail-
open paths. Most of the new tests are genuinely non-vacuous and well-controlled — several go out
of their way to prove their own negative controls fire (e.g. the two new totality tests in
`test_aa4_suite_analyser.py` and `test_d8_closure_structural_map.py` derive the expected population
independently via a fresh glob, never from the allowlist under test, and both assert the
difference-operator itself is capable of returning non-empty).

One finding is a genuine, reproduced defect in the new `tests/test_governance_coverage_phase_
fourteen_checkpoint.py` gate: its section-boundary scanner is not aware of Markdown code fences, so
an illustrative fenced code block quoting the checkpoint marker text (exactly the kind of thing a
plan SUMMARY writes to document its own verification output) is parsed as a second, real checkpoint
section and can be misclassified `RULED` regardless of whether a ruling was actually given. This is
not a hypothetical: `14-02-SUMMARY.md`'s own "Deviations from Plan" section records this exact
failure mode firing twice during this phase's own execution, and both times the fix applied was to
reword the affected document's prose, not to make the classifier fence-aware. I reproduced the
defect independently (see CR-01 below) against synthetic, in-memory text that never touched a
tracked file.

## Critical Issues

### CR-01: The phase-14 checkpoint gate's heading scanner is not fence-aware and can misclassify a checkpoint as `RULED` from documentation text

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:82-205`
**Issue:**

`_checkpoint_sections` (line 172) finds section boundaries by scanning every line of the document
for `_HEADING_RE` (`^(#{1,6})\s+(.*)$`, line 82), with no awareness of Markdown fencing (` ``` `).
A line inside a fenced code block that happens to start with `#` characters is indistinguishable
from a real heading to this scanner. Since `classify_checkpoint_section` then looks for the marker
strings (`RULED`, `DEVELOPER RESPONSE (VERBATIM):`, etc.) anywhere inside the resulting section
text, a fenced block that *quotes* another checkpoint's output — exactly the kind of thing a plan
SUMMARY writes when documenting its own verification run — can be parsed as a second, genuine
checkpoint-headed section and classified `RULED`, independent of what the real, un-fenced
checkpoint section says.

This is the precise fabrication class CLAUDE.md's "Threat models" rule and this file's own module
docstring (CR-01/CR-02's repaired semantics) exist to refuse: a ruling recorded that was not given.
The gate is meant to make that impossible to fabricate; a fenced illustrative quote of another
ruling's output is enough to trigger it accidentally.

This already happened twice in this exact phase, documented by the implementer in
`.planning/phases/14-v1-0-debt-triage/14-02-SUMMARY.md` § "Deviations from Plan":

- Deviation 1: the file's own H1 title merely *contained* the word "checkpoint", which (having no
  other H1 heading to bound it) spanned the entire document as a second section and "happened to
  also classify `RULED` ... but it was a latent fragility, not a deliberate second section."
- Deviation 2: a fenced code block quoting `## Task 3 -- Checkpoint Status -> RULED` as sample
  verification output was parsed as a literal second heading, producing a spurious `DEFECT`
  section that failed the gate for a reason unrelated to the real checkpoint.

Both times, the fix applied was to reword the *document* (rename the H1 title; reword the code
block's contents to avoid opening with `#`) — never to make `_checkpoint_sections` fence-aware.
The underlying defect in the gate itself is still present, and the ten-leg synthetic control suite
in `test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states` has no case
exercising a fenced code block, so nothing here would catch a regression of exactly the failure
mode that already fired twice.

Reproduced independently (synthetic, in-memory text only, no tracked file touched):

````python
doc = """# Some Plan Summary

## Task 3 -- Checkpoint Status

RULING NOT PERFORMED

no response was given this session.

## Appendix -- example output from a sibling plan

```
## Task 3 -- Checkpoint Status

RULED

DEVELOPER RESPONSE (VERBATIM):
approved, ship it
```

End of file.
"""
````

Result: `_checkpoint_sections(doc)` returns two sections both titled
`'## Task 3 -- Checkpoint Status'` — the real one classifying `NOT PERFORMED` (correct) and the
fenced-illustrative one classifying `RULED` (fabricated). `test_no_phase_fourteen_summary_claims_
a_ruling_without_a_verbatim_response` only flags a section classifying `DEFECT`; it has no check
for "two sections with the same heading disagree," so this exact shape passes the gate silently
today.

**Fix:** Make `_checkpoint_sections` fence-aware — track fence state (toggle on a line matching
` ```` ` / ` ~~~ `) while scanning for headings, and skip any line inside an open fence when
building the `headings` list:

```python
def _checkpoint_sections(text: str) -> tuple[str, ...]:
    lines = text.splitlines()
    in_fence = False
    headings = []
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if match := _HEADING_RE.match(line):
            headings.append((index, len(match.group(1))))
    ...
```

Add a control to `test_the_phase_fourteen_checkpoint_classifier_distinguishes_all_four_states` (or
a sibling test) that builds a document with a genuine `NOT PERFORMED` section followed by a fenced
block quoting `RULED`/`DEVELOPER RESPONSE (VERBATIM):` text, and asserts `_checkpoint_sections`
returns exactly one section — the real one. Without that control this regression can recur a third
time undetected.

## Warnings

### WR-01: The debt-closure row parser shares the same fence-unaware pattern, currently unexercised but unguarded

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:74-93`
**Issue:** `_closure_rows` finds `V1-NN` table rows via `_ROW_LINE_PATTERN` applied with `re.
MULTILINE` directly against the whole document text, with no fence-awareness — the same class of
gap as CR-01, in the sibling gate. Today `14-DEBT-CLOSURE.md`'s fenced code blocks (verified
directly: none of the 14 fenced spans in the document contain a line matching `^\| V1-\d\d \|.*\|`)
do not trigger it, so the resolver currently produces the correct 19-row count. But nothing stops a
future edit from adding a fenced example showing "what a closure row looks like" (a natural thing
to write in a document about a row format), which would silently inflate the row count, potentially
introduce a fabricated `discharged`/`accept` disposition into `_rows()`'s output, or trip the
`len(set(ids)) == 19` duplicate-ID check for the wrong reason.
**Fix:** Either make `_ROW_LINE_PATTERN` matching fence-aware (same toggle-and-skip approach as
CR-01's fix), or add an explicit assertion that no fenced span in `14-DEBT-CLOSURE.md` contains a
`V1-\d\d` row-shaped line, so a future addition fails loudly instead of silently changing the
19-row count.

### WR-02: `_has_nonempty_response_after` silently accepts the first marker occurrence only

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:94-123`
**Issue:** The outer loop in `_has_nonempty_response_after` returns on the *first* line
`startswith(marker)`, even though `_marker_line_present` (used to compute `has_ruled`/`has_partial`)
is a separate `any(...)` scan that would notice a marker anywhere in the section. If a
`DEVELOPER RESPONSE (VERBATIM):` marker line appears twice in the same section (e.g. a malformed or
edited SUMMARY that duplicates the block), only the first occurrence's trailing content is
consulted; a genuinely non-empty second occurrence following an accidentally empty first occurrence
would be missed, classifying the section `DEFECT` even though a real response exists later in the
same section. This is the fail-closed direction (a real ruling misreported as a defect), which is
safer than CR-01's fail-open direction, but it is still a correctness gap with no test coverage
either way.
**Fix:** Either document this as an accepted limitation (matching the WR-10 residual's own
documentation discipline elsewhere in this file), or scan all marker occurrences and accept the
first one with a non-empty following response.

## Info

### IN-01: `test_every_discharged_row_cites_a_resolvable_test`'s docstring overclaims "collected"

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:198-215`
**Issue:** The module docstring (lines 13-24) and this test's own resolution path
(`_resolve_citation`, lines 135-155) verify only that the cited name is a module-level
`FunctionDef`/`AsyncFunctionDef` via `ast.parse` — never that pytest would actually collect and run
it (e.g. a function nested under an unexpected decorator that skips collection, or one requiring
positional arguments pytest cannot supply, would still satisfy this resolver). The docstring's use
of "collected" is a slight overclaim against what is actually enforced.
**Fix:** Either soften the docstring's "collected" language to "defined", or additionally shell out
to `pytest --collect-only -q <file>::<name>` for each resolved citation (weigh against the plan's
own no-live-command-execution constraints before doing so).

---

_Reviewed: 2026-09-08T17:53:12Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
