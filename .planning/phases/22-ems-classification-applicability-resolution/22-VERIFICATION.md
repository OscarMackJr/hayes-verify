---
phase: 22-ems-classification-applicability-resolution
verified: 2026-09-19T15:10:00Z
status: passed
score: 5/5 must-haves verified
covered_files: [".planning/REQUIREMENTS.md", ".planning/phases/22-ems-classification-applicability-resolution/22-01-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-01-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-02-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-02-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-03-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-03-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-04-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-04-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-05-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-05-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-06-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-06-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-07-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-07-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-08-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-08-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-09-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-09-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-10-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-10-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-11-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-11-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-12-PLAN.md", ".planning/phases/22-ems-classification-applicability-resolution/22-12-SUMMARY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-CONTEXT.md", ".planning/phases/22-ems-classification-applicability-resolution/22-ORIGIN-MAIN-ROWS.md", ".planning/phases/22-ems-classification-applicability-resolution/22-RED-OBSERVATIONS.md", ".planning/phases/22-ems-classification-applicability-resolution/22-RESEARCH.md", ".planning/phases/22-ems-classification-applicability-resolution/22-REVIEW-GAPCLOSURE-2.md", ".planning/phases/22-ems-classification-applicability-resolution/22-REVIEW-GAPCLOSURE.md", ".planning/phases/22-ems-classification-applicability-resolution/22-REVIEW.md", ".planning/phases/22-ems-classification-applicability-resolution/22-SECURITY.md", ".planning/phases/22-ems-classification-applicability-resolution/22-VALIDATION.md", "src/hayes_verify/demo1a_applicability_resolution.py", "tests/test_demo1a_applicability_resolution.py", "tests/test_demo1a_applicability_working_tree.py", "tests/test_demo1a_phase22_governance.py"]
covered_digest: "v1:sha256:5595395ee898910935fb5391e353aeb482c90698f79d82ab27bee82934a01fee"
behavior_unverified: 0
overrides_applied: 0
re_verification: null
---

# Phase 22: EMS Classification & Applicability Resolution — Verification Report

**Phase Goal:** Repository classification and effective applicability for a declared fixture target
resolve only from the developer-confirmed EMS commit's committed objects, cite the rule sources they
were derived from, and never default to a supported or not-applicable outcome on missing or
unresolvable input.

**Verified:** 2026-09-19
**Status:** passed
**Re-verification:** No. This is the initial verification; no earlier 22-VERIFICATION.md exists.

**Method.** I did not accept any SUMMARY claim on its word. I read
`src/hayes_verify/demo1a_applicability_resolution.py` (1441 lines) in full. I ran the three named test
files and the full `tests/test_demo1a_*.py` glob myself. I also wrote and ran an independent
behavioural probe, `ver_probe.py`, in the session scratchpad. It builds real git repositories there
with ordinary porcelain (`git add` / `git commit`), unlike the suite's `commit-tree` helpers, so
working-tree and staged files genuinely exist beside the commit. It then drives the real resolver
through `demo1a_git_reader`'s real git path, with no mocks on the git layer. It was run as
`./.venv/Scripts/python.exe <scratchpad>/ver_probe.py` and confirmed that `hayes_verify` was
imported from this repository's `src/` (T-1-28).

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | **ROADMAP SC1.** Classification and effective applicability resolve only from the developer-confirmed EMS commit's committed objects; candidate and working-tree EMS files are never admitted, enforced through AUTH-02's source classifier rather than a reimplementation | ✓ VERIFIED | **Code:** `_classify_ems_source_with_failure` derives `exists` from `reader.walk_blobs(ems_commit)` membership as a regular-file entry. It passes `modified=False` and `ignored=False` because no working copy is read, and calls `classifier.classify_source` and `classifier.eligibility_authority_admission` unmodified. `git diff --stat 078061fb67 HEAD -- src/hayes_verify/demo0_source_classifier.py src/hayes_verify/demo1a_git_reader.py schemas/ pyproject.toml` is empty. The module has no `subprocess` import, no `open(` and no write. **Probe, real git:** (a) a committed rule-absent document plus a *modified working-tree file* carrying a resolving document returns a record byte-equal to the committed answer (`EMS_NOT_APPLICABLE_RULE_ABSENT`); (b) the same file *staged but not committed* also returns the committed answer; (c) an *untracked candidate file* at the authority path, with nothing committed there, gives `EMS_SOURCE_REFUSED_AS_AUTHORITY` with zero citations; (d) a candidate *committed on another branch*, with the pin at the base commit, gives `EMS_SOURCE_REFUSED_AS_AUTHORITY`; (e) forcing AUTH-02's `classify_source` to answer `CANDIDATE` gives `EMS_SOURCE_REFUSED_AS_AUTHORITY`, so the decision is delegated and not re-derived; (f) a symlink committed at the authority path (mode 120000) is refused. **Tests:** `tests/test_demo1a_applicability_working_tree.py` 2 passed; `::test_the_resolver_delegates_classification_rather_than_re_deriving_it` exists and passes in the 295-test file. **Pin:** `CONFIRMED_EMS_PIN` = `62a8955dc28d9458cd1167fad314926e057c31fc`, asserted against `21-DECISION-RECORD.md` D1's own text by `::test_the_confirmed_pin_equals_the_developer_ruling_record`, with a load-bearing perturbation leg. `git -C ../ems rev-parse HEAD` also equals it. See the Info note on caller-side pin binding |
| 2 | **ROADMAP SC2.** A named test proves unknown or unresolvable classification or applicability never falls through to `NOT_APPLICABLE` or to supported | ✓ VERIFIED | **Named tests (all pass):** `::test_every_one_of_the_eighty_controls_resolves_unresolved_and_never_not_applicable`, `::test_an_unknown_or_absent_classification_fact_never_reaches_not_applicable`, `::test_every_declared_resolution_code_is_observed_by_a_named_leg`, `::test_the_refusal_precedence_is_first_match_wins`, plus the per-code refusal legs and their `*_is_load_bearing` partners. **Code:** every one of the 14 refusal members of `RESOLUTION_CODES` is built with the module's own `APPLICABILITY_UNRESOLVED` constant, never a value read from EMS (`_entry_resolution_record`, `_source_refused_record`, `_population_refusal_record`). A declared `default_applicability_result` other than `APPLICABILITY_UNRESOLVED` refuses. **Probe, real git: 30 negative documents, each driven through both entry points with a matching and a mismatching target (120 records), none reaching `RESOLVED_*`, `NOT_APPLICABLE`, `APPLICABLE` or any supported-shaped token.** The *missing* cases were: authority absent from the tree, empty `controls`, requested id absent, rule null, authority null, default dropped, classification vocabulary dropped. The *malformed* cases were: not JSON, invalid UTF-8, a duplicate member name (last-wins would clear the rule), a `NaN` constant, a `null` document, a list document, nesting 100000 deep, and a numeric `control_id`. The *unrecognised* cases were: default `NOT_APPLICABLE`, default `APPLICABLE`, a foreign `rule_kind`, a rule with an extra `unless` key, a `when` naming `UNKNOWN`, a `when` naming an undeclared field, a string rule, a bare-string authority, a `false` authority, an authority with an extra key, an authority ref carrying a newline, a semantics flag given as the string `"true"`, a reordered vocabulary, an extra classification-vocabulary key, and duplicate ids (ambiguous). Against the resolving fixture, target `None`, `{}`, one field `UNKNOWN`, one field missing, and all fields `UNKNOWN` each gave `TARGET_CLASSIFICATION_UNKNOWN`. Targets `MAYBE`, a `bool` value and a list each raised `ApplicabilityPreconditionError`. A short SHA, an unknown commit and a non-repository root each raised. The pure walk given an unhashable target returned `TARGET_CLASSIFICATION_UNKNOWN` rather than raising or resolving |
| 3 | **ROADMAP SC3.** Every resolved applicability cites the EMS rule sources it was derived from | ✓ VERIFIED | **Code:** every path that read the admitted blob builds `citations=[dict(citation)]` from `{ems_commit, path: EMS_APPLICABILITY_AUTHORITY_PATH, blob: <classified blob>}`. `uncited_resolutions` inspects each citation for exactly three keys, 40-hex commit and blob, and the path pinned to the authority path. **Probe:** both D22-08 resolving records cite exactly `{commit, authority path, git rev-parse <commit>:<path>}`. Stripping the citation list, dropping the key, or re-pointing the path to `registry/control_catalog.yaml` is each reported by `uncited_resolutions`. On the **real pin**, all 80 sweep records carry the identical single citation whose blob equals `git -C ../ems rev-parse 62a8955…:registry/archive_assessment_applicability_authority.json` = `26197f68f4d6…`. `uncited_resolutions(sweep) == ()`. A planted removal on record 18 (`EMS-CTRL-018`) is reported. **Tests:** `::test_every_real_resolution_carries_exactly_one_citation_naming_the_read_blob`, `::test_the_citation_blob_is_confirmed_by_an_independent_tree_walk`, `::test_a_resolution_with_its_citation_removed_is_reported_uncited`, `::test_a_citation_that_is_not_the_authority_shape_is_reported_uncited`, `::test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition`, all passing |
| 4 | **D22-07 honoured** (developer ruling, verbatim "Build it; unresolved is the honest result"). Over the real pinned data every control is unresolved, and the C1-approved target contract is not re-opened | ✓ VERIFIED | Probe: the real-pin sweep gives n=80, codes `{EMS_NOT_APPLICABLE_RULE_ABSENT}`, applicability `{APPLICABILITY_UNRESOLVED}`. `git diff --stat 078061fb67 HEAD -- schemas/` is empty, so no contract schema was touched. The module docstring cites D22-07 as the developer's ruling and does not re-argue it. `22-CONTEXT.md` § D22-07 was read and was not re-opened |
| 5 | **D22-08 honoured** (developer ruling, verbatim "Throwaway fixture proving reachability"). The ban is non-vacuous: a synthetic Hayes-hypothetical rule reaches both resolving branches | ✓ VERIFIED | Probe, real git: a match target gives `RESOLVED_NOT_APPLICABLE` / `NOT_APPLICABLE`, and a mismatch target gives `RESOLVED_APPLICABLE` / `APPLICABLE`. Each carries `resolution_basis.rule_kind` = `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1`, so the resolving shape is plainly labelled as Hayes-hypothetical. Tests: `::test_a_synthetic_rule_reaches_not_applicable`, `::test_a_synthetic_rule_reaches_applicable`, `::test_the_expanded_tuple_still_reaches_both_resolving_branches`, `::test_the_phase_closes_with_both_resolving_branches_still_reachable`, all passing. No mutation-on-real-data substitute was used in place of the fixture |

**Score:** 5/5 truths verified (0 present, behavior-unverified). The three ROADMAP criteria are the contract; truths 4 and 5 confirm that the two developer rulings were honoured. Plan-level truths from 22-01..22-12 were spot-checked against the code above. The later plans supersede the earlier counts: 22-02's "thirteen members" became sixteen by 22-06, and the code carries sixteen.

### Required Artifacts

| Artifact | Expected | Status | Details |
|----------|----------|--------|---------|
| `src/hayes_verify/demo1a_applicability_resolution.py` | The resolver (APPLIC-01/02/03) | ✓ VERIFIED | 1441 lines, all read. Its only git-surface import is `demo1a_git_reader`, with no `subprocess`. It contains no banned discovery token (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`: grep empty) and no TBD/FIXME/XXX/TODO |
| `tests/test_demo1a_applicability_resolution.py` | Named tests for SC1-3, the D22-08 fixture, load-bearing legs | ✓ VERIFIED | **295 passed in 207.81s**, run directly |
| `tests/test_demo1a_applicability_working_tree.py` | Working-tree leg of SC1 | ✓ VERIFIED | **2 passed**, run directly |
| `tests/test_demo1a_phase22_governance.py` | Interpreter-binding sweep over the `22-*.md` documents | ✓ VERIFIED | Passes in the glob. Re-run after this report was written (see Behavioral Spot-Checks) |
| `demo0_source_classifier.py` / `demo1a_git_reader.py` | Unmodified (criterion 1: "rather than a reimplementation") | ✓ VERIFIED | Zero diff since the Phase 21 close commit `078061fb67` |

### Key Link Verification

| From | To | Via | Status | Details |
|------|-----|-----|--------|---------|
| `_classify_ems_source_with_failure` | `demo0_source_classifier.classify_source` | direct call on module attribute | ✓ WIRED | Line 416. The probe's forced-`CANDIDATE` substitution changed the answer to a refusal, so the call is live |
| `_read_admitted_authority` | `demo0_source_classifier.eligibility_authority_admission` | direct call; `None` on refusal | ✓ WIRED | Lines 1213-1217. The untracked, branch-candidate and symlink cases all route here to `EMS_SOURCE_REFUSED_AS_AUTHORITY` |
| resolver | `demo1a_git_reader` (`walk_blobs`, `read_blob_bytes`, `read_commit`, `repository_root_confirmed`) | module attribute looked up at call time | ✓ WIRED | Probe exercised the real git path. `reader.ALLOWED_GIT_VERBS` pinned to the four verbs by `::test_the_module_reaches_git_only_through_the_four_verb_reader` |
| resolving records | `schemas/demo1a_assessment_package.schema.json` `$defs.applicability_rule_citation` | shape | ✓ WIRED | `::test_every_citation_the_uncited_check_accepts_validates_against_the_shipped_definition` passes |

### Data-Flow Trace (Level 4)

| Artifact | Data Variable | Source | Produces Real Data | Status |
|----------|---------------|--------|--------------------|--------|
| resolver record | `applicability`, `code` | parsed committed blob at `ems_commit` plus caller `target_classification` | Yes. The same function returns `NOT_APPLICABLE`, `APPLICABLE` or unresolved depending on committed bytes and target (probe) | ✓ FLOWING |
| resolver record | `applicability_rule_citations[0].blob` | `walk_blobs` tree entry at the pin | Yes. It equals an independent `git rev-parse <commit>:<path>` for both the synthetic and the real pin | ✓ FLOWING |
| real sweep | `ems_required_non_repository_authority` | each real entry | Yes. 22-03's varying-field witness (27/27/10/8/6/2) passes in the suite | ✓ FLOWING |

### Behavioral Spot-Checks

| Behavior | Command | Result | Status |
|----------|---------|--------|--------|
| Phase test file | `./.venv/Scripts/python.exe -m pytest tests/test_demo1a_applicability_resolution.py -q -p no:cacheprovider` (backgrounded) | `295 passed in 207.81s (0:03:27)` | ✓ PASS |
| Working-tree leg | `./.venv/Scripts/python.exe -m pytest tests/test_demo1a_applicability_working_tree.py -q -p no:cacheprovider` | `2 passed in 5.48s` | ✓ PASS |
| Full DEMO-1A glob (includes Phase 21 regression and DEMO-0 byte-unchanged) | `./.venv/Scripts/python.exe -m pytest -q -p no:cacheprovider tests/test_demo1a_*.py` (backgrounded) | `972 passed in 815.32s (0:13:35)`, the expected 972 across 23 files | ✓ PASS |
| Independent real-git probe | `./.venv/Scripts/python.exe <scratchpad>/ver_probe.py` | 82 checks, 80 as designed; 2 flagged were a probe-design error, see note | ✓ PASS |
| Governance sweep over this report | `./.venv/Scripts/python.exe -m pytest tests/test_demo1a_phase22_governance.py -q -p no:cacheprovider` | `8 passed in 5.39s`, run after this report was written; 0 CR bytes in this file | ✓ PASS |
| `../ems` untouched | `git -C ../ems status --porcelain` redirected to the scratchpad | git `EXIT=0`, 116 lines (unchanged), HEAD = pin | ✓ PASS |

**Probe note, disclosed rather than dropped.** The probe reported 2 "failures", and both came from
a mistake in my own probe, not from the resolver. In the case "requested control id absent", the
document's only entry was a fully valid resolving hypothetical entry with id `OTHER`. The
single-control call for the requested id correctly refused `EMS_CONTROL_ENTRY_ABSENT`. The sweep
correctly resolved the `OTHER` entry, which is the D22-08 branch working as designed. Applying the
never-resolves assertion to that sweep was the error.

**Process disclosure.** One mistaken invocation of mine passed the whole `tests/` directory
alongside the glob. I killed it with `taskkill` within seconds, while it was still collecting and
before any test ran. Afterwards no Python process remained, the 7 tracked modifications matched the
session-start snapshot, and no untracked path newer than 40 minutes existed. The glob was then
re-run correctly, as recorded above.

### Probe Execution

No `scripts/*/tests/probe-*.sh` is declared by any Phase 22 plan, and this is not a
migration phase. Step 7c does not apply. The independent probe above is a verifier spot-check, not
a declared probe.

### Requirements Coverage

| Requirement | Source Plan(s) | Description | Status | Evidence |
|-------------|----------------|-------------|--------|----------|
| APPLIC-01 | 22-01, 22-03, 22-04, 22-05, 22-07, 22-10, 22-11 | Resolved from the confirmed commit's committed objects only; candidate and working-tree files never admitted, via AUTH-02 | ✓ SATISFIED; tick earned | Truth 1. Every test the derivation names exists and passes, and the working-tree claim was reproduced with genuine porcelain working-tree and staged files. One phrase overstates: see the Info note ("reads … at `CONFIRMED_EMS_PIN`": the resolver reads at the caller-supplied commit) |
| APPLIC-02 | 22-01, 22-02, 22-03, 22-05..22-12 | Unknown or unresolvable stays unresolved; a named test proves it never falls through to `NOT_APPLICABLE` or supported | ✓ SATISFIED; tick earned | Truth 2. Sixteen codes (14 refusals, 2 resolving) confirmed in source, and the named tests exist and pass. Refusal paths were probed with 30 negative documents × 2 targets × 2 entry points, plus target and precondition cases. Vacuity is excluded by truth 5 |
| APPLIC-03 | 22-01, 22-03, 22-05, 22-08, 22-10, 22-11, 22-12 | Every resolved applicability cites the EMS rule sources | ✓ SATISFIED; tick earned | Truth 3. Pinned-blob equality was checked independently against `git rev-parse` on both the synthetic and the real pin; planted removal was observed on the real sweep. The carried GC-IN-02 limitation (shape, not provenance, is checked) is disclosed in the derivation itself |

**Orphaned requirements:** none. REQUIREMENTS.md maps exactly APPLIC-01..03 to Phase 22, and every
one appears in at least one plan's `requirements:` frontmatter.

### Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|------|------|---------|----------|--------|
| (none) | — | TBD / FIXME / XXX / TODO / HACK / PLACEHOLDER in the four phase files | — | grep empty |

### Carried, Disclosed Debt (checked; none found worse than recorded)

| Item | Recorded in | Verifier observation |
|------|-------------|----------------------|
| GC2-WR-01: lone-surrogate `control_id`s pass the strict reader | 22-REVIEW-GAPCLOSURE-2.md | Reachable only with `HAYES_HYPOTHETICAL_` shapes present, so it is synthetic-only today, as recorded. Not re-attacked beyond reading the finding |
| GC2-IN-01: `1e400` parses to ±inf | 22-REVIEW-GAPCLOSURE-2.md | No worse than recorded; affects passthrough only |
| GC-IN-02: citation shape checked, not provenance | 22-REVIEW-GAPCLOSURE.md; APPLIC-03 derivation | The probe confirmed that the resolver's own citations match `git rev-parse`; the limitation applies to externally built records |
| Round-1 IN-03..IN-05; the cited-unread-record observation | 22-REVIEW.md; `uncited_resolutions` docstring | Present and disclosed in code; not worse |
| Phase 21's IN-06-shaped leg; the line-length gate's 1 failed / 7 passed | developer-ruled carried debt | Not in the DEMO-1A glob; not re-run here |

### Info (non-blocking, no gap)

- **Pin binding is caller-side.** `resolve_control_applicability` and `resolve_every_control` read
  from whichever `ems_commit` the caller passes. The module docstring says so ("pointed at a
  caller-supplied … `ems_commit`"), and D22-08's synthetic fixture requires it. `CONFIRMED_EMS_PIN`
  is declared and test-asserted equal to the D1 ruling, but the resolver does not refuse a
  different commit, and no `src/` caller exists yet. The first consumer is Phase 23 (its
  criterion 1: "re-derived per control against the developer-confirmed EMS pin"). That phase
  should pass `CONFIRMED_EMS_PIN`, or refuse any other commit, with a named test. APPLIC-01's
  derivation phrase "reads … at `CONFIRMED_EMS_PIN`" should be read as "at the commit it is given,
  which for the real data is `CONFIRMED_EMS_PIN`". Recorded for the next planner. It is not a gap:
  the criterion's operative guarantee (committed objects only, candidate and working tree refused
  through AUTH-02) holds for any commit given.

### Human Verification Required

None. Every criterion is checkable by fixture test, code inspection, or written record, and each was
checked directly. No checkpoint belongs to this phase ("no human checkpoint", ROADMAP § Phase 22).

### Gaps Summary

No gaps. The resolver reads only committed objects through the unmodified four-verb reader and
delegates admission to the unmodified AUTH-02 classifier. It never produced a resolving or
supported-shaped record from any missing, malformed or unrecognised input I could construct through
real git. It reaches both resolving branches only under the Hayes-hypothetical synthetic shape
(D22-08), and it cites the exact pinned blob on every record that read one. The hand ticks for
APPLIC-01..03 at `09cc122a0b` are earned. One wording caveat on APPLIC-01 is recorded as Info.

---

_Verified: 2026-09-19_
_Verifier: Claude (gsd-verifier)_
