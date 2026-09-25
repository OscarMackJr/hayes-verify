# Phase 26 deferred items (out-of-scope discoveries)

Recorded by the 26-03 executor per the SCOPE BOUNDARY rule: pre-existing failures in files this
plan did not touch are logged here, not fixed here.

## Inherited from Phase 25 (unchanged, still present)

`DI-25-01`, `DI-25-02` and `DI-25-03` (`.planning/phases/25-deterministic-collectors-evaluators/
deferred-items.md`) are still present on this tree and are not this plan's. Re-observed in this
plan's full-suite run (below) at the same shape.

## DI-26-01: `14-14-SUMMARY.md` hides two real Markdown headings from the checkpoint fence mask

`tests/test_governance_coverage_phase_fourteen_checkpoint.py::
test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` fails: the repaired
fence mask still hides two real headings in the committed `14-14-SUMMARY.md` --
`"## Task 3 -- ... Status"` at line 118 and `"## Task 5 -- ... Status"` at line 124.

This is Phase 14 governance-document content, unrelated to ENTRY-01 or any file this plan
(26-01/02/03) touches. Nothing in Plan 26-03 reads, writes, or cites `14-14-SUMMARY.md` or the
checkpoint-fence-mask module. Not fixed here.

## DI-26-02: the mutation-kill harness reports the Phase 14 checkpoint module's baseline as non-green

`tests/test_governance_gate_mutation_kills.py::
test_the_mutation_harness_is_not_vacuous_and_restores_every_module` fails as a direct downstream
consequence of DI-26-01: the harness's own pre-sweep baseline check requires every targeted
module's tests to be green before mutating, and `test_governance_coverage_phase_fourteen_
checkpoint.py` is not. One root cause, two failing tests. Not fixed here, for the same reason as
DI-26-01.

## Net effect on this plan's full-suite run

Full-suite command: `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock`
(no path filter). First run, before this plan's own deviation fixes below, read:

    15 failed, 3847 passed, 1 skipped in 4768.67s (1:19:28)

Of the 15: 2 were DI-25-03 (`.claude/hooks/*.py` ungated, pre-existing), 2 were DI-25-01
(pre-existing), 1 was DI-25-02 (pre-existing), 2 were DI-26-01/02 (newly observed, Phase 14,
unrelated), and **8 were a real regression this plan's own new module caused** (see
`26-03-SUMMARY.md`'s Deviations section: `demo1a_run_entrypoint.py` was flagged by
`tests/test_demo1a_profile_boundaries.py` (6 tests, D23-18(a)/SEC-23-01 profile-gate bypass) and
`tests/test_demo1a_phase_governance.py` (2 tests: a "bare python" prose false-positive and a stale
`demo1a_*.py` module-count pin) -- all 8 fixed in this plan's own commits, not deferred. After the
fix, a targeted re-run of the three affected files read `42 passed, 1 skipped` (0 failed).

The full, unfiltered suite was not re-run to completion a second time after the fix (a second
~80-minute run was judged disproportionate to re-confirming eight already-isolated, already-green
tests); the targeted re-run is the evidence for the fix, and the untouched DI-25-01/02/03 and
DI-26-01/02 clusters were not expected to be affected by a change scoped to
`demo1a_run_entrypoint.py`, `test_demo1a_profile_boundaries.py` and `test_demo1a_phase_governance.py`.

## DI-26-03: a stale cardinality enumeration in `demo1a_profile_ancestry.py`'s own module docstring

`src/hayes_verify/demo1a_profile_ancestry.py`'s module docstring reads "The cardinality pins are
raises, not asserts (IN-06). The 4, 15, 71 and 15 pins below go through `_require_cardinality`" --
the fourth number names `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS`'s own cardinality, which
was already 22 (not 15) before plan 26-05 touched it, and is 26 after. No test pins this prose
sentence's own numbers (`test_the_path_set_cardinality_pins_survive_optimisation` checks the real
constants via `ast`, never this docstring's text), so nothing failed. Pre-existing before this
plan (present at 20 and at 22 across plans 26-02/26-03, neither of which touched this docstring
line either); out of scope for plan 26-05, which only widens the declared-path set and its
cardinality pin. Not fixed here.

## DI-26-04: `.gitattributes`' required edit moves a RECON-01/02 population path past its pinned measurement

`tests/test_demo1a_reconciliation.py::
test_no_tracked_population_path_has_moved_since_the_measurement_commit` fails after plan 26-05
Task 1 appends three `-text` pins to `.gitattributes`: `.gitattributes` is one of the 289 paths in
the DEMO-1A origin/main reconciliation population, and its blob at HEAD no longer equals the blob
recorded against `BRANCH_MEASUREMENT_COMMIT` (`c83f6bbb964e15b1ed2c4342ee23c13bef8158ed`).

This is a **new** failure, correctly attributable to this plan (unlike every other item in this
file), and it is the direct, unavoidable consequence of a change the plan requires: T-26-52's
mitigation (Task 1) is exactly "append one `.gitattributes` `-text` pin per golden," and there is
no way to satisfy it without moving this file's blob. The alternative -- leaving T-26-52
unmitigated to keep the reconciliation pin green -- would be worse: T-26-52 is this phase's own
threat-model requirement; RECON-01/02's reconciliation baseline is a different milestone's
tracking record.

`tests/test_demo1a_reconciliation.py`'s own module docstring names the correct response: "a dated
supersession record -- a new measurement, written down, with its date and cause -- and never a
silent re-pin of these literals." Writing that record (re-measuring some or all of the 289
population paths' current presence/blob state and superseding `BRANCH_MEASUREMENT_COMMIT`) is a
substantial act belonging to whoever owns the RECON-01/02 reconciliation record next, not something
this plan's own file set (`tests/test_demo1a_golden_package_sweep_coverage.py`, `.gitattributes`,
and the other 26-05 files) authorizes inventing incidentally. Not fixed here; not silently
re-pinned either.

## DI-26-05: two threat rows cite a check by a name or scope that does not resolve

Found by the orchestrator's own post-execution audit of all 61 Phase 26 threat rows, run after the
phase executed. The audit required every `mitigate` row to name a check that **exists in the tree**,
rather than one a task merely promised — the stronger criterion the pre-dispatch audit could not
apply. 52 mitigate rows, 9 accept rows. 48 resolved cleanly. Two did not:

**T-26-55 (26-05-PLAN.md) — name drift. The control exists; the citation does not resolve.**
The row cites
`test_no_phase_twenty_six_document_invokes_an_unbound_interpreter_outside_the_pinned_exemptions`.
No such test exists. The test actually built is
`test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions`
(`tests/test_demo1a_phase26_governance.py`), and it does exactly what the row describes —
bidirectional set equality against a cardinality-pinned exemption set, with an injected-line
non-vacuity leg beside it. So the mitigation is real and enforced; only the name in the register is
wrong.

This is recorded rather than quietly corrected because it is the failure mode CLAUDE.md's
threat-model rule exists to catch: "The security audit found them only by going looking for the named
mechanism and not finding it." A reader auditing this register by following its citations would
conclude the control is absent. The register is the artifact at fault, not the tree.

**T-26-03 (26-01-PLAN.md) — task-scoped citation, no durable name.**
The row's mitigation reads "Task 2's `<automated>` check reads the file's raw bytes and exits
non-zero if any `\r` is present." That named no persistent check, because none existed when 26-01
was written. One exists now: `test_no_phase_twenty_six_document_carries_a_raw_byte_offence`, whose
`_DOCUMENT_GLOB` of `26-*.md` covers `26-DECISION-RUN-ID.md`, with
`test_the_raw_byte_check_fires_on_a_planted_carriage_return` as its negative control. The row should
cite that test.

**Why neither is fixed here.** Both plans are committed and were executed against as written; editing
a committed plan's threat register after execution would make the register disagree with what the
executors actually consumed. The correct remedy is a register correction made deliberately, with this
item cited — not an in-place edit at phase close.

**Both controls were verified present and working** during this audit. No threat is unmitigated; two
are miscited.

**Audit reproducibility.** The audit script parses the LAST `<threat_model>` block per plan (plans
embed the literal tag inside verify one-liners, and a first-match parse has previously reported
"rows 0"), excludes plan text entirely from the satisfier corpus so a row cannot satisfy itself, and
asserts both a non-zero row count and a tree corpus over 500,000 characters so it cannot pass
vacuously. Measured corpus: 7,013,705 characters.

## DI-26-06: the two `test_demo0_terminal_determinism` failures are a pre-existing timeout margin, not a Phase 26 regression

Triaged by the orchestrator at the Phase 26 resume (2026-09-24), because the two failures appeared
in the orchestrator's full-suite run (`11 failed, 3871 passed, 8313.73s`) but in neither 26-04's nor
26-05's.

**What fails.** `test_two_seeded_subprocess_builds_are_equivalent_modulo_the_volatile_allowlist` and
`test_a_non_volatile_or_sibling_difference_between_builds_is_detected`
(`tests/test_demo0_terminal_determinism.py`, Phase 19, last touched `56d24197d4`). Neither failure
is an assertion. Both are `subprocess.TimeoutExpired` from `_build_pair`, whose
`hayes_verify.demo0_summary` subprocess is bounded by `_SUMMARY_BUILD_TIMEOUT = 180` seconds. No
determinism property was checked, so none was violated.

**Why Phase 26 cannot have changed the output.** `git diff --stat 2bca79e1a9 ffe6174c8e -- src/
pyproject.toml .gitattributes generated/demo/` names only `demo1a_assessment_package_writer.py`
(new), `demo1a_run_entrypoint.py` (new), `demo1a_profile_ancestry.py` and `.gitattributes`.
`demo0_summary.py` imports none of the three modules, and no `generated/demo/` input moved.

**Measured timing.** Each figure is one `demo0_summary --output` build with `PYTHONHASHSEED=0`, run
by the orchestrator with no pytest running. The pre- and post-26 builds each ran in a detached
scratch `git worktree` at the named commit, next to the main tree so that `../ems` resolves
identically. `PYTHONPATH` pointed at that worktree's `src`, and the import origin was printed and
confirmed. The untracked DEMO-0 spec document was copied in byte-identical (sha256 prefix
`89412B15331A`). Without it, both builds refuse `SPEC_SOURCE_UNPARSEABLE` in about 1 s.

| Tree | Commit | History depth | Build time |
|------|--------|---------------|------------|
| before Phase 26 | `2bca79e1a9` | 1795 commits | **178.6 s** (exit 0) |
| end of Phase 26 | `ffe6174c8e` | 1824 commits | 190.6 s (exit 0) |
| main tree HEAD | `51d01e1002` | — | 181.2 s (exit 0) |

The build already sat 1.4 s under the 180 s limit **before any Phase 26 commit**, so whether the two
tests pass is decided by run-to-run timing noise. That explains why they passed in 26-04's and
26-05's runs and failed in the orchestrator's. The 12 s spread between the two worktree runs is not
attributed to Phase 26: the post-26 build overlapped the start of the phase code-review agent, and
the HEAD build (code identical to `ffe6174c8e` in `src/`) took 181.2 s. One sample per tree cannot
separate a few seconds of real cost from noise, and this record does not claim to.

**Root cause (inherited).** The file's docstring budgets "on the order of a minute" per build, and
the build re-runs the full PUSHES/MERGES commit walk. The walked history has grown from 1324 commits
at `56d24197d4` (2026-09-14) to 1795 before Phase 26. Phase 26 added 29.

**Why not fixed here.** Raising `_SUMMARY_BUILD_TIMEOUT` is a change to a Phase 19 test's budget,
and it is outside every Phase 26 plan's file set. The durable remedy is that test's owner's call:
either widen the budget with the measurement recorded, or bound the walk. Carried open, attributed
to the growth of the history, not to Phase 26.

## DI-26-07: platform recorded-response evidence records carry the contracted commit's committer instant -- an orchestrator decision, not a developer ruling

**Status: to be disclosed to the developer at phase close.** This entry records a decision. It is
not a deferred defect.

**The choice.** Since plan 26-11 (CR-05), every evidence record `main` produces carries the
contracted commit's committer instant as its `recorded_at_utc`. That instant is read from the commit
object by `demo1a_run_entrypoint.fixture_evidence_recorded_at_utc`, through
`demo1a_git_reader.read_commit`'s `committer_epoch`. This is true of the repository records and of
the **platform recorded-response records**. The committed platform recorded-response fixtures carry
no instant of their own, so the platform records also take the contracted commit's committer
instant: "the instant of the immutable target state this run's evidence is bound to".

**Provenance.** This is an **orchestrator decision, made on 2026-09-24. It is not a developer
ruling**, and it must not be read or cited as one. No developer was asked, and no developer
answered. Only the repository-record derivation rests on a recorded measured fact:
`21-DECISION-RECORD.md` § D3 records that `evidence_records[*].recorded_at_utc` "is a
fixture-authored constant … not a build-time stamp". That text is a measured fact the D3 ruling was
made against, not a ruling. Nothing recorded settles which instant a platform record should carry.

**Why this choice was available.** It needs no fourth volatile pointer, and D3 stays at exactly
three. It needs no schema change: `recorded_at_utc` is typed `utc_timestamp` and nothing more. The
`FIXTURE_EVIDENCE_ONLY` limitation, present in every package, already discloses that platform
evidence is authored rather than acquired.

**What the developer may want to decide.** Two alternatives exist:

- a per-fixture instant authored into the platform recorded-response files;
- the run clock, read once. This would need a D3 ruling, because it varies outside the three
  pointers.

Either one changes the committed goldens once plan 26-12 regenerates them.

**Where it is written.** The `demo1a_run_entrypoint.py` module docstring and
`fixture_evidence_recorded_at_utc`'s docstring label it the same way. So does
`26-11-SUMMARY.md`.

Reproduction of the enforcing tests:

    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_run_entrypoint.py

## DI-26-08: T-26-12 cites a test that plan 26-08 removed and replaced

Recorded by the orchestrator at the Phase 26 close, 2026-09-24. It has the same class as DI-26-05:
the control exists and works, but the register's citation no longer resolves.

`26-02-PLAN.md`'s threat row T-26-12 cites
`test_a_dangling_self_referential_symlink_is_refused_as_path_link_unresolvable`. Plan 26-08 (WR-03)
removed that test because it asserted the wrong code on what is actually a real link cycle:
`os.stat` fails with winerror 1921 on a self-referential link. 26-08 replaced it with two tests in
`tests/test_demo1a_assessment_package_writer.py`:

- `test_a_self_referential_symlink_is_refused_as_path_link_cycle`, the real-cycle case, now correctly
  refused as `PATH_LINK_CYCLE`.
- `test_a_dangling_symlink_to_a_missing_target_is_refused_as_path_link_unresolvable`, the genuinely
  dangling case.

The rename map is in 26-08's ledger section and in `26-08-SUMMARY.md`. The orchestrator re-ran the
writer file after 26-08 (`34 passed`), so both replacement controls exist and pass.

**Why it is not corrected in place.** 26-02-PLAN.md is committed and was executed as written. The
remedy is a deliberate register correction that cites this item, the same remedy DI-26-05 names.

## Close rulings applied (26-CLOSE-RULINGS.md, 2026-09-24)

These are the developer's rulings, given through the orchestrator's AskUserQuestion after
26-VERIFICATION.md returned `human_needed`. They are recorded verbatim in `26-CLOSE-RULINGS.md`,
committed on its own as e614b2e6e0. The paragraphs below state their effect on the items above. Each
earlier item's own text is left as written.

- **DI-26-04, R26-03, "Confirmed as stated".** DI-26-04 closes open. The remedy is a dated
  supersession record by the RECON-01/02 baseline's next owner, and re-pinning stays rejected. The
  verifier noted that the phase directory held only agent statements of that ruling; R26-03 is its
  verbatim record.
- **DI-26-07, R26-01, "Accept commit instant (Recommended)".** Platform evidence records carrying
  the contracted commit's committer instant is now **developer-accepted**. It is no longer only an
  orchestrator decision awaiting disclosure.
- **IN-05, R26-02, "Gap-close IN-05 (Recommended)".** IN-05 is closed by gap-closure plan 26-13,
  not carried open.

## DI-26-09: items carried open at close by developer ruling R26-04 ("Carry as disclosed (Recommended)")

None of these is a fail-open today. Each stays open, as information, for a later owner.

- **WR-10 (26-REVIEW.md).** The 24-line prose-exemption set in `tests/test_demo1a_phase26_governance.py`
  is keyed on stripped text alone, with no file or count. Seven entries are runnable bare-runner command
  lines from the byte-pinned 26-RESEARCH.md. No offence is hidden today.
- **IN-01.** The writer's segment check does not refuse an embedded NUL, a trailing dot or space, or a
  reserved device name. The entry point only ever passes the constant `("package.json",)`.
- **IN-03.** `_evidence_records_of` and `_split_conditions` de-duplicate last-wins, which is DI-25-04's
  shape at package level. This is harmless while collectors draw from one acquisition result.
- **T-26-110 (26-11-PLAN.md), found by the verifier.** The row names no test function. The control
  exists: the `%ct` leg of `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist`.
  This is the same register-citation class as DI-26-05 and DI-26-08.
- **Caller-controlled `registry` and `ems_repository_root`, found by the verifier.** After CR-01's fix,
  a caller can still supply these to `run_assessment` and `replay_sealed_package`, and `main` exposes
  `--registry` and `--ems-repository-root`. No Phase 26 threat row names either one. This is an
  omission in the register, not a false claim. The evidence seams themselves are accepted by T-26-94.

**Correction (orchestrator, 2026-09-25):** this item's first version also listed "the goldens' time
coincidence" under R26-04's heading. R26-04's question never named it, so that listing overstated the
ruling. It is removed from this list and recorded in DI-26-10 under R26-06, which covers it. The
verifier caught the error in its re-verification (982ac337aa).

## DI-26-10: items carried open by developer ruling R26-06 ("Carry as disclosed (Recommended)")

These were found by the verifier and were never put to the developer in R26-04. R26-06 (recorded
verbatim in `26-CLOSE-RULINGS.md`, 2b6e33d6ec) carries them open as information.

- **(a) The goldens' time coincidence.** The pinned fixture commit time equals the goldens' fixed
  run-clock time (both 2026-09-23T00:00:00Z). So the goldens alone cannot catch evidence stamped from
  the run clock. `test_two_real_runs_over_unchanged_fixtures_agree_except_the_allowlist` and its
  `%ct` leg enforce CR-05.
- **(b) The citation shape of T-26-01 and T-26-02.** Both rows (26-01-PLAN.md) cite a task-scoped
  check, the same shape DI-26-05 records for T-26-03. The durable control is the same:
  `test_no_phase_twenty_six_document_carries_a_raw_byte_offence`, with the D26-05 record byte-pinned
  by 26-06.
- **(c) A missing note in 26-12-SUMMARY.** It does not say that the regenerated goldens bake in the
  DI-26-07 commit instant. DI-26-07 is developer-accepted (R26-01), so the goldens are correct. Only
  the SUMMARY's narrative omits it.

## The run-output root link residual: routed to gap closure by R26-05

The re-verification (982ac337aa) found that a junction or link standing in for
`evidence/demo1a_runs`, or for any of its ancestors, is accepted by 26-13's lexical check and
followed by the writer. R26-05 ("Gap-close it (Recommended)") routes it to plan 26-14. It is not
carried open.
