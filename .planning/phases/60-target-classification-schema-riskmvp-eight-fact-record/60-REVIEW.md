---
phase: 60-target-classification-schema-riskmvp-eight-fact-record
reviewed: 2026-11-21T17:51:20Z
depth: deep
files_reviewed: 6
files_reviewed_list:
  - schemas/ems_v2_target_classification.schema.json
  - tests/test_ems_v2_target_questions.py
  - tests/test_ems_v2_target_classification.py
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-QUESTION-SHEET.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-FINDING-UNDEFINED-FACTS.md
  - .planning/phases/60-target-classification-schema-riskmvp-eight-fact-record/60-EFACT02-RULING.md
findings:
  critical: 0
  warning: 6
  info: 6
  total: 12
status: issues_found
---

# Phase 60: Code Review Report

**Reviewed:** 2026-11-21T17:51:20Z
**Depth:** deep
**Files Reviewed:** 6. The scope was given explicitly with `--files`. No git-diff fallback was used.
**Status:** issues_found
**HEAD:** `1c949006e0f3e17a497aaf86034c1333640dad8a`

## Summary

I reviewed the question generator and the copy rules S1-S5 in `tests/test_ems_v2_target_questions.py`. I also
reviewed the closed schema, the ruling renderer and parser (R1-R7), and the record coupling (R8-R9) in
`tests/test_ems_v2_target_classification.py`, plus the three generated or skeleton `.planning` records.

I read these inputs:
- `60-CONTEXT.md` (D60-01..09);
- `60-01-PLAN.md` § Common;
- the 60-01..60-04 SUMMARY files;
- the 60-06 answer path and its threat rows T-60-27 and T-60-53;
- the vendored copy `docs/ems_v2/ems_v2_applicability_authority_2_0_3.json`;
- `CLAUDE.md`.

**Real-tree gate.** The process count was `0` before the run. Then I ran
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_ems_v2_target_questions.py
tests/test_ems_v2_target_classification.py`. It gave `90 passed in 0.78s`, `PYTEST_EXIT=0`.

**Probes.** All probes run in memory. The one script is
`C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\60911e6f-37db-45b8-82d4-9b3ebb7008de\scratchpad\p60\review\probes.py`,
and its output is in `probes-out.txt` in the same directory. Probes P2 and P3 call the real `apply_answer`. They point
the module global `RULING_FILE` at a temp copy of `skeleton_text()`. The sha256 of the committed ruling record was
the same before and after the run (`RULING_UNTOUCHED`). The only repository file written is this review.

**Answers to the seven questions.**

1. **Free text to a state.** No code path maps an `Other` answer to a state, and `record_answer` refuses anything
   that is not an exact label or `Other`. But a free-text answer whose text equals a label cannot be told apart from
   a click. Nothing the record keeps comes from the tool call itself. See WR60-01.
2. **Unruled vs ruled.** The 20-case and 11-case rehearsals are built by the same renderer the checkpoint uses, and
   every gate holds in UNASKED. Two real-path gaps would make PARTIAL or COMPLETE forms differ from the rehearsed
   ones without any test failing (WR60-04, WR60-05). One window fails red by construction (IN60-04).
3. **Record for a non-COMPLETE ruling.** None found. `render_record` refuses every non-COMPLETE form. R8 flags a
   record in UNASKED, PARTIAL and INVALID, and the presence test pins the blob as absent.
4. **Fail-open.** Missing keys and wrong types fail closed, as do duplicate sections, reordered lines and extra lines
   inside a section. Extra content in the Findings body passes: an orphan notes finding (WR60-05) and a `none\n`
   notes file (WR60-04).
5. **Load-bearing legs.** The S5 leg passes with S5's value-form check deleted (WR60-03). The R4 leg passes with
   R4's `recommended` check deleted (IN60-01).
6. **Drift from the copy.** The question text, quotes and effect text are generated from the copy and pinned by
   bytes and by R6. But the copy's per-control `classification_unknown_treatment: APPLICABILITY_UNRESOLVED`, which
   covers all eight facts on all 80 controls, is read by nothing. The UNKNOWN option for six facts says "No
   control's result changes" without that field being weighed or shown to the developer (WR60-02).
7. **Schema.** Extra keys, out-of-vocabulary values, missing facts and the version const are all enforced. The
   identity and path patterns accept a trailing newline, and the repository pattern accepts `..` (WR60-06).

No Critical: no probe found a code path that writes a state the selected-file input did not hold, or a record for a
non-COMPLETE ruling.

## Narrative Findings (AI reviewer)

## Warnings

### WR60-01: a free-text answer equal to a label is recorded as that state, and the record keeps nothing from the tool call

**File:** `tests/test_ems_v2_target_classification.py:644-662` (`apply_answer`), `:330-334` (`PROVENANCE`),
`:1061-1075` (`test_a_free_text_answer_never_maps_to_a_state`)

**Issue:** `apply_answer` takes the state from a file that the orchestrator writes with the Write tool. Per 60-06 §
"How each answer reaches the record", that file holds "exactly the label the tool returned ... or exactly `Other`
when the developer typed free text". AskUserQuestion returns the answer string. If the developer types
`KNOWN_FALSE` into Other, the tool returns the same string as a click on `KNOWN_FALSE`. The 60-06 procedure names
no separate Other indicator to read.

So the line between Other and a label is drawn by the agent, outside any code. A typed label then becomes a state,
and the section is stamped with the pinned provenance "recorded by record_answer from the tool's own strings".
Header, Question and Options "as asked" are copied from the ask file, not from the tool call, so a paraphrased call
would also leave no trace.

T-60-53 cites `test_a_free_text_answer_never_maps_to_a_state` as the mitigation. That test starts after this step,
with `selected="Other"` already chosen, so it does not enforce the step named. T-60-27 accepts the authorship risk,
but it does not cover the typed-label case. D60-05 ("an Other answer is recorded verbatim as a finding") cannot be
kept for that case.

**Reproduced (P3):** the same selected file `KNOWN_FALSE` stands for "clicked label" and for "typed via Other".
Output: `byte-identical: True state: KNOWN_FALSE`, provenance `... recorded by record_answer from the tool's own
strings.`

**Fix:** no code can tell the two apart, so make it a disclosed and ruled rule rather than a hidden one:
- In 60-06 step 1, tell the developer in plain text that typed text equal to a label is indistinguishable from a
  click and will be recorded as that state. Or ask the developer, at the checkpoint, how such an answer is to be
  treated.
- Change T-60-53's Mitigation Plan cell so it names only what the test enforces. Move the transcription step to
  `accept`, citing T-60-27, or to the human checkpoint.
- Optionally narrow `PROVENANCE` to say what is true: "selected label as written by the orchestrator from the tool
  result".

### WR60-02: the copy's `classification_unknown_treatment` is read by no rule and no generator, yet the UNKNOWN options say "No control's result changes"

**File:** `tests/test_ems_v2_target_questions.py:50-55, 158-175` (`NO_RULE_EFFECT`, `effect_text`), `:343-351`
(`_rule_s2`), `:56-59` (`WHAT_IT_STATES`); `60-QUESTION-SHEET.md` F60-02, 03, 05-08 option 3;
`60-FINDING-UNDEFINED-FACTS.md` § What it states

**Issue:** each of the 80 controls in the copy carries two fields:
- `classification_prerequisites` lists all eight facts;
- `classification_unknown_treatment` is `"APPLICABILITY_UNRESOLVED"`.

60-RESEARCH.md:346 measured this. Read plainly, the copy says an UNKNOWN prerequisite leaves the control
unresolved. That would include `owner` UNKNOWN on CTRL-030/039/052 and the 18 NO_RULE_WILL_BE_PUBLISHED controls.

The generator uses only the `resolution` table. That reading has support in the copy:
`decision_state_governs_resolved_result: true`, "NO_RULE_WILL_BE_PUBLISHED resolves to APPLICABLE for every target
whatever the facts", and `ANY_NAMED_FIELD_UNKNOWN` (named by the rule). But the choice between the two readings is
made silently. S2 checks only that the prerequisites equal the vocabulary. No S-rule pins
`classification_unknown_treatment`, so if it changed, the questions would not.

The developer is told, for the UNKNOWN option of six facts, that no control's result changes. That is a meaning
given to UNKNOWN by an agent-chosen reading, and the competing field is never shown. If Phase 61 honours the
per-control field, the developer will have ruled under a false premise.

**Reproduced (P7):** every control's treatment was set to `NOT_APPLICABLE`. Output: `copy_problems ... []`,
`question sheet unchanged: True`. On the real copy, `owner UNKNOWN option: No control's result changes: no published
v2 rule names this fact.` and `CTRL-030 treatment/prereqs: [('APPLICABILITY_UNRESOLVED', True)]`.

**Fix:**
- Add a copy rule, S6 with its own `test_..._is_load_bearing` leg, that pins `classification_unknown_treatment ==
  "APPLICABILITY_UNRESOLVED"` on every control, together with the `decision_state_governs_resolved_result` and
  `no_short_circuit` flags the effect text relies on.
- Before the 60-06 checkpoint, put the two readings to the developer as a finding: either a section in the D60-01
  finding record quoting both fields verbatim, or a named question. Do not adopt one reading by default.
- Phase 61's reader must apply the same reading the questions stated.

### WR60-03: the S5 leg passes with S5's value-form check deleted, so the SC3 value-form rule is not proven load-bearing

**File:** `tests/test_ems_v2_target_questions.py:494-500` (`test_the_value_forms_rule_is_load_bearing`), `:404-413`

**Issue:** the mutant changes a condition to `{"field": "owner", "state": "UNSET"}`, and it also returns
`raw + b'"owner"'`. The appended token pushes the `"owner"` count to 83, so S5's token-count half fires whatever the
value-form half does. SC3's actual property is "no fact has a value form other than the three states". Its check,
the first loop, could be deleted and every test would stay green. The 60-01 SUMMARY's RED evidence (the whole body
returning `[]`) does not show this, because it removed both halves at once.

**Reproduced (P4):** S5 was replaced by its count-only half. Output: `leg PASSED with value-form check deleted`. A
pure value-form mutant with no raw change gives `count-only S5 problems: []` against
`real S5 problems: ["S5: 'production' has the value form 'UNSET'"]`.

**Fix:** split the leg into two, one per sub-check, and assert the exact problem text of each:
```python
def mutate_form(doc, raw):
    _first_ruled(doc)["not_applicable_rule"]["conditions"][0]["state"] = "UNSET"
    return raw                      # count unchanged; only the value-form half can fire
def mutate_count(doc, raw):
    return raw + b'"owner"'         # doc unchanged; only the count half can fire
```
Better still, give each sub-check its own tag (`S5a`, `S5b`) in `COPY_RULES` so the table test covers them. The same
pattern applies to R4 (IN60-01).

### WR60-04: a notes file `none\n` records a spurious "notes" finding; an Other with notes `none\n` is accepted

**File:** `tests/test_ems_v2_target_classification.py:647-648` (`apply_answer`), `:602-618` (`record_answer`)

**Issue:** `apply_answer` strips one trailing LF from the selected file but reads the notes file raw. Then
`record_answer` compares `notes` with `"none"` exactly. 60-06 has the orchestrator write the notes file with the
Write tool. If it writes `none` followed by a newline:
- a state answer gets `see Finding F60-0N-1`, plus a "notes given with the selected state" finding whose verbatim
  text is `none\n`, which is a note the developer never gave;
- an Other answer with that file passes the `notes in ("", "none")` refusal, and creates an Other finding whose text
  is `none\n`, with no free text at all.

Both forms pass R1-R7. The rehearsal passes the literal `"none"`, so it never exercises this real-path form.

**Reproduced (P2):** owner UNKNOWN with notes `none\n` gives `owner notes line: ['**Free-text notes (verbatim):** see
Finding F60-05-1']` and `findings: [('notes given with the selected state', 'none\n')] problems: []`. tier Other
with notes `none\n` gives a second finding `('free-text answer (Other); no state set', 'none\n')` with `problems: []`.

**Fix:** treat the two files the same way, and refuse rather than normalise:
```python
notes = Path(notes_path).read_bytes().decode("utf-8")
if notes.rstrip("\n") == "none" and notes != "none":
    raise ValueError("notes file holds 'none' with a trailing newline; write exactly 'none'")
```
Add a rehearsal case that drives `apply_answer` through temp files: `none`, `none\n`, and Other with `none\n`.

### WR60-05: a notes finding that no section references passes R5 on a COMPLETE ruling, and the record renders

**File:** `tests/test_ems_v2_target_classification.py:784-801` (`_rule_r5`)

**Issue:** R5 checks that each section's `see Finding` names an existing notes finding. It does not check the
reverse: that every `notes given with the selected state` finding is named by exactly one answered section of the
same fact. Free text can therefore be added to the Findings of a COMPLETE ruling under the heading of developer
notes, for a fact whose section says `none`. Nothing flags it, the state stays COMPLETE, and `render_record`
proceeds. This is the "extra content" case of question 4. It sets no state, but it puts unruled text into the
verbatim ruling record.

**Reproduced (P8):** `### Finding F60-05-1 -- \`owner\`, notes given with the selected state` with the text `the
owner is X` was inserted into `_all("UNKNOWN")`. Output: `problems: [] state: COMPLETE`,
`render_record succeeds: True`.

**Fix:** in `_rule_r5`, build the set of `(fact, ordinal)` pairs referenced by answered sections. Then add `R5:
<label> is a notes finding no section references` for each KIND_NOTES item not in that set, and `R5: <label> is
referenced twice` for a repeated reference. Add the orphan form as a rehearsal case expecting `{"R5"}`.

### WR60-06: the schema's identity and path patterns accept a trailing newline, and the repository pattern accepts `..`

**File:** `schemas/ems_v2_target_classification.schema.json:21, 23, 28`

**Issue:** jsonschema evaluates `pattern` with Python `re.search`, and Python's `$` also matches just before a final
`\n`. So all of these validate:
- `commit` = the 40-hex sha plus `\n`;
- `repository` = the URL plus `\n`;
- `ruling_record` = the path plus `\n`.

`[A-Za-z0-9_.-]+` also admits `https://github.com/../..`. Today R9 pins the RiskMVP record's bytes, so the committed
record cannot carry these. But the schema is the contract the Phase 61 reader takes as its input shape (CONTEXT §
Integration Points), and `test_the_schema_rejects_a_bad_identity_shape` claims the shape is closed.

**Reproduced (P1):** `commit '48c7ef4b0b7\n' errors: 0`, `repository 'twg/RiskMVP\n' errors: 0`, `ruling_record + LF
errors: 0`, `repository ../.. errors: 0`.

**Fix:** keep the `$` patterns, which are portable across regex engines, and add a no-newline guard or a fixed length,
and refuse a `.` as the first character of a path segment.
```json
"commit": { "type": "string", "pattern": "^[0-9a-f]{40}$", "minLength": 40, "maxLength": 40 },
"repository": { "type": "string",
  "pattern": "^https://github\\.com/[A-Za-z0-9_-][A-Za-z0-9_.-]*/[A-Za-z0-9_-][A-Za-z0-9_.-]*$",
  "not": { "pattern": "\\n" } },
"ruling_record": { "type": "string", "pattern": "^\\.planning/phases/60-[a-z0-9-]+/60-[A-Z0-9-]+\\.md$",
  "not": { "pattern": "\\n" } }
```
Add each LF and `..` form to `test_the_schema_rejects_a_bad_identity_shape`, plus a schema mutant per guard in
`SCHEMA_MUTANTS`. The schema is a new Phase 60 file inside the Q9 pattern, so it can still change. But its
committed-blob test and the 60-02 SUMMARY record its current bytes, so the change needs its own commit and a note.

## Info

### IN60-01: R4's `recommended` check never fires alone; it is redundant with R6

**File:** `tests/test_ems_v2_target_classification.py:775-776, 934-937, 982-983`

The R4 leg and the `recommended_label` rehearsal both mutate a label to `KNOWN_TRUE (Recommended)`, which R4's
label check already catches. With the `recommended` check deleted, the R4 leg still passes (P5:
`R4 leg PASSED with recommended sub-check deleted`). A description or question containing "Recommended" is caught by
R6, because it must equal the generator.

The disarm half of every leg (`setitem(..., lambda: [])`) is close to tautological: the replaced rule is the only
emitter of its tag. The armed half carries the proof, so sub-checks under a shared tag need their own mutants
(WR60-03).

Either delete the redundant check or give it a mutant that only it catches, for example a `recommended` word added
to a section line R6 does not compare.

### IN60-02: `parse_question_sheet` accepts duplicate, misnumbered and unknown-fact sections, and a missing `multiSelect` line

**File:** `tests/test_ems_v2_target_questions.py:224-264`; `tests/test_ems_v2_target_classification.py:665-672`

The docstring says "ValueError on any line of another form", but:
- a later section silently overwrites an earlier one with the same name;
- `## F60-07 -- contains_customer_data` is accepted;
- `## F60-01 -- bogus` adds a ninth key;
- a dropped `- multiSelect: false` line is not noticed.

P6 shows a sheet with an edited first copy of F60-01 that parses to the generator value, so `write_ask_files`'s
`sheet[fact] == expected` passes. The harm is bounded: the ask files are written from `question_for`, not from the
sheet, and `test_the_question_sheet_is_the_generator_output` pins the sheet bytes.

Make the parser strict: check the number against `FACTS`, refuse a repeated name, and require all of `header`,
`question`, `multiSelect` and three options. Have `write_ask_files` also assert `SHEET_PATH.read_bytes() ==
render_question_sheet(doc)`.

### IN60-03: `apply_answer`'s only pre-write guard is an `assert`

**File:** `tests/test_ems_v2_target_classification.py:659`

`assert ruling_problems(after) == []` is removed under `python -O` or `PYTHONOPTIMIZE`, and then an R1-R7-failing
ruling would be written. The 60-06 command uses `-B`, not `-O`. Use `if problems: raise ValueError(...)`.

### IN60-04: between the ruling commit and the record commit, two tests are red by construction

**File:** `tests/test_ems_v2_target_classification.py:1352-1366`

D60-04 commits a COMPLETE ruling alone and writes the record afterwards (plan 60-07). In that window:
- `test_the_committed_record_matches_the_ruling` fails with `R8: the ruling is COMPLETE but the record is absent`;
- after `write_record` and before its commit, `test_the_record_presence_matches_head` fails, because the disk is
  present and the blob is absent;
- during the checkpoint itself, `test_the_ruling_on_disk_is_the_committed_blob` fails.

This is intended sequencing, not a fail-open. But any pytest run in those windows will show red, and it must not be
read as a STOP_NEW_RED_FINDING regression. State it in 60-06 and 60-07.

### IN60-05: duplicated helpers, a non-unique temp name and a magic number

**File:** `tests/test_ems_v2_target_questions.py:60, 316-319, 412, 433-434`;
`tests/test_ems_v2_target_classification.py:384-387, 898-899`

- `_atomic_write` and `_has_tag` are copied in both modules.
- `_atomic_write` uses the fixed name `<file>.tmp` with a plain `write_bytes`, so a stale `.tmp` from a killed
  writer is silently reused, and it sits inside the repository.
- The S5 message hard-codes `not 82` instead of `UNDEFINED_TOKEN_COUNT`.

Import the helpers from the questions module (TC already imports it), and format the message from the constant.

### IN60-06: the developer quotes in the finding record and the ruling paragraph are hard-coded and untested

**File:** `tests/test_ems_v2_target_questions.py:56-59, 77-82`

`FINDING_RULING` quotes "Finding, then ask state (Recommended)", and `WHAT_IT_STATES` restates D60-01. Both are
literals, and no test ties them to `60-DISCUSSION-LOG.md:39` (`**Selected (verbatim):** "Finding, then ask state
(Recommended)"`). They match today. Add a test that asserts the quoted option string occurs in the discussion log's
D60-01 selected line. The record also carries only the ruling's path, with no blob hash, so the Phase 61 reader's
tie to the ruling bytes rests on R9 being run, not on the record itself.

---

_Reviewed: 2026-11-21T17:51:20Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: deep_
