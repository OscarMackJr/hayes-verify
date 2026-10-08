---
status: issues_found
reviewed_commit: 470b60ad0bdbe79ea32f957066b3ea4436407db2
critical: 0
warning: 4
info: 8
total: 12
files_reviewed:
  - src/hayes_verify/demo3_control_collectors.py
  - src/hayes_verify/demo3_control_evaluators.py
  - src/hayes_verify/demo3_comparison_kinds.py
  - tests/demo3_criteria_gate.py
  - tests/test_demo3_pregate_refusals.py
  - docs/demo3/EVALUATOR_OUTPUT.schema.json
  - docs/demo3/ACQUISITION_OUTPUT.schema.json
  - .planning/phases/36-collectors-evaluators-21-controls/36-REVIEW-PACKET.md
  - .planning/phases/36-collectors-evaluators-21-controls/36-CHECKPOINT-CRITERIA-GATE.md
---

# Phase 36 confirmation review (PREGATE-2)

**Provenance.** The reviewer (gsd-code-reviewer, read-only, no pytest) had no tool able to create this
file and returned the report in its final message. The orchestrator saved it here from that message.
The findings, figures and wording below are the reviewer's. One orchestrator addition is marked as
such under PG2-WR-02. Scratch scripts are in the session scratchpad `review-pregate-2/`, outside the
repository.

Zero Criticals. Eleven of the twelve prior findings are CLOSED; PG-WR-08 is PARTIALLY CLOSED
(PG2-WR-04). Four new Warnings, one of which (PG2-WR-02) needs the developer before the gate. None is
a fail-open to a wrong PASS or FAIL.

## What was measured

- **Mutation fuzz:** 16,384 single-point mutations of the clean `acquisition_output` and
  `observed_content`, each run through all 21 collectors and evaluators (344,064 evaluations).
  Mutations were delete; replace with 19 hostile values (plus 8 byte values on bytes leaves);
  duplicate list entries; root replacement; re-key every injected record to every slot (also with the
  original omitted); swap contents; swap keys. `acquisition_output` holds tuples, so they were
  converted to lists first (the first run missed record bodies and was re-run).
- **Fuzz results:** zero exceptions; zero wrappers failing the fixture schema; zero
  PASS/FAIL/HUMAN_REVIEW_REQUIRED while the bundle carried a problem token; zero findings with a
  status outside ACQUIRED/ACQUISITION_INCOMPLETE; and, spying on `json.loads` and `decode`, zero
  parses of bytes whose digest did not match a record and observation.
- **Targeted attacks:** 588 status and entry-shape runs; 48 control-013 ruleset runs; 182 runs on
  020/021/079/039 replies; 373 output-value runs (45 values on 018, plus 328 on 019, 015, 010, 009,
  022); 3,024 hand-built bundle mutations; 160,104 differential comparisons of the string-method
  validators against the frozen schema; about 40 parser and record attacks; 10 guard-disarm
  mutations.
- **Digests:** the questions digest recomputes to
  `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a` and the committed unruled record
  sha256 to `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`. The committed packet
  equals the renderer's output byte for byte (66,609 bytes). All 25 label-to-value mappings map to
  exactly the contract values.

## Closure table

| Finding | Status | Fresh attack and result |
|---|---|---|
| PG-CR-01 | CLOSED | 18 odd status values (bytes, list, dict, padded, cased, NUL, zero-width, full-width, trailing newline, int, bool, float, empty, None) x 21 controls, plus 10 entry-shape variants x 21: no finding. The only findings came from a `str` subclass equal to `ACQUIRED`, which is legitimate. The collector token and the evaluator allow-list agree on all 12 statuses. |
| PG-CR-02 | CLOSED | 24 hostile ruleset shapes x EVERY and ANY: nested list, `conditions` or `ref_name` null, `include` null or nested, a 20,000-entry list, a 50,000-entry include. Every unusable tag-target ruleset is refused; non-tag rulesets with unusable includes are ignored. Residual: PG2-IN-01. |
| PG-WR-01 | CLOSED | About 80 replies for 020, 021 and 079, each file independently: null, absent, `{}`, error body, wrong type. Only published shapes reach HUMAN_REVIEW_REQUIRED or FAIL. |
| PG-WR-02 | CLOSED | 24 odd shapes for 039: junk reviewer members, absent or null `protection_rules`, multiple environments, `total_count` mismatch. Junk is refused; an environment without rules counts 0; `total_count` is ignored. |
| PG-WR-03 | CLOSED | The fuzz covers re-keying every record to every slot, with and without the original, plus source-variant attacks. Verification problems always stop before parse or decode. Residual: PG2-IN-03. |
| PG-WR-04 | CLOSED | 373 FAIL runs with empty, padded, NBSP, U+2028, U+3000, zero-width, BOM, NUL, 1999 to 3000 character and `sha256:`-like observed values: zero schema errors. The schema has no `maxLength` on these fields. Residuals: PG2-WR-03 and PG2-IN-02. |
| PG-WR-05 | CLOSED per R36-E9/R36-E6 | 013 and 079 emit `sha256:` over `canonical_text` (compact sorted JSON). The 013 digest equals sha256 of the compact JSON of the include list. It is stable per input but order-sensitive: a different include order gives a different digest. 042 also emits a digest. No secret repository string reached the output for 013. What the other controls emit is listed under (C). |
| PG-WR-06 | CLOSED | 160,104 comparisons of `_code_is_well_formed` and `_citation_is_well_formed` against the frozen `condition_code` and `applicability_rule_citation` shapes: 0 disagreements. Inputs included Arabic-Indic digits, a Latin capital with grave, full-width letters, NBSP, U+2028, U+3000, Kelvin sign, trailing newline, empty, length 400/401, `.`/`..` segments, non-ASCII hex. Control binding, the key allow-list and the EMS stamp without `control_id` were exercised. |
| PG-WR-07 | CLOSED | Duplicate ids in `records` only, `observations` only, the supplied class, shadowed-first, tuple-typed lists and non-string twins: all handled as intended. Ids differing by case or whitespace are distinct keys. A cross-class duplicate id with the same body is accepted; it is not credited across classes because selection is by slot. |
| PG-WR-08 | PARTIALLY CLOSED | The notes, heading, CRLF, tab, sentinel, reorder and second-body attacks are preserved or reported, and the committed record reads NOT_PERFORMED with no problems. One silent loss remains: PG2-WR-04. |
| PG-WR-09 | CLOSED | The three computed statements (S014, S013, S039) and all 42 shape rows match what the collectors and evaluators return. New inexactness is in the pre-existing SAMPLE_SIZE_014 sentence: PG2-WR-02. |
| PG-WR-10 | CLOSED | Each of ten new guards (`_status_outside_allow_list`, `_slot_is_bound`, `_repeated_record_id`, `_applicability_misbound`, `_code_is_well_formed`, `_needs_escape`, the digest list, `_tag_includes_of`, `_presence_of`, `_reviewer_totals_of`) was disarmed and each flips the scenario its test pins. |

### Tests per finding, all load-bearing by reading

Expectations are typed literals or computed by an independent schema, not by the code under test.

- **PG-CR-01:** `test_a_class_status_outside_the_contract_is_refused_for_every_control`,
  `test_the_collector_reports_a_class_status_outside_the_contract`,
  `test_the_evaluators_require_an_admitted_class_status`,
  `test_hostile_acquisition_output_never_yields_a_finding`.
- **PG-CR-02:** `test_control_013_never_drops_a_tag_ruleset`.
- **PG-WR-01:** `test_presence_reads_refuse_a_reply_of_the_wrong_shape`.
- **PG-WR-02:** `test_control_039_counts_only_published_shape_reviewers`.
- **PG-WR-03:** `test_content_is_bound_to_the_slot_its_phase_35_record_names`.
- **PG-WR-04:** `test_a_fail_detail_always_validates_against_its_own_schema`.
- **PG-WR-05:** `test_controls_013_and_079_carry_a_digest_reference_for_the_observed_value`.
- **PG-WR-06:** `test_an_applicability_record_is_bound_to_its_control`,
  `test_an_applicability_code_or_citation_is_validated_before_it_is_echoed`.
- **PG-WR-07:** `test_a_repeated_record_id_in_a_class_entry_is_refused`.
- **PG-WR-08:** `test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled`,
  `test_free_text_notes_cannot_displace_or_erase_a_selection`.
- **PG-WR-09:** `test_the_packet_states_reply_shapes_from_the_collectors_own_reading`,
  `test_the_packet_states_the_short_sample_and_unusable_include_behaviour`.

Two gaps in test strength:

- The S013 and S039 packet sentences are pinned only by literal presence in the packet. The
  behaviour behind them is covered by other tests, not by that one.
- No test has a record id that is consistently renamed to a non-`EV-NNNN` shape (PG2-WR-01).

## New findings

### PG2-WR-01 (Warning): non-conforming record ids reach `evidence_citations`, giving a schema-invalid wrapper

**File:** `src/hayes_verify/demo3_control_collectors.py:689` and
`src/hayes_verify/demo3_control_evaluators.py:867-871`

**Invariant violated:** the evaluator output must satisfy `evidence_record_id` = `^EV-[0-9]{4}$`.
The collectors never validate the Phase 35 output, which is the same premise as PG-CR-01. Ids are
echoed unvalidated.

**Reproduction** (`b03_ids.py`): rename EV-0001 consistently in `records`, `observations` and the
`observed_content` key, then run control 009.

```
'EV-1' ('PASS', ('CRITERION_MATCHED',)) problems [] ['EV-1'] SCHEMA-ERR
```

The same result holds for an id with a trailing space, an id with a trailing newline, a lower-case
id, a five-digit id, `'x'` and the empty string.

**Consequence:** a PASS (or FAIL or HUMAN_REVIEW_REQUIRED) wrapper the fixture and live schemas
reject. This needs a hostile or damaged Phase 35 output; the real output is schema-shaped.

**Minimal fix (not applied):** add a malformed token when a record's `evidence_record_id` does not
match `EV-NNNN`, or drop non-conforming ids from `evidence_record_ids`.

### PG2-WR-02 (Warning, needs the developer before the gate): control 014 reads every node, not the first N

**File:** `src/hayes_verify/demo3_control_collectors.py:598-609` and
`src/hayes_verify/demo3_control_evaluators.py:647`

**Invariant violated:** the SAMPLE_SIZE_014 question and packet say "The first N pull request nodes
of the recorded reply are taken". The collector reads and validates all nodes; only the comparison is
limited to the first N.

**Reproduction** (`a10_014.py`, `a11_014leak.py`), size 5, EVERY:

```
5 good + node without totalCount field beyond the sample -> UNSUPPORTED EVIDENCE_MALFORMED (READ_PATH_ABSENT)
5 good + node with totalCount null beyond the sample      -> PASS observed [1,1,1,1,1,None]
fail in sample + object totalCount beyond sample          -> FAIL detail.observed=[0,1,1,1,1,{"leak":"REPO-CONTROLLED-TEXT"}]
```

**Consequence:**

1. A malformed node beyond N refuses the whole control; a null beyond N is tolerated.
2. The FAIL detail and summary show out-of-sample counts of any JSON type. R36-E9 covers 013 and 079
   only, so this is not a ruling breach, but the detail names a sample the question never describes.

**Minimal fix (not applied):** read and show only the first N counts when a size is ruled, or reword
the question and packet to say that all nodes are read and shown. The reword changes a pinned
question, so it is a developer stop.

**Orchestrator addition (not the reviewer's).** Reproduced independently by the orchestrator at K2
with the test-only sample size 3 (`repro_pg2.py`, session scratchpad): three good nodes plus a node
with count 0 beyond the sample gives PASS with observed `[1, 1, 1, 0]`; plus a node without the field
beyond the sample gives UNSUPPORTED with `READ_PATH_ABSENT`; a failing node in the sample plus an
object-valued count beyond it gives FAIL with `mismatch_detail.observed` `[0,1,1,{"x":"REPO-TEXT"}]`.

### PG2-WR-03 (Warning): a lone surrogate in a repository string yields output that cannot be UTF-8 encoded

**File:** `src/hayes_verify/demo3_control_evaluators.py:705-716`

**Reproduction** (`a04_output.py`): `secret_scanning.status` set to a lone high surrogate (also 019,
015, 009, 022 with the matching field). The FAIL wrapper passes the schema, but
`json.dumps(w, ensure_ascii=False).encode('utf-8')` raises `UnicodeEncodeError`.

**Consequence:** the repository convention is `ensure_ascii=False`, so persisting that wrapper would
raise. R36-E6 hashes with `surrogatepass`, which shows the input class was considered for digested
fields. 013, 042 and 079 are digested and unaffected.

**Minimal fix (not applied):** in `_single_line`, escape any string containing a surrogate code point
(U+D800 to U+DFFF).

### PG2-WR-04 (Warning, test-side): a ruling placed outside its item's ruling section is silently ignored

**File:** `tests/demo3_criteria_gate.py:1469-1507` (`asked_item_problems`), `1553-1563`
(`checkpoint_state`)

**Reproduction** (`a12_misplaced.py`): put a full ruled body (option, notes and provenance lines)
inside item 009's block before `### Developer Ruling`, with the sentinel kept; or put it in the
header.

```
ruling lines BEFORE heading, sentinel kept   selA=None state=NOT_PERFORMED problems=[]
ruling lines in header                       selA=None state=NOT_PERFORMED problems=[]
```

**Consequence:** a genuine selection is neither read nor reported, and the record reads
NOT_PERFORMED. The direction is fail-safe (never read as ruled), but it contradicts the "never
silently lost" invariant of PG-WR-08. The header case is probably also caught by the
agent-authored-text comparison; the in-block case is not.

**Minimal fix (not applied):** report a problem for any `**Option selected (verbatim):**` line
outside a ruling body.

## Info

- **PG2-IN-01:** control 013 compares `target` exactly to `tag`. A ruleset with a differently cased
  or space-padded target and an unusable or non-matching include is dropped, so one good ruleset
  still gives PASS under EVERY (reproduced). GitHub's target values are lowercase, so it is rated
  Info.
- **PG2-IN-02:** `_DETAIL_MAX_LENGTH` no longer bounds `mismatch_detail` fields, because escaping now
  runs after clipping. A 2000-NUL value gives an observed field of 12,002 characters; the summary
  stays at 2000 and can cut mid-escape. The schema has no `maxLength`, so no schema failure
  (reproduced).
- **PG2-IN-03:** slot binding for plain classes depends on `source` embedding the slot id. That is a
  convention of the test fixture, not a Phase 35 contract: the acquisition schema only requires the
  `fixture:` prefix and no whitespace. Any acquisition whose sources omit the slot id is refused
  SLOT_RECORD_MISMATCH, which is over-refusal, not fail-open. The planner decision at
  `36-14-PLAN.md` line 56 is implemented as stated.
- **PG2-IN-04:** `_problem_tokens` reads a non-list `problems` (string, dict, None) as no problems. A
  hand-built bundle with `problems: "READ_PATH_ABSENT"` evaluates exactly as the clean baseline, so
  the same bundle with an empty `problems` list gives PASS or HUMAN_REVIEW_REQUIRED (16 of 21
  controls in the baseline, per the bundle-mutation run). It is not reachable from the collectors.
- **PG2-IN-05:** `_NOTES_LINE_RE` fails on a note containing a double quote, so an "Other" selection
  with such a note is reported "without free-text notes" (reproduced). It is a false problem in the
  safe direction.
- **PG2-IN-06:** `_needs_escape` uses `str.isspace`, which differs from ECMA-262 `\s` on U+FEFF. A
  value that starts or ends with U+FEFF passes Python's `jsonschema`, but an ECMA engine would reject
  it. Not reproduced under an ECMA engine.
- **PG2-IN-07:** the S013 sentence "With no tag-target ruleset the member list is empty..." is
  inexact for a ruleset whose `target` is absent or not a string. That is refused
  (READ_PATH_ABSENT), not empty (reproduced). The shape rows show `[7]` refused but no row shows this
  case.
- **PG2-IN-08:** the escaped form is ambiguous with a literal value: an observed value with a leading
  space and the text of that value already in double quotes render identically. Not reproduced as
  harmful.

## (C) Pinned sentences, facts only

**READING_014**

- Pinned: "With an empty sample the comparison does not match under either option."
- Computed: "A recorded sample shorter than the ruled size, an empty one included, stops at
  EVIDENCE_INSUFFICIENT before any comparison, for every offered SAMPLE_SIZE_014 value (5, 10, 25);
  no comparison runs over an empty sample."
- Measured: an empty sample gives UNSUPPORTED with EVIDENCE_INSUFFICIENT for all of 5, 10 and 25. No
  comparison runs, so no MISMATCH or FAIL.
- Read together, the two state different outcomes (a non-match versus a stop). The READING_014
  answer changes nothing for that case under either option, so the pair does not appear able to
  mislead the developer about what an answer causes.

**REVIEW_COUNT_039**

- Pinned: "An environment's count is the number of reviewers entries across its protection_rules."
- Computed: "Each reviewers entry is counted once, a repeated entry included. A reviewers member
  that is not an object carrying a reviewer object, a reviewers value that is not a list, a rule that
  is not an object, or a protection_rules value that is not a list is refused (READ_PATH_ABSENT,
  stopped as EVIDENCE_MALFORMED)."
- Measured: matches, apart from the omitted `environments` shape refusals, which the shape table
  shows. Together they do not mislead.

**The other 23 questions**

- Option labels and descriptions match behaviour.
- READING_013 and READING_039 "does not match" is accurate: an empty member list aggregates to
  MISMATCH, which gives FAIL.
- The one inexact sentence is SAMPLE_SIZE_014 (PG2-WR-02).
- The packet's "Sample: the first SAMPLE_SIZE_014 nodes in recorded order" has the same inexactness.

**What reaches `mismatch_detail.observed` and the summary now** (R36-E9 covers 013 and 079; R36-E6
covers file text)

- **Digest:** 013, 079 and 042.
- **Boolean text:** 009, 012, 015, 011, 017, 020 and 021 (the last four are `true`/`false` presence
  values).
- **Integer text:** 010, 019.
- **Raw repository status string**, clipped at 2000 characters and JSON-escaped only if empty,
  edge-spaced or containing control characters: 018, 022.
- **Compact JSON list of every node's `totalCount`**, including out-of-sample members of any JSON
  type: 014.
- **List of per-environment reviewer counts (integers):** 039.
