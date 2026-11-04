# Phase 48 -- developer rulings before planning

After the read-only research (`48-RESEARCH.md`, agent-prepared, ruling on nothing) found one Q8 stop,
nine forced assertion changes and three further forks, the orchestrator asked six questions through
its own `AskUserQuestion` in the main session on 2026-11-04 (R48-01..04 in one call, R48-05..06 in a
second); no subagent sat between any question and its answer. An option marked "(Recommended)" was the
orchestrator's recommendation; a selection of it is the developer's ruling. These rulings refine
D48-01..08 in `48-CONTEXT.md`; where they differ, these govern.

## R48-01, header "WR44-03 code"

**Question as asked:** STOP under Q8 (WR44-03 / D48-05): your ruling said unbound resume inputs refuse with exit 33 or 35 using an existing code, but research (48-RESEARCH.md § 4) found no exact fit. SVC_FIXTURE_MANIFEST_UNREADABLE (exit 35) fits a missing fixture dir and a retained-set mismatch, by the R44-28 and R45 Q3 precedents. A wrong fixture dir or a different corpus reaches it only by stretching 'unreadable'. Bound-file drift has a code only at exit 34 (SVC_BOUND_FILE_DIGEST_MISMATCH), and through main it is refused at 34 before VERIFY anyway. Unbound applicability records (library only) have no refusal code. Which codes?

**Options offered, in order:**

- `35 for fixture/corpus/set, 34 drift (Recommended)` -- "SVC_FIXTURE_MANIFEST_UNREADABLE (35) for a missing or wrong fixture dir, a different corpus and a retained-set mismatch. SVC_BOUND_FILE_DIGEST_MISMATCH (34) for bound-file drift, matching main. Unbound applicability stays 'rebuild differs', sealing FAILED. No new code, and exit 34 is added to the ruling's '33 or 35'."
- `35 for fixture/corpus/set, drift seals FAILED` -- "The same use of 35, but bound-file drift stays in 'a bound rebuild differs' and seals FAILED, as today. No new code."
- `One new refusal code at 35` -- "A new, exact reason code (for example SVC_RESUME_INPUTS_UNBOUND) at exit 35 for every unbound cause. The code-set pins change; this authorizes that one code by name."

**Option selected (verbatim):** "35 for fixture/corpus/set, 34 drift (Recommended)"

**Free-text notes (verbatim):** none

## R48-02, header "F1-F9"

**Question as asked:** Research found nine assertion changes your Phase 48 rulings force but do not name (48-RESEARCH.md § Forced Assertion Changes): F1, a retained-seal test whose name becomes false (the next invocation exits 31, not 33); F2, a disarmed leg's error escapes run() instead of sealing RAISED; F3, a second handler-count pin (test_run_service_ledger.py:635) goes from 2 to 3; F4, T5 is rewritten as the regression guard; F5, four ledger-race tests get a stale-read stand-in in their set-up, assertions kept; F6-F8, three resume tests turn from FAILED interrupted into the refusal envelope; F9, crash-matrix plant-site ordinals move. Under Q8 each is a stop unless authorized. How should they be handled?

**Options offered, in order:**

- `Authorize all nine as listed (Recommended)` -- "Each change is authorized exactly as § Forced Assertion Changes states it, with each test renamed where its name becomes false. Any change beyond these nine is still a stop."
- `Authorize, but F5 as an assertion change` -- "The same, except the F5 stand-in is treated and reviewed as an assertion change, not set-up, and is listed in the Phase 51 packet."
- `Ask me item by item` -- "Put each of F1-F9 to you as its own question before 48-01 is dispatched."

**Option selected (verbatim):** "Authorize all nine as listed (Recommended)"

**Free-text notes (verbatim):** none

## R48-03, header "W2 residue"

**Question as asked:** CR45-W2 residue under concurrency: with the check moved before publish, a retained set that changes between the pre-check and _seal still leaves a package beside a FAILED record (the backstop fires after publish). Roadmap criterion 1 needs that residue accepted verbatim if it stays. How should it be ruled?

**Options offered, in order:**

- `Accept the race residue (Recommended)` -- "Accept it as a residual race: the backstop keeps the outer record honest, and the package-beside-FAILED case needs a concurrent change to the retained set. Recorded verbatim, with a threat row carrying accept."
- `Close it too` -- "Ask the planner for a design that also closes it, for example a re-check of the set inside the publish step. More code; a new design fork if it needs a new code."

**Option selected (verbatim):** "Accept the race residue (Recommended)"

**Free-text notes (verbatim):** none

## R48-04, header "Handler"

**Question as asked:** D48-03 half 1 (records built outside the handler) can be done two ways. Design B flattens the try and moves the coded seals into an else: clause: the RAISED seal moves from ordinal 7 to 4, there is one pin edit, and criterion 5 ('changes in a single commit') is met literally. Design C leaves the seal-site pin unchanged, but one plant key changes ('raised' loses its KeyError element). Which?

**Options offered, in order:**

- `Design B (Recommended)` -- "Flatten the try, with the coded seals in else:. One crash-matrix seal-site pin edit, made in a single commit, and every plant key kept."
- `Design C` -- "Keep today's site ordinals; change the 'raised' plant key instead. Criterion 5's single pin commit is then read as 'at most once'."

**Option selected (verbatim):** "Design B (Recommended)"

**Free-text notes (verbatim):** none

## R48-05, header "Cause name"

**Question as asked:** With D48-02 moved before publish, a fixture-only run whose corpus differs from the manifest seals FAILED SVC_FIXTURE_ASSEMBLY_REFUSED with cause RETAINED_OUTER_RECORD_ABSENT, the same cause it carries at HEAD (via package_binding_problem). For a run with no retained set, that cause name misdescribes the problem. What should the cause be?

**Options offered, in order:**

- `Keep the existing cause (Recommended)` -- "Keep RETAINED_OUTER_RECORD_ABSENT, so the FAILED record is byte-identical to HEAD's. The misnomer is stated in the docstring and in the Phase 51 packet."
- `Add one new cause code` -- "A new, exact cause for a fixture-only corpus difference. The retained cause-code set changes (14 to 15); this authorizes that one code by name."

**Option selected (verbatim):** "Keep the existing cause (Recommended)"

**Free-text notes (verbatim):** none

## R48-06, header "Replay code"

**Question as asked:** Side effect found by research: after Phase 48, replaying a fixture-only binding-refusal record reports REPLAY_STOP_DIFFERS where it reported REPLAY_SEAL_INCONSISTENT at HEAD, because no package now sits beside the FAILED record. No ruling names this. How should it be treated?

**Options offered, in order:**

- `Accept and pin it (Recommended)` -- "Accept the new replay outcome as a consequence of D48-01 and D48-02. A test pins REPLAY_STOP_DIFFERS for that case, and the change is listed in the Phase 51 packet."
- `Carry to the gate unpinned` -- "Don't pin it now. Report it in the Phase 51 packet for your ruling there."

**Option selected (verbatim):** "Accept and pin it (Recommended)"

**Free-text notes (verbatim):** none

---

## Scope as read by the orchestrator, stated so it can be corrected

- R48-01 widens D48-05's "(exit 33 or 35)" to include exit 34 for bound-file drift only, and names
  the two existing codes; no new code. Unbound applicability records (library only) stay FAILED.
- R48-02 authorizes F1-F9 exactly as `48-RESEARCH.md` § Forced Assertion Changes states them at the
  commit that records this file; any change beyond them is a stop (Q8). D48-03's authorized names
  (one new code, one new exit, the handler-count pin 2 -> 3) stand; F3 is the second assertion of
  that same count.
- Not ruled here: the new code's spelling and exit number (D48-03 leaves them to the planner; research
  proposes `SVC_COMMAND_RAISED_UNEXPECTEDLY` / 36), and the CONTEXT wording conflicts research noted
  (D48-06's "no caller changes" vs the F5 set-up changes; D48-05's "verify_failed rows change" vs the
  measured 104 -> 104), which these rulings resolve by authorizing F5 and by the measured design.
