---
phase: 24-target-resolution-fixture-acquisition
verified: 2026-09-21T00:00:00Z
verified_head: ef864415fa
status: human_needed
score: 10/11 must-haves verified; 1 PARTIAL (ROADMAP criterion 3)
must_haves_total: 11
must_haves_verified: 10
must_haves_partial: 1
must_haves_failed: 0
requirements_total: 6
requirements_met: 6
requirements_met_as_ruled: 2
re_verification: false
goal_achieved: true
goal_achieved_qualifier: >-
  Achieved with recorded open items. No control this phase claims was found absent, vacuous, or
  enforcing something other than the clause it is cited for. One clause ("at the contracted SHA")
  is enforced at the seam and not across the composition boundary; its disposition is a developer
  ruling that has not been given.
open_items:
  - id: deferred-9
    summary: >-
      "At the contracted SHA" is proven at the repository seam and carried nowhere past the
      composition boundary. Reproduced independently by this verification against the shipped
      orchestrator.
    bearing: ACQUIRE-01(b) / ROADMAP criterion 3 -- PARTIAL
    disposition: developer ruling, not given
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
    summary: "acquired_controls reads as attempted-and-empty on a refusal."
    bearing: a contract question for Phase 25's readers; state and the code are both present
    disposition: open
  - id: deferred-7
    summary: >-
      _no_fifth_allowlist_problems cannot fire on two of three import forms, and that arm has no
      leg. Confirmed by reading the predicate.
    bearing: degrades one arm of TARGET-02's first half; the two load-bearing claims are unaffected
    disposition: open
  - id: deferred-8
    summary: >-
      test_the_declared_digest_field_is_never_read passes only because pyproject.toml sets an
      in-repo basetemp.
    bearing: ACQUIRE-03's platform-side declared-field proof is conditional; it fails closed
    disposition: open
  - id: acquire-02-evaluator-half
    summary: >-
      "without changing ... evaluators" names a consumer that does not exist until Phase 25, so no
      Phase 24 check can fail on it.
    bearing: ACQUIRE-02(b) -- PARTIAL
    disposition: sequencing limit; becomes falsifiable in Phase 25
human_verification:
  - test: >-
      Rule whether a PARTIAL acquisition gap -- some declared evidence paths absent at the
      contracted commit, others read -- should be a governed stop rather than the disclosure it is
      today.
    expected: >-
      A recorded developer ruling. Today the whole-gap case stops (EVIDENCE_NOTHING_ACQUIRED,
      reproduced below) and the partial gap discloses through missing_paths and resolves ACQUIRED
      (also reproduced below).
    why_human: >-
      It decides what the transaction refuses. 24-REVIEW.md records it under "A ruling NOT given";
      neither an executor, an orchestrator nor a verifier may take it. CLAUDE.md forbids recording
      a ruling that was not given.
  - test: >-
      Rule the disposition of deferred item 9 -- whether the contract-to-seam commit binding is a
      governed stop (a tenth chain position), a disclosure (carry the commit in the result and in
      evidence_record, which touches the frozen Phase 21 package schema), or an accepted caller
      obligation stated in the orchestrator's docstring and asserted by a named test.
    expected: >-
      A recorded developer ruling, and then a driver and a firing leg in the shape the other nine
      chain positions already use.
    why_human: >-
      Same class as the row above: it decides what the transaction refuses, and it may touch a
      frozen contract. deferred-items.md records all three candidate dispositions and states that
      none is an agent's to choose.
---

# Phase 24: Target Resolution & Fixture Acquisition — Verification Report

**Phase goal (ROADMAP.md:1279-1282):** A read-only resolver verifies a fixture repository's declared
identity against the contracted SHA at read time, and repository and platform evidence for exactly
the approved profile's evidence-source classes is acquired read-only, with provenance recomputed
rather than trusted and no network call possible.

**Verified:** 2026-09-21, against `HEAD` `ef864415fa` on `planning/aa4-d8-milestone`.
**Status:** `human_needed` — every automated must-have resolves; what remains is two rulings only
the developer may give.
**Re-verification:** No. No prior `24-VERIFICATION.md` existed; this is the initial report.

---

## 0. The verdict, as arithmetic

Eleven must-haves: the five ROADMAP Phase 24 success criteria and the six requirement bullets.

**11 = 10 VERIFIED + 1 PARTIAL + 0 FAILED.**

Requirements: **6 of 6 met**, two of them **as ruled** rather than as worded (TARGET-02 under
D24-07, ACQUIRE-01 under D24-06; both wording drifts ruled accepted and not to be repaired by
D24-08). Verified against the ruling, not against the sentence — see § 3.

**The phase goal is achieved, with recorded open items.** That is the whole claim, stated once so
neither half is lost: no control this phase claims was found absent, vacuous, or enforcing something
other than the clause it is cited for; and one clause of the goal sentence — "at the contracted
SHA", once evidence crosses out of the seam that read it — is carried by caller discipline rather
than by a check. Six items are open, all six already recorded in the phase's own documents before
this verification began, and two rulings have not been given.

**What this verification did not accept as evidence.** No SUMMARY.md claim, no
`24-VALIDATION.md` verdict, no `24-SECURITY.md` closure and no `24-REVIEW.md` disposition was taken
as settled. Every figure below was re-measured in this session, and every cited check was resolved
and then **read**, because this phase has twice been bitten by the weaker question. T-24-113 passed
a scripted audit whose heuristic accepted any cell mentioning a task number; T-24-55 was cleared by
three passes that asked whether the named test existed rather than whether it enforced the clause it
was cited for.

### Environment, first, because everything below depends on it

`hayes_verify.__file__` resolved to
`C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` and `sys.executable` to
`C:\temp\standars\hayes-verify\.venv\Scripts\python.exe`. The sibling worktree at
`C:\temp\standars\hayes-aa4-runtime-promotion\src` was **not** the module source (T-1-28). Every
probe in this report ran through `./.venv/Scripts/python.exe`; no unbound interpreter was used.
No other test process was live when the one test invocation below was started (checked). `--basetemp`
was never passed. No git ref was mutated; no destructive git command was issued.
`git status --porcelain | wc -l` read **265** — the phase baseline — at start and at end.
`refs/heads/main` is `c10105fd7f`, unmoved.

---

## 1. The five ROADMAP success criteria

| # | Criterion | Verdict | Evidence that settles it |
|---|---|---|---|
| C1 | A read-only target resolver verifies at read time that a declared identity resolves to exactly the contracted SHA; a moved ref, short SHA, substituted repository or missing object is each a governed stop | ✓ VERIFIED | `src/hayes_verify/demo1a_target_resolution.py:144-156` — `_TARGET_CHECKS` is five `(code, predicate)` pairs in the enforced order, and `TARGET_RESOLUTION_REFUSAL_CODES` is derived from it **by comprehension**, so the declared tuple cannot drift from the enforced chain (IN-01). Probed: `len` is 5. `tests/test_demo1a_target_resolution.py:451` builds one driver per code in a single table, asserts each returns its own code, then asserts set equality with the declared tuple and pairwise distinctness — so a code no driver can produce fails. Four named failure modes drive at `:427` (moved ref), `:347` (short SHA, refused before any git call), `:389` (substituted), `:418` (missing object); the disclosed fifth code drives at `:380`. Five `..._is_load_bearing` legs at `:527 :547 :569 :599 :617`, chain leg at `:635` |
| C2 | The resolver uses its own verb allowlist, and a named check proves the three existing pinned allowlists stay byte-unchanged | ✓ VERIFIED (first half **as ruled** by D24-07) | **Second half, re-run by this verification rather than read:** `git --no-optional-locks diff --quiet b2abf6084a -- src/hayes_verify/aa4_git_object_provider.py src/hayes_verify/stream_git_object_provider.py src/hayes_verify/demo0_git_reader.py` exits **0**; `git merge-base --is-ancestor b2abf6084a HEAD` exits **0**. Wrapped as `tests/test_demo1a_target_allowlist_pins.py:186`, with a leg at `:195` that derives a planted revision mechanically (the parent of the last commit touching one pinned path) and asserts the same helper reports a difference there and none against the pin — so the helper discriminates. **First half, read under D24-07:** probed, `hasattr(demo1a_target_resolution, "ALLOWED_GIT_VERBS")` is `False` and `TARGET_VERB_ALLOWLIST_SOURCE` is `hayes_verify.demo1a_git_reader.ALLOWED_GIT_VERBS`. Enforced at `:294` (AST scan over the resolver's real source, plus a positive arm resolving that dotted path to the reader's own object with `is`) and `:280` (closure through the shared sanctioned-reader entry), legs at `:342` and `:321`, verb subset pinned at `:308`. See § 3.1 |
| C3 | Repository evidence at the contracted SHA for exactly the two in-scope classes; platform evidence from authored fixtures behind a transport-agnostic seam; an import-closure check and the network block prove no network call is possible | ⚠️ **PARTIAL** | Four limbs VERIFIED, one PARTIAL. **Two-class scope, both directions:** probed against the gate-loaded approved profile — 21 controls, 15 `EMS_REPOSITORY_EVIDENCE`, 2 `EMS_PLATFORM_EVIDENCE`, and one each of four other classes (`EMS-CTRL-030/052/062/075`), exactly D24-06's figures. `ACQUIRED_EVIDENCE_SOURCE_CLASSES` has exactly two members. `tests/test_demo1a_evidence_acquisition.py:201` **derives** the out-of-scope set from the profile before asserting it against the literals, asserts `acquisition_attempted is False` for the four, and — the arm that makes "no new refusal code" a measurement — asserts no member of `ACQUISITION_REFUSAL_CODES` names any of the four control ids or classes in either spelling. `:250` proves they resolve through the **existing** Phase 23 fallback, over every member of both reason sets rather than a sample. **Read-only:** `tests/test_demo1a_repository_evidence_provider.py:419` takes a whole-tree digest before and after with `.git` included, and carries a non-vacuity arm. **Platform from authored fixtures:** `tests/test_demo1a_platform_evidence_provider.py:49` derives the expected control ids from the profile and asserts the two committed fixtures correspond to them. **No network:** `:267` (closure ∩ network-capable set empty), leg `:286`; `:299` (block installed, must fail not skip); `:315` (acquires under the block). **PARTIAL:** "at the contracted SHA" — see § 2 |
| C4 | Every evidence record carries provenance (source, method, time, digest) with the fixture source marker; digests are recomputed rather than trusted, and a package containing unmarked evidence is refused | ✓ VERIFIED (one conditional recorded) | **Structural:** probed `schemas/demo1a_assessment_package.schema.json` `$defs.evidence_record` — `additionalProperties: false`, six required members (`evidence_record_id`, `evidence_source_class`, `source`, `acquisition_method`, `recorded_at_utc`, `content_sha256`), and `source` carries the pattern `^fixture:[^ \t\r\n]+$`, so an unmarked record cannot validate. **Behavioural, re-reproduced against the shipped orchestrator:** a record whose `source` is `file:README.md` returns `REFUSED` / `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`. **Recomputation:** `tests/test_demo1a_repository_evidence_provider.py:238` asserts each record's digest equals an independent recomputation from the committed blob bytes, then hands the builder two different byte strings under one record id and asserts the digests differ and each equals its own input's hash — the builder hashes its input rather than looking anything up. That proof is basetemp-independent. The platform-side declared-field proof at `tests/test_demo1a_platform_evidence_provider.py:167` is conditional on the in-repo basetemp (deferred item 8); it fails **closed**, so the coupling is fragility, not vacuity |
| C5 | A named test proves the credential sweep covers every new fixture directory and that recorded fixtures contain no credential or token material | ✓ VERIFIED | `tests/test_demo1a_phase24_governance.py:408` imports the repository-wide sweep's **own** `_scanned_surface()` rather than reimplementing it, asserts the surface is non-empty (so the gate is not vacuous over an empty derivation), asserts each declared directory exists and holds at least one file (so coverage is not claimed over an empty directory), and pins the total. Pins verified against the tree: `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES` is `tests/fixtures/demo1a/target_repositories` and `tests/fixtures/demo1a/platform`; `PHASE_TWENTY_FOUR_FIXTURE_FILE_COUNT` is 3; the tree holds 1 and 2 files under those two directories. The leg at `:444` is the good one — it demonstrates the same check failing for a gitignored placement, and its third arm explicitly corrects the convenient-but-false reading ("no scanned path begins `generated/`"), which is false here because `generated/` holds tracked files. No-credential-material at `:525`, leg `:553`, helper-identity pin at `:584`; repository-wide sweep at `tests/test_aa4_suite_credential_sweep.py:351` |

---

## 2. The one PARTIAL, reproduced rather than inherited

**ROADMAP criterion 3 / ACQUIRE-01(b) — "at the contracted SHA" is proven at the seam and carried
nowhere past it.** This is `deferred-items.md` item 9. It was recorded before this verification
began; it is re-measured here because a verifier that restates a recorded gap has verified nothing.

**What is enforced, and it is genuinely enforced.**
`tests/test_demo1a_repository_evidence_provider.py:181` builds a throwaway repository through pure
plumbing, reads the committed bytes **independently through the git reader** so the two sides of the
comparison cannot share a source, plants a working-tree file whose bytes differ, asserts the
disagreement is real before the second read, and then asserts the record's digest is unchanged,
still equals the committed blob's, and does **not** equal the planted bytes'. That test is sound and
is not in question.

**What is not enforced.** Nothing relates the commit the repository seam was constructed with to the
commit the target contract names. Measured in this session against the shipped module, with a target
seam naming a 40-hex commit of `a`×40 and a repository seam returning otherwise-valid records that
have nothing to do with it:

    state           = ACQUIRED
    primary_reason  = None
    result keys     = acquired_classes, acquired_controls, checks, missing_paths, mode, module,
                      primary_reason, reasons, records, schema_version, state, unacquired_controls
    contracted commit present anywhere in the result?   False
    acquisition codes naming COMMIT or SHA              []   (of 9)
    evidence_record members                             acquisition_method, content_sha256,
                                                        evidence_record_id, evidence_source_class,
                                                        recorded_at_utc, source

So there is no refusal for a seam bound to the wrong commit, and a Phase 25 or 26 reader cannot
re-derive the binding from the record either. The clause holds today because every caller in the
suite wires the same SHA into both seams — which is the "the design makes it impossible" shape
CLAUDE.md § Threat models rejects. **Its disposition is a developer ruling and is not given.** It is
carried in `human_verification` above, with the three candidate dispositions `deferred-items.md`
states.

**The second PARTIAL clause, ACQUIRE-02(b)**, does not reduce a criterion below its own limb:
"without changing orchestration or evaluators" names a consumer that does not exist in this tree
until Phase 25. The orchestration half **is** enforced — `tests/test_demo1a_evidence_acquisition.py:462`
(the orchestrator imports none of its providers, leg at `:475`) and `:493` (every declared seam's
`__call__` takes only `self`, which is the control that stops an injected `Path`-typed seam
smuggling filesystem capability past an import-closure check). The evaluator half is a sequencing
limit, and Phase 25's EVALUATE-01 is exactly where it becomes falsifiable.

---

## 3. The six requirements

| Requirement | Verdict | Evidence that settles it |
|---|---|---|
| **TARGET-01** | ✓ MET | C1 above. Five codes, five drivers each returning a distinct code, per-code reachability by set equality, five load-bearing legs plus a chain leg. The registry pins the identity ref, which is what makes `TARGET_REF_MOVED` a real condition with a real driver rather than the unreachable code `24-RESEARCH.md` § Pitfall 1 predicted |
| **TARGET-02** | ✓ MET **AS RULED** (D24-07) | C2 above. Byte-unchanged half re-run here: exit `0`. Ruled half verified against the ruling: no `ALLOWED_GIT_VERBS` anywhere in the resolver, subprocess reached only through the four-verb reader. See § 3.1 for the drift and § 4 for the one degraded arm |
| **ACQUIRE-01** | ✓ MET **AS RULED** (D24-06); clause (b) PARTIAL | C3 above; § 2 for clause (b). The two-class scope is proven in **both** directions, and the boundary is now enforced by the orchestrator rather than resting on provider good behaviour — reproduced here: a record classed `EMS_HUMAN_ATTESTATION` returns `REFUSED` / `EVIDENCE_RECORD_CLASS_OUT_OF_SCOPE` |
| **ACQUIRE-02** | ✓ MET; clause (b) evaluator half not falsifiable this phase | C3 above. The joint no-network claim is itself gated — see § 3.2, which is the check this verification scrutinised hardest |
| **ACQUIRE-03** | ✓ MET (conditional recorded) | C4 above. Reproduced against the shipped orchestrator: unmarked `source` → `EVIDENCE_RECORD_NOT_FIXTURE_MARKED`; a `list`-valued `evidence_record_id` → `EVIDENCE_RECORD_MALFORMED` with **no raise**. Nine codes, derived from `_ACQUISITION_CHECKS` by comprehension (probed: `len` 9), per-code reachability at `tests/test_demo1a_evidence_acquisition.py:1340`, nine legs, chain leg at `:1584` |
| **ACQUIRE-04** | ✓ MET | C5 above. The requirement asks for a **test**, not an argument, and plan 24-08 wrote one rather than resting on "coverage follows from placement" |

### 3.1 The two wording drifts — verified against the ruling, not the sentence

`REQUIREMENTS.md`'s TARGET-02 bullet says the resolver "uses its own verb allowlist". **D24-07 ruled
the opposite reading** (verbatim developer selection: *"Confirm the reuse reading"*, 2026-09-20): the
resolver declares none and reaches subprocess only through the four-verb reader. `REQUIREMENTS.md`'s
ACQUIRE-01 bullet says "exactly the evidence-source classes the approved profile names"; **D24-06
bounded acquisition to two of six** (verbatim: *"Out of scope — record as your ruling"*). **D24-08
ruled both drifts accepted and not to be repaired** (verbatim: *"Leave it, record the drift"*).

This verification checked the **ruled** behaviour and found it enforced in both cases, with the
measurements in C2 and C3. Neither drift is reported as a gap, and no document was edited to close
one.

**One observation, carried forward rather than raised as new:** ROADMAP criterion 3 was reworded in
the commit that ruled D24-06, but **criterion 2 was not reworded when D24-07 ruled the reuse
reading**. A reader of `ROADMAP.md` alone meets criterion 2's literal claim with no pointer to
D24-07. `24-VALIDATION.md:118` already recorded this as an observation and not a defect; this report
agrees, and repeats it only so it does not vanish between documents. `24-CONTEXT.md:220-221` already
addresses it to the next milestone-level documentation pass.

### 3.2 T-24-55 — the check that was cleared three times by the weaker question

This is the one the brief named, so it was read in full rather than resolved.

`test_both_platform_no_network_proofs_state_a_joint_claim_and_name_their_gaps`
(`tests/test_demo1a_platform_evidence_provider.py:447`) **does enforce the clause it is cited for**,
and the clause is the ban on presenting either no-network proof as alone establishing the joint
conclusion. Four arms, each checked:

1. The governed docstring set is **derived**, not hand-listed — every docstring the provider module
   carries and every docstring the test module carries, read from `__doc__` objects and never from
   file text (`:401-421`), restricted by `__module__` equality so an imported name never contributes.
   A comment can therefore never satisfy it. It first asserts at least two governed docstrings state
   the conclusion at all, so arm 1 cannot pass near-vacuously (`:482`).
2. Each control's own channel limitation is pinned by exact phrase (`:366-374`), so deleting the
   sentence that makes the pair's claim joint turns the gate red.
3. The other half named in the import-closure docstring is resolved through `globals()` to a real
   callable (`:509`) — a stronger question than whether the name appears in the file's text.
4. The delegation is measured, not assumed: the network-block docstring hands the subprocess channel
   to the import-closure proof, so the gate re-runs the closure and asserts `subprocess` is not in it
   (`:516-522`). If it ever entered, the handover would become false while both proofs stayed green.

Its leg (`:525`) drives both reporting functions over throwaway objects while the same functions run
over the real docstrings on the same call and report nothing — one function, two inputs, opposite
answers — and joins every planted sentence from fragments at call time so this file's own source
never carries the overclaiming wording contiguously. The gate also states its own limit in its
docstring (`:471-476`): it reads declared wording, and an overclaim in wholly different words is
outside it. That disclosure is correct and is repeated here rather than dropped.

---

## 4. The threat-model rule — full audit, not sampled

CLAUDE.md's central rule was audited over **every** row in all eight plans, parsing the **last**
`<threat_model>` block per file (a first-match parse reads a verify one-liner's literal tag instead)
and scanning only inside that block, so no row can satisfy itself from the plan's prose.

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
their task's boundary. Three of them were re-run here — the three-path byte-unchanged pin and its
ancestor guard (exit `0` each) and the porcelain count (`265`).

**One row's PLAN cell is still non-compliant as written, and that is on the record rather than
closed over.** T-24-113's cell describes a shape ("Task 3 requires the helper to use a fixed verb
literal with an allowlist-rebuilt environment") and names no check — exactly the form CLAUDE.md
forbids. The remediation is real and was read here:
`test_the_check_ignore_probe_is_hardened_against_injection_and_ambient_redirection`
(`tests/test_demo1a_phase24_governance.py:601`) has three arms, one per mechanism the row names — it
drives three flag-shaped probe paths and requires each to be refused before argv; it plants `GIT_DIR`
and `GIT_WORK_TREE` into the real environment and asserts neither survives into the rebuilt child
environment and that nothing outside the allowlist plus three forced names does either; and it reads
the helper's own source through `inspect.getsource` — never the file's whole text, because the
assertion itself carries the verb literal — to prove the verb is still a fixed literal and the helper
still takes exactly one parameter. **The PLAN.md cell was never amended.** `24-SECURITY.md:141` and
`:350` already record this in the same terms. A reader auditing the PLAN files alone would conclude
T-24-113 is open; it is closed on the code, not on the plan.

---

## 5. The review's three Criticals, re-reproduced

Not inherited from `24-REVIEW.md`'s disposition table. Each was driven against the shipped
orchestrator in this session with stub seams, no git, no network and no writes.

| ID | Claim | Measured here | Verdict |
|---|---|---|---|
| CR-01 | The repository seam's acquisition-gap signal is discarded by the orchestrator | Partial gap → `ACQUIRED` with `missing_paths = ('docs/absent.md',)`. Refused path → `REFUSED` with the same `missing_paths` still present. The disclosure survives on **both** paths | CLOSED, as a disclosure |
| CR-02 | An acquisition that returned no evidence at all is reported `ACQUIRED` | Both seams clean and empty → `REFUSED` / `EVIDENCE_NOTHING_ACQUIRED` (chain position 5) | CLOSED |
| CR-03 | A `TypeError` escapes the pure orchestrator on a malformed record identifier | A `list`-valued `evidence_record_id` → `REFUSED` / `EVIDENCE_RECORD_MALFORMED`, **no raise** | CLOSED |

CR-01 is closed as a **disclosure, not a refusal**. Whether a partial acquisition gap should instead
be a governed stop is the first of the two rulings not given; it is in `human_verification` above.

---

## 6. Behavioural spot-checks and the document sweep

One test file was run. The `tests/test_demo1a_*.py` glob was **not** re-run — it takes roughly
35 minutes and its phase-close figure (1281 passed, 0 failed, 0 errors in 2095.02s) stands as
measured, with `src/` byte-unchanged since.

| Check | Command | Result |
|---|---|---|
| Phase 24 document sweep and ACQUIRE-04 fixture coverage | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_phase24_governance.py` | **14 passed** in 0.90s (summary line read from an unpiped run, never a piped exit code) |
| TARGET-02 byte-unchanged pin | `git --no-optional-locks diff --quiet b2abf6084a -- <the three pinned paths>` | exit **0** |
| Pin is a real revision on this history | `git merge-base --is-ancestor b2abf6084a HEAD` | exit **0** |
| Worktree untouched | `git status --porcelain \| wc -l` | **265**, at start and at end |
| Main unmoved | `git rev-parse refs/heads/main` | `c10105fd7f` |
| Declared code tuples | probe over the shipped modules | 5 target codes, 9 acquisition codes, 2 acquired classes |
| Approved profile split | probe through the Phase 23 gate | 21 controls: 15 / 2 in scope, 4 out (`EMS-CTRL-030/052/062/075`) |
| Cited check names in `REQUIREMENTS.md`'s six derivations | `ast` resolution over `tests/` and `src/` | **34 of 34 real check names resolve to top-level `def`s**; the 4 non-resolving tokens are three test **file** names and one truncated glob stem |

This report's own text was swept by `tests/test_demo1a_phase24_governance.py` after it was written,
with the run recorded in § 7.

---

## 7. Open items, weighed rather than rediscovered

All six were recorded in the phase's own documents before this verification began. None is reported
here as a new finding; each is weighed for what it does to a must-have.

| Item | Bearing on a must-have | Verdict |
|---|---|---|
| **9** — "at the contracted SHA" stops at the composition boundary | ACQUIRE-01(b) / criterion 3 → PARTIAL | The one must-have not fully verified. Disposition is a developer ruling, not given |
| **3** — a throwaway git helper can reach this repository's refs; `_git_text` still inherits its ambient environment | None. No requirement clause depends on it | Open. The highest operational risk in the phase's record, and a test-helper hazard rather than a mitigation any row cites |
| **5** — the line-length gate reads 1 failed / 7 passed; two of three arrived carve-outs are plan 24-07's own | None | **Developer-ruled carried debt. Not a phase failure, and not reported as one** |
| **6** — `acquired_controls` reads as attempted-and-empty on a refusal | None here; a contract question for Phase 25's readers | Open. `state` and the code are both present, so no clause is unenforced |
| **7** — `_no_fifth_allowlist_problems` cannot fire on two of three import forms, and that arm has no leg | Degrades **one arm** of TARGET-02's first half | Confirmed by reading the predicate: the `ast.Import` arm tests only the first dotted segment, and the `ImportFrom` arm only the last, so `import hayes_verify.demo0_git_reader` and `from hayes_verify import demo0_git_reader` both escape it. TARGET-02 stays MET because its two load-bearing claims are carried by the other two checks, each with its own firing leg — and the file's own planted leg at `:321` is caught by that different control, which is why the gap is invisible from a reading of the file |
| **8** — ACQUIRE-03's platform-side declared-field proof depends on an in-repo `--basetemp` | ACQUIRE-03 conditional | Open. The repository-side recomputation proof at `:238` is basetemp-independent and carries the requirement's substance; the conditional half fails **closed** |

---

## 8. Requirements coverage

| Requirement | Source plans | Status | Evidence |
|---|---|---|---|
| TARGET-01 | 24-03, 24-05 | ✓ SATISFIED | § 1 C1, § 3 |
| TARGET-02 | 24-01, 24-05 | ✓ SATISFIED (as ruled) | § 1 C2, § 3.1 |
| ACQUIRE-01 | 24-06, 24-07, 24-08 | ✓ SATISFIED (as ruled; clause (b) PARTIAL) | § 1 C3, § 2 |
| ACQUIRE-02 | 24-04, 24-07 | ✓ SATISFIED (clause (b) evaluator half deferred to Phase 25) | § 1 C3, § 3.2 |
| ACQUIRE-03 | 24-06, 24-07, 24-08 | ✓ SATISFIED (conditional recorded) | § 1 C4 |
| ACQUIRE-04 | 24-02, 24-08 | ✓ SATISFIED | § 1 C5 |

No requirement mapped to Phase 24 in `REQUIREMENTS.md` is unclaimed by a plan; there are no orphans.
All six boxes are ticked in `REQUIREMENTS.md` by hand, each with a written derivation, and every
derivation's cited names were re-resolved here (34 of 34).

---

## 9. Human verification required

Two items, both already recorded in the phase's own documents as rulings that have **not** been
given. CLAUDE.md § Human checkpoints governs: an agent may prepare a recommendation; it may not
rule, and it may not record a ruling that was not given. Neither is recorded as given here.

### 1. Should a partial acquisition gap be a governed stop?

**Test:** Rule whether an acquisition in which some declared evidence paths were absent at the
contracted commit, and others were read, should refuse rather than disclose.
**Expected:** A recorded developer ruling. Today the whole-gap case stops
(`EVIDENCE_NOTHING_ACQUIRED`) and the partial gap discloses through `missing_paths` and resolves
`ACQUIRED` — both reproduced in § 5.
**Why human:** It decides what the transaction refuses. `24-REVIEW.md` § "A ruling NOT given"
records it as a developer ruling not taken by the orchestrator that closed CR-01.

### 2. What is the disposition of deferred item 9?

**Test:** Rule whether the contract-to-seam commit binding is (a) a governed stop — a tenth chain
position comparing the repository envelope's commit against `state["target"]["commit_sha"]`;
(b) a disclosure — carry the commit in the result and in `evidence_record`, which touches the frozen
Phase 21 package schema and is itself a contract change needing its own ruling; or (c) an accepted
caller obligation, stated in the orchestrator's docstring and asserted by a named test.
**Expected:** A recorded developer ruling, and then a driver and a firing leg in the shape the other
nine chain positions already use.
**Why human:** Same class as the item above, and (b) would touch a frozen contract.
`deferred-items.md` § 9 states all three candidates and that none is an agent's to choose.

---

## 10. Gaps summary

**There are no gaps in the sense that would block the next phase.** Nothing this phase claims to
enforce was found unenforced; nothing named was found absent; no cited check was found asserting
something other than the clause it was cited for. The phase goal is achieved.

What is open is one clause of the goal sentence and two rulings. The clause — "at the contracted
SHA", once evidence leaves the seam that read it — matters now rather than later for the reason
`deferred-items.md` gives and this verification agrees with: Phase 25's evaluators consume these
records, and an evaluator reading one cannot tell which commit the evidence came from, so a
conclusion drawn from evidence acquired at the wrong commit would be indistinguishable from a
correct one. That is the exact class of success-shaped answer over an unverified input this project
exists to prevent. It is carried into Phase 25 as a known, unruled limit, not as a silent one.

The status is `human_needed` rather than `passed` for that reason alone: the automated must-haves
resolve, and what remains cannot be settled by any agent.

---

_Verified 2026-09-21 against `ef864415fa`, by measurement over the shipped tree. 0 source files,
0 test files and 0 prior phase documents were modified by this verification; 0 tests were added;
1 test file was run._
_Verifier: Claude (gsd-verifier), adversarial goal-backward._
