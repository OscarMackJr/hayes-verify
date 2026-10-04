# Phase 34: Per-Control Evidence Design, W1 Request & Blocking Design Ruling - Research

**Researched:** 2026-10-04
**Domain:** fixture-only governed design records, a pure derivation function, a W1 request, and a blocking human checkpoint, in a pinned brownfield Python repository
**Confidence:** HIGH on repo facts and pins (read and measured this session); MEDIUM on new-record design; the fork option sets are neutral summaries of research files, not rulings

Provenance tags: `[VERIFIED: <tool/file>]` read or measured this session; `[CITED: file:line]` repo text; `[ASSUMED]` agent inference or training knowledge, needs confirmation. No external package is introduced, so the Package Legitimacy Audit is empty (see below).

<user_constraints>
## User Constraints (from 34-CONTEXT.md)

### Locked Decisions
All D34-01..21 were selected by the developer at the orchestrator's own AskUserQuestion on 2026-10-04 (verbatim in `34-DISCUSSION-LOG.md`). **This discussion ruled no DESIGN-03 fork.**

- **D34-01 Sealed package: lengths only.** The measurement script reads the sealed v4.1 package (`evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`) read-only and commits only per-field statistics: minimum and maximum length, character class, count. No value, no content. It also reads committed sources: the approved profile, EMS catalog reads at pin `62a8955d…` through the git reader, the recorded transport corpus, and DEMO-0 records. It writes nothing under `evidence/` (digest-pinned in `tests/test_aa4_run_record_sink.py`). RiskMVP is private.
- **D34-02 No exemplar means no cap, recorded unknown.** A field with no real exemplar anywhere (service, organizational or EMS-class evidence) gets no measured cap, at most a structural bound. The measurement record lists it as "no real exemplar", and the pinning test asserts that list. No invented cap (the Phase 32 31-character lesson).
- **D34-03 Scope: this phase's schemas plus a reusable table.** Caps are pinned for every schema Phase 34 writes (design record, W1 request, ruling record, counts record). The measurement is a committed field-length table; Phases 35-37 must cite it by test when they add caps.
- **D34-04 Location: `docs/demo3/` JSON plus a committed script.** JSON records, per source and per field: minimum and maximum length, character class, count, source digest. Produced by a committed, re-runnable script. A test pins the caps against the JSON.
- **D34-05 Format: JSON, closed schema and rendered `.md`.** Record is JSON under `docs/demo3/`; closed sibling schema with `additionalProperties: false`, a `const` "Hayes proposal" label on every row, negative controls. One renderer produces a `.md` view checked against the JSON (Phase 32 packet pattern). The developer reads the `.md` at DESIGN-03.
- **D34-06 Criteria as structured fields plus prose.** Closed fields (observation read, comparison kind, expected value or shape) plus a short prose statement. Any threshold not yet ruled (freshness window, sample size, review count, tag pattern) is listed explicitly as `unruled`. Phase 36 evaluators are checked field by field.
- **D34-07 Unsupported reason as a closed code enum plus a note.** Reason codes are a closed set pinned by an equality test (illustrative: `SHAPE_UNKNOWN`, `OWNER_ISSUED_RECORD_ONLY`, `EMS_ISSUED_RECORD_ONLY`, `NO_OBSERVABLE_CONTENT`; the planner fixes the final set). Each carries a free-text note. The derivation counts controls by reason.
- **D34-08 Named slots per control.** Each row lists named evidence slots: slot id, evidence class, source, minimum count measured or declared. Replaces the invented `EVIDENCE_MINIMUM_RECORD_COUNT = 2`. The CTRL-052 catalog/scope evidence-authority disagreement is recorded on its row as found, never remapped. (See Open Question 1: the premise does not hold at the pin.)
- **D34-09 Fork dependencies tagged, proposals neutral.** Each row carries a closed list of the DESIGN-03 fork ids it depends on (for example `SEAM`, `CRITERIA_SOURCE`, `NO_CRITERION_OUTCOME`, `VOCABULARY`, `PRESENCE_ONLY`, `EMS_ACQUISITION`, `CTRL_033`). Rows propose without presuming any fork's answer. The checkpoint packet groups rows by fork.
- **D34-10 The record is frozen at the ruling.** The pre-ruling record is committed and digest-pinned as exactly what the developer ruled on. The ruling's effect lives in a separate ruling record and in the counts record, both citing that digest. Rows are never amended in place.
- **D34-11 The ruling is an explicit input.** `derive(rows, ruling)` is written and tested before the checkpoint. The ruling is a closed, typed input in which each fork is an admitted value or `NOT_RULED`. `NOT_RULED` always resolves to the conservative state, never toward evaluable. After DESIGN-03 the recorded ruling is fed in and counts are committed.
- **D34-12 The packet shows computed per-fork consequences.** Figures such as "admitting the seam moves fixture-evaluable from X to Y" are produced by the derivation function and checked by a fidelity test. The packet carries no agent-authored figure and no agent conclusion.
- **D34-13 Location: a new pure `src/hayes_verify/demo3_*` module** (for example `demo3_support_derivation.py`). No I/O beyond its arguments, an import-closure test, and a SEC-23-01 outside-glob row pre-registered for it. After adding it, run the Phase 15 discovery-token check (`tests/test_demo0_*.py`). Phase 37 reuses it.
- **D34-14 A state and reason per control, and two counts.** Each control gets `fixture_evaluable` (boolean plus reason code) and `live_reachable` (boolean plus reason code). Each count plus its complement sums to 21, asserted. The bare word "supported" is never used.
- **D34-15 `live_reachable` comes from the real applicability result.** The input is the W1-02 result: the existing demo1a applicability resolution at the confirmed EMS pin. Today false for all 21 with `EMS_NOT_APPLICABLE_RULE_ABSENT`, as a measured figure, not a constant.
- **D34-16 The pre-registered counts record is built by code.** JSON plus `.md` under `docs/demo3/`, built by the derivation from the frozen record and the ruling record. Cites both digests and the ruling commit; holds each control's state and reason and the two counts; states the figures are an expectation, not a measurement. A binding test ties it to the ruling commit. Committed after the ruling and before Phase 36; Phase 37 compares against it.
- **D34-17 The W1 request is JSON plus `.md` under `docs/demo3/`.** Closed schema: a request id; the 21 control ids read from the profile; `transmission_status` const `NOT_TRANSMITTED`; a no-answer statement. Cites `EMSREQ-APPLIC-RULES` by reference, never edits `DEMO_1A_EMS_AUTHORITY_REQUESTS.md`. A sweep test proves the not-transmitted marker is present and no answer or EMS-value text appears. Transmitting is the developer's act.
- **D34-18 Bound to v4.1 by digests and the pin.** Cites sha256 of `docs/demo1b/DEMO_1B_W1_PREDICTION.json` (`33228caa…`), of the DEMO-1 acceptance packet and acceptance record, EMS pin `62a8955dc28d9458cd1167fad314926e057c31fc`, and the target tuple. A test recomputes each digest from the committed files.
- **D34-19 W1-02 rests on git reads at the pin plus a live-path sweep.** Same reader basis as `tests/test_demo1a_w1_diagnosis.py`: `../ems` read only by git object at `CONFIRMED_EMS_PIN`, never its working tree, never written. Asserts 21/21 `EMS_NOT_APPLICABLE_RULE_ABSENT` through the real resolution. A second named test sweeps every new `demo2_*` / `demo3_*` module and fixture on the live path for any Hayes-supplied EMS value (for example `HAYES_HYPOTHETICAL_*`), with a planted negative control.
- **D34-20 One question per fork, each offering "Not ruling now".** Six questions: `SEAM`, `CRITERIA_SOURCE`, `NO_CRITERION_OUTCOME`, `VOCABULARY` / `PRESENCE_ONLY`, `EMS_ACQUISITION`, `CTRL_033`. Closed options plus "Not ruling now". Asked only by the orchestrator's own AskUserQuestion in the main session, at most 4 per call, never through a subagent. Each recorded verbatim with the question and options exactly as asked. Never auto-approved, never answered by agent text.
  - Record follows the Phase 32 pattern: review packet committed first (frozen rows grouped by fork, computed per-fork consequences, no agent conclusion); then the checkpoint `.md` with the verbatim ruling committed alone; then a closed JSON ruling record built by code and bound to that ruling commit, which is the derivation's `ruling` input. If the checkpoint has not been performed, the record says so.
  - A partial ruling closes only what it rules. Counts are pre-registered with unruled forks as `NOT_RULED`, resolving conservatively. Unruled forks are listed as open; Phase 35/36 work depending on them stays blocked (no EMS-class seam form until `EMS_ACQUISITION` is ruled). The phase may close on the ruled part.
- **D34-21 Run mode: unattended to the gate.** DESIGN-04, DESIGN-01/02 and W1 run without stopping, then stop at the DESIGN-03 checkpoint. Developer-decision stops on the way (forced assertion changes, pinned-file edits) still stop.

### Claude's Discretion
- Exact file names under `docs/demo3/`, schema ids, the derivation module name, test module and function names. Keep new test modules outside the `test_demo1a_phase*_governance` glob families and check the Phase 15 discovery-token rule.
- The final reason-code set and the final fork-id set. Each fork id must map one-to-one to a DESIGN-03 item named in REQUIREMENTS.md.
- The wording and option lists of each DESIGN-03 question, drawn from the research forks without presuming an answer. Any "(Recommended)" marker is labelled as the orchestrator's recommendation.
- How the measurement script handles absence of the sealed package. Follow the Phase 32 precedent: skip with a named reason, never fabricate.

### Deferred Ideas (OUT OF SCOPE)
None. The discussion stayed within phase scope. The DESIGN-03 forks are not deferred: they belong to this phase's own checkpoint. Out of scope (CONTEXT domain): acquisition seams (Phase 35), collectors and evaluators (Phase 36), the observations channel and package schema (Phases 35/37), and any answer to a DESIGN-03 fork.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| DESIGN-01 | 21-row per-control record read from the profile, `const` Hayes-proposal label, class, slots, observation, criterion or unsupported reason | Profile shape and per-class counts (§ Profile); closed-schema pattern from Phase 32 (§ Phase 32 pattern); catalog facts per control (§ EMS facts at the pin) |
| DESIGN-02 | Two terms defined before evaluator code; one function derives state and reason; counts sum to 21; pre-registered after the ruling | Pure-module pins (§ Governance pins); `derive(rows, ruling)` design (§ Architecture); counts record binding (§ Phase 32 pattern) |
| DESIGN-03 | Blocking checkpoint on the open forks, orchestrator-only, verbatim | Fork option sets (§ DESIGN-03 forks); checkpoint mechanics and pitfalls (§ Checkpoint) |
| DESIGN-04 | Real shapes measured before any cap; every cap pinned by a named test | Source inventory and measured lengths (§ Field-length sources); Phase 32 lesson and skip form |
| W1-01 | W1 request for `not_applicable_rule` covering 21 controls, bound to v4.1, filed untransmitted | Digests (§ Digests); register facts (§ W1) |
| W1-02 | Named test: 21/21 refuse `EMS_NOT_APPLICABLE_RULE_ABSENT`; no Hayes value on the live path | Exact API and reusable test body (§ W1-02 API) |
</phase_requirements>

## Summary

Phase 34 adds no external dependency and no certified-file edit. Everything it builds is new files under `docs/demo3/`, one pure `src/hayes_verify/demo3_*` module, tests-resident helpers (the Phase 32 pattern), and new `tests/test_demo3_*.py` modules. The 21-control set, classes and ids are read from the approved profile through `demo1a_profile_approval_gate.load_approved_profile`; W1-02 is the diagnosis test's own reader basis re-run through `resolve_control_applicability`. The one governance edit that is unavoidable is additive-in-spirit but numerically forced: the SEC-23-01 tripwire count goes 44 to 45 in `tests/test_demo1a_profile_boundaries.py` when the derivation module lands (D34-13 pre-authorises it; precedent is D30-06).

Two measured findings the planner must act on. First, **at the confirmed pin the EMS catalog and the scope registry agree for CTRL-052** (both ORGANIZATION / "Organizational evidence"), and none of the 21 profiled controls disagrees; the 14 disagreeing controls are all outside the profile. The CTRL-052 "disagreement" in D34-08, ROADMAP and research is not reproducible at the pin (Open Question 1). Second, **none of the 21 controls has a `description` in the EMS catalog** (15 of 80 controls do, none profiled), so no committed EMS text defines what any control requires; this bears directly on the `CRITERIA_SOURCE` fork and means every criterion in the design record is a Hayes proposal built from control names.

**Primary recommendation:** Build in seven sequential plans: measurement, design record, derivation module, W1 request and W1-02, review packet, blocking checkpoint (orchestrator only, `autonomous: false`), then ruling record and counts record (blocked on the checkpoint). Reuse Phase 32 patterns by copying, not importing, except the pure sealed-package helper `tests/demo1b_sealed_package.py`, whose import is a planner choice.

## Architectural Responsibility Map

This is a documents-and-tests phase; "tiers" are repository layers.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Field-length measurement and its JSON | tests-resident helper + `docs/demo3/` record | none | Reads sealed package and git objects; must not be a `src` module (no new network-capable or I/O module on the live path) |
| Design record rows and closed schema | `docs/demo3/` JSON + schema | tests-resident builder/renderer | Hayes proposals, never a profile edit; sibling of the ruled profile |
| `derive(rows, ruling)` | new pure `src/hayes_verify/demo3_*` module | tests supply real applicability records | D34-13: reused by Phase 37, so it must be importable and I/O-free |
| W1 request | `docs/demo3/` JSON + `.md` | tests recompute digests | New file; `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` stays byte-stable |
| W1-02 proof | tests (git-reader basis) | none | Calls `resolve_control_applicability`; reads `../ems` by git object only |
| DESIGN-03 checkpoint | orchestrator main session (AskUserQuestion) | `.planning/phases/34-*/` records | Never a subagent; never agent text |
| Ruling record and counts record | tests-resident builder + `docs/demo3/` | binding test | Built by code from the ruling commit, Phase 32 pattern |

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| jsonschema | 4.26.0 (venv; `pyproject` `>=4.23,<5`) | Closed-schema validation, `Draft202012Validator` | Already the repo's schema validator `[VERIFIED: ./.venv/Scripts/python.exe import]` |
| PyYAML | 6.0.3 (`>=6.0,<7`) | `safe_load` of `registry/control_catalog.yaml` at the pin | Already a declared dependency `[VERIFIED: pyproject.toml, venv import]` |
| pytest | 8.4.2 | Test runner, always with `-p tests.aa4_suite_netblock` | Pinned by repo `[CITED: .planning/research/v5.0/SUMMARY.md]` |
| stdlib `json`, `hashlib`, `re`, `ast`, `typing.Final` | n/a | Records, digests, source sweeps | Phase 32 builders use only these |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Tests-resident measurement script | `scripts/*.py` | `scripts/` carries a pinned ungated E501 population (345 lines / 94 files, `tests/test_lint_line_length_regression.py:244-245`); a tests-resident helper is on the gated surface instead. Prefer tests-resident `[ASSUMED]` |
| Copy Phase 32 builder patterns | Import `tests/demo1b_acceptance_builder.py` | CONTEXT says copy, do not import or edit |

**Installation:** none. `git diff --quiet -- pyproject.toml` must stay exit 0.

## Package Legitimacy Audit

No external package is installed or recommended. All libraries above are already declared in `pyproject.toml` and importable in `./.venv`.

**Packages removed due to slopcheck [SLOP] verdict:** none (none checked; none new)
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
 committed sources (read-only)                      sealed v4.1 package (lengths only)
 profile JSON | EMS catalog+scope registry          evidence/demo1a_runs/demo1b-...  (skip if absent)
 at pin via git reader | transport corpus | DEMO-0              |
        \_____________________|______________________________/
                              v
          [34-01] tests/demo3_field_measurement.py --> docs/demo3/FIELD_LENGTH_MEASUREMENT.json
                              | (caps pinned by test; "no real exemplar" list asserted)
                              v
 profile (21 ids, classes) --> [34-02] design-record builder --> DESIGN_RECORD.json (+schema, +render .md)
                              |                                   rows: Hayes proposal const, slots,
                              |                                   criterion|unsupported reason, fork tags
                              v
          [34-03] src/hayes_verify/demo3_support_derivation.py  derive(rows, ruling, applicability)
                              ^                                         |
   [34-04] real resolution at pin (W1-02) -------- applicability ------+--> per-control state+reason, two counts (sum 21)
          W1 request (NOT_TRANSMITTED, digests)                          |
                                                                          v
          [34-05] review packet (rows grouped by fork + COMPUTED consequences) -- commit K
                                                                          v
          [34-06] BLOCKING checkpoint: orchestrator AskUserQuestion x6 -> checkpoint .md committed alone (R)
                                                                          v
          [34-07] ruling record (built by code, bound to R) --> derive(rows, ruling) --> COUNTS record JSON+.md
```

### Recommended Project Structure
```
docs/demo3/
├── FIELD_LENGTH_MEASUREMENT.json          # D34-04, digest of each source, lengths only
├── DESIGN_RECORD.json  (+ .schema.json, .md)   # 21 rows, frozen at ruling (D34-10)
├── W1_REQUEST.json     (+ .schema.json, .md)   # NOT_TRANSMITTED
├── DESIGN_RULING_RECORD.json (+ .schema.json)  # after R; built by code
└── EXPECTED_COUNTS.json (+ .schema.json, .md)  # after R, before Phase 36
src/hayes_verify/demo3_support_derivation.py    # pure
tests/demo3_field_measurement.py                # helper (not a test; name outside test_*.py)
tests/demo3_design_builder.py                   # builders and renderer (not a test)
tests/test_demo3_*.py                           # new modules, each added to tests/suite_shards.json
.planning/phases/34-*/34-REVIEW-PACKET.md, 34-CHECKPOINT-DESIGN-GATE.md
```
Schema `$id` hygiene: Phase 32 proves a schema `$id` carrying `result` or `evidence` is a DEMO-0 discovery-token offence for `docs/demo1b` (`tests/demo1b_acceptance_builder.py:518-539`, `tests/test_demo1b_acceptance_packet.py:743`). That test scans only `docs/demo1b`, but avoid both tokens in every `docs/demo3` `$id` (use `per_control_design`, `w1_request`, `design_ruling`, `expected_counts`) `[ASSUMED]`.

### Pattern 1: Closed schema with negative controls (Phase 32)
**What:** one schema file, `additionalProperties: false` at every object, every string node `const`/`enum`/`pattern`, and tests that (i) walk every object node and inject an extra key expecting rejection with a node-count assertion, (ii) fail on unconstrained string nodes, (iii) check letter-class patterns, (iv) reject score/grade/percent-shaped property names.
**Source:** `tests/test_demo1b_acceptance_packet.py:982` `test_every_object_schema_declares_additional_properties_false`, `:1007` `test_every_object_level_rejects_an_undeclared_key`, `:1040` `_unconstrained_string_pointers`, `:1058` `_letter_class_problems`, `:1125` `test_every_packet_string_is_tightly_constrained`, `:1153` `test_every_code_bearing_field_is_an_exact_enumeration_of_this_runs_values`, `:1251` `test_no_schema_property_name_is_score_grade_percentage_or_compliance_shaped`. These helpers are private to that test file: copy them into the new test module.
Note the name check bans `summary`, `ratio`, `rate`, `tally`, `percent`: do not name Phase 34 keys `summary`, `count_summary` etc. if the same check is copied.

### Pattern 2: Review packet, then ruling committed alone, then record built by code bound to the ruling commit (Phase 32)
- Checkpoint `.md` skeleton is committed unruled; only the orchestrator writes a ruling field, verbatim (`.planning/phases/28-w1-diagnosis-blocking-ruling/28-CHECKPOINT-W1-GATE.md`, `32-CHECKPOINT-ACCEPTANCE-GATE.md`).
- The record carries `checkpoint.path`, `checkpoint.ruling_commit`, `checkpoint.sha256_at_ruling_commit` (`docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json`).
- Binding test: `tests/test_demo1b_acceptance_gate_record.py:2965` `test_the_acceptance_record_binds_to_the_ruling_commit_the_packet_and_the_replay_record`. Steps to copy: parse the record from bytes (`b"\r" not in raw`); `demo1a_git_reader.is_ancestor(ruling, head)`; `read_commit(ruling)["parents"]` length 1; `diff_tree_blobs(parent, ruling)` keys equal exactly the checkpoint path; sha256 of the blob equals the record's value and equals the working-tree file's sha256; rebuild the record from the blob bytes and require `raw == canonical_text(rebuilt) + "\n"`.
- HEAD-vs-working-tree pairing check: `:2617` `test_the_acceptance_record_is_judged_against_the_checkpoint_committed_at_head`.
- The ruling commit is found **by the record itself** (`checkpoint.ruling_commit`), then validated; it is not discovered by search. Building the record is circular if done before R exists, so the builder takes `ruling_commit` as an argument.
- Fidelity: `test_the_built_record_transcribes_the_checkpoint_verbatim` `:2320`, and the review packet figure checks `:962`, `:1095`.
- Question-fidelity tests: Phase 32 pins every question and label by text (`:844`, `:863`), and bans any recommendation wording in label, description or question (`:937`) and headers over 12 characters (`:950`). See Pitfall 8 for the conflict with D34-20.

### Pattern 3: Pure derivation module
`derive(rows, ruling, applicability_records) -> per-control {fixture_evaluable: (bool, reason), live_reachable: (bool, reason)}` plus counts. Inputs only by argument; no `open`, no `Path`, no git. The real applicability records come from the W1-02 test, passed in.

### Anti-Patterns to Avoid
- **A string constant equal to an outcome name in the derivation module.** `tests/test_demo1a_profile_boundaries.py:555-576` (`_assigns_an_outcome`) flags any non-docstring constant equal to a `CONTROL_OUTCOMES` member (`PASS`, `FAIL`, `UNSUPPORTED`, `HUMAN_REVIEW_REQUIRED`, `AUTHORITY_GAP`, `NOT_APPLICABLE`, `src/hayes_verify/demo1a_contracts.py:274`), or any name/attr/import of `CONTROL_OUTCOMES`, `RESOLVED_OUTCOMES`, `UNRESOLVED_OUTCOMES`. A flagged outside-glob module must route through `outcome_when_authority_absent` or join `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (pinned at exactly 9, `:1039-1045`), which is a ruling-grade edit. Use reason codes that are not exact outcome names (`EMS_NOT_APPLICABLE_RULE_ABSENT` is fine).
- **Naming the profile path in `src`.** SEC-23-01's consumer sweep (`:1014`) flags a `src` module that consumes a profile around the Phase 23 gate. Rows reach the module as arguments; the tests load the profile via `load_approved_profile`.
- **Editing a ruled or pinned file to make a test pass.** Forced change is a developer stop (D34-21).
- **Amending a frozen row to reflect the ruling** (D34-10).
- **Reading `../ems` anywhere but through `demo1a_git_reader` at the pin.**

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Reading the 21 ids | A second JSON loader | `demo1a_profile_approval_gate.load_approved_profile(repository_root=, reachable_from=reader.resolve_head_commit(...))` | The only gate-sanctioned consumer; the diagnosis test does exactly this (`tests/test_demo1a_w1_diagnosis.py:125-130`) |
| Git object reads of `../ems` | `subprocess git` | `demo1a_git_reader.walk_blobs` / `read_blob_bytes` | Fixed-verb, env-hardened reader `src/hayes_verify/demo1a_git_reader.py:265,421,534` |
| Applicability at the pin | A re-implemented resolver | `demo1a_applicability_resolution.resolve_control_applicability` / `resolve_every_control` | W1-02 and D34-15 require the real resolution |
| Skip when sealed package absent | ad hoc `skipif` | the one admitted form and `skip_site_problems` from `tests/demo1b_sealed_package.py` | A bespoke skip trips the AST checks |
| Leak-safe sealed read | printing or asserting on values | `leak_scope_problems` rules L1-L3 of the same helper | RiskMVP is private; the helper's own AST check proves no retained content reaches a printout |
| Canonical JSON and digests | custom serialisation | `sealed.canonical_json`, `sealed.sha256_hex` (or copy) | Byte stability of committed records |
| Schema validation | hand-rolled checks | `jsonschema.Draft202012Validator` | Already pinned |

## EMS facts at the pin (measured; shapes and non-private values)

`../ems` read by git object at `62a8955dc28d9458cd1167fad314926e057c31fc` through `demo1a_git_reader` `[VERIFIED: scripts run this session, no working-tree read]`:
- `registry/archive_assessment_applicability_authority.json`: 101221 bytes, no CR, 80 controls. Control keys (all 80): `archive_evidence_capability`, `archive_population_membership`, `assessment_semantics`, `catalog_scope`, `classification_prerequisites` (list, 8 entries for each of the 21), `classification_unknown_treatment`, `control_id` (12), `control_name` (14-37), `decision_ids`, `default_applicability_result` (24), `not_applicable_authority` (null x80), `not_applicable_rule` (null x80), `required_non_repository_authority` (3-23), `target_type`, `unresolved_reason` (62).
- `registry/control_catalog.yaml`: 31763 bytes, 80 controls, keys `control_id`, `control_name`, `scope` (3-12), `scope_owner` (14-31), `inheritance_allowed` (bool), `evidence_authority` (12-23), `rationale` (90-99), `classification_status` (11); `description` (104-130), `definition_recovery_source` (53-54) and `definition_recovery_confidence` (float) on **15** controls only.
- For all 21 profiled controls: no `description`; catalog `classification_status` PROVISIONAL; `archive_evidence_capability` REPOSITORY_CONTENT_FACTS_ONLY; `required_non_repository_authority` is REPOSITORY_CONTENT_ONLY for the 15 repository controls and PLATFORM / SERVICE / ORGANIZATION / APPLICATION / EMS for 022+042, 030, 052, 062, 075 respectively.
- Catalog vs `registry/control_scope_registry.yaml` (scope, evidence authority): 14 controls disagree: 001-006, 008, 016, 055-060. **None is in the profile; CTRL-052 agrees** (ORGANIZATION / Organizational evidence in both). `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` EMSREQ-SCOPE-EVIDENCE lists the same 14 (lines 118-133), and `docs/demo1a/DEMO_1A_PROFILE_CONDITION_MAP.json` row for CTRL-052 records condition 3 as DEMONSTRATED `EVIDENCE_AUTHORITY_AGREED`.

## Profile shape (DESIGN-01 input)

`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` `[VERIFIED: parsed this session]`:
- Top-level keys: `approval` (ruling commit `3c8e899f0cc489028e50396e6c0dd38f7355289a`, ruling record path), `controls`, `ems_pin`, `evidence_source_classes`, `profile_id` (33 chars), `profile_kind`, `profile_version`, `schema_version`.
- Control keys (all 21): `collector_id` (28), `control_id` (12), `control_version` (5), `evaluator_id` (28), `evidence_source_classes` (list of exactly one), `human_review_triggers` (`[]` on all), `when_authority_absent` (`UNSUPPORTED` on all). There is **no** top-level `evidence_class` key on a control; the class is `evidence_source_classes[0]`.
- Class vocabulary (6): `EMS_APPLICATION_EVIDENCE`, `EMS_EMS_EVIDENCE`, `EMS_ORGANIZATIONAL_EVIDENCE`, `EMS_PLATFORM_EVIDENCE`, `EMS_REPOSITORY_EVIDENCE`, `EMS_SERVICE_EVIDENCE` (lengths 16-27).
- Ids in order: 009, 010, 011, 012, 013, 014, 015, 017, 018, 019, 020, 021, 022, 030, 033, 039, 042, 052, 062, 075, 079 (prefix `EMS-CTRL-`).
- Per-class counts: REPOSITORY 15 (009-015, 017-021, 033, 039, 079); PLATFORM 2 (022, 042); SERVICE 1 (030); ORGANIZATIONAL 1 (052); APPLICATION 1 (062); EMS 1 (075). Sum 21.
- The diagnosis test hard-codes the same tuple (`tests/test_demo1a_w1_diagnosis.py:53-75`) and asserts the profile equals it (`:326`); a Phase 34 cardinality test can read the profile and assert equality with its own pinned tuple.

## W1-02 API (what to reuse verbatim)

- `CONFIRMED_EMS_PIN: Final[str] = "62a8955dc28d9458cd1167fad314926e057c31fc"` (`src/hayes_verify/demo1a_applicability_resolution.py:97`).
- `EMS_APPLICABILITY_AUTHORITY_PATH = "registry/archive_assessment_applicability_authority.json"` (`:77`); `EMS_CONTROL_CATALOG_PATH` (`:91`) is refused as applicability authority and never read by that module.
- `resolve_control_applicability(control_id, *, ems_commit, ems_repository_root, target_classification=None) -> dict` (`:911`). Raises `ApplicabilityPreconditionError` for a bad id or a malformed classification or an unreadable pin, before any refusal. Record keys: `control_id`, `applicability`, `code`, `applicability_rule_citations`, `ems_unresolved_reason`, `ems_required_non_repository_authority`, `resolution_basis` (None on every refusal).
- `resolve_every_control(*, ems_commit, ems_repository_root, target_classification=None) -> tuple[dict, ...]` (`:1014`): one `walk_blobs` plus one `read_blob_bytes`; never empty; one record per entry of the 80.
- `_entry_refusal(entry, *, document, target_classification) -> str | None` (`:814`) is private; position 4 is `EMS_NOT_APPLICABLE_RULE_ABSENT` (`:831-832`). Phase 34 should call the public functions; the diagnosis test uses the private ones only for its position-walk legs.
- Reusable verbatim from `tests/test_demo1a_w1_diagnosis.py`: `REPO_ROOT`/`EMS_ROOT = REPO_ROOT.parent / "ems"` (`:50-51`), `_approved_profile()` (`:125-130`), and the body of `test_reach_every_profiled_control_refuses_rule_absent_and_falls_back_to_unsupported` (`:334-355`): loop the ids, call `resolve_control_applicability(..., target_classification=None)`, assert `record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT` and `record["applicability"] == r.APPLICABILITY_UNRESOLVED`, then `gate.outcome_when_authority_absent(control, code) == "UNSUPPORTED"` (the string literal lives in a test, not `src`, so SEC-23-01 does not see it).
- This test file has **no skip** for an absent `../ems`; the W1-02 test should follow it (it fails, not skips, if `../ems` is unavailable) unless the planner chooses a named-reason skip `[ASSUMED]`.
- The guard hook denies any Bash command that mentions `../ems`; test code that computes `REPO_ROOT.parent / "ems"` is fine.
- Counter-measure for D34-19's live-path sweep: model on `test_legs_two_rule_is_a_hayes_hypothetical_absent_from_the_pin` (`:478`) and `RECOGNISED_NOT_APPLICABLE_RULE_KIND = "HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1"` (`src/...resolution.py:128`); the sweep must also flag the `HAYES_HYPOTHETICAL_` prefix wherever it appears in `demo2_*`/`demo3_*` modules and fixtures, with a planted file proving it fires.

## Field-length sources (DESIGN-04)

| Source | Where | Fields measurable | Notes |
|---|---|---|---|
| Approved profile | `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` | `control_id` 12, `collector_id`/`evaluator_id` 28, `control_version` 5, `profile_id` 33, class tokens 16-27, `when_authority_absent` 11, commit 40 | committed, 21 rows |
| EMS catalog / scope registry / authority doc at pin | via `demo1a_git_reader`, YAML via `yaml.safe_load` | see § EMS facts | Measured above |
| Transport corpus | `tests/fixtures/demo1b/transport/recorded_responses.json` | 5 responses, `url` 52 for the sampled entry, `body` keys, `headers` list of 3 | synthetic recorded, committed |
| DEMO-0 records | `docs/demo/DEMO_0_REPORT_NARRATIVE.json`, `generated/demo/*.json` (do-not-touch, read only; `generated/` is ignored, check it exists on the tree) | free text, ids | measure at implementation |
| Sealed package | `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/package.json` (+ `retained_responses/`, 24 files) | below | present on this tree; private content |
| Other committed fixtures | `tests/fixtures/demo1a/**`, `tests/fixtures/demo1b/contracts/*.valid.json` | package shapes | candidates `[ASSUMED]` |

Lengths measured from the sealed `package.json` this session (lengths only, no value printed): `evidence_records[].acquisition_method` 30-36 (UPPER_ code), `rationale.condition_codes[]` 21-30, `known_limitations[].limitation_code` 25-33, `limitation statement` 127, `rationale.summary` 174, `evidence_records[].source` 59-109, `evidence_source_class` 21-23, `run_id` 29, UTC timestamps 20, digests 64 hex, SHAs 40 hex, `outcome` 11. These reproduce the Phase 32 lesson: 33-36 character code values against a 31-character cap.

The Phase 32 handling of that lesson `[CITED: .planning/phases/32-demo-1-acceptance-certification/32-04-PLAN.md:355, 32-RED-OBSERVATIONS.md:477, tests/test_demo1b_acceptance_packet.py:1153]`: code-bearing fields became exact `enum`s of the run's values, not length patterns; the deliberately wrong 31-character pattern was a RED that failed on the 36-character value. For Phase 34 the equivalent is: every new code field is an `enum`/`const` pinned by an equality test, and every free-form identifier field takes `pattern` bounds drawn from the measurement JSON by a test that reads the JSON.

Sealed-package absence: the one admitted skip form is first statement `if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY): pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)` (`tests/test_demo1b_acceptance_packet.py:1425-1427`, `tests/demo1b_sealed_package.py:223-232`), and `test_every_skip_in_this_file_is_guarded_by_the_absence_predicate` (`:1452`) applies `skip_site_problems` to the file's own source. Reason text pinned: "DEMO-1B sealed package absent: the replay proof was not performed on this tree (D32-01). This is a skip, not a pass." Design for Phase 34: tests that re-derive the measurement from the sealed package skip; tests that check committed JSON against committed schemas never skip. The committed measurement JSON must carry the sealed package's sha256 (`7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`, `sealed.SEALED_PACKAGE_SHA256`) as source digest.

Recommended handling of fields with no real exemplar (service, organizational, EMS-class evidence, slot ids, criterion prose) `[ASSUMED]`: list them under a `no_real_exemplar` key; give each only a structural bound (`minLength 1`, control-character exclusion) with `basis: STRUCTURAL_NOT_MEASURED`, and pin that list by an equality test. Note the tension with the Phase 32 "every string tightly constrained" test (it rejects a bare `{"type":"string"}`): a structural `pattern` such as `^[^\r\n]+$` satisfies "has a pattern" without inventing a cap; the planner must decide whether an explicit `maxLength` is wanted (any value would be unmeasured).

## Governance pins a new module, test or doc must satisfy

| Pin | File and how it is read | What Phase 34 must do | Additive? |
|---|---|---|---|
| SEC-23-01 outside-glob tripwire | `tests/test_demo1a_profile_boundaries.py:1048-1094` `test_the_module_scope_figures_are_the_measured_set`: `len(outside) == 44`, `new_since_phase_23` set, `len(outside - new_since_phase_23) == 35` | Add `"demo3_support_derivation.py"` to `new_since_phase_23`, change `44` to `45`, extend the docstring, in the **same commit** as the module (D30-06/D31-03 precedent; D34-13 pre-registers it). Do **not** touch `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` (9) | Numeric bump on an existing assertion; D34-13 is the authority. If the planner reads "forced change to an existing assertion is a developer stop" strictly, raise it as an Open Question |
| Routing-exemption set | same file `:540-552`, `:1039-1045` | Keep the module outcome-string-free so it is not flagged | n/a |
| Profile-consumer sweep | `:1014-1019` | No profile path or loader in `src/hayes_verify/demo3_*` | n/a |
| Import closure / network confinement | `tests/test_aa4_suite_offline.py:559` (aa4 surface only); `tests/test_demo1b_phase30_governance.py:626` (demo1b surface only); 11 forbidden heads: `subprocess, socket, http, urllib, requests, httpx, ftplib, telnetlib, smtplib, asyncio, importlib` (`:31-45`) | Neither gate globs `demo3_*`. D34-13 and ACQ-05 require the new layer's own import-closure test: write `test_demo3_derivation_imports_only_allowlist` (AST) modelled on `assert_pure` usage; Phase 35 extends | New test, additive |
| Shard partition | `tests/suite_shards.json` (`manifest_version`, `measured`, `unsharded_collected` 4995, `shards[].{name,files,collected,seconds}`) and `tests/test_suite_shard_partition.py:338,392` | Every new `tests/test_*.py` appended to exactly one shard's `files` (sorted). The recorded `collected` stays valid (floor per shard 1292/1003/940 vs recorded 1985/1443/1567) so no count edit is forced; recorded numbers become stale and are disclosed | Additive (strings appended). Helpers named `tests/demo3_*.py` are not `test_*.py` and need no row |
| Line length | `tests/test_lint_line_length_regression.py:555` over tracked `src/*.py tests/*.py`; single-token carve-out pinned by identity (`:400-519`, 16 lines) | Every line in new `.py` files at most 100 characters; no long unsplittable token line (a string literal over 100 chars without spaces) | Additive only if the rule is obeyed. A new carve-out line would break the identity set |
| Credential sweep | `tests/test_aa4_suite_credential_sweep.py:351`, tracked plus untracked paths | No `gh[pousr]_` plus 36 chars, no PEM block, anywhere (also in measurement JSON, fixtures, `.md`). Phase 30 tripped it with `github_pat_` strings | n/a |
| `evidence/` digest pin | `tests/test_aa4_run_record_sink.py:148,237` `_unauthorized_evidence_entries`, state digest | Write nothing under `evidence/`; also no `--basetemp`, no scratch there | n/a |
| `.gitignore` pin | `tests/test_demo1a_reconciliation.py:88` `MODIFIED_PATHS` | Do not edit `.gitignore` (so `docs/demo3/` must not need an ignore change; it does not) | n/a |
| `pyproject.toml` byte pin | `tests/test_demo1a_phase27_governance.py` `test_pyproject_toml_is_byte_identical_to_its_v3_0_blob` `[CITED: SUMMARY.md]` | Untouched | n/a |
| `conftest.py` / pytest config pin | `tests/test_aa4_suite_lint.py` | No conftest, no `tests/__init__.py` | n/a |
| Phase 15 discovery tokens | `src/hayes_verify/demo0_component_discovery.py:225` source token `applicability_state` in `src/hayes_verify`; `:297-300` filename glob `*live_evaluat*` and `aa4_*.py` containing `evaluator`; `*.candidate.json` under `generated` | New `src` module must not contain the literal `applicability_state` and its filename must not contain `live_evaluat`; run `tests/test_demo0_*.py` after adding it (backgrounded, long) | n/a |
| `test_demo1a_phase*_governance` families | `tests/test_demo1a_phase21..28_governance.py`, `test_demo1a_phase_governance.py` scan `demo1a_*` modules and `test_demo1a_*` tests | New modules named `demo3_*` / `test_demo3_*` fall outside both globs, as CONTEXT directs | n/a |
| DEMO-0 byte pins and certified files | `tests/test_demo1a_demo0_byte_unchanged.py`, certification blobs | Do not touch | n/a |
| Known failures | STATE.md: nine known failed ids in the full suite | Do not "fix"; compare ids, not counts | n/a |

## Digests (D34-18) `[VERIFIED: sha256sum this session; git show HEAD: blobs equal; git ls-files --eol i/lf w/lf]`

| File | sha256 |
|---|---|
| `docs/demo1b/DEMO_1B_W1_PREDICTION.json` | `33228caa4162a74da05ef4d58274402c8af30963fcfbe0dad7cf771bfa293704` |
| `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` | `e35c66c50603dfc8084840b4d64bd93527f508f9a0c05134c68b933035944518` |
| `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` | `3cc8419da8a24f683d30351374b2b624f23911d0fabd23c8ee73e39aed67ec29` |

Line endings: all three are LF in the index and on disk. `core.autocrlf` is `false` at repo-local config (`.git/config`). `.gitattributes` carries `-text` only for exact pinned paths, none of these three; `.gitattributes` is on the do-not-touch list. A checkout on a machine with `autocrlf=true` would turn the working-tree bytes CRLF and break a digest computed from `read_bytes()`. Phase 32 accepted this and asserts `b"\r" not in raw`; follow it, and for the new `docs/demo3` JSON/`.md` files also write LF bytes and assert no `\r` `[ASSUMED]`. A more robust test computes the digest from the blob at HEAD (`demo1a_git_reader`) as well as from the file; that costs one extra assertion.

## W1 request facts

- The existing register `docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` section `EMSREQ-APPLIC-RULES` (lines 11-107): gap, missing authority ("An EMS-published not-applicable rule and its authority for the control, in a shape the Phase 22 resolver recognises."), evidence blob `…:registry/archive_assessment_applicability_authority.json:26197f68f4d65d4d2d4e50d1a83e1bc7389dc99b`, EMS facts (80 `CONTROLLED_TARGET_CLASSIFICATION_AND_AUTHORITY_INPUTS_REQUIRED`; 8 classification prerequisites), 80 rows. Lines 22-24 record a Hayes-side contract fact (the target contract cannot carry the 8 inputs) that is "not an EMS ask".
- The new request narrows to the 21 and cites `EMSREQ-APPLIC-RULES` by reference. State no answer, state `NOT_TRANSMITTED`, and state "Hayes sets no EMS value".
- Target tuple bound by D34-18: repository `https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7` (both are in committed CLAUDE.md and the acceptance packet; no private content).
- Sweep test needs a vocabulary of "answer or EMS-value text" to reject; pattern-copy `test_no_packet_text_carries_the_pinned_vocabulary_beyond_the_counted_exceptions` (`tests/test_demo1b_acceptance_packet.py:1673`) and its planted-term control (`:1690`).

## DESIGN-03 forks (neutral; options drawn from research, no answer presumed)

Sources: `.planning/research/v5.0/SUMMARY.md` Forks 2, 3, 4, 8, 9, 12, 13 and REQUIREMENTS DESIGN-03. "Plausibly touches" is **agent inference**, labelled so; the derivation's computed consequences, not these guesses, belong in the packet (D34-12).

| Fork id | Question | Candidate options as the research states them | Plausibly touches (agent inference) |
|---|---|---|---|
| `SEAM` | May evaluators be exercised on fixtures with applicability supplied, structurally unreachable from the live path? | (a) admit a test-only applicability seam, with import-closure and negative-control tests, naming `HAYES_HYPOTHETICAL_CLASSIFICATION_MATCH_V1` as the Hayes-declared shape (ARCHITECTURE); (b) do not admit it (then nothing past applicability position 4 is exercisable on fixtures; FEATURES calls the seam table stakes and "the riskiest item"); research flags "fixture applicability reachable from live" as an anti-feature | All 21 (the whole fixture-evaluable count) |
| `CRITERIA_SOURCE` | Are per-control criteria developer-ruled or Hayes-proposed? | (a) developer rules a criterion table on Hayes's design record (FEATURES "the only honest route to a reachable PASS/FAIL"); (b) Hayes-proposed criteria carried as proposals with a `const` label, a developer checkpoint on them optional (ARCHITECTURE); thresholds (freshness windows, sample sizes, review counts, tag patterns) stay `unruled` until ruled (PITFALLS) | All 21; thresholds matter most for 030, 039, 079 and review-shaped controls `[ASSUMED]` |
| `NO_CRITERION_OUTCOME` | What does a control with no ruled criterion emit? | `UNSUPPORTED` (the current `EVALUATION_CRITERION_UNDECLARED` fallback, `src/hayes_verify/demo1a_control_evaluators.py:130`, and profile `when_authority_absent: UNSUPPORTED`) or `AUTHORITY_GAP`; SUMMARY says no research file argues for `AUTHORITY_GAP` | Every control lacking a ruled criterion; with no catalog `description` for any of the 21, potentially all `[ASSUMED]` |
| `VOCABULARY` | Admissible outcome vocabulary | (a) the existing six-token `CONTROL_OUTCOMES` including `PASS`/`FAIL` (ARCHITECTURE, FEATURES); (b) a vocabulary with no `PASS` (`EVIDENCE_PRESENT_UNASSESSED`, `EVIDENCE_MISSING`, `EVIDENCE_CONFLICTING`, `EVIDENCE_INSUFFICIENT`, `UNSUPPORTED`, `HUMAN_REVIEW`) with `PASS`/`COMPLIANT`/`EFFECTIVE` rejected by schema (PITFALLS Pitfall 5). Hidden dependency per SUMMARY: every profile row has `human_review_triggers: []`, widening it is a profile change | Presence-bound controls; whole package schema (Phases 35/37) |
| `PRESENCE_ONLY` | Do presence-only controls count (as fixture-evaluable)? | route to `HUMAN_REVIEW_REQUIRED` and count, route to `UNSUPPORTED` and do not count; FEATURES: "whether such controls count as supported is for the developer" | 011, 014, 017, 033, 039, 042, 079 (presence-bound) plus 015 (definition-limited), per FEATURES |
| `EMS_ACQUISITION` | How is EMS-class evidence acquired? | (a) file read of a supplied digest-bound artifact; (b) service call (STACK: implies a new egress target and a line in any later run authorization); FEATURES: a record only EMS can issue, so Hayes cannot author a real-looking fixture and the fixture proves plumbing only; Pitfall 15 | 075 (EMS class); 052/030/062 only through the analogous seam question `[ASSUMED]` |
| `CTRL_033` | Is CTRL-033 UNSUPPORTED by design or a narrower claim ruled? | UNSUPPORTED by design (rebuild-and-compare deferred in REQUIREMENTS Future Requirements) or a narrower claim such as "lockfile-pinned install observed" (FEATURES) | 033 only |

Fork-id count mismatch (see Open Question 2): D34-09 lists seven ids but D34-20 asks six questions because `VOCABULARY` and `PRESENCE_ONLY` share one.

Evidence-class pointers for per-row slots (FEATURES per-class tables, `.planning/research/v5.0/FEATURES.md:96-135`, agent inference in source): 022 (security_and_analysis), 042 (workflow blobs naming an IaC scanner; existing rule shares a regex and names no IaC tool), 030 (supplied DR-test record), 052 (supplied org policy statement), 062 (schema or migration inventory), 075 (record of EMS's own scan runs). The CONTEXT specifics list (config-state 009, 010, 012, 013, 018, 019, 020, 021, 022; presence-bound 011, 014, 015, 017, 039, 042, 079; likely unsupported live 033, 030, 052, 062, 075) is agent inference and must not be pre-registered.

### Checkpoint mechanics the planner must pin
- At most 4 questions per AskUserQuestion call (D34-20), so six questions need two calls (4 + 2) or seven need two calls (4 + 3). Per-question option limit: the tool's documented limit of 2-4 options per question is `[ASSUMED]`; it means "closed options plus Not ruling now" holds at most three substantive options per fork; `VOCABULARY` has two candidate vocabularies plus sub-choices, so it may need splitting or two-level options.
- Phase 32's tests ban headers over 12 characters (`tests/test_demo1b_acceptance_gate_record.py:950`); the fork ids `NO_CRITERION_OUTCOME` (20), `CRITERIA_SOURCE` (15), `EMS_ACQUISITION` (15) exceed that, so question headers must be separate short strings.
- Phase 32's `test_checkpoint_no_label_description_or_question_carries_a_recommendation` (`:937`, regex `recommend|prefer|suggest|advis`) bans recommendation wording. D34-20 allows "(Recommended)" labelled as the orchestrator's. A copied test would fail on that; the Phase 34 test must be written to the Phase 34 rule, not copied blindly. No agent recommendation text in the review packet either (the agent-conclusion regex `:1444`).

## Common Pitfalls

### Pitfall 1: A cap that fails on the real value (Phase 32)
**What goes wrong:** schema caps a code at 31 chars; real values are 33-36.
**How to avoid:** measure first (34-01 completes before any schema); every code field `enum`/`const`; pin each cap by a test that reads `FIELD_LENGTH_MEASUREMENT.json` and validates the real measured min/max against the schema.
**Warning signs:** a schema `pattern` or `maxLength` with no measurement row behind it.

### Pitfall 2: Derivation module trips SEC-23-01 or the discovery tokens
A string constant equal to `UNSUPPORTED`/`PASS`/etc., a `CONTROL_OUTCOMES` reference, the literal `applicability_state`, or a filename containing `live_evaluat`. Detection: run `tests/test_demo1a_profile_boundaries.py` and `tests/test_demo0_*.py` straight after creating the module.

### Pitfall 3: Counting from a constant
`live_reachable` must come from `resolve_control_applicability` records, not a hard-coded 0 (D34-15). A test must feed a synthetic record with a resolved applicability and show the count moves, so the function is not secretly constant.

### Pitfall 4: `NOT_RULED` resolving toward evaluable
Test every fork at `NOT_RULED` alone and all together: the counts must never exceed the all-admitted counts and must equal the conservative state; add a monotonicity test and a planted mutant.

### Pitfall 5: Frozen record edited after the ruling (D34-10)
Pin the design-record digest in a test at the freeze commit (constant in test source, or in the review packet, then asserted); the ruling and counts records cite it.

### Pitfall 6: Hayes supplying an EMS value
Any `HAYES_HYPOTHETICAL_*`, fabricated EMS-issued record, or classification value in a `demo2_*`/`demo3_*` module or fixture. The D34-19 sweep plus planted control is the guard; also make sure the W1 request states no answer.

### Pitfall 7: Leaking RiskMVP content
The measurement script reads the private package. Use the leak-scope check (`leak_scope_problems`) on the script's own source; commit only min/max/class/count; the repository's credential sweep and the Phase 32 `test_the_packet_carries_no_retained_body_bytes` idea (`:1627`) apply. I printed no value this session.

### Pitfall 8: Copying Phase 32 checkpoint tests verbatim
They forbid "recommend" wording and long headers (see § Checkpoint mechanics). Adapt, do not copy.

### Pitfall 9: A checkpoint closed by an agent
A resuming agent must neither re-rule nor discard a recorded ruling; CLAUDE.md § Never re-open a genuinely-performed checkpoint. Post-checkpoint plans must refuse to run if the checkpoint record is unruled (they write a record that says "not performed").

### Pitfall 10: Repo-environment traps
Bare `python` (use `./.venv/Scripts/python.exe`; verify `hayes_verify.__file__`); never `git clean/reset/stash/checkout --`, never repo-wide ruff; lint only edited files; no `--basetemp`; no second pytest process; background any run over about a minute and read pytest's own summary line, never a piped exit code; commit with explicit `--files` paths and audit `git show --name-status`; compare the full `git status --porcelain` count before and after each executor.

## Code Examples

### W1-02 (adapted from the diagnosis test)
```python
# Source: tests/test_demo1a_w1_diagnosis.py:125-130, 334-355 (copy; do not import)
profile = gate.load_approved_profile(
    repository_root=REPO_ROOT,
    reachable_from=reader.resolve_head_commit(repository_root=REPO_ROOT),
)
for control in profile["controls"]:
    record = r.resolve_control_applicability(
        control["control_id"],
        ems_commit=r.CONFIRMED_EMS_PIN,
        ems_repository_root=EMS_ROOT,
        target_classification=None,
    )
    assert record["code"] == r.EMS_NOT_APPLICABLE_RULE_ABSENT
    assert record["applicability"] == r.APPLICABILITY_UNRESOLVED
```

### Skip form for the sealed package
```python
# Source: tests/test_demo1b_acceptance_packet.py:1425-1427
def test_the_measurement_is_rederived_from_the_sealed_package() -> None:
    if sealed.package_is_absent(sealed.SEALED_RUN_DIRECTORY):
        pytest.skip(sealed.PACKAGE_ABSENT_SKIP_REASON)
    ...
```

### Ruling-commit binding (shape)
```python
# Source: tests/test_demo1b_acceptance_gate_record.py:2965-3010 (copy the steps)
ruling = record["checkpoint"]["ruling_commit"]
assert reader.is_ancestor(ruling, reader.resolve_head_commit(repository_root=REPO_ROOT), repository_root=REPO_ROOT)
parents = reader.read_commit(ruling, repository_root=REPO_ROOT)["parents"]
assert len(parents) == 1
assert sorted(reader.diff_tree_blobs(parents[0], ruling, repository_root=REPO_ROOT)) == [CHECKPOINT_REL]
```

## Recommended plan and wave breakdown

All sequential waves (precedent: Phases 30-33 linear waves; protected worktree, one executor at a time). Every plan: `./.venv/Scripts/python.exe`, targeted pytest with `-p tests.aa4_suite_netblock`, explicit-path commits, a RED observation with disarm-and-restore (sha256-equal) for each new check (executors substitute ImportError for RED otherwise).

| Plan | Wave | Delivers | Reqs | autonomous |
|---|---|---|---|---|
| 34-01 | 1 | `tests/demo3_field_measurement.py`; `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` (+ schema); `tests/test_demo3_field_measurement.py` (committed sources always; sealed re-derivation with the admitted skip; `no_real_exemplar` list pinned; leak-scope check); shard registration | DESIGN-04 | true |
| 34-02 | 2 | Design record schema, closed with negative controls; 21 rows built from the profile; fork tags; unsupported reason enum (equality-pinned); renderer plus view check; caps tests against the measurement; cardinality 21 test; shard registration | DESIGN-01 | true |
| 34-03 | 3 | `src/hayes_verify/demo3_support_derivation.py`; `derive(rows, ruling, applicability_records)`; typed ruling with `NOT_RULED`; the two defined terms in the module docstring; counts sum 21; per-fork consequence function; SEC-23-01 bump 44 to 45 in the same commit; import-closure test; run `tests/test_demo0_*.py` and `tests/test_demo1a_profile_boundaries.py` | DESIGN-02 | true |
| 34-04 | 4 | W1 request JSON/schema/`.md`; digest recomputation test; not-transmitted and no-answer sweep with planted control; W1-02 test; live-path HAYES_HYPOTHETICAL sweep with planted control; `live_reachable` fed from the real resolution | W1-01, W1-02 | true |
| 34-05 | 5 | Review packet `.planning/phases/34-*/34-REVIEW-PACKET.md` (rows grouped by fork, computed consequences, no agent conclusion, frozen design-record digest); checkpoint skeleton `34-CHECKPOINT-DESIGN-GATE.md` (every item `NOT YET ASKED`); fidelity tests; design-record freeze digest pin; commit K | DESIGN-03 prep | true |
| 34-06 | 6 | **Blocking `checkpoint:human-verify gate="blocking"`.** The executor halts and returns; only the orchestrator asks AskUserQuestion (two calls, at most 4 per call) and writes verbatim rulings; committed alone (R), `K..T` diff empty of other files | DESIGN-03 | **false** |
| 34-07 | 7 | Ruling record schema and builder (states: per fork admitted value, `NOT_RULED`, or whole-record `NOT_PERFORMED`), bound to R; binding test (Phase 32 steps); counts record JSON + `.md` built by `derive(rows, ruling)`; "expectation, not a measurement" statement; open-forks list; blocked-dependencies list for Phases 35/36 | DESIGN-03, DESIGN-02 | **false** (depends on 34-06; the executor refuses if the checkpoint record has no ruling) |

The planner must keep plan 34-07's pre-flight check executable (it reads the committed checkpoint at HEAD) so an unperformed checkpoint yields a record that says so. Phase 36 must not start without the counts record (ROADMAP criterion 4); mention in the plan, enforce in Phase 36's own preconditions.

## Runtime State Inventory

Not a rename or migration phase. Omitted.

## State of the Art

| Old approach | Current approach | When | Impact |
|---|---|---|---|
| Length caps by regex over code fields | `enum`/`const` of measured values, pinned by test | Phase 32 | Avoids the 31-vs-36 failure |
| Single "supported" count | two counts, sum 21, reason per control | v5.0 DESIGN-02 | Never the bare word |
| Uniform `EVIDENCE_MINIMUM_RECORD_COUNT = 2` (`demo1a_control_evaluators.py:173`) | named slots with a measured or declared minimum | D34-08 | Phase 36 consumes |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | AskUserQuestion allows 2-4 options per question | Checkpoint mechanics | Option lists may need restructuring |
| A2 | Tests-resident helper location preferred over `scripts/` | Standard Stack | Alternative location trips the scripts E501 population pin if lines are long |
| A3 | Avoid `result` / `evidence` in new schema `$id`s | Project Structure | Low; only `docs/demo1b` is scanned today |
| A4 | New `docs/demo3` files written LF with a no-`\r` assertion | Digests | Digest tests could fail on an autocrlf=true machine |
| A5 | W1-02 fails rather than skips when `../ems` is unavailable | W1-02 API | A silent skip would hide the proof |
| A6 | Structural-bound policy for no-exemplar fields (`STRUCTURAL_NOT_MEASURED`) | Field-length sources | An unmeasured `maxLength` would be an invented cap |
| A7 | "Plausibly touches" columns for forks | DESIGN-03 forks | Packet must use computed consequences, not these |
| A8 | Importing `tests/demo1b_sealed_package.py` from a demo3 test is acceptable | Don't Hand-Roll | CONTEXT says copy builders; the helper is pure and pinned |

## Open Questions (RESOLVED)

1. **CTRL-052 evidence-authority disagreement does not exist at the pin.**
   - Known: catalog and scope registry both say ORGANIZATION / Organizational evidence for 052 at `62a8955d…`; none of the 21 disagrees; the 14 disagreeing controls are outside the profile; the committed condition map says AGREED. D34-08, ROADMAP, ACQ-02, SUMMARY and FEATURES assert a disagreement (FEATURES cites condition 3 FAILED).
   - Unclear: where that claim came from (a different pin, a different registry file, or a stale reading).
   - Recommendation: record row 052 "as found" (agreement at the pin, with the measured values and the two blob ids) and flag the research claim as unreproduced in the review packet's facts section as a measured statement, not an agent conclusion. Do not remap the class either way. Surface to the orchestrator; ACQ-02 (Phase 35) inherits the question. RESOLVED: 34-02 records row 052 as found (agreement at the pin, disclosure `EVIDENCE_AUTHORITY_DISAGREEMENT_NOT_REPRODUCED_AT_PIN`), pinned by `test_ctrl_052_evidence_authority_is_recorded_as_found_at_the_pin`; not remapped.
2. **Fork-id set.** D34-09 lists seven ids; D34-20 asks six questions. Decide: seven ids with `VOCABULARY` and `PRESENCE_ONLY` asked in one question (the question records two sub-answers), or seven questions (two calls: 4 + 3). Claude's-discretion item; must map one-to-one to REQUIREMENTS items (which name five). RESOLVED: seven ids and seven questions in two calls (3 + 4), fixed in 34-05 § The questions; the split of D34-20's fourth topic is disclosed to the developer at the checkpoint.
3. **SEC-23-01 bump.** The 44 to 45 edit is a numeric change to an existing assertion. D34-13 pre-registers the row and D30-06/D31-03 set the precedent, so it is planned as authorised; if the orchestrator reads D34-21 strictly, ask first. RESOLVED: planned as authorised by D34-13 in 34-03 Task 1, same commit as the module; any other assertion change is a developer stop.
4. **Where a post-checkpoint `partial ruling` leaves ROADMAP criterion 2.** The phase may close on the ruled part (D34-20); the counts record then carries `NOT_RULED` forks. No action for research; flag for the verifier. RESOLVED: 34-07/34-08 build with any fork `NOT_RULED`; the counts record lists open forks and the work they block.
5. **Thresholds.** Which thresholds count as `unruled` per row is a design judgement; list them explicitly per D34-06 and do not invent values. RESOLVED: 34-02 lists each row's thresholds as `unruled`; no value is invented.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12 | none, never bare `python` |
| jsonschema, PyYAML | schemas, catalog | yes | 4.26.0, 6.0.3 | none needed |
| `../ems` git objects at the pin | W1-02, catalog measurement | yes (walk_blobs returned 789 blobs; 80 controls) | pin `62a8955d…` | none; the test fails if absent |
| Sealed package | D34-01 measurement | yes (`package.json` + 24 retained files) | sha256 `7b236e26…` | admitted skip with named reason |
| `tests/aa4_suite_netblock.py` | every pytest command | yes | n/a | none |

**Missing dependencies with no fallback:** none. The full suite is three serial shards (~40 min each, `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`); do not run it in this phase's plans except as that procedure directs.

## Validation Architecture

`workflow.nyquist_validation` is absent from `.planning/config.json` (keys present: `use_worktrees`, `_auto_chain_active`, `test_command`, `build_command`, `test_gate_timeout`), so this section is required.

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` (byte-pinned; `testpaths = ["tests"]`; no conftest) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_*.py` |
| Governance run | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1a_profile_boundaries.py tests/test_suite_shard_partition.py tests/test_lint_line_length_regression.py tests/test_aa4_suite_credential_sweep.py` (background; read pytest's own summary) |
| Full suite | the three shard commands of `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, serially, background |

### Phase Requirements to Test Map (proposed names; every one is created by a task in its plan)
| Req | Behavior | Test type | Automated command | Exists |
|-----|----------|-----------|-------------------|--------|
| DESIGN-04 | Measurement JSON equals a rebuild from committed sources; matches its schema | unit | `pytest tests/test_demo3_field_measurement.py::test_committed_measurement_equals_rebuild_from_committed_sources` | Wave 0 (34-01) |
| DESIGN-04 | Sealed-derived stats equal committed (skips if absent) | unit | `…::test_sealed_package_lengths_match_committed_measurement` | Wave 0 |
| DESIGN-04 | Every cap in a new schema is pinned against measured values | unit | `tests/test_demo3_schema_caps.py::test_every_cap_is_pinned_by_a_measured_value` | Wave 0 |
| DESIGN-04 | No-exemplar fields listed and list pinned | unit | `…::test_no_real_exemplar_list_is_exactly_the_pinned_set` | Wave 0 |
| DESIGN-04 | Leak scope of the measurement script | unit | `…::test_measurement_script_is_leak_scope_clean` | Wave 0 |
| DESIGN-01 | Exactly the 21 profile ids, each a Hayes-proposal const | unit | `tests/test_demo3_design_record.py::test_rows_are_exactly_the_profile_controls_in_order` | Wave 0 (34-02) |
| DESIGN-01 | Closed schema at every object, negative controls | unit | `…::test_every_object_level_rejects_an_undeclared_key` | Wave 0 |
| DESIGN-01 | Reason enum equality; criterion `unruled` thresholds; slots | unit | `…::test_unsupported_reason_codes_are_the_pinned_set` | Wave 0 |
| DESIGN-01 | Render equals renderer output | unit | `…::test_the_committed_view_is_the_renderers_output` | Wave 0 |
| DESIGN-01 | Frozen record digest pinned | unit | `…::test_design_record_digest_is_pinned` | Wave 0 (34-05) |
| DESIGN-02 | Counts sum to 21 for every ruling combination | unit | `tests/test_demo3_support_derivation.py::test_each_count_and_complement_sum_to_21` | Wave 0 (34-03) |
| DESIGN-02 | `NOT_RULED` never moves toward evaluable; mutant | unit | `…::test_not_ruled_resolves_conservatively` | Wave 0 |
| DESIGN-02 | `live_reachable` follows real records, not a constant | unit | `…::test_live_reachable_moves_with_the_applicability_input` | Wave 0 |
| DESIGN-02 | Module pure and import-closed | unit | `…::test_demo3_derivation_imports_only_allowlist` | Wave 0 |
| DESIGN-02 | SEC-23-01 pre-registration (44 to 45) | governance | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` | exists, additive edit |
| DESIGN-02 | Counts record built by code, bound to the ruling commit | unit | `tests/test_demo3_expected_counts.py::test_counts_record_binds_to_the_ruling_commit` | Wave 0 (34-07) |
| DESIGN-03 | Packet figures equal derivation output; no agent conclusion | unit | `tests/test_demo3_design_gate.py::test_review_packet_figures_are_computed_by_derive` | Wave 0 (34-05) |
| DESIGN-03 | Questions recorded as asked; ruling committed alone; unperformed state honest | unit | `…::test_checkpoint_record_shape_unruled_and_ruled` | Wave 0 |
| DESIGN-03 | Ruling record bound to R | unit | `tests/test_demo3_design_ruling_record.py::test_ruling_record_binds_to_the_ruling_commit` | Wave 0 (34-07) |
| W1-01 | NOT_TRANSMITTED present; no answer text; digests recomputed | unit | `tests/test_demo3_w1_request.py::test_request_is_not_transmitted_and_states_no_answer` | Wave 0 (34-04) |
| W1-01 | `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` byte-stable | command | `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` exits 0 | exists |
| W1-02 | 21/21 `EMS_NOT_APPLICABLE_RULE_ABSENT` at the pin | integration | `tests/test_demo3_w1_reach.py::test_every_profiled_control_refuses_rule_absent_under_real_authority` | Wave 0 |
| W1-02 | No Hayes EMS value on the live path; planted control fires | unit | `…::test_no_hayes_ems_value_on_the_live_path` | Wave 0 |
| All | Shard assignment | governance | `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` | exists, additive edit |
| All | Pinned files untouched | command | `git diff --quiet -- pyproject.toml .gitignore .gitattributes schemas contracts src/hayes_verify/demo1a_*.py src/hayes_verify/demo1b_*.py docs/demo1a docs/demo1b` exits 0 | exists |

### Sampling Rate
- **Per task commit:** the task's own new test file plus the governance run above for any task that adds a module or test file.
- **Per wave merge:** quick run of `tests/test_demo3_*.py`, then governance run; after 34-03 also `tests/test_demo0_*.py` (backgrounded, 600 s watchdog: DEMO-0 alone has taken over 600 s).
- **Phase gate:** the three serial shards green except the nine known failures, compared by node id, before `/gsd-verify-work`.

### Wave 0 Gaps
- All `tests/test_demo3_*.py` modules above and `tests/demo3_*.py` helpers do not exist yet.
- Shard rows for each new test file in `tests/suite_shards.json`.
- No framework install needed.

## Security Domain

`security_enforcement` absent from config, treated as enabled.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no credential, no GitHub use (CLAUDE.md § Scope) |
| V3 Session Management | no | n/a |
| V4 Access Control | yes (authority) | Hayes files requests, never sets EMS values: W1-02 sweep; checkpoint never agent-answered |
| V5 Input Validation | yes | closed `additionalProperties: false` schemas with negative controls; strict JSON loading |
| V6 Cryptography | yes (digests only) | `hashlib.sha256`; no hand-rolled crypto |
| V8 Data Protection | yes | lengths-only read of the private sealed package; leak-scope check; credential sweep |

### Known Threat Patterns
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Fabricated or agent-authored ruling | Spoofing / Repudiation | verbatim record, ruling committed alone, binding test (below) |
| Private content leaking into a committed file | Information disclosure | leak-scope AST check, lengths-only schema |
| Hayes-supplied EMS value on the live path | Tampering | W1-02 sweep with planted control |
| Pinned or certified file edited to pass | Tampering | `git diff --quiet` list; governance tests |
| Wrong repository analysed (bare python) | Tampering | interpreter-binding print of `hayes_verify.__file__` |

### Threat register sketch (every `mitigate` row names an enforcing check; each named test is created by a task in the plan shown)

| ID | Threat | STRIDE | Disposition | Mitigation Plan (enforcing check, creating plan) |
|----|--------|--------|-------------|---------------------------------------------------|
| T-34-01 | Measurement JSON carries a RiskMVP value | Info disclosure | mitigate | `test_measurement_script_is_leak_scope_clean` and the closed measurement schema admitting only min/max/class/count/digest (34-01) |
| T-34-02 | A schema caps a field below a real value | Tampering | mitigate | `test_every_cap_is_pinned_by_a_measured_value` with a planted 31-character cap control (34-02) |
| T-34-03 | An invented cap for a no-exemplar field | Tampering | mitigate | `test_no_real_exemplar_list_is_exactly_the_pinned_set` (34-01) |
| T-34-04 | Measurement writes under `evidence/` | Tampering | mitigate | `tests/test_aa4_run_record_sink.py` unchanged and green (existing) plus `git status --porcelain -- evidence` empty after the run (named command, 34-01) |
| T-34-05 | Design row not labelled a Hayes proposal, or a 22nd/missing row | Spoofing | mitigate | `test_rows_are_exactly_the_profile_controls_in_order` and schema `const` with a negative control (34-02) |
| T-34-06 | Remapping a class (052 or others) to make it acquirable | Tampering | mitigate | `test_row_evidence_class_equals_profile_class` (34-02) |
| T-34-07 | `NOT_RULED` resolves toward evaluable | Elevation of privilege | mitigate | `test_not_ruled_resolves_conservatively` plus a planted mutant (34-03) |
| T-34-08 | `live_reachable` is a constant | Tampering | mitigate | `test_live_reachable_moves_with_the_applicability_input` (34-03) |
| T-34-09 | Derivation module reaches I/O or network | Tampering | mitigate | `test_demo3_derivation_imports_only_allowlist` with a planted network-import control (34-03) |
| T-34-10 | New module silently joins outcome assigners or consumes a profile | Tampering | mitigate | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` and `::test_the_outside_glob_routing_exemptions_are_the_measured_set` (34-03) |
| T-34-11 | New module collides with a DEMO-0 discovery token | Tampering | mitigate | `tests/test_demo0_component_discovery.py` and the other `tests/test_demo0_*.py` after the module lands (34-03) |
| T-34-12 | W1 request transmitted, or states an answer | Repudiation | mitigate | `test_request_is_not_transmitted_and_states_no_answer` with planted answer text (34-04) |
| T-34-13 | W1 request digests drift from v4.1 files | Tampering | mitigate | `test_request_digests_equal_committed_files` (34-04) |
| T-34-14 | `DEMO_1A_EMS_AUTHORITY_REQUESTS.md` edited | Tampering | mitigate | `git diff --quiet -- docs/demo1a/DEMO_1A_EMS_AUTHORITY_REQUESTS.md` exits 0 (34-04) |
| T-34-15 | Hayes supplies an EMS value on the live path | Tampering | mitigate | `test_no_hayes_ems_value_on_the_live_path` plus planted file (34-04) |
| T-34-16 | Real authority resolves a control (W1 assumption false) | Info | mitigate | `test_every_profiled_control_refuses_rule_absent_under_real_authority` (34-04) |
| T-34-17 | Review packet carries an agent figure or conclusion | Spoofing | mitigate | `test_review_packet_figures_are_computed_by_derive` and `test_review_packet_carries_no_agent_conclusion` with planted text (34-05) |
| T-34-18 | Design record edited after the ruling | Tampering | mitigate | `test_design_record_digest_is_pinned` (34-05) |
| T-34-19 | A ruling is agent-authored, auto-approved, or recorded without being given | Repudiation | mitigate | blocking `checkpoint:human-verify` task 34-06 (human gate, valid under CLAUDE.md § Human checkpoints) plus `test_checkpoint_record_shape_unruled_and_ruled` (34-05) |
| T-34-20 | Ruling or counts record not tied to the ruling commit | Tampering | mitigate | `test_ruling_record_binds_to_the_ruling_commit` and `test_counts_record_binds_to_the_ruling_commit` (34-07) |
| T-34-21 | Counts pre-registered before the ruling or without one | Tampering | mitigate | 34-07 pre-flight `test_counts_record_requires_a_committed_checkpoint_record` (34-07) |
| T-34-22 | Credential-shaped string committed | Info disclosure | mitigate | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` (existing, run in 34-01..07) |
| T-34-23 | New test file unassigned to a shard | Tampering | mitigate | `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` (each plan adding a test file) |
| T-34-24 | Line-length carve-out set grows | Tampering | mitigate | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` (each plan) |
| T-34-25 | Wrong-interpreter analysis (T-1-28) | Tampering | accept | Accepted: enforced by the guard hook; each plan's first command prints `hayes_verify.__file__` |
| T-34-26 | Phase 36 starts without the counts record | Tampering | accept | Accepted for Phase 34; Phase 36's own preconditions must name it (ROADMAP criterion 4) |

## Sources

### Primary (HIGH confidence)
- Repo files read and cited inline: `src/hayes_verify/demo1a_applicability_resolution.py`, `demo1a_git_reader.py`, `demo1a_profile_approval_gate.py`, `demo1a_contracts.py`, `demo1a_control_evaluators.py`, `demo0_component_discovery.py`; `tests/test_demo1a_w1_diagnosis.py`, `test_demo1a_profile_boundaries.py`, `test_demo1b_acceptance_packet.py`, `test_demo1b_acceptance_gate_record.py`, `demo1b_acceptance_builder.py`, `demo1b_sealed_package.py`, `test_suite_shard_partition.py`, `test_lint_line_length_regression.py`, `test_aa4_suite_offline.py`, `test_demo1b_phase30_governance.py`; `tests/suite_shards.json`; `.gitattributes`; `docs/demo1a/*`, `docs/demo1b/*`; planning files named in the task.
- Measurements run this session: profile parse; sha256 of three digests; `walk_blobs`/`read_blob_bytes` reads of the authority doc, catalog and scope registry at the pin; lengths-only walk of the sealed `package.json`.

### Secondary (MEDIUM)
- `.planning/research/v5.0/{SUMMARY,FEATURES,ARCHITECTURE,PITFALLS}.md` for forks and per-control proposals (agent-written research; its CTRL-052 claim is contradicted by measurement).

### Tertiary (LOW)
- AskUserQuestion option-count limit (A1).

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH, no new dependency, versions measured.
- Architecture and governance pins: HIGH, each pin read at file:line.
- Fork option sets: MEDIUM, taken from agent-written research, deliberately neutral.
- Pitfalls: HIGH for repo traps (measured or recorded); MEDIUM for design pitfalls.

**Research date:** 2026-10-04
**Valid until:** 2026-11-03 (repo pins change only by phase commits; re-measure the SEC-23-01 count and shard manifest if another phase lands first)
