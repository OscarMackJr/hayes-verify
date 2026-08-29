# Phase 3: Real Evidence Acquisition — Research

**Researched:** 2026-08-29
**Repository:** `C:\temp\standars\hayes-verify`, branch `planning/aa4-d8-milestone`, HEAD `9e0cdc45e6c642291360a20a8db716a20fbfc2c8` [VERIFIED: `git rev-parse HEAD`]
**Domain:** Governed evidence acquisition surface, fixture-only, fail-closed
**Confidence:** HIGH on the structural findings (each carries an executable citation); MEDIUM on the recommended module decomposition (design judgement, flagged inline)

## Evidence discipline for this document

Every factual claim below carries either a `file:line` citation or the exact command that produced
it. Claims I could not verify are marked **UNVERIFIED** and say what would be needed. This is not
ceremony: this project has shipped four separate controls whose prose asserted an enforcing
mechanism that did not exist (`CLAUDE.md:17-22`, plus Phase 2's `T-2-43`, `T-2-30`, and the provider
docstring capability/verb conflation at `src/hayes_verify/aa4_git_object_provider.py:16-21`).

**All probe commands in this document were run through `./.venv/Scripts/python.exe`**, per
`CLAUDE.md:66-69`. `sys.executable` was confirmed as
`C:\temp\standars\hayes-verify\.venv\Scripts\python.exe`, not the shadowing sibling worktree.

No file under `src/`, `tests/`, `schemas/`, or `contracts/` was created or modified during this
research. No live action of any kind was performed.

---

## Summary

Phase 3 has **four structural discoveries that change how it must be planned**, all measured today:

1. **The contracts-layer provenance envelope and the Phase 1 governed-result provenance are
   mutually incompatible schemas.** Neither validates as the other. Phase 3 must stamp **two**
   provenance objects — one per record for the contracts layer, one per envelope for the governed
   result — not one shared object. Assuming they are the same thing produces a record that fails
   validation in one direction or the other, guaranteed.
2. **Naively validating an evidence record against the contracts schema raises rather than
   validates.** `Draft202012Validator(evidence_schema).validate(record)` throws
   `_WrappedReferencingError: Unresolvable: wave2d_provenance_envelope.schema.json`, because the
   cross-file `$ref` at `contracts/schemas/wave2d_evidence_record.schema.json:62` has no resolver.
   A `referencing.Registry` is required. **And there is a precise vacuity trap here** — see Pitfall 1.
3. **No structured one-run authorization record exists anywhere in this repository.**
   `AA4-BLUTO-ONE-RUN-002` exists only as narrative prose in Markdown. Phase 3 must *define* the
   authorization record shape; it cannot consume an existing one.
4. **The frozen contracts evaluation-result schema structurally cannot express a governed
   non-verdict.** `result_state` is required and enumerated `["PASS","WARNING","FAIL"]`. Therefore
   Phase 3 must never emit a `wave2d_evaluation_result` — doing so would *force* the inferred
   PASS/FAIL that EVIDENCE-03 forbids. This converts a prose rule into a structural one.

**Primary recommendation:** Build `src/hayes_verify/aa4_real_evidence.py` as a **pure** module in
the exact Phase 2 shape (import closure `{__future__, typing}`, everything injected through
Protocol seams, never raises, returns the shared governed envelope), plus **one** deliberately
impure module `src/hayes_verify/aa4_fixture_evidence_provider.py` holding the fixture-reading and
schema-validation capability. Add `ContractBundle.validate_evidence()` to
`src/hayes_verify/contracts.py` with an explicit `referencing.Registry`. Emit evidence records and
a governed envelope; emit **no** `wave2d_evaluation_result`, ever.

---

## Project Constraints (from CLAUDE.md)

These are binding on every Phase 3 plan and carry the same authority as a locked decision.

| # | Directive | Source | Planner obligation |
|---|-----------|--------|--------------------|
| C-1 | Every `mitigate` STRIDE row must name an executable check (test name, schema constraint, or runnable command) or carry `accept` | `CLAUDE.md:7-15` | Plan-checker reports an unnamed mitigation as an issue, same class as a missing `verify` |
| C-2 | If a mitigation needs a new gate, a task **in that same plan** must create it, and the cell must say which task | `CLAUDE.md:40-41` | No forward-referenced gates |
| C-3 | A `checkpoint:human-verify` is never satisfied by agent-authored text, never auto-approvable, and a partial ruling closes only what was ruled on | `CLAUDE.md:45-53` | Do not record a ruling not given |
| C-4 | Always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28, measured) | `CLAUDE.md:66-69` | Every plan command must be interpreter-bound |
| C-5 | Never `git clean`/`reset`/`stash`/`checkout --`; never `ruff check --fix`; never repo-wide `ruff check src tests` (T-1-11) | `CLAUDE.md:71-74` | Lint only files the task edits |
| C-6 | No live run, live evidence acquisition, result persistence, GitHub App use, workflow dispatch, push, merge, or binding activation in any phase | `CLAUDE.md:76-81` | Every criterion checkable by fixture test, code inspection, or written record |

**Worktree state re-measured today** [VERIFIED: `git status --porcelain`]: 7 modified tracked
paths, 248 untracked paths — exactly matching `CLAUDE.md:71-74`. `git diff --quiet -- pyproject.toml`
exits 0; `pyproject.toml` is byte-unchanged.

## User Constraints (from CONTEXT.md)

**No `03-CONTEXT.md` exists.** `.planning/phases/03-real-evidence-acquisition/` was empty before
this document [VERIFIED: `ls .planning/phases/03-real-evidence-acquisition/`]. Phase 3 has not yet
been through `/gsd:discuss-phase`.

The planner should treat everything in this document tagged **[RECOMMENDATION]** as requiring user
confirmation before becoming a locked decision — particularly the module decomposition (§E), the
authorization record shape (§C), and the check-enum widening (§D).

Inherited locked decisions that constrain Phase 3 are cited individually in the sections below;
the load-bearing one is `01-CONTEXT.md:226-228`.

## Phase Requirements

| ID | Description (`.planning/REQUIREMENTS.md:36-41`) | Research support |
|----|------------------------------------------------|------------------|
| EVIDENCE-01 | Single governed surface stamping provenance on every record | §A — two provenance shapes, both required; `build_provenance()` reusable as *shape* only |
| EVIDENCE-02 | Refuses to run without an active, unexpired, attributable one-run authorization | §C — no record exists; must be defined; clock must be an injected seam |
| EVIDENCE-03 | Governed BLOCKED when authorization absent or expired — never inferred PASS/FAIL | §D — envelope `state` enum has no PASS/FAIL at all; the real hazard is emitting a `wave2d_evaluation_result` |
| EVIDENCE-04 | Records schema-conformant, validate against the existing contracts layer | §A — `ContractBundle` has no `validate_evidence`; `$ref` needs a `referencing.Registry` |
| EVIDENCE-05 | Never promotes evidence into the EMS authoritative set, per `AUTHORITY.md` | §B — concrete AST gate proposal + three existing structural constraints |
| EVIDENCE-06 | Static mode produces evidence only from fixtures, cannot reach the network | §F — import-closure gate + a named gap in that gate |

---

## Architectural Responsibility Map

| Capability | Primary tier | Secondary tier | Rationale |
|------------|--------------|----------------|-----------|
| Governance verdict (authorization present/active/unexpired/attributable) | Pure decision module `aa4_real_evidence.py` | — | Must be capability-free to be provable by import closure (D2-05 pattern) |
| Reading fixture evidence from disk | Impure provider module | — | Requires `pathlib`/`json`; rejected by `assert_pure` (probe R2) |
| Current time (expiry evaluation) | Injected `ClockProvider` seam | Impure provider | `datetime` import is rejected by `assert_pure` (probe R4) — the clock **cannot** live in the pure module |
| Contracts-layer schema validation | Impure module / `ContractBundle` | — | Requires `jsonschema` + `referencing`, both outside `ALLOWED_IMPORTS` |
| Provenance construction | Injected seam (Phase 1 D-14 pattern) | — | `provenance.build_provenance()` shells out via `subprocess` (`src/hayes_verify/provenance.py:3,9-15`) |
| Evidence promotion to EMS | **Nowhere — structurally absent** | — | `AUTHORITY.md:16`; enforced by §B's gate |
| Network access | **Nowhere — structurally absent** | — | EVIDENCE-06; enforced by import closure |

---

# A. The existing contracts layer

## Where it lives

**[VERIFIED]** The contracts layer is `src/hayes_verify/contracts.py` (the `ContractBundle` class,
`contracts.py:9-31`) reading JSON Schema files from `contracts/schemas/`.

This is not inference. `01-CONTEXT.md:226-228` states it as a locked Phase 1 decision:

> `src/hayes_verify/contracts.py` — `ContractBundle`, the existing contracts layer. Phase 3's
> EVIDENCE-04 validates against it; Phase 1's schema (D-15) should sit alongside it stylistically,
> not inside it.

**The four contracts schemas** [VERIFIED: `find contracts -type f`]:

| File | Purpose |
|------|---------|
| `contracts/schemas/wave2d_evidence_record.schema.json` | **The schema EVIDENCE-04 targets** |
| `contracts/schemas/wave2d_provenance_envelope.schema.json` | Referenced by the above via `$ref` |
| `contracts/schemas/wave2d_evaluation_request.schema.json` | Validated by `ContractBundle.validate_request` |
| `contracts/schemas/wave2d_evaluation_result.schema.json` | Validated by `ContractBundle.validate_result` — **Phase 3 must not emit one**, see §D |
| `contracts/registry/evaluation_status_vocabulary.json` | Status vocabulary + five `fail_closed_rules` |

## What the evidence record schema constrains

`contracts/schemas/wave2d_evidence_record.schema.json` [VERIFIED: read in full, 70 lines]:

- **11 required fields** (lines 6-18): `contract_version`, `wave`, `evidence_id`, `request_id`,
  `control_id`, `target_id`, `evidence_type`, `source`, `collected_at_utc`, `sha256`, `provenance`
- `contract_version` is `const "1.0"` (line 21); `wave` is `const "2D"` (line 23)
- `control_id` pattern `^EMS-CTRL-[0-9]{3}$` (line 36) — so CTRL-039 becomes **`EMS-CTRL-039`**,
  *not* `CTRL-039` as `aa4_live_runtime.CONTROL_IDENTITY` holds it (`aa4_live_runtime.py:39`)
- `sha256` pattern `^[a-fA-F0-9]{64}$` (line 56)
- `provenance` is `{"$ref": "wave2d_provenance_envelope.schema.json"}` (line 62)
- **`additionalProperties: false`** (line 69) — optional fields are exactly `observation` and
  `sensitive`; nothing else may be attached

**Executable confirmation that the patterns bite** [VERIFIED: probe4/probe2 output]:

```
A5 bad control_id -> ["'CTRL-039' does not match '^EMS-CTRL-[0-9]{3}$'"]
A6 bad sha256     -> ["'short' does not match '^[a-fA-F0-9]{64}$'"]
A8 stray key      -> ["Additional properties are not allowed ('authorization_id' was unexpected)"]
```

**Consequence for design:** `additionalProperties: false` means **an evidence record cannot carry
the authorization identifier**. Authorization metadata must live in the governed envelope's
`detail` object (`schemas/aa4_governed_result.schema.json:40`, `"detail": {"type": "object"}`), and
in Phase 4's sealed run record per ORCH-03. A planner who tries to stamp `authorization_id` onto
each evidence record will fail validation.

## How existing modules validate against it — and the gap

**[VERIFIED]** `ContractBundle` exposes exactly two validators:

- `validate_request` — `src/hayes_verify/contracts.py:25-27`
- `validate_result` — `src/hayes_verify/contracts.py:29-31`

**There is no `validate_evidence` method.** [VERIFIED: `grep -rn "validate_evidence"` returns no
hit in `src/`.] The only thing in the repository that references
`wave2d_evidence_record.schema.json` for validation purposes is
`scripts/validate_contract_bundle.py:23`, and that script only **hashes** the file — it never
validates a document against it (`validate_contract_bundle.py:30-37`).

**Therefore:** no evidence record produced anywhere in this repository has ever been validated
against the contracts evidence schema. `src/hayes_verify/pilots/github_collectors.py:58-82` builds
records in that shape by hand and nothing checks them. **EVIDENCE-04 requires Phase 3 to build the
validator that does not exist.**

### The `$ref` is unresolvable by default — the single most important implementation detail

**[VERIFIED: probe output]** The obvious implementation fails:

```
H4 RAISED: _WrappedReferencingError  Unresolvable: wave2d_provenance_envelope.schema.json
```

`Draft202012Validator(evidence_schema).validate(record)` — the exact pattern
`contracts.py:27` and `contracts.py:31` use — **raises** on any record that carries a `provenance`
key, because `jsonschema` 4.26.0 has no way to locate the sibling file named at
`wave2d_evidence_record.schema.json:62`.

The working form requires an explicit `referencing.Registry` **[VERIFIED: probe2 A1/A2]**:

```python
# Source: measured against this repository, 2026-08-29, jsonschema 4.26.0
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

registry = Registry().with_resources([
    ("wave2d_provenance_envelope.schema.json", Resource.from_contents(provenance_schema)),
    ("wave2d_evidence_record.schema.json", Resource.from_contents(evidence_schema)),
])
Draft202012Validator(evidence_schema, registry=registry).validate(record)
```

With the registry present, validation behaves correctly in both directions:
`A1 registry-resolved, valid record -> []` and
`A2 registry-resolved, bad provenance -> ["'collector_version' is a required property", ...]`.

`referencing` is already installed — it is a hard dependency of `jsonschema>=4.18`
[VERIFIED: the probe imported it successfully under `./.venv/Scripts/python.exe`]. **No new
third-party package is required for Phase 3.**

## Does a provenance-stamping helper already exist?

**[VERIFIED]** Yes: `build_provenance()` at `src/hayes_verify/provenance.py:18-27`. It returns a
seven-key dict conforming to the **contracts** provenance envelope. It is used by
`src/hayes_verify/collectors.py:31,36` and `src/hayes_verify/pilots/github_collectors.py:67`.

**It must not be imported by the Phase 3 pure module.** `provenance.py:3` imports `subprocess`, and
`git_commit_sha()` (`provenance.py:8-15`) shells out to `git rev-parse HEAD`. Phase 1 locked this
as **D-14** (`01-CONTEXT.md:126-132`):

> Provenance is **injected as a third seam** … the existing `provenance.build_provenance()` shells
> out via `subprocess` … **The launcher module must not import `hayes_verify.provenance`.**

`01-CONTEXT.md:223-225` designates it "the reference shape for the injected provenance dict" —
copy the shape, never the import. Note also that `tests/fixtures/aa4_purity/violator_transitive_first_party.py:4-8`
uses `hayes_verify.provenance` precisely *as a purity violator fixture*.

## THE CRITICAL FINDING: the two provenance shapes are mutually incompatible

The task brief asked me to establish the relationship between Phase 1's five-key
`additionalProperties: false` provenance allowlist and the contracts layer, and explicitly warned
not to assume they are the same thing. **They are not the same thing, and they are not even
compatible.** [VERIFIED: probe output, both directions]

| | Governed-result provenance (`schemas/aa4_governed_result.schema.json:92-109`) | Contracts provenance envelope (`contracts/schemas/wave2d_provenance_envelope.schema.json`) |
|---|---|---|
| Required | `collector`, `collector_version`, `repository_commit_sha`, `collected_at_utc`, `command_or_method` | `collector`, `collector_version`, `repository_path_or_url`, `repository_commit_sha`, `collected_at_utc` |
| Allowed | exactly those 5 | those 5 + `command_or_method`, `tool_versions`, `source_artifact_sha256` |
| `additionalProperties` | `false` | `false` |
| Value types | each `["string","null"]` | each `string` with `minLength` |

The two disagree on **two** points, each fatal in one direction:

```
H1 contracts-prov judged by gov-prov ->
   ["Additional properties are not allowed ('repository_path_or_url', 'tool_versions' were unexpected)"]
H2 gov-prov judged by contracts-prov ->
   ["'repository_path_or_url' is a required property"]
```

`repository_path_or_url` is **required by the contracts envelope and forbidden by the governed
envelope.** This is not an accident of drift — it is deliberately pinned by an existing test,
`tests/test_aa4_governed_result_schema.py:131-135`
(`test_schema_rejects_unlisted_provenance_key`), which asserts that adding
`repository_path_or_url` to a governed record raises `ValidationError`. The governed envelope
excludes the local filesystem path on purpose.

**Design consequence — this is a locked structural fact the planner must build around:** Phase 3
produces **two distinct provenance objects**:

1. A **contracts provenance envelope** stamped on every evidence record (EVIDENCE-01 + EVIDENCE-04),
   carrying `repository_path_or_url`.
2. A **governed-result provenance** on the single returned envelope, in the five-key shape, with
   `repository_path_or_url` absent.

A plan that stamps one shared provenance object will fail one of the two validators. A threat-model
row asserting "one provenance stamp satisfies both schemas" would be **false** and must not be
written.

**Recommended enforcing check [RECOMMENDATION]:**
`test_evidence_provenance_and_envelope_provenance_are_distinct_shapes` — validates the same
produced record's evidence provenance against the contracts envelope (must pass) and against
`$defs/provenance` of the governed schema (must **fail** with "Additional properties are not
allowed"), plus the mirror assertion. Non-vacuity is intrinsic: both directions are asserted, so a
single shared shape cannot satisfy the test.

---

# B. The `AUTHORITY.md` boundary

## Location and exact text

**[VERIFIED]** `C:\temp\standars\hayes-verify\AUTHORITY.md`, 19 lines, read in full.

The boundary clause, verbatim (`AUTHORITY.md:13-19`):

> It may not:
> - modify EMS control applicability;
> - accept results on behalf of EMS;
> - **promote evidence into the EMS authoritative evidence set;**
> - override EMS control definitions.
>
> EMS remains authoritative for control definitions, applicability, result acceptance, and evidence
> promotion.

And `AUTHORITY.md:5-11` grants what it *may* do, which includes "collect repository/platform
evidence" and "produce provenance" — Phase 3's surface sits squarely inside the permitted set.

## Existing machine-readable expressions of the boundary

Three already exist, and all three are already enforced. This matters because §C-1 requires named
enforcing checks, and three are available for free:

1. **`contracts/consumer_manifest.json:13,38`** — `"evidence_promotion": "EMS"` and
   `"evidence_promotion_allowed": false`.
2. **`contracts/contract_freeze.json:12,38`** — `"evidence_promotion": "EMS"`,
   `"promotion_performed": false`.
3. **`contracts/registry/evaluation_status_vocabulary.json:36-37`** — fail-closed rules
   "Hayes Verify cannot promote evidence." and "EMS remains authoritative for promotion and final
   acceptance."

**The existing enforcing command** is `scripts/validate_contract_bundle.py:42-49`, which fails the
run if `authority.evidence_promotion != "EMS"` or `evidence_promotion_allowed is not False`.

**[VERIFIED — run today, read-only]**
`./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` →
`{"status": "PASS", "contract_count": 5, "errors": []}`, exit 0.

**A fourth, structural expression** [VERIFIED: probe4 P1/P2/P3]. The frozen result schema pins
promotion to a const:

```
P1 promotion_state=PROMOTED               -> ["'NOT_PROMOTED' was expected"]
P2 promotion_state=QUALIFIED_NOT_PROMOTED -> ["'NOT_PROMOTED' was expected"]
P3 promotion_state=NOT_PROMOTED           -> []
```

`contracts/schemas/wave2d_evaluation_result.schema.json` declares
`"promotion_state": {"const": "NOT_PROMOTED"}`, while the vocabulary
(`evaluation_status_vocabulary.json:27-31`) knows three promotion states. **Hayes Verify is
structurally incapable of writing a promoted result.** That is a schema constraint, which
`CLAUDE.md:27-28` explicitly accepts as a valid mitigation *provided a negative control proves
rejection fires* — P1 and P2 above are exactly that negative control.

## The hard question: what does an executable check for criterion 3 look like?

Criterion 3 says "code inspection confirms no call path promotes evidence into the EMS
authoritative set." As written that is prose, and prose is what this project keeps getting wrong.
Here is a concrete, non-vacuous mechanization, modelled directly on the two established patterns:
`test_git_provider_module_is_the_only_subprocess_importer_in_phase_two`
(`tests/test_aa4_live_runtime_purity.py:141-163`) and
`test_runtime_does_not_import_the_git_provider` (`:110-131`).

### Gate B-1 — Promotion-surface AST gate [RECOMMENDATION]

**Name:** `test_no_phase_three_file_reaches_a_promotion_surface`

**Mechanism.** Reuse `_import_targets()` (`tests/test_aa4_live_runtime_purity.py:88-107`) and add
an `ast.Call`/`ast.Attribute` walk. Over the derived Phase 3 file surface, assert:

- **No import target** is or starts with any of: `hayes_verify.orchestration`,
  `hayes_verify.pilots.orchestration`, `hayes_verify.evaluators`,
  `hayes_verify.evaluator_registry`, `hayes_verify.pilots.github_evaluators`.
  *Rationale:* these are the modules that produce evaluation results and drive runs. The evidence
  surface has no business calling any of them, and EVIDENCE-05's boundary is precisely "evidence
  goes no further than being produced."
- **No called name and no attribute name** is in a forbidden set:
  `{"promote", "promote_evidence", "publish", "publish_evidence", "persist", "persist_evidence",
    "accept_result", "validate_result", "run_evaluation", "write_text", "write_bytes", "mkdir"}`.
  Detected the way `import_closure` already detects `FORBIDDEN_CALLS`
  (`tests/test_aa4_launcher_purity.py:137-140`): `getattr(node.func, "id", None) or
  getattr(node.func, "attr", None)`.
- **No string literal** in any Phase 3 file equals `"PROMOTED"` or `"QUALIFIED_NOT_PROMOTED"`, and
  **no Phase 3 file writes to `promotion_state`**. Since `NOT_PROMOTED` is the const, the only way
  to express promotion is to name one of the other two vocabulary values.

**Why `validate_result` and `run_evaluation` are on the forbidden list:** calling
`ContractBundle.validate_result` (`contracts.py:29`) means the module is constructing a
`wave2d_evaluation_result`, which — per §D below — forces a PASS/WARNING/FAIL. That is "accepting
results on behalf of EMS" in the `AUTHORITY.md:15` sense, and it is simultaneously the EVIDENCE-03
violation. One check covers both.

**How it is proven non-vacuous — mandatory, following the established form.** Every gate in this
repository carries an inline synthetic control (`tests/test_aa4_live_runtime_purity.py:129-131`,
`:162-163`, `:367-377`). Gate B-1's control is a synthetic source string containing each forbidden
construct, asserted to be reported:

```python
synthetic = (
    "import hayes_verify.orchestration\n"
    "def f(b, r):\n"
    "    b.validate_result(r)\n"
    "    return {'promotion_state': 'PROMOTED'}\n"
)
assert _import_targets(synthetic) & _FORBIDDEN_PROMOTION_IMPORTS
assert _called_names(synthetic) & _FORBIDDEN_PROMOTION_CALLS
assert "PROMOTED" in _string_literals(synthetic)
```

Without this control the gate could pass by scanning nothing — which is exactly how `T-2-43`
failed (`tests/test_aa4_live_runtime_purity.py:234-240`: "compares the enumeration to itself and is
structurally incapable of detecting an omission").

**The scan set must be derived from the tree, not enumerated.** `T-2-43` materialised because a
hand-written four-path list was believed to cover an eight-file surface. Phase 3 must copy
`test_phase_two_file_surface_is_derived_from_the_tree`
(`tests/test_aa4_live_runtime_purity.py:277-310`): derive by name marker (`aa4_real_evidence`,
`aa4_fixture_evidence`) over `("schemas", "src/hayes_verify", "tests", "contracts")`, skipping
`__pycache__`/`.pytest-temp`/`.venv`, and assert set-equality against the enumeration **plus** a
per-directory non-emptiness assertion so the derivation cannot agree by discovering nothing.

### Gate B-2 — Contract-freeze immutability [RECOMMENDATION]

**Name:** `test_contract_bundle_freeze_is_unbroken`

**Mechanism.** Assert `scripts/validate_contract_bundle.py --root .` exits 0. This is a named
command with an assertion, valid under `CLAUDE.md:29`. It proves Phase 3 modified no
`contracts/` schema and did not alter the authority declarations — meaning the promotion prohibition
Phase 3 inherited is the same one it leaves behind. **[VERIFIED: exits 0 at HEAD today.]**

**Important corollary:** the freeze hashes bind the contracts schemas byte-for-byte. **Phase 3 must
not edit any file under `contracts/`.** If EVIDENCE-04 needs new validation behaviour, it goes in
`src/hayes_verify/contracts.py` (not frozen) — never in the schema files.

### What criterion 3 additionally needs that no test can settle

Criterion 3 is worded as "code inspection confirms." Gates B-1 and B-2 mechanize the falsifiable
part. The residual — *does the surface's overall design respect the spirit of the EMS boundary* — is
a judgement. Under `CLAUDE.md:45-53` that belongs in a `checkpoint:human-verify`, which an agent may
prepare a recommendation for but may never rule on. **[RECOMMENDATION]** The plan should carry
both: the two gates *and* the checkpoint, with the checkpoint's scope narrowed to the judgement
the gates cannot reach.

---

# C. One-run authorization representation

## Finding: no structured representation exists

**[VERIFIED]** `AA4-BLUTO-ONE-RUN-002` appears in exactly 16 files, and **every one of them is
Markdown narrative** [command: `grep -rl "AA4-BLUTO-ONE-RUN" --exclude-dir=.git --exclude-dir=.venv .`]:
seven under `.planning/phases/`, four under `.planning/`, plus `CLAUDE.md`, `handoff.md`,
`state_update_new.md`.

Corroborating negative searches, all returning **zero** hits:

- `grep -rln "one_run\|one-run\|ONE_RUN" --include=*.json` → no results
- `grep -rn "authorization" schemas/ contracts/` → no results
- No `*authorization*.json` in `registry/` [VERIFIED: `find registry -type f`, 40 files listed, none matching]

The one adjacent artifact, `schemas/aa4_release_approver_authority.schema.json`, was assessed during
Phase 2 and rejected: `02-RESEARCH.md:351` records it as "untracked, ignored, and shaped for a
different governance object."

**Conclusion:** Phase 3 must **define** the one-run authorization record shape. There is nothing to
consume. This is a design task, not a discovery task, and it should be surfaced to the user in
`/gsd:discuss-phase` before being locked.

## What is known about the authorization, and from where

**[VERIFIED — `handoff.md:23`, quoted verbatim]:**

> The issued `AA4-BLUTO-ONE-RUN-002` window was `2026-08-27T16:29:37Z` through
> `2026-08-27T17:29:37Z`. It expired unused and cannot be reused. Issued tokens: 0; Bluto content
> access: 0; evidence: 0; results: 0; executions: 0.

Corroborated independently at
`.planning/phases/02-ctrl-039-live-runtime-frozen-binding/02-06-SUMMARY.md:167`, which restates the
same window. `.planning/PROJECT.md:94` records the ledger row: `AA4-BLUTO-ONE-RUN-002 | expired, unused`.

Today is **2026-08-29** [VERIFIED: `date -u`]. The window closed **~2 days ago**. The expired case
is not hypothetical — it is the live state of the world, exactly as the phase brief says.

## Fields expressing attribution, activity, and expiry

EVIDENCE-02 names three properties: **active**, **unexpired**, **attributable**. These are three
distinct properties and — per the D-11 precedent — they must produce three distinct reason codes,
never be collapsed. Derived from the narrative record above, the minimum shape is
**[RECOMMENDATION — not verified against any existing artifact, because none exists]**:

| Field | Expresses | Source of the value |
|-------|-----------|---------------------|
| `authorization_id` | identity | `handoff.md:23` — `AA4-BLUTO-ONE-RUN-002` |
| `status` | **activity** | `.planning/PROJECT.md:94` — `expired`/`unused`; an explicit state, never inferred from the window |
| `window_start_utc` / `window_end_utc` | **expiry** | `handoff.md:23` — `2026-08-27T16:29:37Z` / `2026-08-27T17:29:37Z` |
| `granted_to` | **attribution** | not recorded anywhere — see Open Question 1 |
| `granted_by` | attribution of the granter | not recorded anywhere |
| `consumed` | single-use accounting | `handoff.md:23` "expired unused"; ORCH-03 requires this in Phase 4 |
| `target_id` | binding to the target | `REPO-001` (`aa4_live_runtime` reconstructs this) |

**Note the deliberate redundancy of `status` alongside the window.** Making activity an explicit
field rather than deriving it from the window is the D-11 discipline: an authorization record whose
window happens to be open but whose status is `revoked` must block, and a record whose status field
is missing must block as *could-not-verify*, never pass.

## How expiry is currently evaluated

**[VERIFIED] It is not evaluated anywhere.** No code in `src/` reads, parses, or compares an
authorization window. The expiry facts live only in prose. Phase 3 builds this from zero.

## What "unexpired" means concretely — the clock, and the time seam

**This is the sharpest technical constraint in the phase, and it is measured, not assumed.**

**[VERIFIED — probe R4]** A module importing `datetime` is **rejected** by the shared purity gate:

```
R4 datetime import -> REJECTS: scratch.cand_clock: disallowed imports: ['datetime']
```

`ALLOWED_IMPORTS` is `frozenset({"__future__", "typing"})`
(`tests/test_aa4_launcher_purity.py:50`), pinned by
`test_purity_analyser_is_the_launcher_gates_analyser`
(`tests/test_aa4_live_runtime_purity.py:51-59`, `assert ALLOWED_IMPORTS == frozenset({"__future__", "typing"})`).

**Therefore the pure module cannot read a clock.** Time must arrive through an injected seam,
exactly as Git objects and operator identity do. **[VERIFIED — probe R3]** the Protocol-seam shape
passes `assert_pure`.

**No time seam currently exists** [VERIFIED: `aa4_live_runtime.py` defines exactly three Protocols —
`GitObjectProvider:207`, `OperatorIdentityProvider:230`, `EvidenceDispatcher:243` — none of them
supplies time]. Phase 3 must add a fourth. **[RECOMMENDATION]**

```python
class ClockProvider(Protocol):
    """Zero-argument callable returning the evaluation instant as an ISO-8601 UTC string.

    Contract: a single string. This module never parses it into a datetime -- it cannot, since
    its import closure is exactly {__future__, typing}. Comparison is lexicographic over
    normalized ISO-8601 UTC strings, which is order-preserving only under a fixed format;
    the format constraint is therefore itself a validated precondition, and a value failing it
    is a tier-1 could-not-verify stop, never an expiry verdict.
    """
    def __call__(self) -> str: ...
```

**A subtlety the planner must not skip.** Lexicographic string comparison of ISO-8601 timestamps is
order-preserving *only* if both strings share an identical format and offset. `handoff.md:23` uses
`Z` suffix (`2026-08-27T16:29:37Z`) while
`tests/test_aa4_governed_result_schema.py:22` uses `+00:00`
(`"2026-08-28T00:00:00+00:00"`), and `provenance.build_provenance()` emits
`datetime.now(UTC).isoformat()` which produces `+00:00`
(`src/hayes_verify/provenance.py:24`). **`"Z"` and `"+00:00"` do not compare correctly as strings**
— `'Z'` (0x5A) sorts above `'+'` (0x2B), so `...:37Z` > `...:37+00:00` for identical instants.

Two viable resolutions **[RECOMMENDATION]**:

- **(a) Normalize in the impure provider.** The seam's contract fixes one canonical form; the pure
  module validates the form with a character predicate (the pattern already used for the revision
  and scope predicates at `aa4_live_runtime.py:363-402`) and blocks tier-1 on deviation.
- **(b) Compare integer tuples.** The seam returns a pre-decomposed `(Y, M, D, h, m, s)` tuple; the
  pure module compares tuples, sidestepping string-format hazards entirely.

I recommend **(a)** for consistency with the existing predicate discipline, with an explicit
`EVIDENCE_CLOCK_MALFORMED` tier-1 code. Whichever is chosen, the enforcing check must be a test
that a `Z`-suffixed and a `+00:00`-suffixed representation of the **same instant** produce the
**same** expiry verdict — non-vacuous because a naive string comparison fails it.

## The two governed stops must be distinctly named

Criterion 2 requires the absent case and the expired case to be **distinctly named** governed
stops. Under D-11's two-tier precedence (§D), they sit in **different tiers**:

| Case | Reason code [RECOMMENDATION] | Tier | Why |
|------|------------------------------|------|-----|
| No authorization supplied at all | `EVIDENCE_AUTHORIZATION_ABSENT` | **Tier 1 — could not verify** | Nothing was presented; the surface cannot conclude anything about authority |
| Authorization present, window closed | `EVIDENCE_AUTHORIZATION_EXPIRED` | **Tier 2 — verified and failed** | A record *was* examined and definitively found expired |
| Authorization present but unparsable | `EVIDENCE_AUTHORIZATION_MALFORMED` | Tier 1 | Could-not-verify, must not collapse into expired |
| Clock seam raised / returned junk | `EVIDENCE_CLOCK_UNAVAILABLE` / `EVIDENCE_CLOCK_MALFORMED` | Tier 1 | Expiry is unknowable; must never report "unexpired" |
| Status is not `active` | `EVIDENCE_AUTHORIZATION_NOT_ACTIVE` | Tier 2 | Verified inactive |
| No attributable grantee | `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE` | Tier 2 | Verified missing attribution |

**The trap this table exists to prevent** is exactly Phase 1's Finding A, restated in
`aa4_live_runtime.py:594-597`: an absent identity must be "its own could-not-verify stop, never a
pass and never a verified non-collision." Applied here: **an absent authorization must never be
reported as "expired,"** and a broken clock must never be reported as "unexpired." Collapsing
absent into expired would satisfy the letter of criterion 2 while destroying its meaning.

---

# D. The governed-result vocabulary

## The established pattern, cited exactly

**Module-owned `Final[str]` constants, each value equal to its own name**
(`aa4_live_runtime.py:86-110`; the same shape at
`src/hayes_verify/aa4_github_app_launcher.py:49-68`). This is D-16
(`01-CONTEXT.md:139-144`): "module-prefixed frozen string constants owned by the module that raises
them … No shared cross-module registry to keep in sync; the prefix makes a reason's origin obvious
inside a sealed record. **Phases 2–4 follow the same convention with their own prefixes.**"

**The two-tier precedence tuple** (`aa4_live_runtime.py:112-130`), with D-11 cited in the comment:

```python
# Precedence for `primary_reason` (D-11). Entries 1-10 are "could not verify" and outrank every
# "verified and failed" code below them.
PRIMARY_REASON_PRECEDENCE: Final[tuple[str, ...]] = (
    RUNTIME_GIT_OBJECT_PROVIDER_UNAVAILABLE,
    ...
)
```

**The tier boundary comment** — a literal in-file marker, `aa4_live_runtime.py:98`:

```python
# --- verified-and-failed group begins here; every code below outranked by every code above ---
```

Declared a second time at `aa4_live_runtime.py:83-85` above the constant block. Phase 3 should
reproduce both.

**Codes deliberately outside the precedence tuple.** `aa4_live_runtime.py:105-110` documents
`RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED` as emittable only by a public guard, never by the
main entry point, and `ALL_REASON_CODES` (`:132-134`) is the union. Phase 3 will likely need the
same construct if it exposes public type-guards.

**Message table + lookup:** `_MESSAGES` tuple-of-pairs (`aa4_live_runtime.py:136-197`) and
`_message()` (`:200-204`), which returns the code itself as a fallback rather than raising.

## How `state` relates to `reasons` — and why EVIDENCE-03 is partly free

**[VERIFIED]** `aa4_live_runtime.py:747`:

```python
governed_state = "READY_STATIC" if not reasons else "BLOCKED"
```

`primary_reason` is `reasons[0]["code"]` or `None` (`:743`), and `reasons` is built by **iterating
the frozen precedence tuple** and filtering to present codes (`:737-741`) — which is what makes
ordering structural rather than incidental.

**The shared schema couples them by construction** (`schemas/aa4_governed_result.schema.json:42-67`),
using `allOf`/`if`/`then`: `READY_STATIC` forces `reasons: maxItems 0` and
`primary_reason: null`; `BLOCKED` forces `reasons: minItems 1` and `primary_reason: string`. The
schema description at `:5` explains this was chosen so "a silent-default record is invalid by
construction rather than merely unasserted." Existing negative controls at
`tests/test_aa4_governed_result_schema.py:115-128` prove both directions reject.

**Important for EVIDENCE-03:** the envelope's `state` enum is
`["READY_STATIC", "BLOCKED"]` (`:23`) — **there is no PASS or FAIL state at all.** So "never an
inferred PASS/FAIL" is already structurally guaranteed *at the envelope level*. The real hazards are
two, and both need naming:

1. **`checks[].verdict` is `["PASS","FAIL"]`** (`:85`). A per-check PASS is not an overall verdict.
   A plan must not let a check verdict leak into the envelope's meaning.
2. **Emitting a `wave2d_evaluation_result`.** [VERIFIED — probe4 P4/P5/P6] The frozen result schema
   *cannot represent a non-verdict*:

```
P4 result_state=NOT_EVALUATED -> ["'NOT_EVALUATED' is not one of ['PASS', 'WARNING', 'FAIL']"]
P5 result_state=BLOCKED       -> ["'BLOCKED' is not one of ['PASS', 'WARNING', 'FAIL']"]
P6 result_state omitted       -> ["'result_state' is a required property"]
P7 vocabulary result_states   : ['NOT_EVALUATED', 'PASS', 'WARNING', 'FAIL', 'NOT_APPLICABLE']
P7 schema     result_state    : ['PASS', 'WARNING', 'FAIL']
P7 vocabulary-only states     : ['NOT_APPLICABLE', 'NOT_EVALUATED']
```

The status vocabulary knows `NOT_EVALUATED`; **the frozen result schema does not accept it**. So the
moment Phase 3 constructs a `wave2d_evaluation_result`, it is *forced* to choose PASS, WARNING, or
FAIL. **That is the inferred verdict EVIDENCE-03 forbids, and it is unavoidable once you enter that
schema.** This converts a prose rule into a structural one, and it is the strongest available
mitigation: `test_phase_three_emits_no_evaluation_result` (an AST gate asserting no Phase 3 file
constructs a `result_state` key or calls `validate_result`) is a real control, not an intention.
It folds into Gate B-1.

## The check-name enum — how far it must widen

**[VERIFIED]** Current enum, `schemas/aa4_governed_result.schema.json:84`, **8 values**:

```
identity, scope, permissions, credential,
tuple_reconstruction, revision_match, request_method, identity_collision
```

**[VERIFIED]** History via `git log -p --follow -- schemas/aa4_governed_result.schema.json`:

- `d81c3ea51e feat(01-02)` created it with 4: `identity, scope, permissions, credential`
- `85c5796f8d feat(02-01)` widened 4 → 8, adding Phase 2's four

So the precedent is exact: **each phase widens the enum by its own check count, in its first plan.**
Phase 2's widening is pinned by `test_phase_two_check_names_validate`
(`tests/test_aa4_governed_result_schema.py:138-168`), which asserts set-containment *and* validates
a full record built from the new names — Phase 3 must add the mirror test.

**By how much?** Phase 3 has four distinct verification concerns (EVIDENCE-01/02+03/04/06, with 05
being structural-absence rather than a check). A natural decomposition is **5 new names**
[RECOMMENDATION — this is design judgement, not a measured fact]:

| Proposed check name | Requirement | What it verdicts |
|---------------------|-------------|------------------|
| `authorization` | EVIDENCE-02, EVIDENCE-03 | present + active + unexpired + attributable |
| `provenance_stamp` | EVIDENCE-01 | every record carries a contracts-shaped provenance |
| `contract_conformance` | EVIDENCE-04 | every record validates against the contracts evidence schema |
| `evidence_source` | EVIDENCE-06 | every record originated from a declared local fixture |
| `promotion_boundary` | EVIDENCE-05 | no record is marked promoted; no promotion surface reached |

**Enum would go 8 → 13.** A planner may reasonably merge `promotion_boundary` into the structural
gates and ship 4 (8 → 12); either is defensible. What is **not** optional is that the widening
happens in the phase's *first* plan, before any module emits a record — otherwise every record
fails schema validation and the failure surfaces late.

**The `module` pattern needs no change.** `^aa4_[a-z0-9_]+$` (`:21`) already accepts
`aa4_real_evidence` [VERIFIED by inspection of the pattern].

**The `state` enum needs no change either.** With a fixture authorization that is active and
unexpired, the surface returns `READY_STATIC`; with any governed stop it returns `BLOCKED`. Both are
in the existing enum.

---

# E. The purity/impurity split

## The established Phase 2 shape

**[VERIFIED]** One pure module + one deliberately impure module + Protocol seam:

- `src/hayes_verify/aa4_live_runtime.py` — import closure exactly `{__future__, typing}`
  (`aa4_live_runtime.py:32-34`), enforced by `test_runtime_import_closure_is_allowlisted`
  (`tests/test_aa4_live_runtime_purity.py:65-85`).
- `src/hayes_verify/aa4_git_object_provider.py` — "The single deliberately-impure Phase 2 module"
  (`:1`), holding all `subprocess` capability, enforced as the *only* subprocess importer by
  `test_git_provider_module_is_the_only_subprocess_importer_in_phase_two`
  (`tests/test_aa4_live_runtime_purity.py:141-163`).
- Injected via `GitObjectProvider` Protocol (`aa4_live_runtime.py:207-227`); never imported —
  `test_runtime_does_not_import_the_git_provider` (`:110-131`).

## Does Phase 3 need an impure module?

**Yes. Recommendation: keep the split.** [RECOMMENDATION, with verified premises]

The question in the brief is sharp: "if evidence comes from local fixtures, zero network, does that
reading belong in a separate capability module?" Three measured facts settle it:

**Premise 1 — reading a fixture requires an import the purity gate rejects.** [VERIFIED, probe R2]

```
R2 pathlib import -> assert_pure REJECTS: disallowed imports: ['pathlib']
```

`open` is additionally in `FORBIDDEN_CALLS` (`tests/test_aa4_launcher_purity.py:51-63`, 9 names
confirmed at runtime). `json` and `jsonschema` are likewise outside `ALLOWED_IMPORTS`.

**Premise 2 — the clock is also rejected.** [VERIFIED, probe R4] `datetime` → rejected. Expiry
evaluation therefore *cannot* be self-contained in a pure module regardless of fixtures.

**Premise 3 — contracts validation needs `jsonschema` + `referencing`.** Both outside
`ALLOWED_IMPORTS`. §A established the registry is mandatory.

So the pure module can hold the *governance decision* but none of the three capabilities the phase
needs. That is precisely the situation D2-05/D2-07 were written for.

### ⚠️ A measured gap in the purity gate the planner must know about

**[VERIFIED — probe R1, and this surprised me]**

```
R1 injected-Path .read_text()/.read_bytes() -> assert_pure PASSES (gate does NOT catch it)
```

A module that accepts an **injected `Path` object** and calls `path.read_text()` on it imports
nothing and calls nothing in `FORBIDDEN_CALLS` — `read_text` is not among the nine names. It passes
`assert_pure` while possessing full filesystem read capability.

**This is the same class of defect as the provider docstring finding** at
`aa4_git_object_provider.py:16-21` — "The verb allowlist bounds the verb, not the capability."
Here: **the import allowlist bounds the import, not the capability.**

Consequences the planner must handle:

- A Phase 3 threat-model row asserting "the pure module has no filesystem capability, enforced by
  `test_..._import_closure_is_allowlisted`" would be **narrower than the truth** unless the seam is
  a **callable Protocol** rather than a `Path`. With a callable seam (probe R3, passes for the right
  reason), the module genuinely holds no capability.
- **[RECOMMENDATION]** Phase 3's seam must be `def __call__(self) -> dict` returning already-read
  data — never `(path: Path)`. This is not stylistic; it is what makes the purity claim true.
- **[RECOMMENDATION — optional, flagged as risky]** Widening `FORBIDDEN_CALLS` with
  `{"read_text","read_bytes","write_text","write_bytes","iterdir","glob","rglob"}` would close the
  gap generally. But `FORBIDDEN_CALLS` and `ALLOWED_IMPORTS` are **shared** with Phases 1 and 2, and
  `ALLOWED_IMPORTS` is pinned by an equality assertion
  (`tests/test_aa4_live_runtime_purity.py:59`). Any change is cross-phase and must be regression-run
  against the full suite. I did **not** test whether widening breaks existing files — **UNVERIFIED**;
  it would need a trial run the planner should schedule as its own task if this route is taken.

### Recommended decomposition [RECOMMENDATION]

| Module | Purity | Holds |
|--------|--------|-------|
| `src/hayes_verify/aa4_real_evidence.py` | **Pure** — closure `{__future__, typing}` | Authorization evaluation, tier precedence, `EVIDENCE_*` vocabulary, record assembly from seam-supplied data, governed envelope construction. Never raises (D-05). |
| `src/hayes_verify/aa4_fixture_evidence_provider.py` | **Impure — one auditable file** | Fixture reading (`pathlib`, `json`), clock (`datetime`), contracts validation (`jsonschema`, `referencing`), contracts-shaped provenance construction |
| `src/hayes_verify/contracts.py` (**modify**) | Impure (already) | Add `validate_evidence()` with the `referencing.Registry` |

Four seams on the pure module: `FixtureEvidenceProvider`, `AuthorizationProvider`, `ClockProvider`,
and provenance (injected as dict or callable per D-14, `01-CONTEXT.md:126-132`).

**Note that modifying `contracts.py` puts it on the Phase 3 file surface**, which means it must be
included in the derived scan set (Gate B-1) and in the "files touched but not owned" enumeration —
exactly the `PHASE_TWO_FILES_TOUCHED_SHARED` construct at
`tests/test_aa4_live_runtime_purity.py:241-248`, which exists because omitting such a file *is*
`T-2-43`.

---

# F. Fixture-only and zero network calls

## Existing evidence-shaped / collector-shaped code

**[VERIFIED]** `src/hayes_verify/pilots/github_collectors.py`, 280 lines, read in full:

- `_run_gh()` (`:15-22`) — `subprocess.run(["gh", *args], ...)`. **This is a live network path.**
- `_evidence()` (`:58-82`) — builds a 13-key record in the contracts evidence shape, calling
  `build_provenance(repository_path, "hayes-verify", "0.1.0")` at `:67`.
- Three collectors: `collect_branch_protection` (`:85`), `collect_pr_review` (`:163`),
  `collect_secret_scanning` (`:239`) — each shells to `gh api`.

Also `src/hayes_verify/collectors.py` uses `build_provenance` at `:31,36`.

**[VERIFIED — probe2 A9]** `_evidence()`'s output **does** validate against the contracts evidence
schema once the registry resolves the `$ref`:

```
A9 keys -> ['collected_at_utc','contract_version','control_id','evidence_id','evidence_type',
            'observation','provenance','request_id','sensitive','sha256','source','target_id','wave']
A9 validates against contracts ev schema -> []
```

## Wrap, replace, or ignore?

**Recommendation: ignore it as a dependency; copy its record shape.** [RECOMMENDATION, grounded in
locked precedent]

This mirrors Phase 1's ruling verbatim (`01-CONTEXT.md:219-222`):

> `src/hayes_verify/pilots/github_collectors.py` — how the engine currently reaches GitHub:
> `_run_gh()` shells out to the `gh` CLI. … The launcher deliberately does **not** follow this
> pattern (see D-02).

And Phase 2's, which additionally names a *substantive* deficiency
(`aa4_live_runtime.py:548-550`):

> `src/hayes_verify/pilots/github_collectors.py` never enforces GET structurally, so this check
> builds the constraint rather than delegating to one that does not exist.

**Wrapping it would import a `subprocess`-based network path into the Phase 3 closure — the exact
capability EVIDENCE-06 forbids.** Replacing it is out of scope (it serves the unrelated Wave 2D
workstream, which `REQUIREMENTS.md:97` marks "must be preserved untouched"). So: **do not import it,
do not modify it, and reuse only the record shape**, which probe A9 proves is contract-valid.

**Its value to Phase 3 is as a verified template.** `_evidence()` at `:58-82` is a working example
of a conformant record — including the `sha256` computation over
`json.dumps(observation, sort_keys=True).encode("utf-8")` (`:66,78`), which is worth copying
because it makes the digest deterministic.

## Executable proof of "zero network calls"

Criterion 4 needs a real gate, not prose. Two complementary checks, following D-19
(`01-CONTEXT.md:158-159`: "proven by the D-02 import-graph assertion, not by monkeypatching a
network call — there is no call site to patch"):

### Gate F-1 — Import closure on the pure module

**Name:** `test_real_evidence_import_closure_is_allowlisted`
**Mechanism:** `assert_pure(REAL_EVIDENCE_MODULE, "hayes_verify.aa4_real_evidence")`, importing
`assert_pure` from `test_aa4_launcher_purity` — **never reimplementing it**.
**Non-vacuity:** inherited. `assert_pure` is proved against **nine** violator fixtures
(`tests/test_aa4_launcher_purity.py:155-178`: eight parametrizations including
`violator_toplevel_network` and `violator_function_local_subprocess`, plus the clean control).
Phase 3 must also copy `test_purity_analyser_is_the_launcher_gates_analyser`
(`tests/test_aa4_live_runtime_purity.py:51-59`) so a future "fix" that pastes a local analyser copy
fails loudly. **The reasoning for not re-proving the analyser is written out at
`tests/test_aa4_live_runtime_purity.py:1-16` and applies identically.**

### Gate F-2 — Sole-impure-importer sweep, extended

**Name:** `test_phase_three_network_capable_imports_are_confined`
**Mechanism:** over the **derived** Phase 3 file surface, assert no file imports any of
`{"subprocess", "socket", "http", "urllib", "requests", "httpx", "ftplib", "telnetlib",
  "smtplib", "asyncio"}` — including the impure provider, which needs **none** of them, because
its capability is filesystem-only. This is strictly stronger than Phase 2's sweep, where the
provider legitimately needed `subprocess`.
**Non-vacuity:** `assert "subprocess" in _import_targets("import subprocess\n")` plus one synthetic
per family, in the exact form of `tests/test_aa4_live_runtime_purity.py:162-163`.

**Why this is more than Phase 2 had:** Phase 2 could only confine `subprocess` to one file. Phase 3
can assert **no file in the phase surface has any network-capable import at all**, because the
phase genuinely needs none. That is a stronger and cheaper claim — take it.

### Gate F-3 — Every record traces to a declared fixture

**Name:** `test_every_record_source_is_a_declared_local_fixture`
**Mechanism:** each returned record's `source` field must match a `fixture:`-prefixed form naming a
path under `tests/fixtures/aa4_evidence/`, and the set of sources must be a subset of the fixture
files actually present on disk.
**Non-vacuity — and this is the part that matters:** the check must be **derived from the fixture
directory**, then compared, with a positive assertion that the derivation found something. A test
comparing the module's declared source list to itself is precisely `T-2-43`
(`tests/test_aa4_live_runtime_purity.py:234-240`). Add an inline control: a synthetic record with
`source: "github:OscarMackJr/bluto"` must be reported as an offender.

**[RECOMMENDATION]** `github_collectors._evidence()` uses `source` values like
`f"github:{github_repo}"` (`:113,158`). Phase 3's `fixture:`-prefix convention makes fixture origin
machine-checkable and visually distinct from the live form in any sealed record.

---

# G. Landmines

Each item below was checked directly. These are the things that will bite a planner who assumes.

### G-1 — The check enum's current allowed values

**[VERIFIED]** `schemas/aa4_governed_result.schema.json:84`, exactly 8:
`identity`, `scope`, `permissions`, `credential`, `tuple_reconstruction`, `revision_match`,
`request_method`, `identity_collision`.
Any record using an unlisted check name **fails validation**. Widen in Phase 3's first plan (§D).

### G-2 — `tests/` has no `__init__.py`, and no `conftest.py` exists anywhere

**[VERIFIED]** `ls tests/__init__.py` → *No such file or directory*.
`find . -name conftest.py -not -path "./.venv/*"` → **no results at all**.

Phase 2's cross-file import at `tests/test_aa4_live_runtime_purity.py:32-42`
(`from test_aa4_launcher_purity import ...`) works **only** because pytest's default `prepend`
import mode inserts `tests/` (the rootdir of a non-package test directory) onto `sys.path`.

**Implication:** adding `tests/__init__.py` — or switching to `importlib` import mode — would break
that import and, with it, the analyser-identity gate. **Do not add either.** Phase 3's purity file
must use the same bare `from test_aa4_launcher_purity import ...` form.

### G-3 — Ruff configuration

**[VERIFIED]** `pyproject.toml:29-30` is the entire ruff config:

```toml
[tool.ruff]
line-length = 100
```

No `[tool.ruff.lint]` block → default rule selection (`E4`, `E7`, `E9`, `F`). Ruff version **0.16.3**
[VERIFIED: `./.venv/Scripts/python.exe -m ruff --version`].

Notable side-effect: `# noqa: BLE001` appears at `aa4_live_runtime.py:343,353` and
`aa4_git_object_provider.py:259`, but `BLE` is not in the default selection, so those suppressions
are currently inert (harmless, and correct as documentation of intent).

**Scoped-lint command, per C-5** — Phase 1/2 precedent (`02-RESEARCH.md:420-424`):

```bash
./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_real_evidence.py \
  src/hayes_verify/aa4_fixture_evidence_provider.py src/hayes_verify/contracts.py \
  tests/test_aa4_real_evidence*.py
```

**Never** `ruff check src tests`. **Never** `--fix`.

### G-4 — `--basetemp=.pytest-temp` puts `tmp_path` INSIDE the repository

**[VERIFIED]** `pyproject.toml:28`: `addopts = "--basetemp=.pytest-temp"`.
`.pytest-temp/` exists and is populated (`ls .pytest-temp/` shows `test_ambient_git_dir_cannot_re0`,
`test_any_exists_pass0`, …). It is gitignored: `git check-ignore -v .pytest-temp/` →
`.gitignore:9:.pytest-temp/`.

**This has already bitten once.** `tests/test_aa4_live_runtime_purity.py:265` carries
`_PHASE_TWO_IGNORED_DIRS = frozenset({"__pycache__", ".pytest-temp", ".venv"})` specifically so the
tree-derivation gate does not sweep pytest's temp output.

**Two consequences for Phase 3:**
- Any file-surface derivation (Gate B-1, F-3) **must** exclude `.pytest-temp`, `__pycache__`, and
  `.venv`, or it will discover generated artifacts and fail confusingly.
- A test creating a scratch git repo under `tmp_path` creates a **nested repository inside this
  worktree**. It is gitignored so it cannot pollute status, but any Phase 3 code that walks upward
  looking for a repository root must not be confused by it.

### G-5 — `format: "date-time"` is completely inert

**[VERIFIED — probe H3 and probe2 A7, two independent confirmations]**

```
H3 default validator, bad date-time -> []
H3 WITH FormatChecker               -> []
H3 FormatChecker knows 'date-time'? -> False
A7 bad date-time (registry-resolved)-> []
```

`collected_at_utc` is declared `format: "date-time"` at
`wave2d_evidence_record.schema.json:52` and `wave2d_provenance_envelope.schema.json:31`, but:
(a) `jsonschema` ignores `format` unless a `FormatChecker` is passed — and neither
`contracts.py:27` nor `:31` passes one; and (b) even **with** a `FormatChecker`, `date-time` is not
a registered checker, because `rfc3339-validator` is not installed
[VERIFIED: `import rfc3339_validator` → `ModuleNotFoundError`] and is not in
`pyproject.toml:11-14` (`jsonschema`, `PyYAML` only).

**So `collected_at_utc` is effectively just `type: string`.** The literal value `"NOT-A-DATE"`
validates.

**A threat-model row claiming "the schema enforces a valid UTC timestamp" would be false.** If
Phase 3 needs timestamp well-formedness — and §C says it does, for expiry comparison — it must
enforce it with **its own character predicate**, in the style of
`aa4_live_runtime.py:363-402`, and pin it with a test. Adding `rfc3339-validator` would modify
`pyproject.toml`, which Phase 1's D-01 requires to stay byte-unchanged
(`git diff --quiet -- pyproject.toml`, currently exit 0). **Do not add the dependency.**

### G-6 — The `$ref` vacuity trap (the sharpest trap in the phase)

**[VERIFIED — probe2 A3/A4]** Without a registry:

```
A3 NO-registry, provenance key ABSENT  -> ["'provenance' is a required property"]
A4 NO-registry, provenance key PRESENT -> RAISED: _WrappedReferencingError
```

Read those two lines together. A negative-control test of the form *"a record missing provenance is
rejected"* **passes cleanly** against a validator that is structurally broken for every well-formed
record. And a lazily-written negative test using `pytest.raises(Exception)` passes **for entirely
the wrong reason** — it catches a resolver crash, not a validation failure.

This is the `T-2-43` failure mode with a different mechanism: a check that cannot fail in the way its
name claims. **Phase 3's validator test must assert the positive path returns zero errors** (probe
A1: `[]`), not merely that some negative path raises. And the negative control must assert the
**specific** `ValidationError` message, in the style already used at
`tests/test_aa4_governed_result_schema.py:115-128`, never a bare `Exception`.

### G-7 — `contracts/` is hash-frozen; do not edit it

**[VERIFIED]** `contracts/contract_freeze.json:15-36` pins a SHA-256 for all five contract files,
and `scripts/validate_contract_bundle.py:30-37` fails on any mismatch. It currently passes
(status `PASS`, 0 errors).

Phase 3 must add validation **behaviour** in `src/hayes_verify/contracts.py` (not frozen), never
schema **content** under `contracts/`.

**Cosmetic trap worth knowing:** the `path` fields inside `contract_freeze.json:17,21,25,29` and
`consumer_manifest.json:17,21,25,29` read `schemas/contracts/…` — **reversed** from the real layout
`contracts/schemas/…`. The validator does not use those strings; it hardcodes correct paths at
`validate_contract_bundle.py:21-27`. So the labels are stale but harmless. **Do not "fix" them** —
they are inside hash-frozen files, and editing either would break the freeze.

### G-8 — `control_id` format mismatch between layers

**[VERIFIED]** `aa4_live_runtime.py:39` holds `CONTROL_IDENTITY = "CTRL-039"`. The contracts evidence
schema requires `^EMS-CTRL-[0-9]{3}$` (`wave2d_evidence_record.schema.json:36`), i.e.
`"EMS-CTRL-039"`. Probe A5 confirms `"CTRL-039"` is **rejected**.

Phase 3 must translate at the boundary. This deserves its own named constant and a pinning test —
it is a silent, easy mistake that surfaces only at validation time.

### G-9 — Evidence records cannot carry authorization metadata

**[VERIFIED — probe2 A8]** `additionalProperties: false`
(`wave2d_evidence_record.schema.json:69`) rejects `authorization_id`. Authorization metadata lives
in the governed envelope's `detail` (`aa4_governed_result.schema.json:40`) and, in Phase 4, the
sealed run record (ORCH-03). Do not plan to stamp it per record.

### G-10 — Decision-ID and UI-gate tooling quirks (carried forward)

- The decision-coverage gate does not recognise phase-prefixed IDs (`D2-NN`, and so `D3-NN`); a
  green gate is near-vacuous for them, and only the plan-checker actually verifies them. Phase 3
  should expect to use `D3-NN` and should not treat a green coverage gate as evidence.
- `/gsd:plan-phase`'s frontend detector matches "view" inside "**review**er", which appears
  throughout AA4 material; treat Phase 3 as `--skip-ui`.

*(Both are operator-environment notes carried into this document; they are about GSD tooling, not
about this repository's code.)*

### G-11 — Baseline suite size

**[VERIFIED]** `./.venv/Scripts/python.exe -m pytest --collect-only -q` → **312 tests collected**
in 0.19 s, at HEAD `9e0cdc45e6`, before any Phase 3 file exists. Phase 3's phase gate should assert
312 + N.

I did **not** run the full suite to green — **UNVERIFIED** that all 312 currently pass. Collection
succeeding proves no import errors. A full run is cheap (`./.venv/Scripts/python.exe -m pytest -q`)
and the phase's Wave 0 should establish the baseline before any change. *(Note: HEAD is a
`wip: phase 02 paused … closing gates unrun` commit, so a non-green baseline is plausible and must
be measured, not assumed.)*

---

## Standard Stack

### Core

| Library | Version | Purpose | Why standard here |
|---------|---------|---------|-------------------|
| `jsonschema` | 4.26.0 [VERIFIED: `importlib.metadata` via venv] | Draft 2020-12 validation | Already a hard dependency, `pyproject.toml:12` |
| `referencing` | installed as a `jsonschema>=4.18` dependency [VERIFIED: imported successfully] | Resolves the cross-file `$ref` | **Mandatory** — §A/G-6 |
| `pytest` | 8.4.2 [VERIFIED: `pytest --version`] | Fixture suite | `pyproject.toml:18` |
| `ruff` | 0.16.3 [VERIFIED: `ruff --version`] | Lint | `pyproject.toml:19` |
| `ast` (stdlib) | — | The gate mechanism for every structural check | Established at `tests/test_aa4_launcher_purity.py:27` |

### Supporting

| Library | Purpose | When |
|---------|---------|------|
| `hashlib` (stdlib) | `sha256` over canonical JSON | In the **impure** module only — copy `github_collectors.py:66,78` |
| `json` (stdlib) | Fixture parsing, canonical serialization | Impure module only |
| `pathlib` (stdlib) | Fixture location | Impure module only — rejected in pure (probe R2) |
| `datetime` (stdlib) | Clock | Impure module only — rejected in pure (probe R4) |

### Alternatives considered

| Instead of | Could use | Tradeoff |
|------------|-----------|----------|
| `referencing.Registry` | Inline the provenance schema into the evidence schema | Would edit a **hash-frozen** file — breaks G-7. Rejected. |
| `referencing.Registry` | `jsonschema.RefResolver` | Deprecated in `jsonschema` ≥ 4.18; `referencing` is the supported path. **UNVERIFIED** whether `RefResolver` still functions in 4.26.0 — I did not test it, and there is no reason to. |
| String comparison for expiry | `datetime` parsing in the pure module | Impossible — probe R4. |
| Adding `rfc3339-validator` | — | Modifies `pyproject.toml`, violating D-01's byte-unchanged requirement. Rejected (G-5). |

**Installation:** none required. **No new third-party package is needed for Phase 3, and none should
be added.**

## Package Legitimacy Audit

**Not applicable — Phase 3 installs no external packages.**

Every library it uses is either the Python standard library or already a declared dependency at
`pyproject.toml:11-20`, whose byte-unchanged state is itself a Phase 1 gate
(`git diff --quiet -- pyproject.toml` → exit 0, **[VERIFIED today]**).

Slopcheck was therefore not run: there is no candidate package to check. Should a plan later propose
adding a dependency, that plan must (a) re-run the Package Legitimacy Gate, and (b) reconcile against
D-01, which currently forbids touching `pyproject.toml`.

**Packages removed due to `[SLOP]`:** none. **Packages flagged `[SUS]`:** none.

---

## Architecture Patterns

### System architecture diagram

```
                            ┌──────────────────────────────────────┐
   operator / fixture       │   caller (test or CLI, out of scope) │
   supplies all seams  ───► └──────────────────┬───────────────────┘
                                               │ injects 4 seams
                                               ▼
   ┌───────────────────────────────────────────────────────────────────────┐
   │  aa4_real_evidence.py          PURE — closure {__future__, typing}    │
   │  ───────────────────────────────────────────────────────────────────  │
   │  acquire_governed_evidence(*, evidence_provider, authorization_       │
   │      provider, clock_provider, provenance) -> dict   (never raises)   │
   │                                                                       │
   │   ┌──────────────┐  ┌───────────────┐  ┌────────────────┐             │
   │   │ authorization│  │ provenance_   │  │ contract_      │             │
   │   │  present?    │  │  stamp        │  │  conformance   │  ...        │
   │   │  active?     │  │  present on   │  │  every record  │             │
   │   │  unexpired?  │  │  every record │  │  validated     │             │
   │   │  attributable│  └───────────────┘  └────────────────┘             │
   │   └──────┬───────┘                                                    │
   │          │ codes accumulate; NO short-circuit                         │
   │          ▼                                                            │
   │   iterate PRIMARY_REASON_PRECEDENCE  (tier 1 outranks tier 2, D-11)   │
   │          │                                                            │
   │          ▼                                                            │
   │   state = READY_STATIC if not reasons else BLOCKED                    │
   └───────────────────────┬───────────────────────────────────────────────┘
                           │ returns ONE dict
                           ▼
   ┌───────────────────────────────────────────────────────────────────────┐
   │  governed envelope — schemas/aa4_governed_result.schema.json          │
   │  { state, reasons[], primary_reason, checks[], provenance(5-key),     │
   │    detail: { authorization{id,window,consumed}, evidence_records[] } }│
   └───────────────────────────────────────────────────────────────────────┘

   seams (all injected, none imported by the pure module):
   ┌─────────────────────────────────────────────────────────────────┐
   │ aa4_fixture_evidence_provider.py     IMPURE — one audited file  │
   │   pathlib + json  → reads tests/fixtures/aa4_evidence/*.json    │
   │   datetime        → ClockProvider                               │
   │   hashlib         → sha256 over canonical JSON                  │
   │   builds CONTRACTS-shaped provenance (7 keys, has              │
   │                     repository_path_or_url)                     │
   │   NO subprocess. NO socket/http/urllib. NO network. (Gate F-2)  │
   └────────────────────────────┬────────────────────────────────────┘
                                │ validated by
                                ▼
   ┌─────────────────────────────────────────────────────────────────┐
   │ contracts.py :: ContractBundle.validate_evidence()   (NEW)      │
   │   Draft202012Validator(evidence_schema, registry=Registry(...)) │
   │   registry MANDATORY — else _WrappedReferencingError (G-6)      │
   └─────────────────────────────────────────────────────────────────┘

   ══════════════ HARD BOUNDARY — nothing crosses (AUTHORITY.md:16) ══════════════
   ✗ hayes_verify.orchestration    ✗ evaluators    ✗ evaluator_registry
   ✗ wave2d_evaluation_result      ✗ promotion_state != NOT_PROMOTED
   ✗ pilots.github_collectors (subprocess → `gh` → network)
   enforced by Gate B-1 (AST) + Gate B-2 (freeze) + Gate F-2 (imports)
```

Trace the primary case: caller injects four seams → the pure module evaluates authorization,
provenance, conformance, and source **unconditionally** (no short-circuit, so every check reports)
→ codes are ordered by the frozen precedence tuple → `state` derives from whether any reason exists
→ one dict comes out. With `AA4-BLUTO-ONE-RUN-002` (expired), the path terminates at
`BLOCKED` / `primary_reason = EVIDENCE_AUTHORIZATION_EXPIRED`, and **no** evidence record is
produced.

### Recommended project structure

```
src/hayes_verify/
├── aa4_real_evidence.py                  # NEW  pure decision module
├── aa4_fixture_evidence_provider.py      # NEW  the one impure file
└── contracts.py                          # MODIFY  += validate_evidence()

schemas/
└── aa4_governed_result.schema.json       # MODIFY  widen check enum 8 → 12/13

tests/
├── test_aa4_real_evidence.py             # NEW  behaviour + governed stops
├── test_aa4_real_evidence_purity.py      # NEW  Gates B-1, F-1, F-2, F-3
├── test_aa4_fixture_evidence_provider.py # NEW  the impure module's own tests
├── test_aa4_governed_result_schema.py    # MODIFY  += phase-three check names
└── fixtures/aa4_evidence/                # NEW
    ├── authorization_expired.json        #   AA4-BLUTO-ONE-RUN-002, the real window
    ├── authorization_active.json         #   synthetic, for the READY_STATIC path
    ├── authorization_malformed.json
    └── evidence_*.json
```

### Pattern 1 — Capability-free module with injected Protocol seams (D2-05/D2-07)

**What:** the module defines Protocols it consumes; live implementations live elsewhere and are
injected, never imported.
**Source:** `aa4_live_runtime.py:207-254` (three Protocols),
`aa4_live_runtime.py:340-360` (the two `_call_*_provider` wrappers).
**Critical detail:** seams must be **zero-argument callables returning already-read data**, not
`Path`-accepting functions — see §E's probe R1.

### Pattern 2 — Never raise, always return the governed envelope (D-05)

**Source:** `aa4_live_runtime.py:20-21` ("No governance condition raises. Every outcome — including
every failure — is a returned dict so a downstream sealing step can capture it") and the
`except Exception` wrappers at `:341-347`, `:350-360`.

**The one documented exception:** a *programming error at the capability boundary* may raise from
the **impure** module — `UnsupportedGitVerbError` at `aa4_git_object_provider.py:118-126` explains
why D-05 does not apply to it, and notes the consuming seam converts it to a tier-1 governed stop
anyway. Phase 3 may follow that precedent if it needs an analogous refusal.

### Pattern 3 — Additive per-code detail, never last-write-wins (CR-02(b))

**Source:** `aa4_live_runtime.py:707-727`, `_merge_detail` using
`setdefault(code, {}).setdefault(check_name, ...)` so a code shared by several checks keeps each
contributing check's evidence keyed by check name. Phase 3 will need this: an authorization failure
plausibly surfaces in `authorization`, `contract_conformance`, and `evidence_source` at once.

### Pattern 4 — Restated pure predicates, pinned to the schema

**Source:** `aa4_live_runtime.py:58-72` — the comment explaining *why* restating schema constraints
as pure predicates is the lesser evil (the pure module can reach neither `jsonschema` nor `re`), and
that `test_runtime_value_constraints_match_the_schema` pins them so the two cannot drift.
Phase 3 needs exactly this for the ISO-8601 timestamp predicate (§C, G-5).

### Anti-patterns to avoid

- **Sharing one provenance object across both schemas.** Measured impossible (§A, H1/H2).
- **Validating with `Draft202012Validator(schema)` and no registry.** Raises (G-6).
- **Emitting a `wave2d_evaluation_result`.** Forces PASS/WARNING/FAIL (§D, P4/P5/P6).
- **Collapsing "absent" into "expired".** Destroys the D-11 tier distinction (§C).
- **Accepting a `Path` in the pure module.** Passes the purity gate while holding capability (R1).
- **Enumerating the file surface by hand.** `T-2-43` (`tests/test_aa4_live_runtime_purity.py:234-240`).
- **Reimplementing `assert_pure` locally.** `tests/test_aa4_live_runtime_purity.py:1-16`.
- **Adding `tests/__init__.py`.** Breaks the cross-file import (G-2).

## Don't Hand-Roll

| Problem | Don't build | Use instead | Why |
|---------|-------------|-------------|-----|
| AST import-closure analysis | A new analyser | `assert_pure` / `import_closure`, imported from `test_aa4_launcher_purity` | Proved against 9 violator fixtures (`test_aa4_launcher_purity.py:155-178`); a copy silently diverges |
| Cross-file `$ref` resolution | A manual schema inliner | `referencing.Registry` | Inlining would edit hash-frozen files (G-7) |
| JSON Schema validation | Hand-written field checks | `jsonschema.Draft202012Validator` | Already the project convention (`contracts.py:27,31`) |
| File-surface enumeration | A hand-written path list | Tree derivation + set-equality + non-emptiness | `T-2-43` is exactly the hand-written-list failure |
| Key-material sweeping | New patterns | `_contains_key_material` / `_KEY_MATERIAL_PATTERNS`, imported | `tests/test_aa4_live_runtime_purity.py:379-396` |
| Repo-root containment | Ad-hoc prefix checks | `_require_in_repo` | `test_aa4_launcher_purity.py:67-73`; defeats the T-1-28 sibling worktree |

**Key insight:** in this repository the *gates* are the deliverable as much as the module is. Every
gate Phase 3 needs already exists in a proved form. Reuse by import, never by copy — and say in the
docstring that you did, the way `tests/test_aa4_live_runtime_purity.py:1-16` does.

## Common Pitfalls

### Pitfall 1 — The `$ref` vacuity trap
See G-6. A negative control passes while the positive path is structurally broken. **Warning sign:**
any validator test that only asserts something raises. **Avoidance:** assert the positive path
returns `[]` errors, and assert negative controls by specific message.

### Pitfall 2 — Assuming one provenance shape
See §A. **Warning sign:** a single `build_provenance`-style helper feeding both the record and the
envelope. **Avoidance:** two builders, two validators, and the cross-validation test in §A.

### Pitfall 3 — Believing `format: date-time` validates anything
See G-5. **Warning sign:** a threat row citing the schema for timestamp validity. **Avoidance:** a
character predicate + pinning test, in the `aa4_live_runtime.py:363-402` style.

### Pitfall 4 — The purity gate's capability blind spot
See §E / probe R1. **Warning sign:** a seam typed `(path: Path)`. **Avoidance:** zero-argument
callable Protocols; state the *narrower* true claim in any threat row, as
`aa4_git_object_provider.py:16-21` was forced to do after CR-03.

### Pitfall 5 — `Z` vs `+00:00`
See §C. **Warning sign:** lexicographic comparison across mixed formats. **Avoidance:** normalize at
the seam, validate the form, and test that both representations of one instant give one verdict.

## Code Examples

### Contracts-layer evidence validation, working form

```python
# Source: measured against this repository 2026-08-29 under ./.venv/Scripts/python.exe
#         (jsonschema 4.26.0). Without `registry=`, .validate() RAISES
#         _WrappedReferencingError instead of validating -- see G-6.
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

schemas = Path(__file__).resolve().parents[2] / "contracts" / "schemas"
evidence = json.loads((schemas / "wave2d_evidence_record.schema.json").read_text(encoding="utf-8-sig"))
provenance = json.loads((schemas / "wave2d_provenance_envelope.schema.json").read_text(encoding="utf-8-sig"))

registry = Registry().with_resources([
    ("wave2d_provenance_envelope.schema.json", Resource.from_contents(provenance)),
    ("wave2d_evidence_record.schema.json", Resource.from_contents(evidence)),
])
Draft202012Validator(evidence, registry=registry).validate(record)
```

Note `encoding="utf-8-sig"` — the established convention at `contracts.py:15,23`, because these
files may carry a BOM.

### A contract-valid evidence record, shape verified today

```python
# Source: src/hayes_verify/pilots/github_collectors.py:58-82, adapted to a fixture source.
# The github_collectors output was validated against the contracts schema during this research
# and returned zero errors (probe A9) -- this shape is known-good, not assumed-good.
{
    "contract_version": "1.0",              # const
    "wave": "2D",                           # const
    "evidence_id": f"{request_id}::ctrl-039-workflow",
    "request_id": request_id,
    "control_id": "EMS-CTRL-039",           # NOT "CTRL-039" -- see G-8
    "target_id": "REPO-001",
    "evidence_type": "GITHUB_WORKFLOW_CI",
    "source": "fixture:tests/fixtures/aa4_evidence/workflow_ci.json",   # `fixture:` prefix, F-3
    "collected_at_utc": provenance["collected_at_utc"],
    "sha256": hashlib.sha256(
        json.dumps(observation, sort_keys=True).encode("utf-8")
    ).hexdigest(),
    "observation": json.dumps(observation, sort_keys=True),
    "provenance": provenance,               # CONTRACTS shape (7 keys, has repository_path_or_url)
    "sensitive": False,
    # NOTHING ELSE -- additionalProperties: false. No authorization_id here (G-9).
}
```

### Interpreter-bound commands this phase must use

```bash
# Full suite. 312 tests collected at HEAD 9e0cdc45e6 before any Phase 3 file exists (VERIFIED).
./.venv/Scripts/python.exe -m pytest -q

# Scoped lint -- NEVER repo-wide, NEVER --fix (CLAUDE.md:71-74).
./.venv/Scripts/python.exe -m ruff check src/hayes_verify/aa4_real_evidence.py \
  src/hayes_verify/aa4_fixture_evidence_provider.py src/hayes_verify/contracts.py \
  tests/test_aa4_real_evidence*.py tests/test_aa4_fixture_evidence_provider.py

# Contract freeze intact -- Gate B-2. Exits 0 today (VERIFIED).
./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .

# Config drift -- D-01. Exits 0 today (VERIFIED).
git diff --quiet -- pyproject.toml
```

## Runtime State Inventory

Phase 3 is greenfield-additive, not a rename or migration. Each category is answered explicitly
rather than left blank, per the checklist.

| Category | Items found | Action |
|----------|-------------|--------|
| Stored data | **None.** No database, no persisted evidence store. `.gitignore:11-12` ignores `generated/` and `evidence/`; `evidence/` does not exist [VERIFIED: absent from `ls -la`] | none |
| Live service config | **None.** No external service is configured or contacted. The only live path in the repo is `github_collectors._run_gh` (`:15-22`), which Phase 3 does not touch | none |
| OS-registered state | **None.** No scheduled task, service, or daemon registration in the repo | none |
| Secrets / env vars | **None consumed by Phase 3.** `aa4_git_object_provider.ALLOWED_GIT_ENV_NAMES` (`:70-91`) is Phase 2's, unchanged. Phase 1's DPAPI credential path is not on Phase 3's surface | none |
| Build artifacts | `__pycache__/` and `.pytest-temp/` exist and are gitignored (`.gitignore:2,9`). Both must be excluded from every tree derivation (G-4) | exclude in gates |

## Environment Availability

| Dependency | Required by | Available | Version | Fallback |
|------------|-------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | ✓ | CPython 3.12 (`.cpython-312` artifacts) | none — mandatory (C-4) |
| `jsonschema` | EVIDENCE-04 | ✓ | 4.26.0 | none |
| `referencing` | EVIDENCE-04 `$ref` | ✓ | bundled with jsonschema | none — mandatory (G-6) |
| `pytest` | all criteria | ✓ | 8.4.2 | none |
| `ruff` | phase gate | ✓ | 0.16.3 | none |
| `git` | Gate B-2, D-01 check | ✓ | used successfully throughout this research | none |
| `rfc3339-validator` | would enable `format: date-time` | ✗ | — | **Own predicate** — do not install (G-5) |
| Network / `gh` CLI | **must NOT be reachable** | intentionally unused | — | n/a — its absence is the requirement |

**Missing with no fallback:** none.
**Missing with fallback:** `rfc3339-validator` → hand-written character predicate, per Pattern 4.

---

## Validation Architecture

### Test framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 [VERIFIED: `pytest --version`] |
| Config file | `pyproject.toml:25-28` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| Import mode | default `prepend`; **no** `tests/__init__.py`, **no** `conftest.py` (G-2) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py -q` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` |
| Baseline | 312 tests collected at HEAD `9e0cdc45e6` [VERIFIED: `--collect-only -q`]; all-pass status **UNVERIFIED** — Wave 0 must measure it |

### Phase requirements → test map

| Req | Behaviour | Type | Automated command | File exists? |
|-----|-----------|------|-------------------|--------------|
| EVIDENCE-01 | Every record carries a contracts-shaped provenance stamp | unit | `pytest tests/test_aa4_real_evidence.py::test_every_record_carries_a_contracts_provenance_stamp -x` | ❌ Wave 0 |
| EVIDENCE-01/04 | Record provenance and envelope provenance are distinct, mutually-invalid shapes | unit | `pytest tests/test_aa4_real_evidence.py::test_evidence_provenance_and_envelope_provenance_are_distinct_shapes -x` | ❌ Wave 0 |
| EVIDENCE-02 | Absent authorization → tier-1 `EVIDENCE_AUTHORIZATION_ABSENT` | unit | `pytest tests/test_aa4_real_evidence.py::test_absent_authorization_is_a_tier_one_governed_stop -x` | ❌ Wave 0 |
| EVIDENCE-02 | Malformed authorization never collapses into expired | unit | `pytest tests/test_aa4_real_evidence.py::test_malformed_authorization_is_not_reported_as_expired -x` | ❌ Wave 0 |
| EVIDENCE-02 | Unavailable/malformed clock never yields "unexpired" | unit | `pytest tests/test_aa4_real_evidence.py::test_broken_clock_never_reports_unexpired -x` | ❌ Wave 0 |
| EVIDENCE-02 | Attribution absent → its own named stop | unit | `pytest tests/test_aa4_real_evidence.py::test_unattributable_authorization_is_named_distinctly -x` | ❌ Wave 0 |
| EVIDENCE-03 | Expired `AA4-BLUTO-ONE-RUN-002` → `BLOCKED`, never PASS/FAIL | unit | `pytest tests/test_aa4_real_evidence.py::test_expired_authorization_yields_blocked_never_a_verdict -x` | ❌ Wave 0 |
| EVIDENCE-03 | Absent and expired are **distinctly named** stops | unit | `pytest tests/test_aa4_real_evidence.py::test_absent_and_expired_are_distinct_reason_codes -x` | ❌ Wave 0 |
| EVIDENCE-03 | `Z` and `+00:00` for one instant give one verdict | unit | `pytest tests/test_aa4_real_evidence.py::test_timestamp_offset_form_does_not_change_the_verdict -x` | ❌ Wave 0 |
| EVIDENCE-03/05 | No Phase 3 file constructs a `wave2d_evaluation_result` | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_emits_no_evaluation_result -x` | ❌ Wave 0 |
| EVIDENCE-04 | Records validate against the contracts evidence schema (**positive** path, zero errors) | unit | `pytest tests/test_aa4_real_evidence.py::test_records_validate_against_the_contracts_evidence_schema -x` | ❌ Wave 0 |
| EVIDENCE-04 | Validator rejects a malformed record with the **specific** message | unit | `pytest tests/test_aa4_real_evidence.py::test_contracts_validator_rejects_malformed_record -x` | ❌ Wave 0 |
| EVIDENCE-04 | `control_id` is `EMS-CTRL-039`, not `CTRL-039` | unit | `pytest tests/test_aa4_real_evidence.py::test_control_id_uses_the_contracts_prefix -x` | ❌ Wave 0 |
| EVIDENCE-04 | Widened check enum accepts Phase 3's check names | schema | `pytest tests/test_aa4_governed_result_schema.py::test_phase_three_check_names_validate -x` | ⚠️ file exists, test ❌ |
| EVIDENCE-05 | No promotion surface reached (Gate B-1) | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_no_phase_three_file_reaches_a_promotion_surface -x` | ❌ Wave 0 |
| EVIDENCE-05 | Contract freeze unbroken (Gate B-2) | command | `./.venv/Scripts/python.exe scripts/validate_contract_bundle.py --root .` | ✅ script exists, passes |
| EVIDENCE-06 | Pure module import closure is allowlisted (Gate F-1) | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_real_evidence_import_closure_is_allowlisted -x` | ❌ Wave 0 |
| EVIDENCE-06 | No network-capable import anywhere in the phase surface (Gate F-2) | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_network_capable_imports_are_confined -x` | ❌ Wave 0 |
| EVIDENCE-06 | Every record's source is a declared local fixture (Gate F-3) | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_every_record_source_is_a_declared_local_fixture -x` | ❌ Wave 0 |
| (all) | Analyser is the proved launcher analyser, not a copy | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_purity_analyser_is_the_launcher_gates_analyser -x` | ❌ Wave 0 |
| (all) | File surface derived from the tree, not enumerated | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_file_surface_is_derived_from_the_tree -x` | ❌ Wave 0 |
| TEST-03 | No key material in any Phase 3 file | structural | `pytest tests/test_aa4_real_evidence_purity.py::test_phase_three_files_exist_and_carry_no_key_material -x` | ❌ Wave 0 |

**Every structural gate above must carry an inline synthetic non-vacuity control**, in the form
established at `tests/test_aa4_live_runtime_purity.py:129-131`, `:162-163`, `:367-377`. A gate
without one does not satisfy `CLAUDE.md:36-41`.

### Sampling rate

- **Per task commit:** `./.venv/Scripts/python.exe -m pytest tests/test_aa4_real_evidence.py tests/test_aa4_real_evidence_purity.py -q`
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -q` (full suite) **plus** the scoped
  ruff command **plus** `git diff --quiet -- pyproject.toml`
- **Phase gate:** full suite green, `validate_contract_bundle.py --root .` exit 0, scoped lint clean,
  and the mitigation-enforcement audit (every `mitigate` row's named check confirmed to exist and to
  be non-vacuous) before `/gsd:verify-work`

### Wave 0 gaps

- [ ] `tests/test_aa4_real_evidence.py` — behaviour + governed stops (EVIDENCE-01…04)
- [ ] `tests/test_aa4_real_evidence_purity.py` — Gates B-1, F-1, F-2, F-3, surface derivation, key-material sweep
- [ ] `tests/test_aa4_fixture_evidence_provider.py` — the impure module's own tests
- [ ] `tests/fixtures/aa4_evidence/` — authorization fixtures (expired = the real `002` window;
      active; malformed; unattributable) + evidence fixtures
- [ ] `schemas/aa4_governed_result.schema.json` — widen check enum **before** any module emits a record
- [ ] `tests/test_aa4_governed_result_schema.py` — add `test_phase_three_check_names_validate`
- [ ] `src/hayes_verify/contracts.py` — add `validate_evidence()` with the `referencing.Registry`
- [ ] **Measure the 312-test baseline green/red** before any change (G-11)

Framework install: **none required** — pytest 8.4.2 and ruff 0.16.3 are present.

### Manual-only verification

Criterion 3's judgement residue (§B) — whether the surface's design respects the EMS boundary in
spirit, beyond what Gates B-1/B-2 mechanize. This is a `checkpoint:human-verify`. Per
`CLAUDE.md:45-53` an agent may prepare a recommendation but **may not rule**, and it is never
auto-approvable regardless of `workflow.auto_advance`. If it has not been performed, the correct
record is that it has not been performed.

---

## Security Domain

`security_enforcement` is not set in `.planning/config.json` [VERIFIED: the file contains only
`workflow.use_worktrees` and `workflow._auto_chain_active`], so it is treated as enabled.

### Applicable ASVS categories

| Category | Applies | Standard control here |
|----------|---------|-----------------------|
| V2 Authentication | **No** | Phase 3 issues no token and authenticates to nothing (EVIDENCE-06) |
| V3 Session Management | **No** | No sessions |
| V4 Access Control | **Yes** | The one-run authorization gate is the access-control decision. Fail-closed, tier-1 default (§C) |
| V5 Input Validation | **Yes** | `jsonschema` Draft 2020-12 against the frozen contracts schema, **with** a `referencing.Registry`; plus pure character predicates for the timestamp (`format` is inert — G-5) |
| V6 Cryptography | **Partial** | `hashlib.sha256` for record digests only. No key material, no signing. Never hand-rolled |
| V7 Error Handling & Logging | **Yes** | Never raise (D-05); every failure is a returned governed dict. No logging module may be imported — `logging` is a purity violator fixture (`tests/fixtures/aa4_purity/violator_logging.py`) |
| V12 Files & Resources | **Yes** | Fixture reads confined to the impure module; paths confined by `_require_in_repo` |
| V14 Configuration | **Yes** | `pyproject.toml` byte-unchanged; `contracts/` hash-frozen (G-7) |

### Known threat patterns for this stack

| Pattern | STRIDE | Standard mitigation (with its named enforcer) |
|---------|--------|-----------------------------------------------|
| Authorization-absent silently treated as authorized | Elevation of Privilege | Tier-1 default + `test_absent_authorization_is_a_tier_one_governed_stop` |
| "Could not verify" conflated with "verified OK" | Repudiation | D-11 two-tier precedence tuple + `test_broken_clock_never_reports_unexpired` |
| Evidence promoted past the EMS boundary | Elevation of Privilege | Gate B-1 (AST) + Gate B-2 (freeze) + `promotion_state` const (probe P1/P2) |
| Network reached in "static" mode | Information Disclosure | Gate F-1 (import closure) + Gate F-2 (network-import sweep) |
| Fabricated evidence not traceable to a fixture | Tampering | Gate F-3, derived from the fixture directory |
| A gate that cannot fail (the `T-2-43` class) | Repudiation | Mandatory inline synthetic control on every structural gate; tree-derived surfaces |
| Purity claim wider than the capability (the CR-03 class) | Elevation of Privilege | Zero-argument callable seams only (probe R1); state the narrower true claim in any threat row |
| Path traversal out of the repo via a fixture path | Tampering | `_require_in_repo` (`test_aa4_launcher_purity.py:67-73`) applied to every fixture path |
| Wrong-repository analysis via the sibling worktree | Spoofing | `./.venv/Scripts/python.exe` binding (C-4) + the origin guard (`test_first_party_origin_outside_repo_is_rejected`) |

---

## Assumptions Log

Claims below are **not** verified in this session and need confirmation before becoming locked
decisions.

| # | Claim | Section | Risk if wrong |
|---|-------|---------|---------------|
| A1 | The recommended one-run authorization record shape (7 fields) | §C | Wrong shape propagates into Phase 4's ORCH-03 sealed record; rework across two phases |
| A2 | 5 new check names (enum 8 → 13) | §D | Under-widening ⇒ every record fails schema validation; over-widening ⇒ dead enum values |
| A3 | The two-module split (pure + one impure) is right for Phase 3 | §E | Grounded in three verified premises (R1/R2/R4), but the boundary placement is judgement |
| A4 | The proposed `EVIDENCE_*` codes and their tier assignments | §C | A miscategorized code inverts D-11 precedence and lets a could-not-verify read as verified-failed |
| A5 | Normalization-at-the-seam (option a) beats integer tuples (option b) | §C | Both work; (a) is a style preference |
| A6 | The `fixture:` source prefix convention | §F | Cosmetic, but Gate F-3 keys off it |
| A7 | Widening `FORBIDDEN_CALLS` would not break Phases 1–2 | §E | **Explicitly untested.** Would break the shared gates if wrong |
| A8 | All 312 baseline tests currently pass | G-11 | HEAD is a `wip … closing gates unrun` commit; a red baseline would be mistaken for Phase 3 breakage |

**UNVERIFIED items, restated plainly:** A1–A8 above, plus — `jsonschema.RefResolver`'s behaviour in
4.26.0 (not tested, and not needed); whether the full suite is currently green (only collection was
verified); and whether widening `FORBIDDEN_CALLS` regresses existing files.

## Open Questions

1. **Who is `AA4-BLUTO-ONE-RUN-002` attributed to?**
   *Known:* the window, `2026-08-27T16:29:37Z`–`17:29:37Z`, and that it expired unused
   (`handoff.md:23`). CTRL-039's reviewer is `jo2082` (`tests/test_aa4_live_runtime_purity.py:170`).
   *Unclear:* no `granted_to` / `granted_by` is recorded anywhere.
   *Recommendation:* EVIDENCE-02 names attribution as a distinct property, so the field must exist.
   Take it to `/gsd:discuss-phase` — do not invent a grantee. An authorization fixture whose
   attribution field is a placeholder must block under `EVIDENCE_AUTHORIZATION_UNATTRIBUTABLE`, not
   pass.

2. **Should the READY_STATIC path exist at all in Phase 3?**
   A fixture authorization that is active and unexpired would let the surface reach `READY_STATIC`
   and emit fixture evidence. That is within scope (`REQUIREMENTS.md:8-12`: "'Operator can X' means
   the capability exists and is exercised against fixtures"). But it means the repo will contain a
   fixture representing a *valid* authorization, which a careless reader could mistake for a real
   grant. *Recommendation:* build it, and name the fixture unmistakably
   (`authorization_synthetic_active_NOT_A_REAL_GRANT.json`) with an in-file note. Worth a human
   decision.

3. **Does Phase 4 need the authorization evaluator, or does Phase 3 own it outright?**
   ORCH-03 and ORCH-05 (`REQUIREMENTS.md:47,49`) both need authorization window logic. *Unclear:*
   whether Phase 4 imports Phase 3's evaluator or duplicates it. *Recommendation:* Phase 3 should
   design the authorization record and its predicates as a reusable, independently-importable
   surface, and flag the coupling to the Phase 4 planner now.

4. **Should `FORBIDDEN_CALLS` be widened to close the injected-`Path` gap?**
   *Known:* the gap is real (probe R1). *Unclear:* whether widening regresses Phases 1–2 (A7).
   *Recommendation:* do **not** widen in Phase 3. Close the gap locally by mandating zero-argument
   callable seams, and record the analyser limitation explicitly so no threat row overclaims. If
   widening is wanted, make it its own task with a full-suite regression run.

---

## Sources

### Primary (HIGH confidence — read in full or executed today)

- `CLAUDE.md` (82 lines) — project standard
- `AUTHORITY.md` (19 lines) — the EMS boundary
- `.planning/REQUIREMENTS.md` (146 lines) — EVIDENCE-01…06 at `:36-41`
- `.planning/ROADMAP.md:103-112` — Phase 3 goal and four success criteria
- `.planning/phases/01-github-app-launcher/01-CONTEXT.md` — D-11 `:103`, D-14 `:126-132`,
  D-15 `:133-138`, D-16 `:139-144`, D-17 `:145-148`, D-19 `:158-159`, contracts-layer ruling `:226-228`
- `.planning/phases/02-.../02-CONTEXT.md` — D2-05 `:53`, D2-07 `:60`, D2-09 `:72`, D2-13 `:95`
- `src/hayes_verify/aa4_live_runtime.py` (795 lines) — the vocabulary/envelope pattern
- `src/hayes_verify/aa4_git_object_provider.py` (274 lines) — the impure-module pattern
- `src/hayes_verify/contracts.py`, `provenance.py`, `pilots/github_collectors.py`
- `tests/test_aa4_launcher_purity.py:1-200`, `tests/test_aa4_live_runtime_purity.py` (406 lines),
  `tests/test_aa4_governed_result_schema.py` (169 lines)
- `schemas/aa4_governed_result.schema.json`, all four `contracts/schemas/*.json`,
  `contracts/contract_freeze.json`, `contracts/consumer_manifest.json`,
  `contracts/registry/evaluation_status_vocabulary.json`
- `scripts/validate_contract_bundle.py`, `pyproject.toml`, `.gitignore`, `handoff.md:22-23`

### Executed probes (HIGH confidence — all under `./.venv/Scripts/python.exe`)

| Probe | Established |
|-------|-------------|
| H1/H2 | The two provenance schemas are mutually incompatible |
| H3, A7 | `format: date-time` is inert, twice over |
| H4, A3, A4 | The `$ref` is unresolvable by default; the vacuity trap is precise |
| A1, A2 | `referencing.Registry` fixes it, both directions |
| A5, A6, A8 | `control_id`/`sha256` patterns and `additionalProperties` do bite |
| A9 | `github_collectors._evidence()`'s shape is contract-valid |
| P1–P3 | `promotion_state` const rejects `PROMOTED` and `QUALIFIED_NOT_PROMOTED` |
| P4–P7 | The result schema cannot express a non-verdict |
| R1 | **`assert_pure` does not catch injected-`Path` reads** |
| R2, R4 | `pathlib` and `datetime` imports are rejected |
| R3 | The callable-Protocol seam passes for the right reason |
| — | `validate_contract_bundle.py --root .` → PASS, 0 errors |
| — | `pytest --collect-only -q` → 312 collected |
| — | `git status --porcelain` → 7 modified, 248 untracked |

### Not consulted

No Context7 lookup, no WebSearch, no WebFetch. Every question in this phase is about *this
repository's* frozen contracts, locked decisions, and existing gates — external documentation could
not have answered any of them, and training-data claims about `jsonschema` behaviour were replaced
with measurements (H3/H4 in particular contradict the naive expectation).

## Metadata

**Confidence breakdown:**

| Area | Level | Reason |
|------|-------|--------|
| Contracts layer (§A) | **HIGH** | Every claim executed; the incompatibility measured in both directions |
| AUTHORITY boundary (§B) | **HIGH** for the facts, **MEDIUM** for the proposed gate | Boundary text and the three existing enforcers verified; Gate B-1's exact forbidden-name set is a design proposal |
| Authorization (§C) | **HIGH** for the negative finding, **LOW** for the shape | "No structured record exists" is verified by several independent searches; the 7-field shape is invented and needs user confirmation |
| Vocabulary (§D) | **HIGH** for the pattern, **MEDIUM** for the widening count | Pattern read from source with line numbers; enum history from `git log -p`; the count of 5 is judgement |
| Purity split (§E) | **HIGH** on premises, **MEDIUM** on recommendation | R1/R2/R4 measured; boundary placement is judgement |
| Fixture-only (§F) | **HIGH** | Collector read in full; its record shape independently validated |
| Landmines (§G) | **HIGH** | Every one of the eleven has a command or `file:line` behind it |

**Research date:** 2026-08-29
**Valid until:** stable while HEAD is `9e0cdc45e6` and `contracts/` stays frozen. Re-verify G-1
(check enum), G-3 (ruff config), and G-11 (baseline count) if any of `schemas/`, `pyproject.toml`,
or `tests/` changes before planning begins.

**Scope attestation.** No live run, live evidence acquisition, result persistence, assessment,
GitHub App use against the target repository, workflow dispatch, push, merge, or binding activation
occurred during this research. No file under `src/`, `tests/`, `schemas/`, or `contracts/` was
created or modified. All probe scripts were written to the session scratchpad outside the
repository. Authorization ledger unchanged: AA4 executions `0`; `AA4-BLUTO-ONE-RUN-002` expired and
unused.
