# Lane C — A citation gate that never reads the document it protects

> ## ✅ Executed and merged — 2026-09-01
>
> `565415233d` (gate + controls) and `e2c6d5693b` (register), merged at `25d92e4717`.
> Primary-tree suite **776 → 778 passed, 0 failed, 0 skipped**; offline run identical. Ruff clean.
> Protected baseline restored to **7 modified / 248 untracked**. Worktree and branch torn down.
>
> **All eight acceptance criteria in § 7 are met.** The record of what was measured, and the four
> places this spec's predictions did not survive contact, is § 9 at the end of this file.
>
> **One thing is outstanding and is not this lane's to do:** T-6-84 was Phase 6's **last** open row,
> so `threats_open` is now **0**. `status:` is deliberately left `issues_found` and § Sign-Off's two
> boxes left unticked — flipping the phase to `verified` is a phase-level determination for the plan
> author or the developer. See § 9.4.

**Audit id:** T-6-84 (the one genuine gap among Phase 6's six open threats)
**Source:** `.planning/phases/06-d8-gate-closure/06-SECURITY.md:255` and § Open Threats (`:397`)
**Owns:** `tests/test_d8_closure_records.py`, and the **`T-6-84` row only** in
`.planning/phases/06-d8-gate-closure/06-SECURITY.md`
**Shares:** the `open_threats:` frontmatter list at `06-SECURITY.md:20` — see § 6
**Prerequisite:** read `.planning/lanes/README.md` § Shared Rules first.

---

## 1. Spec

T-6-84 is a **Repudiation** threat: *the phase reported complete while an absent human ruling is
presented as satisfied.* The register row cites this enforcing check:

```
tests/test_d8_closure_records.py::test_every_test_citation_in_the_records_resolves_to_a_defined_function
```

That test exists, runs, and passes. Its inputs are fixed at `tests/test_d8_closure_records.py:487-512`:

- `_citations((REVIEW_RECORD, READINESS_RECORD))` — `docs/aa4-d8-implementation-review.md` and
  `docs/aa4-d8-corrected-readiness-declaration.md`
- `_bare_test_file_references((REVIEW_RECORD, READINESS_RECORD, CLOSURE_RECORD))` — the same two
  plus `schemas/aa4_d8_closure_record.json`

**`06-07-SUMMARY.md` is not among them.** The document that actually carries Step 10's requirement
attestation — the artifact the threat exists to protect, and the one whose honesty about an *absent*
human ruling is the whole point — is read by no citation gate at all.

The security audit resolved that SUMMARY's citations by hand: **6 fully-qualified
`tests/…::test_…` references, all resolving to real `def`s.** The property holds. Nothing in the
tree asserts it.

This is the same shape as T-4-19 and T-4-40: a named check that exists, is cited accurately, runs
green, and covers a **different surface** than the row claims. Citation resolution is not
verification.

## 2. The work

Extend the gate's input set to include
`.planning/phases/06-d8-gate-closure/06-07-SUMMARY.md`, so every `tests/…::test_…` citation in that
document is resolved against real definitions, and any bare `tests/<file>.py` reference is checked
for existence.

Two design points to settle explicitly and record:

1. **Scope of the extension.** Adding one path closes T-6-84 exactly. Adding *every* `*-SUMMARY.md`
   is broader and more durable, but it widens the gate across phases you do not own. Prefer the
   narrow fix plus a written note that the general case is unclosed — **copy-and-scope to your own
   phase; never widen a closed phase's gate** — unless you also take responsibility for the fallout
   across all six phases' summaries.
2. **Failure mode on a missing file.** If a path in the input set does not exist, the gate must
   **fail**, not silently skip. A citation gate that no-ops when its input disappears is the same
   defect one level up.

## 3. Testing

**The extension passes on the first run** — all 6 citations already resolve. A green run therefore
proves nothing. **You must observe it red.**

Recommended demonstration, in order:

1. Drive the resolver directly with a synthetic document containing a citation to a test that does
   not exist (e.g. `tests/test_d8_closure_records.py::test_this_does_not_exist`). Confirm it
   **fails**, and that the failure message names the unresolvable citation.
2. Confirm the pre-extension gate accepts that same synthetic document — i.e. that the old input set
   genuinely did not cover it.
3. Add a permanent negative control asserting (1), so the gate's non-vacuity is itself pinned. Ship
   it in the same commit.

Also verify the counter-case: a citation that resolves must **not** be reported. Without that arm the
predicate could call everything an offender and the real assertion would be unfalsifiable — the
pattern already used at `tests/test_aa4_run_orchestration.py:620-632`.

**Regression commands:**

```
./.venv/Scripts/python.exe -m pytest -q tests/test_d8_closure_records.py
./.venv/Scripts/python.exe -m pytest -q
./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock
./.venv/Scripts/python.exe -m ruff check tests/test_d8_closure_records.py
```

## 4. Design practices

- **Drive the predicate with a hostile input before believing any claim about it.** In v1.0 this
  one-line probe was the single highest-value practice and it was cheap.
- **A control must call the predicate it validates.** Resolve citations with the real resolver; do
  not re-implement a regex in the test.
- **Name what the gate does not prove.** Your gate proves citations *resolve*. It does not prove the
  cited test *asserts what the citing sentence claims* — that distinction is exactly what turned
  Phase 4's "74/74 present" audit into four real defects. Write that residual into the row.
- **Never author or infer a human ruling.** This threat is about a document that must honestly say
  `RULING NOT PERFORMED`. Your gate checks citation integrity; it must not classify, restate, or
  soften the ruling state. D4-15 and D5-13 are terminally declined and stay that way.
- **Bytes over text** if you assert anything about the SUMMARY's bytes — see Lane A. If you only
  parse it, `read_text(encoding="utf-8-sig")` is fine and consistent with neighbours.

## 5. Register reconciliation

In `.planning/phases/06-d8-gate-closure/06-SECURITY.md`:

- Update the **`T-6-84` row** (`:255`) — disposition `mitigate`, status `closed`, citing the extended
  gate **by name** and stating the residual from § 4.
- Update the **§ Open Threats** entry (`:397`) to record what was measured, what changed, and what
  the gate still does not cover.
- Remove `T-6-84` from `open_threats:` (`:20`) and adjust `threats_open`.

## 6. Coordination with Lane D

Lane D edits the five sibling rows (`T-6-20/32/44/58/70`) and `T-6-10` in **this same file**, and
also touches `open_threats:` at line 20. Edit only your row plus your entry in that list. Whichever
lane commits second re-reads the file and reapplies its own change — never resolve by overwriting the
other lane's rows.

## 7. Acceptance criteria

- [ ] `06-07-SUMMARY.md` is in the citation gate's input set, and every `tests/…::test_…` citation in
      it is resolved against a real definition.
- [ ] A missing input path makes the gate **fail**, not skip — proven by a driven test.
- [ ] The gate has been **observed failing** on a synthetic unresolvable citation, and that failure
      output is in the lane summary.
- [ ] A permanent negative control ships in the same commit; a resolvable citation is not reported.
- [ ] The scope decision (narrow vs all summaries) is stated in the commit message with its reason.
- [ ] `T-6-84` is `closed` in the register with the extended gate named and its residual stated;
      `open_threats` and `threats_open` are updated consistently.
- [ ] No human ruling was authored, inferred, altered, or softened. D4-15 and D5-13 remain recorded
      as `RULING NOT PERFORMED`.
- [ ] Suite passes at **765 + (tests you added)**, 0 failed; offline run gives the identical count.
- [ ] Ruff clean on exactly the file touched.
- [ ] `git status --short` totals return to 7 modified tracked / 248 untracked plus this lane's
      intended changes only.

## 8. Out of scope

The five T-4-66-class rows (Lane D). `T-6-10`'s hygiene defects (Lane D). Any edit to
`docs/aa4-d8-implementation-review.md` or `docs/aa4-d8-corrected-readiness-declaration.md` — those
carry WR-03/WR-04 and are awaiting **human** disposition. Any other phase's SUMMARY.

*All of the above held. Nothing outside this list was edited.*

---

## 9. Execution record — 2026-09-01

Written at close, per shared practice 7: everything above this section is a prediction, and four of
those predictions did not survive contact.

### 9.1 What was built

`SUMMARY_RECORD`, plus two named input tuples — `CITATION_SOURCES` (citation pass) and
`BARE_REFERENCE_SOURCES` (bare-file pass) — replacing the inline literals the gate used to carry.
`06-07-SUMMARY.md` is in both. Both extractors now read through `_citation_source_text`, which
asserts the path exists, so a vanished input **fails** the gate instead of contributing nothing to
it. Measured effect:

| | Before | After |
|---|---|---|
| Citations read from the two `docs/` records | 48 | 48 |
| Citations read from `06-07-SUMMARY.md` | **0** | **6**, all resolving |
| Bare `tests/*.py` references checked | 3 | 39 (36 from the SUMMARY, 14 distinct), all existing |

Two permanent controls shipped in the gate's own commit, as § 3 required:
`test_the_citation_gate_reads_a_document_and_reports_only_its_unresolvable_citations` (both arms —
the offender is reported and named, a resolvable citation is not) and
`test_a_missing_citation_source_fails_the_gate_rather_than_skipping_it` (both extractors driven at
an absent path, plus the counter-arm that a present one reads).

### 9.2 The red, observed — § 3's demonstration, run in both directions

One poisoned `06-07-SUMMARY.md`, carrying
`tests/test_d8_closure_records.py::test_this_citation_does_not_resolve_lane_c`:

```
pre-extension gate  ->  1 passed
```

That is the whole finding, reproduced rather than argued: the gate the register cited passed with an
unresolvable citation sitting in the document the row is about.

```
extended gate       ->  AssertionError: citation(s) do not resolve:
  ['06-07-SUMMARY.md: tests/test_d8_closure_records.py::test_this_citation_does_not_resolve_lane_c
    (function not defined)']
```

The document was then restored byte-for-byte from a copy taken before the edit — not with
`git checkout --`, per § 4 and T-1-11 — and `git diff --numstat` on it is empty.

### 9.3 Where this spec was wrong

1. **The lane baseline.** § 7 asks for `765 + tests added`. By the time Lane C ran, Lanes A, B and D
   had moved the primary tree to 776. Actual: **776 → 778.** A hard-coded expected count in a
   parallel-lane spec is stale the moment a sibling merges; the durable form is "+ exactly the tests
   you added, no new failures".
2. **A fresh worktree shows six failures, not four.** Two extra — `worktree_matches_head` and
   `..._WORKTREE_DRIFT` — are CRLF-on-checkout against an unrefreshed index, and **cleared with no
   edit at all** once a git command touched the tree (`721/6` → `723/4`). Corrected in
   `lanecookbook.md` § 1a-bis, because a lane that mistook them for its own damage would chase them.
3. **The C/D merge order inverted.** § 6 and the cookbook both assume C lands first. **D landed
   first**; C resolved the collision as the second lane. The conflict was confined entirely to the
   frontmatter — the register body auto-merged, because each lane touched only its own rows, which
   is precisely what § 6's discipline is for. Neither side's counters were usable as written; both
   were computed against a base the other had already moved, so they were recomputed from the rows
   and checked arithmetically (`79 + 6 + 0 == 85`, `len(open_threats) == threats_open == 0`).
4. **A phantom failure that was not a defect.** The first post-merge primary-tree run reported
   `test_a_crlf_golden_is_caught_rather_than_hidden_by_the_reader` failing on a `FileNotFoundError`
   under `.pytest-temp` — a concurrent session's basetemp cleanup. It passed in isolation and the
   serial re-run gave 778/0. Recorded in the cookbook § 6; the collided count was not recorded
   anywhere as a result.

### 9.4 What this lane did **not** close — read this before trusting the row

- **Resolution is not verification.** The gate proves a cited test is *defined*. It does not prove
  the cited test asserts what the citing sentence claims. That is the T-4-19 distinction, and it is
  why Phase 4's "74/74 citations present" audit still yielded four real defects. A citation in
  `06-07-SUMMARY.md` may still name a real test that does not enforce the attestation beside it.
- **Scope is narrow, by decision.** § 2's first design point was settled as *narrow*: this phase's
  summary only. The summaries of phases 01–05 are still read by **no citation gate**. That general
  case is unclosed, stated in the commit message and on the register row, and is available to
  whoever owns those phases.
- **The ruling state is untouched.** This gate checks citation integrity and says nothing about
  whether a ruling was given. D4-15 and D5-13 remain `RULING NOT PERFORMED`. No human ruling was
  authored, inferred, altered or softened at any point in this lane.
- **`status: verified` is not this lane's call.** T-6-84 was the last open row; `threats_open` is now
  0 and every row the audit withheld approval over is disposed. Flipping `status` and ticking
  § Sign-Off remains outstanding, deliberately, and is recorded in the register's
  `remediation_note` so it cannot be mistaken for an oversight.
