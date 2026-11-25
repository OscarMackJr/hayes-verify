# Phase 64 -- gap packet (G01 WR64-04, G02 WR64-05, G03 CHECK64R2 self-test)

Agent-written by the orchestrator in plan 64-11 Task 2. It records measured facts and offers options; it rules on
nothing and recommends nothing (the developer's instruction of 2026-11-25, carried in the gap plan: "Prepare the options
with their measured consequences. Do not pick."). Rulings are recorded only in `64-GAP-RULINGS.md`. G00 (the gap-closure
scope ruling) is already recorded there.

## Measured facts

Measured by `$SCRATCH/64-11-measure.py` at PLAN_BASE `6868b854b451f22c33bfa418f67d033703b72200` (G0). Two facts differ
from the planner's figures. The developer ruled, at the Task 2 STOP, "Use measured values": `_plant_effects` spans 148-157
by AST (the planner's 148-158 counted the trailing blank line), and the old test name is in 42 tracked files at HEAD (41
at the planning base `6b882d6e64` plus `64-11-PLAN.md`), not 40.

```
HEAD 7a4877405755690e2f2fffa5792af16e937abcbf
FACT plants 4
FACT plant_branches_ending_in_return 4
FACT branches_cover_every_plant True
FACT tail_lines 326-340
FACT MASKED_ROW_lines 69-69
FACT CLEAN_DIGESTS_lines 90-93
FACT _plant_effects_lines 148-157
FACT MASKED_ROW_readers ['tail']
FACT _plant_effects_readers ['tail']
FACT CLEAN_DIGESTS_readers ['_plant_effects']
FACT CLEAN_DIGESTS_0 94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3
FACT golden_sha256 500a8e73d6b03573582aa58dbb30ce99fb301e3fdc953bd01a85eb54aa3e9704
FACT CLEAN_DIGESTS_1_equals_golden_corpus True
FACT docstring_says_no_row_PASS_or_FAIL True
FACT branches_asserting_PASS_count_9 ['drop_every_platform_record', 'drop_the_first_record']
FACT old_literal_test_files ['tests/test_demo3_run_request.py', 'tests/test_ems_v2_output_regen.py', 'tests/test_run_service_entry_sources.py', 'tests/test_run_service_terminal.py']
FACT test_name_tracked_files 42
REPORT imports_unused_if_tail_and_helpers_deleted []
```

Every change option below implies a NEW plan, written after this ruling and not part of this gap round's plans
64-12..64-15, because CHECK64 `D11.content` pins `tests/test_run_service_entry_sources.py` to its E63 bytes plus the
ruled N02..N05 edits. Any new diff is put to the developer by its own sha256 (R64-06) and admitted by a CHECK revision. No
option implies a full governed run; the developer may rule one separately.

Coherence of a G01/G02 pair: `Delete with G01 + sweep` is coherent only with G01 `Delete tail, keep name`, `Delete tail
and rename` or `Table-driven rewrite`; `Update constant + sweep` is coherent only with G01 `Carry as named debt` or
`Table-driven rewrite`; `Carry, latent` and `Sweep, site named` are coherent with every G01 option. An incoherent pair is
recorded as given and both are asked again (`G01-R1` / `G02-R1`); the orchestrator never resolves it.

## G01 -- tests/test_run_service_entry_sources.py (WR64-04)

- Header: G01 WR64-04
- Question: WR64-04 (64-REVIEW.md): in tests/test_run_service_entry_sources.py all four ruled N02..N05 branches of test_a_missing_source_through_the_run_is_masked_by_the_applicability_gate end in return, so the original masking tail (lines 326-340: the MASKED_ROW, PLANT_DIGESTS and _plant_effects asserts) never runs, and the test name and module docstring (every row UNSUPPORTED / EVALUATOR_NOT_INVOKED, no row PASS or FAIL) now say the opposite of what the branches assert (N02 and N04 assert 9 PASS rows). Facts in 64-GAP-PACKET.md. Coherence with G02 is stated in the packet. What should happen to the test?
- Option 1 label: Carry as named debt
- Option 1 description: No byte changes. The unreachable tail, the test name and the docstring are carried to the v6.5 milestone audit by name, with IN64-01/IN64-02; WR64-05 stays latent. No new plan.
- Option 2 label: Delete tail, keep name
- Option 2 description: A NEW plan (after this ruling) prepares a diff that deletes the unreachable tail and the names only it reads (MASKED_ROW, _plant_effects, CLEAN_DIGESTS) and rewrites the module docstring to the measured behaviour; node ids unchanged; no import becomes unused (measured). The diff is put to you by its own sha256 (R64-06) and admitted by a CHECK revision. Resolves WR64-05 by deletion.
- Option 3 label: Delete tail and rename
- Option 3 description: As Delete tail, keep name, plus renaming the test function to the measured behaviour. 4 node ids change; the old name stays in 42 tracked files (baseline, expected sets, the edits table, the 47/50 closed-phase check pins, these gap plans), so the next full governed run reports 4 baselined nodes absent and 4 new no-baseline nodes for you. Same admission path (own diff sha256, CHECK revision).
- Option 4 label: Table-driven rewrite
- Option 4 description: A NEW plan prepares one EXPECTED_COUNTS[plant] table and one assertion path (IN64-02) replacing the four branches and the tail. Same admission path (own diff sha256, CHECK revision); a larger diff than the delete options.

## G02 -- tests/test_run_service_entry_sources.py CLEAN_DIGESTS (WR64-05)

- Header: G02 WR64-05
- Question: WR64-05 (64-REVIEW.md): CLEAN_DIGESTS[0] at tests/test_run_service_entry_sources.py:91 still holds the pre-phase clean package digest 94826fc0...; the new package golden hashes to 500a8e73.... It is read only by _plant_effects, which only the unreachable tail calls, so it is latent; REGEN's site table missed it and nothing sweeps tests/ for leftover old literals (4 files hold 94826fc0 at HEAD). Coherence with G01 is stated in the packet. What should happen?
- Option 1 label: Carry, latent
- Option 1 description: No change. CLEAN_DIGESTS[0] stays the old digest, read only by the unreachable tail; carried to the v6.5 milestone audit by name. Coherent with every G01 option. No new plan.
- Option 2 label: Update constant + sweep
- Option 2 description: A NEW plan changes CLEAN_DIGESTS[0] to 500a8e73... (one ruled constant line, admitted like the N edits by its own sha256 and a CHECK revision) and adds a REGEN test that sweeps tests/*.py for the old literals and requires every hit to be an OUTPUTS site path or a SAME_LITERAL_EXCLUDED path. Coherent only with G01 Carry as named debt or Table-driven rewrite.
- Option 3 label: Delete with G01 + sweep
- Option 3 description: The constant is deleted with the G01 tail, plus the same REGEN sweep test. Coherent only with G01 Delete tail, keep name, Delete tail and rename, or Table-driven rewrite. A NEW plan, same admission path.
- Option 4 label: Sweep, site named
- Option 4 description: A NEW plan adds only the REGEN sweep test, whose exception list names this one site with WR64-05; any other unlisted hit fails. The constant is unchanged. Coherent with every G01 option.

## G03 -- 64-DISPATCH-CHECK-R2.py.txt self-test (64-10 carried item)

- Header: G03 selftest
- Question: G03: CHECK64's --self-test fails at HEAD because its D7 fixture inserts the REGEN row into the manifest at the checked rev (64-10's carry ruling recorded that failure and carried it; its unchosen fix option said a fix needs a CHECK64 revision under its own ruling, and G00 does not name it). How should the new check CHECK64R2 (plan 64-12) be self-tested?
- Option 1 label: Fixed-rev hybrid in R2
- Option 1 description: CHECK64R2's --self-test checks the PROBLEMS-0 baseline at the checked rev and runs every mutant and control over facts loaded at the fixed pre-apply rev e68dee1dd0, with the checked rev's rule and gap-record facts overlaid; it runs at HEAD and every later rev. Planner probe of this design over CHECK64 at 6b882d6e64: FIXTURE-BASELINE 0, SELF-TEST 120/120, 51 s (the D7-fixture-only alternative read 101/120). The 64-10 item is closed for R2; CHECK64 itself stays unedited with its HEAD failure recorded.
- Option 2 label: Evidence at --end FIXTURE_REV
- Option 2 description: CHECK64R2's self-test evidence of record is --self-test --end e68dee1dd0c1272b1a6280690bc0d14d85fd8d79, as 64-10 did for CHECK64 (120/120 there). At HEAD --self-test keeps failing at the REGEN-row pin (ValueError, 16325 B). The two gap-specific mutants (D2.gap64, the D1 G00 pin) overlay the working-tree rule and gap record in memory, because those facts do not exist at e68dee1dd0. The 64-10 item stays carried to the v6.5 milestone audit.
