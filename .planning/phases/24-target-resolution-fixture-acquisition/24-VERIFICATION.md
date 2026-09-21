---
phase: 24-target-resolution-fixture-acquisition
verified: 2026-09-21T00:00:00Z
verified_head: 114b3bfd21
status: passed
score: 11/11 must-haves verified
must_haves_total: 11
must_haves_verified: 11
must_haves_partial: 0
must_haves_failed: 0
requirements_total: 6
requirements_met: 6
requirements_met_as_ruled: 2
overrides_applied: 0
goal_achieved: true
goal_achieved_qualifier: >-
  Achieved. No control this phase claims was found absent, vacuous, or enforcing something other
  than the clause it is cited for. The one clause held open by the first pass -- "at the contracted
  SHA", once evidence crosses out of the seam that read it -- is now enforced by a governed stop at
  chain position 5 of ten, driven here against the shipped module rather than read. Five recorded
  open items remain, every one of them dispositioned before this verification began and none of
  them bearing on a must-have.
re_verification:
  previous_verification_head: ef864415fa
  previous_verification_commit: 0ff9df6cf7
  previous_status: human_needed
  previous_score: 10/11 verified, 1 PARTIAL, 0 FAILED
  gaps_closed:
    - >-
      ROADMAP criterion 3 / ACQUIRE-01(b) -- "at the contracted SHA" is now related to the
      contract past the composition boundary by EVIDENCE_REPOSITORY_COMMIT_MISMATCH (D24-10,
      implemented at bff1c4490b). PARTIAL -> VERIFIED.
  human_items_closed:
    - >-
      D24-09, verbatim "Keep as disclosure (Recommended)" -- the partial-acquisition-gap question.
      Ruling given 2026-09-21; the code was re-driven here and does what was ruled.
    - >-
      D24-10, verbatim "Governed stop (Recommended)" -- deferred item 9's disposition. Ruling
      given 2026-09-21 and implemented; driver, firing leg and fail-closed test all read here.
  gaps_remaining: []
  regressions: []
  regression_checks_run:
    - "tests/test_demo1a_evidence_acquisition.py -- 45 passed in 170.69s, exit 0 (re-measured here)"
    - "tests/test_demo1a_repository_evidence_provider.py -- 23 passed in 15.72s, exit 0 (re-measured here)"
    - "tests/test_demo1a_phase24_governance.py -- 14 passed (re-measured here, after this document was written)"
    - "schemas/ byte-unchanged since the first pass: git diff --quiet ef864415fa..HEAD -- schemas/ exits 0"
    - ".planning/REQUIREMENTS.md byte-unchanged since the first pass: exit 0"
    - "refs/heads/main c10105fd7f, unmoved; git status --porcelain | wc -l = 265, the phase baseline"
open_items:
  - id: deferred-3
    summary: "_git_text in tests/test_demo1a_readonly_proof.py still inherits its ambient environment."
    bearing: operational hazard in test helpers; no requirement clause depends on it
    disposition: open, developer-ruled "log it, don't fix it now" 2026-09-20
  - id: deferred-5
    summary: >-
      tests/test_lint_line_length_regression.py reads 1 failed / 7 passed; two of the three arrived
      carve-outs belong to plan 24-07's own blob.
    bearing: developer-ruled carried debt; not a requirement clause and not a phase failure
    disposition: open
  - id: deferred-6
    summary: >-
      acquired_controls reads as attempted-and-empty on a refusal. Re-measured here against
      D24-10's new refusal path: 17 in-scope controls report acquisition_attempted True with empty
      evidence_record_ids while state is REFUSED and the code is present.
    bearing: a contract question for Phase 25's readers; state and the code are both present
    disposition: open, unchanged in kind by D24-10
  - id: deferred-7
    summary: >-
      _no_fifth_allowlist_problems cannot fire on two of three import forms, and that arm has no
      leg. Confirmed by reading the predicate in the first pass; the module is byte-unchanged since.
    bearing: degrades one arm of TARGET-02's first half; the two load-bearing claims are unaffected
    disposition: open
  - id: deferred-8
    summary: >-
      test_the_declared_digest_field_is_never_read passes only because pyproject.toml sets an
      in-repo basetemp.
    bearing: ACQUIRE-03's platform-side declared-field proof is conditional; it fails closed
    disposition: open
deferred:
  - truth: >-
      ACQUIRE-02(b)'s evaluator half -- "a live implementation can later satisfy the seam without
      changing orchestration or evaluators" -- names a consumer that does not exist in this tree.
    addressed_in: "Phase 25"
    evidence: >-
      ROADMAP Phase 25 success criterion 1: "Collectors and evaluators run deterministically over
      the approved profile's controls, consuming evidence only through the provider seam Phase 24
      built." The clause becomes falsifiable there and cannot be falsified here.
observations:
  - id: OBS-1
    severity: info
    summary: >-
      src/hayes_verify/demo1a_evidence_acquisition.py:29 still reads "none of the nine codes below"
      after D24-10 made the chain ten. The substantive claim stays true over all ten -- measured
      here, no code names any of the four out-of-scope control ids or classes -- and the enforcing
      arm iterates ACQUISITION_REFUSAL_CODES itself, so no control is weakened. A stale count in
      prose, introduced by bff1c4490b, which updated the other two counts in the same file.
  - id: OBS-2
    severity: info
    summary: >-
      D24-10's surface post-dates both close audits. 24-SECURITY.md was written against c28b87abf2
      and 24-REVIEW.md against 965403f78a; the implementation landed at bff1c4490b. It carries no
      threat-register row because it had no PLAN -- it is a scoped, developer-authorised gap
      closure, the same shape as deferred item 4's fix at 84fe2c22cb. Its controls were read and
      driven by this verification instead.
  - id: OBS-3
    severity: info
    summary: >-
      Tracking is internally inconsistent at HEAD. ROADMAP.md marks Phase 24 [x] (written at
      7c604a34d5) while STATE.md's stopped_at, written in the same commit, says the phase is
      deliberately NOT Complete with two rulings outstanding, and its progress comment computes
      percent 50 from 4 of 8 phases. The rulings have since been given; STATE.md is stale. Not a
      phase-goal gap, and not this verifier's file to edit.
  - id: OBS-4
    severity: info
    summary: >-
      REQUIREMENTS.md's ACQUIRE-01 derivation cites only the seam-level proof
      (test_the_provider_reads_the_contracted_commit_and_not_the_working_tree) for "at the
      contracted SHA". It is not false, but it now understates what enforces the clause: the
      derivation predates D24-10. For the milestone documentation pass, alongside D24-08's two
      accepted wording drifts.
---

# Phase 24: Target Resolution & Fixture Acquisition — Verification Report

**Phase goal (ROADMAP.md § Phase 24):** A read-only resolver verifies a fixture repository's
declared identity against the contracted SHA at read time, and repository and platform evidence for
exactly the approved profile's evidence-source classes is acquired read-only, with provenance
recomputed rather than trusted and no network call possible.

**Verified:** 2026-09-21, against `HEAD` `114b3bfd21` on `planning/aa4-d8-milestone`.
**Status:** `passed`.
**Re-verification:** **Yes.** This report revises the first pass, committed at `0ff9df6cf7` against
`ef864415fa`, which read `human_needed` — 10 VERIFIED, 1 PARTIAL, 0 FAILED, held short of `passed`
by two developer rulings no agent could give. Both have since been given. The first pass's findings
are preserved below; what changed is stated in § 0.1 and nowhere else silently.

---

## 0. The verdict, as arithmetic

Eleven must-haves: the five ROADMAP Phase 24 success criteria and the six requirement bullets.

**11 = 11 VERIFIED + 0 PARTIAL + 0 FAILED.**

The single PARTIAL of the first pass — ROADMAP criterion 3's "at the contracted SHA" limb, which is
`24-VALIDATION.md`'s ACQUIRE-01(b) and `deferred-items.md` item 9 — is closed in code and was driven
here against the shipped module. Nothing that was VERIFIED regressed: the two `src/` files the
closure touched were re-tested in full, and every other `src/` file this phase ships is
byte-unchanged since the first pass.

Requirements: **6 of 6 met**, two of them **as ruled** rather than as worded (TARGET-02 under
D24-07, ACQUIRE-01 under D24-06; both wording drifts ruled accepted and not to be repaired by
D24-08). Verified against the ruling, not against the sentence — see § 3.1.

**This is a pass measured, not a pass granted.** It passes **with** five recorded open items
(deferred 3, 5, 6, 7, 8), one deferred clause (ACQUIRE-02(b)'s evaluator half, which becomes
falsifiable in Phase 25 and cannot be falsified here), and four informational observations recorded
in the frontmatter, one of which (OBS-1) this verification found for the first time. None of them
bears on a must-have; all are listed rather than folded away, so a reader can disagree with the
weighting on the evidence.

**What this verification did not accept as evidence.** No SUMMARY.md claim, no `24-VALIDATION.md`
verdict or addendum, no `24-SECURITY.md` closure, no `24-REVIEW.md` disposition, and no figure from
the re-verification brief was taken as settled. The two test files the closure touched were re-run
here and their own summary lines read from unpiped runs; every behavioural claim below was re-driven
against the shipped module in this session.

### Environment, first, because everything below depends on it

`hayes_verify.__file__` resolved to `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py`
and `sys.executable` to `C:\temp\standars\hayes-verify\.venv\Scripts\python.exe`. The sibling
worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` was **not** the module source
(T-1-28). Every probe and every test run in this report went through
`./.venv/Scripts/python.exe`; no unbound interpreter was used. No other test process was live when
the runs below were started (checked, and the two files were run **sequentially**, never
concurrently). `--basetemp` was never passed. No git ref was mutated and no destructive or
forbidden git verb was issued; `.git/logs/` was not touched.
`git status --porcelain | wc -l` read **265** — the phase baseline — at start and at end.
`refs/heads/main` is `c10105fd7f`, unmoved.

### 0.1 What changed since the first pass, `0ff9df6cf7`

Five commits separate `ef864415fa` from `114b3bfd21`. The whole diff is ten files: two `src/`
modules, two test files, and six planning documents. `schemas/` is **not** among them.

| Commit | What it is | Bearing on the verdict |
|---|---|---|
| `0ff9df6cf7` | The first verification report | The document this one revises |
| `7c604a34d5` | Phase 24 tracking by hand | ROADMAP/STATE; see OBS-3 |
| `d10132477b` | D24-09 and D24-10 recorded verbatim in `24-CONTEXT.md` | The two rulings, given |
| `bff1c4490b` | D24-10's governed stop | Closes the one PARTIAL |
| `114b3bfd21` | `deferred-items.md` item 9 closed, `24-VALIDATION.md` addendum, and the acquisition-gap docstring re-cited to D24-09 | Record and docstring catch up |

**The rulings are accepted as given, and were not re-ruled here.** `24-CONTEXT.md` § "Rulings given
at the Phase 24 close, 2026-09-21" records both as taken through the orchestrator's own
AskUserQuestion call in the main session, never relayed through a subagent, with the selections
quoted verbatim: **"Keep as disclosure (Recommended)"** (D24-09) and **"Governed stop
(Recommended)"** (D24-10). CLAUDE.md § Human checkpoints forbids recording a ruling that was not
given; § Never re-open a genuinely-performed checkpoint forbids un-recording one that was. This
verifier did neither. It verified only that the **code matches what was ruled**, which is the part
an agent may settle.

One wording note, recorded because it is the kind of thing that decays into a discrepancy later:
the acquisition module's docstring quotes D24-09 as *"Keep as disclosure"*, dropping the
`(Recommended)` suffix the developer's selection carried. `24-CONTEXT.md` holds the verbatim
string. The quotation is faithful to the substantive selection; it is simply not byte-verbatim, and
the verbatim record is the CONTEXT file.

---

## 1. The five ROADMAP success criteria

| # | Criterion | Verdict | Evidence that settles it |
|---|---|---|---|
| C1 | A read-only target resolver verifies at read time that a declared identity resolves to exactly the contracted SHA; a moved ref, short SHA, substituted repository or missing object is each a governed stop | ✓ VERIFIED (carried, module byte-unchanged) | `src/hayes_verify/demo1a_target_resolution.py:144-156` — `_TARGET_CHECKS` is five `(code, predicate)` pairs in the enforced order, and `TARGET_RESOLUTION_REFUSAL_CODES` is derived from it **by comprehension**, so the declared tuple cannot drift from the enforced chain (IN-01). Probed in the first pass: `len` is 5. `tests/test_demo1a_target_resolution.py:451` builds one driver per code in a single table, asserts each returns its own code, then asserts set equality with the declared tuple and pairwise distinctness. Four named failure modes drive at `:427` (moved ref), `:347` (short SHA, refused before any git call), `:389` (substituted), `:418` (missing object); the disclosed fifth code drives at `:380`. Five `..._is_load_bearing` legs at `:527 :547 :569 :599 :617`, chain leg at `:635`. **Regression check this pass:** `git diff --stat ef864415fa..HEAD` names only `demo1a_evidence_acquisition.py` and `demo1a_repository_evidence_provider.py` under `src/`, so this module and its tests are byte-unchanged since the first pass |
| C2 | The resolver uses its own verb allowlist, and a named check proves the three existing pinned allowlists stay byte-unchanged | ✓ VERIFIED (first half **as ruled** by D24-07; carried) | **Second half, re-run in the first pass rather than read:** `git --no-optional-locks diff --quiet b2abf6084a -- src/hayes_verify/aa4_git_object_provider.py src/hayes_verify/stream_git_object_provider.py src/hayes_verify/demo0_git_reader.py` exits **0**; `git merge-base --is-ancestor b2abf6084a HEAD` exits **0**. Wrapped as `tests/test_demo1a_target_allowlist_pins.py:186`, with a leg at `:195` that derives a planted revision mechanically and asserts the same helper discriminates. **First half, read under D24-07:** `hasattr(demo1a_target_resolution, "ALLOWED_GIT_VERBS")` is `False`; `TARGET_VERB_ALLOWLIST_SOURCE` is `hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS`. Enforced at `:294` (AST scan over the resolver's real source, plus a positive arm resolving that dotted path to the reader's own object with `is`) and `:280` (closure through the shared sanctioned-reader entry), legs at `:342` and `:321`, verb subset pinned at `:308`. See § 3.1 and § 7 item 7 |
| C3 | Repository evidence at the contracted SHA for exactly the two in-scope classes; platform evidence from authored fixtures behind a transport-agnostic seam; an import-closure check and the network block prove no network call is possible | ✓ **VERIFIED** (was PARTIAL) | Five limbs, all now VERIFIED. **At the contracted SHA — the limb that changed:** closed by D24-10 and driven here; § 2 is the whole measurement. **Two-class scope, both directions:** probed against the gate-loaded approved profile — 21 controls, 15 `EMS_REPOSITORY_EVIDENCE`, 2 `EMS_PLATFORM_EVIDENCE`, one each of four other classes (`EMS-CTRL-030/052/062/075`), exactly D24-06's figures; re-measured this pass, no code of the now **ten** names any of the four control ids or classes in either spelling. `tests/test_demo1a_evidence_acquisition.py:219` **derives** the out-of-scope set from the profile before asserting it against the literals, asserts `acquisition_attempted is False` for the four, and iterates `ACQUISITION_REFUSAL_CODES` itself for the no-new-code arm — which is why OBS-1's stale prose count weakens nothing. `:250` proves they resolve through the **existing** Phase 23 fallback over every member of both reason sets. **Read-only:** `tests/test_demo1a_repository_evidence_provider.py:419` takes a whole-tree digest before and after with `.git` included, and carries a non-vacuity arm. **Platform from authored fixtures:** `tests/test_demo1a_platform_evidence_provider.py:49` derives the expected control ids from the profile and asserts the two committed fixtures correspond to them. **No network:** `:267` (closure ∩ network-capable set empty), leg `:286`; `:299` (block installed, must fail not skip); `:315` (acquires under the block). The transport-agnostic clause's **evaluator** half is deferred to Phase 25 — see § 7 |
| C4 | Every evidence record carries provenance (source, method, time, digest) with the fixture source marker; digests are recomputed rather than trusted, and a package containing unmarked evidence is refused | ✓ VERIFIED (one conditional recorded) | **Structural, re-probed this pass:** `schemas/demo1a_assessment_package.schema.json` `$defs.evidence_record` — `additionalProperties: false`, six required members (`acquisition_method`, `content_sha256`, `evidence_record_id`, `evidence_source_class`, `recorded_at_utc`, `source`), `source` carrying `^fixture:[^ \t\r\n]+$`, so an unmarked record cannot validate. **Unchanged by D24-10, which is itself a must-check — see § 2.3.** **Behavioural, re-reproduced against the shipped orchestrator in the first pass:** a record whose `source` is `file:README.md` returns `REFUSED` / `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`. **Recomputation:** `tests/test_demo1a_repository_evidence_provider.py:238` asserts each record's digest equals an independent recomputation from the committed blob bytes, then hands the builder two different byte strings under one record id and asserts the digests differ and each equals its own input's hash. That proof is basetemp-independent. The platform-side declared-field proof at `tests/test_demo1a_platform_evidence_provider.py:167` is conditional on the in-repo basetemp (deferred item 8); it fails **closed**, so the coupling is fragility, not vacuity |
| C5 | A named test proves the credential sweep covers every new fixture directory and that recorded fixtures contain no credential or token material | ✓ VERIFIED (carried, files byte-unchanged) | `tests/test_demo1a_phase24_governance.py:408` imports the repository-wide sweep's **own** `_scanned_surface()` rather than reimplementing it, asserts the surface is non-empty, asserts each declared directory exists and holds at least one file, and pins the total. Pins verified against the tree: `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES` is `tests/fixtures/demo1a/target_repositories` and `tests/fixtures/demo1a/platform`; `PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT` is 3; the tree holds 1 and 2 files under those two directories. The leg at `:444` demonstrates the same check failing for a gitignored placement, and its third arm explicitly corrects the convenient-but-false reading ("no scanned path begins `generated/`"), which is false here because `generated/` holds tracked files. No-credential-material at `:525`, leg `:553`, helper-identity pin at `:584`; repository-wide sweep at `tests/test_aa4_suite_credential_sweep.py:351`. **Re-run this pass:** 14 passed (§ 6) |

---

## 2. The PARTIAL, closed — D24-10 driven rather than read

This was the first pass's one PARTIAL and `deferred-items.md` item 9: *"at the contracted SHA" is
proven at the seam and carried nowhere past the composition boundary.* The developer ruled it a
**governed stop** on 2026-09-21; the implementation landed at `bff1c4490b`. A verifier that accepted
the closure on the strength of the record would have verified nothing, so the whole of this section
is measurement.

### 2.1 The control exists, is at the position claimed, and is derived rather than declared

Probed against the shipped module through `./.venv/Scripts/python.exe`:

    declared codes n          : 10
    derived == declared       : True      (tuple comprehension over _ACQUISITION_CHECKS)
    distinct                  : 10
    chain position            : 5 of 10
    predicate at that position: _repository_commit_matches_the_contract
    codes naming COMMIT or SHA: ['EVIDENCE_REPOSITORY_COMMIT_MISMATCH']   (was [] )
    acquired classes          : ('EMS_REPOSITORY_EVIDENCE', 'EMS_PLATFORM_EVIDENCE')

IN-01 holds: `ACQUISITION_REFUSAL_CODES` is still a comprehension over the enforced chain, so the
declared tuple cannot drift from the walked one. The per-code reachability test
(`tests/test_demo1a_evidence_acquisition.py:1554`) asserts `len(_ACQUISITION_CODE_DRIVERS) ==
len(ACQUISITION_REFUSAL_CODES)` and set equality in both directions, so the tenth code cannot exist
without a driver that produces it.

### 2.2 It enforces the clause it is cited for, not a neighbouring one

The question that caught T-24-55 applied here: *does the named check enforce the clause?*

Four compositions driven through `acquire_repository_evidence` in this session, over the real
gate-loaded approved profile and stub seams whose only degradation is the one named:

| Composition | state / primary_reason | records | contracted / repository commit |
|---|---|---|---|
| Repository seam bound to another commit, returning valid records | `REFUSED` / `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` | 0 | `aaa…` / `bbb…` |
| Envelope naming no commit at all, carrying a record | `REFUSED` / `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` | 0 | `aaa…` / `None` |
| Envelope whose `commit_sha` is a non-string (`17`) | `REFUSED` / `EVIDENCE_REPOSITORY_COMMIT_MISMATCH` | 0 | `aaa…` / `None` |
| The matched control: both seams naming the contracted commit | `ACQUIRED` / `None` | 1 | `aaa…` / `aaa…` |

The predicate itself, called directly over eight states, answers
`[True, False, False, False, False, False, False]` for (equal), (unequal), (empty state), (contract
only), (seam only), (empty-string seam commit), (`None` contract) — fail-closed on every shape it
cannot compare, which is the property that stops it leaning on an earlier position having refused.

**The two sides of the comparison are the right two, read from source rather than assumed.** The
contract side is `target_result["commit_sha"]`, which in the composed suite is
`contract["repository"]["commit_sha"]` — the contracted SHA, after
`demo1a_target_resolution`'s own five-code chain has refused a short SHA, a moved ref, a substituted
repository and a missing object. The seam side is `RepositoryEvidenceSource.__call__`'s reported
`self._commit_sha` — **the same attribute** passed to `walk_blobs`, so the member cannot report one
commit while the reads were addressed by another without changing the single value that does both.

**And the member tracks the binding rather than restating a constant.**
`test_the_repository_envelope_reports_the_commit_it_read` builds one fixture repository and reads it
twice: bound to head, the envelope reports head, no missing paths, one record per declared path;
bound to root, it reports root, and its records and `missing_paths` are derived from an
**independent** `walk_blobs` of the root commit, with an explicit non-vacuity assertion that the
root commit carries at least one declared path. `test_the_envelope_reports_its_commit_on_the_read_failure_path`
covers the classified-failure envelope — an absent object and an abbreviated name — where the member
matters most, since an envelope with no records is exactly where a reader most needs to know which
commit produced nothing.

**The driver degrades nothing, which is the strongest shape available here.**
`_drive_repository_commit_mismatch` composes four **real** capability holders and changes one wiring
choice: the repository seam binds to the fixture repository's root commit while the target contract
names its head. The driving test then asserts, in its third arm, that the records the seam returned
are genuine — `fixture:`-marked and valid against the frozen `$defs/evidence_record` — so the
refusal is demonstrably about the commit and not about emptiness or malformation. Its fourth arm
runs the identical composition with both seams matched and asserts it acquires. The firing leg
(`test_the_evidence_repository_commit_mismatch_check_is_load_bearing`) neutralises the predicate and
asserts the follow-on is `ACQUIRED` with `reasons == ()` — the measured pre-closure behaviour,
reproduced by removing the one thing that changed.

### 2.3 The frozen contract was not quietly amended

D24-10 explicitly did **not** authorise the disclosure option, which would have carried the commit
inside `evidence_record`. Checked three ways rather than asserted:

- `git --no-optional-locks diff --quiet ef864415fa..HEAD -- schemas/` exits **0**.
- `git log -1 -- schemas/demo1a_assessment_package.schema.json` is `903fb06078`, a **Phase 21**
  commit. Nothing in Phase 24 has touched it.
- Re-probed from the file: `$defs.evidence_record` still carries exactly six properties, all six
  required, `additionalProperties: false`, and **no commit member** (`content_sha256` is a content
  digest, not an object name).

The binding is therefore visible on the **result dict** (`contracted_commit`, `repository_commit`,
neither emptied on refusal) and nowhere in a record. That is exactly the ruled disposition, and its
consequence is stated rather than hidden: a Phase 25 evaluator handed a bare `evidence_record` still
cannot re-derive which commit produced it. What has changed is that such a record can no longer be
produced by a mismatched composition at all — the acquisition stops first. A later plan wanting the
commit in the record needs its own developer ruling.

### 2.4 The two changed expectations — neither weakens a control

Inserting a position mid-chain moved two pre-existing expectations. Both were read in full, and the
shared leg body they run through was read too.

`_assert_check_is_load_bearing` (`tests/test_demo1a_evidence_acquisition.py:1600`) asserts, for
every leg: the `(code, predicate_name)` pair is a real member of `_ACQUISITION_CHECKS`; the driver
refuses with that code and the code's recorded answer is `False`; then, with the predicate
neutralised, the code's answer flips to `True`, and `reasons` equals **exactly** the named follow-on
(or `()`).

1. **`test_the_evidence_repository_provider_unavailable_check_is_load_bearing`** — follow-on moved
   from `ACQUIRED`/`None` to `REFUSED`/`EVIDENCE_REPOSITORY_COMMIT_MISMATCH`. The leg's own
   statement is untouched: position 3's code still disappears from `reasons` and its answer still
   flips, so the position is still proven load-bearing **for its own code**. What changed is the
   consequence of removing it, and it changed in the safe direction — a seam that never answered
   also reports no commit, and position 5 is fail-closed, so silent success is no longer reachable
   by deleting position 3 alone. `reasons` is pinned to the exact single follow-on code, so the leg
   still cannot pass because some unrelated failure moved the result. Strengthening, not weakening.
2. **`_drive_target_not_resolved`** — its stub target used to name `"0" * 40`. That was harmless
   while nothing compared the two commits and is a second degradation now, so the stub reads the
   composition's own contracted commit before replacing the seam. The driver still degrades exactly
   one thing (the refusal member), which is what a per-code driver must do. Strengthening.

A third adaptation is worth naming because it is easy to misread as a loosening:
`test_the_missing_path_disclosure_is_load_bearing` now runs its three acquisitions over **one**
composition instead of three. With `contracted_commit` on the result and fixture commits built at
test time, three builds could never produce equal reports, and its final assertion (`after ==
no_gap`, the defect stated as an equality) would have passed for a reason unrelated to the gap. One
composition restores the assertion's meaning.

### 2.5 The renumbered docstrings

Thirteen "chain position N" citations moved. All were audited against the enforced chain, not
sampled: positions 1–10 in both the driving tests and the legs now name the code that actually sits
at that index (`target_not_resolved` 1, `profile_unusable` 2, `repository_provider_unavailable` 3,
`platform_provider_unavailable` 4, `repository_commit_mismatch` 5, `nothing_acquired` 6,
`record_not_fixture_marked` 7, `record_malformed` 8, `record_class_out_of_scope` 9,
`record_id_not_unique` 10), and the four citations inside `src/` agree. Three of these were wrong
before the renumbering, as the closure reported; they are right now. No test pins these numbers, so
they are prose — but prose that now matches the code.

---

## 3. The six requirements

| Requirement | Verdict | Evidence that settles it |
|---|---|---|
| **TARGET-01** | ✓ MET | C1. Five codes, five drivers each returning a distinct code, per-code reachability by set equality, five load-bearing legs plus a chain leg. The registry pins the identity ref, which is what makes `TARGET_REF_MOVED` a real condition with a real driver rather than the unreachable code `24-RESEARCH.md` § Pitfall 1 predicted |
| **TARGET-02** | ✓ MET **AS RULED** (D24-07) | C2. Byte-unchanged half re-run in the first pass: exit `0`. Ruled half: no `ALLOWED_GIT_VERBS` anywhere in the resolver, subprocess reached only through the four-verb reader. See § 3.1 for the drift and § 7 item 7 for the one degraded arm |
| **ACQUIRE-01** | ✓ MET **AS RULED** (D24-06); **clause (b) now COVERED** | C3 and § 2. "At the contracted SHA" is enforced past the composition boundary as of `bff1c4490b`. The two-class scope is proven in **both** directions, and the class boundary is enforced by the orchestrator rather than resting on provider good behaviour — reproduced in the first pass: a record classed `EMS_HUMAN_ATTESTATION` returns `REFUSED` / `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE`. `24-VALIDATION.md`'s addendum moves this clause PARTIAL → COVERED and this verification agrees, having driven it rather than read the addendum |
| **ACQUIRE-02** | ✓ MET; clause (b)'s evaluator half deferred to Phase 25 | C3 and § 3.2, which is the check this verification scrutinised hardest. The orchestration half **is** enforced — `tests/test_demo1a_evidence_acquisition.py:462` (the orchestrator imports none of its providers, leg at `:475`) and `:493` (every declared seam's `__call__` takes only `self`, the control that stops an injected `Path`-typed seam smuggling filesystem capability past an import-closure check) |
| **ACQUIRE-03** | ✓ MET (conditional recorded) | C4. Reproduced against the shipped orchestrator: unmarked `source` → `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`; a `list`-valued `evidence_record_id` → `EVIDENCE_RECORD_MALFORMED` with **no raise**. Ten codes derived from `_ACQUISITION_CHECKS` by comprehension (re-probed: `len` 10, was 9), per-code reachability at `tests/test_demo1a_evidence_acquisition.py:1554`, ten legs, chain leg at `:1875` |
| **ACQUIRE-04** | ✓ MET | C5. The requirement asks for a **test**, not an argument, and plan 24-08 wrote one rather than resting on "coverage follows from placement" |

### 3.1 The two wording drifts — verified against the ruling, not the sentence

`REQUIREMENTS.md`'s TARGET-02 bullet says the resolver "uses its own verb allowlist". **D24-07 ruled
the opposite reading** (verbatim developer selection: *"Confirm the reuse reading"*, 2026-09-20):
the resolver declares none and reaches subprocess only through the four-verb reader.
`REQUIREMENTS.md`'s ACQUIRE-01 bullet says "exactly the evidence-source classes the approved profile
names"; **D24-06 bounded acquisition to two of six** (verbatim: *"Out of scope — record as your
ruling"*). **D24-08 ruled both drifts accepted and not to be repaired** (verbatim: *"Leave it,
record the drift"*).

This verification checked the **ruled** behaviour and found it enforced in both cases. Neither drift
is reported as a gap, and no document was edited to close one. `REQUIREMENTS.md` is byte-unchanged
since the first pass (`git diff --quiet` exit `0`).

**Two observations carried forward rather than raised as new.** ROADMAP criterion 3 was reworded in
the commit that ruled D24-06, but **criterion 2 was not reworded when D24-07 ruled the reuse
reading**, so a reader of `ROADMAP.md` alone meets criterion 2's literal claim with no pointer to
D24-07; `24-VALIDATION.md:118` already recorded this as an observation and not a defect, and
`24-CONTEXT.md:220-221` addresses it to the next milestone-level documentation pass. Added to that
list this pass: OBS-4, ACQUIRE-01's derivation now understates what enforces "at the contracted
SHA".

### 3.2 T-24-55 — the check that was cleared three times by the weaker question

Carried from the first pass, where it was read in full rather than resolved. The file is
byte-unchanged since, so this is a carried finding and not a re-measurement.

`test_both_platform_no_network_proofs_state_a_joint_claim_and_name_their_gaps`
(`tests/test_demo1a_platform_evidence_provider.py:447`) **does enforce the clause it is cited for**,
and the clause is the ban on presenting either no-network proof as alone establishing the joint
conclusion. Four arms, each checked:

1. The governed docstring set is **derived**, not hand-listed — every docstring the provider module
   carries and every docstring the test module carries, read from `__doc__` objects and never from
   file text (`:401-421`), restricted by `__module__` equality so an imported name never
   contributes. A comment can therefore never satisfy it. It first asserts at least two governed
   docstrings state the conclusion at all, so arm 1 cannot pass near-vacuously (`:482`).
2. Each control's own channel limitation is pinned by exact phrase (`:366-374`), so deleting the
   sentence that makes the pair's claim joint turns the gate red.
3. The other half named in the import-closure docstring is resolved through `globals()` to a real
   callable (`:509`) — a stronger question than whether the name appears in the file's text.
4. The delegation is measured, not assumed: the network-block docstring hands the subprocess channel
   to the import-closure proof, so the gate re-runs the closure and asserts `subprocess` is not in
   it (`:516-522`).

Its leg (`:525`) drives both reporting functions over throwaway objects while the same functions run
over the real docstrings on the same call and report nothing — one function, two inputs, opposite
answers — and joins every planted sentence from fragments at call time so this file's own source
never carries the overclaiming wording contiguously. The gate also states its own limit in its
docstring (`:471-476`): it reads declared wording, and an overclaim in wholly different words is
outside it. That disclosure is correct and is repeated here rather than dropped.

---

## 4. The threat-model rule — full audit, carried

CLAUDE.md's central rule was audited in the first pass over **every** row in all eight plans,
parsing the **last** `<threat_model>` block per file (a first-match parse reads a verify one-liner's
literal tag instead) and scanning only inside that block, so no row can satisfy itself from the
plan's prose. No `*-PLAN.md` has changed since (`git diff --stat` names none), so the audit stands
as measured.

| Measurement | Figure |
|---|---|
| Rows, across `24-01`..`24-08` | **115** (12, 12, 16, 16, 13, 16, 16, 14) |
| Disposition `mitigate` | 108 |
| Disposition `accept` | 7 — each carrying a rationale |
| Cited `test_*` names resolving to **no** `def` anywhere under `tests/` or `src/` | **0** |
| `mitigate` rows naming neither a resolvable test nor a runnable command nor a schema constraint | **0** |

The def index was built with `ast` over every `*.py` under `tests/` and `src/`; test **file** names
and truncated glob stems were excluded before judging, since neither is a check name.

Twenty-one `mitigate` rows close on a **specific command a reader can run** rather than on a
standing regression gate — porcelain-count assertions, `git diff --quiet <rev> -- <paths>` exiting
`0`, `git diff --numstat` deleted-column assertions, `grep -c ... = 0`, and
`find tests/fixtures -name '.git' -maxdepth 6` printing nothing. CLAUDE.md permits this explicitly.
The reader should know what that means: none of them fails on a future run; they were criteria at
their task's boundary. Three were re-run in the first pass and two again in this one — the
three-path byte-unchanged pin and its ancestor guard (exit `0` each) and the porcelain count
(**265**).

**One row's PLAN cell is still non-compliant as written, and that is on the record rather than
closed over.** T-24-113's cell describes a shape ("Task 3 requires the helper to use a fixed verb
literal with an allowlist-rebuilt environment") and names no check — exactly the form CLAUDE.md
forbids. The remediation is real and was read in the first pass:
`test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection`
(`tests/test_demo1a_phase24_governance.py:601`) has three arms, one per mechanism the row names — it
drives three flag-shaped probe paths and requires each to be refused before argv; it plants
`GIT_DIR` and `GIT_WORK_TREE` into the real environment and asserts neither survives into the
rebuilt child environment and that nothing outside the allowlist plus three forced names does
either; and it reads the helper's own source through `inspect.getsource` to prove the verb is still
a fixed literal and the helper still takes exactly one parameter. **The PLAN.md cell was never
amended.** `24-SECURITY.md:141` and `:350` already record this in the same terms. A reader auditing
the PLAN files alone would conclude T-24-113 is open; it is closed on the code, not on the plan.

**New this pass, and recorded as OBS-2 rather than as a gap:** D24-10's implementation has no
threat-register row, because it had no PLAN — it is a scoped, developer-authorised gap closure, the
same shape as deferred item 4's parser fix at `84fe2c22cb`. Both close audits predate it
(`24-SECURITY.md` at `c28b87abf2`, `24-REVIEW.md` at `965403f78a`). CLAUDE.md's rule binds plans, so
no rule is broken; what follows from it is that this surface has been read and driven by exactly one
adversarial pass — this one — rather than by three. § 2 is that reading, set out at the length that
fact warrants.

---

## 5. The review's three Criticals, and the ruling that closed CR-01's open question

Re-reproduced in the first pass against the shipped orchestrator with stub seams, no git, no network
and no writes; the two D24-09 arms were re-driven **again** in this pass, because D24-09 is a ruling
that the existing behaviour is correct, and a ruling confirming behaviour is worthless if the
behaviour is not the behaviour.

| ID | Claim | Measured | Verdict |
|---|---|---|---|
| CR-01 | The repository seam's acquisition-gap signal is discarded by the orchestrator | Partial gap → `ACQUIRED` with `missing_paths` surfaced. Refused path → the same `missing_paths` still present. The disclosure survives on **both** paths | CLOSED, as a disclosure — **now the ruled disposition** |
| CR-02 | An acquisition that returned no evidence at all is reported `ACQUIRED` | Both seams clean and empty → `REFUSED` / `EVIDENCE_NOTHING_ACQUIRED` (now chain position 6) | CLOSED |
| CR-03 | A `TypeError` escapes the pure orchestrator on a malformed record identifier | A `list`-valued `evidence_record_id` → `REFUSED` / `EVIDENCE_RECORD_MALFORMED`, **no raise** | CLOSED |

**D24-09, verified as ruled.** The ruling was *"Keep as disclosure (Recommended)"* — current
behaviour is correct and stands; no new chain position for the partial case. Driven here over the
gate-loaded approved profile:

| Composition | state / primary_reason | `missing_paths` on the result |
|---|---|---|
| PARTIAL gap — one record read, one declared path absent | `ACQUIRED` / `None` | `('docs/absent.md',)` |
| WHOLE gap — both seams clean, no record at all | `REFUSED` / `EVIDENCE_NOTHING_ACQUIRED` | `('docs/absent.md', 'docs/also-absent.md')` |

So the ruled disclosure is what the code does, the whole-gap stop is intact, and the disclosure
survives the refusal rather than being emptied by it. `_ACQUISITION_CHECKS` gained no partial-gap
position — the chain's tenth code is D24-10's, not a second one smuggled in beside it.

The shipped docstring was also brought into line at `114b3bfd21`: the paragraph that formerly read
*"a developer ruling this module may not take on its own… the honest record of a ruling not given is
this sentence"* now cites D24-09 by id, date and selection, and points at `24-CONTEXT.md`. The
previous text was accurate when written and is now superseded, which is the correct treatment — the
record was extended, not rewritten.

---

## 6. Behavioural spot-checks and the document sweep

The `tests/test_demo1a_*.py` glob was **not** re-run: it takes roughly 35 minutes, and the brief's
phase-close figure is not this verifier's to relay as its own. What was re-run here, one file at a
time, with no other test process live, no `--basetemp`, and each summary line read from an **unpiped**
run rather than from a piped exit code:

| Check | Command | Result |
|---|---|---|
| The orchestrator, including all ten chain positions, both D24-10 tests and every leg | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_evidence_acquisition.py` | **45 passed** in 170.69s, exit `0` |
| The repository seam, including both new envelope-commit tests | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_repository_evidence_provider.py` | **23 passed** in 15.72s, exit `0` |
| Phase 24 document sweep and ACQUIRE-04 fixture coverage, run **after** this document was written | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase24_governance.py` | **14 passed** (§ 9) |
| Declared code tuple, derivation, position and predicate | probe over the shipped module | 10 codes, derived == declared, mismatch at position 5, `_repository_commit_matches_the_contract` |
| D24-09 both arms; D24-10 four compositions; the predicate over eight states | probes over the shipped orchestrator | § 2.2 and § 5 |
| Frozen package schema untouched | `git diff --quiet ef864415fa..HEAD -- schemas/`; `git log -1 -- schemas/demo1a_assessment_package.schema.json` | exit `0`; last touched at `903fb06078`, a Phase 21 commit |
| `REQUIREMENTS.md` untouched | `git diff --quiet ef864415fa..HEAD -- .planning/REQUIREMENTS.md` | exit `0` |
| Worktree untouched | `git status --porcelain \| wc -l` | **265**, at start and at end |
| Main unmoved | `git rev-parse refs/heads/main` | `c10105fd7f` |
| Approved profile split | probe through the Phase 23 gate | 21 controls: 15 / 2 in scope, 4 out (`EMS-CTRL-030/052/062/075`); no code of the ten names any of them |

Carried from the first pass and not re-run: the TARGET-02 byte-unchanged pin and its ancestor guard
(exit `0` each), and the `ast` resolution of the cited check names in `REQUIREMENTS.md`'s six
derivations (**34 of 34** real check names resolve to top-level `def`s; the 4 non-resolving tokens
are three test **file** names and one truncated glob stem). Both surfaces are byte-unchanged.

---

## 7. Open items, weighed rather than rediscovered

All were recorded in the phase's own documents before either verification began. None is reported
here as a new finding; each is weighed for what it does to a must-have.

| Item | Bearing on a must-have | Verdict |
|---|---|---|
| **9** — "at the contracted SHA" stops at the composition boundary | was ACQUIRE-01(b) / criterion 3 → PARTIAL | **CLOSED.** Ruled a governed stop (D24-10) and implemented; driven here in § 2. The item's own file records the closure, and its original finding is preserved unedited above it — the right treatment |
| **3** — a throwaway git helper can reach this repository's refs; `_git_text` still inherits its ambient environment | None. No requirement clause depends on it | Open. The highest operational risk in the phase's record, and a test-helper hazard rather than a mitigation any row cites. `_throwaway_git` was hardened by item 4's fix; `_git_text` was not, and the item's own disposition says so |
| **5** — the line-length gate reads 1 failed / 7 passed; two of three arrived carve-outs are plan 24-07's own | None | **Developer-ruled carried debt. Not a phase failure, and not reported as one.** Not re-run here: it is a known-red gate whose redness is the ruling |
| **6** — `acquired_controls` reads as attempted-and-empty on a refusal | None here; a contract question for Phase 25's readers | Open, and **re-measured against D24-10's new refusal path**: a mismatch refusal reports 17 in-scope controls with `acquisition_attempted: True` and `evidence_record_ids: ()`, while `state` is `REFUSED` and the code is present. Unchanged in kind — one more refusal path exhibits the same shape, and a reader who checks `state` first is still not misled |
| **7** — `_no_fifth_allowlist_problems` cannot fire on two of three import forms, and that arm has no leg | Degrades **one arm** of TARGET-02's first half | Open. Confirmed in the first pass by reading the predicate: the `ast.Import` arm tests only the first dotted segment and the `ImportFrom` arm only the last, so `import hayes_verify.demo0_git_reader` and `from hayes_verify import demo0_git_reader` both escape it. TARGET-02 stays MET because its two load-bearing claims are carried by the other two checks, each with its own firing leg |
| **8** — ACQUIRE-03's platform-side declared-field proof depends on an in-repo `--basetemp` | ACQUIRE-03 conditional | Open. The repository-side recomputation proof at `:238` is basetemp-independent and carries the requirement's substance; the conditional half fails **closed** |
| **ACQUIRE-02(b), evaluator half** | ACQUIRE-02 / criterion 3 — deferred, not partial | "Without changing orchestration **or evaluators**" names a consumer that does not exist in this tree until Phase 25, so no Phase 24 check can fail on it. Recorded in the frontmatter's `deferred` block against Phase 25's EVALUATE-01. The orchestration half **is** enforced, by the no-provider-import test and its leg and by the zero-argument seam signature test |

**A stated difference of accounting, so it is not mistaken for a disagreement of fact.**
`24-VALIDATION.md`'s addendum keeps ROADMAP criterion 3 at PARTIAL "by inheritance" from
ACQUIRE-02(b)'s evaluator half. This report marks criterion 3 VERIFIED and carries that half as a
**deferred** item instead. The underlying facts are identical and neither document claims an
evaluator was checked; what differs is whether a clause that cannot be falsified until a later phase
reduces this phase's criterion. This verifier's rule — applied in the first pass too, where the same
half was held not to reduce criterion 3 below its own limb — is that it does not, provided it is
named, tracked, and assigned to the phase that makes it falsifiable. All three conditions hold.

---

## 8. Requirements coverage

| Requirement | Source plans | Status | Evidence |
|---|---|---|---|
| TARGET-01 | 24-03, 24-05 | ✓ SATISFIED | § 1 C1, § 3 |
| TARGET-02 | 24-01, 24-05 | ✓ SATISFIED (as ruled) | § 1 C2, § 3.1 |
| ACQUIRE-01 | 24-06, 24-07, 24-08 | ✓ SATISFIED (as ruled; clause (b) now covered) | § 1 C3, § 2 |
| ACQUIRE-02 | 24-04, 24-07 | ✓ SATISFIED (evaluator half deferred to Phase 25) | § 1 C3, § 3.2 |
| ACQUIRE-03 | 24-06, 24-07, 24-08 | ✓ SATISFIED (conditional recorded) | § 1 C4 |
| ACQUIRE-04 | 24-02, 24-08 | ✓ SATISFIED | § 1 C5 |

No requirement mapped to Phase 24 in `REQUIREMENTS.md` is unclaimed by a plan; there are no orphans.
All six boxes are ticked by hand, each with a written derivation, and every derivation's cited names
were re-resolved in the first pass (34 of 34). `REQUIREMENTS.md` is byte-unchanged since, so the
digest it sits in was not staled by this verification.

---

## 9. Human verification required

**None.** The first pass carried two items; both were rulings, and both have been given:

| First-pass item | Ruling | Status |
|---|---|---|
| Should a PARTIAL acquisition gap be a governed stop rather than a disclosure? | **D24-09**, *"Keep as disclosure (Recommended)"*, 2026-09-21 | Given, and the code does what was ruled — § 5 |
| What is deferred item 9's disposition — governed stop, disclosure, or accepted caller obligation? | **D24-10**, *"Governed stop (Recommended)"*, 2026-09-21 | Given, implemented at `bff1c4490b`, driven here — § 2 |

No new item requiring a human was found. The remaining open items are recorded **and
dispositioned**: item 3 and item 5 by developer ruling, items 6, 7 and 8 as logged-not-fixed with
named remedies, and ACQUIRE-02(b)'s evaluator half as a sequencing limit assigned to Phase 25.
Withholding a pass for an item already dispositioned would be manufacturing a gate, not finding one.

This report's own text was swept by `tests/test_demo1a_phase24_governance.py` after it was written
and before it was committed: **14 passed**, including the unbound-interpreter detector, the bare
runner detector and the raw-byte check (no CR, NUL, U+2028 or U+2029 in any `24-*.md`).

---

## 10. Gaps summary

**There are no gaps.** Nothing this phase claims to enforce was found unenforced; nothing named was
found absent; no cited check was found asserting something other than the clause it was cited for.
The one clause that was genuinely open at the first pass — "at the contracted SHA", once evidence
leaves the seam that read it — is now a governed stop at chain position 5 of ten, with a driver that
degrades nothing, a firing leg, a fail-closed predicate test, and a seam-side member proven to track
the binding rather than restate a constant. Each of those was driven in this session rather than
read from a report.

The reason that clause mattered is worth restating now that it is closed, because it is the sentence
Phase 25 inherits: an evaluator reading an `evidence_record` still cannot tell which commit produced
it — D24-10 deliberately did not amend the frozen Phase 21 schema — but a record acquired at a
commit nobody contracted for can no longer be produced at all, because the acquisition stops before
any record is returned. The invariant moved from caller discipline to a check, which is the move
CLAUDE.md § Threat models exists to require.

What the phase passes **with**, stated once so neither half is lost: five open items (deferred 3, 5,
6, 7, 8), one deferred clause (ACQUIRE-02(b)'s evaluator half, falsifiable in Phase 25), one PLAN
cell still non-compliant as written but closed on the code (T-24-113), and four informational
observations (OBS-1 a stale prose count introduced by the closure itself; OBS-2 the closure's
surface post-dating both close audits; OBS-3 STATE.md now stale against ROADMAP.md; OBS-4
ACQUIRE-01's derivation understating what enforces it). OBS-3 is the one the orchestrator must act
on before Phase 25: the rulings have been given, so STATE.md's "NOT Complete, two rulings
outstanding" and its 4-of-8 progress comment no longer describe the tree.

---

_Re-verified 2026-09-21 against `114b3bfd21`, revising the first pass committed at `0ff9df6cf7`
against `ef864415fa`. 0 source files, 0 test files and 0 other phase documents were modified by this
verification; 0 tests were added; 3 test files were run, sequentially._
_Verifier: Claude (gsd-verifier), adversarial goal-backward._
