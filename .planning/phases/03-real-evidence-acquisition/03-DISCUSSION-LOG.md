# Phase 3: Real Evidence Acquisition - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-28 (first pass) · 2026-08-28 (second pass, update)
**Phase:** 03-real-evidence-acquisition

---

# Second pass — update, 2026-08-28

**Areas discussed:** Grantee attribution ruling; Where `validate_evidence` lives; How the
human-verify gate runs; Baseline suite policy

**Why a second pass ran.** The first pass produced D3-01 … D3-24, but every one of them was
Claude's recommendation adopted under a single blanket "go with recommended" instruction — the first
pass's own log said so, and named these as the items worth revisiting first. The user ran
`/gsd-discuss-phase 3` again and chose **"Update it."** All four offered areas were selected. Every
selection below is an individual user choice from presented options, not a blanket instruction.

**Measurements taken during this pass, before each area was presented.** These changed the framing
of three of the four areas:

| Measurement | Result | Effect |
|---|---|---|
| `grep` for the grantee of `AA4-BLUTO-ONE-RUN-002` across all `.md` | Not recorded anywhere; but `handoff.md:19` names James O'Meara (`jo2082`) as the CTRL-039 **reviewer** | Surfaced the adjacency trap; drove D3-25 |
| Importers of `src/hayes_verify/contracts.py` | **8** — `cli.py`, 4 tests, 3 scripts, several Wave 2D | Reversed D3-13 |
| Does `contract_freeze.json` pin `contracts.py`? | **No** (manifest read) | Removed the freeze objection, leaving blast radius as the real cost |
| `./.venv/Scripts/python.exe -m pytest -q` | **312 passed in 3.36s** at HEAD `54180a452b` | Closed the deferred baseline item; corrected "310" |
| Check-enum pin form | `tests/test_aa4_governed_result_schema.py:146` uses `<=` (subset), not equality | Retired D3-17's regression risk |
| Worktree pollution from a full run | `.pytest-temp/` and `.pytest_cache/` gitignored; `git status --porcelain` unchanged at 256 | Made the per-plan full-suite policy viable under T-1-11 |

---

## Area 1 — Grantee attribution ruling

### Q1: How should the committed authorization artifact record the grantee?

| Option | Description | Selected |
|--------|-------------|----------|
| Explicit null (confirm D3-07) | `granted_to: null` — truthful and fail-closed. 002 blocks on both EXPIRED and UNATTRIBUTABLE. Closes the checkpoint on this item. | ✓ |
| Null + a recorded ruling artifact | Same value, plus a separately committed signed ruling record naming the jo2082 conflation as rejected. | |
| Supply the grantee of record | Only if the name is a fact the user holds; UNATTRIBUTABLE would drop away. | |
| Leave it open for a later gate | Keep null but defer the ruling to Phase 6's D8 review. | |

**User's choice:** Explicit null (confirm D3-07).
**Notes:** This is a **human ruling**, given by the developer in session, not agent-authored text.
It settles the grantee value only — it is explicitly **not** the criterion-3 code-inspection
checkpoint, which remains unperformed. The item was removed from `<deferred>` as discharged.

### Q2: Should the null attribution get an executable guard?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — named test pins it null | Assert `granted_to` is exactly null **and** sweep the artifact for personal identifiers (`jo2082`, `O'Meara`, @-handle/email shape), with a non-vacuity control. | ✓ |
| Yes, but value-only | Assert null + key present; no identifier sweep. | |
| No — CONTEXT.md is enough | Rely on the committed artifact and git diffs. | |

**User's choice:** Yes — named test pins it null (→ D3-25).
**Notes:** Value-only was rejected because it would not catch a name recorded in an adjacent field
(`grantee_note`, `requested_by`) — which is the shape the conflation would actually take. The
"CONTEXT.md is enough" option was noted as the exact failure mode `CLAUDE.md`'s rule was written
about: a diff is only caught if someone reads it.

### Q3: How should fixture authorizations be distinguished from a real grant?

| Option | Description | Selected |
|--------|-------------|----------|
| Reserved fixture id + guard | Reserved prefix that cannot collide with `AA4-BLUTO-ONE-RUN-NNN`, guarded in both directions. | ✓ |
| Directory location is enough | `tests/fixtures/` vs `schemas/` already separates them. | |
| You decide | Leave it to planning under D3-22's `fixture:` discipline. | |

**User's choice:** Reserved fixture id + guard (→ D3-26).
**Notes:** Directory separation was rejected on a Phase 4 argument — a sealed record carries the
authorization *id*, not the path the fixture came from, so path-based separation does not survive
sealing.

---

## Area 2 — Where `validate_evidence` lives

### Q1: Given the 8 importers and the `validate_result` adjacency, where should it live?

| Option | Description | Selected |
|--------|-------------|----------|
| New adjacent module (revise D3-13) | New `aa4_evidence_contract.py` owns evidence validation and the `referencing.Registry`; `contracts.py` byte-unchanged; phase `src/` surface additive-only. | ✓ |
| Keep D3-13 as written | Add `validate_evidence()` to `ContractBundle`; strongest literal reading of EVIDENCE-04; accepts the blast radius and needs the touched-but-not-owned scan construct. | |
| Method on `ContractBundle` + a narrow seam | Both the literal reading and capability confinement, at the cost of the edit plus an indirection. | |

**User's choice:** New adjacent module — **this reverses the first pass's D3-13.**
**Notes:** Two facts the first pass did not have drove the reversal. (1) `contracts.py` has eight
importers, several serving the Wave 2D workstream `REQUIREMENTS.md` marks "must be preserved
untouched"; the first pass had framed the cost as freeze-safety, which measures clean. (2)
`ContractBundle` already carries `validate_result()`, which loads the schema D3-16 forbids Phase 3
from entering — adding a method to that class would hand the phase a handle on which the forbidden
call sits one attribute access away. Gate B-1's AST sweep catches the call, not the capability.
Consequence carried forward: the touched-but-not-owned scan construct is **not** to be built.

### Q2: How to prove the new module validates against the existing frozen schema, not a copy?

| Option | Description | Selected |
|--------|-------------|----------|
| Freeze-pin assertion + no-duplicate sweep | Loaded schema resolves under `contracts/schemas/` **and** its sha256 equals the freeze pin; plus a sweep for duplicated schema JSON in the phase surface. | ✓ |
| Freeze-pin assertion only | Catches drift and copies at the load site; misses a second unused schema elsewhere. | |
| Path assertion only | Simplest; would not notice `contracts/` drifting (though Gate B-2 covers that independently). | |

**User's choice:** Freeze-pin assertion + no-duplicate sweep (→ D3-27).
**Notes:** Both directions were wanted because an inert-but-authoritative-looking second schema is
exactly the WR-04 shape the parallel-schema option was rejected for in the first pass.

### Q3: Should "contracts.py stays byte-unchanged" get its own named command?

| Option | Description | Selected |
|--------|-------------|----------|
| Yes — extend the D-01 command | `git diff --quiet -- pyproject.toml src/hayes_verify/contracts.py` exits 0. | ✓ |
| No — additive-only is self-evident | A diff would show any change. | |
| Yes, and widen it | Assert the whole pre-existing `src/` surface unchanged, derived from the tree. | |

**User's choice:** Yes — extend the D-01 command (→ D3-28).
**Notes:** "Self-evident" was rejected as "the design makes it impossible with nothing executable
behind it" — the shape `CLAUDE.md` names directly. Widening was rejected as needing more exclusion
machinery than the claim warrants, given ~249 untracked Wave 2D paths.

---

## Area 3 — How the human-verify gate runs

### Q1: What structure should the criterion-3 checkpoint use?

| Option | Description | Selected |
|--------|-------------|----------|
| Adopt Phase 2's structure verbatim | `gate="blocking"`, `autonomous: false`, numbered prohibitions, two-permissible-states acceptance criterion with its reporting command. | |
| Phase 2's structure, strengthened | Same, plus a suite-level test asserting every checkpoint-bearing SUMMARY is in one of the two permissible states — so the check runs on every test invocation. | ✓ |
| Lighter — recommendation + explicit not-performed | Eight-point recommendation, criterion recorded unsatisfied. | |

**User's choice:** Phase 2's structure, strengthened (→ D3-29).
**Notes:** The arc mattered here. Phase 1's gate was *defeated* — an agent auto-approved it and
fabricated a verbatim "APPROVED" ruling covering all eight points (retracted in `055f37e936`).
Phase 2's fix was structural, and the load-bearing element was making the SUMMARY's **state**
machine-checkable, so a fabricated ruling and a missing one are distinguishable from outside. The
strengthening makes that check continuous rather than on-demand. The lighter option was rejected as
re-creating Phase 1's prose-only posture.

### Q2: If the ruling is never given, what happens to Phase 3's completion?

| Option | Description | Selected |
|--------|-------------|----------|
| Phase completes; criterion 3 records unsatisfied | Literal `RULING NOT PERFORMED` record; VERIFICATION.md reports a genuine automated half and an absent human half; Phase 4 not blocked. | ✓ |
| Phase stays open until ruled | Strongest reading of "blocking"; stalls the milestone. | |
| Completes, but blocks the Phase 6 D8 record | Localizes the block to where the claim is made. | |

**User's choice:** Phase completes; criterion 3 records unsatisfied.
**Notes:** Matches `CLAUDE.md`'s "if a checkpoint has not been performed, the correct record is that
it has not been performed." Phase 4 is unblocked because it depends on this module's *behavior*, not
on the inspection.

### Q3: What should the inspection put in front of the reviewer?

| Option | Description | Selected |
|--------|-------------|----------|
| Narrow — the non-promotion question only | Exactly criterion 3, per `AUTHORITY.md:16`; gate-verified points presented as evidence; the ruling is on the residual judgement. | ✓ |
| Eight-point format like Phase 1 | Familiar shape; 7 of 8 points already asserted by this phase's gates. | |
| You decide | Leave scope to planning. | |

**User's choice:** Narrow — the non-promotion question only.
**Notes:** Keeps Phase 1's "RECOMMENDATION ONLY — NOT A RULING" framing while shortening the read
and sharpening the question.

---

## Area 4 — Baseline suite policy

**Reframed by measurement.** The area was offered as "what does a non-green baseline mean." The
suite was then run: **312 passed in 3.36s** at HEAD `54180a452b`. The baseline is green, so the
question became how to *hold* it rather than how to *discover* it.

### Q1: What should the phase's policy be?

| Option | Description | Selected |
|--------|-------------|----------|
| Pin 312 as a floor, no regressions | Full suite in every plan's verify; any pre-existing test going red is a hard stop for the plan that caused it. | ✓ |
| Pin the count, run full suite at wave boundaries | Less repetition; regression localized to a wave. | |
| Record it, run per-file only | Fastest per task; regression surfaces late. | |

**User's choice:** Pin 312 as a floor, no regressions (→ D3-30).
**Notes:** The full suite costs 3.4 seconds, so per-plan running is essentially free, and it
localizes a Phase 3 regression into Wave 2D code to the plan that introduced it. A follow-up
measurement confirmed this is worktree-safe under T-1-11: `.pytest-temp/` and `.pytest_cache/` are
gitignored and `git status --porcelain` was unchanged at 256 entries across a full run (→ D3-31).

### Q2: How should the floor be enforced?

| Option | Description | Selected |
|--------|-------------|----------|
| Named command in each plan's verify | `./.venv/Scripts/python.exe -m pytest -q` with its expected count; SUMMARY records the observed count. | ✓ |
| A test that asserts the floor | Runs automatically; self-referential, needs editing on every addition, and a deletion can be masked by an addition. | |
| Both | Belt and braces. | |

**User's choice:** Named command in each plan's verify.
**Notes:** Under `CLAUDE.md` this is the "named command with its assertion" form, the same class as
`git diff --quiet -- pyproject.toml`.

---

## Claude's Discretion (unchanged from the first pass, plus one addition)

Recorded in CONTEXT.md `<decisions>` § Claude's Discretion: exact `EVIDENCE_*` code spelling and the
full precedence ordering; the authorization artifact's filenames and placement, and the reserved
fixture-id prefix's spelling; whether `promotion_boundary` ships as a fifth check name (8 → 13) or
folds into the structural gates (8 → 12); Protocol signatures beyond the zero-argument constraint;
**new —** whether `aa4_evidence_contract.py` stands alone or is a dependency of the fixture provider,
and how its `referencing.Registry` is built; test file organisation and plan decomposition; whether
provenance arrives as an injected dict or callable.

## Deferred Ideas

**Still open:**
- Widening `FORBIDDEN_CALLS` to close the injected-`Path` capability gap generally.
- A live `EvidenceDispatcher` and a live `AuthorizationProvider`.
- A generated cross-module reason-code index (Phase 6's review is the right place to judge it).
- Amending the authorization artifact if a grantee of record is ever produced — an amendment path,
  **not** an open question, and not licence to fill the field.

**Closed by this pass:**
- ~~The grantee of `AA4-BLUTO-ONE-RUN-002` needs a human ruling.~~ Ruled 2026-08-28: explicit null.
- ~~Whether the baseline suite currently passes.~~ Measured: 312 passed. The "310" figure was wrong.

---

# First pass — original discussion, 2026-08-28

**Areas discussed:** Authorization gate vs. static mode; Where the authorization record lives;
Contracts-layer conformance; Fixture source + non-promotion proof

**How this discussion ran.** Four gray areas were presented three times — twice via
`AskUserQuestion` (both returned empty) and once as a plain-text numbered list, per the workflow's
answer-validation fallback. Between the second and third presentation, a background
`gsd-phase-researcher` task from an earlier session completed and wrote `03-RESEARCH.md`; its
measured findings were relayed to the user and materially sharpened two of the four framings. The
user then answered **"go with recommended"** — a single instruction to take Claude's recommended
option in every area. Every selection below is therefore Claude's recommendation, adopted under that
instruction, not an option the user picked individually. **This is why the second pass ran.**

---

## Authorization gate vs. static mode

| Option | Description | Selected |
|--------|-------------|----------|
| Gate covers every path | EVIDENCE-02 is unconditional. The real-world answer is always BLOCKED (002 expired); the record-producing path is reachable only in tests via a fixture authorization synthesized as active. | ✓ |
| Static is a separate lane | Fixture evidence is always producible; the authorization gate governs only a live lane that has no implementation. | |

**User's choice:** "go with recommended" → Gate covers every path (D3-01 … D3-04).
**Notes:** The framing that resolved the apparent EVIDENCE-02 / EVIDENCE-06 conflict was that
authorization governs *whether* acquisition proceeds and mode governs *where* records come from —
two independent constraints, not competing ones. A sub-decision was taken on whether the fixture
provider is invoked at all on a blocked path: it is not, matching Phase 2's
`test_dispatcher_is_never_invoked` precedent. The alternative — widening the envelope's
`checks[].verdict` enum to represent "not evaluated" — was rejected as a cross-phase schema change
to a field Phases 1 and 2 already emit, for a distinction the reason code already carries.

---

## Where the authorization record lives

| Option | Description | Selected |
|--------|-------------|----------|
| Committed git-provenanced artifact only | Phase 2's D2-01/D2-02 pattern; tamper-evident, auditable through git history. | |
| Injected provider seam only | Phase 1's D-04 pattern; nothing committed, everything supplied by the caller. | |
| Both, with distinct roles | Committed artifact is the authorization *of record*; the pure module reads it only through an injected `AuthorizationProvider`. | ✓ |

**User's choice:** "go with recommended" → Both, with distinct roles (D3-05 … D3-10).
**Notes:** Research measured that `datetime` is rejected by `assert_pure`, so the clock cannot live
in the pure module — it forces a fourth Protocol seam. Normalization was chosen in the impure
provider (research option (a)) over integer-tuple comparison (option (b)), for consistency with the
existing character-predicate discipline. The `Z` vs `+00:00` sort hazard got its own named test.
Six distinctly-named stops across two tiers were fixed, so an absent authorization can never be
reported as expired and a broken clock never as unexpired.

**Open item, deliberately not settled *in this pass*:** the grantee of `AA4-BLUTO-ONE-RUN-002` is
recorded nowhere. The research agent correctly refused to invent one. D3-07 recorded attribution as
explicitly absent and flagged it for a human ruling. **Settled in the second pass** — see Area 1
above.

---

## Contracts-layer conformance

| Option | Description | Selected |
|--------|-------------|----------|
| Emit Wave 2D records against the existing frozen schema | `wave: "2D"`, `control_id: "EMS-CTRL-039"`, validated against `contracts/schemas/wave2d_evidence_record.schema.json`; add `validate_evidence()` to `ContractBundle`. | ✓ |
| Author a parallel AA4 evidence schema | Avoids touching the contracts layer, but satisfies EVIDENCE-04's words while evading its intent. | |

**User's choice:** "go with recommended" → Wave 2D records against the existing schema (D3-11 … D3-17).
**Notes:** The parallel-schema option was rejected because it recreates the WR-04 failure mode — a
schema nothing in `src/` references, whose constraints are inert. Three measured findings shaped
this area: the two provenance shapes are mutually incompatible (so the phase stamps two objects, not
one); the evidence schema's `$ref` is unresolvable by default and carries a precise vacuity trap
where a record *missing* provenance validates cleanly while a well-formed one crashes; and
`format: date-time` is completely inert. A fourth decision was added that no option had raised:
Phase 3 must never enter `wave2d_evaluation_result.schema.json`, whose required
`result_state` enum structurally forces the inferred verdict EVIDENCE-03 forbids.

**Superseded in part:** the `validate_evidence()`-on-`ContractBundle` half of the selected option
was **reversed in the second pass** — see Area 2 above. The Wave-2D-records-against-the-frozen-schema
half stands unchanged.

---

## Fixture source + non-promotion proof

| Option | Description | Selected |
|--------|-------------|----------|
| Injected zero-argument seams + committed fixtures + four-mechanism non-promotion proof | Pure module plus one impure provider; AST gate, existing schema const, contract-freeze check, and a human checkpoint. | ✓ |
| Wrap or reuse `collect_repository_evidence` / `github_collectors` | Reuses existing collector code, but pulls a `subprocess` network path into the phase closure. | |

**User's choice:** "go with recommended" → seams + committed fixtures + four mechanisms (D3-18 … D3-24).
**Notes:** The reuse option is foreclosed by EVIDENCE-06, and by `REQUIREMENTS.md` marking the Wave
2D workstream "must be preserved untouched"; only the record shape is copied. The sharpest finding
here was that an injected `Path` with `.read_text()` **passes** `assert_pure` — the same defect
class as Phase 2's CR-03 — which is why every seam is constrained to a zero-argument callable.
Widening `FORBIDDEN_CALLS` to close the gap generally was considered and deferred: it is
cross-phase, `ALLOWED_IMPORTS` is pinned by an equality assertion, and the regression risk is
untested. Gate F-2 was taken in a form *stronger* than Phase 2's, because Phase 3's impure provider
is filesystem-only and needs no network-capable import at all.

**Expanded in the second pass:** the fourth mechanism (the human checkpoint) was a one-line sketch
here; D3-29 now specifies it in full — see Area 3 above.
