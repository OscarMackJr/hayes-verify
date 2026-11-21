---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
reviewed: 2026-11-21T18:49:29Z
depth: deep
files_reviewed: 7
files_reviewed_list:
  - schemas/ems_v2_target_classification.schema.json
  - tests/test_ems_v2_target_questions.py
  - tests/test_ems_v2_target_classification.py
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-QUESTION-SHEET.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-FINDING-UNDEFINED-FACTS.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-06-PLAN.md
findings:
  critical: 0
  warning: 4
  info: 5
  total: 9
status: issues_found
---

# Phase 60: Code Re-Review Report (R2)

**Reviewed:** 2026-11-21T18:49:29Z
**Depth:** deep
**Files Reviewed:** 7. The scope was given explicitly with `--files`. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `c75db3337ef63f45b875731457b6e75fe6aaba16`

## Summary

This re-review covers the six files of `60-REVIEW.md` plus `60-06-PLAN.md`, after the gap plans 60-09 (EV60-H
`318730b992`) and 60-10 (EV60-J `147ea67e89`, EV60-K `83e09da89d`) that R60E-01 ("Gap-close all Warnings
(Recommended)") ordered.

**Inputs read:**
- `60-REVIEW.md` and its probes;
- `60-RULINGS-EXECUTE.md` (R60E-01 and its scope);
- `60-CONTEXT.md` (D60-01..09) and `60-DISCUSSION-LOG.md:20-39`;
- `60-01-PLAN.md` § Common;
- `60-09-PLAN.md`, `60-10-PLAN.md`, `60-11-PLAN.md` § The re-review scope;
- `60-09-SUMMARY.md` and `60-10-SUMMARY.md`;
- the vendored copy;
- `CLAUDE.md`.

**Real-tree gate.** The process count was `0` before the run. Then I ran
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_target_questions.py
tests/test_ems_v2_target_classification.py`. It gave `110 passed in 1.19s`, `PYTEST_EXIT=0`.

**Probes.** All probes run in memory or on temp files outside the repository. The scripts and their outputs are in
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\60911e6f-37db-45b8-82d4-9b3ebb7008de\scratchpad\p60\60-11-review\`:

| Script | Output | What it does |
|--------|--------|--------------|
| `probes_r2.py` | `probes_r2-out.txt` | P1-P8 re-run, plus N1, N1b, N2 and N4 |
| `ast_gate.py` | `ast_gate-out.txt` | the 60-09/60-10 `ast.dump` gate on the real commits and on mutants |
| `extract_verifies.py` | `bash-n-out.txt` | writes the eight `<automated>` verifies of 60-06/09/10 to `.sh` files; then `bash -n` on each |
| `compile_pyc.py` | `compile-out.txt` | compiles the embedded `python -c` programs of 60-06 |

`apply_answer` was driven only with `ruling_file=` pointing at a temp skeleton. The committed ruling record's sha256
was the same before and after (`RULING_UNTOUCHED`). The only repository file written is this review.

### Verdicts on WR60-01..06 (each probe re-run against HEAD)

| ID | Verdict | Closing commit | Probe and output |
|----|---------|----------------|------------------|
| WR60-01 | **Closed** | `83e09da89d` (T1-T3, five-file `apply_answer`, narrowed `PROVENANCE`); disclosure in 60-06 step 1 and T-60-51/T-60-53 (`ef074ab0f4`) | P3: typed label reported as typed gives `state: None, findings: [('free-text an', 'KNOWN_FALSE')]`; a click gives `state: 'KNOWN_FALSE'`. The residual (typed text not reported as typed) is accepted as T-60-102 and rests on T-60-50. |
| WR60-02 | **Partly open** | `318730b992` closes the questions and options | P7: `S6 problems: 80`, `sheet changed: True`, all 24 options start `v2 resolution table: `. But `60-FINDING-UNDEFINED-FACTS.md` § What it states, which WR60-02 named, is unchanged and still makes the unscoped claim. See WR60R2-03. |
| WR60-03 | **Closed** | `318730b992` | P4: with S5 swapped for its count-only half, the old leg `PASSED` and the new `test_the_value_forms_half_of_s5_is_load_bearing FAILED AssertionError()`. |
| WR60-04 | **Closed** | `83e09da89d` (T3) | P2: notes `none\n` raises `ValueError: T3: the notes file holds 'none\n'...` for both state and Other, with `unchanged: True`. |
| WR60-05 | **Closed** (notes kind) | `83e09da89d` (`_r5_unreferenced`) | P8: `['R5: F60-05-1 is a notes finding no section references'] INVALID`. An orphan Other-kind finding still passes; see IN60R2-03. |
| WR60-06 | **Closed** | `147ea67e89` | P1: commit+LF, repository+LF, `../..`, `.x/RiskMVP` and ruling_record+LF each give `errors: 1`; `valid_record errors: 0`. |

### IN60-01..06

All six stay information. No gap plan made one worse:
- IN60-03: the `assert` in `apply_answer` is unchanged (`:803`).
- IN60-04: a note was added to 60-06 Task 2, but it is inaccurate. See IN60R2-02.
- IN60-01: S7 repeats the IN60-01/WR60-03 pattern, but in new code, so it is raised as WR60R2-04, not as IN60-01.

### Answers to the 60-05 questions

1. **Free text to a state.** No. N1 drives every combination of 4 selected forms, 2 notes forms and 8 answer forms
   through the real `apply_answer`. A state is written only when selected equals the answer string and both are a
   label. Every T1 mismatch records the answer as a finding with the fact `None`.
2. **Unruled vs ruled.** Every T1, T2 and T3 form that writes passes `ruling_problems` (the pre-write `assert` held in
   all of N1). Two ruled-path forms stop or pause the checkpoint instead of recording (WR60R2-01, WR60R2-02). Both
   fail closed.
3. **A record for a non-COMPLETE ruling.** None found. An orphan notes finding now makes the ruling INVALID, and
   `render_record` refuses (P8).
4. **Fail-open.** None found on a state or a record. An orphan Other-kind finding on a COMPLETE ruling passes R5 and
   renders (IN60R2-03).
5. **Load-bearing legs.** The S5 halves, S6, S8, T1-T3 and the R5 unreferenced half are each shown to fire alone.
   S7's RULE_PUBLISHED sub-check is not (WR60R2-04).
6. **Drift from the copy.** The questions now quote both per-control fields and every option is scoped to the
   resolution table. The finding record still carries agent text that settles how the two combine (WR60R2-03).

### The specific gap-closure checks

- **`ast.dump` allow-list gate.** Re-run on the real commits, it gives `AST_OK` for all three: 60-09, 60-10 J and
  60-10 K. It is sound for what it claims: every pre-existing top-level node is present and unchanged unless
  allow-listed. A control mutant that edits a test body gives `STOP`. It cannot see a new top-level statement that
  rebinds an unchanged node. HEAD has none (IN60R2-01).
- **`apply_answer` combinations.** See N1. A label with extra text in the answer becomes a finding, as intended. A
  label with extra text in the selected file raises, as it should. The 60-10 executor reported that a T1 mismatch with
  an empty or `none` answer raises. That is confirmed, and it can stop the checkpoint (WR60R2-01).
- **60-06 gate one-liners.** `bash -n` passes on all eight extracted verifies, and the three embedded Python programs
  of 60-06 compile. The read-only half of Task 1's review gate gives `RC=0 GC=1` and names WR60-01..06 in the
  `Closes:` lines. The answer-file mechanism matches the code, apart from the line-ending asymmetry (WR60R2-02) and
  the "never an error, never a stall" claim (WR60R2-01).
- **IN60-04 note.** It is not accurate (IN60R2-02, probe N4).

## Narrative Findings (AI reviewer)

## Warnings

### WR60R2-01: the `none` sentinel and an empty answer stop the checkpoint, contrary to 60-06's "never an error, never a stall"

**File:**
- `tests/test_ems_v2_target_classification.py:738-741` (`_rule_t2`), `:786-800` (`apply_answer`), `:685-687`
  (`record_answer`);
- `60-06-PLAN.md:69, 72`.

**Issue:** 60-06:69 says the T1 path is "never an error, never a stall", and D60-05 says an Other answer "is recorded
verbatim as a finding". Neither holds for three answer strings:
- **Typed `none` (Other).** If the developer types `none` as free text, a plausible answer for `owner`, the
  orchestrator writes `selected=Other` and `answer=none`. T2 refuses it with
  `ValueError: T2: an Other answer has no text in the answer file: 'none'`. The developer's verbatim answer is never
  recorded, and under 60-06:72 the ValueError is a STOP. The cause is that `none` is the "no notes" sentinel, and T2
  and `record_answer` apply it to the answer as well.
- **T1 with `""` or `none`.** If the selected file holds a label but the answer is `""` or `none`, T1 is not a
  refusal, so `apply_answer` prints `T1 production: recorded as a finding`. It then sends the answer into
  `record_answer(..., OTHER, answer)`. That raises `an Other answer needs its verbatim text as notes`. The stdout line
  is false, the message names notes rather than the answer, and the checkpoint stops. 60-10-SUMMARY:73-75 discloses
  this, but 60-06:69 was not changed to match.
- **T1 with whitespace.** The same T1 path given answer `"  "` or `"\n"` writes a finding whose whole text is blank.
  The Other path refuses the same strings under T2.

Nothing fails open: no state is written and the ruling bytes are unchanged. But a developer's answer can halt the
blocking checkpoint, and the plan the orchestrator follows says it cannot.

**Reproduced (N1, `probes_r2-out.txt`):**
- `'Other' 'none' 'none' -> {'raised': "ValueError: T2: an Other answer has no text in the answer file: 'none'", 'unchanged': True}`;
- `'KNOWN_FALSE' 'none' '' -> {'raised': 'ValueError: an Other answer needs its verbatim text as notes', 'unchanged': True, 'stdout': ['T1 production: recorded as a finding']}`;
  the same for answer `'none'`;
- `'KNOWN_FALSE' 'none' '  ' -> {'state': None, 'findings': [('free-text an', '  ')], ...}`.

**Fix:** this is a developer decision. No agent should pick how a typed `none` is recorded. Options to put to the
developer:
- (a) make the T1 and Other paths total and identical: apply T2 to the effective selection (`effective == OTHER`), not
  to `selected`; refuse before printing; name the answer file in the message;
- (b) keep the sentinel only for the notes file, so an Other answer `none` is recorded verbatim as a finding. The
  answer reaches `record_answer` as `notes=answer`, so this needs a separate parameter:
  ```python
  def _rule_t2(selected, notes, answer):
      return [] if not (selected == OTHER or _t1(selected, answer)) or answer.strip() else [f"T2: ..."]
  # and record the Other text through a parameter that is not the notes sentinel
  ```
- (c) at minimum, change 60-06:69 to say that an empty, blank or `none` answer is a STOP. Have step 1 tell the developer
  that typing `none` stops the checkpoint.

### WR60R2-02: `apply_answer` strips a trailing LF from the selected file but not from the answer file, so an LF-terminated answer turns every click into a finding and the re-ask repeats it

**File:**
- `tests/test_ems_v2_target_classification.py:783-785, 727-735`;
- `60-06-PLAN.md:69, 139`.

**Issue:**
- The selected file is read with `.removesuffix("\n")`. The answer file is read raw, and T1 compares them with `!=`.
  The module's own helper writes `selected + "\n"` (`:1598`), which shows the selected file is expected to carry a
  Write-tool trailing LF.
- If the answer file gets the same LF, which 60-06 has the same tool write, every click is a T1 mismatch. It is then
  recorded as an Other finding whose text is a label string (`KNOWN_FALSE\n`), and the fact stays unanswered.
- Step 4 re-asks once with the identical procedure, so the same thing happens again. The checkpoint ends PARTIAL or
  UNASKED with no error.
- The Task 2 verify still passes. It checks only answered facts, and it uses `rstrip('\n')`, which is a third
  normalisation.

The result is a silent stall that 60-06:69 says cannot happen. It also puts findings in the verbatim record that read
like states.

**Reproduced (N1b):** two attempts with selected and answer both `KNOWN_FALSE\n`:
- `attempt 1 {'state': None, 'findings': [('free-text an', 'KNOWN_FALSE\n')], 'ruling_state': 'UNASKED'}`;
- `attempt 2 {... 'findings': [('free-text an', 'KNOWN_FALSE\n'), ('free-text an', 'KNOWN_FALSE\n')], 'ruling_state': 'UNASKED'}`.

**Fix:** treat the files the same way, and refuse rather than normalise, as WR60-04's fix did for notes. Add a T4,
which is a refusal and writes nothing:
```python
def _rule_t4(selected, notes, answer):
    if answer.endswith("\n") and answer.rstrip("\n") in questions.STATES:
        return [f"T4: the answer file ends with a newline: {answer!r}; write the tool's string exactly"]
    return []
```
Also refuse a selected file that ends in LF, so all three files share one exact-bytes rule. Add one `apply_answer`
temp-file case for it. This needs a new test function, not a REHEARSAL case.

### WR60R2-03: the finding record still says "no control's result depends on them", which settles how the resolution table and `classification_unknown_treatment` combine (WR60-02 residual)

**File:**
- `tests/test_ems_v2_target_questions.py:67-70` (`WHAT_IT_STATES`), `:336-338`;
- `60-FINDING-UNDEFINED-FACTS.md:13`, and `:24-26` in the same file.

**Issue:**
- **The sentence.** § What it states reads: "v2 gives `owner`, `tier`, `service_criticality` and
  `data_classification` the three states but no meaning, so no control's result depends on them."
- **What the same file quotes.** Lines 24-25 quote that each of the 80 controls lists all four facts in
  `classification_prerequisites`, with `classification_unknown_treatment: APPLICABILITY_UNRESOLVED`. Line 26 says "No
  agent states how v2 combines the resolution table with `classification_unknown_treatment`".
- **The conflict.** The unscoped clause "so no control's result depends on them" is exactly such a statement. It
  adopts the resolution-table-only reading and excludes the per-control one. The questions avoid this by scoping
  every effect ("in the v2 resolution table ..."). This sentence is not scoped.
- **It is not in the ruling.** 60-09 kept the sentence as "the D60-01 wording ... (a locked decision)". The
  developer's D60-01 selection was the option whose description reads "states that v2 defines no meaning for these
  four" (`60-DISCUSSION-LOG.md:35`). The clause "none of them changes any control's result" comes from the
  agent-written question premise (`:31`) and from the agent-written `60-CONTEXT.md:52-53`. It is not in the option
  selected.
- **Where the developer sees it.** 60-06 step 1 shows this file before the four undefined facts, so the developer
  reads the agent's reading as part of the v2 finding.
- **No test notices a change.** WR60-02's File line named this section. P7 shows the sentence does not change when
  every control's treatment does.

**Reproduced (P7):** `finding 'What it states': ["v2 gives ... but no meaning, so no control's result depends on
them."]` and `finding per-control note present: True`, both in the same committed file. P7 also gives `S6 problems:
80`, but the What-it-states line is not derived from the copy.

**Fix:** this is not an agent's call either way, because 60-09 treats the wording as locked. Put it to the developer
before 60-06, as an R60E-02 item, with the sentence quoted verbatim next to the two quoted per-control fields. One
option to offer is to keep only what the D60-01 selection states: "v2 gives `owner`, `tier`, `service_criticality` and
`data_classification` the three states but no meaning." That drops the clause without putting a reading in its place.
Whatever is ruled, add a test that `WHAT_IT_STATES` contains no unscoped "result" claim. For example, every sentence
of the finding that contains `result` must also contain `resolution table`.

### WR60R2-04: the S7 leg passes with S7's RULE_PUBLISHED sub-check deleted; the WR60-03 pattern repeats in new code

**File:** `tests/test_ems_v2_target_questions.py:486-499` (`_rule_s7`), `:614-621`
(`test_the_resolution_keys_rule_is_load_bearing`)

**Issue:** S7 has two sub-checks under one tag:
- (a) every RULE_PUBLISHED row is keyed to named fields;
- (b) every other row has condition `ALWAYS`.

The only leg mutates the NO_RULE_WILL_BE_PUBLISHED row, so it exercises only (b). Sub-check (a) is what makes
`NO_RULE_EFFECT` ("in the resolution table no control's result changes") true for a fact no rule names. Suppose an
added RULE_PUBLISHED row is keyed to something other than named fields, such as "any declared field unknown". The
generator does not read it, the sheet bytes do not change, and only (a) reports it. Delete (a) and every test stays
green. T-60-92 cites this leg as the mitigation for "the scoped no-rule effect text becoming false if the resolution
table's keys ... change". The leg proves only half of that.

**Reproduced (N2):**
- `S7 leg PASSED with the RULE_PUBLISHED sub-check deleted`;
- for the mutant with an unnamed RULE_PUBLISHED row added: `S7-branch-b-only problems: []` and
  `sheet unchanged: True`;
- `real S7 problems: ["S7: the RULE_PUBLISHED row 'ANY_DECLARED_FIELD_UNKNOWN' is not keyed to named fields"]`;
- every other rule on that mutant: `[]`.

**Fix:** add a second leg with its own mutant and exact problem text, as the S5 halves do:
```python
def test_the_rule_published_keys_half_of_s7_is_load_bearing(monkeypatch):
    doc, raw = load_copy()
    mutant = copy.deepcopy(doc)
    _sem(mutant)["resolution"].append({"decision_state": "RULE_PUBLISHED",
        "condition": "ANY_DECLARED_FIELD_UNKNOWN", "result": "APPLICABILITY_UNRESOLVED"})
    want = ["S7: the RULE_PUBLISHED row 'ANY_DECLARED_FIELD_UNKNOWN' is not keyed to named fields"]
    assert [p for p in copy_problems(mutant, raw) if p.startswith("S7:")] == want
    # disarm: swap S7 for an ALWAYS-only body in TREATMENT_RULES; expect []; restore; expect want
```
Keep it additive: the existing leg stays.

## Info

### IN60R2-01: the `ast.dump` allow-list gate cannot see a new top-level statement that rebinds an unchanged node

**File:** `60-09-PLAN.md` Task 2 verify; `60-10-PLAN.md` Task 1 and 2 verifies (the `K`/`M` one-liner); T-60-95,
T-60-108

The gate keys top-level nodes by name and compares only nodes present at PLAN_BASE. So the following all give
`AST_OK` while an unchanged node's behaviour changes (`ast_gate-out.txt`):
- `hole1 (subscript rebind of R5)`: a new `RULING_RULES["R5"] = lambda parsed: []`;
- `hole2 (autouse fixture)`: a new autouse fixture that disarms every rule;
- `hole3 (__code__ rebind of R3)`.

Also, the EV60-K gate compares against PLAN_BASE, so a node added in EV60-J and then edited in EV60-K is not checked.
None of this is exploited:
- the real runs give `AST_OK` for 60-09, 60-10 J and 60-10 K;
- HEAD has no unkeyed top-level node and no duplicate key in either module (`unkeyed top-level nodes: []`,
  `duplicate keys: []`);
- neither module contains `fixture`, `autouse`, `setattr` or `__code__`.

The control mutant, an edited test body, gives `STOP`. Future gates could add one more check: no new top-level node
other than a `FunctionDef`, a `Name` assignment or an `AnnAssign`, and no new `pytest.fixture`.

### IN60R2-02: the IN60-04 red-by-construction note in 60-06 Task 2 lists the wrong tests and the wrong window

**File:** `60-06-PLAN.md:149`

The note says that `test_the_ruling_on_disk_is_the_committed_blob` is red while the ruling differs from HEAD, and that
`test_the_committed_record_matches_the_ruling` is red "after EV60-F". Probe N4 points `RULING_FILE` at temp forms in
memory and gives:
- PARTIAL on disk, uncommitted: `['test_the_ruling_on_disk_is_the_committed_blob']`. This matches the note.
- COMPLETE on disk, uncommitted: `[blob, test_the_committed_record_matches_the_ruling,
  test_the_record_presence_matches_head]`.

So the record test is already red during Task 2, once the eighth answer lands. `test_the_record_presence_matches_head`
is red from then until EV60-G (60-07), because a COMPLETE ruling requires the record blob. The note never names it. The
error is on the safe side: an unlisted red leads to a STOP, not to a dismissal. Name all three tests and both windows.

### IN60R2-03: an Other-kind finding that no answer produced passes R5 on a COMPLETE ruling, and the record renders

**File:** `tests/test_ems_v2_target_classification.py:948-968` (`_r5_unreferenced` flags only `KIND_NOTES`)

P8 extended: `orphan Other on COMPLETE: [] COMPLETE render_record ok: True`. This follows from the design: an Other
finding is meant to stand unreferenced (`other_then_state`), and no structure can tell an inserted one from a real one.
It is the same "extra content" class as WR60-05, under the other heading. It rests on the blocking checkpoint
(T-60-50) and the ruling-alone commit (T-60-55), not on a test. State that in T-60-104's cell.

### IN60R2-04: `apply_answer`'s output and the 60-06 text around it are inexact

**File:**
- `tests/test_ems_v2_target_classification.py:410-417, 791-806`;
- `60-06-PLAN.md:26-27, 70-71, 152-155`.

- `ANSWERED <fact> Other` is printed for a fact that stays unanswered.
- On the T1 path, `T1 ...: recorded as a finding` is printed before a possible raise (WR60R2-01).
- 60-06:71 says "its two output lines", but the T1 path prints three.
- Separate notes on an Other answer are filed under the kind `free-text answer (Other); no state set`, the same kind
  as the answer itself.
- `PROVENANCE` says the notes are "checked ... against the tool's answer string (rules T1-T3)", but only T3 reads the
  notes, and only for form.
- The 60-06 `key_links` `via` still reads "SCRATCH selected/notes files" and omits the answer file.
- Three normalisations of the selected file coexist: `removesuffix` in `apply_answer`, `rstrip` in the Task 2 verify,
  and none for the answer file (WR60R2-02).

### IN60R2-05: the sheet paragraph and the ruling header state the free-text rule without the accepted T-60-102 residual

**File:** `tests/test_ems_v2_target_questions.py:76-82` (`SHEET_PARAGRAPH`);
`tests/test_ems_v2_target_classification.py:400-409` (`WHAT_THIS_IS`); `60-QUESTION-SHEET.md:3`; `60-EFACT02-RULING.md:5`

Both say, without qualification, that "a free-text answer is recorded ... and sets no state". Since WR60-01's closure,
typed text equal to a label that the tool does not report as typed is recorded as that state (T-60-102, accepted, and
disclosed in 60-06 step 1 and in `PROVENANCE`). The pinned paragraphs were outside 60-10's allow-list, so they were
left as they were. Align them in a later, ruled edit. `WHAT_THIS_IS` is pinned by R7 and the skeleton bytes, so the
edit needs its own commit.

---

_Reviewed: 2026-11-21T18:49:29Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
