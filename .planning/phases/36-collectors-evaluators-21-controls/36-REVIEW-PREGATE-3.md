---
status: clean
reviewed_commit: 1e27cfa3ee64f31d2134df396e3d5bd64db1ea63
critical: 0
warning: 0
info: 3
scope: the K2 (470b60ad0b) to K3 change only, plus the pinned questions against the code at K3
---

# Phase 36 short confirmation pass (PREGATE-3)

**Provenance.** The reviewer (gsd-code-reviewer, read-only, no pytest, nothing in the repository
edited) was instructed to return its report as its final message. The orchestrator saved it here from
that message. Findings, figures and wording are the reviewer's. Scratch scripts are in the session
scratchpad `review-pregate-3/` (w1.py ids, w2.py 014, w3.py surrogates, w4.py parser, b1.py tallies,
fz.py fuzz, c1.py questions), outside the repository.

No Critical, no Warning, three Info.

## (A) Closure of PG2-WR-01..04

- **PG2-WR-01: CLOSED.** 161 runs on control 009: 23 odd ids x 7 placements (records only,
  observations only, both, the `observed_content` key only, and the pairs). The ids included `EV-1`,
  trailing space, trailing newline, lowercase, five digits, empty, `x`, Arabic-Indic and fullwidth
  digits, superscript and circled digits, a NUL suffix, int, None, list, tuple, dict, bool, bytes, a
  str subclass (well-formed and not), and well-formed ids absent from the other list. Result: 0
  exceptions, 0 schema errors, 0 UTF-8 errors, 0 non-conforming ids in `evidence_record_ids` or
  `evidence_citations`. Consistent renames to `EV-9999` and `EV-0000` give PASS with a clean bundle;
  `EV-0002` gives EVIDENCE_CONFLICTING with RECORD_ID_NOT_UNIQUE because that id is already used in
  another class (the existing uniqueness rule). The fuzz id phase ran 2,496 mutations over every class
  entry, every record and observation member and all 21 controls: 0 violations.
- **PG2-WR-02: CLOSED.** 4,636 rows across sizes 5, 10, 25 and the test size 3, EVERY and ANY,
  LINK_MINIMUM 1 and 2, with 21 odd node shapes (null, missing field, bool, float 1.0 and 1.5,
  negative, 10**30, numeric string, object, list, string, non-object node, `closingIssuesReferences`
  null/list/string, and 0).
  - Beyond the sample (1 and 3 extra nodes): the outcome always equals the sample-only reference; the
    leak string never appears; no schema error.
  - Inside the sample (every position): every unreadable shape gives UNSUPPORTED / EVIDENCE_MALFORMED;
    a readable shape is never refused.
  - Short and empty: fewer than N recorded gives EVIDENCE_INSUFFICIENT for every k below N, the empty
    list included. A short list with an unreadable last node gives EVIDENCE_MALFORMED.
  - FAIL detail: `mismatch_detail.observed` is exactly the first N counts (for example `[0,1,1,1,1]`
    at size 5), later out-of-sample counts of any type absent.
  - Reply shapes: `nodes` null, dict or string, a missing `pullRequests`, `repository` or `data`, a
    top-level list or null, and `pullRequests` as a list all give READ_PATH_ABSENT, stopped as
    EVIDENCE_MALFORMED.
  - Criterion side: SAMPLE_SIZE of 0, -1, True, False, a numeric string, None, 2.0, 5.5, a list or a
    dict gives CRITERIA_MALFORMED (or EVIDENCE_MALFORMED if a None node exists); `NOT_RULED` gives
    THRESHOLD_NOT_DEVELOPER_RULED. `_sample_of` called directly with such an N returns the whole list;
    it never widens a sample and never raises.
  - One cut: the unreadable check, `_verdict_of` and the FAIL detail all go through `_sample_of`.
    `_insufficient_evidence` deliberately uses the full length. No other emitted field reads
    `observed`; the in-memory bundle's uncut `observed` reaches no emitted field. The packet's
    hypothetical views never read 014 `observed`.
- **PG2-WR-03: CLOSED.** 265 runs on 009, 010, 012, 015, 018, 019 and 022, plus 013 and 042, with 32
  string values per control (lone high, lone low, reversed pair, valid pair, a surrogate inside longer
  strings, the boundary code points, edge spaces, NBSP, U+2028, 1999/2000/2001-character clip-boundary
  strings ending in or followed by a surrogate, and 700 or 2000 surrogates). Criterion `expected` and
  ruled values set to a surrogate give CRITERIA_MALFORMED. Every wrapper validates against the fixture
  schema and `json.dumps(w, ensure_ascii=False).encode("utf-8")` and a `json.loads` round trip
  succeed: 0 failures.
- **PG2-WR-04: CLOSED for every placement that names a ruling label at line start; one residual,
  PG3-IN-01 (Info).** Each of the three labels was placed before the item's ruling heading, right
  after the next item's heading, in the header, before the last item's ruling heading, inside a fenced
  block, in a whole-file CRLF record, after a duplicated heading, after the sentinel, and at end of
  file with and without a trailing newline; the same with the heading deleted. Each case is reported
  (P4, P5 or the existing body-grammar problem) and `checkpoint_state` reads PERFORMED; no selection
  is read from any of them. The committed unruled record reads NOT_PERFORMED, 0 problems, 25
  selections None. Records built with the helper's own `ruled_variant` read their selections with no
  P4 or P5 (all 25 ruled, LF and CRLF; with notes; "Other" with notes; one item only).

## New findings

No Critical or Warning.

**PG3-IN-01 (Info, reproduced): a misplaced ruling line is ignored when it does not begin at column
0.** File: `tests/demo3_criteria_gate.py:1487` (`line.startswith(_RULING_LINE_PREFIXES)`). A ruling
line placed before item A's `### Developer Ruling` with a prefix of two spaces, a tab, `> `, `- `,
U+FEFF, U+00A0, or a lowercased label gives `nsel=0 state=NOT_PERFORMED problems=[]` for each of the
three labels. The direction is fail-safe (no selection is read) but the line is neither read nor
reported. The line-start rule is a planner decision; reported as a fact. Fix, described: test the
stripped line or search for the label in the line.

**PG3-IN-02 (Info, reproduced, outside the K2 to K3 change): the wrapper echoes a caller-supplied
`control_id`.** File: `src/hayes_verify/demo3_control_evaluators.py:1000-1003` (`_wrapper_of`).
`evaluate_control` given a hand-built bundle whose `control_id` is a lone surrogate returns a wrapper
with that `control_id` and `input_problem` EVIDENCE_BUNDLE_MALFORMED that cannot be UTF-8 encoded;
`EMS-CTRL-9` is echoed and fails the schema pattern. The id comes from the caller, not from repository
content, and `evaluate_every_control` only passes registered ids; not reachable from acquisition data.

**PG3-IN-03 (Info): precedence for 014 with an unruled or unadmitted criterion.** With SAMPLE_SIZE
`NOT_RULED`, nodes `[1,null,1]` give EVIDENCE_MALFORMED, where three good nodes give
THRESHOLD_NOT_DEVELOPER_RULED. With a null beyond a ruled sample the result is PASS. This is planner
decision T-36-150, as 36-17 says. The packet's per-answer table is computed from the criterion gate
alone and does not claim to include evidence-quality stops.

## (B) New defects in the changed lines

- **Guards and totality.** Guard order is correct (`_status_outside_allow_list`, then
  `_evidence_ids_malformed`, then `_sample_node_unreadable`, then statuses and problem tokens). Every
  `globals()[...]` name resolves. `type(count) is int` correctly excludes bool. No exception in any
  run.
- **Tallies.** Clean: 10 PASS / 6 HUMAN_REVIEW_REQUIRED / 5 UNSUPPORTED. 16 mismatches: 16 FAIL. 126
  degraded: 126 UNSUPPORTED, 21 each of the six evidence-quality codes. All wrappers schema-valid and
  UTF-8 encodable. The clean 014 gives PASS at every offered size. No other control changed behaviour.
- **Mutation fuzz.** 51,254 mutations over three phases (2,496 id mutations; 21,336 mutations of the
  014 reply; 27,422 string or scalar leaves of every slot content), over 200,000 control runs: 0
  exceptions, 0 schema-invalid wrappers, 0 UTF-8 failures, 0 non-conforming citations, 0 PASS,
  HUMAN_REVIEW_REQUIRED or FAIL with a problem token or a non-ACQUIRED class status.

## (C) The questions

- Questions digest `2c948647815a6758ba49a54e8f0f3360d70155ef041c2250d94978f6190edf5a`: matches.
- Record sha256 `348d77cf3de4a772dfe71c51e3ff7950ffbf4c93680ca01f2fad4697e9e47fe3`: matches.
- Packet equals the renderer's output (67,114 bytes, sha256 `7e525da8...e9020`, no CR).
- **SAMPLE_SIZE_014.** "The first N pull request nodes of the recorded reply are taken in recorded
  order": exact now; nodes beyond N change nothing. The options "The sample is the first 5/10/25 pull
  requests": exact. "fewer than N recorded is EVIDENCE_INSUFFICIENT": exact for good nodes; if a
  recorded node is also unreadable the result is EVIDENCE_MALFORMED (known, measured, left as is).
  "while it is not ruled, EMS-CTRL-014 emits UNSUPPORTED with THRESHOLD_NOT_DEVELOPER_RULED": holds
  only if earlier gates pass; PG3-IN-03 is the K3 addition.
- **LINK_MINIMUM_014.** Question and both options exact; the unruled sentence carries the same
  earlier-gate qualification.
- **READING_014.** "With an empty sample the comparison does not match under either option": the
  aggregator does return MISMATCH for an empty list, but the control never reaches it. Measured:
  `nodes: []` with a ruled size gives UNSUPPORTED / EVIDENCE_INSUFFICIENT; with an unruled size
  THRESHOLD_NOT_DEVELOPER_RULED. Both options exact.
- **CRITERION_014.** Sentences exact for the K3 code. The packet line "fewer recorded is
  EVIDENCE_INSUFFICIENT" carries the same MALFORMED caveat. For 014, COMPARISON_NOT_COMPARABLE is no
  longer emitted for an unreadable sampled count (it is EVIDENCE_MALFORMED); no pinned sentence claims
  it is.
- No other sentence was made inexact by the K2 to K3 change.
