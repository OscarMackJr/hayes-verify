---
phase: 75-disclosure-semantics-gate
plan: 03
subsystem: planning-records / governance tests
tags: [D5SEM-02, semantics-checkpoint, recorder, record-rules, shards]
requires:
  - tests/test_demo5_semantics_draft.py (render_draft_markdown, CLUSTER_IDS, CONTESTED_CLUSTER_IDS, UNCONTESTED, BANNED_WORD, DRAFT_JSON_PATH, DRAFT_MD_PATH)
  - tests/v6_closing_packet.py (blob_at)
  - 75-DRAFT-semantics-table.json and .md as committed at 697db716708f84ed510ffe1a2c0df02198515cfa
provides:
  - tests/test_demo5_semantics_checkpoint.py (question constants, asked_question, questions_at, git_draft_at, print_question, derive_status, build_record, write_record, record_problems, RECORD_RULES, sitting_problems, ruled_rows, in-memory rehearsal)
affects:
  - tests/suite_shards.json (shard-1)
  - tests/suite_estimates.json
tech-stack:
  added: []
  patterns: [pure literal question constants read at a commit with ast.literal_eval, rules tuple blinded by omission, in-memory draft_at/texts_at over fake commits]
key-files:
  created:
    - tests/test_demo5_semantics_checkpoint.py
  modified:
    - tests/suite_shards.json
    - tests/suite_estimates.json
decisions: []
metrics:
  completed: 2026-12-06
  tasks: 2
  files: 3
---

# Phase 75 Plan 03: semantics checkpoint machinery Summary

This plan adds the machinery for asking and recording the D5SEM-02 ruling. Each question is computed from the
committed draft and from question constants read at a cited commit. The recorder takes answers from a JSON file and
refuses text the record grammar cannot carry. Twelve record rules check each record. `derive_status` keeps
partial, alternative, typed and noted answers unruled until they are confirmed. `ruled_rows` counts a row as ruled
only when the record's draft commit shows the identical row. All of it was rehearsed in memory over answered forms
on fake commits (`"d"*40`, `"c"*40`, `"e"*40`). The developer was asked nothing. No checkpoint record was written:
`ls .planning/phases/75-disclosure-semantics-gate | grep -c CHECKPOINT` prints 0. No test file holds a ruling. The
ruling itself is plan 75-04, and its checkpoint is blocking. It is never approved automatically, whatever U1 or
`workflow.auto_advance` says.

## Commits

- `9d19f4b10b2937ec56b945f00932e117895760f0`: `test(75-03): semantics checkpoint questions, recorder and record rules, rehearsed over answered forms (D5SEM-02, D75-10..12)`.
  Name-status: `A tests/test_demo5_semantics_checkpoint.py`, `M tests/suite_estimates.json`,
  `M tests/suite_shards.json`, and nothing else. Porcelain after the commit: 266, equal to PORC0.
- This SUMMARY: `docs(75-03): summary`, committed alone.

## RED requirement

No RED requirement in this plan (agent pick, not a ruling): the rehearsal is written after the functions, so it
cannot show a genuine assertion-failure RED. Its negative evidence is the 12 per-rule load-bearing legs and the
refusal tests, each observed reporting its plant.

Parametrized outcome lines of `test_each_record_rule_is_load_bearing` (`-v`, `.exit` 0, `12 passed, 12 deselected
in 0.37s`):

```
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[H1] PASSED [  8%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[D1] PASSED [ 16%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[Q1] PASSED [ 25%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[O1] PASSED [ 33%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[S1] PASSED [ 41%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[T1] PASSED [ 50%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[U1] PASSED [ 58%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[R1] PASSED [ 66%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[V1] PASSED [ 75%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[N1] PASSED [ 83%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[M1] PASSED [ 91%]
tests/test_demo5_semantics_checkpoint.py::test_each_record_rule_is_load_bearing[G1] PASSED [100%]
```

Each leg checks that the clean record reports nothing. It then checks that the planted record reports problems only
under its own code. With that rule left out of the tuple, the planted record must report **no problem at all**. That
is stronger than "not reported under that code", because it shows no other rule catches the plant. A scratch run
printed what each plant reported, with all rules and then blinded:

| Code | Form | Plant | Reported | Blinded |
|---|---|---|---|---|
| H1 | all adopt | date sentence removed | `H1: no answer-date sentence` | `[]` |
| D1 | all adopt | draft sha256 zeroed | `D1: the draft sha256 differs` | `[]` |
| Q1 | all adopt | "Cluster C1: is" -> "was" | `Q1: C1 question differs` | `[]` |
| O1 | all adopt | one description changed | `O1: C1 options differ` | `[]` |
| S1 | all adopt | Selected line doubled | `S1: C1 has 2 **Selected (verbatim):** lines` | `[]` |
| T1 | all adopt | `typed` on an offered label | `T1: C1 answer type 'typed'` | `[]` |
| U1 | all unruled | `adopted` on `Leave unruled` | `U1: C1 status 'adopted'` | `[]` |
| R1 | all adopt | R002 dropped from C2's rows | `R1: C2 rows covered differ` | `[]` |
| V1 | all adopt | EXCL section dropped (in neither list) | `V1: EXCL appears 0 times` | `[]` |
| N1 | all adopt | unruled line `none` -> `C1` | `N1: the unruled line differs` | `[]` |
| M1 | all adopt | the marker inserted in Source | `M1: marker 'agent pick'` | `[]` |
| G1 | all adopt | a CR inserted in Source | `G1: a CR` | `[]` |

Refusal evidence (`test_an_uncarriable_answer_is_refused_at_record_time`): `build_record` raises `RecordRefused`
for a CR, a typed literal backslash-n, a code fence, and U+0007, each in `selected` and in `notes`. An LF is written
as the visible `\n`, and that record has no problems. `write_record` returns 1 for an answers file holding a CR and
creates no file. It also returns 1 for an existing out path and keeps that file's bytes.

## Parametrized outcomes

Full file, single-file run: `.exit` 0, `24 passed in 0.67s`. That is 8 test defs:
- `test_the_record_rules_hold_over_answered_forms`, parametrized over the six forms (all_adopt, all_unruled,
  alternatives, partial, typed_multiline, notes_on_adopt). All six pass. Each form has no record problem and no
  sitting problem, and `ruled_rows` gives the unruled set the plan states. In the partial form that is every row
  outside C1, C3 and UNCONTESTED, plus X01-X08.
- `test_each_record_rule_is_load_bearing`, parametrized over the 12 codes. All 12 pass (above).
- Six unparametrized tests pass: banned word, one question per cluster, coverage, two sittings, notes on adopt, and
  uncarriable answers.

## Shard

`lightest_shard` returned **shard-1** (2992.53 s). The room rule holds. The recorded count is 57, and the AST floor
is 40 + 8 = 48. `tests/test_demo5_semantics_checkpoint.py` was inserted into shard-1's `files` in sorted order,
between the disclosure test and the draft test. The estimates entry was inserted as text, sorted by path:
`{"path": "tests/test_demo5_semantics_checkpoint.py", "seconds": 0.67, "summary_line": "24 passed in 0.67s"}`.
`git diff` showed one added line in suite_shards.json and only the new five-line entry in suite_estimates.json.
`.before.bytes` copies were taken under SCRATCH and were not needed.

## Verify

- Task 1 verify printed `11 ['H1', 'D1', 'Q1', 'O1', 'S1', 'T1', 'U1', 'R1', 'V1', 'N1', 'M1', 'G1']` and
  `adopted | amendment requested (unconfirmed) | unruled`. `ruff check` printed `All checks passed!` and
  `ruff format --check` printed `1 file already formatted`, both on this file only. The file is ASCII only, with no
  line over 100 characters.
- Verify set, one background process. It omits `tests/test_v67_outcome_record.py` per R75-01b.
  `.exit` 0, **`151 passed in 74.82s (0:01:14)`**.
- `^def test_` count 8. The monkeypatch/sys.modules/importlib grep prints 0. The CHECKPOINT count is 0.

## Signatures as committed

- `def print_question(cluster: str, draft_commit: str, questions_commit: str, out_path: Any) -> None:`
- `def write_record(answers_path: Any, out_path: Any) -> int:`

## Agent picks (not rulings)

Each item is an agent pick (not a ruling):
- the option labels and alternatives in the plan's table, and every description;
- treating any alternative, typed answer or notes as `amendment requested (unconfirmed)`, so a note on
  `Leave unruled` also counts as an amendment (fail closed);
- the record file name `75-CHECKPOINT-SEMANTICS-S<k>.md`;
- the EXCL question;
- the C6 alternative `NOT_EVALUATED under BLOCKED as blocked`;
- dropping the RED requirement for this plan;
- the rule codes H1, D1, Q1, O1, S1, T1, U1, R1, V1, N1, M1 and G1;
- the question layout `<lead> Rows: [<items>]. <tail>`, and the `**Amendment requested:**` line in every record;
- refusing empty-string notes, so notes must be null or non-empty text.

## Deviations from Plan

1. **[Rule 2 - missing functionality] A fifth pure-literal constant, `CONFIRM_FORM`.** The CONFIRM questions need a
   lead, labels and descriptions that `questions_at(commit)` can read back for rules Q1 and O1. The plan's four
   constants are keyed by the 11 clusters, and `len(CLUSTER_OPTIONS) == 11` is an acceptance criterion. So the
   CONFIRM texts sit in `CONFIRM_FORM`, which holds `lead`, `lead_excl`, `options` and `descriptions`.
   `QuestionTexts` has a fifth field, `confirm`, and `questions_at` reads all five assignments.
   `test_the_questions_and_options_never_spell_the_banned_word` checks that parsing this file's own source returns
   `CURRENT_TEXTS`.
2. **The CONFIRM-EXCL lead lists every current entry.** The plan says the lead lists the changed entries. The
   single `asked_question(cluster, draft, draft_commit, texts)` signature carries no earlier draft. So the lead says
   that the exclusions were redrafted, and the question lists every current entry, the changed ones included.
   `sitting_problems` still refuses a CONFIRM-EXCL when no entry changed.
3. **The load-bearing blind leg is stronger than written.** It asserts that the planted record has no problems at
   all once the rule is left out, not only none under that code.
4. **`derive_status` takes `texts=CURRENT_TEXTS` as an optional fourth parameter.** Rules U1 and N1 can then judge
   a record against the labels at its own questions commit.

No STATE.md, ROADMAP.md or REQUIREMENTS.md edits were made, and no gsd tracking call was run, as the dispatch
required.

## Known Stubs

None. `write_record` and `print_question` read real commits through `blob_at`. In tests they run only on the
refusal paths, under `tmp_path`, because no committed questions blob existed before this commit.

## Threat Flags

None. The only write path is `write_record`. It opens its file with exclusive create (`xb`), after validation in
memory, and only at a path the orchestrator gives it. T-75-20 covers that path.

## Self-Check: PASSED

- FOUND: tests/test_demo5_semantics_checkpoint.py
- FOUND: commit 9d19f4b10b2937ec56b945f00932e117895760f0
