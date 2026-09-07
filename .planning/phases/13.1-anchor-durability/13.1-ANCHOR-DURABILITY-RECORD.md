# Plan 14-01 — anchor durability: before/after disclosure

Authorised by the developer on 2026-09-07, as a clause volunteered alongside — and explicitly
separate from — the CERT-03 ruling recorded in `.planning/phases/13-governance-coverage/13-09-SUMMARY.md`.
Their words: authorising "making the two floating anchors durable." That authorisation covers
creating local refs and updating the manifest to match. It does not cover pushing, live runs,
evidence acquisition, result persistence, GitHub App use, workflow dispatch, merge, or binding
activation. None of those are done here.

## 1. Before — measured 2026-09-07, prior to Task 2's mutation

Every figure below was measured in this worktree, under `./.venv/Scripts/python.exe`, before any tag
was created or any manifest byte changed. Each row names the command that produced it.

| Fact | Bound command | Measured |
|---|---|---|
| Ruby commit `01954bdfa33b9413c1c279dd82eee15bc243d0ef` anchor status | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_git_object_provider import anchor_status, REPOSITORY_ROOT; import json; print(json.dumps(anchor_status('01954bdfa33b9413c1c279dd82eee15bc243d0ef', repository_root=REPOSITORY_ROOT)))"` | `reachable_from_ref: False`, `containing_refs: []`, `is_ancestor_of_head: False`, `provider_error: None` |
| CPP3 commit `b51c050f639b1c8dfe9440296021b928f6f8aec6` anchor status | same command with cpp3's commit | `reachable_from_ref: False`, `containing_refs: []`, `is_ancestor_of_head: False`, `provider_error: None` |
| Manifest-recorded `anchoring_worktree` for both streams | `schemas/stream_manifest.json` §`streams.ruby.anchor.anchoring_worktree` / §`streams.cpp3.anchor.anchoring_worktree`, read directly | `"C:/temp/hayes-rb0-benchmark"` for both |
| Portfolio certification outcome and refusal codes | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `outcome: "BLOCKED"`, `refusals: [{"stream_id": "aa4", "code": "CERTIFICATION_STREAM_BLOCKED"}, {"stream_id": "ruby", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}, {"stream_id": "cpp3", "code": "CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE"}]` |
| Ancestry relationship between the two commits | `git merge-base --is-ancestor 01954bdfa33b9413c1c279dd82eee15bc243d0ef b51c050f639b1c8dfe9440296021b928f6f8aec6` | exits `0` — ruby's commit **is** an ancestor of cpp3's commit; the single detached HEAD below is the only reachability root for both |
| Worktree list entry for `C:/temp/hayes-rb0-benchmark` | `git worktree list \| grep -i "rb0-benchmark"` | `C:/temp/hayes-rb0-benchmark  b51c050f63 (detached HEAD)` — present, detached at cpp3's commit, and it is this HEAD that also keeps ruby's commit (its ancestor) alive |
| Existing `evidence/*` tags before this plan | `git tag -l "evidence/*"` | *(empty — no output)*; full tag list is `hayes-verify-v0.1.0`, `v1.0`, `v1.0.1`, `v2.0` |

This is the "before" half of the disclosure. Task 3 appends the "after" half beside it, plus the
disclosure section itself.

## 2. After — measured 2026-09-07, following Task 2's commits

Task 2 landed in two commits (see § 5 below for why two, not the one the plan specified — that is
itself a disclosed deviation): `4e47584f86` (Task 1, pre-state record) and `68ac865a97` (tags +
manifest migration, in one commit as required). Every figure below was re-measured after
`68ac865a97`, with the same commands as § 1, so the two halves are directly comparable.

| Fact | Bound command | Measured |
|---|---|---|
| Ruby commit anchor status | same command as § 1's ruby row | `reachable_from_ref: True`, `containing_refs: ["...tag\trefs/tags/evidence/cpp3-roadmap-closeout", "...tag\trefs/tags/evidence/ruby-rb6g18-final-closure"]`, `is_ancestor_of_head: False`, `provider_error: None` — ruby's commit now shows **both** tags in `containing_refs`, because ruby's commit is an ancestor of cpp3's and `for-each-ref --contains` reports every ref whose tip contains it |
| CPP3 commit anchor status | same command as § 1's cpp3 row | `reachable_from_ref: True`, `containing_refs: ["...tag\trefs/tags/evidence/cpp3-roadmap-closeout"]`, `is_ancestor_of_head: False`, `provider_error: None` |
| Manifest-recorded anchor blocks for both streams | direct read of `schemas/stream_manifest.json` | `kind: "TAG"`, `name` = each stream's tag, `anchoring_worktree: null`, `measured_utc: "2026-09-07"` — for both `ruby` and `cpp3` |
| Portfolio certification outcome and refusal codes | same command as § 1's outcome row | `outcome: "BLOCKED"`, `refusals: [{"stream_id": "aa4", "code": "CERTIFICATION_STREAM_BLOCKED"}]` — **the outcome did not move** (still `BLOCKED`), exactly as the plan's expectation stated, because aa4 is independently blocked by its own `expired` status (`portfolio_certification_gate.py` check 4, which runs before the anchor-durability check 5 that ruby/cpp3 used to fail). What did move: the refusal **list shrank from three entries to one** — ruby's and cpp3's `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` codes are gone, because `evaluate_portfolio_certification`'s check 5 (`not reachable_from_ref and not is_ancestor_of_head`) no longer fires for either stream now that `reachable_from_ref` is `True` |
| Worktree list entry for `C:/temp/hayes-rb0-benchmark` | same command as § 1 | unchanged — `C:/temp/hayes-rb0-benchmark  b51c050f63 (detached HEAD)`; the worktree was not touched, per the plan's explicit prohibition |
| `tests/test_stream_anchor_reachability_guard.py`'s main guard | `./.venv/Scripts/python.exe -m pytest -q tests/test_stream_anchor_reachability_guard.py::test_every_recorded_stream_anchor_still_matches_measured_reality` | passes — the manifest's recorded `TAG` kind now matches measured reality for both streams |
| `13-CERTIFICATION-RECOMMENDATION.md` byte-unchanged | `git diff --quiet -- .planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md` | exits `0` — unchanged |
| `13-09-SUMMARY.md` byte-unchanged | `git diff --quiet -- .planning/phases/13-governance-coverage/13-09-SUMMARY.md` | exits `0` — unchanged |
| `09-07-SUMMARY.md` byte-unchanged | `git diff --quiet -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-SUMMARY.md` | exits `0` — unchanged |

## 3. Portfolio outcome: measured, matches the plan's expectation

The plan's expectation on record: the portfolio outcome stays `BLOCKED` because AA4 is
independently blocked by its own `expired` status. **The measurement agrees with the expectation.**
`outcome` is still `"BLOCKED"` after the migration. No disagreement to report on this fact. What is
worth stating precisely, because it is not visible from the outcome field alone: the refusal *list*
changed shape — three refusals before (`aa4`/`CERTIFICATION_STREAM_BLOCKED`,
`ruby`/`CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`, `cpp3`/`CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`),
one refusal after (`aa4`/`CERTIFICATION_STREAM_BLOCKED` only). The certification-gate row of
`13-CERTIFICATION-RECOMMENDATION.md` §1 records the three-refusal shape; that row is one of the
three §1 rows this record supersedes by citation (§ 5 below).

## 4. Unresolved discovery — a Rule 4 stop, not a silent fix

Task 2's own `<automated>` verify command
(`./.venv/Scripts/python.exe -m pytest -q -x tests/test_stream_anchor_reachability_guard.py`) is
**not fully green**. Running the file without `-x` to see the whole picture: **3 passed, 1 failed**.
The failure is `test_the_aa4_stream_passes_for_a_different_measured_reason_than_ruby_and_cpp3`, an
"asymmetry control" that hardcodes `ruby` and `cpp3` staying `reachable_from_ref is False` forever,
as proof the guard distinguishes ref-anchored from worktree-held streams. That hardcoded premise is
now false, by design — the whole point of this plan was to make it false for exactly these two
streams.

Widening the investigation to the file the guard's own docstring cites as overlapping
(`tests/test_stream_portfolio_reader.py`) surfaced **three more** failures with the same root cause:
`test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref`,
`test_the_anchor_asymmetry_is_reported_not_flattened`, and
`test_the_layer_created_no_ref_naming_any_pinned_stream_commit`. Full run:
`./.venv/Scripts/python.exe -m pytest -q tests/test_stream_portfolio_reader.py` → **35 passed, 3
failed** in 80.07s.

**Task 4's full-suite run (below, § 4a) found three more still**, in a third file this manual
investigation had not yet reached — `tests/test_portfolio_certification_gate.py`. **Total: 7 failing
tests across 3 files, all attributable to the same cause** — none is a new bug in the migration; each
fails because it hardcodes the pre-migration ground truth (ruby/cpp3 unreachable from any ref, and/or
the gate's three-refusal shape that ground truth used to produce) as a permanent invariant, and this
plan's entire purpose was to end that invariant. This is exactly why Task 4 specifies a real,
complete, background full-suite run rather than trusting a manual, partial file-by-file sweep: the
manual sweep above, however careful, still missed three failures that only the full run surfaced.

### 4a. Task 4 — full suite, once, in background

`./.venv/Scripts/python.exe -m pytest -q` (backgrounded; foreground would have exceeded this
executor's tool timeout, per the plan's own constraint 5 and the 6–30 minute range previously
measured). **Result: 7 failed, 1298 passed in 439.43s (0:07:19).** The prior recorded figure was
1304 passed / 0 failed / 1 skipped at commit `2e0ab09f62`. Reconciling the two: same total collected
(1305 = 1298+7 now; 1304+1 before) — the one prior skip (13-09's own checkpoint gate, then
not-yet-performed) now passes, since 13-09 has since completed, and seven tests that previously
passed now fail, for the one reason disclosed throughout this record. `1304 + 1(skip→pass) −
7(pass→fail) = 1298`, which matches exactly.

The three additional failures, all in `tests/test_portfolio_certification_gate.py`:

- `test_the_gate_refuses_the_real_portfolio_as_measured` — pins `len(outcome["refusals"]) == 3`;
  measured `1` (only `aa4`'s). Same cause as § 3 above.
- `test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable` —
  D9-10's dedicated driving test for `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`; looks up a ruby/cpp3
  refusal by `stream_id` and gets `StopIteration`, because neither stream is refused for that reason
  any longer.
- `test_the_measured_anchor_durability_of_the_three_streams_is_pinned` — pins, by `==`, `ruby` and
  `cpp3` to `(reachable_from_ref, is_ancestor_of_head) == (False, False)`; measured `(True, False)`
  for both. This test's own docstring reads, verbatim: *"The day D7-02's exposure is repaired, this
  turns red and the change in what the incomplete leg covers is a considered one, not a silent one."*
  That is exactly what happened — the test's own author anticipated this exact day, and the change
  is disclosed here, deliberately, per that anticipation.

None of these three was touched, for the identical reason given for the other four: each hardcodes
the pre-migration measurement as a permanent invariant, and this plan's whole purpose was to end that
invariant for ruby and cpp3. Fixing them requires the same developer decision the other four are
pending.

**Why this was not auto-fixed:**

1. `tests/test_stream_anchor_reachability_guard.py` carries an explicit, doubled prohibition against
   editing it — plan 14-01's own `<what_you_must_not_do>` item 3 ("Do NOT widen, weaken, or edit
   `tests/test_stream_anchor_reachability_guard.py`... If it goes red, the manifest or the tags are
   wrong — not the guard"), echoed verbatim in this executor's own instructions. That prose asserts a
   correct migration would leave the file green; the measurement above shows one test in that file
   cannot be green after any correct migration, because its premise is the pre-migration state
   itself. This is disclosed as a conflict, not resolved by editing the forbidden file.
2. `tests/test_stream_portfolio_reader.py::test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref`
   carries its own explicit instruction, written into its docstring by whoever authored it under
   D7-02: *"If this ever fails because a ref now contains either commit, the correct response is to
   STOP and report -- either the anchor situation genuinely changed, which Phase 8 and 9 must know
   about, or this layer created a ref, which D7-02 forbids absolutely."* That is exactly what
   happened here — the anchor situation genuinely changed, by this plan's own explicit, dated,
   developer authorisation, separate from and not a re-opening of any D7-02 selection. Plan 14-01's
   Task 4 authorises fixing a stale pin found during the full-suite run ("fix the pin only where the
   pin recorded the old measured reality"), but this test's own embedded instruction is more specific
   and more authoritative than that general authorisation: it says STOP AND REPORT, not "update me."
   This record honours that instruction literally rather than treating the looser Task 4 authorisation
   as license to override it.
3. `test_the_anchor_asymmetry_is_reported_not_flattened` and
   `test_the_layer_created_no_ref_naming_any_pinned_stream_commit` fail for the identical structural
   reason as #2 and share its file; the same STOP applies to all three by association, since fixing
   any one without a human decision on the D7-02 question would be fixing the others too.
4. The three `tests/test_portfolio_certification_gate.py` failures found by Task 4's full-suite run
   (§ 4a) are downstream consequences of the same measured fact (ruby/cpp3 now `reachable_from_ref is
   True`), not independent defects to triage separately. One of the three
   (`test_the_measured_anchor_durability_of_the_three_streams_is_pinned`) carries the same kind of
   embedded anticipation as `test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref` — its own
   docstring names "the day D7-02's exposure is repaired" as the day it turns red, and says the
   resulting change should be "considered," not silent. This record is that considered disclosure;
   updating the assertion itself is left to the same developer decision as the other six.

**Complete list of the 7 failing tests, for a reader who wants only the enumeration:**

| # | File | Test | What it pinned |
|---|------|------|-----------------|
| 1 | `tests/test_stream_anchor_reachability_guard.py` | `test_the_aa4_stream_passes_for_a_different_measured_reason_than_ruby_and_cpp3` | ruby/cpp3 `reachable_from_ref is False`, forever |
| 2 | `tests/test_stream_portfolio_reader.py` | `test_the_ruby_and_cpp3_streams_are_reachable_from_no_ref` | same, plus explicit embedded "STOP and report" instruction |
| 3 | `tests/test_stream_portfolio_reader.py` | `test_the_anchor_asymmetry_is_reported_not_flattened` | exactly one stream `reachable_from_ref is True` (now three) |
| 4 | `tests/test_stream_portfolio_reader.py` | `test_the_layer_created_no_ref_naming_any_pinned_stream_commit` | no ref ever contains ruby/cpp3's commit |
| 5 | `tests/test_portfolio_certification_gate.py` | `test_the_gate_refuses_the_real_portfolio_as_measured` | exactly 3 refusals (now 1) |
| 6 | `tests/test_portfolio_certification_gate.py` | `test_the_gate_refuses_ruby_and_cpp3_as_incomplete_because_their_anchors_are_not_durable` | ruby/cpp3 each carry a `CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE` refusal (now neither does) |
| 7 | `tests/test_portfolio_certification_gate.py` | `test_the_measured_anchor_durability_of_the_three_streams_is_pinned` | ruby/cpp3 `(reachable_from_ref, is_ancestor_of_head) == (False, False)` (now `(True, False)`) |

**No tag was deleted or moved, no worktree was removed, and no forbidden file was edited to make
any check pass.** The tags and the manifest migration are correct, verified, and committed
(`68ac865a97`). All 7 failing tests are left red, undisturbed, pending a developer decision on
whether and how to update their pre-migration assumptions — a decision this record explicitly
declines to make on the developer's behalf, per `CLAUDE.md` § Human checkpoints ("an agent may
prepare a recommendation; it may not rule").

## 5. Disclosure

- **`13-CERTIFICATION-RECOMMENDATION.md` §1's certification-gate row, ruby row, and cpp3 row now
  produce different output than that document records.** Specifically: the certification-gate row's
  three-member refusal list (`aa4`/`CERTIFICATION_STREAM_BLOCKED`,
  `ruby`/`CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`, `cpp3`/`CERTIFICATION_STREAM_EVIDENCE_INCOMPLETE`)
  is now a one-member list (`aa4`/`CERTIFICATION_STREAM_BLOCKED` only); the ruby row's
  `(reachable_from_ref, is_ancestor_of_head)` tuple `(False, False)` is now `(True, False)`; the cpp3
  row's identical tuple `(False, False)` is now `(True, False)`. This is a **deliberate, dated,
  authorised change**, made 2026-09-07 under this plan, not drift.
- **`13-CERTIFICATION-RECOMMENDATION.md` itself is byte-unchanged and will not be edited**
  (confirmed § 2 above), because it is the artifact the developer's 2026-09-07 CERT-03 ruling was
  made against. This record supersedes those three rows by citation — exactly as
  `13-CERTIFICATION-RECOMMENDATION.md` itself supersedes the Phase 9 document by citation rather than
  editing it (its own § 2, "What Phase 9 built, and what Phases 10-12 then changed").
- **The CERT-03 ruling is not re-opened, re-verified, or affected.** It recorded a judgement about
  the state measured on 2026-09-07, before this plan ran, and remains a complete and correct record
  of that state. Nothing in this plan touches `13-09-SUMMARY.md` (confirmed byte-unchanged, § 2
  above), and nothing in this record asks the developer to reconsider that ruling.
- **What no gate enforces:** no test in this repository asserts that the four now-failing tests
  documented in § 4 are *known* to be stale rather than *newly broken* — that distinction rests
  entirely on this record and on the reasoning a reader must do by hand, comparing dates and commit
  hashes. No automated check ties "plan 14-01 ran" to "these four specific tests are expected to be
  red for that reason." Similarly, no gate enforces that a future reader interprets this record's
  citation of §1's three rows correctly rather than mistaking `13-CERTIFICATION-RECOMMENDATION.md`
  for still-current; that link is prose, in this file, not a checkable constraint. Both are named here
  rather than left silent, per `CLAUDE.md`'s rule that a mitigation must name what enforces it — and
  here, plainly, nothing does.
- **The tags are local only and unpushed.** `git tag -a` was run with no corresponding `git push
  --tags` or `git push origin <tag>`; pushing was not authorised in this milestone (see
  `CLAUDE.md` § Scope) and was not part of the developer's 2026-09-07 authorisation for this plan,
  which named only "making the two floating anchors durable." This closes the worktree-removal and
  `git gc` exposure — the live threat this plan was authorised to close — and does **not** close
  loss of this repository as a whole: if this repository itself were lost or corrupted before ever
  being pushed anywhere, both tags and the commits they anchor would be lost together. That broader
  exposure is accepted, not mitigated, exactly as threat `T-14-05` in the plan's own STRIDE register
  disposes it.
- **Task 2's commit split.** The plan specified tags + manifest landing "in the same commit." They
  did (commit `68ac865a97`). What differs from a literal single-commit reading of the whole plan is
  that Task 1's pre-state record landed in its own prior commit (`4e47584f86`) — the plan's own
  ordering constraint ("Task 2 does both in one commit") is about the tags and the manifest
  specifically, not about folding Task 1's separate pre-state artifact into the same commit, and
  the executor's own task-commit protocol commits after each task. This is noted for completeness,
  not as a deviation from the load-bearing constraint, which concerned only the tags/manifest pairing.
