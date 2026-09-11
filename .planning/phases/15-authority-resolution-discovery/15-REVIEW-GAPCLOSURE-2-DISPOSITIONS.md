# Phase 15 -- Round-3 Gap-Closure Re-Review Dispositions

**Written:** 2026-09-10/11, plan `15-32` Task 2. A standalone, citable disclosure record over
`.planning/phases/15-authority-resolution-discovery/15-REVIEW-GAPCLOSURE-2.md` (commit
`6c03d2b095`) -- the round-2 re-review of gap-closure plans `15-18`..`15-27`'s own surface. It
does not append to, edit, or overwrite that document -- its 11 finding IDs (`GC2-WR-01`..`GC2-WR-04`,
`GC2-IN-01`..`GC2-IN-07`) are what this record cites, and `15-REVIEW-GAPCLOSURE-2.md` remains
byte-unchanged since that commit
(`tests/test_demo0_review_dispositions.py::test_the_round_two_rereview_is_byte_unchanged_since_its_commit`,
confirmed by `git hash-object` against the committed blob, both read-only `--no-optional-locks`
git calls). Following `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s own precedent (itself following
`15-REVIEW-DISPOSITIONS.md`'s, which followed `13-REVIEW-DISPOSITIONS.md`'s), with the same
five-column table shape (`| ID | Severity | Disposition | Enforcing check or reason | Closing
plan |`).

**Any further review of the round-3 gap-closure surface (plans `15-28`..`15-32`) is directed to a
new document with its own distinct ID prefix, never to a re-review of `15-REVIEW.md`,
`15-REVIEW-GAPCLOSURE.md` or `15-REVIEW-GAPCLOSURE-2.md`.** All three are cited by ID throughout
this record and must never be overwritten;
`tests/test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit`,
`::test_the_gap_closure_review_is_byte_unchanged_since_its_commit` and
`::test_the_round_two_rereview_is_byte_unchanged_since_its_commit` enforce that going forward. See
"The re-review path" below.

## The fact a reader must not have to discover

`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md` reported all 15 of `15-REVIEW-GAPCLOSURE.md`'s own findings
dispositioned (14 `closed`, 1 `corrected`). The round-2 re-review measured that the round-1 lesson
recurred in four more places -- a fix closed the measured input, and a neighbour of that input
stayed open:

- **GC-WR-02's self-naming refusal (closed by GC-WR-02) was still a raw string comparison
  (GC2-WR-01).** A committed file naming itself as its own activation record still reached
  `ACTIVATED` through the reader-backed resolver when the record path was spelled with a leading
  `./`, a doubled separator, an interior dot segment, a backslash, a trailing separator, a
  trailing dot or space, a colon stream suffix, a short-name segment, or another letter case.
- **GC-WR-05's row named two tests that stayed green with its own central fix removed
  (GC2-WR-02).** Neutralising unusable-entry detection left both cited tests passing; only an
  uncited mutation-kill test caught it. The row's own "sixth independent shape" could never fire
  alone at all (GC2-IN-01).
- **GC-WR-03 replaced every `rglob` in component discovery, but not the one in
  `demo0_authority_record.py` (GC2-WR-03).** An unreadable subdirectory under a discovered path
  silently dropped a CANDIDATE file from the record's own structured classification field.
- **GC-WR-08's widened interpreter-binding detector still missed ten measured forms, and the
  soft-wrap guard had one more neighbour gap (GC2-WR-04).** Runner-name case variants, the legacy
  dotted alias, tool-runner wrappers, list-item/subshell/substitution/chain command starts,
  directory-change wrappers beyond `cd`, and a soft-wrap guard honouring any trailing `-m`
  regardless of what preceded it.

Neither this round's own two CRITICAL-adjacent WARNING findings (GC2-WR-01, GC2-WR-02) reached
wrong authority through the shipped build path at review time: D15-19 caps activation harm at
relabelling an already-`PUBLISHED` row, and the real corroborator at HEAD carries no unusable
entry. That is the review's own basis for 0 critical / 4 warning / 7 info.

Every warning and every reachable info item is closed or corrected by this record, per plans
`15-28`..`15-32`. The one residual with no code fix in this round, GC2-IN-03, is dispositioned
`accept` for a stated, unreachable-at-HEAD reason (see its row below), confirmed by the
developer's own 2026-09-10 ruling.

## The 11 round-2 re-review findings, dispositioned

Three disposition values, matching the two earlier records' own vocabulary: `closed` (names a
check that now enforces it, confirmed present in the tree before this row was written),
`corrected` (prose-only -- the defect was a stale or false claim, not a missing control), and
`accept` (states the reason a residual risk is taken). Every `closed` row below was confirmed,
before being written, to resolve via
`tests/test_demo0_review_dispositions.py::_defines_test` -- an `ast.parse` module-level
`FunctionDef` lookup, never a substring match -- and every citation in a `closed` row's own cell
resolves, not merely one, and never a bare name with no preceding file mention
(`tests/test_demo0_review_dispositions.py::_closed_row_problems`, this round's own GC2-IN-04
closure below).

| ID | Severity | Disposition | Enforcing check or reason | Closing plan |
|---|---|---|---|---|
| GC2-WR-01 | WARNING | closed | tests/test_demo0_source_classifier.py::test_an_activation_record_naming_itself_never_activates, ::test_a_non_canonical_activation_record_path_never_activates, ::test_the_canonical_repository_path_predicate_is_pinned, tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_refuses_a_self_naming_absent_or_escaping_record_path, ::test_the_reader_backed_resolver_refuses_every_non_canonical_record_spelling, via is_canonical_repository_path and activation_record_path_is_admissible -- refuse, not normalise, a non-canonical or self-naming spelling, shared by the pure layer and the reader-backed resolver so neither can drift from the other (T-15-403) | 15-28 |
| GC2-WR-02 | WARNING | closed | tests/test_demo0_population_gate.py::test_a_corroborator_entry_without_a_usable_control_id_or_a_duplicate_is_refused, ::test_each_corroborator_entry_shape_is_named_where_the_entry_count_agrees, tests/test_demo0_population_gate_mutation_kills.py::test_every_declared_mutant_is_killed_by_its_named_control, via exact-BLOCKING_REASON-text assertions replacing the old prefix-plus-substring("80") rule, plus the new isolation test observing shapes (d) and (e) each alone -- 15-29 measured test_every_declared_mutant_is_killed_by_its_named_control as the mutation-side check that fails under both (d)-off and (e)-off, where the pre-fix unit test passed | 15-29 |
| GC2-WR-03 | WARNING | closed | tests/test_demo0_authority_record.py::test_an_unreadable_subdirectory_leaves_a_discovered_directory_unresolved_not_narrowed, ::test_no_demo0_module_expands_a_directory_with_rglob, via _discovered_path_classifications walking with the raising _walk_files (os.walk, re-raising onerror) instead of rglob, recording one UNRESOLVED / SOURCE_READ_FAILED entry for a failed directory rather than silently omitting its files | 15-30 |
| GC2-WR-04 | WARNING | closed | tests/test_demo0_phase_governance.py::test_the_detector_flags_case_variants_windowless_bare_runners_and_cd_prefixes, ::test_the_soft_wrap_guard_honours_only_a_bound_module_flag, ::test_the_detector_still_ignores_prose_and_the_bound_runner, via the case-insensitive, dotted-alias- and tool-runner-wrapper-widened runner pattern, the five new command-start shapes, the six-spelling case-insensitive directory-change rule, and the soft-wrap guard now honouring only a previous line whose trailing module flag itself follows a bound interpreter -- 15-31's own SUMMARY discloses that two of its sixteen new legs (a double-bar chain, and a file-path-plus-double-colon node-id) were measured already passing on the unwidened detector for structural reasons unrelated to the widening each was meant to exercise; both legs stay as true, required assertions, and a further leg (a bare double-colon node-id with no path separator) was added to give the double-colon widening its own genuine RED | 15-31 |
| GC2-IN-01 | INFO | closed | tests/test_demo0_population_gate.py::test_the_entry_count_shape_never_fires_alone, via a deterministic itertools.product grid (72 cases) proving arm 9's sixth detail line, the entry-count shape, is logically subsumed by the other five and can never fire alone | 15-29 |
| GC2-IN-02 | INFO | closed | tests/test_demo0_authority_record.py::test_the_activation_fact_guard_flags_a_call_outside_the_allowlist, ::test_the_activation_fact_guard_reaches_every_production_module, via the AST visitor now counting a **kw-unpacked call (kw.arg is None) whose callee name matches, and an aliased visit_ImportFrom import, as an activation-fact site, with the scanned-module glob widened from demo0_*.py to every src/hayes_verify/*.py (29 modules) | 15-30 |
| GC2-IN-03 | INFO | accept | The population gate's read-from-a-caller-chosen-root residual is not reachable at HEAD: build_authority_record passes evaluate_authoritative_population exactly the EMS identity's own rev-parse HEAD commit, never a caller-chosen root or object name. Closing it fully needs a read_commit field in the gate result and the schema, a cat-file -t type check in the gate, and a writer contradiction check against ems.resolved_commit -- a record-contract change beyond this round's ruled scope. The overclaiming "validated full-40-hex commit" prose is corrected forward by C3-07 (GC2-IN-05). Confirmed by the developer ruling of 2026-09-10 recorded in .planning/STATE.md § Decisions (entry "Round-3 planner choices confirmed"), verbatim: "Accept in writing (Recommended)." Cite it; never re-rule or re-word it. | none |
| GC2-IN-04 | INFO | closed | tests/test_demo0_review_dispositions.py::test_the_citation_checker_rejects_a_bare_name_before_any_file_mention, via _citations now returning an orphan pairing of None and the bare token for a bare test_ token or a bare double-colon continuation with no preceding file mention in its own cell, instead of silently dropping it, and _closed_row_problems reporting the orphan by its own token -- this plan (15-32) is this finding's own closing plan | 15-32 |
| GC2-IN-05 | INFO | closed | tests/test_demo0_population_gate_mutation_kills.py::test_the_module_docstring_figures_match_the_registry, tests/test_demo0_review_dispositions.py::test_the_round_three_corrections_are_appended_to_both_records, via the mutation-kills docstring now deriving and pinning its own mutant/target/killer counts (11 mutants, 17 targets, 4 distinct PM-09 killers -- corrected from a stale "three"), plus the two round-3 correction sections (C3-01..C3-06, C3-07..C3-14) correcting the amendment's mis-cited plan, the misattributed checksum disclosure, GC-WR-05's vacuous citations, GC-WR-03's "every rglob" overclaim, and GC-WR-01's "validated ... commit" overclaim | 15-28, 15-29, 15-32 |
| GC2-IN-06 | INFO | corrected | Prose-only, no missing control: the re-review scanning constraint -- any further review document matches 15-*.md and is therefore scanned by the widened interpreter-binding gate, so it must fence every quoted offender rather than rely on a name added to the two-document exemption set, which must never be widened by name -- is stated in the gap-closure record's own appended correction (C3-14, this plan's Task 2) and restated in "The re-review path" section below | 15-32 |
| GC2-IN-07 | INFO | corrected | Prose-only, no missing control: src/hayes_verify/demo0_git_reader.py's _git_env docstring now names all five forced values (GIT_CONFIG_NOSYSTEM, GIT_TERMINAL_PROMPT, GIT_OPTIONAL_LOCKS, GIT_LITERAL_PATHSPECS, LC_ALL, each with its own reason), states GIT_CONFIG_NOSYSTEM=1 applies to every reader call not only status, and that the direction is fail-closed; the test file's _init_scratch_repository fixture docstring corrected from "on its status call" to "on every reader call" | 15-30 |

**11 round-2 re-review findings dispositioned: 4 WARNING (GC2-WR-01..GC2-WR-04), 7 INFO
(GC2-IN-01..GC2-IN-07). 8 `closed`, 2 `corrected` (GC2-IN-06, GC2-IN-07), 1 `accept` (GC2-IN-03).**
Counted programmatically against the table above by
`tests/test_demo0_review_dispositions.py::test_every_round_two_rereview_finding_is_dispositioned_exactly_once`
and `::test_every_closed_round_two_rereview_disposition_names_only_tests_that_exist`.

## D15-19

`15-REVIEW-GAPCLOSURE-2.md`'s own "Question 5: D15-19 (option C)" section re-confirmed the ruling
unchanged at review time (`demo0_source_classifier.py:295-350`, activation consulted only in the
row that would otherwise return `PUBLISHED`). Plan `15-28` re-ran both named D15-19 tests after
adding the two new canonical-path helpers:
`tests/test_demo0_source_classifier.py::test_activation_precedence_matches_the_recorded_d15_19_ruling`
and `tests/test_demo0_authority_record.py::test_the_reader_backed_resolver_never_raises_a_candidate_row_d15_19`,
via the `-k "d15_19"` selector, `2 passed, 55 deselected` -- matching the plan's own acceptance
criterion exactly. No row moved. D15-19 is unchanged by any plan in this round; no D15 decision
required re-ruling.

## Full-suite budget

Round 3 ran no full-suite test. The developer's round-3 ruling
(`.planning/STATE.md` § Decisions, 2026-09-10, entry "Gap-closure round 3 against
15-REVIEW-GAPCLOSURE-2.md, then verify") authorises one only if the developer separately
authorises it; none did, and this record claims none. The round-2 full-suite run's own budget
(`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s own "Round-2 full-suite run" section,
`2 failed, 1552 passed in 322.35s`, both failures the D2 accepted residual) is spent and is not
re-claimed here.

## Rulings in force

Cited, never re-worded or re-ruled, all from `.planning/STATE.md` § Decisions:

- **The six-line pin (2026-09-10, "15-25 historical SUMMARY runner lines: pin, don't edit").**
  Unchanged and not widened by `15-31`: Task 2 Step C's own widened-surface re-measurement over
  the plans/summaries/test-files scope found exactly the same six pinned lines
  (`15-01:115`, `15-02:175`, `15-03:165`, `15-06:248`, `15-06:257`, `15-11:229`), nothing beyond
  them, and no pin left unhit.
- **The ten `15-RESEARCH.md` commands: corrected in place (2026-09-10, "15-RESEARCH.md bare
  runner commands: correct in place").** Unaffected by this round.
- **D15-19 = option C (2026-09-10).** Re-confirmed unchanged; see "D15-19" above.
- **AUTH-01 stays unticked until Phase 19 (2026-09-10).** Unaffected by this round; AUTH-02..04
  remain subject to Phase 15 re-verification, as before.
- **Round-3 planner choices confirmed (2026-09-10, "Round-3 planner choices confirmed").**
  (a) GC2-IN-03 -- verbatim answer: "Accept in writing (Recommended)" (this record's own
  GC2-IN-03 row, above). (b) GC2-WR-01 (15-28) -- verbatim answer: "Refuse, don't normalise
  (Recommended)" (non-canonical activation-record/source spellings are refused, never rewritten;
  self-naming compared case-insensitively; Unicode NFC-vs-NFD accepted in writing as residual
  T-15-407).
- **Plans 15-30..15-32 run without pausing under developer delegation (2026-09-10, "developer
  delegation 2026-09-10").** Verbatim instruction: "run 30, 31 and 32 without my invention -
  research and take the recommended path when a choice needs to be made." Any choice arising in
  those three plans is researched and the recommended option taken, recorded as an ORCHESTRATOR
  DECISION UNDER DELEGATION -- **never** as a developer ruling on the finding itself. See "Round-3
  observations outside GC2 scope" below for the one item this delegation covers in this record.
- **The round-2 full-suite run's own budget is spent (`15-27`, recorded in
  `15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`).** Not re-authorised or re-run by this round.

## Round-3 observations outside GC2 scope

Two items measured during round-3 execution that are not GC2 findings -- neither closes nor
corrects a numbered row above, and neither is dispositioned by this record's own 11-row table.
Recorded here in prose so the ID-set parse this record's own coverage gate performs is unaffected
(neither item's own row, if it began one, starts with `| GC2-`).

1. **A discovered path whose parent directory's own stat is denied (measured in `15-30`'s Neighbour
   Probe 1).** `_discovered_path_classifications`'s `full_path.is_dir()` pre-check has no `OSError`
   handling of its own. When the *parent* of a discovered path is itself unreadable,
   `full_path.is_dir()` raises an uncaught `PermissionError` -- the build aborts before any record
   is written, so no false authority reaches disk (fail-loud, not the fail-open this round's own
   `<threat_model>`s name). This is a different code path than the walk GC2-WR-03 closed (the
   walk's own failure handling, inside an already-resolved directory, is what `15-30` fixed). Not
   fixed in round 3: an ORCHESTRATOR DECISION UNDER DEVELOPER DELEGATION
   (`.planning/STATE.md` § Decisions, entry "developer delegation 2026-09-10", verbatim
   instruction quoted there) -- **not** a developer ruling on this specific finding, and must not
   be described as one. Left open for goal verification.
2. **T-15-425 (`15-30`'s own threat register): an activation call reached through `getattr` with a
   string-built callee name is invisible to the AST guard.** `15-30`'s own `<threat_model>`
   accepted this residual in writing; it is restated here for this record's own completeness, not
   re-ruled.

## The re-review path (GC2-IN-06)

Any further review of the round-3 gap-closure surface (plans `15-28`..`15-32`) goes to a new,
standalone document with its own distinct ID prefix -- never to a re-review of `15-REVIEW.md`,
`15-REVIEW-GAPCLOSURE.md` or `15-REVIEW-GAPCLOSURE-2.md`, and never by editing any of the three.
`tests/test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit`,
`::test_the_gap_closure_review_is_byte_unchanged_since_its_commit` and
`::test_the_round_two_rereview_is_byte_unchanged_since_its_commit` all enforce this going forward.

That new document will itself match `15-*.md`, and is therefore scanned by the widened
interpreter-binding gate (GC2-IN-06): the scan exemption is pinned to exactly the three named
review documents above, and that pinned set must never be widened by name. A future review stays
green under the gate only by fencing every quoted offending command form inside a fenced code
block, describing any command form in words where a fence is not appropriate, and never spelling
a real command with anything other than `./.venv/Scripts/python.exe`. This is the same constraint
`15-REVIEW-GAPCLOSURE-DISPOSITIONS.md`'s own re-review path names for its own successor document,
restated here for `15-REVIEW-GAPCLOSURE-2.md`'s own successor -- see also `C3-14` in the gap-closure
record's own round-3 correction section.

---
*Phase: 15-authority-resolution-discovery*
*Written: 2026-09-11*
