---
phase: 18-aa4-reuse-runtime-gap-classification
reviewed: 2026-09-13T00:00:00Z
depth: standard
files_reviewed: 8
files_reviewed_list:
  - src/hayes_verify/demo0_component_reuse_matrix.py
  - src/hayes_verify/demo0_runtime_gap_matrix.py
  - tests/test_demo0_component_reuse_matrix.py
  - tests/test_demo0_component_reuse_matrix_mutation_kills.py
  - tests/test_demo0_component_reuse_matrix_schema.py
  - tests/test_demo0_runtime_gap_matrix.py
  - tests/test_demo0_runtime_gap_matrix_mutation_kills.py
  - tests/test_demo0_runtime_gap_matrix_schema.py
findings:
  critical: 2
  warning: 5
  info: 1
  total: 8
status: issues_found
---

# Phase 18: Code Review Report

**Reviewed:** 2026-09-13
**Depth:** standard
**Files Reviewed:** 8
**Status:** issues_found

## Summary

Both governance modules (`demo0_component_reuse_matrix.py`, `demo0_runtime_gap_matrix.py`) are
built with real discipline: a pinned precedence predicate, a schema-plus-semantic-contradiction
writer, and an unusually thorough mutation-kill harness that already discloses four honestly-UNKILLED
"decorative" criteria in `18-MUTATION-LEDGER.md`. Those four disclosed findings are not repeated
here, per the review's scope instructions.

Reading past the disclosed findings, two additional defects were found that the existing mutation
harness does not exercise, because the harness only ever flips a criterion's *outcome value* as a
black box — it never checks whether the fact-deriving *function itself* can produce anything other
than its current answer from real repository facts. Both are exactly the class of defect this
review was asked to weight heavily: a predicate input that is decorative rather than load-bearing,
and a derived value that only inspects one of several real carriers.

Beyond those two, several fact-extraction functions in `demo0_runtime_gap_matrix.py` use naive
substring/co-occurrence heuristics that could, on a future source edit, produce a false favourable
(`SATISFIED`) reading without any test catching it — these are reported as warnings because they do
not currently mis-fire against the measured tree, but the detection method itself is unsound.

## Critical Issues

### CR-01: G2-C3's fact function is a hardcoded tautology — it can never be NOT_SATISFIED

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:1027-1053`

**Issue:** `representation_reachable_from_aa4_governed_surface` (criterion G2-C3, "is it reachable
from inside the AA4 governed surface rather than only from a Phase 7 adapter outside it?") does not
derive the path it checks from G2-C1/G2-C2's own finding, despite both this function's own docstring
("Classifies the carrier path found for G2-C1/G2-C2...") and the criterion's `checkable_form`
("classify the carrier path found for G2-C1/G2-C2...") claiming that it does:

```python
def representation_reachable_from_aa4_governed_surface(*, repository_root: Path) -> dict:
    module_rel_path = "src/hayes_verify/aa4_live_runtime.py"
    ...
    reachable = module_rel_path.startswith("src/hayes_verify/aa4_")
```

`module_rel_path` is a hand-typed literal, not a value threaded through from
`representation_carries_two_or_more_typed_sources`'s or
`representation_distinguishes_sources_by_type`'s actual result. Since the literal itself always
starts with `"src/hayes_verify/aa4_"`, `reachable` is `True` unconditionally (as long as the file
exists and is admitted authority) — the criterion cannot register `NOT_SATISFIED` for any reason
related to the question it claims to answer. If a future combining representation moved outside the
AA4 surface (or if G2-C1/G2-C2 stopped finding a combiner at all), G2-C3 would still silently report
`SATISFIED`, contributing to `GAP_STATUS_RULE`'s `ALL_SATISFIED` arm on stale, disconnected
evidence.

The existing mutation-kill suite (`M18-19` in `18-MUTATION-LEDGER.md`) does not catch this: it only
forces the criterion's *outcome dict* to the opposite value and checks that the gap's status moves —
it never asks whether the real function could ever produce that opposite value from real facts. This
is a different, unaddressed failure mode from the four already-disclosed "decorative" criteria
(`G1-C1`, `G1-C2`, `G3-C1`, `G3-C2`), which are genuinely load-bearing at the individual-criterion
level but happen not to move their gap's status today.

**Fix:** Thread the actual carrier path found by `representation_carries_two_or_more_typed_sources`
(its `facts`/citation) into G2-C3 instead of a literal, e.g.:

```python
def representation_reachable_from_aa4_governed_surface(*, repository_root: Path) -> dict:
    combiner_facts = representation_carries_two_or_more_typed_sources(
        repository_root=repository_root
    )["facts"]
    module_rel_path = "src/hayes_verify/aa4_live_runtime.py"  # still the only known carrier today
    citation = evidence_citation(
        module_rel_path, kind=ARTIFACT_PATH_CITATION_KIND, repository_root=repository_root
    )
    reachable = bool(combiner_facts.get("combined_in")) and module_rel_path.startswith(
        "src/hayes_verify/aa4_"
    )
    ...
```
so a G2-C1 `NOT_SATISFIED` (no combiner found) necessarily also drives G2-C3 to `NOT_SATISFIED`
rather than leaving it permanently `SATISFIED` on an unrelated literal.

### CR-02: A "set"-cardinality reuse row's classification is computed from only one of its several carriers

**File:** `src/hayes_verify/demo0_component_reuse_matrix.py:788-837` (see also `925-978`)

**Issue:** `row_inputs` computes every governance-relevant predicate input —
`carrier_classification`, `carrier_authority_admitted`, `aa4_governed_surface`, and
`hard_bound_to_frozen_target` — from a single path:

```python
discovered_paths = discovery_row["discovered_paths"]
carrier_path = discovered_paths[0] if discovered_paths else None
```

This is correct for a `cardinality="one"` declaration, but spec item 4 ("GitHub read-only client")
is declared `cardinality="set"` with three real, independent carrier files
(`src/hayes_verify/evaluator_families/github_branch_policy.py`,
`src/hayes_verify/evaluator_families/github_security_monitoring.py`,
`src/hayes_verify/pilots/github_collectors.py`). `discovered_paths` is sorted
(`demo0_component_discovery.py`'s resolvers all return `tuple(sorted(matches))`), so `carrier_path`
is silently pinned to whichever of the three sorts first — currently
`evaluator_families/github_branch_policy.py`. `frozen_binding_facts`, the carrier's
classification/authority admission, and `aa4_governed_surface` are all evaluated against that one
file only; the other two members of the declared set are never inspected for any of these facts.

Today none of the three files contains a `FROZEN_TARGET_TOKENS` hit (verified: `CTRL-039`,
`REPO-001`, `AA4-BLUTO-ONE-RUN-002`, `thirteen-key` are absent from all three), so the row's current
`REUSE_AS_IS` classification happens to be correct. But the defect is structural, not
data-dependent: if `github_security_monitoring.py` or `pilots/github_collectors.py` (either one
sorting after the first) ever became hard-bound to the frozen target, or had a different git
classification/authority-admission state than the first file, the row would keep reporting
`REUSE_AS_IS`/`GENERALIZE` based only on the alphabetically-first member — a silently favourable
misclassification that no test would catch, since
`test_every_row_classification_equals_the_predicate_applied_to_its_own_inputs` re-derives from the
same single-`carrier_path` field the production code stores, rather than independently checking all
declared members of a `set`.

**Fix:** For a `cardinality="set"` declaration, aggregate over every discovered path — e.g., treat
`hard_bound_to_frozen_target` as true if *any* discovered path hits `FROZEN_TARGET_TOKENS`, and
`carrier_authority_admitted`/`aa4_governed_surface` as the conjunction/union appropriate to the
governance question — rather than reducing the set to `discovered_paths[0]`:

```python
if discovered_paths:
    all_frozen_facts = tuple(
        fact
        for path in discovered_paths
        for fact in frozen_binding_facts(path, repository_root=repository_root)
    )
    hard_bound_to_frozen_target = bool(all_frozen_facts)
    aa4_governed_surface = any(p.startswith(AA4_SURFACE_PREFIXES) for p in discovered_paths)
    # carrier_classification / carrier_authority_admitted: worst-case over the set, e.g. admitted
    # only if every discovered path is individually admitted.
```

## Warnings

### WR-01: G1-C1's comment exclusion does not exclude docstrings, leaving the heuristic gameable

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:779-841`

**Issue:** `_function_code_text_excluding_comments` strips only `tokenize.COMMENT` tokens before
`launcher_validates_authorization_before_credential` (G1-C1) checks a function body for the
co-occurrence of an `"authoriz"` token and a `"credential"`/`"token"` token. A Python docstring is a
`STRING` token, not a `COMMENT` token, so it is never stripped. A function whose own docstring
*disclaims* doing an authorization check (e.g. `"""Does NOT validate authorization before returning
a token."""`) would still be read as evidence that it does, because the disclaiming text itself
contains both trigger words. This is exactly the failure mode the function's own docstring says it
guards against ("a code comment stating a path is NOT an authorization check must never be read as
evidence that it is one") — the guard only covers `#` comments, not the equally-plausible docstring
case. It does not currently mis-fire against `aa4_github_app_launcher.py` (verified: no function
there contains both tokens in any form), but the detection method itself is unsound.

**Fix:** Also exclude `ast.Expr` nodes whose value is a string-literal docstring (or, more simply,
strip all `STRING` tokens from `pieces`, not just `COMMENT` tokens, before the substring check) —
or, better, check the presence of tokens only in genuine code tokens (`NAME`, `OP`, non-docstring
`STRING`s used as values), never in a function's own docstring text.

### WR-02: G1-C2 misses a credential returned via a variable rather than a literal dict

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:844-886`

**Issue:** `launcher_produces_a_credential_or_token` only inspects `ast.Return` nodes whose
`.value` is itself an `ast.Dict` literal, and only that literal's own top-level keys. A function that
builds a credential dict in a variable and returns the variable —

```python
cred = {"token": issue_token()}
return cred
```

— would never be visited, because `node.value` is an `ast.Name`, not an `ast.Dict`. This criterion
exists specifically to catch whether the launcher *ever* produces a credential/token value; a false
`NOT_SATISFIED` here is the dangerous direction (hides a real capability that should have driven the
gap toward a more cautious status). It does not currently mis-fire (verified:
`aa4_github_app_launcher.py`'s only top-level `Return` dict literal carries no credential-shaped
key; the module's `envelope_detail` variable, which does carry a `"credential"` key, is referenced
by name rather than returned as a literal), but the AST walk's scope is narrower than the
criterion's own claim ("Walks every dict literal returned anywhere").

**Fix:** Resolve simple `Name` returns back to their nearest preceding assignment within the same
function (or, more conservatively, flag any `ast.Dict` literal anywhere in the function body that is
later returned by name, not only a `Dict` literal appearing directly in the `Return` node).

### WR-03: `criteria_pre_registration_commit` is a hand-typed literal with no enforcing check

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:1532`

**Issue:**

```python
"criteria_pre_registration_commit": "c548e0769c9b41b248b9d8ca5d4caabdc72bc8aa",
```

is a hand-typed commit hash embedded in every build of the artifact. It is not read from git, and no
test in the required-reading test files (nor `_semantic_contradictions`) verifies that this commit
actually exists, or that it is the commit that introduced `RUNTIME_GAP_CRITERIA`. It happens to be a
real, correctly-labeled commit today (confirmed via `git log --oneline -1
c548e0769c9b41b248b9d8ca5d4caabdc72bc8aa`), but a future rebase, squash, or cherry-pick that changes
this commit's hash would silently leave a stale, unverifiable citation in every future build with no
gate catching the drift — this is precisely the "hand-typed literal standing in for a derived value"
pattern the review brief calls out.

**Fix:** Either derive this value (e.g., `git log --format=%H -1 -- <path-that-introduced-the-block>`
at build time, with a frozen fallback for environments without git) or add a test that resolves the
hash via `git cat-file -t` / `git log` and asserts it exists and its commit message matches the
expected pre-registration commit.

### WR-04: `_test_is_collectable` accepts a same-named nested function, not only a module-level one

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:675-688`

**Issue:**

```python
return any(
    isinstance(node, ast.FunctionDef) and node.name == test_name for node in ast.walk(tree)
)
```

`ast.walk(tree)` visits every node in the module, including functions nested inside other functions
or inside classes — not just the module's top-level `FunctionDef`s. A test file containing
`test_name` only as a nested helper (inside another function, or as a plain method of a
non-`Test*`-prefixed class) would be reported "collectable" by this check even though pytest would
never actually collect it as `path::test_name`. This weakens the D18-13 evidence-citation guarantee
that a `test`-kind citation names a genuinely reachable test — the check's own docstring claims it is
"the structural stand-in for 'pytest would collect this node id'", which is only true for a
top-level match.

**Fix:** Restrict the search to `tree.body` (module-level statements) rather than `ast.walk(tree)`,
matching the "top-level function" language in the function's own docstring.

### WR-05: Several G3/G2 fact functions rely on brittle whole-file substring/co-occurrence checks

**File:** `src/hayes_verify/demo0_runtime_gap_matrix.py:926-1024, 1102-1141`

**Issue:** `representation_carries_two_or_more_typed_sources` (G2-C1),
`representation_distinguishes_sources_by_type` (G2-C2), and `blocked_run_persistence_is_fail_closed`
(G3-C2) each decide their outcome via plain substring presence over the whole file's source text
(`"type(value) is FrozenTargetBinding" in source`, `'gate5_outcome_value = "NOT_REACHED"' in source
and "sink_result" in source`, `name in (combiner_source or "")`), despite their own docstrings
describing something closer to structural tracing ("walks ... for a return path that reaches a
non-`PASS` outcome without a corresponding sealed-record write"). A substring check cannot
distinguish a genuine, reachable code path from the same text appearing in an unrelated comment, a
renamed/moved variable, or a coincidental identifier collision — an edit that changes surrounding
control flow without changing these literal substrings would leave the recorded outcome unchanged
even though the real fact had changed, in either direction.

**Fix:** Not blocking today since the substrings measured do correspond to real code in the current
tree, but consider tightening at least the G3-C2 check (the fail-closed criterion, the one most
directly tied to "never an inferred PASS") to inspect the actual `ast.If`/`ast.Return` structure
around the `NOT_REACHED` assignments rather than co-occurrence of two independent substrings anywhere
in a 1,300+ line file.

## Info

### IN-01: `AA4_SURFACE_PREFIXES` is duplicated across two modules with no drift guard

**File:** `src/hayes_verify/demo0_component_reuse_matrix.py:134-139`,
`src/hayes_verify/demo0_runtime_gap_matrix.py:1361-1366`

**Issue:** Both modules declare an identical four-element `AA4_SURFACE_PREFIXES` tuple. The
duplication is deliberately explained in `demo0_runtime_gap_matrix.py`'s own comment (avoiding a new
cross-module import so plan 18-04's frozen wave-3 declarations stay untouched), so this is not
flagged as a defect in itself. However, no test in either required-reading test file asserts the two
tuples stay equal, so a future edit to one (e.g., adding a fifth AA4 surface prefix) could silently
leave the other module's governed-surface classification out of sync with its sibling.

**Fix:** Add a cheap cross-module equality assertion (e.g., in
`tests/test_demo0_runtime_gap_matrix.py`: `assert demo0_runtime_gap_matrix.AA4_SURFACE_PREFIXES ==
demo0_component_reuse_matrix.AA4_SURFACE_PREFIXES`) so a divergence fails loudly instead of silently.

---

_Reviewed: 2026-09-13_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
