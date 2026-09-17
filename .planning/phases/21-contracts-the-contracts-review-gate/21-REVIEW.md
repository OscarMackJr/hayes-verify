---
phase: 21-contracts-the-contracts-review-gate
diff_base: 3fd2934734db54fc8e0ca15b889419c1e193f0a7
reviewed: 2026-09-17T00:00:00Z
depth: standard
files_reviewed: 7
files_reviewed_list:
  - src/hayes_verify/demo1a_contracts.py
  - src/hayes_verify/demo1a_profile_consumption_gate.py
  - src/hayes_verify/demo1a_checkpoint_ancestry.py
  - schemas/demo1a_contract_defs.schema.json
  - schemas/demo1a_target_contract.schema.json
  - schemas/demo1a_supported_control_profile.schema.json
  - schemas/demo1a_assessment_package.schema.json
findings:
  critical: 2
  warning: 3
  info: 1
  total: 6
status: issues_found
---

# Phase 21: Code Review Report

**Reviewed:** 2026-09-17
**Depth:** standard
**Files Reviewed:** 7
**Status:** issues_found

## Summary

This phase's own negative-control discipline (deepcopy-mutate-one-field, load-bearing
weakened-schema legs, RED-before-GREEN) is real and caught several regressions during
development (documented in the SUMMARY files). `demo1a_checkpoint_ancestry.py` is solid: its
ancestry precondition (`AncestryPreconditionError`) and its use of `is_ancestor` alone (never a
timestamp) are exactly what the module claims. The `additionalProperties: false` sweep is
complete — I independently re-walked all four schema files for every node carrying
`"type": "object"` and every node carrying a bare `"properties"` key without `"type": "object"`;
the latter set is exactly the documented if/then/else condition-only subschemas
(`$defs.approval`'s two `if` blocks, the RESULT-03 root conditionals, `$defs.control_result`'s
four `allOf` legs, `$defs.no_resolved_control_counts` / `no_unresolved_control_counts`), none of
which is a real document node, so the `_schema_object_nodes` test's own narrowing to
`"type": "object"` does not hide a violation in these four files.

Two Critical findings, however, are both instances of the review brief's central concern — a
constraint that reads as enforced but is not, on a refusal path:

1. The trailing-newline pattern-acceptance defect that `commit_sha`'s own docstring measures and
   closes (`minLength`/`maxLength` pinned to the pattern's exact length) is **not** closed for
   most of the shared `$defs` string fields that only carry a `pattern`. I reproduced this
   empirically against the actual schema fragments: `target_id`, `profile_id`, `binding_id`
   (`collector_id`/`evaluator_id`), `semantic_version` (`profile_version`/`control_version`),
   `evidence_source_class`, `condition_code` and `repository_relative_path` all validate a value
   with a trailing `\n` appended, with zero schema errors.
2. `demo1a_profile_consumption_gate.blob_at_commit` (and, through it,
   `profile_consumption_refusal`) proves only that a commit *object* exists in the local object
   database, never that it is reachable from any ref/branch. A commit built with
   `git commit-tree`/`hash-object` and never attached to a ref — i.e. never actually part of the
   repository's recorded history — passes as "committed." The module's own test suite
   demonstrates this: every "committed ruling record" fixture in
   `tests/test_demo1a_profile_consumption_gate.py`, including the positive-control test that
   asserts a profile is consumable, is built by `_commit_files_in_throwaway` calling
   `hash-object`/`mktree`/`commit-tree` with **no** `update-ref`/`checkout`/`branch` call anywhere
   in the file — the "fully ruled, consumable" commit in
   `test_a_developer_ruling_approval_citing_a_fully_ruled_committed_record_is_consumable` is
   itself a dangling commit.

Both are documented in detail below with line citations and concrete failure scenarios.

## Critical Issues

### CR-01: Trailing-newline pattern-acceptance bug closed for `commit_sha` only, open for seven other shared `$defs` fields

**File:** `schemas/demo1a_contract_defs.schema.json:21-27` (`target_id`), `:42-46`
(`semantic_version`), `:48-52` (`evidence_source_class`), `:53-57` (`condition_code`), `:58-62`
(`binding_id`), `:74-81` (`repository_relative_path`); also
`schemas/demo1a_supported_control_profile.schema.json:21-24` (`profile_id`)

**Issue:** `demo1a_contract_defs.schema.json`'s own `commit_sha` definition (lines 7-13) carries
this comment: *"minLength and maxLength are load-bearing beside the pattern: Python re lets `$`
match immediately before a trailing newline, so a pattern-only check accepts a 40-hex value
followed by a newline (measured 2026-09-17)."* That fix works for `commit_sha`, `sha256_hex`,
`calendar_date`, `control_id`, `run_id`, `evidence_record_id` and `utc_timestamp` only because
each of those pins `minLength == maxLength` at the pattern's exact matched length, so one extra
trailing character immediately exceeds `maxLength`.

The same fix was never applied to `target_id` (`minLength: 8, maxLength: 70` — a *range*, not an
exact pin), `semantic_version` (`maxLength: 32` only, no `minLength`), `evidence_source_class`
and `condition_code` (no length bounds at all), `binding_id` (no length bounds at all), or
`repository_relative_path` (`minLength: 1, maxLength: 400` — a range). `profile_id` in the
supported-control-profile schema carries no length bounds at all. For every one of these, a
value one character longer (the trailing `\n`) still falls inside the permitted length range (or
there is no range to fall outside of), so the same `$`-before-trailing-newline acceptance the
`commit_sha` comment explicitly names as a defect is open.

I reproduced this directly against the actual schema fragments with the installed
`jsonschema` package:

```
target_id  ("TARGET-ab\n", len 10, bounds 8-70)          -> 0 errors
profile_id ("PROFILE-ab\n", no bounds)                    -> 0 errors
binding_id ("abcd\n", no bounds)                           -> 0 errors
semantic_version ("1.0.0\n", bound maxLength 32 only)      -> 0 errors
evidence_source_class ("ABC\n", no bounds)                 -> 0 errors
condition_code ("ABC\n", no bounds)                        -> 0 errors
repository_relative_path ("a/b\n", bounds 1-400)           -> 0 errors
# control_id / run_id (exact-length pins), for contrast:
control_id ("EMS-CTRL-901\n", bounds 12-12)                -> 1 error ("too long")
run_id ("RUN-...\n", bounds 29-29)                          -> 1 error ("too long")
```

**Concrete failure scenario.** A `target_contract` document with
`target_id = "TARGET-abc\n"` validates with zero errors against
`demo1a_target_contract.schema.json` — the schema silently accepts a target identity carrying a
trailing control character, which is exactly the kind of "constraint that does not actually
constrain" this review was asked to weigh heavily, for the identity field CONTRACT-01's own
description calls "repository identity ... the commit SHA alone" and treats as load-bearing. The
same applies to `profile_id` (CONTRACT-02's own document identity), `collector_id`/`evaluator_id`
bindings, `control_version`/`profile_version`, and every `evidence_source_class`/`condition_code`
token threaded through the profile and package schemas. No test anywhere in
`tests/test_demo1a_target_contract_schema.py`, `tests/test_demo1a_supported_control_profile_schema.py`
or `tests/test_demo1a_assessment_package_schema.py` exercises a trailing-newline case for any of
these seven fields — only `commit_sha` got the fix and the regression test.

**Fix:** Pin `minLength == maxLength` at the pattern's exact matched length wherever the pattern
implies a fixed length (`target_id` cannot, since it is genuinely variable-length; `profile_id`
likewise). For the genuinely variable-length fields (`target_id`, `profile_id`,
`repository_relative_path`, `semantic_version`), replace the trailing `$` in the pattern with an
explicit non-newline-tolerant anchor, or add a second constraint that rejects any control
character, e.g.:

```json
"target_id": {
  "type": "string",
  "pattern": "^TARGET-[a-z0-9][a-z0-9-]{0,62}$",
  "minLength": 8,
  "maxLength": 70,
  "not": { "pattern": "\\n" }
}
```

(or, more directly, tighten the character class itself so `\n` cannot appear inside the matched
run and add the `commit_sha`-style length pin wherever the shape allows an exact pin).

---

### CR-02: `profile_consumption_gate`'s committed-ruling-record check accepts a dangling (unreferenced) git commit as "recorded"

**File:** `src/hayes_verify/demo1a_profile_consumption_gate.py:156-197` (`blob_at_commit`),
`:199-239` (`profile_consumption_refusal`)

**Issue:** `blob_at_commit` resolves `commit` via `demo1a_git_reader.read_commit`, which shells
out to `git cat-file commit <sha>` (`src/hayes_verify/demo1a_git_reader.py:347-376`). `cat-file`
reads any object present in the local object database, regardless of whether any ref points to
it. Nowhere in `blob_at_commit` or `profile_consumption_refusal` is `is_ancestor` (or any other
reachability check against HEAD or a branch) called. The module's docstring's own framing —
*"this module proves that path existed, as a blob, at that commit... proving a ruling was
*recorded* is this gate's whole job"* — overstates what is actually proven: it proves the object
exists in the repository's local object store, not that it was ever committed to a branch anyone
would call "the project's history."

This matters specifically because the whole point of D21-07/D21-08 is defense against exactly
the class of failure CLAUDE.md itself names in its own "Never re-open a genuinely-performed
checkpoint" / "Human checkpoints" sections: an agent (or anyone with ordinary local write access
to this repository's `.git`, which requires no push, no merge and no branch update) can run
`git hash-object -w --stdin` + `git mktree` + `git commit-tree` to synthesize a commit object
whose blob contains a fully "ruled"-looking `### Developer Ruling` section, entirely disconnected
from any branch — and cite that SHA in a profile's `approval.ruling_record.commit`.
`profile_consumption_refusal` will return `None` (consumable) for such a profile.

**This is not hypothetical — the module's own test suite proves it by construction.**
`tests/test_demo1a_profile_consumption_gate.py`'s `_init_throwaway` (lines 80-91) only runs
`git init` and sets identity config; `_commit_files_in_throwaway` (lines 94-134) only runs
`hash-object`, `mktree` and `commit-tree`. Neither function, nor any other code in that file
(confirmed by grep for `update-ref|checkout|symbolic-ref|branch` — zero matches), ever attaches
the resulting commit to a ref. Concretely,
`test_a_developer_ruling_approval_citing_a_fully_ruled_committed_record_is_consumable` (lines
274-279) builds its "fully ruled committed record" commit exactly this way and asserts
`profile_consumption_refusal(...) is None` — i.e. the test that is meant to demonstrate the
positive case for "a committed, genuinely-ruled record" in fact demonstrates that a dangling,
branchless commit object is accepted identically to one that is part of real history.

**Fix:** Require the cited commit to be reachable from a caller-supplied trusted ref (e.g. the
repository's HEAD or a specific `refs/heads/...` at the time of consumption), using
`demo1a_git_reader.is_ancestor(ruling_commit, head_commit, ...)` the same way
`demo1a_checkpoint_ancestry.pre_ruling_phase_artifact_commits` already requires ancestry
preconditions before trusting a commit. At minimum, disclose this as an accepted threat row (in
the shape T-21-18 already uses) rather than leaving the gate's own docstring claiming a stronger
guarantee than the implementation provides — right now this gap is undisclosed anywhere in the
phase's threat-model rows (T-21-10..T-21-18), unlike the deliberately-accepted "does not read
what the ruling says" limitation, which T-21-18 does disclose.

## Warnings

### WR-01: `ruling_record_problems`'s "NOT YET RULED" substring match can produce a false refusal on a genuinely-ruled record

**File:** `src/hayes_verify/demo1a_profile_consumption_gate.py:150` (`ruling_record_problems`)

**Issue:** `elif NOT_YET_RULED_SENTINEL in body:` is a plain substring test over the whole section
body. A developer's genuine, fully-ruled free-text notes that happen to discuss the sentinel
phrase itself — e.g. "Approved. This was NOT YET RULED as of the prior draft, but is now decided"
— would still trip `RULING_SECTION_NOT_YET_RULED`, causing `profile_consumption_refusal` to
refuse a profile whose approval is, in fact, genuinely and completely ruled. This fails closed
(no security exposure), but it is a real correctness gap for a check whose whole purpose is to
distinguish ruled from unruled text precisely, and a spurious refusal on real governance content
is exactly the kind of thing this repository's own CLAUDE.md warns is easy to get subtly wrong
around checkpoints.

**Fix:** Anchor the sentinel check to the position CLAUDE.md's own checkpoint template uses (a
line that *is* the sentinel, e.g. `^NOT YET RULED\s*$`, matching how `21-08-PLAN.md`'s skeleton
records an unruled item), rather than a bare substring match anywhere in the body.

### WR-02: Inconsistent duplicate-sort styling between the two semantic-problem functions

**File:** `src/hayes_verify/demo1a_contracts.py:208` (`profile_semantic_problems`, `sorted(duplicated)`)
vs. `:394` and `:419` (`package_semantic_problems`, `sorted(duplicated_evidence_ids, key=repr)` /
`sorted(result_control_ids, key=repr)`)

**Issue:** `package_semantic_problems` sorts by `key=repr` specifically so a `None` value (e.g. a
missing `control_id`) can be sorted alongside strings without `TypeError`, while
`profile_semantic_problems`'s `PROFILE_CONTROL_ID_DUPLICATED` block uses a bare `sorted(duplicated)`
over the same kind of value set. Both functions document that they run "only on a document that
has already passed [schema validation] with `[]`," so under the current calling contract this is
not reachable (schema validation guarantees `control_id` is always a pattern-matched string).
But the two functions are otherwise written as structural twins (the SUMMARY calls
`package_semantic_problems` "structurally parallel to `profile_semantic_problems`"), and this one
divergence is a latent `TypeError` trap if either function's precondition is ever relaxed (e.g. a
future caller passing a schema-invalid document by mistake, or the schema itself being weakened).

**Fix:** Use `key=repr` consistently in both functions, or add an explicit comment at the
`profile_semantic_problems` call site noting why it is safe to omit there.

### WR-03: `evidence_source_class` and `condition_code` carry no length bound at all

**File:** `schemas/demo1a_contract_defs.schema.json:48-57`

**Issue:** Every other shared string `$defs` entry in this file bounds length explicitly (even
the ones this review flags as CR-01 at least carry a `maxLength`, if not an exact pin).
`evidence_source_class` and `condition_code` carry only a `pattern` with no `minLength`/`maxLength`
at all, meaning an arbitrarily long token (bounded only by the surrounding JSON document's own
size limits, if any exist upstream) validates. This is inconsistent with the rest of the file's
own stated rigor and, combined with CR-01, means these two fields are the least-constrained
string values in the entire shared-defs vocabulary despite being closed, governance-controlled
enumerations by design ("a profile's closed, root-declared evidence-source-class vocabulary").

**Fix:** Add an explicit `maxLength` (the pattern's own `{2,63}` already caps the body at 64
characters including the first character — pin `maxLength: 64` to match, and add `minLength: 3`
to match the pattern's own minimum, closing the same newline gap CR-01 identifies for this field
in the same edit).

## Info

### IN-01: `document_sha256`/`canonical_json_bytes` monkeypatch seam is correctly implemented, but relies on an implicit contract with the caller

**File:** `src/hayes_verify/demo1a_contracts.py:349,359` (`package_semantic_problems`)

**Issue:** Not a defect — confirmed working as documented: `document_sha256(embedded_contract)`
and `document_sha256(embedded_profile)` are called as bare module-global names specifically so a
test that does `monkeypatch.setattr(demo1a_contracts, "document_sha256", fake)` observes the
change inside `package_semantic_problems` too. This is worth recording only because it is easy to
break silently: if a future edit imports `document_sha256` into another module and calls it via
that import (`from hayes_verify.demo1a_contracts import document_sha256`), the monkeypatch seam
described in the docstring (line 342-343) would silently stop working for that call site, with no
test failure to catch it unless the new call site is itself covered by an equivalent
monkeypatch-based test. No action needed now; flagged for awareness only.

---

_Reviewed: 2026-09-17_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
