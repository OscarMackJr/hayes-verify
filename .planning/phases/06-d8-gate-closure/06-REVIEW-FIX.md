---
phase: 06-d8-gate-closure
fixed_at: 2026-08-31T00:00:00Z
review_path: .planning/phases/06-d8-gate-closure/06-REVIEW.md
iteration: 1
findings_in_scope: 12
fixed: 10
partially_fixed: 1
skipped: 1
out_of_scope: 4
status: partial
suite_before: 749 passed
suite_after: 763 passed
untracked_before: 250
untracked_after: 250
---

# Phase 6: Code Review Fix Report

**Source review:** `.planning/phases/06-d8-gate-closure/06-REVIEW.md`
**Iteration:** 1
**Scope:** CR-01..CR-04, WR-01..WR-08 (12 findings). The four IN-* findings were out of scope.

**Summary**

| | Count | Findings |
|---|---|---|
| Fixed | 10 | CR-01, CR-02, CR-03, CR-04, WR-01, WR-02, WR-05, WR-06, WR-07, WR-08 |
| Partially fixed (gate fixed, prose flagged) | 1 | WR-03 |
| Skipped, needs human disposition | 1 | WR-04 |
| Out of scope, untouched | 4 | IN-01, IN-02, IN-03, IN-04 |

**Full suite:** 749 passed before → **763 passed, 0 failed** after (14 new tests). No skips; the
known-flaky `test_injected_fsmonitor_config_cannot_execute_a_program` did not skip on any run.

**Working tree:** 250 untracked paths before and after; the same 9 modified tracked paths before and
after; nothing left staged. Every commit was staged by explicit path — no `git add -A`/`.`/`-u`, no
`git clean`/`reset`/`stash`/`checkout --`, no `ruff check --fix`, no repo-wide ruff.

**Governance records:** no `*-SUMMARY.md`, no `docs/` record and no `.planning/` file was modified in
any commit (`git diff 96b274e060..HEAD -- docs/ .planning/` is empty). `git diff --quiet` still exits
0 on `schemas/aa4_one_run_authorization.json`, `schemas/aa4_ctrl039_target_binding.json`, and
`schemas/aa4_d8_closure_record.json`. No ruling was authored, inferred, recorded, or altered.

---

## The governing constraint

Every finding in scope was a gate that failed to enforce what its name implied. In every case the
fix strengthened the gate. The most consequential instance:

**CR-01/CR-02 changed how the real record classifies, and that was the point.** Before the fix, both
Phase 6 checkpoint classifiers returned `PARTIAL` on the committed `06-07-SUMMARY.md` — "a ruling
was partly given" — for two judgements on which nothing was given. After correctly bounding the
section slice, both return `NOT PERFORMED`, which is exactly what that record's own prose says
happened. The record was not touched; the gate was corrected to read it honestly.

Measured, before and after:

```
                                pre-fix      post-fix
D4-15 classifier on 06-07-SUMMARY.md    PARTIAL   ->  NOT PERFORMED
D5-13 classifier on 06-07-SUMMARY.md    PARTIAL   ->  NOT PERFORMED
D4-15 section slice                     13589 of 20292 chars  ->  374 chars
```

---

## Fixed

### CR-01 — `_ruling_section` ran to end-of-file, so an unruled judgement classified as RULED

**Commit:** `455cadff80`
**Files:** `tests/test_d8_closure_checkpoint_d4_15.py`, `tests/test_d8_closure_checkpoint_d5_13.py`

Bounded the section at the next `## ` heading in both files, so every downstream predicate sees only
text belonging to the judgement it claims to. Applied separately to each file; plan 06-06 prohibits
merging them, and the one-way `RULING_HEADING` import was preserved (the D4-15 file uses a synthetic
sibling heading in its controls rather than importing its sibling).

**Regression tests added:**
- `test_the_ruling_section_stops_at_the_next_level_two_heading` (both files)
- `test_the_real_phase_six_summary_records_no_ruling_on_this_judgement` (both files)
- `test_the_two_phase_six_ruling_headings_are_distinct` **strengthened** — it previously tested only
  the arrangement where the sibling heading appears *alone*, the one arrangement in which CR-01
  cannot manifest. It now drives the both-headings-present arrangement the real SUMMARY actually
  has, in both directions (own-section-empty + sibling-ruled must be `DEFECT`; own-ruled +
  sibling-declined must be `RULED`, not `PARTIAL`).

**Pre-fix failure demonstrated:** all five controls failed against the end-of-file slice —
`5 failed, 8 passed`, including `AssertionError: 06-07-SUMMARY.md classifies as 'PARTIAL'`.

### CR-02 — the anti-fabrication sweep was suppressed by any mention of the verbatim marker

**Commit:** `d8bdd86ac2`
**Files:** both checkpoint classifier files

Added `_marker_line_present`, requiring the marker to open a line rather than occur as a substring,
and applied it in `_summary_state` and `_claims_ruling_without_verbatim_marker`.

**One deliberate deviation from the review's suggested fix,** documented in the helper's docstring:
anchoring is applied to `VERBATIM_MARKER` only, never `NOT_PERFORMED_MARKER`. Anchoring is safe in
the direction that makes a *ruling* harder to assert and unsafe in the direction that makes a
*decline* harder to assert — a fabricated ruling whose section also mentions "RULING NOT PERFORMED"
in passing classifies `DEFECT` today and would have classified `RULED` had both markers been
anchored. That would have been a net weakening.

**Pre-fix failure demonstrated:** the prose-about-the-marker offender returned `False` from the
sweep and `RULED` from the classifier, in both files.

### CR-03 — the transcription gate could not detect a contradicting disposition

**Commit:** `5dc779ab5b`
**File:** `tests/test_d8_closure_records.py`

`_untranscribed` now anchors on each gap's own `### ` block and requires the block's single
`**Disposition:**` line to **equal** the artifact's pinned value.

**Deviation from the review's suggested fix, and why.** The suggestion checked
`entry[field] in block` for `roadmap_wording`, `handoff_source_gap` and `disposition`. Two problems:
containment on `disposition` still passes on a flipped value, because each gap's explanatory
paragraph restates its own disposition word in prose; and `handoff_source_gap` is *not* a verbatim
substring of the record (the artifact reads `handoff.md:24, item 1 of 3: 'no dedicated GitHub App
launcher'`, the record renders it with the citation moved into the field label and the quotes
changed), so that check would have gone red on the honest record. I used equality on the disposition
line and containment on `roadmap_wording`, and left `handoff_source_gap`/`enforcing_evidence`/
`residuals` uncompared — that divergence is WR-04's finding and is reported there rather than
papered over by a weaker comparison here.

**Regression test added:** `test_a_disposition_that_contradicts_the_pinned_artifact_is_detected`,
driving three tampered copies of the *real* readiness text. The pre-existing control only ever drove
the empty string, which every implementation of the function passes.

**Pre-fix failure demonstrated:** the inversion returned `[]` — undetected.

### CR-04 — `counters_from_note` could parse a real ledger drift as the pinned zeros

**Commit:** `e11e3a6b87`
**Files:** `tests/d8_closure_structural_map.py`, `tests/test_d8_closure_structural_map.py`

Every occurrence of each label is now collected and they must agree; disagreement raises. Added a
left word boundary so a label cannot match inside a longer word.

**Pre-fix failure demonstrated:** the hostile note parsed to exactly `PINNED_LEDGER_COUNTERS` while
stating results 3 and executions 1 — `equals PINNED_LEDGER_COUNTERS (gate would pass): True`. The
new control failed with `DID NOT RAISE`.

The real frozen note states each of the four labels exactly once, so its parse is unchanged and
`schemas/aa4_one_run_authorization.json` was not touched.

**Regression test added:** `test_a_note_that_states_a_counter_twice_cannot_parse_as_the_pinned_zeros`
— both shadowing directions, the consistent-repeat case that must still parse, and the longer-word
case.

### WR-01 — `scope_confirmation` had no non-emptiness guard anywhere

**Commit:** `339756e295`
**Files:** `tests/test_d8_closure_structural_map.py`, `schemas/aa4_d8_closure_record.schema.json`

Added `_scope_confirmation_defects` (whitespace-only `enforcing_evidence`, and any claim not
`confirmed`), asserted from the structural gate. Added `"pattern": "\\S"` alongside every
`minLength: 1` string in the schema — 9 fields. `minLength: 0` (`residuals`, legitimately empty) and
`minLength: 20` (the frozen ISO window bounds) were deliberately left alone.

**Pre-fix failure demonstrated:** the whitespace-only instance validated with an empty error list.

**Note:** my first attempt at the schema edit produced invalid JSON escaping (`"\S"` is not a legal
JSON escape). I restored the file from a pre-edit copy — not via `git checkout --`, which CLAUDE.md
forbids — confirmed `git diff --quiet` exited 0, and redid it correctly.

### WR-02 — the "byte-for-byte" golden comparison was not a byte comparison

**Commit:** `f561ac7b72`
**Files:** `tests/test_d8_closure_structural_map.py`, `.gitattributes` (new)

The comparison now reads `read_bytes().decode("utf-8")`.

**The artifact's stored bytes were not altered.** The committed blob was already LF; only the
Windows *checkout* was CRLF, because `core.autocrlf=true` and the repository had no
`.gitattributes`. So the fix was to pin the checkout, not to rewrite the record: `.gitattributes`
carries the single entry `schemas/aa4_d8_closure_record.json -text`, and the working copy was
normalised to LF to match. Working tree and HEAD blob are byte-identical (SHA-256
`e4118d87406d64ea…`), and `git diff --quiet` on the artifact exits 0.

`.gitattributes` is deliberately scoped to that one path. A repo-wide `* text=auto` would rewrite
line endings across a working tree carrying 250 untracked paths of unrelated work (T-1-11).

**Pre-fix failure demonstrated:** the switch to `read_bytes` turned the gate red, and the
previously-unreachable CRLF branch of `_diverging_map_message` fired for the first time on the real
artifact: `golden ends '  }\r\n}\r\n'`.

One index-state consequence, resolved: after `.gitattributes` landed, git briefly reported the
artifact as modified because the index entry still carried the old conversion semantics. Re-adding
the path refreshed the entry and staged nothing (`git diff --cached` empty, content identical to
HEAD). The tree is back to the baseline 9 modified paths.

### WR-05 — `prior_checkpoint_states` was pinned to a vocabulary, never to a state

**Commit:** `2ecd8064cd`
**File:** `tests/test_d8_closure_structural_map.py`

`_EXPECTED_PRIOR_CHECKPOINT_STATES` anchors both D4-15 and D5-13 to `NOT PERFORMED`, the value each
phase's own SUMMARY records, in the same shape as the existing disposition anchor. A guard asserts
the anchor still covers every checkpoint present in the artifact.

This anchor is not a ruling and does not assert one. It exists so that regenerating the artifact can
never change either state as a side effect.

**Pre-fix failure demonstrated:** an artifact recording D4-15 as `RULED` passed
`test_the_committed_record_carries_the_expected_structural_properties` untouched.

**Regression test added:** `test_a_drifted_prior_checkpoint_state_is_caught`, driving `RULED`,
`PARTIAL` and `DEFECT` — each chosen from *inside* the four-state vocabulary so it would pass the
weaker check, proving the anchor is what catches it.

### WR-06 — the approval needles missed the forms this repository's records actually use

**Commit:** `f098f61a42`
**Files:** both checkpoint classifier files

**Deviation from the review's suggested fix.** The review proposed a bare `rul` stem. That matches
"rather than **rule** on the substance" — the phrase *both* genuine Phase 6 declines use — so it
would have reported the real `06-07-SUMMARY.md` as a fabricated-approval offender and turned the
sweep red on the honest record. I used `ruled`, the narrowest form that still catches Phase 1's real
ruling text ("Point 8 — **RULED** 2026-08-28 by the developer"), and verified zero hits across every
`*-SUMMARY.md` ruling section in the phase directory.

**Pre-fix failure demonstrated:** seven realistic fabricated-approval forms all returned `False`
under the old three needles and `True` under the new set.

**Regression test added:** `test_the_approval_needles_each_fire` (both files) — drives every needle,
asserts the mirror (same sentence with a recorded verbatim response is not an offender), pins the
needle tuple to the sentence table by set equality, and asserts the genuine decline phrasing is
never reported.

### WR-07 — the grantee sweep saw only the JSON-literal form

**Commit:** `34f9eba0a7`
**File:** `tests/test_d8_closure_records.py`

Added `_MARKDOWN_GRANTEE_PATTERN` and `_grantee_offenders`, unioning the JSON and markdown/prose
forms and reporting every hit rather than the first. Explicit-absence values are compared after
stripping markdown emphasis and code fencing, so the records may keep saying the grantee is null.

**Pre-fix failure demonstrated:** six offending forms (table rows, `granted_to: Jane Doe`, bold and
backticked variants, uppercase) all returned `None` from the old pattern. The control asserts of
each form that the old pattern misses it, so it cannot pass by accident.

### WR-08 — bare `tests/*.py` references were invisible to the citation resolver

**Commit:** `9dd6654b84`
**File:** `tests/test_d8_closure_records.py`

Added a second pass (`_BARE_TEST_FILE_PATTERN`, `_bare_test_file_references`,
`_unresolvable_files`) resolving bare references to file existence, and `_normalised_for_citations`
so a citation split by a markdown line-wrap still matches. The second pass scans the committed
artifact as well as the two records, because that is where the `tests/test_aa4_suite_offline.py`
reference carries its weight.

Three bare references are now gated, none unresolvable: `tests/d8_closure_structural_map.py` and
`tests/test_aa4_suite_offline.py` in the review record, and `tests/test_aa4_suite_offline.py` in the
artifact — exactly the set the review identified.

**Regression test added:** `test_a_bare_test_file_reference_and_a_wrapped_citation_are_both_resolved`,
which asserts the wrapped citation is *not* matched without normalisation (so the control cannot
pass by accident) and that a fully-qualified citation is not misread as a bare file reference.

---

## Partially fixed

### WR-03 — gate widened; the prose over-citation is flagged, not repaired

**Commit:** `03f457631f` (gate half)
**File:** `tests/test_d8_closure_records.py`

**Fixed (the gate half).** Three widenings to `test_no_one_run_request_artifact_was_produced`, the
test the record actually cites:

1. Any fence language accepted — `jsonc`, `json5` and `JSON` fences were all invisible before.
2. `_contains_request_template` keys on a set of request-shaped keys rather than `authorization_id`
   alone. The blank authorization form the bullet explicitly names carries no `authorization_id` at
   all and was measured pre-fix as not flagged.
3. The absence sweep runs repository-wide against an explicit allowlist (0.66s; three paths found,
   all allowlisted) instead of a glob confined to `SCHEMAS_DIR`.

The cited gate now also asserts request-template absence directly, so that bullet is enforced by the
test the record names rather than by an uncited neighbour.

**Not fixed — needs human disposition.** The readiness record
(`docs/aa4-d8-corrected-readiness-declaration.md:282-284`) states that its seven non-goal bullets
"are gated, not merely declared, by `tests/test_d8_closure_records.py::test_no_one_run_request_artifact_was_produced`".
Even after these widenings the sentence over-claims: the test does not gate bullet 4 (no live run,
no evidence acquisition, no persistence, no push/merge/activation), bullet 5 (no EMS/Bluto history
reconstruction), or bullet 6 (does not resolve the target-revision conflict), and gates bullet 7
only indirectly via the checkpoint files.

**What a human must decide:** whether to (a) cite each bullet's own enforcing gate individually, or
(b) mark the genuinely ungated bullets `accept` with a rationale per `CLAUDE.md`. Both are edits to
the prose of a shipped governance record. This repository's own precedent is flag-not-repair for
committed record defects — plan 06-03 did exactly that with `01-06-SUMMARY.md` — so I did not make
the edit.

---

## Skipped

### WR-04 — the "transcribed verbatim … in that artifact's own key order" claim is false

**Status:** skipped. Requires human disposition.
**File:** `docs/aa4-d8-corrected-readiness-declaration.md:74-77`

This is a false statement in the prose of a shipped governance record, and it cannot be made true by
strengthening a gate. Three separate defects, all confirmed by direct measurement:

1. **The key-order claim is false.** `serialize_d8_closure_record` uses `sort_keys=True`, so the
   artifact's own key order is alphabetical — `disposition, enforcing_evidence, handoff_source_gap,
   residuals, roadmap_wording`. The record presents them as ROADMAP wording, source gap,
   Disposition, Enforcing evidence, Residuals.
2. **The verbatim claim is false for three of the five fields.** Measured on `dedicated_launcher`:
   `roadmap_wording` and `disposition` are verbatim substrings of the record's block;
   `handoff_source_gap`, `enforcing_evidence` and `residuals` are not. The artifact reads
   `handoff.md:24, item 1 of 3: 'no dedicated GitHub App launcher'`; the record renders it as
   ``- **`handoff.md:24` source gap:** item 1 of 3: "no dedicated GitHub App launcher"`` — the
   citation moved into the field label and the quote characters changed.
3. **"The four fields below" enumerates five.**

**Why no gate can fix this.** Making the claims true would require either editing the record's prose
(forbidden — it is a governance record, and rewriting it to match a gate is precisely the inversion
this repository exists to prevent) or changing the artifact's serialization to `sort_keys=False`,
which would rewrite the committed golden governance artifact to satisfy a sentence. Asserting the
verbatim claim in a test would simply turn the suite red against an honest record.

**What a human must decide:** whether to restate the sentence as "field for field, reordered for
readability", drop the key-order claim, correct "four" to "five", and either narrow the "verbatim"
claim to the two fields where it holds or make the rendering genuinely verbatim. Any of these is an
edit to a shipped record and is a human's call.

**Partial mitigation already in place:** CR-03's fix now gates the two fields that *are* genuinely
verbatim (`roadmap_wording`, and `disposition` by equality within the gap's own block), so the
subset of the claim that is true is now enforced rather than merely asserted. The three fields that
are not verbatim are documented as such in `_untranscribed`'s docstring, with a pointer to WR-04.

---

## Out of scope — not fixed

Per instruction, the four Info findings were not touched: **IN-01** (stale future-tense prose about
a gate that now exists), **IN-02** (`_checkpoint_plans` discovers on a bare substring while its
non-vacuity guard hard-codes a plan number), **IN-03** (`assert` as the only guard on the derived
import-closure allowlist, stripped under `python -O`), **IN-04** (`_sections` treats a `## ` line
inside a fenced code block as a heading).

IN-01 is worth noting alongside WR-03 and WR-04: all three are prose defects in shipped records, and
a single human pass over `docs/aa4-d8-corrected-readiness-declaration.md` and
`docs/aa4-d8-implementation-review.md` could settle them together.

---

## Verification

- **Full suite:** `./.venv/Scripts/python.exe -m pytest -q` → **763 passed** (749 before, 14 tests
  added). 0 failed, 0 skipped.
- **Lint:** `ruff check` clean on all five edited `tests/*.py` files. Scoped to edited files only;
  no `--fix`, no repo-wide run.
- **Interpreter binding (T-1-28):** `hayes_verify` resolves to
  `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, never the sibling worktree.
- **Protected worktree (T-1-11):** 250 untracked before and after; the same 9 modified tracked paths
  before and after; nothing staged at exit. Every commit staged by explicit path.
- **No existing assertion was weakened.** The only pre-existing test whose expectations changed is
  `test_the_two_phase_six_ruling_headings_are_distinct`, which was strengthened, not relaxed: its
  original two assertions are retained unchanged and four more were added.
- **Files changed across all 11 commits:** `.gitattributes`,
  `schemas/aa4_d8_closure_record.schema.json`, `tests/d8_closure_structural_map.py`,
  `tests/test_d8_closure_checkpoint_d4_15.py`, `tests/test_d8_closure_checkpoint_d5_13.py`,
  `tests/test_d8_closure_records.py`, `tests/test_d8_closure_structural_map.py`. Nothing else.

---

_Fixer: Claude (gsd-code-fixer)_
_Iteration: 1_
