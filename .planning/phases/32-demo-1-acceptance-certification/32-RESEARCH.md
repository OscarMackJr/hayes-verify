# Phase 32: DEMO-1 Acceptance Certification - Research

**Researched:** 2026-10-02
**Domain:** offline replay proof, closed-schema acceptance packet, blocking human acceptance gate (no new
runtime capability; fixture-and-record work over one sealed local package)
**Confidence:** HIGH on source-derived facts; MEDIUM on the replay outcome (never run over the real package, by rule)

Provenance tags used below: `[VERIFIED: file:symbol]` read in source this session; `[MEASURED]` computed this
session by a read-only script over the real package or the committed files (no write, no network, no replay);
`[INFERRED]` reasoned from source, not measured; `[ASSUMED]` not checked. Nothing here quotes retained body
content; only identifiers, key names, paths, counts and digests appear.

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions (verbatim from 32-CONTEXT.md `## Implementation Decisions`)

Every decision below is the developer's own selection, made through the orchestrator's own AskUserQuestion in
the main session on 2026-10-02. The verbatim record is in 32-DISCUSSION-LOG.md.

**Replay proof (ACCEPT-01)**
- **D32-01 On a tree without the package, the replay test skips with a named reason** ("Skip, named reason
  (Recommended)"). `pytest.skip` with a pinned reason string: the proof was not performed here, and the test says
  so. It never passes without the package. The always-on mechanism test over the synthetic corpus
  (`test_the_live_package_replays_from_retained_responses_alone`) stays green on every tree.
- **D32-02 The certifying replay is recorded in a committed, digest-only JSON record** ("Digest-only JSON record
  (Recommended)"). Under `docs/demo1b/`, in the `DEMO_1A_CERTIFYING_MEASUREMENT.json` pattern: the commit it was
  measured at, the exact command, the sealed and replayed package sha256, the 12 retained artifact digests, exit
  codes, netblock on. No evidence bytes. The acceptance packet cites it, and a test pins the record to the digests
  the run printed.
- **D32-03 Identity covers the package and the retained set** ("Package and retained set (Recommended)").
  `package.json` byte-identical; every re-retained `RESP-nnnn` `.json` and `.body` byte-identical to the sealed
  one; every retained artifact consumed exactly once. Reproducing `package.json` under PACKAGE-03's rule is the
  minimum Success Criterion 1 names; the retained-set comparison is added on top of it. See § Specific Ideas for
  how PACKAGE-03's volatile allowlist bears on "byte-identical".
- **D32-04 The package stays one copy, and that is disclosed** ("Stays one copy, disclosed (Recommended)").
  Nothing copies the package anywhere. The packet discloses that the proof is re-performable only on this machine
  while the copy exists; the committed digest record is what survives its loss. No agent duplicates private
  content.

**Acceptance packet (ACCEPT-02)**
- **D32-05 The packet carries identifiers and digests only** ("Identifiers and digests only (Recommended)").
  Control ids, states, stage and limitation codes, evidence record ids, repository paths, sha256 digests, counts.
  No retained response body, file content or excerpt. A named test sweeps the packet for any retained body bytes.
- **D32-06 JSON, a closed schema, and a rendered .md** ("JSON + schema + rendered .md (Recommended)").
  `docs/demo1b/DEMO_1_ACCEPTANCE_PACKET.json` (the planner may finalise the name), validated by a new closed
  schema with `additionalProperties: false` at every level, plus a `.md` rendered from it for the developer to
  read at the gate, with a test that the `.md` says nothing the JSON does not. Mirrors
  `DEMO_1A_CERTIFICATION.json` / `.md`.
- **D32-07 The packet is built by code from the sealed package** ("Built by code from the sealed package
  (Recommended)"). A pure builder derives it from `package.json`, the committed prediction, the consumption record
  and the replay record. The committed packet is pinned by digest. Where the package is present a test rebuilds it
  and requires byte equality; where it is absent that test skips with the same named reason as D32-01.
  Disclosures come from a pinned, cited list.
- **D32-08 The no-score, no-compliance check covers schema keys and all text** ("Schema keys and all text
  (Recommended)"). Three parts: (1) a walk of the closed schema proving no property name is score-, grade-,
  percentage- or compliance-shaped; (2) a sweep of every string value in the JSON and every line of the rendered
  `.md` for a pinned vocabulary (compliant, compliance, score, grade, percent, %, pass rate, certified), with
  pinned, counted exceptions such as the "not a compliance claim" statement itself; (3) no numeric field other
  than the per-state counts and listed totals.

**Run observations and the comparison (ACCEPT-02)**
- **D32-09 The builder re-derives the three Phase 31 observations from the sealed package** ("Re-derived by the
  builder (Recommended)"): the retained-request ledger grouped by stage (3 + 4 + 5), the evidence record list
  (five records, `EV-1003` included), and each ruled path without a record shown against the retained tree
  listing. Tests pin the figures. The Phase 31 ledger is cited as the earlier reading, not as the source.
- **D32-10 The comparison covers every field the prediction registered** ("Every field the prediction registered
  (Recommended)"). One row per control comparing each field the committed prediction actually carries (state,
  refusing check, code), each marked equal or different by a test, with no summary verdict. Anything the
  prediction never registered (evidence record set, request count, absent paths) goes in a separate "not
  predicted" section and is never shown as a match.
- **D32-11 Any "different" row stops for the developer's ruling before the gate** ("Stop for your ruling first
  (Recommended)"). It is a developer-ruling trigger: the phase stops, shows the rows as measured, and the
  developer rules how the packet presents them before the acceptance gate is prepared. No agent explains a
  divergence away.
- **D32-12 The workflow-file wording gap is a disclosure, with the developer's ruling cited** ("Yes, as a
  disclosure with the ruling cited (Recommended)"). One disclosure entry: what the go/no-go packet said ("the
  workflow file", singular), what the run read (two workflow files), and the developer's 2026-10-01 ruling quoted
  verbatim with its commit (`1e53ee1c3b`) and its stated limit -- it is not an acceptance of the run's result. It
  is not a separate gate item.

**Acceptance gate (ACCEPT-03)**
- **D32-13 Three items: each limb, then acceptance** ("Three: each limb, then acceptance (Recommended)").
  ACCOUNTED (every control in the declared assessment scope accounted for), TRACEABLE (every machine conclusion
  traceable to authoritative EMS semantics and retained evidence) and ACCEPTANCE, each its own AskUserQuestion
  call and its own verbatim ruling. Only the ACCEPTANCE item can record the package as accepted; it is never
  inferred from the two limb rulings, and a test proves that.
- **D32-14 Each item offers Meets / Does not meet / Not ruling now** ("Meets / Does not meet / Not ruling now
  (Recommended)"). No option carries a preference when asked. Other records a free-text condition verbatim. "Not
  ruling now" leaves that item unruled and recorded as such; nothing is inferred from it.
- **D32-15 The record is the checkpoint .md plus a closed JSON acceptance record** ("Checkpoint .md plus a closed
  JSON acceptance record (Recommended)"). The checkpoint record (Phase 27/31 pattern) holds the verbatim rulings
  and is committed alone. A `docs/demo1b/` JSON record, written only after that commit, binds the package sha256,
  the consumption record commit, the packet and replay-record digests and the ruling commit. Its closed schema
  makes the verbatim option text and provenance required, and negative controls prove an "accepted" record without
  them is refused.
- **D32-16 The phase closes on any recorded Meets or Does not meet for ACCEPTANCE** ("Any recorded Meets or Does
  not meet (Recommended)"). ACCEPT-03 is satisfied by the developer's verbatim ruling on ACCEPTANCE being
  recorded, whichever way it goes. "Does not meet" is recorded as not accepted and the phase closes; no rework, no
  second run. "Not ruling now" or an unresolved Other on ACCEPTANCE keeps the phase open at the gate.

**How far unattended**
- **D32-17 Unattended to the gate** ("Unattended to the gate (Recommended)"). As D30-08 and D31-06: research,
  planning, execution, review and fix rounds, the certifying replay and building the packet run without stopping.
  Stops: the blocking acceptance gate; any "different" comparison row (D32-11); and the usual developer-ruling
  triggers -- a forced assertion change, an off-limits file, an unlisted SEC-23-01 trip, a review loop producing
  new Criticals inside earlier fixes, or an open threat row the orchestrator cannot close.

**Fixed by requirement or earlier ruling, not discussed**
- The gate is a `checkpoint:human-verify gate="blocking"`: an unruled record, a packet, the orchestrator's own
  AskUserQuestion (one call per item), and a ruling commit made alone. It is never auto-approved and never
  answered by agent-authored text (CLAUDE.md § Human checkpoints).
- The disclosures the packet must carry: W1, the four seamless classes, the absent per-control pass criterion, and
  W2-W5 (ROADMAP Phase 32 criterion 2; start rulings Q1, Q2, Q6).
- The replay runs under `-p tests.aa4_suite_netblock` and writes nowhere under the run directory or anywhere else
  under `evidence/`, which is digest-pinned in `tests/test_aa4_run_record_sink.py`.
- The three DEMO-1A certification tests stay red while `evidence/` exists (DI-31-SUITE-01, `b4e853cb38`); no
  certified file is edited.
- Acceptance is the developer's ruling on the run package, never a compliance conclusion about the target (start
  rulings, "What the rulings say").

**Specific ideas flagged in CONTEXT (not ruled)**
- The skip of D32-01 must be reachable only when the package is absent; present-but-wrong is a failure.
- PACKAGE-03 as written is "byte-identical canonical JSON except fields on an exactly pinned, non-vacuous
  volatile allowlist"; D32-03's selected wording did not mention the allowlist. If the real package reproduces
  only under the allowlist, or would need any field added to it, that is put to the developer before the
  certifying replay is recorded.
- D32-03's re-retained `.json` records carry a retrieval time; if they cannot be reproduced by construction that is
  a developer-ruling trigger, not a reason to narrow D32-03.
- D32-08 part 3 and D32-09 meet: the request-ledger figures (3 + 4 + 5) and the evidence record count are "listed
  totals"; the planner pins exactly which numeric fields the schema admits.
- The D32-15 JSON record is written only after the ruling commit and must record "not accepted" and "not ruled" as
  faithfully as "accepted".

### Claude's Discretion (verbatim)
- Exact module, schema, record and file names under `src/hayes_verify/`, `docs/demo1b/` and the phase directory;
  the pinned skip-reason string; the JSON shapes beyond what D32-02, D32-06 and D32-15 name.
- Who launches the certifying replay and how its output is quoted (the D31-05 precedent is a named test the
  orchestrator runs), and where the replayed run writes, provided it is outside `evidence/` and its output, which
  holds private content, is not left in the tree or committed.
- How the review packet presents the material for each limb, provided it adds no option preference and no agent
  conclusion on any item.
- The pinned exception list for the D32-08 vocabulary sweep, provided each exception is counted.

### Deferred Ideas (OUT OF SCOPE)
None -- discussion stayed within phase scope. Out of scope for the phase: a second run or any invocation of
`hayes_verify.demo1b_run`; any network action; any write under `evidence/`; any copy, commit or promotion of the
package or retained content; any edit to the approved demo1b schemas or contract fixtures (frozen at
`9674daa5e1`); any edit to a certified DEMO-1A file (including to turn the three carried red tests green); any
per-control evidence design, seam for the four seamless classes, or EMS value; the v4.1 milestone close.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| ACCEPT-01 | The live package replays from its retained responses with no network access and reproduces the sealed package (Q8) | § Q1: replay seam, clock/HEAD injection, strict-identity analysis, skip design, output location; § R-1 ruling trigger |
| ACCEPT-02 | Acceptance packet: per-state counts, actual vs predicted per control, every disclosure; no aggregate score or compliance claim | § Q2: package/prediction shapes, measured comparison (0 different on observable fields), builder derivations, disclosure sources, no-score check |
| ACCEPT-03 | Blocking acceptance checkpoint records the developer's ruling verbatim; structural test that a sealed package is never recorded accepted without it | § Q3: gate pattern, hold-over-both-states tests, closed acceptance record, derivation-independence test |
</phase_requirements>

## Project Constraints (from CLAUDE.md)

- **Threat rows**: every `mitigate` row names an executable check that exists or is created by a task in the same
  plan (cite the task); otherwise `accept` with rationale. A human checkpoint is valid but is never satisfied by
  agent-authored text, never auto-approvable, and a partial ruling closes only what it covers. If not performed,
  the record says it was not performed.
- **Interpreter**: always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). Substitute it into any
  workflow-emitted command.
- **Protected worktree** (T-1-11): no `git clean`, `git reset`, `git stash`, `git checkout --`, no `ruff check
  --fix`, no repo-wide ruff. Lint only edited files. Porcelain baseline today: 265 lines; `git status --porcelain
  --untracked-files=all -- evidence` reads 0 [MEASURED].
- **Scope**: no live run, live acquisition, GitHub App use, dispatch, push, merge, binding activation. The v4.1
  amendment's one run is consumed; no second run; the developer alone starts runs. Every criterion is checkable by
  fixture test, code inspection or written record.
- **Anti-patterns**: never re-open or re-verify the Phase 02-06 Task 2 checkpoint ruling; scope code-review
  explicitly (not the git-diff fallback); use absolute paths (Bash cwd persists).
- **Guard hook** denies bare python, banned git verbs (it denied a `git diff` / `rev-list` style command this
  session), `--basetemp`, `../ems` from a command, concurrent pytest, bare `pytest`, and the `state.*`,
  `roadmap.*`, `requirements.*` helpers. Tracking files are written by hand.
- Project skills: `.claude/skills/` does not exist.

## Summary

Phase 32 adds no runtime capability. Everything it needs already exists in source: the offline replay provider
(`RetainedResponseReplay`), the run's pinned inputs (`demo1b_run.build_run_inputs`/`assess`, callable without
`main`), the byte-pinned writer, the prediction, the consumption record, and a well-worn gate pattern
(`test_demo1b_go_no_go_gate_record.py`). The work is (1) a replay driver and tests, (2) a pure, tests-resident
packet builder with a closed schema and a rendered `.md`, (3) a three-item blocking gate with a closed acceptance
record. The risk is not construction; it is governance tripwires (a dozen pinned counts and sweeps) and four places
where the phase must stop for the developer.

Three findings change the plan. **First**, the real `package.json` carries `run_manifest.hayes_commit`
(`016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54`), which `run_live_assessment` re-reads from this repository's HEAD at
run time; HEAD has since moved (36 commits), and `hayes_commit` is **not** on PACKAGE-03's three-pointer volatile
allowlist. Strict byte identity of `package.json` therefore cannot be shown "by construction" from the public
seams: it needs the two clock readings *and* the HEAD reading injected. The DEMO-1A replay solved the same problem
by widening the allowlist to four pointers, which the v4.0 audit already filed as warning W2. That choice is the
developer's (R-1 below). **Second**, the prediction registers `predicted_refusal_position` and
`predicted_refusing_check` per control; neither is observable in the sealed package, so D32-10's binary
"equal/different" has a third honest state ("not observable in the package") the plan must name (R-3).
**Third**, on every field the package does carry, the comparison to the prediction shows **zero different rows**
across all 21 controls and the run level [MEASURED], so the D32-11 stop is not expected to fire, but the builder
must re-derive it, not trust this reading.

**Primary recommendation:** Build everything as tests-resident code (no new `src/hayes_verify` module, so SEC-23-01
stays 44 and nine routing exemptions, and the DEMO-0 token hazard cannot fire -- the Phase 27 design-decision-1
precedent), put the new closed schemas beside their records under `docs/demo1b/` (not `schemas/`), run the replay
under an OS temp directory with the sealed instants and sealed HEAD injected, and stop for the developer on R-1
before the certifying replay is recorded.

## Architectural Responsibility Map

The tiers of the template (browser/API/DB) do not apply; the equivalent tiers here:

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Replay of the sealed package | Offline test harness (`tests/`) | `src/` replay provider + run composition, read-only | Replay provider and `run_live_assessment` exist; the driver only wires them under the netblock |
| Retained-set identity comparison | Offline test harness | -- | Compares bytes of a temp output tree to the sealed tree; no src change |
| Acceptance packet derivation | Pure builder in `tests/` | -- | Derived from package + prediction + consumption + replay record; no network, no clock |
| Closed schemas (packet, replay record, acceptance record) | Committed documents (`docs/demo1b/`) | test-side validator (`jsonschema`) | Keeps `schemas/demo1b_*` pin and DEMO-0 item-11 signature untouched |
| Acceptance gate and record | Human checkpoint (orchestrator) | Structural tests over the committed record | Only the developer rules; tests prove record honesty, not authenticity |
| Private content custody | Local disk, one copy, gitignored | Tests that leave nothing behind | D32-04; `.gitignore` is a pinned path, never edited |

## Standard Stack

No new external package. Everything is present in the project venv [MEASURED]: Python 3.12.10, pytest 8.4.2,
jsonschema 4.26.0 (already used by `demo1b_contracts`). Hash/JSON/path work is stdlib.

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| pytest | 8.4.2 | tests, `pytest.skip` | project test runner; `pyproject.toml` pins `testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"` |
| jsonschema (`Draft202012Validator`) | 4.26.0 | closed-schema validation in tests | already the project's validator (`demo1b_contracts.py`) |
| stdlib `hashlib`, `json`, `re`, `tempfile`, `pathlib` | 3.12 | digests, canonical JSON, temp root | demo1b governance import allowlists admit exactly these classes |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| tests-resident builder | new `src/hayes_verify/demo1b_*.py` module | trips SEC-23-01 (44 -> 45, new_since_phase_23 set), `_PHASE_30_MODULE_IMPORTS`, `PHASE_30_MODULES_LANDED`, env/print ban, DEMO-0 token hazard; needs a D30-06-style developer pre-registration (R-2). Not recommended. |
| schemas under `docs/demo1b/` | `schemas/demo1b_*.schema.json` | breaks `test_demo1b_contracts.py::test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk` and the frozen-schema pins. Do not. |

**Installation:** none. **Package Legitimacy Audit:** no external packages are recommended; slopcheck is not
applicable. (Packages jsonschema and pytest are pre-existing project dependencies, not new recommendations.)

## Architecture Patterns

### System Architecture Diagram

```
 sealed run dir (READ ONLY, one copy, private)                committed, non-private inputs
 evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698/            .planning/v4.1-DEMO1B-CONSUMPTION.json
   package.json  retained_responses/RESP-0001..0012           docs/demo1b/DEMO_1B_W1_PREDICTION.json
        |                       |                                       |
        |  skip gate: run dir ABSENT -> pytest.skip(REASON)             |
        |  present-but-wrong -> FAIL                                    |
        v                       v                                       |
  RetainedResponseReplay(root=sealed)   (reads only; serves 12 in order, digest-checked)
        | fetch seam                                                    |
        v                                                               |
  demo1b_run.build_run_inputs(fetch=replay, clock=SEALED 2-reading, run_root=TEMP)   [not main()]
        |  (+ HEAD reader injected to the sealed hayes_commit  <-- R-1)
        v
  demo1b_evidence_acquisition.run_live_assessment  --> TEMP run root (OS temp, outside repo+evidence)
        |            package.json + retained_responses/*.json,*.body (re-retained)
        v
  byte compare to sealed tree: package, 12x .json, 12x .body; unconsumed == ()
        |
        v  digest-only report (no bytes)  ----> docs/demo1b/ replay record (committed)  [D32-02]
                                                  |
   pure builder: package + prediction + consumption + replay record
        v
   acceptance packet JSON (closed schema, committed, digest-pinned)  --render-->  .md
        v
   blocking gate: ACCOUNTED -> TRACEABLE -> ACCEPTANCE (one AskUserQuestion each, orchestrator only)
        v
   checkpoint .md (verbatim, committed alone) -> closed JSON acceptance record (after that commit)
```

### Recommended Project Structure
```
tests/
  test_demo1b_live_package_replay.py        # replay driver + skip + identity + record-pin tests
  test_demo1b_acceptance_packet.py          # builder, schema, render equivalence, no-score, comparison
  test_demo1b_acceptance_gate_record.py     # gate constants, record-shape (both states), acceptance record
  demo1b_acceptance_builder.py              # pure builder helpers (on the demo1b test surface)
docs/demo1b/
  DEMO_1B_CERTIFYING_REPLAY.json            # digest-only record (D32-02)
  DEMO_1_ACCEPTANCE_PACKET.json / .md / .schema.json
  DEMO_1_ACCEPTANCE_RECORD.schema.json      # record itself is written only after the ruling commit
.planning/phases/32-demo-1-acceptance-certification/
  32-CHECKPOINT-ACCEPTANCE-GATE.md, 32-ACCEPTANCE-PACKET-REVIEW.md   # names are discretion
```
New `tests/test_demo1b_*.py` / `tests/demo1b_*.py` files sit on the demo1b governance surface, which is wanted: the
netblock-docstring, import-confinement and helper-import pins then cover them for free (at the cost of one additive
dict edit, § Q4).

### Pattern 1: replay through the existing seams (no main, no consumption, no run directory)
**What:** `build_run_inputs` + `assess` are public and touch none of `main`, `STARTED_POINT`, the consumption
record, `RUN_DIRECTORY`, or the environment. [VERIFIED: src/hayes_verify/demo1b_run.py:build_run_inputs,assess]
`test_the_preflight_runs_the_full_pipeline_without_consuming_the_authorization` already uses exactly this pair
[VERIFIED: tests/test_demo1b_run.py:999-1019], so the demo1b reach sweep accepts the form.
```python
# sketch -- every name below exists; the injected pieces are marked
replay = RetainedResponseReplay(root=SEALED_DIR)               # reads RESP-*.json/.body only
inputs = demo1b_run.build_run_inputs(fetch=replay, clock=two_reading_clock, run_root=temp_root)
result = demo1b_run.assess(inputs)                              # == run_live_assessment(**inputs)
assert result["exit_code"] == 0 and replay.unconsumed_artifact_ids() == ()
```
`two_reading_clock` returns `started_at_utc` then `finished_at_utc` (the run calls the clock exactly twice:
start and finish [VERIFIED: demo1b_evidence_acquisition.py:972,1271]).

### Pattern 2: skip only on absence (D32-01)
```python
def package_is_absent(run_dir: Path) -> bool:          # pure, unit-tested
    return not run_dir.exists() and not run_dir.is_symlink()

def test_the_live_package_replays_...():
    if package_is_absent(SEALED_DIR):                   # FIRST statement, never in a loop (CR-06)
        pytest.skip(PINNED_REASON)
    ...unconditional asserts...
```
Companion tests: `package_is_absent` is False for a present empty dir, a dir with only `package.json`, a file, and
a dangling link; the replay function called on a present-but-malformed dir raises/returns failure and never
skips. An AST test pins that `pytest.skip` appears in the file only guarded by this predicate (precedent:
`tests/test_aa4_real_evidence_checkpoint_record.py:176-182`, CR-06 notes in
`tests/test_aa4_run_orchestration_checkpoint_record.py`).

### Pattern 3: record-shape tests that hold over unruled and ruled records (avoid failure by construction)
Compute expectations from the record's own parsed state (`ruled_selection(text)`), never assert "all items
NOT YET RULED" [VERIFIED: tests/test_demo1b_go_no_go_gate_record.py:604-636]. See § Q3.

### Anti-Patterns to Avoid
- **Reading `demo1b_run.RUN_DIRECTORY` as an argument or method receiver in a test.** The repo-wide reach sweep
  fails it (§ Q4). Build the path from literals and compare it to the constant.
- **A test whose behaviour depends on whether the replay record file exists.** Add the record-pinning tests in the
  same commit that adds the record.
- **Passing the real run directory as the replay's `run_root`.** `_run_root_is_available` refuses a non-empty root
  with `RUN_ROOT_NOT_EMPTY` and writes nothing, so it is harmless but proves nothing; the source directory is only
  ever the replay provider's `root`.
- **Using pytest `tmp_path` for the replayed output.** It lives under in-repo `.pytest-temp` and persists after the
  session (§ Q1).

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Serving retained responses | a second fake fetch | `demo1b_retained_response_replay_provider.RetainedResponseReplay` | refuses tampered bodies, out-of-sequence URLs, non-contiguous sets; tracks consumption |
| Run composition | re-implementing the pinned inputs | `demo1b_run.build_run_inputs` + `assess` | target contract hash pin, gated profile, registry on id 1147623580, ruled paths, EMS root |
| Canonical package bytes | custom serializer | `json.dumps(obj, indent=2, sort_keys=True) + "\n"` (what the writer uses); the package re-serializes to itself [MEASURED: True] | one canonical form |
| Volatile-field stripping | own pointer walker | `demo0_summary.strip_volatile_fields` (as `packages_agree_except_volatile` does) | only needed if R-1 selects an allowlist rule |
| Gate-record grammar | new parser | `_item_sections`, `_ruling_body_problems`, `ruled_selection`, `ruled_notes`, `ruling_record_problems`, `NOT_YET_RULED_SENTINEL` | imported unchanged by `test_demo1b_go_no_go_gate_record.py` |
| Markdown view | hand-written `.md` | one renderer function + equality test (`test_demo1a_certification.py:803-855` pattern) | "says nothing the JSON does not" |
| Closed-schema negative controls | ad hoc | the `_dict_node_paths`/`_inject_at` inject-an-unlisted-key-at-every-object pattern (`test_demo1b_live_assessment_package_schema.py:587-620`) | proves `additionalProperties:false` at every level |

**Key insight:** every hard part (identity, refusal, gate grammar) already has a vetted implementation; the phase's
value is wiring plus honest records, so the dominant failure mode is a governance trip, not a missing feature.

## Q1. Replay identity (D32-01..04)

### 1a. Seam and the existing mechanism test [VERIFIED]
- `RetainedResponseReplay(root=...)` is a `Callable[[str], ReplayedResponse]` whose six fields equal
  `TransportResponse._fields`; `run_live_assessment(fetch=replay, ...)` wraps it in `RetainingFetch`
  (`demo1b_evidence_acquisition.py:996`) which re-retains every served response via `retain_response`.
  `__init__` does no I/O; the first call loads `root/retained_responses/RESP-*.json` sorted, refuses an unbound
  record or a non-contiguous set (`RetainedSetMalformed`), checks the URL, reads the body, checks the body sha256,
  and returns `retrieved_at_utc` **from the retained record**. It writes nothing. [VERIFIED:
  demo1b_retained_response_replay_provider.py:75-168]
- `test_the_live_package_replays_from_retained_responses_alone` (`tests/test_demo1b_live_assessment_run.py:253`)
  runs `run_live_assessment` over the synthetic corpus with `double.fixed_clock` (one fixed instant for both start
  and finish), replays into a second root, and asserts `package.json` bytes equal and `unconsumed == ()`. It
  compares **only `package.json`** -- not the re-retained `.json`/`.body` files. Passed in 30.6 s this session
  [MEASURED, one pytest process]. D32-03's retained-set comparison is therefore **new work**.

### 1b. What the real run used and what landed where [VERIFIED + MEASURED]
- Clock: `demo1b_run.utc_clock` (`datetime.now(UTC)` to whole seconds) was passed both to the transport
  (`make_fetch(..., clock=utc_clock)`) and as the run clock. [VERIFIED: demo1b_run.py:381,631,646]
- `package.json` `run_manifest` keys [MEASURED]: `canonical_json_form`, `finished_at_utc`
  (`2026-10-01T22:22:40Z`), `hayes_commit` (`016d0e73d8e6e69054dd2dc7c1e4c0b89b0d2e54`), `run_id`
  (`RUN-20261001T222230Z-73fa37d7`), `started_at_utc` (`2026-10-01T22:22:30Z`).
- `started_at_utc` equals the committed consumption record's `started_at_utc` [MEASURED], so the first clock
  reading has a committed, non-private second source. `finished_at_utc` has only the package as source.
- `run_id` = `build_run_id(started_at_utc, input_digest)`; `input_digest` is built from the target contract, the
  profile and the evidence records [VERIFIED: demo1b_evidence_acquisition.py:1301-1307]; all deterministic given
  the sealed started instant.
- Each retained `RESP-nnnn.json` has exactly `PROVENANCE_FIELDS` (`artifact_id`, `body_byte_count`, `body_file`,
  `body_sha256`, `error`, `headers`, `method`, `retrieved_at_utc`, `status`, `url`) [VERIFIED:
  demo1b_retained_response_writer.py:42-53]. The twelve `retrieved_at_utc` values run `2026-10-01T22:22:33Z` ..
  `22:22:37Z`, status 200, error None [MEASURED]. The time field comes from the response object, **not** from the
  run clock, and the replay returns the recorded value.
- Evidence records' `recorded_at_utc` (`22:22:36Z`/`22:22:37Z`) match retained retrieval instants, not the run
  clock [MEASURED]; they are replay-reproduced through the retained records.

### 1c. Is strict byte equality achievable by construction? [VERIFIED + INFERRED]
- **Re-retained `.json` and `.body` (24 files): yes, by construction.** `retain_response` builds the record only
  from the served response's own fields and serializes with `json.dumps(indent=2, sort_keys=True)+"\n"`; the
  replay returns every one of those fields (status, headers, error, url, `retrieved_at_utc`, body) from the sealed
  record, so the re-retained bytes equal the sealed bytes. `body_byte_count`/`body_sha256` are recomputed from the
  identical body. No clock is involved. Verified by source; **not yet measured over the real set** (never replayed
  by rule).
- **`package.json`: not by construction from the public seams.** Differences a replay with the live clock and
  current HEAD would show, by source: `/run_manifest/started_at_utc`, `/run_manifest/finished_at_utc`,
  `/run_manifest/run_id` (clock-derived) and `/run_manifest/hayes_commit` (HEAD read at run time:
  `demo1a_git_reader.resolve_head_commit(repository_root=REPOSITORY_ROOT)`, line 999). [VERIFIED]
  - The three clock-derived pointers are exactly the D3 allowlist `PACKAGE_VOLATILE_FIELD_POINTERS`
    (`/run_manifest/run_id`, `/run_manifest/started_at_utc`, `/run_manifest/finished_at_utc`), pinned at
    cardinality 3 [VERIFIED: demo1a_run_entrypoint.py:283-297].
  - `hayes_commit` is **not** on that allowlist. HEAD is `bf429065e2...` now versus `016d0e73d8...` in the package
    (36 commits later) [MEASURED]. A faithful PACKAGE-03 replay at today's HEAD therefore differs outside the
    allowlist.
  - Everything else is deterministic: no commit since `016d0e73d8` touched `src/`, `schemas/`,
    `tests/fixtures/demo1b/` or the approved profile file (empty `git log` over those paths) [MEASURED], and EMS
    applicability is read from the pinned EMS commit's blobs through git, not from the working tree [VERIFIED:
    demo1a_applicability_resolution.py:classify_ems_source_at_pin -> reader.walk_blobs(ems_commit)].
- **To get strict identity** the replay must inject: (i) a clock returning the sealed start then finish instants,
  (ii) the sealed `hayes_commit` in place of the HEAD read. There is no parameter for (ii); it needs
  `monkeypatch.setattr` of `demo1a_git_reader.resolve_head_commit` (keyword-only `repository_root`) for the test's
  duration. `build_run_inputs` also calls the same function for the profile gate; patched to `016d0e73d8`, the gate
  sees what the real run saw. [INFERRED: not run]
- **Honest label for strict identity with injection:** it proves the run is deterministic *given* its two time
  readings and its HEAD identity; it does not independently reproduce those three inputs. It is an injected
  reproduction, and the record must say so.

### 1d. DEMO-1A precedent and why this is a ruling [VERIFIED]
DEMO-1A's cross-session replay compares under `_GOLDEN_REPRODUCTION_IGNORED_POINTERS` = D3's three pointers **plus**
`/run_manifest/hayes_commit` (four, pinned `== 4`), in `tests/test_demo1a_golden_package_sweep_coverage.py:469-562`.
The v4.0 audit filed this as **W2**: "looser than PACKAGE-03's pinned 3-pointer rule; disclosed only in the
measurement record" (`.planning/v4.0-MILESTONE-AUDIT.md:32`). CONTEXT says a field added to the allowlist, or
reproduction only under it, goes to the developer before the replay is recorded. See **R-1**.

### 1e. Inputs `demo1b_run` pins and how the replay reuses them [VERIFIED]
| Input | Where | Replay use |
|-------|-------|-----------|
| target contract | `LIVE_TARGET_CONTRACT_PATH` (`tests/fixtures/demo1b/contracts/live_target_contract.valid.json`), refused unless sha256 `5a5aebce037d...654d2` (equals package `target_contract_sha256` [MEASURED]) | via `build_run_inputs` |
| registry | `live_registry()`: `(github.com, oscarmackjr-twg, RiskMVP)` -> id `1147623580` | via `build_run_inputs` |
| profile | `demo1a_profile_approval_gate.load_approved_profile(reachable_from=HEAD)` ("Full profile: 21 controls"; sha `347364b8...79d74` equals prediction and package [MEASURED]) | via `build_run_inputs` |
| acquisition paths | `REPOSITORY_ACQUISITION_PATHS` = README.md, SECURITY.md, CODEOWNERS, .github/workflows/ci.yml | via `build_run_inputs` |
| EMS root | `EMS_REPOSITORY_ROOT = REPOSITORY_ROOT.parent / "ems"` | via `build_run_inputs`; present in this environment (the mechanism test passed) |
| run dir | `RUN_DIRECTORY` (`evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698`) | **not used**; replay root is the temp dir |
| STARTED_POINT, consumption record, close markers | `main()` only | **not reached**; `build_run_inputs`/`assess` never touch them |

`run_live_assessment` refuses only a **non-empty** existing run root (`_run_root_is_available`: absent, or an
existing empty directory, is fine) with `EXIT_SEAL_REFUSED`/`RUN_ROOT_NOT_EMPTY`, nothing written, no fetch
[VERIFIED: demo1b_evidence_acquisition.py:843-847,990-994]. A `TemporaryDirectory` root is an empty existing
directory and passes.

### 1f. Where the replayed run writes, and leaving nothing behind [VERIFIED + INFERRED]
- pytest `tmp_path` resolves under `.pytest-temp` (`pyproject.toml` `addopts="--basetemp=.pytest-temp"`;
  `.gitignore:9`). A fixed basetemp is wiped at the *next* session start, so ~600 KB of private replayed bodies
  would persist in-repo after the session, and a dangling junction there already broke `demo0_runtime_gap_matrix`'s
  whole-repo walk (project memory). Do not use `tmp_path` for the replay output.
- Use `tempfile.TemporaryDirectory(prefix="demo1b-replay-", ignore_cleanup_errors=True)` (OS temp, outside the
  repository and `evidence/`; precedent `demo1b_run.pre_request_refusal`), compare inside the `with`, and after the
  block assert the directory no longer exists (`ignore_cleanup_errors=True` can otherwise leave it silently). The
  credential sweep covers `git ls-files` plus untracked-not-ignored paths only
  [VERIFIED: tests/test_aa4_suite_credential_sweep.py:1-12], so OS temp is outside it; the package holds no token
  (retained records are built from response fields only).
- `tests/test_aa4_run_record_sink.py` pins `evidence/` by `_AUTHORIZED_EVIDENCE_STATE_SHA256`
  (`bf72b537...25a7`) and the package digest (`7b236e26...48e7`); any write under `evidence/` turns
  `test_sink_refuses_paths_outside_its_root` red [VERIFIED: lines 94-103,205-239]. The replay reads only.

### 1g. Skip semantics and pins [VERIFIED]
No test in `tests/` pins the skipped count or bans `pytest.skip` globally. The only skip-form detector
(`tests/test_demo1b_run.py:965-996`) is scoped to one named test function. Existing suites already use
`pytest.skip` (`test_aa4_git_object_provider.py:297,343`, `test_aa4_real_evidence_checkpoint_record.py:182`). The
suite's `1 skipped` is an existing skip. On this tree (package present) the new replay and rebuild tests **run**, so
the expected skipped count stays 1; on a tree without `evidence/` it is 3. Pre-register both.

### 1h. How DEMO-1A recorded its replay and what transfers [VERIFIED]
`docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json` holds `certifying_commit`, `measured_at_head`, `preconditions`,
`prediction` (pre-registered expected failures and summary line), `full_suite`, `failure_classification`,
`replay{command, exit_line, output{all_reproduce, ignored_pointers, record_type, scenarios[...]}}` and a v3.0 bar;
`DEMO_1A_CERTIFICATION.json` has a `replay_proof{command, scenarios[], measurement_record}` group, and
`tests/test_demo1a_certification_gate_record.py` pins the replay output to its digest. Transferable: commit
measured-at, exact command, the driver's own printed canonical JSON, an `output_sha256`, preconditions, exit
line. Not transferable: the full-suite and golden material. Recommended record (all digests, no bytes):
`measured_at_head`, `command`, `exit_line`, `netblock: true`, `sealed_package_sha256`, `replayed_package_sha256`,
`package_bytes_equal`, `artifacts[12]{artifact_id, json_sha256, body_sha256, replayed_json_equal,
replayed_body_equal}`, `unconsumed_artifact_ids: []`, `consumed_artifact_count: 12`, `identity_rule` (the R-1
ruling, verbatim), `injected_inputs` (which of clock/HEAD were injected), `output_sha256`. The printed output must
not contain HEAD or any volatile value, so a later re-run at a different HEAD reproduces it byte for byte.

**Measured digests for pre-registration** (read-only, this session; `.json` sha256, `.body` sha256):
RESP-0001 `392e5dc4...9ead`/`f9c9991c...d13c`; RESP-0002 `9ba750cb...aa02`/`2bb16ba6...33dc`; RESP-0003
`d35f2800...2c4e`/`36688d51...3b8e`; RESP-0004 `ce1ef164...a7e0`/`2bb16ba6...33dc`; RESP-0005
`70a5db3d...73e8`/`36688d51...3b8e`; RESP-0006 `b96bf870...0001`/`f8bec0df...6e4b`; RESP-0007
`a883e4b3...8321`/`370ad2f9...0b8b`; RESP-0008 `6c6c3276...25d6`/`f9c9991c...d13c`; RESP-0009
`8e25e0cc...657d`/`2bb16ba6...33dc`; RESP-0010 `472fa73a...94ba`/`36688d51...3b8e`; RESP-0011
`289e8de0...7cab`/`f8bec0df...6e4b`; RESP-0012 `5d13f67b...dc04`/`80974f40...de636`. Package 40,403 bytes, sha256
`7b236e26df7a2133622d3bc790a22f87a14101793748175e33d7907994d48e7e`. Full 64-hex values are to be recomputed by the
executing task (the abbreviations here are for orientation; the plan must not pin abbreviations). The three
`commits`, three `trees` and two `repository` bodies repeat byte for byte (same body digest across RESP-0002/4/9,
0003/5/10, 0001/8, 0006/11) [MEASURED].

## Q2. Acceptance packet (D32-05..12)

### 2a. Shapes [MEASURED]
- `package.json` top-level keys: `authority_binding`, `control_results`, `evidence_records`,
  `human_review_conditions`, `known_limitations`, `package_kind`, `per_state_counts`, `run_manifest`, `run_status`,
  `schema_version`, `target_binding`, `unresolved_conditions`.
- `control_results[21]` keys: `applicability_rule_citations`, `authority_gap_reason`, `control_id`,
  `control_version`, `evidence_citations`, `outcome`, `provenance{collector_id, evaluator_id}`,
  `rationale{condition_codes, summary}`. Every control: outcome `UNSUPPORTED`, condition codes
  `[APPLICABILITY_UNRESOLVED, EMS_NOT_APPLICABLE_RULE_ABSENT, EVALUATOR_NOT_INVOKED]`, **zero** evidence citations.
- `unresolved_conditions[21]` keys: `condition_code` (`APPLICABILITY_UNRESOLVED`), `control_id`, `detail`.
  `human_review_conditions`: empty.
- `evidence_records[5]` keys: `acquisition_method`, `content_sha256`, `evidence_record_id`,
  `evidence_source_class`, `recorded_at_utc`, `source`. Ids EV-0001 (ci.yml, repository class), EV-0002
  (README.md), EV-1001 (repository metadata, platform), EV-1002 (ci.yml, platform), EV-1003 (deploy.yml,
  platform). EV-0001/EV-1002 share `content_sha256`.
- `known_limitations[2]`: `LIVE_PACKAGE_NOT_PROMOTED`, `PLATFORM_ALERT_FLAG_MAY_BE_ABSENT` (`limitation_code`,
  `statement`). The four seamless classes and the absent per-control pass criterion are **not** package
  limitations; they need the pinned, cited disclosure list.
- `per_state_counts`: `AUTHORITY_GAP 0, FAIL 0, HUMAN_REVIEW_REQUIRED 0, NOT_APPLICABLE 0, PASS 0,
  UNSUPPORTED 21`; `run_status` `NO_CONTROL_RESOLVED`; `authority_binding{ems_commit, supported_control_profile,
  supported_control_profile_sha256}`; `target_binding{target_contract, target_contract_sha256, target_id}`.
- The package has **no field referencing retained artifacts**; the retained set is discovered from the run
  directory (contiguous `RESP-0001..0012`, each `.json` + `.body`).
- Prediction `docs/demo1b/DEMO_1B_W1_PREDICTION.json` (sha256 `33228caa...3704`, confirmed [MEASURED]): top
  keys `approved_profile{document_sha256, path}`, `controls[21]`, `ems_pin`, `falsifiers[7]`, `measured_by`,
  `measured_on`, `phase`, `reading_rule`, `record_kind`, `record_version`, `refusal_position_walk`,
  `run{exit_code, per_state_counts, run_status}`, `supersession`, `target{commit, repository}`. Per control:
  `control_id`, `predicted_applicability`, `predicted_condition_codes`, `predicted_outcome`,
  `predicted_refusal_code`, `predicted_refusal_position` (4, all 21), `predicted_refusing_check`
  (`src/hayes_verify/demo1a_applicability_resolution.py:_entry_refusal`). Its `reading_rule`: "A mismatch at
  Phase 32 is a divergence to report, never something to explain away."

### 2b. The comparison (D32-10/11) -- measured by reading only
Field-by-field, all 21 controls, then run level [MEASURED, script read-only]:
| Compared | Package field | Result |
|----------|---------------|--------|
| `predicted_outcome` | `control_results[i].outcome` | equal x21 |
| `predicted_condition_codes` | `rationale.condition_codes` (ordered list) | equal x21 |
| `predicted_refusal_code` (`EMS_NOT_APPLICABLE_RULE_ABSENT`) | member of `rationale.condition_codes` | equal x21 |
| `predicted_applicability` (`APPLICABILITY_UNRESOLVED`) | `unresolved_conditions[i].condition_code` | equal x21 |
| control set / order | 21 ids, same order | equal |
| `run.per_state_counts`, `run.run_status` | same fields | equal |
| `run.exit_code` 0 | not in the package; exit line is in the developer's run output (`31-06-SUMMARY.md`) | not observable in the package |
| `target.commit`, `ems_pin`, `approved_profile.document_sha256` | `target_contract`, `authority_binding` | equal |
| `predicted_refusal_position` (4) | **absent from the package** | **not observable** |
| `predicted_refusing_check` (`_entry_refusal`) | **absent from the package** | **not observable** |

**Result: no "different" row on any field the package carries.** So D32-11's stop is not expected to fire. This is a
reading by an agent; the builder's own test must re-derive it and the packet must never carry a verdict.
**Gap (R-3):** two registered fields per control cannot be marked equal or different from the package. Mark them
with a third value (e.g. `NOT_OBSERVABLE_IN_PACKAGE`), count them, and never show them as matches. D32-10 as
worded ("each marked equal or different") has no third value; this is an interpretation question the developer
should see (lowest-cost: put it in the R-1 ruling message).
"Not predicted" section: the five evidence records, the 12-request count, absent ruled paths, and the fact that no
control cites any evidence record (`evidence_citations` is empty in all 21) [MEASURED].

### 2c. Pure derivations for D32-09 [VERIFIED + MEASURED + INFERRED]
- **Request ledger by stage (3+4+5).** The retained records carry **no stage field**; stage is derived. URL kinds in
  order: R C T | C T B B | R C T B B (repository, commit, tree, blob). Pinned rule: first `repository` read starts
  the target-resolution stage (3 reads: repository, commit, tree); the second `repository` read starts the
  platform stage; everything between is the repository-provider stage. Result 3/4/5, matching the Phase 31 reading
  [MEASURED]. This is an *inference rule over order*; label it as derived, pin the figures by test, and cite the
  Phase 31 ledger (`31-RED-OBSERVATIONS.md` § 31-06 follow-up) as the earlier reading. All 12: GET, status 200,
  error None [MEASURED].
- **Evidence records.** Read `package.json["evidence_records"]`: five ids including `EV-1003`
  (`LIVE_GITHUB_WORKFLOW_BLOB_READ`, `.github/workflows/deploy.yml`), `content_sha256` `d5ad20064cdb...f2520`
  [MEASURED]. `deploy.yml` is read by the platform provider for EMS-CTRL-042 (`_is_workflow_blob_path`, D30-04),
  not by the repository provider [VERIFIED per Phase 31 ledger].
- **Ruled paths without a record vs the tree.** The tree listing is `RESP-0003.body` (identical bytes in
  RESP-0005 and RESP-0010): 488 entries, `truncated` False [MEASURED]. Ruled paths (Q6, `REPOSITORY_ACQUISITION_PATHS`):
  README.md and `.github/workflows/ci.yml` listed and recorded (EV-0002, EV-0001); `SECURITY.md` and `CODEOWNERS` have
  no record and are **not listed** in the tree (also `.github/CODEOWNERS`, `docs/CODEOWNERS`, `docs/SECURITY.md`,
  `.github/SECURITY.md` not listed) [MEASURED]. Under `.github` the listing has exactly `.github/workflows`,
  `.github/workflows/README.md`, `ci.yml`, `deploy.yml` [MEASURED].
- **Reading the listing without emitting body content:** parse `RESP-0003.body` as JSON in memory, take the `path`
  values of the `tree` array, emit only booleans per ruled path plus the entry count and `truncated`. Never write
  any other body-derived value. The builder must also assert the three tree bodies share one sha256.
- The three observations are the only package-derived items whose derivation needs the retained tree; where the
  package is absent the committed packet cannot be rebuilt (D32-07's named skip).

### 2d. Disclosure sources (pinned, cited list; D32-12 and fixed disclosures)
| Disclosure | Authoritative statement |
|------------|-------------------------|
| W1 | `.planning/v4.0-MILESTONE-AUDIT.md:31`; v4.1 start ruling Q1 (`.planning/v4.1-MILESTONE-START-RULINGS.md:40-54`); `docs/demo1b/DEMO_1B_W1_DIAGNOSIS.md`; observed outcome 21 UNSUPPORTED / `NO_CONTROL_RESOLVED` |
| W2 | audit line 32 (replay looser than PACKAGE-03's three-pointer rule); **repeats if R-1 selects the four-pointer rule** |
| W3 / W4 / W5 | audit lines 33 / 34 / 35, verbatim |
| Four seamless classes | start ruling Q2 (`...START-RULINGS.md:56-67`; selected "Leave UNSUPPORTED, disclosed (Recommended)"); service, organizational, application, EMS classes; run acquires only `EMS_REPOSITORY_EVIDENCE`/`EMS_PLATFORM_EVIDENCE` (`ACQUIRED_EVIDENCE_SOURCE_CLASSES`) |
| Absent per-control pass criterion | start ruling Q6 text (`:143-153`) and Phase 28 CRITERION ruling "Only as a request to EMS" (`28-CHECKPOINT-W1-GATE.md:62-74`) |
| Workflow-file wording (D32-12) | `31-RED-OBSERVATIONS.md:1313-1337`; ruling "the wording doesn't matter to my Go ruling, record that", commit `1e53ee1c3b`; stated limit: covers only that gap, "not an acceptance of the run's result" |
| One copy, private content (D32-04) | CONTEXT D32-04; `.gitignore:12`; `STATE.md` |
| A green replay / exit 0 is not acceptance | prediction `reading_rule`; charter acceptance criterion |
| Charter acceptance criterion (for the ACCOUNTED/TRACEABLE limbs) | `.planning/v4.0-MILESTONE-START-RULINGS.md` line 39: "...an independently selected external codebase can be assessed end-to-end with every control in the declared assessment scope accounted for and every machine conclusion traceable to authoritative EMS semantics and retained evidence." |

Packet text for disclosures lives in the pinned list (JSON strings), not freely authored per run. `evidence_citations`
empty for all 21 is a fact the packet may state as a count; it must not interpret it (that is the TRACEABLE
limb's question for the developer).

### 2e. Closed-schema and render conventions [VERIFIED]
- Demo1b schemas live in `schemas/` and are loaded by `demo1b_contracts` with an explicit `registry=` (the `$ref`
  vacuity trap). The new schemas need no `$ref`, so plain `Draft202012Validator(schema)` is safe; keep them
  `$ref`-free.
- `additionalProperties:false` at every object level is asserted by walking the schema
  (`test_every_object_schema_declares_additional_properties_false`) and by injecting an undeclared key at every
  dict node of a valid document (`test_every_object_level_rejects_an_undeclared_key`); each constraint has a paired
  "load-bearing" leg that deletes the constraint from an in-memory schema copy and observes the mutation accepted
  [VERIFIED: tests/test_demo1b_live_assessment_package_schema.py:1-40,587-620]. Copy the shape; do not import the
  private helpers (an import adds a sibling-helper pin).
- `test_no_demo1b_schema_id_names_result_or_evidence` documents the DEMO-0 item-11 hazard: a `schemas/` schema whose
  `$id` contains "result" or "evidence" joins DEMO-0 spec item 11 (set of exactly three declared paths). Keep
  `$id`s free of both words even for schemas placed under `docs/demo1b/` (cheap and future-proof).
- DEMO-1A has **no JSON schema file** for `DEMO_1A_CERTIFICATION.json`: it is validated by hand-written test code;
  `.md` equivalence is `render_certification_markdown(record)` compared with `read_text` of the committed `.md`
  (decoded text, not bytes, so CRLF settings do not matter), plus a "fires on an edit" control
  (`test_demo1a_certification.py:803-855`). The packet here additionally gets a real closed schema (D32-06).

### 2f. Existing no-score check (D32-08 extends, does not duplicate) [VERIFIED]
`tests/test_demo1a_certification.py::test_the_certification_carries_no_aggregate_score` (line 782) walks every
JSON key against `_SCORE_WORD_RE = (?i)score|grade|rating|percent` (line 188) and asserts no `%` in the JSON or the
`.md`. It covers keys and `%` only. D32-08's three parts add: schema property names (including the words
`compliant`, `compliance`, `pass rate`, `certified`); a counted-exception sweep of every JSON string and every
`.md` line; and a numeric-field allowlist. Re-declare the regex locally (importing it from a `test_demo1a_*` file
adds a pinned sibling import and couples to a certified-adjacent file). Note the packet needs the phrase "not a
compliance claim", so `compliance` appears by design: that is the pinned, counted exception D32-08 anticipates.
Numeric fields to allow, by name: the six `per_state_counts`, `control_count`, request counts per stage and total,
`evidence_record_count`, `retained_artifact_count`, tree entry count, byte counts if included, the 21-row
comparison tallies. Everything else numeric (`score`, `rate`) is refused.

## Q3. Acceptance gate and record (D32-13..16)

### 3a. The pattern in full [VERIFIED]
- Skeleton record `31-CHECKPOINT-GO-NO-GO-GATE.md`: explanatory preamble, then one `## <ID> — <title>` section per
  item with `**Presented in:**`, `**Question as asked:**`, `**Options offered, in order:**`, `### Developer Ruling`
  (`NOT YET RULED` sentinel until ruled, then `**Option selected (verbatim):** "<label>"`, `**Free-text notes
  (verbatim):** none`, `**Provenance:** Asked by the orchestrator's own AskUserQuestion in the main session on
  <date>; not relayed through any subagent.`). Committed alone, before any tracking write. A free-text answer is
  recorded as option `Other` with the text in the notes.
- Packet `31-GO-NO-GO-PACKET.md`: header ("Prepared by an agent. It rules on nothing."), already-ruled list,
  evidence sections, `## Questions as they will be asked` with `### <ID>` + `**Header:**` (<= 12 chars), then one
  section per item, then `## After the ruling`.
- Constants live **in the test file** (`ITEM_IDS`, `ITEM_HEADERS`, `ITEM_TITLES`, `QUESTIONS`, `OFFERED_OPTIONS`, the
  per-option descriptions), pinned by the planner so nothing is reworded at ask time; there is no separate
  constants module.
- Test families in `tests/test_demo1b_go_no_go_gate_record.py` (19 tests): names-each-item-once-in-order; exactly one
  ruling section per item; every ruling section unruled or carrying verbatim provenance; shape check fires on
  malformed ruled variants (in memory); parser reads exactly the unruled items; asked items record the pinned
  question and options; asked-item check fires on altered question/label/unoffered selection/bare Other; no
  recommendation in any label/description/question; headers <= 12 chars; record states it is never
  auto-approvable; packet opens "prepared by an agent, ruling on nothing"; packet presents every item verbatim;
  fidelity check fires on a dropped/altered row; required-statement checks; plus a pin tying a code line to the
  ruled value. It reuses nine helpers imported unchanged from `test_demo1a_certification_gate_record`.

### 3b. How to avoid tests that fail by construction once ruled
The Phase 31 file holds over unruled **and** ruled records because every expectation is computed from the record's
own parsed state: e.g. `expected = {f"RULING_SECTION_NOT_YET_RULED: {i+1}" for i, item in enumerate(ITEM_IDS) if
selections.get(item) is None}` [VERIFIED: lines 604-636]; `_asked_item_problems` "holds vacuously on the unasked
skeleton"; the ruling-shape tests state they hold "unchanged once the orchestrator writes the rulings". Rules for
this phase: (1) never hard-code a count of unruled items or assert the sentinel is present; (2) build ruled variants
in memory (`_ruled_variant`-style) and discard them; (3) a test that depends on the *content* of a ruling (the
ACCEPTANCE selection) must derive its expectation from `ruled_selection(text)`, and must also hold when the item
is unruled; (4) the JSON acceptance record tests must hold when the file is **absent** (the legal state between the
ruling commit and the record commit) and when present; add each such test in the commit that creates what it reads.
Phase 23's profile-ruling lesson (two pre-ruling tests failing by construction; repair the tests, never the record)
is the same hazard.

### 3c. Making "never accepted without the verbatim ruling" structural (D32-13/15)
Recommended closed record `docs/demo1b/DEMO_1_ACCEPTANCE_RECORD.json` (name is discretion), schema beside it:
```
record_kind (const), schema_version, package{sha256 (const 7b236e26...48e7), run_directory},
consumption_record{path, commit a0117dfbeb... (full 40-hex, resolved by the executor)},
packet{path, sha256}, replay_record{path, sha256},
checkpoint{path, ruling_commit (40-hex)},
items[ {item_id in {ACCOUNTED,TRACEABLE,ACCEPTANCE}, option_selected_verbatim (string), free_text_notes_verbatim,
        state in {MEETS, DOES_NOT_MEET, NOT_RULED, OTHER_CONDITION}, provenance (string, pinned pattern)} x3 ],
acceptance_state in {ACCEPTED, NOT_ACCEPTED, NOT_RULED, OTHER_UNRESOLVED}
```
Schema `if acceptance_state == ACCEPTED then` the ACCEPTANCE item must have `state == MEETS`,
`option_selected_verbatim == "Meets"`, a non-empty provenance matching the AskUserQuestion pattern, and
`checkpoint.ruling_commit` present; `NOT_ACCEPTED` requires `DOES_NOT_MEET`; `NOT_RULED` requires `NOT_RULED`
(which is also the representation when the developer picks "Not ruling now", and is the only state that keeps the
phase open together with an unresolved Other). `additionalProperties:false` at every level; the offered labels are
an enum. The three-valued limb items carry no field that feeds `acceptance_state`.

Tests (names are proposals):
- `test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone`: exhaustive product of limb states
  {Meets, Does not meet, Not ruling now, Other, unruled}^2 x ACCEPTANCE states; the derived state never changes with
  the limbs; plus a **mutant derivation** that reads the limbs and a control proving the test fails on it.
- `test_an_accepted_record_without_the_verbatim_ruling_is_refused` and siblings: remove the verbatim option,
  remove provenance, remove `ruling_commit`, change the selection to a label not offered, mark ACCEPTED while
  ACCEPTANCE is `Does not meet`/`Not ruling now`/unruled, mark ACCEPTED with a limb `Does not meet` only if the
  developer rules that coupling out (the ruling says it is never inferred, so the schema must **not** couple
  them either way) -- each refused; each constraint has a load-bearing leg (delete it from the schema copy, see the
  bad record accepted).
- Cross-binding (after the ruling): the record's verbatim selections equal `ruled_selection(checkpoint_md)`; the
  record's `ruling_commit` is a commit whose first-parent change set is exactly the checkpoint file and whose blob
  contains those selections; `package.sha256` equals the pinned authorized digest; packet and replay-record digests
  equal the committed files' sha256. Use `hayes_verify.demo1a_git_reader` (no `subprocess` import in a demo1b-surface
  file) [ASSUMED: its public API supports blob-at-commit and first-parent changed paths; the executor must confirm
  or use the pattern `test_demo1a_certification.py::_git_blob`].
- Before the gate (unruled record, no JSON): the structural tests run over in-memory records and the
  committed skeleton; `test_no_accepted_record_exists_without_a_ruling` asserts that **if** any committed record
  of this `record_kind` exists it validates and cross-binds, and **if** none exists the checkpoint has not recorded
  an ACCEPTANCE selection of `Meets` yet (both conditions derived from parsed state).

### 3d. Gate mechanics (D32-13..16, CLAUDE.md § Human checkpoints)
Three independent `AskUserQuestion` calls (ACCOUNTED, TRACEABLE, ACCEPTANCE), each Meets / Does not meet / Not
ruling now with no preference; `Other` records free text verbatim. The executor prepares an unruled checkpoint
skeleton and a review packet and **halts**; it never calls AskUserQuestion and never writes the record's ruling
fields. The orchestrator asks, records verbatim, commits the checkpoint alone with an explicit path; only then is the
JSON record written (its `ruling_commit` is the checkpoint commit) and committed; then tracking by hand. If
ACCEPTANCE is "Not ruling now" or an unresolved Other the phase stays open (D32-16); the JSON record then states
`NOT_RULED`/`OTHER_UNRESOLVED` faithfully.

## Q4. Governance tripwires, with the pinned figure as it stands now

| # | Tripwire | Test (file::name) | Pinned figure now | Effect on this phase / mitigation |
|---|----------|-------------------|-------------------|-----------------------------------|
| 1 | SEC-23-01 outside-glob count and name set | `tests/test_demo1a_profile_boundaries.py::test_the_module_scope_figures_are_the_measured_set` (line 1048) | `len(outside) == 44`; `new_since_phase_23` = the 9 names `demo1b_contracts`, `demo1b_github_transport`, `demo1b_live_target_resolution`, `demo1b_live_repository_evidence_provider`, `demo1b_live_platform_evidence_provider`, `demo1b_retained_response_writer`, `demo1b_retained_response_replay_provider`, `demo1b_evidence_acquisition`, `demo1b_run`; `len(outside - new) == 35` | **No new `src/hayes_verify` module** => stays 44. A new module needs a developer pre-registration (D30-06/D31-03 pattern) and edits this test (R-2). |
| 2 | Routing exemptions | `::test_the_outside_glob_routing_exemptions_are_the_measured_set` (line 1039) | exactly 9, `_OUTSIDE_GLOB_ROUTING_EXEMPTIONS` unedited | no src module => untouched |
| 3 | demo1b network-import gate (D30-07) | `tests/test_demo1b_phase30_governance.py::test_demo1b_network_capable_imports_are_confined` | exactly one sanctioned offender (`demo1b_github_transport.py`: `urllib`); applies to every `src/hayes_verify/demo1b_*.py`, `tests/test_demo1b_*.py`, `tests/demo1b_*.py` | new demo1b-named test/helper files must import none of `subprocess socket http urllib requests httpx ftplib telnetlib smtplib asyncio importlib` |
| 4 | Per-module import allowlist, env/print ban (D30-11 era) | `::test_every_phase_30_module_imports_only_its_pinned_allowlist`, `::test_no_demo1b_module_reads_the_environment_logs_or_prints` | 8 landed modules + `demo1b_run.py` (the sole environ/print/os carve-out) | only for src modules; moot if no src module |
| 5 | Every demo1b test file names the netblock flag | `::test_every_demo1b_test_file_names_the_netblock_flag` | docstring line starting `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock` | each new `test_demo1b_*.py` docstring needs that line |
| 6 | Test-helper imports pinned | `::test_the_test_helper_imports_are_pinned` | `_SANCTIONED_TEST_HELPER_IMPORTS` has 19 entries (lines 241-275); `surface == set(dict)` | each new `test_demo1b_*.py` **and** `tests/demo1b_*.py` file needs a dict entry with its exact bare-name sibling imports, added in the same commit (additive, as 31-04 did). Pre-register the keys in the plan. |
| 7 | Reach sweep over **every** `tests/**/*.py` | `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (rules (a)-(x), plus `_indirect_reach_problems`, `_binding_reach_problems`) | needles `DEMO1B-`+`CONSUMPTION`, `v4.1-MILESTONE-`+`AUDIT`, `hayes_verify.`+`demo1b_run` (a non-docstring string constant may not contain them contiguously); real-path attributes `CONSUMPTION_RECORD_PATH`, `V41_CLOSE_MARKER_PATH`, `V41_ARCHIVED_CLOSE_MARKER_PATH`, `RUN_DIRECTORY` may not be call arguments or method receivers; no name imported from the run module; `main` only called inside a function taking the run-paths fixture | A replay/acceptance test must: build the sealed path from literals; build the consumption-record path string from fragments; use `from hayes_verify import demo1b_run` then only `build_run_inputs`/`assess`/constants as comparison operands; never call `main`. Run this test against each draft early. |
| 8 | Line-length gate | `tests/test_lint_line_length_regression.py::test_no_tracked_python_file_carries_an_over_length_line` and `::test_the_irreducible_line_exemptions_are_still_load_bearing` | ruff `line-length = 100`, `extend-select = ["E501"]`; `_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16` exact lines; `_PINNED_ENFORCED_BY_EXEMPT_COUNT = 9`; no tab or wide character in swept files | **Never write a physical line > 100 columns in any tracked `.py`**, including unsplittable string literals (ruff-clean but they change the pinned carve-out set and go red only in the full suite). A 64-hex digest literal on its own line with <= 8 columns of indent fits. Run this test after lint. |
| 9 | Credential sweep | `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository` | surface = `git ls-files` union `--others --exclude-standard`; `_PINNED_UNREADABLE_PATHS` = nine `.vs/` files; patterns: 5 GitHub token prefixes with `{36,}` payload, PEM header+footer | new tracked/untracked-not-ignored files are swept; digest-only records are safe; `.pytest-temp` and `evidence/` are ignored and outside it. A non-ignored in-repo basetemp would trip it (never pass `--basetemp`; guard denies it). |
| 10 | `evidence/` tree digest | `tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root` (7 cases) | `_AUTHORIZED_EVIDENCE_STATE_SHA256 = bf72b537aab0b8733ffd8c24765dd49ef3c725a35ed2925048e13af5edde25a7`, package `7b236e26...48e7` | read only; any write under `evidence/` is red |
| 11 | Certified DEMO-1A files (25 digested paths) | `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` | `EXPECTED_GROUP_PATHS`: 7 contracts (6 `schemas/demo1a_*.schema.json` + `src/hayes_verify/demo1a_contracts.py`), 1 approved profile (`docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json`), 6 fixture-scenario files, 4 golden `package.json`, 3 replay-proof files (`src/hayes_verify/demo1a_run_entrypoint.py`, `tests/test_demo1a_certification_replay.py`, `tests/test_demo1a_golden_package_sweep_coverage.py`), 4 debt-register sources | read only; also create nothing under `schemas/demo1a_*`, `tests/fixtures/demo1a/`, `docs/demo1a/` (derived group patterns) |
| 12 | demo1b schema set | `tests/test_demo1b_contracts.py::test_the_demo1b_schema_names_are_exactly_the_demo1b_files_on_disk`; `tests/test_demo1b_review_gate_record.py` frozen-schema pins | on-disk `schemas/demo1b_*.schema.json` == `CONTRACT_SCHEMA_NAMES` (2) | place new schemas under `docs/demo1b/` |
| 13 | DEMO-0 discovery tokens | `tests/test_demo0_component_discovery.py` (17 declared components) via `src/hayes_verify/demo0_component_discovery.py:190-440` | source token `applicability_state` anywhere in `src/hayes_verify` (spec item 3); filename `*live_evaluat*` / content token `live_evaluat` in any src `.py` and `evaluator` in `aa4_*.py` (item 9); top-level definitions `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence` (items 2, 4, 6); `schemas/` or `contracts/schemas/` `$id` containing `result` or `evidence` (item 11, set of exactly 3); `record_kind == AUTHORIZATION_OF_RECORD` (item 14) | tests-only design leaves `src/` untouched. Keep `$id`s and any new JSON `record_kind` free of those. After any new file, run every `tests/test_demo0_*.py`, **one process at a time, backgrounded** (they are slow; memory notes a gap-matrix whole-repo walk failure from a stray junction in `.pytest-temp`). |
| 14 | Phase 28 transport-path window | `tests/test_demo1a_phase28_governance.py` (`TRANSPORT_LIVE_PATH_PATTERNS`, lines 3265-3282) | window is `PHASE_TWENTY_EIGHT_BASE_COMMIT..PHASE_TWENTY_EIGHT_CLOSE_COMMIT`, bounded | later commits cannot enter it by construction |
| 15 | `.gitignore` | pinned DEMO-1A reconciliation population path | any edit fails the reconciliation pin (project memory) | never edit it |
| 16 | Prediction file | `tests/test_demo1a_phase28_governance.py` (sha `33228caa...3704`, `PREDICTION_JSON_PATH`) | digest-pinned, "never edited" | read only |

### Current known-failure set of the full suite (for the phase-end pre-registration) [VERIFIED: 31-RED-OBSERVATIONS.md:1750-1779]
Last completed full suite, at `ed253cf6c5`: `9 failed, 4869 passed, 1 skipped in 6303.37s (1:45:03)`, 4,879
collected. The nine, verbatim:
```
tests/test_demo1a_certification_gate_record.py::test_the_replay_output_reproduces_all_three_goldens_and_matches_its_digest
tests/test_demo1a_certification_replay.py::test_each_golden_replays_through_the_entry_point_and_reproduces
tests/test_demo1a_certification_replay.py::test_main_exits_non_zero_under_a_shadowed_hayes_verify
tests/test_demo1a_readonly_proof.py::test_the_origin_main_ref_and_its_newest_reflog_entry_are_still_the_pinned_fetch
tests/test_demo1a_readonly_proof.py::test_the_layers_hold_together_and_cover_what_they_claim
tests/test_demo1a_readonly_proof.py::test_no_reflog_identity_enters_the_record
tests/test_demo1a_reconciliation.py::test_the_committed_record_equals_a_fresh_build
tests/test_governance_coverage_phase_fourteen_checkpoint.py::test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries
tests/test_governance_gate_mutation_kills.py::test_the_mutation_harness_is_not_vacuous_and_restores_every_module
```
The first three are the DEMO-1A certification tests red by ruling (DI-31-SUITE-01) while `evidence/` exists; the
other six are DI-26-01, DI-26-02 and DI-28-SUITE-01's four (empty `origin/main` reflog). Because four of the nine
fail for reflog reasons and one is a population-style comparison, **a new file cannot be shown innocent of those
tests by their result** -- the expected phase-end line is `9 failed, <4869 + new tests> passed, 1 skipped`
(3 skipped if run on a tree without `evidence/`), with the same nine ids and no `test_demo0_runtime_gap_matrix*`
failure. Pre-register it before the run; run the suite once, backgrounded, quoting a 1-8 h range.

## Common Pitfalls

### Pitfall 1: a green replay read as acceptance
**What goes wrong:** exit 0, byte-identical replay and a sealed package are read as success; they are not (the
prediction itself says so: 21/21 UNSUPPORTED is the predicted outcome).
**How to avoid:** the packet and `.md` carry a pinned statement; the gate's ACCEPTANCE item is separate and
unconditional; a test that no derivation of `acceptance_state` reads replay or comparison fields.

### Pitfall 2: injecting HEAD silently
**What goes wrong:** patching `resolve_head_commit` to the sealed value makes `hayes_commit` match, and the record
says "byte-identical" with no hint that two time readings and one HEAD identity were supplied rather than
reproduced.
**How to avoid:** the record's `injected_inputs` field, the packet disclosure, and the R-1 ruling text name it.

### Pitfall 3: the reach sweep
**What goes wrong:** `demo1b_run.RUN_DIRECTORY` passed to `RetainedResponseReplay(root=...)` or to `Path.is_dir()`
fails `test_no_test_writes_the_real_consumption_record` -- in the full suite or when that file runs.
**How to avoid:** literals + comparison operand (Q4 row 7).

### Pitfall 4: record-pin tests before the record exists
**What goes wrong:** a test reading `docs/demo1b/DEMO_1B_CERTIFYING_REPLAY.json` fails until it is committed, or
passes vacuously if it skips on absence.
**How to avoid:** add those tests in the commit that adds the record; keep always-on tests independent of it.

### Pitfall 5: body-byte sweep false positives
**What goes wrong:** the retained bodies embed their own request `url` strings; a packet carrying full URLs shares
long substrings with them, so a naive shingle sweep flags legitimate identifiers.
**How to avoid:** the packet carries no URL strings (artifact id, URL *kind*, status, byte count, body sha256);
every free-text packet field is a pinned disclosure string or pattern-constrained; the sweep uses a window longer
than the longest permitted identifier and is calibrated against the real package when present; the planted-slice
control always runs.

### Pitfall 6: skip inside a loop, or a skip that hides a regression
**What goes wrong:** `pytest.skip` aborts the whole test (CR-06) and a present-but-wrong directory could be skipped.
**How to avoid:** Pattern 2; first statement only; predicate unit-tested; AST pin.

### Pitfall 7: workflow and process hazards from project memory
Background every pytest run over ~1 minute (the replay mechanism test alone took 30.6 s; DEMO-0 files and the
suite are far longer), one pytest process at a time, never pipe a gate's exit code through `tail`, check the full
porcelain count (265) after every executor, forbid `.gitignore` edits and any `git checkout --`/`reset` in
executor prompts and name the hand-revert path, scope code review with explicit files, and hand-write tracking
files (the guard denies the helpers; ROADMAP/STATE edits can stale earlier verification digests, disclose never
recompute).

## Code Examples

### The two-reading clock and the sealed inputs (sketch; instants read from the sealed package, never typed)
```python
def two_reading_clock(started: str, finished: str):
    readings = iter((started, finished))
    return lambda: next(readings)            # run_live_assessment calls the clock exactly twice
```
`started` cross-checked against the committed consumption record's `started_at_utc`; `finished` from
`package["run_manifest"]["finished_at_utc"]`.

### HEAD injection (only if R-1 selects the injected-strict rule)
```python
monkeypatch.setattr(
    demo1a_git_reader, "resolve_head_commit", lambda *, repository_root: SEALED_HAYES_COMMIT
)
```
`SEALED_HAYES_COMMIT` is read from the package, and the test asserts it is an ancestor of the current HEAD only
through a name the reach sweep allows (the executor confirms the API).

### Comparison row (builder), three states
```python
def row_state(predicted, observed, *, observable: bool) -> str:
    if not observable:
        return "NOT_OBSERVABLE_IN_PACKAGE"
    return "EQUAL" if predicted == observed else "DIFFERENT"
```
The builder raises (and the phase stops, D32-11) if any row is `DIFFERENT` and the packet does not carry a recorded
presentation ruling.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| DEMO-1A replay under a widened four-pointer allowlist (W2) | strict identity with disclosed injection, or the same allowlist, by developer ruling | this phase (R-1) | decides whether W2 repeats |
| Gate records `.md` only | `.md` + closed JSON acceptance record (D32-15) | this phase | adds a schema-level refusal of "accepted without ruling" |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | Strict byte identity of `package.json` holds once the two instants and the HEAD identity are injected (not run over the real package, by rule) | Q1c | If false, a second differing field exists and R-1 widens; the certifying replay will show it |
| A2 | Patching `demo1a_git_reader.resolve_head_commit` also feeds the profile gate consistently (gate then sees `016d0e73d8`) | Q1c | Gate refusal or a differing profile load; the replay exits non-zero |
| A3 | `demo1a_git_reader` exposes read-only blob-at-commit / changed-paths functions usable from a demo1b-surface test without importing `subprocess` | Q3c | Cross-binding tests need another route (`test_demo1a_certification.py::_git_blob` pattern) |
| A4 | Stage assignment 3/4/5 by URL-kind order is the intended Phase 31 reading and generalizes only to this run | Q2c | The builder is run-specific; do not present it as a general classifier |
| A5 | The 32-12 ruling commit `1e53ee1c3b` resolves to `1e53ee1c3bc50bf31d068c367f5132058fc09bd4` and `a0117dfbeb` to `a0117dfbeb998b9ab98c88c49b53ba5a0414d120` | Q2d, Q3c | Wrong pin in a record; both resolved by `git log -1 --format=%H` this session [MEASURED] |
| A6 | A tests-resident builder satisfies D32-07's "pure builder" intent | Q4 row 1 | If the developer wants a shipped module, R-2 applies |
| A7 | The `.md`-vs-JSON "says nothing the JSON does not" test can be a one-renderer equality test | Q2e | Weaker than line-level provenance; acceptable by DEMO-1A precedent |

## Open Questions (RESOLVED) (developer-ruling triggers, in priority order)

1. **R-1 (replay identity rule) -- blocks recording the certifying replay; ask before planning is finalised.** RESOLVED: D32-19, "Strict, with disclosed injection" (developer ruling 2026-10-02, commit 87956e8308).
   What we know: strict equality of `package.json` needs sealed instants and a sealed HEAD injected; `hayes_commit`
   is outside PACKAGE-03's three pointers; DEMO-1A used four pointers and the audit logged that as W2.
   What is unclear: which rule the developer wants "byte-identical" to mean. Options for the orchestrator to put:
   (a) strict equality with disclosed injection of clock and HEAD (D32-03's literal wording; discloses that the
   inputs are supplied); (b) the DEMO-1A four-pointer allowlist (repeats W2; adds a field relative to PACKAGE-03);
   (c) both measurements reported separately (two replays, no judgement). Recommendation: put (a)/(b)/(c) to the
   developer with no preference, because CONTEXT says an agent may not settle it.
2. **R-3 (not-observable fields).** RESOLVED: D32-18 (third status, `NOT_CARRIED_BY_THE_PACKAGE`), D32-20 (`run.exit_code`) and D32-21 (mapped rows), developer rulings 2026-10-02. Two registered per-control fields have no package counterpart. Decide whether
   a third marking is acceptable under D32-10; include in the R-1 message.
3. **R-2 (new `src` module).** RESOLVED: not taken; the design is tests-resident (plans 32-01..32-09 create no `src/hayes_verify` module). Only if the planner rejects the tests-resident design. Needs a pre-registration
   ruling (SEC-23-01 44 -> 45, five governance edits). Not recommended.
4. **R-4 (re-measure divergence).** RESOLVED: a D32-11 stop in plan 32-05 Task 1, before any packet is written. If the builder's own comparison shows any `DIFFERENT` row (none by this
   reading), stop and show rows as measured.
5. **R-5 (non-strict byte identity of the retained set).** RESOLVED: a D32-19 stop in plans 32-01 Task 2 and 32-02 Task 1, before any record is written. If the certifying replay shows any retained `.json` or
   `.body` byte difference, it is a ruling trigger, not a reason to narrow D32-03.
6. **R-6 (the acceptance gate itself).** RESOLVED: the blocking checkpoint of plan 32-08; the ruling itself stays the developer's. Blocking; three independent items; never auto-approved.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | none (never bare `python`) |
| pytest / jsonschema | tests, schemas | yes | 8.4.2 / 4.26.0 | none |
| sealed package dir | replay, rebuild tests | yes, 25 files, one copy | sha256 `7b236e26...48e7` | skip with the named reason (D32-01/07) |
| `../ems` checkout at the pinned commit | replay (applicability) | yes (mechanism test passed, 30.6 s) | pin `62a8955dc28d9458cd1167fad314926e057c31fc` | none; the guard denies any command touching `../ems`, so only pytest processes read it |
| git (read) | HEAD read, profile gate, EMS blobs | yes | -- | none |
| Network | nothing | forbidden; netblock plugin `tests/aa4_suite_netblock.py` | -- | -- |

Missing with no fallback: none. The sealed package is a single point of failure by design (D32-04).

## Validation Architecture

Nyquist validation is enabled (`workflow.nyquist_validation` absent in `.planning/config.json` => on).

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 |
| Config file | `pyproject.toml` (`testpaths=["tests"]`, `addopts="--basetemp=.pytest-temp"`) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo1b_<file>.py` (one file, one process) |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q --tb=short -p tests.aa4_suite_netblock` (background only; 1-8 h; never piped) |

### Phase Requirements -> Test Map (proposed names; the planner finalises)
| Req | Behavior | Test type | Automated command | File exists? |
|-----|----------|-----------|-------------------|-------------|
| ACCEPT-01 | mechanism over synthetic corpus incl. retained-set byte compare, injected clock+HEAD | integration | `... tests/test_demo1b_live_package_replay.py::test_the_replay_reproduces_a_synthetic_run_byte_for_byte` | Wave 0 |
| ACCEPT-01 | real package replays; strict identity of package + 12 `.json` + 12 `.body`; 12 consumed; netblock on | integration (skips if absent) | `... ::test_the_live_package_replays_from_its_retained_responses` | Wave 0 |
| ACCEPT-01 | skip only when run dir absent; present-but-wrong fails | unit | `... ::test_the_skip_is_reachable_only_when_the_run_directory_is_absent` (+ `..._a_present_but_wrong_run_directory_fails`) | Wave 0 |
| ACCEPT-01 | output outside repo and `evidence/`, removed afterwards | unit | `... ::test_the_replay_output_root_is_outside_the_repository_and_leaves_nothing_behind` | Wave 0 |
| ACCEPT-01 | record is digest-only, closed, pinned to printed digests | unit | `... ::test_the_replay_record_is_digest_only_and_pinned_to_the_printed_output` | added with the record |
| ACCEPT-02 | packet validates against the closed schema; undeclared key refused at every level; load-bearing legs | unit | `tests/test_demo1b_acceptance_packet.py::test_every_object_level_rejects_an_undeclared_key` | Wave 0 |
| ACCEPT-02 | builder rebuild == committed packet (skips if absent); digest pin | integration | `... ::test_the_committed_packet_equals_a_rebuild_from_the_sealed_package` | Wave 0 |
| ACCEPT-02 | comparison rows: one per control x registered field, three states, no summary; "not predicted" separate | unit | `... ::test_the_comparison_covers_every_registered_field_and_has_no_summary` | Wave 0 |
| ACCEPT-02 | 3/4/5 ledger, five records incl. EV-1003, tree-listing absence figures | unit | `... ::test_the_three_run_observations_are_rederived_from_the_package` | Wave 0 |
| ACCEPT-02 | no body bytes in packet (real bodies when present; planted control always) | unit | `... ::test_the_packet_carries_no_retained_body_bytes` | Wave 0 |
| ACCEPT-02 | no-score/no-compliance: schema keys, all text with counted exceptions, numeric allowlist | unit | `... ::test_the_packet_carries_no_score_and_no_compliance_claim` (3 tests) | Wave 0 |
| ACCEPT-02 | `.md` equals the one renderer's output; fires on an edit | unit | `... ::test_the_markdown_view_is_generated_from_the_packet` | Wave 0 |
| ACCEPT-02 | disclosure list complete and each citation resolves (W1, W2-W5, four classes, pass criterion, workflow wording with `1e53ee1c3b`) | unit | `... ::test_every_required_disclosure_is_present_and_cited` | Wave 0 |
| ACCEPT-03 | gate record shape holds over unruled and ruled; asked items match constants; no preference; headers <= 12; never auto-approvable; packet fidelity | unit | `tests/test_demo1b_acceptance_gate_record.py::test_checkpoint_*` (Phase 31 family) | Wave 0 |
| ACCEPT-03 | acceptance record closed schema; accepted-without-ruling refused (negative controls + load-bearing legs) | unit | `... ::test_an_accepted_record_without_the_verbatim_ruling_is_refused` | Wave 0 |
| ACCEPT-03 | acceptance never derived from the limbs, replay or comparison; mutant caught | unit | `... ::test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone` | Wave 0 |
| ACCEPT-03 | record cross-binds to checkpoint, packet, replay record, consumption record, package digest (after the gate) | integration | `... ::test_the_acceptance_record_binds_to_the_ruling_when_present` | Wave 0 (holds when absent) |

### Sampling Rate
- **Per task commit:** the one new test file plus `tests/test_demo1b_phase30_governance.py`,
  `tests/test_demo1b_consumption_record.py`, and `tests/test_lint_line_length_regression.py` (one at a time).
- **Per wave merge:** add `tests/test_demo1a_profile_boundaries.py`, `tests/test_aa4_run_record_sink.py`,
  `tests/test_aa4_suite_credential_sweep.py`, `tests/test_demo1a_certification.py`, and every
  `tests/test_demo0_*.py` (backgrounded, sequential).
- **Phase gate:** full suite once, backgrounded, against the pre-registered `9 failed ... 1 skipped` line;
  then `/gsd-verify-work`. Remember: the verifier probes values, not missing fields; never let it settle a
  refusal-path question.

### Wave 0 Gaps
- [ ] `tests/test_demo1b_live_package_replay.py`, `tests/test_demo1b_acceptance_packet.py`,
  `tests/test_demo1b_acceptance_gate_record.py`, `tests/demo1b_acceptance_builder.py` (all four on the demo1b
  surface: netblock docstring line, no network-capable import, entries in `_SANCTIONED_TEST_HELPER_IMPORTS`).
- [ ] Additive edit to `tests/test_demo1b_phase30_governance.py::_SANCTIONED_TEST_HELPER_IMPORTS` (one entry per new
  file, exact sibling imports), in the same commit as each file.
- [ ] `docs/demo1b/` closed schemas (`$id`s free of "result"/"evidence"), packet, `.md`, replay record.
- [ ] Gate constants (`ITEM_IDS = ("ACCOUNTED","TRACEABLE","ACCEPTANCE")`, headers <= 12 characters, titles,
  questions, `OFFERED_OPTIONS` = Meets / Does not meet / Not ruling now for each, descriptions with no preference).
- Framework install: none.

## Security Domain

`security_enforcement` is absent => enabled.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no (no credential in this phase; no GitHub App use) | -- |
| V3 Session Management | no | -- |
| V4 Access Control | yes (who may rule; who may start runs) | human checkpoint only; no agent ruling; consumption record + close marker already refuse a second start |
| V5 Input Validation | yes | closed JSON schemas (`additionalProperties:false`); replay provider digest/URL/contiguity refusals |
| V6 Cryptography | yes (digests) | `hashlib.sha256` only; never hand-roll |
| V8 Data Protection | yes (private RiskMVP content) | digest-only records; one gitignored copy; OS-temp replay output removed; no tracked file under `evidence/` |

### Known Threat Patterns for this stack
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| private content committed or left on disk | Information disclosure | schema-constrained digest-only records + body-byte sweep + OS-temp removal assertion |
| tampered retained body accepted | Tampering | replay provider `RetainedArtifactTampered` (digest check), tested in `test_demo1b_retained_response_replay_provider.py` |
| forged or inferred ruling | Repudiation / Spoofing | orchestrator-only verbatim record with provenance line; shape tests; cannot prove authenticity (stated) |
| write under `evidence/` | Tampering | existing digest-pinned `test_sink_refuses_paths_outside_its_root` |
| second run | Elevation of privilege | existing consumption-record refusal + reach sweep |

## Threat-model input (CLAUDE.md § Threat models: every `mitigate` row names a check)

Threat ids are proposals (`T-32-NN`); "Created by" must be a task in the same plan. Dispositions assume the planner
writes the check named; any row the planner does not back with a named, created check must be `accept` with
rationale.

| Threat | STRIDE | Disposition | Enforcing check (kind) |
|--------|--------|-------------|------------------------|
| T-32-01 green replay / exit 0 read as acceptance | Spoofing | mitigate | `test_the_packet_states_a_green_replay_is_not_acceptance` (pinned statement present in JSON and `.md`) + `test_the_acceptance_state_is_a_function_of_the_acceptance_item_alone` (derivation reads only ACCEPTANCE; mutant caught) |
| T-32-02 package recorded accepted without the verbatim ruling | Repudiation | mitigate | schema `if/then` + `test_an_accepted_record_without_the_verbatim_ruling_is_refused` and its load-bearing legs (schema-constraint kind); human checkpoint for the ruling itself |
| T-32-03 private retained content committed | Information disclosure | mitigate | `test_the_packet_carries_no_retained_body_bytes` (real-bodies sweep when present, planted-slice control always), `test_the_replay_record_is_digest_only` (closed schema, hex digests only), existing `tests/test_aa4_run_record_sink.py` digest pin and `.gitignore:12`; and the unchanged credential sweep |
| T-32-04 a skip read as a pass | Spoofing | mitigate | `test_the_skip_is_reachable_only_when_the_run_directory_is_absent`, `test_a_present_but_wrong_run_directory_fails`, AST pin that `pytest.skip` is only predicate-guarded; the replay record states the measured commit so "not performed here" is visible |
| T-32-05 a divergence explained away | Repudiation | mitigate | `test_the_comparison_covers_every_registered_field_and_has_no_summary`; schema refuses a packet with a `DIFFERENT` row lacking a recorded presentation ruling; D32-11 stop (human) |
| T-32-06 agent-authored or relayed ruling | Spoofing | mitigate (human checkpoint) | `test_checkpoint_every_ruling_section_is_unruled_or_carries_verbatim_provenance`, `test_checkpoint_record_states_it_is_never_auto_approvable`; the blocking checkpoint itself (CLAUDE.md § Human checkpoints); authenticity is not testable and the record says so |
| T-32-07 a write under `evidence/` | Tampering | mitigate | existing `tests/test_aa4_run_record_sink.py::test_sink_refuses_paths_outside_its_root` (digest pin) + new `test_the_replay_output_root_is_outside_the_repository_and_leaves_nothing_behind` + AST test that the replay module opens no path under the sealed dir for writing |
| T-32-08 a second run / invoking the run entry | Elevation of privilege | mitigate | existing `tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record` (sweep over every new test file; `main` never called) + `test_the_replay_driver_never_references_the_run_entry_main` |
| T-32-09 a stale or substituted package replayed | Tampering | mitigate | record pins sealed sha256 equal to the authorized constant; present-but-wrong directory fails; replay provider digest checks |
| T-32-10 score / compliance claim in the packet | Spoofing | mitigate | the three D32-08 tests (schema-key walk, string/`.md` sweep with counted exceptions, numeric-field allowlist) with planted-violation controls |
| T-32-11 replayed private output left in the tree | Information disclosure | mitigate | OS-temp output + post-exit existence assertion (same test as T-32-07) |
| T-32-12 gate-record tests failing by construction after the ruling | Denial of service (of the gate) | mitigate | state-derived expectations; ruled and unruled in-memory variants (`test_checkpoint_record_shape_holds_for_unruled_and_ruled_variants`) |
| T-32-13 a certified DEMO-1A file edited | Tampering | mitigate | existing `tests/test_demo1a_certification.py::test_every_digest_matches_the_committed_blob_at_head` |
| T-32-14 token or key material in a new file | Information disclosure | mitigate | existing credential sweep (new files are swept) |
| T-32-15 injected clock/HEAD overstating reproduction | Spoofing | mitigate | record `injected_inputs` field + disclosure pinned by `test_every_required_disclosure_is_present_and_cited`; the R-1 ruling text cited verbatim |
| T-32-16 sealed package lost | Denial of service | accept | one copy by D32-04; the digest record survives; disclosed in the packet |

## Proposed plan and wave breakdown

Sequencing rules: only one pytest process at a time; the three new test files touch one shared pin file
(`test_demo1b_phase30_governance.py`), so edits to it are serialized (one plan owns it per wave); nothing here
runs a second run or touches the network.

| Wave | Plan | Content | Depends on | Stop |
|------|------|---------|-----------|------|
| pre | decision | Orchestrator asks **R-1 (+R-3)** with no preference (AskUserQuestion, verbatim record); only then is the replay record's `identity_rule` known | -- | **developer ruling stop** |
| 1 | 32-01 | Replay driver + always-on mechanism tests over the synthetic corpus (clock + HEAD injection, retained-set byte compare, skip predicate and AST pin, OS-temp/leave-nothing-behind, reach-sweep-clean, governance pin entry); no real-package access required to be green | R-1 | -- |
| 1 | 32-02 | Packet schema(s), pure builder, renderer, no-score three-part check, comparison rows, body-byte sweep with planted control, disclosure list; developed over synthetic fixtures **and** the real package read-only | -- (parallel with 32-01 except the governance pin file: sequence or give one plan ownership) | -- |
| 2 | 32-03 | Certifying replay: orchestrator runs the named test under the netblock (D31-05 precedent), executor commits the digest-only record **together with** its pinning tests; verify nothing left in OS temp or `.pytest-temp`, porcelain 265, `evidence/` state digest unchanged | 32-01, R-1 | R-5 if any byte differs |
| 2 | 32-04 | Build and commit the packet (+ `.md` + digest pin) from package + prediction + consumption + replay record; re-measure the comparison; rebuild test | 32-02, 32-03 | **R-4 stop** if any row is `DIFFERENT` |
| 3 | 32-05 | Gate machinery: constants, unruled checkpoint skeleton, review packet (presents material, no preference, no conclusion), acceptance-record schema and structural tests, all holding over unruled and ruled | 32-04 | -- |
| review | 32-R | Code review scoped by explicit `--files`, then fix rounds; re-run the reach, line-length, governance and DEMO-0 files; expect mutation-kill review of any gate that "turns red" only via ImportError | 32-05 | usual triggers (D32-17) |
| gate | 32-06 | **Blocking checkpoint**: orchestrator asks ACCOUNTED, TRACEABLE, ACCEPTANCE (three calls), records verbatim, commits the checkpoint alone; then writes and commits the JSON acceptance record; tracking by hand | 32-05 | **developer ruling stop (blocking, never auto)** |
| close | 32-07 | Full suite once (backgrounded) vs the pre-registered line; verifier; security audit; close by hand if ACCEPTANCE is `Meets`/`Does not meet` (D32-16) | 32-06 | none |

Plans are TBD by the planner; this is a dependency skeleton. Wave 2 (32-03) needs the package on disk; the
developer's machine is the only place it can run.

## Sources

### Primary (HIGH confidence; read in source this session)
- `src/hayes_verify/demo1b_run.py`, `demo1b_evidence_acquisition.py`, `demo1b_retained_response_writer.py`,
  `demo1b_retained_response_replay_provider.py`, `demo1a_run_entrypoint.py` (volatile pointers),
  `demo0_component_discovery.py`, `demo1b_contracts.py`
- `tests/test_demo1b_live_assessment_run.py`, `test_demo1b_retained_response_replay_provider.py`,
  `test_demo1b_go_no_go_gate_record.py`, `test_demo1b_phase30_governance.py`, `test_demo1b_consumption_record.py`,
  `test_demo1a_profile_boundaries.py`, `test_demo1a_certification.py`, `test_demo1a_certification_replay.py`,
  `test_demo1a_golden_package_sweep_coverage.py`, `test_aa4_run_record_sink.py`, `test_aa4_suite_credential_sweep.py`,
  `test_lint_line_length_regression.py`, `test_demo1b_live_assessment_package_schema.py`,
  `test_demo1a_phase28_governance.py`
- `docs/demo1b/DEMO_1B_W1_PREDICTION.json`, `docs/demo1a/DEMO_1A_CERTIFICATION.json`,
  `docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json`
- `.planning/v4.0-MILESTONE-AUDIT.md`, `.planning/v4.0-MILESTONE-START-RULINGS.md`,
  `.planning/v4.1-MILESTONE-START-RULINGS.md`, `.planning/v4.1-DEMO1B-CONSUMPTION.json`,
  `.planning/phases/31-*/31-CHECKPOINT-GO-NO-GO-GATE.md`, `31-GO-NO-GO-PACKET.md`, `31-RED-OBSERVATIONS.md`,
  `.planning/phases/28-*/28-CHECKPOINT-W1-GATE.md`
### Measured (read-only scripts, no replay, no write)
- Real `package.json` and `retained_responses/` shape, counts, digests, tree-listing path membership, comparison
  to the prediction; `git log` over `src/ schemas/ tests/fixtures/demo1b docs/demo1a/...PROFILE.json` since
  `016d0e73d8` (empty); one pytest run of the mechanism test (1 passed, 30.57 s).
### Tertiary
- None. No web research was needed; no external library is introduced.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- no new packages; versions read from the venv.
- Architecture / replay identity: MEDIUM -- every claim is source-verified, but the real replay is deliberately
  unrun; the strict-identity conclusion under injection is an inference (A1, A2).
- Comparison result: HIGH for the fields the package carries (measured), with two registered fields not
  observable.
- Pitfalls and tripwires: HIGH -- each cites a test name and a current figure.

**Research date:** 2026-10-02
**Valid until:** the next commit that touches `src/hayes_verify/demo1b_*`, the governance pin files, or the
package; otherwise 30 days. Re-measure the pinned figures (44, 9, 19, 16, nine failures) at plan time.
</content>
