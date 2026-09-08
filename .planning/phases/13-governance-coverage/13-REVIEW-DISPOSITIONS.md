# Phase 13 — Review Dispositions

**Written:** 2026-09-08, plan `13-14` Task 2. A standalone, citable disclosure record over
`.planning/phases/13-governance-coverage/13-REVIEW.md`. It does not append to, edit, or overwrite
that document — its twenty-three finding IDs are what this record cites, and `13-REVIEW.md` remains
byte-unchanged (`git diff --quiet -- .planning/phases/13-governance-coverage/13-REVIEW.md` exits
`0`, confirmed at the close of every gap-closure plan `13-10`..`13-14`).

## The fact a reader must not have to discover

Phase 13 shipped two governance gate files — `tests/test_governance_coverage_phase_seven_security.py`
and `tests/test_governance_coverage_certification_recommendation.py` — specifically to make GOV-01's
and GOV-04's claims durable: that Phase 7's mitigation register names real, resolvable enforcing
checks, and that Phase 13's own checkpoint record cannot be fabricated. Its own code review, run the
same day and committed 29 minutes after the phase's last plan closed, found **six CRITICAL, eleven
WARNING and six INFO findings in exactly those two files**:

- **CR-01** — `_summary_state`'s PARTIAL branch never checked that a response was actually recorded,
  so an empty ruling classified `PARTIAL`.
- **CR-02** — `_has_nonempty_line_after` scanned from the first *substring* occurrence of a marker
  while presence was *line-anchored*, so a narrative prose mention could satisfy an empty ruling's
  emptiness check.
- **CR-03** — `_section_one_rows` silently dropped a malformed row instead of reporting it, so a row
  missing its Bound command column vanished rather than failing the gate.
- **CR-04** — `_cell_citations` discarded every `path::name` citation written inside a command
  backtick span, so an invented enforcing check named as a `pytest` argument was never resolved.
- **CR-05** — `_cell_has_command_citation` credited any backticked `git`/`pytest` string with no
  requirement that an assertion be attached, so a command named as the *threat* rather than the
  *control* classified `"command"`.
- **CR-06** — the enforcement-kind classifier operated on a row's whole aggregated mitigation cell,
  so nine of ten plan-time blocks sharing one row could name no control at all and still hide behind
  a single real citation in the tenth.

`13-VERIFICATION.md` independently re-executed three of the six criticals' reproduction snippets
(CR-01, CR-04, CR-06) and confirmed them still live at HEAD before any gap-closure plan ran; all six
were re-driven again at gap-closure planning time. No commit touched either gate file between its own
creation and this wave, and no phase document — not `13-VALIDATION.md`, not `.planning/ROADMAP.md`,
not `.planning/STATE.md` — cited the review's existence. This is the same failure shape `CLAUDE.md` §
"Threat models: a mitigation must name what enforces it" was written to close — *"prose asserting a
control reads exactly like a control until someone checks"* — occurring **inside the two gate files
built specifically to enforce that rule.** Stated plainly, not softened.

## The twenty-three findings, dispositioned

Three values only, exactly as `12-LINT-MEASUREMENT.md` § "Gap closure round two" uses them: `closed`
(names the check that now enforces it, confirmed present in the tree by a scoped `grep -n` before
this row was written), `corrected` (prose-only; the reworded text asserted a check rather than
performing one, so no new check exists or is needed), and `accept` (states the reason the risk is
taken).

| Finding | Disposition | Enforcing check or reason |
|---|---|---|
| CR-01 | closed | DEFECT control 5 inside `test_the_phase_thirteen_summary_state_classifier_distinguishes_all_seven_controls` (`tests/test_governance_coverage_certification_recommendation.py:555`), via `_summary_state`'s repaired PARTIAL branch. Plan `13-10` Task 1. |
| CR-02 | closed | DEFECT control 6 in the same test, via the line-anchored, field-marker-bounded `_has_nonempty_line_after`. Plan `13-10` Task 1. |
| CR-03 | closed | The malformed-row raise inside `test_the_phase_thirteen_bound_command_detector_rejects_an_unattributed_row` (`tests/test_governance_coverage_certification_recommendation.py:191`), via `_section_one_rows` (`:108`). Plan `13-10` Task 2. |
| CR-04 | closed | Legs 7 and 8 of `test_the_phase_seven_citation_resolver_can_actually_fire` (`tests/test_governance_coverage_phase_seven_security.py:456`), via `_command_span_citations` (`:215`). Plan `13-11` Task 1. |
| CR-05 | closed, residual named | The risk-mention and sentence-boundary legs of `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` (`tests/test_governance_coverage_phase_seven_security.py:977`), via `_COMMAND_ASSERTION_PATTERN` (`:293`). Plan `13-11` Task 2. **Does not close `T-7-34`'s re-runnability residual** — see § Stated bounds. |
| CR-06 | closed | The nine-empty-plus-one-real leg of the same test, and `test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` (`:949`) at per-block granularity, via `_plan_blocks` (`:704`) and `_block_enforcement_kind` (`:723`). Plan `13-12` Tasks 1-3. |
| WR-01 | closed | The `_declared_threats_total` equality (`:847`, asserted at `:1150` inside `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them`) and the `_EXPECTED_PER_PLAN_CENSUS` exact pin (`:941`, asserted at `:1166`). Plan `13-13` Task 3. |
| WR-02 | closed | The same two assertions, replacing the tautological `sum(census.values()) == real_row_count` (and its post-CR-06 equally-tautological `== block_count` successor) with an oracle sourced from `07-SECURITY.md`'s own frontmatter, independent of `_plan_blocks`. Plan `13-13` Task 3. |
| WR-03 | closed | The compound-disposition legs of `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them`, via `_block_enforcement_kind`'s `/`-and-`,` split (`:723`). Plan `13-12` Task 1. |
| WR-04 | closed | The declared-only-citation legs (11 and 12) of `test_the_phase_seven_citation_resolver_can_actually_fire`, via the split `any(name in collected ...)` / `any(name in declared ...)` inside `_block_enforcement_kind` (`:777`). Plan `13-13` Task 1. |
| WR-05 | closed | The drifted-heading-fabrication leg of `test_no_phase_thirteen_summary_claims_a_ruling_without_the_verbatim_marker` (`tests/test_governance_coverage_certification_recommendation.py:769`, the leg's own assertion; the function's `def` is at `:728` and the leg spans `:765`-`:772`), via the rescoped `_claims_ruling_without_verbatim_marker` (`:496`) and `_checkpoint_headed_sections` (`:470`). **This plan, Task 1.** *(Line citation corrected 2026-09-08: this row originally cited `:669`, which falls inside a different function's docstring — `test_phase_thirteen_contains_at_least_one_checkpoint_plan`, WR-11's own correctly-cited function two rows below. Found by the pass-2 re-verification audit of this table's citations and confirmed by direct line read. The named function and the leg it claims both genuinely exist and were re-driven — `_claims_ruling_without_verbatim_marker(drifted_heading_fabrication)` returns `True` — so only the line number was wrong. Recorded rather than silently amended, because a wrong citation inside the very document written to demonstrate citation discipline is worth naming.)* |
| WR-06 | closed | `test_a_ragged_register_row_is_a_loud_failure` (`tests/test_governance_coverage_phase_seven_security.py:638`). Plan `13-13` Task 2. |
| WR-07 | closed | The traversal legs (9 and 10) of `test_the_phase_seven_citation_resolver_can_actually_fire`, plus the `is_relative_to(TESTS_DIR)` containment assertion inside `test_every_phase_seven_security_test_citation_resolves` (`:408`, assertion at `:443`). Plan `13-11` Task 3. |
| WR-08 | closed | The explicit synthetic 7-column header (`synthetic_header`, `:1000`) passed to every synthetic control in `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them`, and `_row_enforcement_kind`'s (`:791`) two now-optional, explicitly-defaulted parameters. Plan `13-12` Task 1. |
| WR-09 | closed | The empty-Findings and missing-heading legs (13, both directions) of `test_the_phase_seven_citation_resolver_can_actually_fire`, via `_finding_subsections` (`:363`) returning `()` for an existing-but-empty `## Findings` section instead of asserting non-empty. Plan `13-13` Task 1. |
| WR-10 | **accept** | See § WR-10 below — a deliberate, non-bulk judgement, not a bulk closure. |
| WR-11 | closed | The membership assertion (`"13-09-PLAN.md" in [...]`) in `test_phase_thirteen_contains_at_least_one_checkpoint_plan` (`tests/test_governance_coverage_certification_recommendation.py:663`), replacing the exact-set equality. Plan `13-10` Task 3. |
| IN-01 | closed | The dead disjunct in `_cell_citations`'s `bound` expression was deleted (not retained) after a byte-identical, symmetric-difference-zero 75-pair citation-set comparison over the live register (`13-11-SUMMARY.md` § Observed-RED Captures, "IN-01 set-identity proof"). Enforced going forward by `test_every_phase_seven_security_test_citation_resolves` (`:408`), the main resolver gate, which continues to assert the identical live-register citation set resolves correctly with the disjunct gone. Plan `13-11` Task 3. |
| IN-02 | closed | The single `PHASE_THIRTEEN_DIR` name (`tests/test_governance_coverage_certification_recommendation.py:52`, the `PHASE_DIR` alias removed) and the `monkeypatch.setattr` target at the same name (`:653`). Plan `13-10` Task 3. |
| IN-03 | corrected | The module docstring of `tests/test_governance_coverage_phase_seven_security.py` (`:27`) now states `_COMMAND_FIRST_TOKENS`' exact membership (`:181`) and the fail-closed direction of its narrowness. Nothing new needed creating: the three live `grep`-citing rows (`T-7-15`, `T-7-38`, `T-7-46`) all also cite tests and classify `test` today via a separate citation in the same cell (measured, `13-11-SUMMARY.md` § IN-03 measurement). Plan `13-11` Task 3. |
| IN-04 | closed | `_declared_unresolvable`'s `@lru_cache(maxsize=8)` (`tests/test_governance_coverage_phase_seven_security.py:389`), confirmed the real call site still hits the cache (1 miss / 50 hits on a full census derivation, `13-11-SUMMARY.md`). Plan `13-11` Task 1 (pulled forward as a Rule-3 blocking fix ahead of its own Task 3). |
| IN-05 | closed | `tmp_path: Path, monkeypatch: pytest.MonkeyPatch` annotated (`tests/test_governance_coverage_certification_recommendation.py:682`). Plan `13-10` Task 3. |
| IN-06 | closed | `_ALLOWED_BOUND_COMMAND_TOKENS` (`tests/test_governance_coverage_certification_recommendation.py:63`) compared against the cell's first whitespace-delimited token (`:172`), rejecting a mangled `./.venv/Scripts/python.exeX` cell a prefix match would have accepted — proved by `test_the_phase_thirteen_bound_command_detector_rejects_an_unattributed_row`'s `rejected_mangled_interpreter` leg (`:217`). Plan `13-10` Task 3. |

**23 findings, all dispositioned: 20 `closed` with a named check (CR-01, CR-02, CR-03, CR-04, CR-05,
CR-06, WR-01, WR-02, WR-03, WR-04, WR-05, WR-06, WR-07, WR-08, WR-09, WR-11, IN-01, IN-02, IN-04,
IN-05, IN-06 — twenty-one names, one counted twice below), 1 `corrected` (IN-03), 1 `accept` with a
stated reason (WR-10).** Counted programmatically against the table above:
`./.venv/Scripts/python.exe -c "import re,pathlib; t=pathlib.Path('.planning/phases/13-governance-coverage/13-REVIEW-DISPOSITIONS.md').read_text(encoding='utf-8'); rows=re.findall(r'^\| (CR-0[1-6]|WR-(?:0[1-9]|1[01])|IN-0[1-6]) \|', t, re.M); print(len(rows), len(set(rows)))"`
prints `23 23`. By disposition value: 21 rows read `closed` (including CR-05's `closed, residual
named`), 1 reads `corrected`, 1 reads `accept`.

### WR-10 — the one deliberate, non-bulk judgement

**`accept`.** WR-10 is the inverse of CR-01/CR-02: `has_not_performed = NOT_PERFORMED_MARKER in
section` is a plain, deliberately unanchored substring test, so a *genuine* developer response that
happens to *quote* the decline phrase — e.g. "don't record this as RULING NOT PERFORMED, I'm
approving it" — sets both flags and, without `PARTIAL RULING` present, the record classifies
`DEFECT`. This is **fail-closed, not fail-open**: a genuinely-performed checkpoint is reported as a
malformed record, never silently misread as an unperformed decline. But `CLAUDE.md` § "Never re-open
a genuinely-performed checkpoint" makes that an expensive false positive to adjudicate, and this row
says so rather than treating "fail-closed" as sufficient reason to leave it unremarked.

**Why accepted rather than repaired.** Anchoring `NOT_PERFORMED_MARKER` the same way `VERBATIM_MARKER`
is anchored would make a genuine *decline* harder to assert — the exact direction
`_marker_line_present`'s own docstring records the analog protecting against ("anchoring is safe in
the direction that makes a *ruling* harder to assert, unsafe in the direction that makes a *decline*
harder to assert"). No regular expression can distinguish a quoted phrase inside a developer's own
words from a genuinely recorded marker line, so the unanchored scan is kept and the false-`DEFECT`
direction is accepted instead.

**What was available was done.** Plan `13-10` Task 3 created
`test_a_developer_response_quoting_the_not_performed_marker_classifies_defect`
(`tests/test_governance_coverage_certification_recommendation.py:622`), whose docstring names the
behaviour, its fail-closed direction, and the reason the scan stays unanchored — the named control
this row cites.

**Measured, not assumed.** `13-09-SUMMARY.md`'s live ruling section contains no occurrence of
`NOT_PERFORMED_MARKER`'s text (`13-10-SUMMARY.md` § Post-fix Captures: "Live-record measurement:
NOT_PERFORMED_MARKER in 13-09-SUMMARY.md's ruling section -> False"), so no real record is affected
by this inversion today.

## Stated bounds, not silent gaps — what this wave narrowed rather than closed

1. **`T-7-34`'s re-runnability residual (CR-05).** `T-7-34` classifies `"command"` on
   `` `git status --porcelain` ``, which `07-SECURITY.md`'s own Verification Method describes as "a
   one-time Task-3 attestation from `07-03`, not independently re-runnable today." Its trailing text
   *is* an assertion attached to a named command, so it satisfies `CLAUDE.md`'s letter and the
   repaired `_cell_has_command_citation` correctly credits it — the genuine objection is
   re-runnability, a semantic judgement no regular expression settles. CR-05's row does not imply
   this was closed.
2. **WR-10's fail-closed inversion, pinned rather than removed.** See § WR-10 above — anchoring the
   marker would trade a false `DEFECT` for a harder-to-assert genuine decline, the wrong direction to
   move in.
3. **WR-01/WR-02's exact per-plan census pin (`_EXPECTED_PER_PLAN_CENSUS`).** Turns red for any
   legitimate register edit or cited-test rename — deliberately, the same trade-off
   `12-LINT-MEASUREMENT.md`'s GI-05 row records, and the failure message names both hypotheses a
   reader should check and points at `13-CITATION-VERIFICATION-RECORD.md` and `07-SECURITY.md`'s own
   per-plan census section.
4. **IN-03's allowlist narrowness remains a documented, not a repaired, choice.** `_COMMAND_FIRST_TOKENS`
   omits `grep`; a future register row whose *only* control is a `grep` gate would classify
   `"unclassified"` — fail-closed and therefore safe, but narrow. Documenting it (this wave's action)
   is what IN-03 asked for; widening it was explicitly not required.
5. **WR-07's traversal fix narrows, not eliminates, the resolver's read surface.** `_FILE_PATH_PATTERN`
   can no longer match a traversal segment, and the read site now asserts `is_relative_to(TESTS_DIR)`
   as defense in depth — but `_cell_citations`'s `name`-only alternative still surfaces an unbound
   `(None, name)` citation for an invented bare token in that position; that citation is still routed
   through the main resolver gate and reported unresolved, which is the property WR-07 actually
   requires (`13-11-SUMMARY.md` § Decisions Made).

## Gap-closure evidence — the observed failing leg for each finding closed in code

This is what distinguishes a repaired predicate from a cosmetically rewritten one: each fix below was
observed failing against the unrepaired code, or a real probe, before the fix landed — not merely
reasoned about.

- **CR-01.** Pre-fix, `_summary_state(partial_empty)` (a PARTIAL-shaped section with an empty
  verbatim response) returned `'PARTIAL'`, not `'DEFECT'` — `13-10-SUMMARY.md` § Observed-RED
  Captures, "CR-01, pre-fix".
- **CR-02.** Pre-fix, a narrative-then-empty section (a prose sentence naming `VERBATIM_MARKER`
  inline, then the marker line-anchored with nothing after it) classified `'RULED'` —
  `13-10-SUMMARY.md` § Observed-RED Captures, "CR-02, pre-fix".
- **CR-03.** Pre-fix, `_section_one_rows` on a synthetic section carrying a column-dropping row and
  an all-blank row silently returned six clean rows, with both malformed rows vanished —
  `13-10-SUMMARY.md` § Observed-RED Captures, "CR-03, pre-fix".
- **CR-04.** Pre-fix, `_cell_citations` on `13-REVIEW.md`'s exact synthetic cell (an invented name
  written as a `path::name` pytest argument) returned `frozenset()`, and the row classified
  `'command'` — credited as enforced despite naming nothing real. Live re-derivation confirmed two
  genuine citations (`test_no_real_credential_or_key_material_in_the_repository`,
  `test_suite_wide_network_capable_imports_are_confined`) were inside the same hole today —
  `13-11-SUMMARY.md` § Observed-RED Captures, "CR-04, pre-fix" and "CR-04, live measurement,
  pre-fix".
- **CR-05.** Pre-fix, a row naming no control at all — `` `git clean -fd` `` mentioned only as the
  *risk*, in prose — classified `'command'` under `_row_enforcement_kind` — `13-11-SUMMARY.md` §
  Observed-RED Captures, "CR-05, pre-fix".
- **CR-06 — the live gate, observed RED against the real register (this wave's strongest evidence,
  stronger than any synthetic control).** Task 2 of plan `13-12` drove the whole gate file against
  the real, unmodified `07-SECURITY.md` after only the per-block splitter and classifier landed, and
  it failed with exactly one row named:
  ```
  AssertionError: unclassified row-ID set does not equal the register's declared Findings --
  unclassified but undeclared: ['T-7-21'], declared but now classifiable: []
  assert frozenset({'T-7-21', 'T-7-52'}) == frozenset({'T-7-52'})
  1 failed, 3 passed in 0.50s
  ```
  `T-7-21`'s compound `accept / mitigate` disposition (WR-03's own defect) was exactly the row the
  plan's own pre-registered prediction named — `13-12-SUMMARY.md` § "Task 2 Step D — the live gate,
  observed RED against the real register."
- **WR-01/WR-02.** A deliberately mis-split splitter (`_plan_blocks_buggy`, always returning exactly
  one block per row — CR-06's own pre-fix collapse) still satisfied the pre-fix
  `sum(census.values()) == block_count` comparison, because both sides were derived by re-invoking
  the same buggy splitter — `13-13-SUMMARY.md` § "WR-02, the tautology demonstrated," reproduced at
  the granularity plan `13-12` actually shipped, not `13-REVIEW.md`'s now-superseded pre-CR-06
  reproduction.
- **WR-03.** The real `T-7-21` row (compound `accept / mitigate` disposition) classified `'test'`
  under the pre-fix, row-aggregate classifier because its `07-06` block genuinely cites a real test —
  confirmed directly against the real document before Task 1 of plan `13-12` — `13-12-SUMMARY.md` §
  Observed-RED Captures.
- **WR-04.** Pre-fix, a citation existing only as a declared-unresolvable Finding was credited
  `"test"` — `13-13-SUMMARY.md` § "WR-04, pre-fix (Step A(1))".
- **WR-06.** Recorded as a demonstrated no-op against today's tree (the live register carries a
  uniform 7-cell width across all 53 rows), with the guard proved to discriminate in three directions
  against synthetic documents built in the test body — `13-13-SUMMARY.md` § "WR-06, live
  distribution" and "WR-06, the guard discriminating in three directions".
- **WR-07.** Pre-fix, `_cell_citations('see \`tests/../../etc/foo.py::test_x\`', stems)` returned a
  citation whose file was the literal traversal path `tests/../../etc/foo.py` —
  `13-11-SUMMARY.md` § Observed-RED Captures, "WR-07, pre-fix".
- **WR-09.** Pre-fix, an existing-but-empty `## Findings` section raised
  `AssertionError: no '### Finding N' subsections found -- vacuous derivation` — the message names
  vacuity while the actual condition is "the register has nothing to declare" — `13-13-SUMMARY.md` §
  "WR-09, pre-fix (Step A(2))".
- **WR-11.** Not independently reproduced as a failing assertion (the pre-fix test already passed
  against the one real checkpoint plan); the defect was the docstring/assertion mismatch itself — an
  exact-set equality contradicting a docstring promising directory-derivation — corrected by
  replacing the equality with membership, per plan `13-10` Task 3.
- **IN-01.** A 75-pair, symmetric-difference-zero citation-set comparison, taken both before and
  after the disjunct's deletion, over the live register — `13-11-SUMMARY.md` § Observed-RED
  Captures, "IN-01 set-identity proof".

## The per-plan census beside the row-level Headline

Plan `13-12` Task 3 amended `07-SECURITY.md` (append-only, `git diff -U0` shows zero deletion lines
excluding the file-header line) with a dated Finding-3 paragraph declaring `T-7-21` unclassifiable,
and a new `## Per-plan enforcement census` section recording the measured **69 test / 12 command / 6
accept / 4 unclassified = 91** per-plan-block split, alongside the pre-existing row-level Headline's
**80 of 83 test / … = 91** figure. Neither figure was rewritten; both are re-runnable, and the new
section states explicitly why the two denominators (53 rows vs. 91 plan-time blocks) disagree without
either being wrong — see `07-SECURITY.md`'s own `## Per-plan enforcement census` section, and
`13-12-SUMMARY.md` § Accomplishments for the amendment's own description.

## Named non-actions

Three things this wave deliberately did not do, so a later reader does not mistake silence for
completion:

1. **`.planning/REQUIREMENTS.md` is not edited.** `13-VERIFICATION.md` records GOV-01's `[x]` as not
   fully supportable given the then-live defects, and GOV-03/GOV-04 as `[ ]` although the underlying
   work is done, with its Traceability table stale. Whether those markings now stand, after this
   wave's six code closures and twenty-three written dispositions, is **re-verification's call, not
   this wave's**. This plan changed no requirement status:
   `git diff --quiet -- .planning/REQUIREMENTS.md` exits `0` for the whole of plan `13-14`, as it did
   for every gap-closure plan before it.
2. **The Phase 13 checkbox in `.planning/ROADMAP.md`'s top checklist is not ticked**, for the same
   reason. It reads, unchanged by this plan:

   > `- [ ] **Phase 13: Governance Coverage** - ...`

   Re-verification decides phase completion, not this wave.
3. **What this wave did not repair.** `07-SECURITY.md` gained a Finding and a per-plan census note
   (plan `13-12`) and nothing else — D13-03 records rather than repairs, and no new check was
   authored into Phase 7 itself. No Phase 7, 8, or 9 plan or SUMMARY was edited by any plan in this
   wave. The `13-K-COUNT-SWEEP.md` quoted-test-name defect `13-VERIFICATION.md` flagged under GOV-02
   (two of its quoted "measured output" test names are not genuine — see `.planning/STATE.md` §
   Blockers/Concerns, second entry) is **out of this wave's scope**: it belongs to GOV-02, which
   `13-VERIFICATION.md` verified `SATISFIED`, and none of this wave's own measurements (the arithmetic
   underlying GOV-02's counts, or `T-9-p`'s own citation) are affected by it. Named here so it is not
   lost rather than silently absorbed into this wave's closure.

---

*Phase: 13-governance-coverage*
*Plan: 13-14, Tasks 2-3*
*Written: 2026-09-08*
