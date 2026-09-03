---
quick_id: 260903-os4
document: D7-02 re-opening record
recorded: 2026-09-03
decision: D7-02
---

# D7-02 re-opening record — 2026-09-03

## 1. What was decided, and when

The developer re-opened D7-02 themselves, on their own initiative, on **2026-09-03**. Presented
with a menu of options, they selected the one labelled:

> **"Enforce, don't repair"** — "Create NO ref. Ship a test asserting each stream's manifest
> anchor block matches measured reality (reachable-from-ref / ancestor-of-HEAD / anchoring
> worktree present). Today it passes on the worktree; the day that worktree goes, the suite goes
> red instead of the evidence going silent. Honors 'the layer creates nothing' AND CLAUDE.md's
> name-the-enforcing-check rule."

They separately selected **"Record a fresh human re-opening"** — a new dated entry stating the
developer re-opened D7-02 on 2026-09-03 and what was decided, leaving the 2026-09-02 decline
intact and unedited. This document is that entry.

**No reason was given by the developer, and none is inferred here.** State plainly: no reason was
stated for either selection, and none is inferred. This document contains no rationale, no
motivation, and no "because" clause for either selection. This is the same discipline the D4-15,
D5-13, and 2026-09-02 D7-02 entries in `.planning/STATE.md` already follow.

## 2. What stands unchanged

The 2026-09-02 decline recorded under Task 3's heading in
`.planning/phases/07-stream-evidence-readers/07-10-SUMMARY.md` is the historical record of what
happened on that date. It was not edited by this task, and this document does not characterise it
as wrong or superseded. A re-opening by the person who declined is not a correction of the
decline — it is a separate, later act by the same person, on the same still-open question.

`.planning/phases/07-stream-evidence-readers/07-ANCHOR-FRAGILITY-RECOMMENDATION.md` is likewise
unedited by this task.

## 3. What was shipped

The enforcing check, named by file and function:

- `tests/test_stream_anchor_reachability_guard.py::test_every_recorded_stream_anchor_still_matches_measured_reality`
  — the guard. For each of the three streams (`aa4`, `ruby`, `cpp3`), reads the manifest's
  recorded `anchor` block, measures reality via `anchor_status` and a `pathlib.Path(...).is_dir()`
  stat on the anchoring worktree, and asserts the pure `_anchor_disagreements(...)` helper returns
  `()`. Turns red the day the manifest's recorded anchor kind stops matching measured reality, in
  either direction: evidence loss (the worktree or the containing ref goes away) or record drift
  (someone repairs the exposure by creating a ref and the manifest is not updated to say so).

- `tests/test_stream_anchor_reachability_guard.py::test_every_pinned_stream_commit_is_still_present_in_the_object_store`
  — the terminal alarm. For each stream, `resolve_object(commit, ...)` must return
  `resolution_state == "RESOLVED"` and `object_type == "commit"`. Turns red the day either pinned
  commit becomes genuinely unresolvable — the object itself gone, not merely unanchored.

- `tests/test_stream_anchor_reachability_guard.py::test_the_aa4_stream_passes_for_a_different_measured_reason_than_ruby_and_cpp3`
  — the asymmetry control. Asserts `aa4` is reachable via `refs/tags/v1.0.1` while `ruby` and
  `cpp3` are reachable from no ref at all. Turns red if the guard above ever passes all three
  streams for the same measured reason, which would mean it had stopped measuring the asymmetry
  it claims to measure.

- `tests/test_stream_anchor_reachability_guard.py::test_the_anchor_disagreement_detector_fires_on_synthetic_offenders`
  — the non-vacuity control. Proves the pure `_anchor_disagreements` detector fires against four
  in-memory synthetic offenders (a vanished tag; a tag reachable but not by the recorded name; a
  worktree-anchored record where measured reality now shows ref-reachability, i.e. record drift;
  and a worktree-anchored record whose worktree directory is absent) and stays silent against two
  clean controls, before its absence assertions in the other three tests are believed.

No git ref was created by this task. `hayes_verify.stream_git_object_provider.ALLOWED_GIT_VERBS`
is unchanged at its four read-only verbs (`cat-file`, `rev-parse`, `for-each-ref`, `merge-base`).
The only new observation the guard makes beyond the existing provider's own two derived fields
(`reachable_from_ref`, `is_ancestor_of_head`) is a `pathlib.Path(...).is_dir()` filesystem stat on
the anchoring worktree named in the manifest — not a git capability: it cannot create, move,
remove, or read any git object or ref.

## 4. What is still true

The exposure is **detected, not repaired**. Both `ruby`'s
`01954bdfa33b9413c1c279dd82eee15bc243d0ef` and `cpp3`'s `b51c050f639b1c8dfe9440296021b928f6f8aec6`
remain reachable from no ref after this task, exactly as before it. The sibling worktree at
`C:/temp/hayes-rb0-benchmark` remains the only thing keeping both alive — because `ruby` is an
ancestor of `cpp3`, removing that worktree (or running `git gc` after it is gone) would make both
commits garbage-collection-eligible in one step. Anyone maintaining this repository should still
treat that worktree as load-bearing.

Measurements taken 2026-09-03, during this task's execution, against the live tree (verbatim from
Task 1's verify run):

```
git for-each-ref --contains c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b   # aa4
  033669fe16829fca6902ccfc4844d520f6a35e98 commit	refs/heads/planning/aa4-d8-milestone
  1dc80c4c2806dd23a3c92a60867b56e4465c3288 tag	refs/tags/v1.0.1
  278252ba3bda90bcf0667e81e58df42fc3d40a80 tag	refs/tags/v2.0
git for-each-ref --contains 01954bdfa33b9413c1c279dd82eee15bc243d0ef   # ruby -> EMPTY
git for-each-ref --contains b51c050f639b1c8dfe9440296021b928f6f8aec6   # cpp3 -> EMPTY
C:/temp/hayes-rb0-benchmark                                            # directory PRESENT
```

`tests/test_stream_anchor_reachability_guard.py` — 4 passed. `tests/test_stream_phase_governance.py
tests/test_stream_portfolio_reader.py` — 52 passed, 0 failed. `ruff check --extend-select E501` on
the new file — no findings after removing one unused `pytest` import the plan's own import list
had allowed for but the file did not end up needing (no `pytest.skip`, `pytest.raises`, or
`pytest.mark` is used anywhere in it — the fail-loud-never-skip rule this file follows means it
never calls `pytest.skip`).

## 5. Scope

`.planning/REQUIREMENTS.md` § Out of Scope carries two bullets that touch this task:

- *"Creating an anchor ref for the Ruby or C++ commits"* — this task creates **no ref**, so it
  does not cross that fence. The fence stays exactly where it is.
- *"Re-presenting D7-02's anchor exposure"* — that fence binds this milestone's **agents**: an
  agent may not re-present a closed judgement. Here the developer re-opened it themselves, on
  their own initiative, and made a selection. An agent re-presenting is what is forbidden; a human
  re-opening is not something the fence governs.

`.planning/REQUIREMENTS.md` is therefore left **unedited** by this task — both bullets remain
accurate as written.
