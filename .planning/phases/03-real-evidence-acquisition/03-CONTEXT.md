# Phase 3: Real Evidence Acquisition - Context

**Gathered:** 2026-08-28
**Status:** Ready for planning

<domain>
## Phase Boundary

A single governed evidence-acquisition surface — `aa4_real_evidence.py` — that stamps provenance on
every record, validates records against the **existing** contracts layer, refuses to acquire without
an active, unexpired, attributable one-run authorization, returns a governed BLOCKED (never an
inferred PASS or FAIL) when authorization is absent or expired, never promotes evidence into the EMS
authoritative set, and in static mode produces records only from committed local fixtures with no
network reach.

Requirements: EVIDENCE-01 … EVIDENCE-06.

**Two decisive scouting findings that shaped this phase.**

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
- **D3-07:** **Attribution is recorded as explicitly absent — the grantee is not invented.**
  `AA4-BLUTO-ONE-RUN-002`'s grantee is recorded nowhere in the repository, and EVIDENCE-02 requires
  an *attributable* authorization. The schema requires the `granted_to` key to be **present** but
  permits an explicit `null`, so a missing key is malformed (tier 1) while an explicit null is
  verified-unattributable (tier 2). The 002 record therefore blocks on **both**
  `EVIDENCE_AUTHORIZATION_EXPIRED` and `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`, and D-07 means both
  are reported. That is the truthful record. **Open item for a human ruling** — see `<deferred>`.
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
- **D3-13:** **`ContractBundle` gains `validate_evidence()`**, with a `referencing.Registry` so the
  `$ref` to the provenance envelope resolves. `contract_freeze.json` pins the *schemas'* sha256, not
  `contracts.py`, so `contracts/` stays byte-unchanged and
  `scripts/validate_contract_bundle.py --root .` still returns PASS. **Guard, and it is not
  optional:** `contracts.py` thereby joins the Phase 3 file surface as a *touched-but-not-owned*
  file and must appear in the derived scan set — the `PHASE_TWO_FILES_TOUCHED_SHARED` analogue at
  `tests/test_aa4_live_runtime_purity.py:241-248`, which exists precisely because omitting such a
  file **is** threat T-2-43.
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
  result, and the plan should say so where a reviewer will read it.)
- **D3-17:** **The check-name enum widens 8 → 13 in the phase's *first* plan**, before any module
  emits a record — otherwise every record fails schema validation and the failure surfaces late.
  This is the exact Phase 1 → Phase 2 precedent (`d81c3ea51e` created 4; `85c5796f8d` widened 4 → 8).
  Proposed names: `authorization`, `provenance_stamp`, `contract_conformance`, `evidence_source`,
  `promotion_boundary`. Ship the mirror of `test_phase_two_check_names_validate`. The `module`
  pattern `^aa4_[a-z0-9_]+$` and the `state` enum need no change.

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
  outside `ALLOWED_IMPORTS`.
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
     still returns PASS and `contracts/` is byte-unchanged. Pair with D-01's
     `git diff --quiet -- pyproject.toml`.
  4. **A `checkpoint:human-verify`** for the part no test can settle. Criterion 3 says "code
     inspection confirms," and per `CLAUDE.md` that is never satisfied by agent-authored text and
     never auto-approvable. An agent may prepare the recommendation — `01-INSPECTION-RECOMMENDATION.md`'s
     eight-point format is the model — it may not record the ruling.
- **D3-24:** **Zero-network proof follows D-19: import-graph assertion, not monkeypatching** —
  there is no call site to patch.
  - **Gate F-1** `test_real_evidence_import_closure_is_allowlisted` — `assert_pure` imported from
    `test_aa4_launcher_purity`, **never reimplemented**, plus the copy of
    `test_purity_analyser_is_the_launcher_gates_analyser` so a future "fix" that pastes a local
    analyser copy fails loudly.
  - **Gate F-2** `test_phase_three_network_capable_imports_are_confined` — over the derived Phase 3
    surface, no file imports any of `subprocess`, `socket`, `http`, `urllib`, `requests`, `httpx`,
    `ftplib`, `telnetlib`, `smtplib`, `asyncio`. **This is strictly stronger than Phase 2's sweep**,
    which could only confine `subprocess` to one file: Phase 3's impure provider is filesystem-only
    and needs none of them, so the phase can assert the absence outright. Take the stronger claim.
  - **Gate F-3** `test_every_record_source_is_a_declared_local_fixture` — derived from the fixture
    directory and compared, with a positive assertion that the derivation found something, plus an
    inline control where a synthetic record with `source: "github:OscarMackJr/bluto"` must be
    reported as an offender.

### Carried forward from Phases 1 and 2 — locked, not re-litigated

- **D-01** zero new dependencies; `pyproject.toml` stays byte-unchanged. (`jsonschema` and
  `referencing` are already present.)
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
  `schemas/`.
- Whether `promotion_boundary` ships as a fifth check name or is folded into the structural gates
  (8 → 13 vs 8 → 12); either is defensible, but the widening must land in the first plan.
- Protocol signatures for the four seams beyond D3-18's zero-argument constraint.
- Test file organisation, fixture layout, and plan/wave decomposition.
- Whether provenance arrives as an injected dict or an injected callable (D-14 permits either).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Phase research — read first
- `.planning/phases/03-real-evidence-acquisition/03-RESEARCH.md` — the measured findings behind
  every decision above, with `file:line` citations and probe output. **Its §A1/A2/A4/A7 items are
  flagged by its own author as invented or unverified; where this CONTEXT.md rules on the same
  question, CONTEXT.md governs.** Its §G (eleven landmines) is the single highest-value section for
  a planner.

### Phase scope and requirements
- `.planning/ROADMAP.md` § Phase 3 — the goal and the four success criteria
- `.planning/REQUIREMENTS.md` — EVIDENCE-01 … EVIDENCE-06 (lines 36-41), plus the standing
  static-only constraint prefixing every requirement (lines 8-12)

### Governance and authority — these bound what may be built
- `AUTHORITY.md` — 19 lines, read in full. Grants "collect repository/platform evidence" and
  "produce provenance"; forbids promoting evidence into the EMS authoritative set (line 16)
- `handoff.md:23` — the `AA4-BLUTO-ONE-RUN-002` window, verbatim:
  `2026-08-27T16:29:37Z` through `2026-08-27T17:29:37Z`, expired unused
- `.planning/PROJECT.md` — Constraints and Out of Scope are binding; the authorization ledger is at
  the Context section
- `CLAUDE.md` — the mitigation-enforcement rule, the interpreter-binding invariant, the
  protected-worktree prohibitions, and the human-checkpoint rules D3-23(4) depends on

### The contracts layer — EVIDENCE-04's target
- `src/hayes_verify/contracts.py` — `ContractBundle`; `validate_request:25`, `validate_result:29`,
  **no `validate_evidence`**. D3-13 adds one
- `contracts/schemas/wave2d_evidence_record.schema.json` — the record schema records must satisfy
- `contracts/schemas/wave2d_provenance_envelope.schema.json` — the *contracts* provenance shape
- `contracts/schemas/wave2d_evaluation_result.schema.json` — **the schema Phase 3 must not enter**
  (D3-16): `result_state` required and enumerated PASS/WARNING/FAIL
- `contracts/contract_freeze.json` — sha256 pins over `contracts/`; do not edit anything it pins
- `contracts/consumer_manifest.json:13,38` and `contracts/registry/evaluation_status_vocabulary.json:36-37`
  — the machine-readable non-promotion expressions D3-23(2) relies on
- `scripts/validate_contract_bundle.py:42-49` — the existing enforcing command; returns PASS today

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
  derivation lesson, `:241-248` the touched-but-not-owned construct D3-13 requires
- `schemas/aa4_governed_result.schema.json` — the shared envelope; `$defs/provenance:92-109`, the
  check enum at `:84`, the `allOf`/`if`/`then` state coupling at `:42-67`
- `tests/test_aa4_governed_result_schema.py:131-135` — `test_schema_rejects_unlisted_provenance_key`,
  which pins the incompatibility D3-11 is built around; `:138-168` the check-enum test to mirror
- `.planning/phases/01-github-app-launcher/01-CONTEXT.md` — D-01 … D-20
- `.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-CONTEXT.md` — D2-01 … D2-15
- `.planning/phases/01-github-app-launcher/01-INSPECTION-RECOMMENDATION.md` — the eight-point
  inspection format, the model for D3-23(4)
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

### Reusable Assets
- **`assert_pure` / `import_closure`** — already proved against nine violator fixtures. Applying it
  to the new pure module is a few lines, not new machinery. Import it; never reimplement it.
- **The `PHASE_TWO_FILES_TOUCHED_SHARED` construct** (`tests/test_aa4_live_runtime_purity.py:241-248`)
  — the exact pattern D3-13 needs for `contracts.py`.
- **`_evidence()`'s record shape and its deterministic `sha256`** over
  `json.dumps(observation, sort_keys=True)` — copy the shape, not the module.
- **`scripts/validate_contract_bundle.py`** — an existing, passing, named command that already
  enforces half of EVIDENCE-05. Cite it rather than rebuilding it.
- **The character-predicate pattern** at `aa4_live_runtime.py:363-402` — the established way a pure
  module validates a string's shape without `re`.

### Established Patterns
- **Capability-by-absence, proved by import closure.** D3-20 and D3-24 apply it unchanged.
- **Restated pure predicates pinned to a schema** — Phase 2's answer to an inert schema (WR-04).
  The pin test is what stops drift.
- **Every gate ships with its control.** Phase 2's gates ship both positive and negative controls;
  D3-11's test is non-vacuous intrinsically, D3-23(1) and F-3 need explicit inline controls.
- **Derivation over enumeration.** A gate that compares a hand-written list to itself is T-2-43.
  Derive the file surface from the tree; assert the derivation found something.

### Integration Points
- **The check enum widening (D3-17) is a shared-schema edit** and must land in the first plan.
- **`contracts.py` is the one existing `src/` file this phase modifies** (D3-13) — it must appear in
  the derived scan surface and in the plan's `files_modified`.
- **Phase 4 consumes this module's governed BLOCKED results** for run sealing, and ORCH-03's
  `consumed` flag reads the authorization metadata D3-05 defines. The artifact shape is a Phase 3
  decision with a Phase 4 consumer — design it for sealing.
- **No `conftest.py` and no `tests/__init__.py` exist anywhere**, and pytest prepend-mode is
  load-bearing. Do not add either.
- **`.pytest-temp/` is inside the repository and gitignored**, and has already bitten once
  (`test_aa4_live_runtime_purity.py:265`) — any tree-derived file surface must exclude it.
- **Ruff is `line-length 100`, defaults otherwise.** Lint only the files the task edits (T-1-11).

### Preservation constraint
This worktree carries 7 modified tracked paths and ~248 untracked paths of unrelated Wave 2D work.
Phase 3 adds files and modifies exactly one existing `src/` file. Never clean, reset, stash, or
bulk-format.

</code_context>

<specifics>
## Specific Ideas

- **The sentence that settles Area 1:** authorization governs *whether*, mode governs *where*. Once
  stated that way, EVIDENCE-02 and EVIDENCE-06 stop looking like a conflict and become two
  independent constraints that compose.
- **The most valuable property of D3-03** is that the milestone's central claim — "no evidence was
  acquired, because no authorization exists" — stops being prose and becomes something a reviewer
  can *run*. Phase 6 should cite the executed result, not the requirement text.
- **D3-18 is the phase's sharpest trap and it is invisible.** A module that takes an injected `Path`
  and calls `.read_text()` passes the purity gate while holding full filesystem capability. The gate
  is not wrong; the *claim written about it* would be. This phase has now made that mistake's shape
  explicit twice — CR-03 and here — which suggests the general lesson is worth stating in Phase 6's
  review: **an allowlist bounds the thing it lists, never the capability behind it.**
- **The `$ref` vacuity trap (D3-14) fails in the most dangerous possible direction** — the lazy test
  passes. That is exactly the WR-04/T-1-19 shape: a control that reads like a control.

</specifics>

<deferred>
## Deferred Ideas

- **The grantee of `AA4-BLUTO-ONE-RUN-002` — needs a human ruling, not an invention.** EVIDENCE-02
  requires an *attributable* authorization, and the grantee is recorded nowhere in the repository.
  D3-07 records attribution as explicitly absent, which is truthful and fail-closed. If governance
  can supply the grantee of record, the committed artifact is amended in its own commit with its own
  provenance, and the `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` stop drops away while the expiry stop
  remains. **The planner should raise this as a `checkpoint:human-verify` rather than let an agent
  fill the field.**
- **Widening `FORBIDDEN_CALLS`** with `read_text`/`read_bytes`/`write_text`/`write_bytes`/
  `iterdir`/`glob`/`rglob` to close the D3-18 gap generally. Cross-phase, `ALLOWED_IMPORTS` is
  pinned by an equality assertion, and whether it regresses Phases 1–2 is untested. Worth a
  dedicated task in a later phase with a full regression run — not a side effect of Phase 3.
- **A live `EvidenceDispatcher` implementation** and a live `AuthorizationProvider`. Out of scope
  while no run is authorized; the seams are what they would eventually plug into.
- **A generated cross-module reason-code index** — raised in Phase 1 (D-16 rejected a shared
  registry). With three modules' vocabularies now in the tree, Phase 6's review is the right place
  to judge whether the codes are auditable as a set.
- **Whether the baseline suite currently passes.** The research flagged this as unmeasured, but
  attributed it to HEAD being a `wip` commit; HEAD is actually
  `9e0cdc45e6 docs(02): SEC-12 — reconcile the threat registers with what the code enforces`. The
  caution stands on its own — nobody has run the suite since the Phase 2 security work — so the
  phase's first wave should measure the baseline rather than assume 310 passing.

</deferred>

---

*Phase: 03-real-evidence-acquisition*
*Context gathered: 2026-08-28*
