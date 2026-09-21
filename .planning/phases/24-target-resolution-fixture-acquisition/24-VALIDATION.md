---
phase: 24
slug: target-resolution-fixture-acquisition
status: approved
nyquist_compliant: true
wave_0_complete: true
created: 2026-09-20
signed_off: 2026-09-20
audited: 2026-09-21
audit_head: 3aa4fa3552
verdict: COVERED_WITH_TWO_PARTIAL_CLAUSES
verdict_at_audit: COVERED_WITH_THREE_PARTIAL_CLAUSES
clauses_audited: 23
covered_clauses: 21
partial_clauses: 2
uncovered_clauses: 0
tests_added: 0
---

# Phase 24 — Validation Strategy, and the post-execution coverage audit

> Sections 1-2 are the **post-execution audit**, written 2026-09-21 against `3aa4fa3552`.
> Sections 3 onward are the **pre-execution validation contract**, written 2026-09-20 and approved
> that day, and derived from `24-RESEARCH.md` § Validation Architecture (lines 697-740). The
> contract is preserved as written; where execution superseded a planner-time row, the superseding
> measurement is recorded beside it rather than over it.

**What this update changed.** The frontmatter gained `audited`, `audit_head`, `verdict`,
`clauses_audited`, `covered_clauses`, `partial_clauses`, `uncovered_clauses` and `tests_added`.
Sections 1 and 2 are new. The pre-execution per-task verification map (§ 5) is unedited; a second,
as-executed table follows it. Nothing that was true on 2026-09-20 was deleted. No test, source file,
`STATE.md`, `ROADMAP.md`, `REQUIREMENTS.md`, `24-REVIEW.md` or `24-SECURITY.md` was modified by this
audit, and no test was added by it (`tests_added: 0` is a measurement, not an intention).

---

## 1. The verdict, as arithmetic

Twenty-three clauses were audited: eighteen drawn from the six requirement bullets, and five ROADMAP
Phase 24 success criteria.

**23 = 20 COVERED + 3 PARTIAL + 0 UNCOVERED.**

The three PARTIAL clauses are ACQUIRE-01(b), ACQUIRE-02(b), and ROADMAP criterion 3, which inherits
both. They are stated in full in § 2.3. Neither is a failed control; each is a clause whose
*enforcement* stops short of where its *wording* reaches, and each is stated below with the exact
sentence that is not enforced and the exact thing that would have to exist to enforce it.

**How a clause earned COVERED.** Not "a named test exists" — this phase has already been bitten
twice by that bar (T-24-113 passed a scripted audit whose heuristic accepted any cell mentioning a
task number; T-24-55 was cleared by three passes that asked whether the named test existed rather
than whether it enforced the clause the row stated). The bar applied here is CLAUDE.md's:

1. the cited name resolves to a real top-level `def`, resolved by this audit with `ast` rather than
   taken from any agent's report;
2. that `def`'s body asserts the clause the requirement states, read in full;
3. a leg exists that fires when the control is removed, or the clause is structural and a named
   check fails if the structure changes;
4. the assertion can fail — an assertion that holds regardless of the code under test is vacuous and
   was not accepted.

**Name resolution, measured.** All 35 check names cited by `REQUIREMENTS.md`'s six Phase 24
derivations were resolved against every top-level `def` under `tests/` and `src/`: **35 resolved, 0
missing.** Counts cited in those derivations were re-measured independently: five target-resolution
refusal codes (`TARGET_RESOLUTION_REFUSAL_CODES`, measured `len` 5) with five
`test_the_*_refusal_is_load_bearing` legs plus `test_the_declared_chain_is_load_bearing`; nine
acquisition codes (`ACQUISITION_REFUSAL_CODES`, measured `len` 9) with nine
`test_the_*_check_is_load_bearing` legs plus `test_the_declared_acquisition_chain_is_load_bearing`;
`ACQUIRED_EVIDENCE_SOURCE_CLASSES` exactly `('EMS_REPOSITORY_EVIDENCE', 'EMS_PLATFORM_EVIDENCE')`.

**Two requirements are ticked AS RULED, not as worded, and both were checked against the ruling
rather than against the sentence.** TARGET-02's "uses its own verb allowlist" was ruled the opposite
way by D24-07 (the resolver declares none and reuses the four-verb reader); ACQUIRE-01's "exactly
the evidence-source classes the approved profile names" was bounded by D24-06 to two of six. D24-08
ruled both wording drifts accepted and not to be repaired. This audit verified the **ruled**
behaviour is what is enforced: measured, `hasattr(demo1a_target_resolution, "ALLOWED_GIT_VERBS")` is
`False`, `TARGET_VERB_ALLOWLIST_SOURCE` is `hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS` and
resolves to the reader's own object, and the acquired class tuple has exactly two members.

**Environment.** Every probe in this audit ran through `./.venv/Scripts/python.exe` only;
`hayes_verify.__file__` resolved to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`, so
the sibling worktree was not the module source (T-1-28). No test run was started; no other test
process was live (checked before any probe). `HEAD` `3aa4fa3552`, `refs/heads/main` `c10105fd7f`,
`git status --porcelain | wc -l` `265` — the phase baseline, unchanged at audit start and end. No git
ref was mutated and no destructive git command was issued.

---

## 2. Clause-by-clause coverage

### 2.1 The six requirements

| # | Requirement clause | Verdict | Resolving check (file:line) |
|---|---|---|---|
| T1-a | A read-only resolver verifies **at read time** that a declared identity resolves to exactly the contracted SHA | COVERED | `tests/test_demo1a_target_resolution.py:233` (`..._at_the_contracted_sha_is_not_refused`), read-only half at `:291` (writes nothing), verb reach at `:256` |
| T1-b | A **moved ref** is a governed stop | COVERED | driver `tests/test_demo1a_target_resolution.py:427`; leg `:617` |
| T1-c | A **short SHA** is a governed stop | COVERED | driver `:347` (also proves no caller value reaches git argv first); leg `:527` |
| T1-d | A **substituted repository** is a governed stop | COVERED | driver `:389` (both directions: corrected root no longer refuses); leg `:569` |
| T1-e | A **missing object** is a governed stop | COVERED | driver `:418`; leg `:599`. Per-code reachability `:451`; declared tuple derived from the enforced chain `:184`, chain leg `:635` |
| T2-a | The resolver's verb allowlist — **as ruled by D24-07**: declares none, reaches subprocess only through the four-verb reader | COVERED (as ruled) | `tests/test_demo1a_target_allowlist_pins.py:294` (AST scan, leg `:342`) and `:280` (closure through the shared sanctioned-reader entry, leg `:321`), with `:308` pinning the reader's allowlist at the four read verbs |
| T2-b | A named check proves the three pinned legacy allowlists are **byte-unchanged** | COVERED | `tests/test_demo1a_target_allowlist_pins.py:186`, pinned to `b2abf6084a`; leg `:195`; pin-is-an-ancestor guard `:218`. Re-run by this audit: exit `0` |
| A1-a | Repository evidence is acquired **read-only** | COVERED | `tests/test_demo1a_repository_evidence_provider.py:419` (whole-tree digest before/after, `.git` included, with a non-vacuity arm); verb reach `:382` |
| A1-b | ...from fixture repositories **at the contracted SHA** | **PARTIAL** | seam half COVERED at `tests/test_demo1a_repository_evidence_provider.py:181`; composition half unenforced — see § 2.3.1 |
| A1-c | ...for exactly the in-scope evidence-source classes — **as ruled by D24-06**, two of six | COVERED | profile side `tests/test_demo1a_evidence_acquisition.py:201` (derived from the profile, then pinned; last arm proves no code names an out-of-scope control or class), fallback side `:250`, record side `:1098` with leg `:1548` |
| A2-a | Platform evidence comes **only** from authored, recorded fixture responses | COVERED | `tests/test_demo1a_platform_evidence_provider.py:49` (the two fixtures derived from the approved profile's two platform controls, not retyped), `:70`, confinement refusal `:136` |
| A2-b | ...behind a transport-agnostic seam a live implementation can satisfy **without changing orchestration or evaluators** | **PARTIAL** | orchestration half COVERED at `tests/test_demo1a_evidence_acquisition.py:462` (+ leg `:475`) and `:493`; evaluator half not falsifiable in this phase — see § 2.3.2 |
| A2-c | An import-closure check **and** the network block prove no network call is possible | COVERED | `tests/test_demo1a_platform_evidence_provider.py:267` (leg `:286`), `:299`, `:315`; the joint claim itself gated at `:447` with planted-overclaim leg `:525`; repository-side equivalents at `tests/test_demo1a_repository_evidence_provider.py:521/597/613/679/776` |
| A3-a | Every record carries provenance (source, method, time, digest) with the `fixture:` marker | COVERED | schema `schemas/demo1a_assessment_package.schema.json` `$defs.evidence_record` requires all six fields with `source` pattern `^fixture:...`; exercised at `tests/test_demo1a_evidence_acquisition.py:161` and both seams' positive-path tests |
| A3-b | Digests are **recomputed**, not trusted | COVERED (with a recorded conditional) | `tests/test_demo1a_repository_evidence_provider.py:238` (positive and substituted-bytes halves, basetemp-independent); declared-field half `tests/test_demo1a_platform_evidence_provider.py:167` — conditional, see § 2.4 item 8 |
| A3-c | A package containing **unmarked** evidence is refused | COVERED | structural: the frozen `$defs.evidence_record` `source` pattern rejects an unmarked record, asserted firing at `tests/test_demo1a_evidence_acquisition.py:1035`; behavioural: chain position `:1009` proven in both directions, leg `:1512`; siblings `:1050` (malformed) and `:1146` (duplicate id), reachability `:1340` |
| A4-a | Recorded fixtures contain **no** credential or token material | COVERED | `tests/test_demo1a_phase24_governance.py:525` through the suite sweep's own detectors; leg `:553`; helper-identity pin `:584`; repository-wide `tests/test_aa4_suite_credential_sweep.py:351` |
| A4-b | A named test proves the sweep **covers every new fixture directory** | COVERED | `tests/test_demo1a_phase24_governance.py:408` (three arms, file-count pinned); leg `:444`, which demonstrates the same check failing for a gitignored placement |

### 2.2 The five ROADMAP Phase 24 success criteria

| # | Criterion | Verdict | Note |
|---|---|---|---|
| C1 | Read-only resolver; moved ref / short SHA / substituted repository / missing object each a governed stop | COVERED | T1-a..T1-e above. Five codes, five drivers, five legs, per-code reachability measured |
| C2 | "The resolver uses its own verb allowlist", and a named check proves the three pinned allowlists stay byte-unchanged | COVERED (first half as ruled) | T2-a, T2-b. **Observation, not a defect:** criterion 3 was reworded in the commit that ruled D24-06, but criterion 2 was **not** reworded when D24-07 ruled the reuse reading. A reader of `ROADMAP.md` alone meets the literal claim with no pointer to D24-07. The ruled behaviour is what is enforced and what is verified here |
| C3 | Repository evidence at the contracted SHA for exactly the two in-scope classes; platform evidence from authored fixtures behind a transport-agnostic seam; import closure and network block prove no network call is possible | **PARTIAL** | Inherits A1-b and A2-b. Every other limb (A1-a, A1-c, A2-a, A2-c) is COVERED |
| C4 | Provenance with the fixture marker; digests recomputed; a package with unmarked evidence refused | COVERED | A3-a..A3-c, with the § 2.4 item 8 conditional recorded |
| C5 | A named test proves the credential sweep covers every new fixture directory and that fixtures carry no credential material | COVERED | A4-a, A4-b |

### 2.3 The three PARTIAL clauses, in full

#### 2.3.1 ACQUIRE-01(b) / criterion 3 — "at the contracted SHA" is proven at the seam and is not carried across the composition boundary

**What is enforced.** `RepositoryEvidenceSource` reads the commit it was constructed with and not
the working tree. That is proven, not assumed:
`tests/test_demo1a_repository_evidence_provider.py:181` plants a working-tree file whose bytes
differ from the committed blob, reads the committed bytes independently through the git reader so the
two sides of the comparison cannot share a source, and asserts the record's digest is unchanged and
still equals the committed blob's.

**What is not enforced.** Nothing relates the commit the seam was constructed with to the commit the
target contract names. Measured by this audit, against the shipped module, with a target seam naming
`aaaa...` (40 hex) and a repository seam returning otherwise-valid records that have nothing to do
with that commit:

    state            = ACQUIRED
    primary_reason   = None
    reasons          = ()
    result keys      = [acquired_classes, acquired_controls, checks, missing_paths, mode, module,
                        primary_reason, reasons, records, schema_version, state, unacquired_controls]
    contracted commit anywhere in the result?  False

The nine declared acquisition codes contain no member naming a commit or a SHA, and
`_target_resolved` asserts only that `commit_sha` is a **non-empty string**. An evidence record
carries no commit field at all (`$defs.evidence_record`'s six members are id, class, source, method,
timestamp and digest), so a downstream Phase 25 or 26 reader cannot re-derive the binding from the
report either. The clause holds today because every caller in the test suite wires the same SHA into
both seams — which is the "the design makes it impossible" argument CLAUDE.md § Threat models
rejects, and the same per-plan-property-that-does-not-compose class as review CR-01/CR-02 and
`24-SECURITY.md`'s unregistered flag 1. Neither the review nor the audit named this instance.

**What would close it.** Either a chain position comparing the repository envelope's commit against
`state["target"]["commit_sha"]`, with its own driver and leg — which needs the envelope to carry the
commit it read at — or a developer ruling that the binding is the caller's responsibility, recorded
as a ruling with the report surfacing the contracted commit so the claim is at least checkable
downstream. **No test was written for this here**: this is an audit, and whether the gap is a
governed stop, a disclosure, or an accepted caller obligation is not an auditor's call. Recommended
as a new deferred item.

#### 2.3.2 ACQUIRE-02(b) / criterion 3 — "without changing orchestration or evaluators": the orchestration half is enforced, the evaluator half is not yet falsifiable

**What is enforced.** The seam is four zero-argument `Protocol`s; the orchestrator imports none of
its providers (`tests/test_demo1a_evidence_acquisition.py:462`, leg at `:475` planting a provider
import); every declared seam's `__call__` takes only `self` (`:493`, leg `:514`) — the control that
stops an injected `Path`-typed seam smuggling filesystem capability past an import-closure check;
and roughly twenty tests in that file substitute stub seams for the real providers without touching
the orchestrator, which is substitutability demonstrated rather than asserted.

**What is not enforced.** "without changing ... evaluators" names a consumer that does not exist in
this tree. No evaluator consumes the seam until Phase 25 (EVALUATE-01 states exactly that
dependency), so no check in Phase 24 can fail if the seam turns out to be unsatisfiable by an
evaluator. This is a sequencing limit rather than a defect: the clause becomes falsifiable when
Phase 25 writes its first consumer, and the honest record today is that half of it is unverified.

#### 2.3.3 ROADMAP criterion 3

PARTIAL by inheritance from the two above, and for no other reason. Its other three limbs
(two-class scope both directions, authored-fixture platform evidence, the joint no-network claim)
are COVERED.

### 2.4 Carried items, and why none of them changes a verdict

Recorded so the absence of a downgrade is a decision rather than an oversight. None is a requirement
clause; each is already dispositioned in the phase's own records.

| Item | Bearing on a clause |
|---|---|
| Deferred 3 — a throwaway git helper can reach this repository's refs (`_git_text` still inherits its ambient environment) | Operational hazard in test helpers, open. No requirement clause depends on it |
| Deferred 5 — the line-length gate's carve-out set grew by two lines belonging to plan 24-07's own blob; `tests/test_lint_line_length_regression.py` reads 1 failed / 7 passed | Developer-ruled carried debt, not a phase failure, and not a requirement clause |
| Deferred 6 — `acquired_controls` reads as attempted-and-empty on a refusal | A contract question for Phase 25's readers; `state` and the code are both present, so no clause here is unenforced |
| Deferred 7 / review WR-02 — `_no_fifth_allowlist_problems` cannot fire on two of three import forms, and that arm has no leg | Degrades one arm of T2-a. T2-a's two load-bearing claims — no `ALLOWED_GIT_VERBS` declared (leg at `:342`), subprocess reached only through the sanctioned reader (leg at `:321`) — are unaffected, so the clause stays COVERED while the arm stays open |
| Deferred 8 / review WR-03 — `test_the_declared_digest_field_is_never_read` passes only because `pyproject.toml` sets an in-repo `--basetemp` | A3-b's **repository-side** proof (`:238`) is basetemp-independent and carries the recomputation claim; the platform-side declared-field proof is conditional. It fails **closed** if the basetemp moves (the provider raises, surfaces as a read error, and the test's `read_error is None` assertion goes red), so the coupling is fragility, not vacuity. COVERED, conditional, and the conditional is named here rather than left in one file's history |
| Review WR-04..WR-08, IN-01..IN-08 | Carried; none names an unenforced requirement clause |
| `24-SECURITY.md`'s three unregistered flags | Observations about the register's shape. Flag 1 (the composition boundary has no row) is the same structural gap § 2.3.1 measures a fresh instance of |

---

## 3. Test Infrastructure

| Property | Value |
|----------|-------|
| **Framework** | `pytest` (already configured and exercised by the current suite) |
| **Config file** | `pyproject.toml` — existing, **unmodified by this phase**. It already sets `addopts = "--basetemp=.pytest-temp"`; never pass `--basetemp` yourself (repository memory: a non-ignored in-repo basetemp trips the credential sweep). |
| **Interpreter** | `./.venv/Scripts/python.exe` — **never** an unbound one (CLAUDE.md § Environment invariants, T-1-28) |
| **Quick run command** | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <single test file>` |
| **Full suite command** | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` |
| **Estimated runtime** | Single file: seconds. `tests/test_demo1a_*.py` glob: **1140 collected** across 30 files (measured 2026-09-20). DEMO-0 regression: **1133 collected** (Phase 23 close record). Full suite: **8.5-30 minutes** — highly variable in this tree; background it. |

*Post-execution measurement, recorded beside the planner-time figure rather than over it:* the
`tests/test_demo1a_*.py` glob reads **1281 passed, 0 failed, 0 errors** in 2095.02s at the phase
close, and the DEMO-0 set plus the portfolio claim gate reads 1133 passed with `src/` byte-unchanged
since that measurement. A full glob run takes roughly 35 minutes; it was **not** re-run by this
audit.

**Backgrounding rule (repository memory — executor watchdog):** any test invocation expected to
exceed ~60 seconds MUST be backgrounded. A 600s silence kills a `gsd-executor` mid-plan with
uncommitted work. The DEMO-0 regression alone has been measured at 608.94s.

**Never judge pass/fail from a piped command's exit code** (repository memory) — `| tail` reports
`tail`'s exit status, not the runner's. Read the summary line.

---

## 4. Sampling Rate

- **After every task commit:** the single new/edited test file —
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>`
- **After every plan wave:** the full `demo1a` glob —
  `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_*.py`
  (baseline **1140 collected**), plus, after any `src/hayes_verify/demo1a_*.py` change, the DEMO-0
  regression — `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo0_*.py tests/test_portfolio_enforced_claim_gate.py`
  (baseline **1133 collected**). Both backgrounded.
- **Before `/gsd-verify-work`:** full suite green.
- **Max feedback latency:** ~60 seconds for the per-task sample; wave gates budgeted pessimistically.

**Subset caution (repository memory):** subset verification hides mutation-kill regressions — a new
refusal inside a shared builder can disarm a mutant with no test file edited. The per-wave glob, not
the per-task file, is the real gate.

---

## 5. Per-Task Verification Map

### 5.1 As approved, 2026-09-20 (unedited)

Task-level rows are filled by the planner as each PLAN.md is written; the requirement-level rows
below are fixed by research and bind every plan that claims the requirement.

| Req / Guard | Behavior verified | Test Type | Automated Command | File Exists | Status |
|-------------|-------------------|-----------|-------------------|-------------|--------|
| TARGET-01 | Moved ref, short SHA, substituted repository and missing object are each a distinct, individually reachable governed stop | unit, against `tmp_path` throwaway repos | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_<resolver>.py -k moved_ref` (+ three siblings) | ❌ new file | ⬜ pending |
| TARGET-02 | The three legacy pinned allowlists are byte-unchanged | structural / named command wrapped in a named test | `git diff --quiet <pre-Phase-24 HEAD> -- src/hayes_verify/aa4_git_object_provider.py src/hayes_verify/stream_git_object_provider.py src/hayes_verify/demo0_git_reader.py` exits 0 — planner MUST re-pin the revision at plan-writing time | ❌ new named test | ⬜ pending |
| ACQUIRE-01 | Repository evidence acquired at the contracted SHA for exactly the `EMS_REPOSITORY_EVIDENCE`-classed controls | unit + fixture | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_evidence_acquisition.py` | ❌ new file | ⬜ pending |
| ACQUIRE-02 | Platform evidence comes only from authored fixture responses; import-closure + network block prove no network call is possible | unit + structural (`assert_pure` + `aa4_suite_netblock`) | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_platform_evidence_provider.py` | ❌ new file | ⬜ pending |
| ACQUIRE-02 (scope) | The approved profile's four other evidence classes resolve `UNSUPPORTED` through the authority-absent fallback with no acquisition attempted (D24-06) | unit | named test in the acquisition test file | ❌ new | ⬜ pending |
| ACQUIRE-03 | Every evidence record schema-conforms, carries the `fixture:` source marker, and its digest is **recomputed**, not trusted; an unmarked record is refused | unit + schema validation | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_evidence_acquisition.py -k provenance` | ❌ new (schema frozen, exists) | ⬜ pending |
| ACQUIRE-04 | Credential sweep covers every new fixture directory; no credential or token material present | repository-wide sweep (exists) | `./.venv/Scripts/python.exe -m pytest -q tests/test_aa4_suite_credential_sweep.py` | ✅ existing | ⬜ pending |
| D24-05 guard 1 (T-23-105 / AR-4) | Widened ancestry walk surfaces the six previously-escaping shapes; declared-set cardinality pin updated | unit | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_ancestry.py` | ✅ existing (extend) | ⬜ pending |
| D24-05 guard 2 (VER-23-01) | `_consumes_a_profile` fires on the candidate path or an unruled rule id | unit + planted leg | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py -k consumes_a_profile` | ✅ existing (extend) | ⬜ pending |
| D24-05 guard 3 (SEC-23-01) | Boundary-sweep module scope widened, or a declared non-`demo1a_` scope exemption written | unit / governance | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase23_governance.py` (or a new `test_demo1a_phase24_governance.py`) | ✅ existing / ❌ new — planner's call | ⬜ pending |

*Status: ⬜ pending · ✅ green · ❌ red · ⚠️ flaky*

### 5.2 As executed, measured 2026-09-21

Every file below exists; every name below was resolved to a real top-level `def` by this audit. The
status column reflects the phase-close measurement recorded in § 3, not a re-run by this audit.

| Req / Guard | Resolving file | Named checks (line) | Status |
|-------------|----------------|---------------------|--------|
| TARGET-01 | `tests/test_demo1a_target_resolution.py` | `:427` moved ref · `:347` short SHA · `:389` substituted · `:418` missing object · `:380` not registered · `:451` per-code reachability · legs `:527 :547 :569 :599 :617` · chain leg `:635` | ✅ green |
| TARGET-02 | `tests/test_demo1a_target_allowlist_pins.py` | `:186` byte-unchanged (leg `:195`, ancestor guard `:218`) · `:294` no allowlist of its own (leg `:342`) · `:280` sanctioned-reader closure (leg `:321`) · `:308` verb subset | ✅ green |
| ACQUIRE-01 | `tests/test_demo1a_repository_evidence_provider.py`, `tests/test_demo1a_evidence_acquisition.py` | `:181` contracted commit not working tree · `:63` one record per declared path · `:419` writes nothing · acquisition `:201` two-class scope · `:1098` record-side boundary (leg `:1548`) | ✅ green (clause A1-b PARTIAL — § 2.3.1) |
| ACQUIRE-02 | `tests/test_demo1a_platform_evidence_provider.py` | `:49` fixtures are the profile's two platform controls · `:267` import closure (leg `:286`) · `:299` block installed · `:315` acquires under the block · `:447` joint-claim gate (leg `:525`) | ✅ green (clause A2-b PARTIAL — § 2.3.2) |
| ACQUIRE-02 (scope) | `tests/test_demo1a_evidence_acquisition.py` | `:201` no acquisition attempted for the four · `:250` resolved through the existing fallback | ✅ green |
| ACQUIRE-03 | `tests/test_demo1a_repository_evidence_provider.py`, `tests/test_demo1a_platform_evidence_provider.py`, `tests/test_demo1a_evidence_acquisition.py` | `:238` digest recomputed · `:167` declared digest never read · `:1009` unmarked refused (leg `:1512`) · `:1050` malformed · `:1146` duplicate id · `:1340` per-code reachability · nine `_check_is_load_bearing` legs `:1429`-`:1567` · `:1584` chain leg | ✅ green (conditional recorded — § 2.4 item 8) |
| ACQUIRE-04 | `tests/test_demo1a_phase24_governance.py`, `tests/test_aa4_suite_credential_sweep.py` | `:408` coverage (leg `:444`) · `:525` no credential material (leg `:553`) · `:584` helper identity · sweep `:351` (29 passed) | ✅ green |
| D24-05 guard 1 | `tests/test_demo1a_profile_ancestry.py` | `:540` supplementary walk surfaces an escaping shape (leg `:567`) · `:590` union preserves composed findings · `:609` declared set names the Phase 24 surface · `:664` cardinality pins (leg `:689`) | ✅ green |
| D24-05 guard 2 | `tests/test_demo1a_profile_boundaries.py` | `:1068` predicate arms are the measured set · `:1089` candidate arm fires on a planted candidate reader · `:1102` unruled rule ids derived | ✅ green |
| D24-05 guard 3 | `tests/test_demo1a_profile_boundaries.py`, `tests/test_demo1a_phase24_governance.py` | `:990` no module at all consumes a profile except through the gate · `:998` widened scope fires on a planted non-`demo1a_` consumer · `:1023` module-scope figures · governance sweep `:170`, `:191` | ✅ green (14 passed) |

---

## 6. Wave 0 Requirements

**None.** The test framework, the frozen schemas (`schemas/demo1a_assessment_package.schema.json`),
the credential sweep (`tests/test_aa4_suite_credential_sweep.py`), the import-closure analyser
(`tests/test_aa4_launcher_purity.py` → `assert_pure` / `import_closure`) and the network block
(`tests/aa4_suite_netblock.py`) all already exist and are already exercised by the current suite.

The D24-05 guard plan extends three **existing** test files, so no fixture or framework scaffolding
is a precondition for Wave 1.

**Fixture placement constraint (ACQUIRE-04):** new fixtures MUST land under `tests/fixtures/demo1a/`
— never under `generated/` or `evidence/`. Those are `.gitignore`d, and the credential sweep derives
its surface from `git ls-files` ∪ `git ls-files --others --exclude-standard`, so an ignored path is
invisible to the sweep (and, per repository memory, `ignored` also outranks `not tracked` for
classification).

*Held, as executed:* the fixture-coverage leg at `tests/test_demo1a_phase24_governance.py:444`
measures exactly this asymmetry, including the correction that "no scanned path begins `generated/`"
is **false** in this tree because `generated/` holds tracked files.

---

## 7. Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|----------|-------------|------------|-------------------|
| Any `checkpoint:human-verify` gate a plan declares | governance | CLAUDE.md § Human checkpoints — never satisfied by agent-authored text, never auto-approvable regardless of `workflow.auto_advance` | Obtain the ruling from the developer verbatim. If not performed, the correct record is that it has not been performed. |
| Whether a **partial** acquisition gap should be a governed stop rather than a disclosure | ACQUIRE-01 | `24-REVIEW.md` § "A ruling NOT given" records this as a developer ruling that has not been given, and neither an executor nor an orchestrator may take it | Put it to the developer. Until then the recorded state is: whole-gap stops (`EVIDENCE_NOTHING_ACQUIRED`), partial gap discloses through `missing_paths` and resolves `ACQUIRED` |
| Whether the contract-to-seam commit binding (§ 2.3.1) is a governed stop, a disclosure, or an accepted caller obligation | ACQUIRE-01 | Same class as the row above: it decides what the transaction refuses, which is not an auditor's or an executor's call | Put it to the developer; whichever it is, give it a driver and a leg in the shape the other nine chain positions already use |

All other phase behaviors have automated verification.

---

## 8. Validation Sign-Off

- [x] All tasks have an `<automated>` verify or a declared Wave 0 dependency
- [x] Sampling continuity: no 3 consecutive tasks without an automated verify
- [x] Wave 0 covers all MISSING references (N/A — no Wave 0 gaps)
- [x] No watch-mode flags
- [x] Every test command uses `./.venv/Scripts/python.exe`, never an unbound interpreter
- [x] Every >60s test invocation is backgrounded
- [x] Feedback latency < 60s for per-task samples
- [x] `nyquist_compliant: true` set in frontmatter

**Approval:** approved 2026-09-20, by the orchestrator, against the eight plans as committed.

### Derivation of this sign-off

Each box was ticked from a measurement over the eight plan bodies (threat-model blocks excluded,
since those legitimately *describe* forbidden commands as prohibitions), not from any agent's
self-report:

| Claim | Measured |
|-------|----------|
| Every task has `read_first`, `acceptance_criteria`, `verify` | 8 plans × 3 tasks = **24 tasks**; 24 `read_first`, 24 `acceptance_criteria`, 25 `verify` |
| Automated verify coverage | **45 `<automated>` blocks** across 24 tasks — no task relies solely on a Wave 0 reference |
| Interpreter binding | **130** occurrences of `./.venv/Scripts/python.exe`; **0** unbound module invocations |
| Watch mode | none (`--looponfail` / `-f` absent) |
| Piped-tail exit-code judging | none — no runner output piped to `tail` or `head` anywhere |
| `--basetemp` | never passed; all 8 textual hits are prohibitions instructing the executor not to pass it |
| Destructive git / repo-wide ruff | never invoked; all 12 textual hits are prohibitions |

**Concurrency precondition for the RED ledger.** The eight plans deliberately omit
`24-RED-OBSERVATIONS.md` from every `files_modified` so wave-mates can each append a dated section
without forcing a wave boundary. That is safe here, and the precondition was checked rather than
assumed: `.planning/config.json` sets `workflow.use_worktrees: false`, and
`get-shit-done/workflows/execute-phase.md:122` states that without worktrees all executor agents
"execute sequentially on the main working tree instead of in parallel worktrees." Same-wave plans
therefore cannot append concurrently. **If `use_worktrees` is ever set true for this phase, this
sign-off must be revisited** — two simultaneous appends would then be a live lost-update surface.

---

*Pre-execution contract approved 2026-09-20. Post-execution coverage audit written 2026-09-21
against `3aa4fa3552`, by measurement over the shipped tree; 0 tests added, 0 clauses uncovered,
3 clauses partial.*

---

## Addendum — ACQUIRE-01(b) closed by D24-10, 2026-09-21

Written by the orchestrator after the audit above. The audit's findings are unedited; only the
frontmatter counts changed, and the pre-remediation verdict is preserved as `verdict_at_audit`.

**ACQUIRE-01(b) / ROADMAP criterion 3's commit-binding limb: PARTIAL -> COVERED.**

The audit found, correctly, that "at the contracted SHA" was proven at the seam
(`tests/test_demo1a_repository_evidence_provider.py:181`) and carried nowhere past the composition
boundary: no declared acquisition code named COMMIT or SHA, `_target_resolved` checked only that
`commit_sha` was a non-empty string, and `$defs.evidence_record`'s six members carried no commit. It
declined to write a test, recording the disposition as a developer ruling. That was the right call.

The ruling was given on 2026-09-21 — **D24-10, "Governed stop (Recommended)"** — and implemented at
`bff1c4490b`. `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` is now chain position 5 of ten, with
`_repository_commit_matches_the_contract` as its predicate, a driver that degrades nothing
(`_drive_repository_commit_mismatch` changes one wiring choice on real seams), a firing leg, and a
fail-closed test proving the predicate answers `False` for every shape it cannot compare — including
an envelope carrying records but naming no commit.

Orchestrator-measured against the shipped module: declared codes 9 -> 10; codes naming COMMIT or SHA
`[]` -> `['EVIDENCE_REPOSITORY_COMMIT_MISMATCH']`; a mismatched composition `ACQUIRED`/`None`/3
records -> `REFUSED`/`EVIDENCE_REPOSITORY_COMMIT_MISMATCH`/0 records; a matched composition still
acquires. Import closure still exactly `{__future__, typing}`; all four seam signatures still
`['self']`; `schemas/` byte-unchanged, since D24-10 did not select the disclosure option that would
have amended the frozen Phase 21 package schema.

**ACQUIRE-02(b) remains PARTIAL and criterion 3 remains PARTIAL by inheritance from it alone.** That
clause's evaluator half — "a live implementation can later satisfy without changing orchestration
**or evaluators**" — has no consumer until Phase 25's EVALUATE-01. It is a sequencing limit, not a
defect, and is recorded as unverified rather than assumed.

**Revised arithmetic: 23 clauses = 21 COVERED + 2 PARTIAL + 0 UNCOVERED.** `tests_added` by this
audit remains 0; the five tests closing ACQUIRE-01(b) were written by D24-10's implementation, not
by the audit.
