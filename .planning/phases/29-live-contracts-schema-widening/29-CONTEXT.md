# Phase 29: Live Contracts (Schema Widening) - Context

**Gathered:** 2026-09-28
**Status:** Ready for planning

<domain>
## Phase Boundary

Contracts only. Phase 29 gives the live DEMO-1B run its own closed contracts: a live target contract
that admits exactly the ruled GitHub target tuple, and a live assessment-package schema that admits
exactly one live source marker. Every fixture (DEMO-1A) contract must keep validating, and keep
refusing, exactly what it did before, and it stays byte-identical. The phase ends at a blocking
human contract-review gate (LCONTRACT-01, LCONTRACT-02; ROADMAP Phase 29 criteria 1-3).

Out of scope: any transport, HTTP client, credential handling, provider or live acquisition code
(Phase 30), and any live action at all (CLAUDE.md § Scope; the run waits for Phase 31's go/no-go
gate).

</domain>

<decisions>
## Implementation Decisions

All selections below are the developer's own. Each was asked through the orchestrator's
AskUserQuestion in the main session on 2026-09-28, and 29-DISCUSSION-LOG.md holds the verbatim
record.

### Certification impact
- **D29-01: Separate demo1b schemas.** `schemas/demo1a_assessment_package.schema.json`,
  `schemas/demo1a_target_contract.schema.json` and `src/hayes_verify/demo1a_contracts.py` stay
  **byte-identical**. `docs/demo1a/DEMO_1A_CERTIFICATION.json` pins their git blobs, and
  `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head`
  fails on any byte change, so DEMO-1A stays certified untouched. The live contracts are new
  `schemas/demo1b_*` files. LCONTRACT-01/02 are met by the demo1b pair together with negative
  controls run against both pairs.
- **D29-02: The live package mirrors the fixture package.** The demo1b live package schema has the
  demo1a package shape field for field. It differs only at declared paths: the source marker, the
  `package_kind` const, and `target_binding.target_contract` pointing at the demo1b live target
  contract, plus whatever the live target contract itself needs (D29-07..09). A named test proves
  that the two schemas differ at exactly the declared paths and nowhere else. This is Q6's "live
  mirror of fixture shape".
- **D29-03: The demo1a schemas' descriptions are left untouched**, including the sentence that a
  live kind is "a contract change for a later phase's own review". The demo1b schemas' descriptions
  cite the demo1a schemas and name Phase 29 as that later review.

### Marker and live package
- **D29-04: The live marker is `live_github_api:`.** It is the single live member of the closed set.
  It keeps the same rules as `fixture:`: a non-empty tail with no whitespace or control characters,
  `maxLength` 400, and the shared `no_control_characters` `$ref`.
- **D29-05: One marker covers both live providers.** The repository and platform (EMS-CTRL-022/042)
  records both use `live_github_api:`; the path after the prefix tells them apart.
- **D29-06: Cross-marker refusal is enforced by schema, in both directions.** The demo1b package
  schema admits only `live_github_api:` and the demo1a schema admits only `fixture:`. Negative
  controls validate a cross-marked record against each schema and assert that it is rejected. No
  code gate is added in this phase.
- **D29-07: The live package's `package_kind` const is `DEMO1B_LIVE_ASSESSMENT_PACKAGE`**, and the
  new schema's `schema_version` starts at `1.0.0`.

### Target tuple references
- **D29-08: The authorization reference points at the ruling itself; no ID is minted.** It is pinned
  as consts: the record path
  `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md`, the
  ruling commit `e92a5c7ad69653a36d3b977fa19e79033edbba5c` ("docs(27-09): record the developer's
  rulings at the DEMO-1B closing review gate"), and the item ids `AUTHZ` and `SCOPE`. No
  authorization ID was ever assigned, and none is invented.
- **D29-09: The owner-approval reference uses the same record and ruling commit plus item id
  `OWNER`**, as consts. The verbatim approval text stays in the record and is not copied into the
  schema.
- **D29-10: The repository is spelled as three consts.** They are `repository_host: github.com`,
  `repository_owner: oscarmackjr-twg` and `repository_name: RiskMVP`, not a URL, so that Phase 30's
  path allowlist (TRANSPORT-03) does not parse a URL. The commit is the ruled
  `42aa362c76980a934fbaa470e603b48c7ef4b0b7` as a const: the 27 gate's `SHA` item, re-read from
  the record and never typed from memory. `additionalProperties: false` holds at every object level.
  The live contract also carries distinct `contract_kind` and `authority_domain` consts, so that no
  live contract can validate as a fixture contract and no fixture contract as a live one; the planner
  names them.

### Contract review gate
- **D29-11: The phase ends at a blocking gate with one item per contract, as in Phase 21.** A review
  packet lists every newly admitted shape and every refusal with its **named test function** and
  its **observed RED evidence**. The phase stops at a single `checkpoint:human-verify
  gate="blocking"`, where the orchestrator asks one item per contract (the live target contract and
  the live package schema) through its own AskUserQuestion, and records each answer verbatim and
  committed alone before any tracking write. The gate is never auto-approved and never answered by
  a subagent. Phase 30 does not start until it is ruled; a partial ruling closes only its own item.
- **D29-12: The phase runs unattended up to that gate** (the D28-14 pattern). Execution stops early
  only for something that needs the developer's ruling: a forced change to an existing assertion,
  an edit to an off-limits file, or a review loop that keeps producing new Criticals inside prior
  fixes.

### Claude's Discretion
- The exact demo1b file names (for example `schemas/demo1b_live_target_contract.schema.json` and
  `schemas/demo1b_live_assessment_package.schema.json`). `schemas/demo1b_live_source.schema.json`
  was reserved as a name by Phase 28's transport-path patterns and may be used or not.
- Whether the demo1b schemas `$ref` the demo1a shared `$defs` or copy them. Either way, D29-02's
  structural-equality test is what enforces "no drift".
- How the new schemas are loaded, and where: a new demo1b module, never an edit to
  `demo1a_contracts.py` (D29-01).
- The layout of negative-control fixtures, as long as it creates nothing under
  `tests/fixtures/demo1a/` or `schemas/demo1a_*`.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Requirements and scope
- `.planning/REQUIREMENTS.md` § LCONTRACT-01, LCONTRACT-02 — the two requirements.
- `.planning/ROADMAP.md` § Phase 29 — goal and success criteria 1-3.
- `CLAUDE.md` § Scope, § Scope amendment (v4.1), § Threat models, § Human checkpoints, § Environment
  invariants — binding throughout.
- `.planning/v4.1-MILESTONE-START-RULINGS.md` — Q1-Q11; in particular Q6 (live mirror of the
  fixture shape) and Q7 (the live platform provider).
- `.planning/research/v4.1/SUMMARY.md` (~:152-157, ~:237-240) — "widen, never loosen"; the
  `live_github_api:` proposal; review like Phase 21.

### The ruled target (values the contract pins)
- `.planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md` — items
  `TARGET`, `SHA`, `OWNER`, `AUTHZ` and `SCOPE`, recorded at commit `e92a5c7ad6`.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md` — TRANSPORT
  "Proceed to transport" (commit `68e88ab4f3`), which authorises Phases 29-31 to build and prove
  the transport offline.

### The contracts being mirrored (read-only; byte-identical after this phase)
- `schemas/demo1a_assessment_package.schema.json` — the `source` pattern `^fixture:[^ \t\r\n]+$`
  (~:168-174), the `package_kind` const (~:24), and `target_binding.target_contract` `$ref` (~:134).
- `schemas/demo1a_target_contract.schema.json` — the consts `authority_domain`
  `DEMO_1A_FIXTURES_ONLY` (~:12) and `repository_kind` `FIXTURE_REPOSITORY` (~:19); the
  `repository_name` pattern; `additionalProperties: false`.
- `src/hayes_verify/demo1a_contracts.py` — schema loading and validators (not to be edited).

### Pins that must stay green
- `docs/demo1a/DEMO_1A_CERTIFICATION.json` and `tests/test_demo1a_certification.py` — schema blob
  and digest pins.
- `src/hayes_verify/demo1a_checkpoint_ancestry.py` `PHASE_TWENTY_ONE_DEMO1A_PATHS` — lists both
  demo1a schemas.
- `tests/test_demo1a_phase28_governance.py` — `TRANSPORT_LIVE_PATH_PATTERNS` (includes
  `schemas/demo1b_*.json` and `tests/test_demo1b_*.py`); its history window is bounded at
  `PHASE_TWENTY_EIGHT_CLOSE_COMMIT` (`672f31e9d7`), so Phase 29 commits do not disturb it.
- `tests/test_demo1a_profile_ancestry.py` T-23-52 — every `tests/test_demo1a_*.py` at HEAD must be
  declared (DI-28-03-01). **Name new tests `tests/test_demo1b_*.py`** to stay outside it; a new
  `test_demo1a_*` file needs a declaration there.

### The review-gate precedent
- `.planning/phases/21-contracts-the-contracts-review-gate/21-CHECKPOINT-CONTRACTS-REVIEW.md` and
  `21-REVIEW-PACKET.md` (§C1 ~:72; "Every constraint, its named test and where it fired RED" ~:89)
  — the one-item-per-contract blocking review that D29-11 mirrors.
- `.planning/phases/28-w1-diagnosis-blocking-ruling/28-05-PLAN.md`, `28-06-PLAN.md`,
  `tests/test_demo1a_w1_gate_record.py` — the most recent gate mechanics: pinned constants, an
  unruled skeleton, the orchestrator asking, the record committed alone, and a K..T tracking-order
  check.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `hayes_verify.demo1a_contracts.load_schema` and the validators (~:87, :142, :243) — the loading
  and validation pattern to mirror in a demo1b module (D29-01 forbids editing this one).
- The demo1a schemas' shared `$defs` (commit_sha, no_control_characters, …) — `$ref` targets or
  copy sources for the demo1b schemas.
- `tests/test_demo1a_target_contract_schema.py` and `tests/test_demo1a_assessment_package_schema.py`
  — the named-test-per-constraint and negative-control style to mirror.

### Established Patterns
- Every admitted shape and every refusal has its own named test, with RED evidence recorded before
  GREEN (Phase 21).
- `additionalProperties: false` at every object level, plus closed consts.
- The `fixture:` prefix appears in code in three places (`demo1a_evidence_acquisition.py:125`,
  `demo1a_repository_evidence_provider.py:100`, `demo1a_platform_evidence_provider.py:68`). Phase 29
  does not touch them; Phase 30's live providers are the counterpart.

### Integration Points
- Phase 30's live providers emit `live_github_api:`-marked records into a
  `DEMO1B_LIVE_ASSESSMENT_PACKAGE` that validates against the demo1b schema. Phase 31's go/no-go and
  the run consume the demo1b live target contract.

</code_context>

<specifics>
## Specific Ideas

- Standing hazards carried over from Phase 28 (28-01-PLAN.md § H1-H12) still bind:
  `./.venv/Scripts/python.exe` only; no banned git verbs; one pytest process at a time; background
  runs over 60 s; LF only; `git add --` with explicit paths only; porcelain stays 265; no tracking
  helpers; tracking written by hand.
- Mutation discipline: a new check needs a positive control that goes red on a synthetic bad input,
  and a check must never return "no problems" on unparseable input. Phase 28 needed four review
  rounds to learn this.

</specifics>

<deferred>
## Deferred Ideas

- Still held for the developer from Phase 28, not decided here: the R3-WR-01 follow-on (the unused,
  subject-aware `is_phase_twenty_eight_commit`), WR-09 (`_drive_fixture_run` admission), review of
  `ALLOWED_HAYES_ATTRIBUTES`, and DI-28-SUITE-01 (whether the four reflog tests read the supersession
  record or stay red, disclosed).
- The transport client shape, credential form, platform endpoint and what counts as "started"
  (Q6-Q9) belong to Phases 30-31.

</deferred>

---

*Phase: 29-live-contracts-schema-widening*
*Context gathered: 2026-09-28*
