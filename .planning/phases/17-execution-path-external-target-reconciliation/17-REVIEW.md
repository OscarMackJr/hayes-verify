---
phase: 17-execution-path-external-target-reconciliation
reviewed: 2026-09-12T00:00:00Z
depth: standard
files_reviewed: 13
files_reviewed_list:
  - src/hayes_verify/demo0_execution_path_reconciliation.py
  - src/hayes_verify/demo0_external_target_criteria.py
  - tests/test_demo0_execution_path_reconciliation.py
  - tests/test_demo0_execution_path_reconciliation_mutation_kills.py
  - tests/test_demo0_execution_path_reconciliation_schema.py
  - tests/test_demo0_external_target_criteria.py
  - tests/test_demo0_external_target_criteria_schema.py
  - tests/test_portfolio_enforced_claim_gate.py
  - schemas/demo0_execution_path_reconciliation.schema.json
  - schemas/demo0_external_target_criteria.schema.json
  - generated/demo/demo_0_evaluator_code_manifest.json
  - generated/demo/demo_0_execution_path_reconciliation.json
  - generated/demo/demo_0_external_target_criteria.json
findings:
  critical: 0
  warning: 7
  info: 3
  total: 10
status: issues_found
---

# Phase 17: Code Review Report

**Reviewed:** 2026-09-12T00:00:00Z
**Depth:** standard
**Files Reviewed:** 13
**Status:** issues_found

## Summary

This phase is deliberately inert (no live evidence acquisition, `BLOCKED` target class, empty
`candidates`), and the test suite backing it is unusually thorough: the six section 8 answers are
independently re-derived in `test_each_answer_agrees_with_its_evidence` (never by calling the
module's own predicates), the mutation-kill harness proves nine named mutants are caught, and the
schema negative-control files prove every `additionalProperties: false`/`enum`/`allOf` rejection
actually fires. I found no BLOCKER-class defect — nothing here is observably wrong today, and
nothing constitutes a security or data-loss risk.

What I did find is a cluster of findings in the exact shape CLAUDE.md names as this project's
central failure mode: a claim, citation, or comment asserting something no executable check
actually verifies. None of these are wrong *today* (the underlying facts and citations currently
resolve to something true), but none of them would be caught if the underlying source drifted —
which is precisely the condition under which the T-1-19/T-1-22/T-1-07 defects this project's
CLAUDE.md was written about went undetected. I have ranked these as WARNING rather than BLOCKER
because none currently produces incorrect output, but several are one small, unrelated edit away
from silently doing so with zero test failure.

## Critical Issues

None found.

## Warnings

### WR-01: Two answer shortfall texts hardcode facts the module itself computes but never cross-checks against them

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:1284-1291` (`_answer_q3`) and
`src/hayes_verify/demo0_execution_path_reconciliation.py:1323-1340` (`_answer_q5`)

**Issue:** `_answer_q3`'s PARTIAL shortfall reads `"reads real local bytes, but from 2 fixed
candidate paths, with no revision pin..."` and `_answer_q5`'s YES shortfall reads `"...limited to
exactly two fixed candidate paths (README.md and .github/workflows)..."`. Both the count (`2`) and
the path names are typed as literal English text in the predicate function. The module already
computes the real answer mechanically — `_collector_raw_facts` derives `candidate_paths` from an
AST walk of `collect_repository_evidence`'s own `for` loop, and this is even carried into the
artifact as the `collector_candidate_paths` fact (`demo0_execution_path_reconciliation.py:1153-1161`)
— but neither `_answer_q3` nor `_answer_q5` reads that fact, and `ANSWER_CITED_FACTS["Q3"]`/`["Q5"]`
(lines 270, 276) do not include `collector_candidate_paths` at all. If `collect_repository_evidence`
ever gains or loses a candidate path, `collector_candidate_paths` would correctly update, but these
two shortfall strings would keep asserting "2" and "README.md and .github/workflows" verbatim, and
no test or schema check would fail: `test_each_answer_agrees_with_its_evidence` only re-derives the
Q3/Q5 *answer value* (YES/NO/PARTIAL) independently, never the shortfall prose, and the schema only
requires `shortfall` be a non-empty string when `demo_ready` is false.

**Fix:** Either interpolate the actual count/paths from `facts["collector_candidate_paths"]["value"]`
into the shortfall text at build time, or add `collector_candidate_paths` to
`ANSWER_CITED_FACTS["Q3"]`/`["Q5"]` and a `_semantic_contradictions` check that the shortfall text's
implied count matches `len(facts["collector_candidate_paths"]["value"])`.

### WR-02: Two scan-based facts always cite a fixed anchor line, not the line where the asserted evidence was actually found

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:1033-1049` (`_fixture_references_fact`)
and `src/hayes_verify/demo0_execution_path_reconciliation.py:1079-1095`
(`_closure_reads_ems_authority_fact`)

**Issue:** Both functions scan every file in `EVALUATE_CLOSURE_PATHS` for a marker (a
fixture/synthetic string, or one of `("registry/", "../ems", "applicability_authority")`), correctly
recording the aggregate `value` across all six files — but the returned `citations` always point at
one fixed anchor line elsewhere (`collectors.py`'s `Path(request[...])` call line, or
`orchestration.py`'s applicability-gate `Compare` line), regardless of which file the actual
string-constant hit came from. Today both facts happen to be empty/`False`
(`generated/demo/demo_0_execution_path_reconciliation.json`'s `facts.fixture_references.value == []`
and `facts.closure_reads_ems_authority.value == false`), so there is no live mismatch to observe —
but if a matching string ever appears in, say, `contracts.py` rather than `collectors.py`, the
citation would still resolve (the anchor line is real and in range) while pointing at unrelated code
that does not show the asserted fact. `test_every_answer_carries_a_resolving_citation`
(`tests/test_demo0_execution_path_reconciliation.py:729-742`) only checks that a citation *resolves*
(the file exists and the line number is in range) — it never checks that the cited line is the one
that produced the value. This is the exact WARNING-1 shape this repository's own
`test_portfolio_enforced_claim_gate.py` module docstring describes ("a real, collected, passing test
that never reads the table it claimed to check") applied to citations instead of test markers.

**Fix:** When a marker hit is found, record `(path, lineno)` of the actual matching `ast.Constant`
node and cite that, falling back to the anchor line only when `value` is empty/`False` (i.e., when
there is genuinely nothing more specific to cite).

### WR-03: `_evaluator_fixed_result_fact` silently uses "last Return wins" with no uniqueness check

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:894-908`

**Issue:** The function walks every `ast.Return` node in `evaluate_request` via `ast.walk(func)` and,
for each `Return` whose value is an `ast.Dict`, overwrites `state_node`/`rationale_node` whenever it
finds a matching key (`"evaluation_state"`/`"rationale"`). If the function ever gained a second
matching `return {...}` (e.g. an early-return branch added alongside the bootstrap fallback), this
would silently adopt whichever `Return` `ast.walk`'s traversal order visits last — not necessarily
the one actually executed for the case being reasoned about — with no assertion that exactly one
qualifying `Return` exists. Today `evaluate_request` (`src/hayes_verify/evaluators.py:6-27`) has
exactly one `return`, so this is currently safe, but the function makes no attempt to detect or
refuse the ambiguous case.

**Fix:** Collect all matching `Return` nodes and raise (or assert) if more than one is found, rather
than overwriting silently.

### WR-04: Dead constant `TARGET_IDENTIFIER_PATTERNS` is documented as the enforcement mechanism but never used

**File:** `src/hayes_verify/demo0_external_target_criteria.py:176-178` (definition) and
`src/hayes_verify/demo0_external_target_criteria.py:453-457` (docstring reference)

**Issue:** `TARGET_IDENTIFIER_PATTERNS` is built as the union of `_NAME_PATTERNS` (in
`NOT_AUTHORIZED_NAMES` order) and `_GENERIC_IDENTIFIER_PATTERNS`, and `name_confinement_violations`'s
own docstring says a string "may match no `TARGET_IDENTIFIER_PATTERNS` entry at all" — but the
function body never references `TARGET_IDENTIFIER_PATTERNS`; it iterates `NOT_AUTHORIZED_NAMES` and
`_GENERIC_IDENTIFIER_PATTERNS` directly instead (lines 473-484). The two produce the same matching
behaviour today, so this is not presently a correctness bug, but the named constant is dead code, and
its docstring citation is misleading: a future maintainer narrowing or widening
`TARGET_IDENTIFIER_PATTERNS` (believing it drives the check the docstring names) would have no effect
on the actual enforcement.

**Fix:** Either have `name_confinement_violations` iterate `TARGET_IDENTIFIER_PATTERNS` directly (with
the per-entry exemption logic adjusted to key off the pattern's originating name), or delete the
unused constant and fix the docstring to name the two constants actually consulted.

### WR-05: Q6's "digest field read" and "EMS authority reached" facts are bare string-constant presence checks, and the "independent" test re-derives the identical weak signal

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:1079-1095`
(`_closure_reads_ems_authority_fact`), `1116-1128` (`_digest_fields_read_by_closure_fact`), and
`tests/test_demo0_execution_path_reconciliation.py:656-675`

**Issue:** Both facts are computed by asking whether a marker string (a schema field name, or one of
`("registry/", "../ems", "applicability_authority")`) appears anywhere as an `ast.Constant` value (or,
in the test's version, anywhere as a raw substring of the file's text) inside the six closure files —
not whether the closure actually performs a `request["<field>_sha256"]`-shaped read or an equivalent
authority check. A comment, an error message, or an unrelated docstring that happened to mention
`"applicability_authority"` or a `_sha256` field name would be misclassified as "the closure reads
this", silently pushing Q6 toward YES/PARTIAL without genuine evidence. Because
`test_each_answer_agrees_with_its_evidence` (lines 656-675) re-implements the *same* substring-based
heuristic rather than a structurally different check (e.g. verifying an actual `Subscript` read), it
cannot catch this class of false positive — it is not an independent second measurement, it is the
same measurement written twice.

**Fix:** Tighten both facts to require the marker appear as an actual `request["..."]`
subscript/argument, not merely as any string constant anywhere in the file; if the substring form is
kept for tractability, say so explicitly in the fact's own `value`/citation rather than implying a
"reads" claim the check cannot support.

### WR-06: Section 7's citation (`SECTION_7_SOURCE`) carries no enforcing check at all, unlike sections 8 and 11 in the same phase

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:194-200`

**Issue:** `SECTION_7_SOURCE = {"path": SPEC_PATH.name, "lines": "158-171"}` is a hand-typed citation
into the spec for section 7's ten demo-eligibility conditions, carried into every `published_gap`
item's `section_7_conditions` field. Contrast this with sections 8 and 11 in the same two modules:
`load_section_8_questions` (this file, lines 700-748) and `load_section_11_criteria`
(`demo0_external_target_criteria.py:215-270`) both re-read the live spec at build time and *refuse*
(`ExecutionPathReconciliationRefusedError`/`ExternalTargetCriteriaRefusedError`) if the heading or
bullet text no longer matches verbatim, each backed by its own test
(`test_the_six_questions_are_quoted_verbatim_from_spec_section_8`,
`test_the_eight_criteria_are_quoted_verbatim_from_spec_section_11`). `SECTION_7_SOURCE` has no
equivalent: no function reads the spec's actual section 7 text, no test checks that lines 158-171
still contain a "## 7." heading or still enumerate ten items, and grep confirms
`SECTION_7_SOURCE`/`section_7_source` is otherwise only referenced as a plain dict key in one
reproducibility key-set assertion. Today lines 158-171 of
`DEMO-0 Current Authority and Supported-Control Reconciliation Specification.md` do genuinely contain
section 7's heading and ten conditions — but if the spec is ever edited (a line inserted above
section 7, a condition reworded or renumbered), this citation would go stale silently, with every
`published_gap` item's `section_7_conditions` field continuing to cite a now-wrong line range and no
test failing. This is the precise shape CLAUDE.md's own rule targets: a citation asserting a spec
location with no named executable check behind it.

**Fix:** Give section 7 the same treatment as sections 8 and 11 — read the live spec at build time,
verbatim-match the heading and the ten numbered conditions, and refuse on mismatch — or, if that is
judged out of scope for this phase, mark the gap explicitly (e.g. an `accept` note in the phase
decision record) rather than leaving it silently unlike its two siblings.

### WR-07: Only the forbidden-reach check uses the mechanically-derived closure; every other fact-gathering function and the tracked-byte-identity comparison scan the hand-declared `EVALUATE_CLOSURE_PATHS` tuple instead

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:1036, 1082, 1120, 1621`

**Issue:** The module's own docstring (lines 1-13) states "This module derives the `evaluate` import
closure mechanically from `hayes_verify.cli.main` (an `ast` walk, never a hand list checked with
`in`)". That is true only of `_closure_forbidden_reach_fact` (line 789), which calls
`derive_first_party_closure` fresh. `_fixture_references_fact`, `_closure_reads_ems_authority_fact`,
`_digest_fields_read_by_closure_fact`, and `compare_tracked_closure_to_baseline` (called from
`build_execution_path_reconciliation` at line 1621) all iterate the frozen `EVALUATE_CLOSURE_PATHS`
tuple instead of the freshly-derived closure computed earlier in the very same build function (line
1607). `EVALUATE_CLOSURE_MODULES` itself is never read anywhere outside its own definition and the
test suite. The only thing keeping `EVALUATE_CLOSURE_PATHS` truthful is an external pytest
(`test_the_evaluate_closure_is_derived_from_cli_main_and_pinned`); `build_execution_path_reconciliation`
/ `write_execution_path_reconciliation` perform no internal cross-check that the frozen list still
equals the live closure. If a first-party module were added to the real `evaluate` closure without
also updating `EVALUATE_CLOSURE_PATHS` in the same change, `execution_path.closure_modules` (freshly
derived) would show the new module, while `tracked_byte_identity` and the Q3/Q4/Q6 evidence scans
would silently omit it — no refusal from either writer, only a test failure if and when the test
suite happens to be re-run.

**Fix:** Derive the fact-scanning path list and the tracked-byte-identity path list from the same
`closure_repository_paths(closure, ...)` call `build_execution_path_reconciliation` already computes
at line 1608-1610, rather than from the separately-declared constant; or, if the constant is kept for
its "declared, reviewed" role, add an explicit refusal in `_semantic_contradictions`/the build
function when `set(closure_paths) != set(EVALUATE_CLOSURE_PATHS)`.

## Info

### IN-01: `--output` is silently ignored when combined with `--write-manifest`/`--manifest-check`/`--divergence-report`

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:1880-1913`

**Issue:** `--output` is declared outside the mutually-exclusive flag group, so
`--write-manifest --output foo.json` parses without error, but `--write-manifest`'s branch (lines
1887-1895) always writes to the hardcoded `EVALUATOR_CODE_MANIFEST_PATH`, ignoring `args.output`
entirely; the same is true for `--manifest-check` and `--divergence-report`. A user is given no
indication their `--output` value had no effect.

**Fix:** Either put `--output` inside (or make it conditionally validated against) the mutually
exclusive group, or emit a warning when `--output` is supplied alongside a flag that ignores it.

### IN-02: Non-atomic exists-check-then-replace in all three writers

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:428-450, 1809-1837` and
`src/hayes_verify/demo0_external_target_criteria.py:533-561`

**Issue:** `write_evaluator_code_manifest` (execution-path module) and both other writers check
`output_path.exists()`/rely on a preceding refusal, then later perform `os.replace(tmp_path,
output_path)`. Between the check and the replace, nothing prevents a concurrent process from creating
`output_path`; `os.replace` would then silently overwrite it. Given this repository's own documented
concern about concurrent runs colliding (`pytest`'s fixed `--basetemp`, noted in project memory), and
that `write_evaluator_code_manifest`'s whole purpose is to refuse ever moving the baseline once set,
this is a real (if low-probability, single-operator-workflow) gap.

**Fix:** Use `os.open` with `O_CREAT | O_EXCL` for the refuse-if-exists case, or accept the current
risk explicitly given the single-operator CLI usage pattern.

### IN-03: `collector_candidate_paths` fact is computed and shipped in the artifact but never consumed by any answer, gap, or citation

**File:** `src/hayes_verify/demo0_execution_path_reconciliation.py:1153-1161`

**Issue:** `collector_candidate_paths` is derived correctly (see WR-01) and included in
`extract_execution_path_facts`'s return value and the schema's required `facts` keys, but no answer
predicate reads it (`ANSWER_CITED_FACTS` never lists it) and no citation ever points into it. It is
schema-required, present in the committed artifact, and otherwise inert — background data rather than
evidence for any claim in the document.

**Fix:** No action required unless WR-01 is fixed by wiring this fact into Q3/Q5's text, in which case
this fact becomes load-bearing rather than inert.

---

_Reviewed: 2026-09-12T00:00:00Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
