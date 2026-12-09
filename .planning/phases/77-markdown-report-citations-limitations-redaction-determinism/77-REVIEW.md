---
phase: 77-markdown-report-citations-limitations-redaction-determinism
reviewed: 2026-12-08T00:00:00Z
depth: standard
files_reviewed: 10
files_reviewed_list:
  - src/hayes_verify/demo5_citations.py
  - src/hayes_verify/demo5_report.py
  - src/hayes_verify/demo5_labels.py
  - tests/test_demo5_citations.py
  - tests/test_demo5_report.py
  - tests/test_demo5_report_trace.py
  - tests/test_demo5_report_hygiene.py
  - tests/demo5_report_support.py
  - tests/test_demo5_purity.py
  - tests/test_demo5_labels.py
findings:
  critical: 0
  warning: 4
  info: 7
  total: 11
status: issues_found
---

# Phase 77: Code Review Report

**Reviewed:** 2026-12-08
**Depth:** standard (diff base `bef03936ef`)
**Files Reviewed:** 10
**Status:** issues_found

## Summary

Reviewed the citation module, the renderer and checker, the `cited_record_origins` extension of
`demo5_labels`, and the four new or extended test files plus the support module. I traced the
render path end to end: `_derivations`, then `_reverify`, then text assembly. I also traced the
checker path (`run_inputs`, then the lazy registry, then the per-claim resolve) against
`demo5_read_model.build_results` and `demo5_labels`.

No Critical finding. The render path fails closed everywhere I probed:
- an unknown file or run id, `..`, a drive path or an empty path half is refused by the
  closed-set `_record_bytes`;
- a value that could forge a claim is refused `REPORT_VALUE_UNSAFE`;
- a target-fetched digest that differs from the retained set is refused before any text exists;
- a slot left in a display is refused.

The claim regex cannot be split by any JSON-rendered value. No JSON value starts or ends with `*`,
and `**` and backticks are refused.

The four warnings share one theme. The guarantees hold for the **renderer over the fixtures**, but
three of them live only in the tests or in prose that the **checker** does not enforce. That matters
for Phase 78, which renders and checks real data. None of the four breaks a v7.0 requirement as
worded and ruled, so under the Q4 short route all four are cleanup-list candidates.

Ruled wording (D77-03, D77-05..09, the label texts) and R77-E1 (no `re.compile` in demo5 src) are
respected. Neither is raised as a finding. No carried cleanup-list row is re-reported. IN-01, GI-05
and IN-02/GI-01 were checked and are unchanged by this phase.

## Warnings

### WR-01: The checker cannot detect a false re-verification state

**File:** `src/hayes_verify/demo5_report.py:434-435`, `:587-633`
**Issue:** The D77-03 states `REVERIFIED` and `NOT_REVERIFIED` are plain structural text, not
claims. `claim_mismatches` rebuilds the registry through `_derivations` only. It never calls
`_reverify`, and it never looks at text outside a claim. Two failures follow:
- **A forged state passes.** Hand-edit a saved report so that `not re-verified: retained set not
  supplied` reads `re-verified against the retained set`. The checker returns `[]`, with or without
  a retained set.
- **A mismatching set passes.** Give the checker a retained set whose materialised text does not
  match a cited digest. The checker still returns `[]`, although `render_report` refuses the same
  inputs with `REPORT_RETAINED_DIGEST_DIFFERS`.

So the one statement in the report that asserts an external verification is the one statement the
trace checker cannot vouch for.

**Requirement broken:** none. D5TRACE-02's re-verification holds at render time, and
`test_a_retained_digest_mismatch_refuses_the_render` and its load-bearing leg enforce it. The two
strings are ruled structural lines (77-CONTEXT § Claude's Discretion), not values under D5TRACE-01.
This goes to the cleanup list. Phase 78 should not cite `claim_mismatches == []` as evidence that
the re-verification held.

**Fix:** in `claim_mismatches`, after building the registry:
- when `retained_set` is supplied, run `_reverify(package, retained_set, record_origins)` and report
  a refusal line on `ReportRefused`;
- whether or not it is supplied, compare the count of `REVERIFIED` and `NOT_REVERIFIED` suffixes
  with the count of target-fetched records in `record_origins`.

```python
results, reg, record_origins = _derivations(**inputs, fixture_manifest=..., retained_set=..., consumption=...)
try:
    _reverify(inputs["package"], retained_set, record_origins)
except ReportRefused as exc:
    problems.append(f"-1: refused: ReportRefused {exc.code}")
expected = REVERIFIED if retained_set is not None else NOT_REVERIFIED
fetched = sum(o == labels.ORIGIN_TARGET for os_ in record_origins.values() for o in os_)
if text.count("; " + expected) != fetched or (retained_set is None and "; " + REVERIFIED in text):
    problems.append("-1: re-verification state does not match the inputs")
```

### WR-02: Redaction and the no-percentage rule exist only as test helpers; the renderer prints record text unguarded

**File:** `src/hayes_verify/demo5_report.py:446-552` (verbatim store strings); `tests/demo5_report_support.py:224-242`; `tests/test_demo5_report_hygiene.py:117-133`, `:223-235`
**Issue:** The renderer prints several free-text store values verbatim:
- `target_repository`, `fixture_statement` and `known_limitations[*]`;
- `unresolved_condition`, `applicability_source`, `authority_gap_reason`, `input_problem` and the
  condition codes;
- `synthetic_controls_label`.

It refuses only a backtick and `**`. Two checks exist only under `tests/` and run only over the
seven fixture renders:
- the absolute-path, store-root and token detector, `redaction_problems`;
- the percentage detector, the imported `percent_problems`.

Nothing in `src` enforces either rule. Phase 78 renders the real v6.7 store, whose free-text values
were never fixture-measured for paths or percentages. A real `input_problem` or known limitation
holding a path would be printed, and the render would succeed. The CONTEXT left the in-code refusal
to the planner. The planner chose test-only, which leaves the real render guarded only if Phase 78
remembers to import a test helper.

**Requirement broken:** none in Phase 77. Both D5RED-01 and the D5SCH-02 Markdown clause are
enforced by a named test with planted controls over every fixture render, and the scope is
fixture-only. This is a cleanup-list item and an explicit Phase 78 obligation.

**Fix:** pick one:
- Phase 78's plan runs `support.redaction_problems(text, store_roots=[<real root>])` and
  `percent_problems(text)` over the real render before writing it. This is the cheapest option and
  needs no src change.
- Add an in-code refusal in `_claim` for the absolute-path class. It must not retype the token
  patterns (77-CONTEXT forbids that).

### WR-03: `claim_mismatches` returns `[]` for a text with no claims

**File:** `src/hayes_verify/demo5_report.py:613-633`
**Issue:** The checker checks only the claims it finds. An empty string passes. So does a report
whose claims were stripped to bare values, and so does one where a claim was malformed so that
`CLAIM_PATTERN_TEXT` no longer matches it (for example, the backticks dropped). Each returns `[]`.

The fixture tests cover this from outside:
- `test_every_printed_value_re_resolves` asserts that at least one derive claim and one store claim
  exist;
- `test_no_number_stands_outside_a_claim` asserts that no digit sits outside a claim.

The function itself carries neither guard. An outcome word left as bare text (`PASS`, `FAIL`)
would not be caught by either test.

**Requirement broken:** none. D5TRACE-01's named test does catch the fixture cases. This is a
cleanup-list item. It becomes a break only if Phase 78 uses `claim_mismatches(...) == []` alone as
its D5TRACE-01 evidence for the real render.

**Fix:** make the checker self-sufficient. Append a problem when `extract_claims(text)` is empty, or
when the text with its claims removed still holds a digit or an outcome display word. Alternatively,
require Phase 78 to run the same digit and section checks next to it.

### WR-04: A vacuous planted control in the claim-form parity test

**File:** `tests/test_demo5_citations.py:54-56`
**Issue:** The planted control builds `"X" + CLAIM_PATTERN_TEXT[1:]` and asserts only that it
differs from the two originals. That is true by construction whenever the pattern's first
character is not `X`, so it never exercises the parity predicate. The docstring
(`:5-6`, "a planted one-character change is shown to differ, so the equality is not vacuous")
overstates what the code proves. The real equality on `:49` is sound. This item concerns test
reliability under the CLAUDE.md "named check" discipline, not correctness of the src.

**Requirement broken:** none. D77-04 parity is enforced by `:49-53`. Cleanup list.

**Fix:** run the predicate on the plant, for example
`assert re.findall(planted, sample) != re.findall(citations.CLAIM_PATTERN_TEXT, sample)` over a
rendered claim. Or drop the plant and correct the docstring.

## Info

### IN-01: Docstring says twelve derivation names; there are fourteen

**File:** `src/hayes_verify/demo5_report.py:34` (vs `:108-125`)
**Issue:** "the twelve names of `DERIVATION_NAMES`". Plan 77-03 added `record_origin` and
`source_class`, which makes fourteen.
**Fix:** say "the names of `DERIVATION_NAMES`" without a count.

### IN-02: The retained-digest formula is duplicated

**File:** `src/hayes_verify/demo5_report.py:270-275` vs `src/hayes_verify/demo5_labels.py:319-322`
**Issue:** `_retained_digest_matches` re-types the `sha256(content_text.encode("utf-8"))` formula
of `_replaced_by_retained_set`. If one changes (encoding, normalisation), the origin rule and the
re-verification diverge silently.
**Fix:** expose one `labels.content_digest(record)` and call it from both.

### IN-03: `CitationRefused` escapes `render_report` beside `ReportRefused`

**File:** `src/hayes_verify/demo5_report.py:396-404`, `:308-309`, `:262`
**Issue:** An event name that fails `EVENT_FILE_PATTERN`, or a control or evidence id holding `/`,
`#` or a backtick, raises `citations.CitationRefused`, not `ReportRefused`. Both subclass
`ValueError` and both are coded, so the render fails closed. A caller catching `ReportRefused`
alone (Phase 78's wrapper) would miss them.
**Fix:** document both classes on `render_report`, or wrap `CitationRefused` into `ReportRefused`
with the same code.

### IN-04: The checker's derived counts are re-checked by the same code that produced them

**File:** `src/hayes_verify/demo5_report.py:194-225`, `:598-611`
**Issue:** The counts are computed in `_registry`, not in the read model. The checker re-runs the
same `_registry`, so a counting bug in it would print wrong and still check clean. The
pre-registered figures in `test_the_summary_counts_are_the_pre_registered_ones` and
`test_the_record_origins_printed_are_the_pre_registered_ones` cover the fixtures. This follows from
the D77-02 design, so it is noted, not disputed.
**Fix:** none required. Keep the pre-registered figures as the independent leg, and pre-register
the real figures in Phase 78 before its render.

### IN-05: Claim values are not Markdown-escaped

**File:** `src/hayes_verify/demo5_citations.py:51-58`; `src/hayes_verify/demo5_report.py:336-348`
**Issue:** JSON escaping keeps newlines out, so the document structure cannot be broken. Inline
HTML (`<img ...>`) and link syntax (`[x](http://...)`) inside a record string still render live
in a Markdown viewer. The values come from the run's own records, so the risk is low for a local,
non-promoted report.
**Fix:** cleanup list. If the report is ever served, escape `<`, `[` and `]` in the rendered value
in both renderer and checker, or render the value inside a code span.

### IN-06: The redaction detector's POSIX class needs two path segments

**File:** `tests/demo5_report_support.py:214`
**Issue:** `(?<![\w#:/.~-])/[A-Za-z0-9._~-]+/` requires a trailing `/`, so a one-segment absolute
path such as `/tmp` or `/srv` is missed. The full-store-root check covers the known roots. An
arbitrary absolute path inside record text (WR-02) would not be covered.
**Fix:** also match `/[A-Za-z0-9._~-]+(?=$|[\s"'),;])` with the same look-behind.

### IN-07: The `name not in DERIVATION_NAMES` test in the checker is redundant

**File:** `src/hayes_verify/demo5_report.py:620`
**Issue:** `_registry` and `_derivations` only ever insert those names, so `citation not in known`
already covers it. This is harmless, but `DERIVATION_NAMES` is maintained by hand and has already
drifted from its docstring (IN-01).
**Fix:** derive `DERIVATION_NAMES` from the registry keys in a test, or drop the redundant clause.

---

_Reviewed: 2026-12-08_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
