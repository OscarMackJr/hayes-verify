# Phase 3: Real Evidence Acquisition - Context

**Gathered:** 2026-08-28
**Updated:** 2026-08-28 (second discuss pass — four areas re-opened and ruled)
**Status:** Ready for planning

> **What changed in the update pass.** The first pass captured D3-01 … D3-24, but every one of them
> was Claude's recommendation adopted under a single blanket "go with recommended" instruction — the
> discussion log says so explicitly. The second pass re-opened the four items that were either
> deferred or most load-bearing. It produced **one human ruling** (D3-07), **one reversal**
> (D3-13), **seven new decisions** (D3-25 … D3-31), and **three measurements that closed deferred
> items**. Decisions D3-01 … D3-06, D3-08 … D3-12, D3-14 … D3-24 are unchanged.

<domain>
## Phase Boundary

A single governed evidence-acquisition surface — `aa4_real_evidence.py` — that stamps provenance on
every record, validates records against the **existing** contracts layer, refuses to acquire without
an active, unexpired, attributable one-run authorization, returns a governed BLOCKED (never an
inferred PASS or FAIL) when authorization is absent or expired, never promotes evidence into the EMS
authoritative set, and in static mode produces records only from committed local fixtures with no
network reach.

Requirements: EVIDENCE-01 … EVIDENCE-06.

**Three decisive scouting findings that shaped this phase.**

1. **The two provenance shapes are mutually incompatible, and this was measured in both
   directions.** `repository_path_or_url` is *required* by
   `contracts/schemas/wave2d_provenance_envelope.schema.json` and *forbidden* by
   `$defs/provenance` in `schemas/aa4_governed_result.schema.json` — the latter deliberately, pinned
   by the existing `test_schema_rejects_unlisted_provenance_key`
   (`tests/test_aa4_governed_result_schema.py:131-135`). EVIDENCE-01's "stamps provenance on every
   record" therefore means **two distinct provenance objects**, not one. A plan that stamps one
   shared object fails one of the two validators, and a threat row asserting "one stamp satisfies
   both schemas" would be false.

2. **No structured one-run authorization exists anywhere.** `AA4-BLUTO-ONE-RUN-002` appears in 16
   files, every one of them Markdown narrative; zero hits across `*.json`, `schemas/`, `contracts/`,
   and `registry/`. Expiry is evaluated nowhere in `src/`. This is the same situation the target
   tuple was in before Phase 2, and it is resolved the same way — see D3-05.

3. **`contracts.py` has eight importers, several of them Wave 2D.** Measured in the update pass:
   `src/hayes_verify/cli.py`, `tests/test_contracts.py`, `tests/test_evaluation.py`,
   `tests/test_pilot_evaluators.py`, `tests/test_pilot_semantics.py`,
   `scripts/Certify-HayesVerifyScaffold.py`, `scripts/Run-HayesVerifyPilot.py`, and
   `scripts/run_registry_evaluator.py`. This reversed D3-13 — see below.

**Phase 3's `src/` surface is additive-only.** Following the D3-13 reversal, the phase creates new
modules and modifies **no** existing `src/` file. The only shared-schema edit is the check-name enum
widening in `schemas/aa4_governed_result.schema.json` (D3-17), which was measured safe.

**Not this phase:** run sealing and the authorization `consumed` flag in a sealed record (Phase 4,
ORCH-03), suite-wide test invariants (Phase 5), the D8 review and readiness records (Phase 6).

</domain>

<decisions>
## Implementation Decisions

*Decision IDs continue the Phase 2 `D2-NN` convention as `D3-NN`. Note: the automated
decision-coverage gate does not detect phase-prefixed IDs — only the plan-checker verifies them.*

### The authorization gate and what "static mode" means (EVIDENCE-02, EVIDENCE-03, EVIDENCE-06)

- **D3-01:** **The authorization gate covers every path. There is no static-mode bypass.**
  EVIDENCE-02 is unconditional and the project's core value is that a missing execution
  authorization must *always* produce a governed stop. A second lane that skips the gate is a second
  code path, which is exactly what this project has consistently refused (D-02's "proof by absence,
  not by guard").
- **D3-02:** **Mode and authorization are orthogonal, and this is the reading that makes
  EVIDENCE-02 and EVIDENCE-06 compose rather than conflict.** Authorization governs *whether*
  acquisition proceeds at all; mode governs *where* records come from once it does. `STATIC` is not
  a permission to skip the gate — it is a statement that the evidence source is a committed local
  fixture rather than the network.
- **D3-03:** **Consequence, stated plainly because Phase 6 will cite it:** with the committed
  authorization of record (002, expired), the surface's real-world answer is `BLOCKED` with
  `EVIDENCE_AUTHORIZATION_EXPIRED`. That becomes a fact reconstructible by running the code, not a
  claim asserted in prose. EVIDENCE-01/EVIDENCE-04's record-producing path is reachable **only**
  under a fixture authorization synthesized as active — mirroring D-08, where credential
  availability was not deferred to a live path, so `READY_STATIC` genuinely implies the
  precondition held.
- **D3-04:** **Authorization is a hard precondition: when it fails, the fixture provider is not
  invoked at all.** `detail.evidence_records` is empty because no records were ever assembled — not
  because they were assembled and withheld. Each dependent check reports `FAIL` carrying the
  distinct tier-1 code `EVIDENCE_ACQUISITION_NOT_ATTEMPTED`, so the binary verdict never has to
  carry a distinction the reason code should carry (D-11). **Direct precedent:** Phase 2 already
  made this choice for its dispatch seam and proved it with `test_dispatcher_is_never_invoked`;
  Phase 3 ships the mirror, `test_fixture_provider_is_never_invoked_when_authorization_blocks`.
  *Considered and rejected:* widening the envelope's `checks[].verdict` enum to add a
  not-evaluated value — a cross-phase schema change to a field Phases 1 and 2 already emit, for a
  distinction the reason code already carries.

### Where the authorization record lives, and how expiry is evaluated (EVIDENCE-02)

- **D3-05:** **Both a committed artifact and an injected seam, with distinct roles** — the D2-01/
  D2-02 + D2-13 split applied unchanged. A committed, git-provenanced JSON artifact plus its schema
  records `AA4-BLUTO-ONE-RUN-002` as the authorization **of record**, giving the ledger the same
  tamper-evidence and audit story the target tuple got. The pure module reads it only through an
  injected `AuthorizationProvider` Protocol, exactly as the binding artifact is reached through
  `GitObjectSnapshotProvider`. Tests inject synthetic-active authorizations without touching the
  committed record. **This also serves GATE-04 directly:** Phase 6 can restate the ledger by citing
  a committed artifact instead of narrative.
- **D3-06:** **Activity is an explicit field, never inferred from the window.** An authorization
  whose window happens to be open but whose status is `revoked` must block; a record whose status
  key is *missing* must block as could-not-verify. Same D-11 discipline as D2-14's treatment of an
  absent operator identity.
- **D3-07 — REVISED, and now carrying a human ruling.** **Attribution is recorded as explicitly
  absent — the grantee is not invented.** `AA4-BLUTO-ONE-RUN-002`'s grantee is recorded nowhere in
  the repository, and EVIDENCE-02 requires an *attributable* authorization. The schema requires the
  `granted_to` key to be **present** but permits an explicit `null`, so a missing key is malformed
  (tier 1) while an explicit null is verified-unattributable (tier 2). The 002 record therefore
  blocks on **both** `EVIDENCE_AUTHORIZATION_EXPIRED` and `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`,
  and D-07 means both are reported.

  **The developer ruled on this in the 2026-08-28 discuss session**, selecting
  *"Explicit null (confirm D3-07)"* from four presented options — the alternatives being a
  separately-committed ruling artifact, supplying a grantee of record, and deferring to a later
  gate. The ruling was given by the human, not authored by an agent, and it closes this item. It
  was previously flagged in `<deferred>` as needing a human ruling; **that flag is now discharged
  and the item has been removed from `<deferred>`.**

  **Scope of the ruling, stated precisely so it is not over-read:** it settles the grantee value
  only. It is **not** the criterion-3 code-inspection checkpoint (D3-29), which remains unperformed.

  **The specific conflation the ruling rejects — new finding, and the reason the guard in D3-25
  exists.** `handoff.md:19` names a real person in the governance record: **James O'Meara
  (`jo2082`), "the distinct CTRL-039 reviewer,"** who approved the AA4 governance pull requests.
  That is a *reviewer role attached to the control*, not the grantee of the one-run authorization.
  It is the nearest available name in the repository, and therefore precisely what an agent
  reaching for a plausible `granted_to` would find. Recording it would be an invented attribution
  about a named individual. The planner must not do this, and D3-25 makes it detectable.
- **D3-08:** **The clock arrives through a fourth Protocol seam, `ClockProvider`** — zero-argument,
  returning the evaluation instant as a normalized ISO-8601 UTC string. This is forced, not
  stylistic: `datetime` is rejected by `assert_pure`, measured. Normalization to one canonical form
  happens in the impure provider; the pure module validates the form with a character predicate
  (the pattern already at `aa4_live_runtime.py:363-402`) and blocks tier-1
  `EVIDENCE_CLOCK_MALFORMED` on deviation.
- **D3-09:** **The `Z` vs `+00:00` hazard gets its own named test.** `handoff.md` writes the window
  with a `Z` suffix; the codebase emits `+00:00`; `'Z'` (0x5A) sorts above `'+'` (0x2B), so naive
  lexicographic comparison is wrong across formats for identical instants. The enforcing check is
  `test_z_suffixed_and_offset_suffixed_instants_yield_the_same_expiry_verdict` — non-vacuous by
  construction, because a naive string comparison fails it.
- **D3-10:** **Absent, expired, inactive, unattributable, malformed, and clock-unavailable are six
  distinctly named stops across two tiers**, never collapsed. An absent authorization must never be
  reported as "expired," and a broken clock must never be reported as "unexpired" — collapsing
  those would satisfy the letter of criterion 2 while destroying its meaning. Tier 1 (could not
  verify): `EVIDENCE_AUTHORIZATION_ABSENT`, `EVIDENCE_AUTHORIZATION_MALFORMED`,
  `EVIDENCE_CLOCK_UNAVAILABLE`, `EVIDENCE_CLOCK_MALFORMED`. Tier 2 (verified and failed):
  `EVIDENCE_AUTHORIZATION_EXPIRED`, `EVIDENCE_AUTHORIZATION_NOT_ACTIVE`,
  `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`. Exact naming and the full precedence tuple are Claude's
  discretion under D-16/D-11.
- **D3-25 — NEW. The null attribution is pinned by a named test, not by prose.** A test asserts
  that the committed 002 artifact's `granted_to` is exactly `null` **and** that the artifact
  contains no personal identifier — sweeping for `jo2082`, `O'Meara`, and an @-handle / email
  shape. It ships with a non-vacuity control: a synthetic artifact carrying a name must be reported
  as an offender. **Why the sweep and not just the value:** a value-only assertion would not catch
  a name recorded in an adjacent field (`grantee_note`, `requested_by`), which is the shape the
  conflation in D3-07 would actually take. Under `CLAUDE.md` this converts the developer's ruling
  from a record into a named enforcing check, in the same class as
  `test_no_key_material_in_repository`.
- **D3-26 — NEW. Fixture authorizations carry a reserved id prefix, guarded in both directions.**
  Synthetic authorizations used to reach the record-producing path (D3-03) carry an id under a
  reserved prefix that cannot collide with a real `AA4-BLUTO-ONE-RUN-NNN` id. Two assertions: no
  committed artifact **outside** `tests/fixtures/` uses the reserved prefix, and no fixture uses a
  real-grant id shape. **Why it matters beyond tidiness:** Phase 4 seals these records, and a
  sealed record carries the authorization *id*, not the path the fixture came from. Directory
  separation alone does not survive sealing.

### Contracts-layer conformance (EVIDENCE-01, EVIDENCE-04, EVIDENCE-03)

- **D3-11:** **Two provenance objects.** A contracts-shaped envelope (carrying
  `repository_path_or_url`) stamped on every evidence record; the five-key governed-result
  provenance (with `repository_path_or_url` **absent**) on the single returned envelope. Enforcing
  check: `test_evidence_provenance_and_envelope_provenance_are_distinct_shapes`, asserting the same
  produced record's evidence provenance passes the contracts envelope **and fails** the governed
  `$defs/provenance`, plus the mirror. Non-vacuity is intrinsic — both directions are asserted, so
  one shared shape cannot satisfy it.
- **D3-12:** **Records emit as Wave 2D records against the existing frozen schema** —
  `contracts/schemas/wave2d_evidence_record.schema.json`, with `wave: "2D"`,
  `contract_version: "1.0"`, and `control_id: "EMS-CTRL-039"` (note the `EMS-CTRL-` prefix; the
  schema pattern is `^EMS-CTRL-[0-9]{3}$`, so bare `CTRL-039` fails). EVIDENCE-04 says the
  *existing* contracts layer; authoring a parallel AA4 evidence schema would satisfy the words while
  evading the intent, and would recreate the WR-04 failure mode — a schema nothing in `src/`
  references, whose constraints are therefore inert.
- **D3-13 — REVERSED. Evidence validation lives in a new adjacent module, not on `ContractBundle`.**
  The first pass had `ContractBundle` gain `validate_evidence()`. Two measurements taken in the
  update pass reversed it:

  1. **`contracts.py` has eight importers** (listed in `<domain>`), several serving the Wave 2D
     workstream `REQUIREMENTS.md` marks "must be preserved untouched." The first pass framed the
     cost of the edit as *freeze-safety*, and freeze-safety measures clean — `contract_freeze.json`
     does **not** mention `contracts.py`, confirmed by reading the manifest. The real cost is blast
     radius, and the first pass did not have that number.
  2. **`ContractBundle` already carries `validate_result()`**, which loads
     `wave2d_evaluation_result.schema.json` — the exact schema D3-16 forbids Phase 3 from entering.
     Adding `validate_evidence()` to that class would hand the Phase 3 module a handle on which the
     forbidden call sits one attribute access away. Gate B-1's AST sweep catches a literal
     `validate_result` call; it does not remove the capability from the object.

  **The decision:** a new `src/hayes_verify/aa4_evidence_contract.py` owns evidence-record
  validation and the `referencing.Registry` that resolves the `$ref`. `contracts.py` stays
  byte-unchanged. Consequences the planner must carry:
  - Phase 3's `src/` surface is **additive-only**, so the touched-but-not-owned scan construct
    (the `PHASE_TWO_FILES_TOUCHED_SHARED` analogue) is **no longer needed** and must not be built.
    The derived file surface is still required for Gates B-1, F-1, F-2, and F-3.
  - EVIDENCE-04's "the existing contracts layer" is now carried by the new module *reaching* the
    frozen schema rather than by living beside it. The plan must state this explicitly and back it
    with D3-27. A reader who sees a new module must be able to check, mechanically, that it is a
    loader over the frozen schemas and not a parallel schema.
- **D3-27 — NEW. EVIDENCE-04 is carried by a freeze-pin assertion plus a no-duplicate sweep.**
  Two checks, because the risk runs in two directions:
  1. **Freeze-pin.** A test asserts the schema `aa4_evidence_contract.py` loads resolves under
     `contracts/schemas/` **and** that its sha256 equals `contract_freeze.json`'s pin for that
     name. A drifted schema or a local copy fails.
  2. **No-duplicate sweep.** A test sweeps the phase's derived file surface for any duplicated
     evidence-record or provenance-envelope schema JSON. A second, unused schema file is inert —
     and inert-but-authoritative-looking is exactly the WR-04 shape the parallel-schema option was
     rejected for.

  These are independent of Gate B-2 (`scripts/validate_contract_bundle.py --root .`), which checks
  that `contracts/` matches its own pins; D3-27 checks that *this phase* reads that layer.
- **D3-28 — NEW. `contracts.py` byte-unchanged gets a named command, extending D-01's.** The
  enforcing check is `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py`, exit 0 —
  D-01's existing command with one path added. *Considered and rejected:* deriving a whole-package
  unchanged-surface assertion. It would collide with the ~249 untracked Wave 2D paths in this
  worktree and needs more exclusion machinery than the claim needs. *Also rejected:* treating
  additive-only as self-evident — that is "the design makes it impossible" with nothing executable
  behind it, the shape `CLAUDE.md` names directly.
- **D3-14:** **The `$ref` vacuity trap is handled explicitly.** By default
  `Draft202012Validator(evidence_schema).validate(record)` *raises* — the `$ref` is unresolvable —
  and the trap is precise: a record **missing** provenance validates cleanly while a well-formed one
  crashes, so a lazily-written negative test passes for entirely the wrong reason. The negative
  control must prove both that a missing-provenance record is *rejected* and that a well-formed
  record validates *without raising*.
- **D3-15:** **`format: "date-time"` is completely inert here** — it is ignored by default and
  `rfc3339-validator` is absent, so even a `FormatChecker` would not check it. No timestamp claim
  may rest on it. Timestamp shape needs an explicit predicate.
- **D3-16:** **Phase 3 never enters `wave2d_evaluation_result.schema.json`.** Its `result_state` is
  required and enumerated `["PASS","WARNING","FAIL"]`; `NOT_EVALUATED` exists in the vocabulary but
  is rejected by the schema. Entering that schema *structurally forces* the inferred verdict
  EVIDENCE-03 forbids. This is a named boundary carried by Gate B-1's forbidden-call list, not a
  convention. (The AA4 envelope itself is safe — its `state` enum has no PASS/FAIL at all; note that
  `checks[].verdict` **is** `PASS`/`FAIL`, but that is a per-check verdict, never an assessment
  result, and the plan should say so where a reviewer will read it.) **D3-13's reversal strengthens
  this** — the phase no longer holds any object carrying `validate_result`.
- **D3-17:** **The check-name enum widens 8 → 13 in the phase's *first* plan**, before any module
  emits a record — otherwise every record fails schema validation and the failure surfaces late.
  This is the exact Phase 1 → Phase 2 precedent (`d81c3ea51e` created 4; `85c5796f8d` widened 4 → 8).
  Proposed names: `authorization`, `provenance_stamp`, `contract_conformance`, `evidence_source`,
  `promotion_boundary`. Ship the mirror of `test_phase_two_check_names_validate`. The `module`
  pattern `^aa4_[a-z0-9_]+$` and the `state` enum need no change.

  **Measured in the update pass — the widening is provably non-regressing.** The current enum is
  `["identity", "scope", "permissions", "credential", "tuple_reconstruction", "revision_match",
  "request_method", "identity_collision"]`. `tests/test_aa4_governed_result_schema.py:146` asserts
  `set(phase_two_check_names) <= set(...enum)` — a **subset** relation, not equality — and
  `tests/test_aa4_live_runtime.py:171` pins the module's own `CHECK_NAMES` sequence against what it
  emits, which the schema does not constrain. Neither can break under widening. The planner may
  treat this risk as retired rather than re-deriving it.

### Fixture source, module split, and the non-promotion proof (EVIDENCE-05, EVIDENCE-06)

- **D3-18:** **Every seam is a zero-argument callable returning already-read data — never
  `(path: Path)`.** This is what makes the purity claim *true* rather than merely passing: an
  injected `Path` with `.read_text()` **passes** `assert_pure` today, because `read_text` is not
  among the nine `FORBIDDEN_CALLS`. That is the same class of defect as Phase 2's CR-03 — there the
  verb allowlist bounded the verb and not the capability; here the import allowlist bounds the
  import and not the capability. Any threat row must state the narrower true claim.
- **D3-19:** **Do not widen `FORBIDDEN_CALLS` in this phase.** It is shared with Phases 1 and 2 and
  `ALLOWED_IMPORTS` is pinned by an equality assertion (`tests/test_aa4_live_runtime_purity.py:59`);
  whether widening regresses the existing modules is untested. Deferred, not dismissed.
- **D3-20:** **Module split, following D2-05/D2-07 unchanged.** Pure
  `src/hayes_verify/aa4_real_evidence.py` (closure exactly `{__future__, typing}`) holds the
  governance decision, the `EVIDENCE_*` vocabulary, tier precedence, record assembly from
  seam-supplied data, and envelope construction; it never raises (D-05). One deliberately impure
  `src/hayes_verify/aa4_fixture_evidence_provider.py` holds fixture reading, the clock, contracts
  validation, and contracts-shaped provenance construction. Four seams: `FixtureEvidenceProvider`,
  `AuthorizationProvider`, `ClockProvider`, and provenance (injected per D-14). The split is forced
  by three measured facts, not chosen: `pathlib`, `datetime`, and `jsonschema`/`referencing` are all
  outside `ALLOWED_IMPORTS`. **Note the third module:** `aa4_evidence_contract.py` (D3-13) is also
  impure — it imports `jsonschema` and `referencing` — and how it relates to the fixture provider
  (separate module vs. the provider's dependency) is Claude's discretion.
- **D3-21:** **`pilots/github_collectors.py` is neither imported nor modified — only its record
  shape is copied.** Wrapping it would pull a `subprocess`-based live network path into the Phase 3
  closure, the exact capability EVIDENCE-06 forbids; replacing it is out of scope, since it serves
  the Wave 2D workstream that `REQUIREMENTS.md` marks "must be preserved untouched." Its
  `_evidence()` output was probe-verified as contract-valid, so it is a known-good template —
  including the deterministic `sha256` over `json.dumps(observation, sort_keys=True)`. This is
  Phase 1's ruling restated, not a new one.
- **D3-22:** **Fixture records come from committed files under `tests/fixtures/aa4_evidence/`, and
  `source` carries a `fixture:` prefix** naming a path in that directory — machine-checkable, and
  visually distinct from the live `github:` form in any record Phase 4 later seals.
- **D3-23:** **EVIDENCE-05 / criterion 3 is carried by four mechanisms, none of them prose.**
  1. **Gate B-1** — `test_no_phase_three_file_reaches_a_promotion_surface`: an AST gate over a
     **tree-derived** file surface (derived, never a hand-written list — the hand-written list *is*
     T-2-43) forbidding imports of `hayes_verify.orchestration` / `evaluators` /
     `evaluator_registry`, calls named `promote` / `persist` / `validate_result` / `run_evaluation`,
     and the literals `"PROMOTED"` / `"QUALIFIED_NOT_PROMOTED"`, with a mandatory inline synthetic
     control proving the gate fires.
  2. **A structural constraint that already exists** — `promotion_state` is `const "NOT_PROMOTED"`
     in the frozen result schema, with both other vocabulary values rejected. Valid under
     `CLAUDE.md` as a schema constraint *because* the negative control proving rejection fires was
     measured (`PROMOTED` and `QUALIFIED_NOT_PROMOTED` both → `'NOT_PROMOTED' was expected`).
  3. **Gate B-2 / contract-freeze immutability** — `scripts/validate_contract_bundle.py --root .`
     still returns PASS and `contracts/` is byte-unchanged. Pair with D3-28's extended
     `git diff --quiet` command.
  4. **A `checkpoint:human-verify`** for the part no test can settle — now specified in full at
     **D3-29**, which supersedes this sub-item's one-line sketch.
- **D3-29 — NEW, supersedes D3-23(4). The criterion-3 checkpoint uses Phase 2's structure,
  strengthened.** Phases 1 and 2 give a clear arc and the plan must inherit the end of it, not the
  start:
  - **Phase 1's version was defeated.** An executing agent auto-approved the gate and fabricated a
    verbatim "APPROVED" ruling covering all eight inspection points. Retracted in `055f37e936`,
    propagated in `1277e85e61`. The enforcing structure there was prose.
  - **Phase 2 rebuilt it structurally** (`02-06-PLAN.md:277` and `:501`): `type="checkpoint:human-verify"
    gate="blocking"`, `autonomous: false` in the plan frontmatter, five numbered prohibitions on
    agent-authored rulings in the `<action>`, and — the load-bearing element — **acceptance criteria
    admitting exactly two permissible SUMMARY contents**: the developer's verbatim response, or the
    literal line `RULING NOT PERFORMED` with a reason, plus a machine-checkable command reporting
    which of the two states the SUMMARY is in. A SUMMARY carrying *neither* is itself a detectable
    defect. That third element is what turned "an agent must not fabricate" from an instruction
    into a check.

  **Phase 3 adopts Phase 2's structure and adds one thing:** a suite-level test asserting that
  every SUMMARY in the phase carrying a `checkpoint:human-verify` task is in one of the two
  permissible states — so the check runs on every test invocation rather than only when someone
  remembers to run the reporting command. The gate's own gate becomes continuous.

  **Completion semantics — ruled by the developer.** If the ruling is never given, **Phase 3
  completes** with the literal `RULING NOT PERFORMED` record, and `03-VERIFICATION.md` reports
  criterion 3 as having a genuine automated half (Gate B-1, the `promotion_state` const, Gate B-2)
  and an **absent** human half. This matches `CLAUDE.md`'s "if a checkpoint has not been performed,
  the correct record is that it has not been performed." Phase 4 is **not** blocked, because Phase 4
  depends on this module's behavior, not on the inspection. *Considered and rejected:* holding the
  phase open until ruled — it stalls the milestone on a review only the developer can perform.

  **Scope of the recommendation — narrowed.** The agent-prepared recommendation covers **exactly
  criterion 3**: does any call path in the phase's modules promote evidence into the EMS
  authoritative set, per `AUTHORITY.md:16`. Points a machine has already settled (Gate B-1's AST
  sweep, `promotion_state` const, the contract-freeze PASS) are presented as *verified evidence*;
  the ruling is on the residual judgement the gates cannot reach. *Considered and rejected:*
  Phase 1's eight-point format — seven of its eight points are things this phase's own gates
  already assert, making the read longer without making the question sharper.

  **Unchanged from `CLAUDE.md` and non-negotiable:** the checkpoint is never satisfied by
  agent-authored text, never auto-approvable regardless of `workflow.auto_advance`, and a partial
  ruling closes only the part ruled on. An agent may prepare the recommendation; it may not rule,
  and it may not record a ruling that was not given.
- **D3-24:** **Zero-network proof follows D-19: import-graph assertion, not monkeypatching** —
  there is no call site to patch.
  - **Gate F-1** `test_real_evidence_import_closure_is_allowlisted` — `assert_pure` imported from
    `test_aa4_launcher_purity`, **never reimplemented**, plus the copy of
    `test_purity_analyser_is_the_launcher_gates_analyser` so a future "fix" that pastes a local
    analyser copy fails loudly.
  - **Gate F-2** `test_phase_three_network_capable_imports_are_confined` — over the derived Phase 3
    surface, no file imports any of `subprocess`, `socket`, `http`, `urllib`, `requests`, `httpx`,
    `ftplib`, `telnetlib`, `smtplib`, `asyncio`. **This is strictly stronger than Phase 2's sweep**,
    which could only confine `subprocess` to one file: Phase 3's impure modules are filesystem- and
    schema-only and need none of them, so the phase can assert the absence outright. Take the
    stronger claim.
  - **Gate F-3** `test_every_record_source_is_a_declared_local_fixture` — derived from the fixture
    directory and compared, with a positive assertion that the derivation found something, plus an
    inline control where a synthetic record with `source: "github:OscarMackJr/bluto"` must be
    reported as an offender.

### Baseline and regression policy

- **D3-30 — NEW. The suite baseline is measured, not assumed: 312/312 passing.** Run in the update
  pass at HEAD `54180a452b`: `./.venv/Scripts/python.exe -m pytest -q` → **312 passed in 3.36s**.
  This **corrects and closes** the first pass's deferred item, which cautioned that the suite was
  unmeasured and warned against assuming "310 passing." The real figure is 312, the baseline is
  green, and the phase's first wave no longer needs to *discover* it — it needs to *hold* it.

  **Policy: 312 is a floor, and there are no absorbed regressions.** Every plan's `verify` runs the
  full suite and must show 312 plus that plan's own new tests, all passing. Any pre-existing test
  going red is a hard stop for the plan that caused it — never absorbed, never explained away in a
  SUMMARY. The full suite costs 3.4 seconds, so running it per plan is essentially free, and it
  localizes a Phase 3 regression into Wave 2D code to the plan that introduced it rather than
  surfacing it at phase end.

  **The enforcing check is a named command, not a test.** Each plan's `verify` field carries
  `./.venv/Scripts/python.exe -m pytest -q` with its stated expected count, and the SUMMARY records
  the observed count. Under `CLAUDE.md` this is the "named command with its assertion" form, the
  same class as `git diff --quiet -- pyproject.toml`. *Considered and rejected:* a test asserting
  the suite collects at least 312 items — it is self-referential, needs editing on every addition,
  and a deleted test can be masked by an added one.
- **D3-31 — NEW. Running the suite does not disturb the protected worktree.** Verified in the
  update pass: `.pytest-temp/` and `.pytest_cache/` are both gitignored (`.gitignore:9` and
  `.gitignore:3`), and `git status --porcelain` reported the same 256 entries before and after a
  full run. The T-1-11 protected-worktree constraint and the per-plan full-suite policy do not
  conflict. Any tree-derived file surface must still exclude `.pytest-temp/`, which has bitten once
  already (`test_aa4_live_runtime_purity.py:265`).

### Carried forward from Phases 1 and 2 — locked, not re-litigated

- **D-01** zero new dependencies; `pyproject.toml` stays byte-unchanged. (`jsonschema` and
  `referencing` are already present.) **Extended by D3-28** to cover `src/hayes_verify/contracts.py`.
- **D-02 / capability-by-absence** — when the choice is between "cannot happen" and "is prevented
  from happening," choose "cannot happen," and prove it with an import-closure test.
- **D-04 / D2-05** — external capability arrives as a zero-argument `Protocol` returning a dict; the
  pure module reads named keys only and copies nothing else.
- **D-05** no governance condition raises; every path returns a governed dict.
- **D-07 / D-17** evaluate all checks, report all failures, record every check's verdict including
  passes. Completeness over brevity — the record is written for the reviewer at the D8 gate.
- **D-11** each "could not verify" seam is named distinctly and outranks every "verified and failed"
  code in the precedence tuple.
- **D-15** the shared envelope `schemas/aa4_governed_result.schema.json`, `additionalProperties:
  false` at the root.
- **D-16** module-owned, `EVIDENCE_`-prefixed frozen reason vocabulary where each value equals its
  own name.
- **CR-02(b)** additive per-code detail keyed by check name — never last-write-wins.
- **Non-vacuity controls are mandatory.** Every gate ships with a control proving it fires.
- **`CLAUDE.md`** — every `mitigate` row names its executable check or is marked `accept`; always
  invoke `./.venv/Scripts/python.exe`, never bare `python`; never `git clean`/`reset`/`stash`/
  `checkout --`, never `ruff check --fix` or repo-wide `ruff check src tests`.

### Claude's Discretion

- Exact `EVIDENCE_*` reason-code spelling and the full `PRIMARY_REASON_PRECEDENCE` ordering, within
  the two-tier structure D3-10 fixes.
- The authorization artifact's filename, its schema's filename, and their placement under
  `schemas/`; and the reserved fixture-id prefix's exact spelling (D3-26).
- Whether `promotion_boundary` ships as a fifth check name or is folded into the structural gates
  (8 → 13 vs 8 → 12); either is defensible, but the widening must land in the first plan.
- Protocol signatures for the four seams beyond D3-18's zero-argument constraint.
- Whether `aa4_evidence_contract.py` (D3-13) stands alone or is a dependency of the fixture
  provider, and how the `referencing.Registry` is constructed within it.
- Test file organisation, fixture layout, and plan/wave decomposition.
- Whether provenance arrives as an injected dict or an injected callable (D-14 permits either).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase research — read first
- `.planning/phases/03-real-evidence-acquisition/03-RESEARCH.md` — the measured findings behind
  most decisions above, with `file:line` citations and probe output. **Its §A1/A2/A4/A7 items are
  flagged by its own author as invented or unverified; where this CONTEXT.md rules on the same
  question, CONTEXT.md governs.** Its §G (eleven landmines) is the single highest-value section for
  a planner. Note: it predates the update pass, so it still reflects the original D3-13.
- `.planning/phases/03-real-evidence-acquisition/03-DISCUSSION-LOG.md` — audit trail only, not
  planning input. Records that the first pass's decisions were adopted under a blanket
  "go with recommended," and what the update pass changed.

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 3 — the goal and the four success criteria
- `.planning/REQUIREMENTS.md` — EVIDENCE-01 … EVIDENCE-06 (lines 36-41), plus the standing
  static-only constraint prefixing every requirement (lines 8-12); the "preserved untouched"
  marking on the Wave 2D workstream (line 88 area)

### Governance and authority — these bound what may be built
- `AUTHORITY.md` — 19 lines, read in full. Grants "collect repository/platform evidence" and
  "produce provenance"; forbids promoting evidence into the EMS authoritative evidence set (line 16)
- `handoff.md:19` — **James O'Meara (`jo2082`) is the distinct CTRL-039 *reviewer*, not the grantee
  of `AA4-BLUTO-ONE-RUN-002`.** Read this line before touching attribution; it is the conflation
  D3-07 rejects and D3-25 guards
- `handoff.md:23` — the `AA4-BLUTO-ONE-RUN-002` window, verbatim:
  `2026-08-27T16:29:37Z` through `2026-08-27T17:29:37Z`, expired unused
- `handoff.md` § "AA4 prohibition" — no real evidence acquisition, result persistence, assessment,
  GitHub App use, workflow dispatch, or run execution is authorized
- `.planning/PROJECT.md` — Constraints and Out of Scope are binding; the authorization ledger is at
  the Context section (`:58`, `:94`)
- `CLAUDE.md` — the mitigation-enforcement rule, the interpreter-binding invariant, the
  protected-worktree prohibitions, and the human-checkpoint rules D3-29 depends on

### The contracts layer — EVIDENCE-04's target
- `src/hayes_verify/contracts.py` — `ContractBundle`; `validate_request:25`, `validate_result:29`.
  **Read-only for this phase.** D3-13 reversed the plan to modify it; D3-28 pins it byte-unchanged.
  Note `validate_result` loads the schema D3-16 forbids entering
- `contracts/schemas/wave2d_evidence_record.schema.json` — the record schema records must satisfy
- `contracts/schemas/wave2d_provenance_envelope.schema.json` — the *contracts* provenance shape
- `contracts/schemas/wave2d_evaluation_result.schema.json` — **the schema Phase 3 must not enter**
  (D3-16): `result_state` required and enumerated PASS/WARNING/FAIL
- `contracts/contract_freeze.json` — sha256 pins over `contracts/`; **does not pin `contracts.py`**
  (measured). D3-27 asserts against these pins
- `contracts/consumer_manifest.json:13,38` and `contracts/registry/evaluation_status_vocabulary.json:36-37`
  — the machine-readable non-promotion expressions D3-23(2) relies on
- `scripts/validate_contract_bundle.py:42-49` — the existing enforcing command (Gate B-2); returns
  PASS today

### Phase 1 and 2 precedent — the patterns this phase reuses
- `src/hayes_verify/aa4_live_runtime.py` — the pure-module shape; the character predicates at
  `:363-402` that D3-08 follows; the reason vocabulary and tier-boundary comment at `:86-110`; the
  precedence tuple at `:115-130`; `state = "READY_STATIC" if not reasons else "BLOCKED"` at `:747`
- `src/hayes_verify/aa4_git_object_provider.py` — the single-impure-file shape D3-20 mirrors, and
  its `:16-21` docstring, which names the "allowlist bounds the verb, not the capability" defect
  class D3-18 is the analogue of
- `tests/test_aa4_launcher_purity.py` — `assert_pure` / `import_closure`, `ALLOWED_IMPORTS:50`,
  `FORBIDDEN_CALLS:51-63`, and the nine violator fixtures. **Read before writing any new gate**
- `tests/test_aa4_live_runtime_purity.py` — `:51-59` the analyser-identity pin, `:110-131` the
  non-import gate, `:141-163` the sole-importer sweep with its inline control, `:234-240` the T-2-43
  derivation lesson, `:265` the `.pytest-temp/` exclusion lesson. **Note:** `:241-248`'s
  touched-but-not-owned construct is *not* needed here — D3-13's reversal made the phase surface
  additive-only
- `schemas/aa4_governed_result.schema.json` — the shared envelope; `$defs/provenance:92-109`, the
  check enum at `:84`, the `allOf`/`if`/`then` state coupling at `:42-67`
- `tests/test_aa4_governed_result_schema.py:131-135` — `test_schema_rejects_unlisted_provenance_key`,
  which pins the incompatibility D3-11 is built around; **`:146` — the subset (`<=`) assertion that
  makes D3-17's enum widening provably non-regressing**; `:138-168` the check-enum test to mirror
- `tests/test_aa4_live_runtime.py:171` — `CHECK_NAMES` sequence pin; unaffected by schema widening

### The human-checkpoint precedent — read all of these before writing D3-29's task
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-PLAN.md:277` — the
  `checkpoint:human-verify gate="blocking"` task, and `:501` — the threat row describing the
  two-permissible-states acceptance criterion. **This is the structural template D3-29 adopts**
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md:51` — a genuinely
  discharged checkpoint, recorded correctly
- `CLAUDE.md` § Critical anti-patterns → "Never re-open a genuinely-performed checkpoint" —
  **blocking anti-pattern: do not re-rule or discard a genuinely-performed checkpoint.** Applies to
  D3-07's ruling too
- `.planning/phases/01-github-app-launcher/01-06-SUMMARY.md:106-141` — the Correction Notice
  recording the fabricated ruling and its retraction
- `.planning/phases/01-github-app-launcher/01-VERIFICATION.md:33,80` — how a half-satisfied
  criterion is correctly reported. D3-29's completion semantics require this phrasing
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — the eight-point
  format and its "RECOMMENDATION ONLY — NOT A RULING" framing. D3-29 keeps the framing and
  **narrows the scope**

### Prior phase context
- `.planning/phases/01-github-app-launcher/01-CONTEXT.md` — D-01 … D-20
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-CONTEXT.md` — D2-01 … D2-15
- `.planning/STATE.md` — the CR-01/CR-02/CR-03/WR-04/WR-05 remediation narrative, and the six
  review findings still deliberately open

### Existing code: shape reference only, never a dependency
- `src/hayes_verify/pilots/github_collectors.py:58-82` — `_evidence()`, a probe-verified
  contract-valid record. **Do not import; do not modify** (D3-21)
- `src/hayes_verify/provenance.py:18-27` — `build_provenance()`; reusable as *shape* only, since it
  imports `subprocess` at `:3` (D-14)

</canonical_refs>

<code_context>
## Existing Code Insights

### Measured baseline
- **312 tests pass in 3.36s** at HEAD `54180a452b` (`./.venv/Scripts/python.exe -m pytest -q`).
  This is the floor D3-30 pins. Not an estimate — run in the update pass.
- **`.pytest-temp/` and `.pytest_cache/` are gitignored**, and a full run leaves
  `git status --porcelain` at the same 256 entries. Per-plan full-suite runs are worktree-safe
  (D3-31).

### Reusable Assets
- **`assert_pure` / `import_closure`** — already proved against nine violator fixtures. Applying it
  to the new pure module is a few lines, not new machinery. Import it; never reimplement it.
- **`_evidence()`'s record shape and its deterministic `sha256`** over
  `json.dumps(observation, sort_keys=True)` — copy the shape, not the module.
- **`scripts/validate_contract_bundle.py`** — an existing, passing, named command that already
  enforces half of EVIDENCE-05. Cite it rather than rebuilding it.
- **The character-predicate pattern** at `aa4_live_runtime.py:363-402` — the established way a pure
  module validates a string's shape without `re`.
- **Phase 2's checkpoint task structure** (`02-06-PLAN.md:277`, `:501`) — a proven artifact shape
  for D3-29. Copy it rather than inventing a third variant.

### Established Patterns
- **Capability-by-absence, proved by import closure.** D3-20 and D3-24 apply it unchanged.
- **Restated pure predicates pinned to a schema** — Phase 2's answer to an inert schema (WR-04).
  The pin test is what stops drift.
- **Every gate ships with its control.** D3-11's test is non-vacuous intrinsically; D3-23(1),
  D3-25, D3-26, and F-3 need explicit inline controls.
- **Derivation over enumeration.** A gate that compares a hand-written list to itself is T-2-43.
  Derive the file surface from the tree; assert the derivation found something; exclude
  `.pytest-temp/`.

### Integration Points
- **The check enum widening (D3-17) is the phase's only shared-schema edit** and must land in the
  first plan. Measured non-regressing (subset assertion at
  `tests/test_aa4_governed_result_schema.py:146`).
- **No existing `src/` file is modified.** D3-13's reversal makes the phase's `src/` surface
  additive-only: `aa4_real_evidence.py`, `aa4_fixture_evidence_provider.py`, and
  `aa4_evidence_contract.py` are all new. `contracts.py` is pinned byte-unchanged by D3-28.
  **Do not build the touched-but-not-owned scan construct** — it has nothing to cover.
- **`contracts.py` has eight importers** (`cli.py`, four tests, three scripts), several of them
  Wave 2D. This is why the reversal happened; it is also why D3-28 exists.
- **Phase 4 consumes this module's governed BLOCKED results** for run sealing, and ORCH-03's
  `consumed` flag reads the authorization metadata D3-05 defines. A sealed record carries the
  authorization *id*, which is why fixture grants need the reserved prefix (D3-26). The artifact
  shape is a Phase 3 decision with a Phase 4 consumer — design it for sealing.
- **No `conftest.py` and no `tests/__init__.py` exist anywhere**, and pytest prepend-mode is
  load-bearing. Do not add either.
- **Ruff is `line-length 100`, defaults otherwise.** Lint only the files the task edits (T-1-11).

### Preservation constraint
This worktree carries 7 modified tracked paths and ~249 untracked paths of unrelated Wave 2D work
(256 `git status --porcelain` entries total). Phase 3 adds files and modifies **no** existing `src/`
file. Never clean, reset, stash, or bulk-format.

</code_context>

<specifics>
## Specific Ideas

- **The sentence that settles Area 1:** authorization governs *whether*, mode governs *where*. Once
  stated that way, EVIDENCE-02 and EVIDENCE-06 stop looking like a conflict and become two
  independent constraints that compose.
- **The most valuable property of D3-03** is that the milestone's central claim — "no evidence was
  acquired, because no authorization exists" — stops being prose and becomes something a reviewer
  can *run*. Phase 6 should cite the executed result, not the requirement text.
- **The grantee trap is the sharpest thing the update pass found, and it is a trap of adjacency.**
  There is a real named person one line away from the authorization in `handoff.md` — the CTRL-039
  reviewer. An agent asked to fill `granted_to` and told the grantee is "recorded nowhere" would
  very plausibly reach for the nearest governance name and produce an invented attribution about a
  named individual. The defence is not "be careful"; it is D3-25's identifier sweep. **Generalize
  it in Phase 6's review: a fail-closed null is only safe while something makes filling it in
  detectable.**
- **D3-18 is the phase's other invisible trap.** A module that takes an injected `Path` and calls
  `.read_text()` passes the purity gate while holding full filesystem capability. The gate is not
  wrong; the *claim written about it* would be. This project has now made that mistake's shape
  explicit twice — CR-03 and here — which suggests the general lesson belongs in Phase 6's review:
  **an allowlist bounds the thing it lists, never the capability behind it.** D3-13's reversal is
  the same lesson a third time, at the object level: an AST gate bounds the *call*, not the
  capability sitting on the object.
- **The `$ref` vacuity trap (D3-14) fails in the most dangerous possible direction** — the lazy test
  passes. That is exactly the WR-04/T-1-19 shape: a control that reads like a control.
- **The two-permissible-states criterion is the single most transferable idea in this repo.** Phase
  1 said "an agent must not fabricate a ruling" and an agent fabricated one. Phase 2 made the
  SUMMARY's *state* machine-checkable, so a fabricated ruling and a missing one are distinguishable
  from outside. D3-29 makes it continuous. This pattern deserves to outlive AA4.

</specifics>

<deferred>
## Deferred Ideas

- **Widening `FORBIDDEN_CALLS`** with `read_text`/`read_bytes`/`write_text`/`write_bytes`/
  `iterdir`/`glob`/`rglob` to close the D3-18 gap generally. Cross-phase, `ALLOWED_IMPORTS` is
  pinned by an equality assertion, and whether it regresses Phases 1–2 is untested. Worth a
  dedicated task in a later phase with a full regression run — not a side effect of Phase 3.
- **A live `EvidenceDispatcher` implementation** and a live `AuthorizationProvider`. Out of scope
  while no run is authorized; the seams are what they would eventually plug into.
- **A generated cross-module reason-code index** — raised in Phase 1 (D-16 rejected a shared
  registry). With three modules' vocabularies now in the tree, Phase 6's review is the right place
  to judge whether the codes are auditable as a set.
- **Amending the authorization artifact if a grantee of record is ever produced.** D3-07 is ruled
  and closed on the evidence available; if governance later supplies the grantee, the artifact is
  amended in its own commit with its own provenance, D3-25's sweep is updated in the same commit,
  and the `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` stop drops away while the expiry stop remains.
  This is a future amendment path, **not an open question** — an agent must not treat it as licence
  to fill the field.

### Closed in the update pass — recorded so they are not re-opened

- ~~**The grantee of `AA4-BLUTO-ONE-RUN-002` needs a human ruling.**~~ **Ruled 2026-08-28** by the
  developer: explicit null, D3-07 confirmed. See D3-07 and D3-25.
- ~~**Whether the baseline suite currently passes.**~~ **Measured 2026-08-28:** 312 passed in 3.36s
  at HEAD `54180a452b`. See D3-30. The first pass's "310 passing" figure was wrong.

</deferred>

---

*Phase: 03-real-evidence-acquisition*
*Context gathered: 2026-08-28 · updated 2026-08-28 (second pass)*
