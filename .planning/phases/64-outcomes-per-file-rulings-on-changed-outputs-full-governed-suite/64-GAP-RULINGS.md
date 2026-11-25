# Phase 64 -- gap-round rulings (64-REVIEW.md)

## G00 -- gap-closure scope (64-REVIEW.md)

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 1.

**Question as asked (verbatim):** "Phase 64 code review (64-REVIEW.md, 6b882d6e64): 1 critical, 7 warnings. CR64-01 (reproduced): CHECK64 ignores a rulings section whose heading uses a single hyphen or en dash instead of '-- ', so a Stop recorded under it would not halt later writes (D11.stop fails open). No such heading exists in this phase's records, so no outcome is affected, but fixing it means revising CHECK64. Your standing rule (2026-09-17) is to gap-close a Critical before closing a phase. WR64-04 (the ruled N02..N05 rewrites leave the 'masked' test name and assertions contradicting what it tests) and WR64-05 (CLEAN_DIGESTS still holds the old 94826fc0) are also real. How should Phase 64 close?"

**Options offered, in order:**

- `Gap-close CR64-01 first (Recommended)` -- "Pause before verification. Run /gsd-plan-phase 64 --gaps for CR64-01 (CHECK64 refuses any '## ' heading that is not exactly '## <ID> -- ', with a mutant) plus the warnings that need no new ruling (WR64-01/02/03/06/07, IN64-04). Execute it, re-review, then verify and close. WR64-04/05 go to you as their own questions in that gap plan."
- `Gap-close CR64-01 only` -- "Same, but the gap plan covers CR64-01 alone. Every warning is carried to the v6.5 milestone audit as named debt."
- `Verify now, carry all` -- "Run the verifier and close Phase 64 now. CR64-01 and every warning are carried to the milestone audit as named debt. This departs from the gap-close-Criticals rule for this one phase."

**Option selected (verbatim):** "Gap-close CR64-01 first (Recommended)"

**Free-text notes (verbatim):** none

## G01 -- tests/test_run_service_entry_sources.py (WR64-04)

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WR64-04 (64-REVIEW.md): in tests/test_run_service_entry_sources.py all four ruled N02..N05 branches of test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate end in return, so the original masking tail (lines 326-340: the MASKED_ROW, PLANT_DIGESTS and _plant_effects asserts) never runs, and the test name and module docstring (every row UNSUPPORTED / EVALUATOR_NOT_INVOKED, no row PASS or FAIL) now say the opposite of what the branches assert (N02 and N04 assert 9 PASS rows). Facts in 64-GAP-PACKET.md. Coherence with G02 is stated in the packet. What should happen to the test?"

**Options offered, in order:**

- `Carry as named debt` -- "No byte changes. The unreachable tail, the test name and the docstring are carried to the v6.5 milestone audit by name, with IN64-01/IN64-02; WR64-05 stays latent. No new plan."
- `Delete tail, keep name` -- "A NEW plan (after this ruling) prepares a diff that deletes the unreachable tail and the names only it reads (MASKED_ROW, _plant_effects, CLEAN_DIGESTS) and rewrites the module docstring to the measured behaviour; node ids unchanged; no import becomes unused (measured). The diff is put to you by its own sha256 (R64-06) and admitted by a CHECK revision. Resolves WR64-05 by deletion."
- `Delete tail and rename` -- "As Delete tail, keep name, plus renaming the test function to the measured behaviour. 4 node ids change; the old name stays in 42 tracked files (baseline, expected sets, the edits table, the 47/50 closed-phase check pins, these gap plans), so the next full governed run reports 4 baselined nodes absent and 4 new no-baseline nodes for you. Same admission path (own diff sha256, CHECK revision)."
- `Table-driven rewrite` -- "A NEW plan prepares one EXPECTED_COUNTS[plant] table and one assertion path (IN64-02) replacing the four branches and the tail. Same admission path (own diff sha256, CHECK revision); a larger diff than the delete options."

**Option selected (verbatim):** "Carry as named debt"

**Free-text notes (verbatim):** none

## G02 -- tests/test_run_service_entry_sources.py CLEAN_DIGESTS (WR64-05)

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "WR64-05 (64-REVIEW.md): CLEAN_DIGESTS[0] at tests/test_run_service_entry_sources.py:91 still holds the pre-phase clean package digest 94826fc0...; the new package golden hashes to 500a8e73.... It is read only by _plant_effects, which only the unreachable tail calls, so it is latent; REGEN's site table missed it and nothing sweeps tests/ for leftover old literals (4 files hold 94826fc0 at HEAD). Coherence with G01 is stated in the packet. What should happen?"

**Options offered, in order:**

- `Carry, latent` -- "No change. CLEAN_DIGESTS[0] stays the old digest, read only by the unreachable tail; carried to the v6.5 milestone audit by name. Coherent with every G01 option. No new plan."
- `Update constant + sweep` -- "A NEW plan changes CLEAN_DIGESTS[0] to 500a8e73... (one ruled constant line, admitted like the N edits by its own sha256 and a CHECK revision) and adds a REGEN test that sweeps tests/*.py for the old literals and requires every hit to be an OUTPUTS site path or a SAME_LITERAL_EXCLUDED path. Coherent only with G01 Carry as named debt or Table-driven rewrite."
- `Delete with G01 + sweep` -- "The constant is deleted with the G01 tail, plus the same REGEN sweep test. Coherent only with G01 Delete tail, keep name, Delete tail and rename, or Table-driven rewrite. A NEW plan, same admission path."
- `Sweep, site named` -- "A NEW plan adds only the REGEN sweep test, whose exception list names this one site with WR64-05; any other unlisted hit fails. The constant is unchanged. Coherent with every G01 option."

**Option selected (verbatim):** "Carry, latent"

**Free-text notes (verbatim):** none

## G03 -- 64-DISPATCH-CHECK-R2.py.txt self-test (64-10 carried item)

**Asked:** 2026-11-25, by the orchestrator's own AskUserQuestion, batch 2.

**Question as asked (verbatim):** "G03: CHECK64's --self-test fails at HEAD because its D7 fixture inserts the REGEN row into the manifest at the checked rev (64-10's carry ruling recorded that failure and carried it; its unchosen fix option said a fix needs a CHECK64 revision under its own ruling, and G00 does not name it). How should the new check CHECK64R2 (plan 64-12) be self-tested?"

**Options offered, in order:**

- `Fixed-rev hybrid in R2` -- "CHECK64R2's --self-test checks the PROBLEMS-0 baseline at the checked rev and runs every mutant and control over facts loaded at the fixed pre-apply rev e68dee1dd0, with the checked rev's rule and gap-record facts overlaid; it runs at HEAD and every later rev. Planner probe of this design over CHECK64 at 6b882d6e64: FIXTURE-BASELINE 0, SELF-TEST 120/120, 51 s (the D7-fixture-only alternative read 101/120). The 64-10 item is closed for R2; CHECK64 itself stays unedited with its HEAD failure recorded."
- `Evidence at --end FIXTURE_REV` -- "CHECK64R2's self-test evidence of record is --self-test --end e68dee1dd0c1272b1a6280690bc0d14d85fd8d79, as 64-10 did for CHECK64 (120/120 there). At HEAD --self-test keeps failing at the REGEN-row pin (ValueError, 16325 B). The two gap-specific mutants (D2.gap64, the D1 G00 pin) overlay the working-tree rule and gap record in memory, because those facts do not exist at e68dee1dd0. The 64-10 item stays carried to the v6.5 milestone audit."

**Option selected (verbatim):** "Fixed-rev hybrid in R2"

**Free-text notes (verbatim):** none
