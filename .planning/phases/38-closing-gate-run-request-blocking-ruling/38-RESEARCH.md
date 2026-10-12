# Phase 38: Closing Gate -- Run Request & Blocking Ruling - Research

**Researched:** 2026-10-11
**Domain:** governance records built by code (tests-side builders), a blocking human checkpoint, one RED-first fix to a tests-side builder
**Confidence:** HIGH (every finding below was read from, or measured in, the repository at HEAD `54680dd1cd`; no web source was used or needed, D38-10)

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions
D38-01..D38-17 in `38-CONTEXT.md` are locked and are not repeated here in full. The ones this research leans on:

- **D38-01/02** two candidate runs (A: as things stand, expected 21 of 21 `EMS_NOT_APPLICABLE_RULE_ABSENT`, live_reachable 0 of 21; B: conditional on an EMS answer to W1, outcome stated as unknown with the reason, fixture_evaluable 16 shown separately and labelled as resting on the test-only seam, never a live prediction or upper bound). Side by side, same fields, no recommendation.
- **D38-03** both pre-registrations cited by path + full sha256 + figure, with the Phase 37 observed figure beside them; a fidelity test reads all three from the source records.
- **D38-04** an opening plan fixes G3 / CR37-W7 (`tests/demo3_fixture_run_comparison_builder.py`) RED-first and additively; `FIXTURE_RUN_COMPARISON.json` (and `.md`) rebuild to identical bytes, figure stays 0; changed bytes or a forced change to an existing assertion is a developer stop. Request and packet are built only after this plan.
- **D38-05/06/07/08** target tuple `https://github.com/oscarmackjr-twg/RiskMVP` at `42aa362c76980a934fbaa470e603b48c7ef4b0b7` as a proposal copied from committed records only, staleness stated, no agent looks it up; owner approval is a fresh statement at the gate (v4.1 approval consumed); full profile (21 controls), all six classes, four supplied-artifact classes (030, 052, 062, 075) listed as needing a developer-supplied artifact with the synthetic-placeholder limitation beside them.
- **D38-09..12** List A (built: the GET paths the certified transport allows) and List B (not built: further sources, as source codes derived from the design record's slot `source` values, paths not asserted); `GITHUB_GRAPHQL_PULL_REQUESTS` a named exception (needs a method the transport refuses; not a gate item); enumeration lives inside one request record built by code with a closed schema and a rendered `.md`.
- **D38-13/14** gate items: REQUEST, OWNER, TARGET, SHA, SCOPE, W1 and five carried items (3600 s re-sharding threshold; reuse of `OUTPUT_UNDER_PROTECTED_TREE`; 37-07 stdout CRLF; the eight 37-REVIEW Warnings; the `5436f413a3` test-file repair), each independent, each offering `Not ruling now`, carried items each marked not a run precondition.
- **D38-15** honest close: unruled items stay NOT YET RULED; no run, no CLAUDE.md edit, no allowlist change follows from any answer.
- **D38-16** the packet quotes, with no agent assessment: G2/CR37-W2, G5, G7/CR37-W3, CR37G-W1 and the 11 known failures at `abbba1edb9`.
- **D38-17** unattended to the gate; standing stops: the GATE-02 checkpoint, changed bytes of `FIXTURE_RUN_COMPARISON.json`, a forced change to an existing assertion, an edit to a pinned or certified file, any Critical review finding.
- Fixed before discussion: the ruling is only a decision whether to request a new authorization; GATE-02 is never auto-approved and never answered or recorded by agent text; gate protocol of Phases 27/34/36 (packet by code, skeleton NOT YET ASKED / NOT YET RULED, orchestrator-only AskUserQuestion, R holds only the record, K before R, ruling record built by code and bound to R); every item independent and offers `Not ruling now`; an `Other` answer is recorded verbatim and the item stays not ruled unless it is a free-text item; no recommendation labels; JSON + closed schema + rendered `.md` under `docs/demo3/` with a rebuild test; layering additive (certified demo1a/demo1b code, schemas and records, the approved profile, both pre-registrations, the design and criteria ruling records, `.gitignore`, `pyproject.toml`, any `conftest.py` byte-unchanged); no dependency, no network-capable import, no allowlist growth; two counts, never the bare word "supported"; Hayes never sets or assumes an EMS value.

### Claude's Discretion
File, module, schema, record and test names; the request's record kind and constant spellings; item ids and order; whether the draft amendment is one text with a run slot bound mechanically to the REQUEST ruling or one text per candidate run; how the "draft is not applied to CLAUDE.md" check is made (a named test with a negative control that survives unrelated append-only edits); how new test time is placed across the three shards; the call grouping of the gate items and the pinned labels.

### Deferred Ideas (OUT OF SCOPE)
Concrete endpoint paths and methods for List B and the allowlist growth they need; whether a future run may use the GraphQL read (POST); a live entry for the `demo3_*` layer; the unenforced cross-phase guarantees not shown in the packet (G4, G6, I2, I4, F10, F12); fixing G2, G5, G7; applying an adopted amendment to CLAUDE.md (next milestone's opening, append-only).
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| GATE-01 | A prepared run-authorization request and a draft Scope amendment name the target, every endpoint and evidence class a live run could reach, and the pre-registered live-reachable count, and state that no run is authorized by them | Sections "Allowlist route", "Request record", "Measured values", "Draft not applied", "Field caps" |
| GATE-02 | A blocking human checkpoint, never auto-approved and never answered by agent text, records the developer's ruling verbatim, committed alone, with a structural test binding any record built from it to its ruling commit | Sections "Gate pattern", "Gate items and call grouping", "Threat inputs" |
</phase_requirements>

## Summary

Everything this phase needs already exists in the repository as a pattern; the work is copying it into a new sibling and not breaking pins. There is **no developer stop** among the ten questions. The one open technical question has an additive answer: the transport's allowlist can be read by `ast`, without importing the module, and neither of the two sweeps ever walks a `tests/demo3_*` file anyway. The D38-04 fix is a four-line change to `observed_reason` whose effect on the committed bytes is provably nil (21 of 21 golden results give an identical answer under the old and new rule, measured). All four digests and all slot, class and comparison figures re-measured identical to the orchestrator's pre-registration in 38-CONTEXT. There is no mismatch.

Five things the planner would not guess from the context file alone: (1) the transport's path allowlist is **pinned to `oscarmackjr-twg/RiskMVP`** (owner and name are inside the regexes), so a TARGET answer naming any other repository cannot be served by List A and the request must say so; (2) the existing checkpoint grammar **cannot record a free-text answer that contains a double quote** and treats `Other` as "not ruled", so Phase 38 (which has several free-text items) needs its own grammar decision before the gate, and Phase 27 shows a "type it via Other" label returning with no typed value; (3) the Phase 37 file-hygiene discovery globs (`docs/demo3/FIXTURE_RUN_*`, `tests/demo3_fixture_run_*.py`, `tests/test_demo3_fixture_run_*.py`) will fail `FILE_LIST_DIFFERS` if any new Phase 38 file matches them; (4) the 37-REVIEW "eight Warnings carried" item (D38-14 #4) includes CR37-W7, which Phase 38's opening plan closes, so the item's wording must be reconciled; (5) CR37-W7's own recommended fix is the exact rule below.

**Primary recommendation:** Build in this order: (38-01) the D38-04 RED-first fix in a **new** test file; (38-02) the request builder with an AST-read allowlist and a fidelity/rebuild test set; (38-03) a new sibling gate module `tests/demo3_run_request_gate.py` (packet, draft amendment, skeleton, parser) copying the hardened Phase 36 parser, ending in the K commit; (38-04) the pre-gate confirmation plus the `checkpoint:human-verify gate="blocking"` task (`autonomous: false`); (38-05, only if R exists) the ruling-record builder, record and R-binding tests; (38-06) close. Place all new test modules in shard 2.

## Architectural Responsibility Map

This phase has no browser, server or database tier. It is a tests-and-documents layer over committed records.

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Reading the transport allowlist | `tests/demo3_*` builder (AST over source text) | -- | Importing `src/hayes_verify/demo1b_github_transport.py` would load `urllib`; REQUIREMENTS line 29 says no network-capable import in v5.0 |
| Run request record, schema, `.md` | `tests/demo3_*` builder writing under `docs/demo3/` | -- | Same layer as `tests/demo3_w1_builder.py`; no `src` module needed (avoids SEC-23-01) |
| Packet, draft amendment, skeleton checkpoint | `tests/demo3_*` gate module, committed under `.planning/phases/38-*/` | -- | Same layer as `tests/demo3_design_gate.py` |
| Asking the items | The orchestrator's own `AskUserQuestion` | -- | CLAUDE.md § Human checkpoints; never an executor, never agent text |
| Binding a record to R | `tests/demo3_*` ruling builder using `hayes_verify.demo1a_git_reader` (local git read) | -- | Existing precedent in `tests/demo3_ruling_builder.py` |
| Fixing the live_reachable rule | `tests/demo3_fixture_run_comparison_builder.py` | new test module | Tests-side only; no `src` edit |

## Standard Stack

No new package. `[VERIFIED: codebase]` Python 3.12.10 (`./.venv/Scripts/python.exe`), pytest 8.4.2, jsonschema 4.26.0 are installed and already used by every sibling record.

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| pytest | 8.4.2 | tests, run as `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <file>` | `[VERIFIED: .planning/config.json test_command]`; the `-p tests.aa4_suite_netblock` plugin blocks sockets at run time |
| jsonschema (Draft202012Validator) | 4.26.0 | closed schemas for the request and ruling records | used by `demo3_w1_builder`, `demo3_ruling_builder`, the comparison builder |
| `ast` (stdlib) | 3.12 | read the transport allowlist from source text | additive; adds no import to the closure |

### Package Legitimacy Audit
No external package is installed or recommended by this phase. Nothing to run slopcheck on.

**Packages removed due to slopcheck [SLOP] verdict:** none (no packages)
**Packages flagged as suspicious [SUS]:** none

## Architecture Patterns

### System Architecture Diagram

```
 committed records (byte-unchanged)                         transport source TEXT (never imported)
 EXPECTED_COUNTS.json  EXPECTED_COUNTS_POST_CRITERIA.json   src/hayes_verify/demo1b_github_transport.py
 FIXTURE_RUN_COMPARISON.json  PER_CONTROL_DESIGN_RECORD.json          |  ast.parse -> ALLOWED_HTTP_METHODS,
 FIXTURE_RUN_PACKAGE.json  ..._TEST_ONLY_ARTIFACT.json                |  RULED_URL_PATTERNS (JoinedStr templates)
 W1_..._REQUEST.json   v4.1-DEMO1B-CONSUMPTION.json                   |
 37-REVIEW*.md 37-10-SUMMARY.md 37-EXECUTION-RULINGS.md 37-SUITE-RUN.md
            |                                                         |
            v                                                         v
   [38-01] fix observed_reason (RED first) -> comparison bytes unchanged (rebuild tests)
            |
            v
   [38-02] tests/demo3_run_request_builder.py --build--> docs/demo3/RUN_AUTHORIZATION_REQUEST.json
            |   (closed schema, .md renderer, List A / List B, Run A | Run B,     .schema.json  .md
            |    draft amendment text as const strings, NO_RUN_AUTHORIZED consts)
            v
   [38-03] tests/demo3_run_request_gate.py --render--> 38-REVIEW-PACKET.md  (no agent conclusion)
            |                                      --> 38-CHECKPOINT-RUN-REQUEST-GATE.md (skeleton, all NOT YET ASKED/RULED)
            |   last commit of 38-03 = K   (reviewed pathspec PS frozen)
            v
   [38-04 task 1] pre-gate confirmation (state NOT_PERFORMED, no tracking write since K, no ruling record on disk)
            v
   [38-04 task 2] BLOCKING checkpoint -- orchestrator only: AskUserQuestion x3 calls -> writes record verbatim
            |   git add -- <record>   => R (one file)      "not performed" if nothing asked
            v
   [38-05] ruling-record builder -- reads checkpoint blob AT R -> docs/demo3/RUN_REQUEST_RULING_RECORD.json (+schema, .md)
            |   (refuses an unperformed checkpoint; record bound to R by test)       -- only if R exists
            v
   [38-06] close: hygiene sweep over PHASE_38_FILES, shard manifest, by-hand REQUIREMENTS ticks
```

### Recommended Project Structure
```
tests/
  demo3_run_request_builder.py       # not a test file: request record, schema, renderer, AST allowlist reader
  demo3_run_request_gate.py          # not a test file: packet renderer, draft amendment, skeleton, parser (sibling of demo3_criteria_gate.py)
  demo3_run_request_ruling_builder.py# not a test file: ruling record builder (sibling of demo3_ruling_builder.py), written pre-gate, run post-R
  test_demo3_live_reachable_rule.py  # 38-01 (NEW file; not a test_demo3_fixture_run_* name)
  test_demo3_run_request.py          # request tests
  test_demo3_run_request_gate.py     # packet/skeleton/question tests
  test_demo3_run_request_ruling_record.py  # post-R
  test_demo3_run_request_hygiene.py  # PHASE_38_FILES sweep
docs/demo3/RUN_AUTHORIZATION_REQUEST.{json,md,schema.json}
docs/demo3/RUN_REQUEST_RULING_RECORD.{json,schema.json}   # post-R only
.planning/phases/38-.../38-REVIEW-PACKET.md  38-CHECKPOINT-RUN-REQUEST-GATE.md
```
Names must not match the Phase 37 discovery globs (see Pitfall 3). `RUN_AUTHORIZATION_REQUEST` and `demo3_run_request_*` do not.

### Pattern 1: Reading the transport allowlist without importing it (Question 1)

**Verdict: an additive route exists. No sweep is loosened. Not a developer stop.** `[VERIFIED: measured, see commands]`

**How the two sweeps decide** (read from source):
- `test_suite_wide_network_capable_imports_are_confined` (`tests/test_aa4_suite_offline.py:559`) derives its surface with `_derive_aa4_suite_surface()`: it `rglob`s `src/hayes_verify` and `tests` but keeps only a file whose **name starts with `aa4_` or `test_aa4_`** or that sits under `tests/fixtures/aa4_*/` (`_is_aa4_suite_member`). Per file it uses `ast` (`_import_targets`: `Import`, `ImportFrom`, plus `import_module`/`__import__` calls) with a sanctioned-sibling fixpoint, and requires the offender map to equal `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` exactly (20 entries). A `tests/demo3_*` or `tests/test_demo3_*` file is **never walked**.
- The D35-15 sweep (`test_every_demo2_and_demo3_module_closure_is_network_free`, `tests/test_demo2_layer_confinement.py:90`) uses the launcher's `import_closure` (resolved first-party closure, aliased and function-local imports, dynamic `__import__`/`import_module`/`eval`/`exec` call sites) over `src/hayes_verify/demo2_*.py` and `demo3_*.py` **only**. It does not walk `tests/`.
- Precedent: `tests/demo1b_acceptance_builder.py` and `tests/demo1b_recorded_github.py` already `from hayes_verify import demo1b_github_transport as transport`, and neither sweep sees them. So an import *would* pass both named sweeps today. It is still the wrong route: REQUIREMENTS.md line 29 reads "no allowlist growth and no network-capable import in v5.0", and `tests/test_demo3_w1_request.py::test_the_request_builder_imports_no_network_capable_module` is the Phase 34 precedent for pinning a builder's closure clean. A builder that imports the transport carries `urllib` in its closure.

**Shape of the allowlist in source** (`demo1b_github_transport.py`, LF-only, sha256 `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0`, 19523 bytes):
- `API_HOST`, `API_BASE_URL`, `REPOSITORY_OWNER`, `REPOSITORY_NAME` are `AnnAssign` of a string `Constant` -> `ast.literal_eval` works.
- `ALLOWED_HTTP_METHODS: Final[frozenset[str]] = frozenset({"GET"})` is a **`Call`**, so `ast.literal_eval` on the node **fails**; take `node.value.args[0]` (a `Set`) and `literal_eval` that -> `{'GET'}`.
- `RULED_URL_PATTERNS` is a `Tuple` of four `re.compile(rf"...")` calls whose argument is an **f-string (`JoinedStr`)** referencing module names `_API_BASE` (= `re.escape(API_BASE_URL)`), `_OWNER_REPO` (= `re.escape(owner) + "/" + re.escape(name)`) and `_SHA_PATTERN` (= `"[0-9a-f]{40}"`). `ast.literal_eval` does **not** suffice. Flatten each `JoinedStr` by concatenating `Constant` parts and replacing each `FormattedValue(Name)` with a placeholder from a pinned map, and **raise on any other node or name** (fail closed).

Measured result of that extraction (run 2026-10-11):
```
methods: {'GET'}    host: api.github.com    base: https://api.github.com
<api_base>/repos/<owner>/<repo>
<api_base>/repos/<owner>/<repo>/commits/<40-hex sha>
<api_base>/repos/<owner>/<repo>/git/trees/<40-hex sha>\?recursive=1
<api_base>/repos/<owner>/<repo>/git/blobs/<40-hex sha>
```
So List A = repository, commit, recursive tree, blob (matches D38-09), all `GET`, host `api.github.com`, scheme https. The four checks are in `_REQUEST_CHECKS` (`TRANSPORT_METHOD_REFUSED`, `_SCHEME_`, `_HOST_`, `_PATH_REFUSED`).

```python
# Source: measured prototype, 2026-10-11 (adapt names; keep it import-free)
import ast
PLACEHOLDERS = {"_API_BASE": "<api_base>", "_OWNER_REPO": "<owner>/<repo>", "_SHA_PATTERN": "<40-hex sha>"}

def read_allowlist(source_text: str) -> dict:
    named = {}
    for n in ast.parse(source_text).body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            t = n.targets[0] if isinstance(n, ast.Assign) else n.target
            if isinstance(t, ast.Name):
                named[t.id] = n.value
    methods = ast.literal_eval(named["ALLOWED_HTTP_METHODS"].args[0])      # Call(frozenset, [Set])
    templates = []
    for call in named["RULED_URL_PATTERNS"].elts:                          # Tuple of re.compile(rf"...")
        out = ""
        for part in call.args[0].values:                                   # JoinedStr
            out += part.value if isinstance(part, ast.Constant) else PLACEHOLDERS[part.value.id]  # KeyError = fail closed
        templates.append(out)
    return {"methods": sorted(methods), "host": ast.literal_eval(named["API_HOST"]), "templates": templates}
```

**Required companion tests** (none exists yet; the plan must create them): (a) the new builder files import no network-capable module, using the same `import_closure`/`_network_import_problems` style as `test_the_request_builder_imports_no_network_capable_module`, with a planted `import urllib.request` control; (b) the builder's output is derived from the file's text -- a planted source with a fifth pattern or `POST` changes the extraction (proves it reads the source, not a copy); (c) the request record carries the transport file's `path` and `sha256`, so a changed allowlist breaks the rebuild test; (d) no Phase 38 file contains the string `demo1b_github_transport` as an import (text check). The fidelity test for List A must **not** import the transport either; compare the AST extraction with an independent textual check of the four pattern lines.

### Pattern 2: The gate (Question 3)

Shape of the earlier gates, read from source:
- **`tests/demo3_design_gate.py` (Phase 34, 788 lines)**: module constants `ITEM_IDS`, `ASK_CALLS` (tuple of tuples, each <= 4), `ITEM_HEADERS` (<= 12 chars, asserted), `ITEM_TITLES`, `QUESTIONS` (dict, each ends `QUESTION_TAIL`: " No option carries a preference. To state a condition, choose Other and type it; it is recorded verbatim, and the fork stays not ruled."), `OFFERED_OPTIONS` (item -> tuple of labels, last always `NOT_RULING_NOW = "Not ruling now"`), `OPTION_DESCRIPTIONS`, `LABEL_TO_FORK_VALUE`. Functions: `render_review_packet(...)`, `render_checkpoint_skeleton()`, parser (`asked_question`, `offered_labels`, `ruled_selection`, `free_text_notes`, `asked_item_problems`, `checkpoint_state` -> `NOT_PERFORMED` / `PERFORMED`), `ruled_variant(text, selections, notes)` (in-memory ruled copy, never written), `agent_authored_checkpoint_text`, `checkpoint_header`, `scannable_text`, `packet_problems`, `PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN`, `write_lf`. It imports `NOT_YET_RULED_SENTINEL` and `RULING_SECTION_HEADING_PATTERN` from `hayes_verify.demo1a_profile_consumption_gate`.
- **`tests/demo3_criteria_gate.py` (Phase 36, 1617 lines)** is the hardened descendant: it has its own copy of the parser (lines 1314-1615) with `_heading_problem`, `_ruling_body_problem`, `_misplaced_ruling_problems`, `_is_ruling_line` (a ruling label with any prefix, any case, is a ruling line), and the "notes beside a selection other than Other" refusal; it uses `from demo3_design_gate import ... as g34` only for `PREFERENCE_RE`, `AGENT_CONCLUSION_PATTERN`, and `DESIGN_RECORD_*`. 25 items in 7 calls: `(0:4, 4:8, 8:12, 12:16, then 4, 4, 1)`.
- **How the skeleton says NOT YET ASKED / NOT YET RULED**: per item a `## <ID> — <title>` heading, `**Presented in:** 3x-REVIEW-PACKET.md § <ID>`, `**Question as asked:** NOT YET ASKED`, `**Options offered, in order:** NOT YET ASKED`, `### Developer Ruling`, then `NOT_YET_RULED_SENTINEL`. A header block states the record is unruled on purpose, that only the orchestrator writes a ruling and only verbatim, "Committed alone, before any tracking write.", "A partial ruling closes only what it covers.", "Never auto-approvable." (naming `workflow.auto_advance`, `workflow._auto_chain_active`, `workflow.human_verify_mode`, and the standing unattended ruling). `test_checkpoint_record_states_it_is_never_auto_approvable` pins ten of those phrases in the header.
- **How `OFFERED_OPTIONS` labels are pinned**: `test_questions_are_pinned_neutral_and_within_tool_limits` holds a hand-typed `EXPECTED_QUESTIONS/HEADERS/TITLES/OPTIONS` copy in the test file and asserts the module equals it character for character, no `(Recommended)`, `PREFERENCE_RE` finds nothing, header <= 12, three labels with the last `Not ruling now`, every call <= 4 items, the calls partition `ITEM_IDS`. `test_the_packet_shows_the_questions_exactly_as_they_will_be_asked` checks the packet's "Questions as they will be asked" section against the same copy. `asked_item_problems` then compares a recorded question/options to `QUESTIONS`/`OFFERED_OPTIONS` at record time, so the orchestrator cannot reword at ask time.
- **K and R**: K = the last commit of the plan that builds the packet and the skeleton (its ledger commit; SHA recorded in that plan's SUMMARY, e.g. 36-18 `K3 = 1e27cfa3ee…`). `PS` = the reviewed pathspec (`src tests docs/demo3 <packet> <record>`). The gate plan's pre-gate task proves: K is an ancestor of HEAD; `T=$(git log -1 --format=%H -- .planning/STATE.md .planning/ROADMAP.md .planning/REQUIREMENTS.md)` and `git rev-list --count "$K..$T"` prints `0` (fallback `git log --format=%H "$K..$T" | wc -l`); `git diff --quiet "$K" HEAD -- $PS` exits 0; no ruling record file on disk. R = the one commit made with `git add -- <the checkpoint record>`; `git show --name-status --format= HEAD` must list exactly that file. **Ancestry check: the guard denies `git merge-base` (matches `merge\b`); use `git rev-list HEAD | grep -cx <K>`** (the older 34-06 text still says `merge-base`; do not copy it). Tests use the pure-Python `hayes_verify.demo1a_git_reader.is_ancestor`, which needs no git verb.
- **How the ruling record is bound to R and cannot exist without it** (`test_demo3_criteria_ruling_record.py::test_criteria_record_binds_to_the_ruling_commit`, mirrored in `test_demo3_design_ruling_record.py`): ruling commit is an ancestor of HEAD (`reader.is_ancestor`); it has exactly one parent; `reader.diff_tree_blobs(parent, ruling)` sorted equals `[CHECKPOINT_RELATIVE_PATH]`; the checkpoint blob's sha256 at R equals the record's `sha256_at_ruling_commit` and equals the checkpoint file at HEAD; the committed record bytes equal `canonical_text(build_from_commits(ruling_commit=..., packet_commit=...))`; a drifted digest changes the bytes. "Cannot exist without it" is carried by the builder: `build_ruling_record` raises `CheckpointNotPerformedError` when `checkpoint_state == NOT_PERFORMED` and `CheckpointMalformedError` on `asked_item_problems`; `build_from_commits` reads only blobs at the two named commits. Tests: `test_the_ruling_builder_refuses_an_unperformed_checkpoint`, `test_the_criteria_record_is_judged_against_the_checkpoint_at_head`, `test_notes_beside_an_offered_selection_are_refused`, `test_every_object_level_rejects_an_undeclared_key`, `test_the_criteria_schema_rejects_an_incoherent_item` (ten incoherent mutants).
- **What `tests/test_demo3_pregate_refusals.py` is**: despite the name it is the Phase 36 *gap-closure* file (one test per reviewed defect PG-CR-xx/PG-WR-xx in collectors/evaluators). Only two of its tests concern the gate grammar: `test_a_ruled_but_unparseable_body_is_reported_never_read_as_unruled` (line 973), `test_free_text_notes_cannot_displace_or_erase_a_selection` (1001) and `test_a_ruling_line_outside_its_ruling_body_is_reported` (1641). The gate-protocol refusal analogs are the ruling-record tests above. Do not model Phase 38 refusal tests on the file's name.

**Reusable as-is vs needs a new sibling.**
- Reusable by import: `hayes_verify.demo1a_profile_consumption_gate` (`NOT_YET_RULED_SENTINEL`, `RULING_SECTION_HEADING_PATTERN`, `ruling_record_problems`, `blob_at_commit`); `demo1a_git_reader` (`is_ancestor`, `read_commit`, `diff_tree_blobs`, `read_blob_bytes`, `resolve_head_commit`); `demo3_schema_checks` (`canonical_text`, `cap_problems`, `open_object_problems`, `dict_node_paths`, `inject_at`, `STRUCTURAL_PATTERN`); `demo3_design_gate.PREFERENCE_RE` and `AGENT_CONCLUSION_PATTERN` (as `demo3_criteria_gate` does); `demo3_fixture_run_hygiene.hygiene_problems`.
- Hard-wired and **must be a new sibling** (importing them would read the wrong `ITEM_IDS/QUESTIONS/OFFERED_OPTIONS/CHECKPOINT_PATH`): the whole parser and renderer of both gates, and `demo3_ruling_builder` (`g.ITEM_IDS`, `d.FORK_IDS`, `d.ADMITTED_VALUES`, `g.CHECKPOINT_RELATIVE_PATH`). Copy the **Phase 36 version** of the parser, not Phase 34's: it holds the CR36-W1/PG3-IN-01 fixes (misplaced ruling lines, notes-beside-selection refusal). Do not edit any of these files; they are not digest-pinned, but the convention and D38-17 forbid it, and `test_demo3_design_ruling_record.py:285` / `test_demo3_w1_request.py:248` read `demo3_ruling_builder.py` and `demo3_w1_builder.py` source.
- Digest-pinned records (byte-unchanged): `PER_CONTROL_DESIGN_RECORD.json` (275c8f5c…), both pre-registrations, `DESIGN_RULING_RECORD.json`, `CRITERIA_RULING_RECORD.json`, the two goldens, `FIXTURE_RUN_COMPARISON.*`, `W1_NOT_APPLICABLE_RULE_REQUEST.*`, `FIELD_LENGTH_MEASUREMENT.json`; `ORCHESTRATOR_PINS` (demo1a/demo1b evidence-acquisition orchestrators, normalised sha256).

**Plan sequencing taken from Phase 34** (read from 34-06-PLAN): the plan that holds the checkpoint is `autonomous: false`; Task 1 is a pre-gate confirmation (state NOT_PERFORMED, K ancestry, `K..T` count 0, pathspec diff clean, ruling record `test -e` -> `EXIT=1`); Task 2 is `checkpoint:human-verify gate="blocking"` whose executor behaviour is only "return `## CHECKPOINT REACHED`". The orchestrator then prints the questions from code, tells the developer the structure first, asks each call, writes each answer, checks CR byte count 0, commits the record alone, and only then writes tracking by hand. The ruling record is built by the **next** plan from the blob at R and only if R exists; if the developer rules nothing, the record stays unruled and the ruling-record builder refuses.

### Pattern 3: Closed-schema request record (Question 4)

Analog is `tests/demo3_w1_builder.py` + `tests/test_demo3_w1_request.py`: a `build_*()` returning a dict of consts and cited `{path, sha256}` pairs; `_obj()` closes every object (`additionalProperties: false`, `required` = sorted properties); every string is a `const`, an `enum`, or a pinned pattern; `render_*_markdown(record)` is the only renderer (LF-joined, one trailing LF) with `markdown_problems(view, record)` returning the first differing line; `write_*()` writes `checks.canonical_text(...)` bytes; `MARKER_LINE` const (`**Transmission status:** NOT_TRANSMITTED`) is asserted to be a line of the view; `answer_text_problems` + a 13-term list with a planted control per term. Tests to copy: request validates against its schema; bound digests equal both the file's sha256 **and** `git cat-file blob HEAD:<path>` (`_head_blob_sha256`); `test_request_binds_the_pin_and_the_target` (`request["target"]["repository"] in CLAUDE.md`); rebuild-equals-committed; view-equals-renderer; closed-schema (`checks.dict_node_paths` + `inject_at` rejection at every object level, `checks.open_object_problems`); cap pins (Question 5); `test_no_bare_supported_word`.

**What the run request record should carry** (field names are the planner's; contents are fixed by the decisions):
1. `record_kind`, `schema_version`, a const `statement`, a const `NO_RUN_AUTHORIZED` statement ("this request, the draft amendment and the packet authorize no run"), a const "Hayes sets and assumes no EMS value", a const "no live entry exists for the demo3 layer (the Phase 37 entry wires fixture providers only, D37-12); either candidate run needs build work in a later milestone before it could start" -- verified: `demo3_fixture_run.py` and `fixture_package_launcher.py` import no transport and no network module (grep of their imports).
2. `candidate_runs`: `[RUN_A, RUN_B]`, **identical key sets** (id, label, precondition, pre_registered_live_reachable, expected outcome text, expected reason code, fixture_evaluable line, "not a live prediction" const). Run A: precondition none beyond a new authorization; expected 21 of 21 `EMS_NOT_APPLICABLE_RULE_ABSENT`, live_reachable 0 of 21. Run B: precondition "EMS publishes `not_applicable_rule`" (W1 answered); live_reachable 0 pre-registered, "not known" with the reason; fixture_evaluable 16 labelled as resting on the test-only seam (limitation `FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM`).
3. `pre_registrations`: two cited entries `{path, sha256, live_reachable_count, fixture_evaluable_count}` for `docs/demo3/EXPECTED_COUNTS.json` and `EXPECTED_COUNTS_POST_CRITERIA.json`, plus `observed` = the four `count_pairs` of `FIXTURE_RUN_COMPARISON.json` (with its own sha256), plus the two goldens cited by `{path, sha256}`. Values copied by code from the JSON, never typed.
4. `target_proposal`: `repository` `https://github.com/oscarmackjr-twg/RiskMVP`, `commit` `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, `target_id` `TARGET-riskmvp-live`, label PROPOSAL, a const staleness statement (pinned 2026-09-27; no agent has checked), sources named by path. **Committed sources found:** (a) CLAUDE.md lines 163-164 (§ Scope amendment -- v4.1, "Permitted, exactly once"); (b) `.planning/v4.1-DEMO1B-CONSUMPTION.json` -> `target.repository_url`, `target.commit_sha`, `target.target_id` (also `repository_id` 1147623580 supplied by the developer, `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`); (c) the constants `TARGET_REPOSITORY`/`TARGET_COMMIT`/`TARGET_ID` in `tests/demo3_w1_builder.py` and the transport's `REPOSITORY_OWNER`/`REPOSITORY_NAME`. Build the record from (b) and cross-check (a) and (c) in a test; that the same value occurs in several committed places is the fidelity evidence.
5. `owner_approval`: slot only: status `NOT_GIVEN`, const "v4.1 approval was for one run, is consumed, and cannot be reused", const "asked at GATE-02 in the developer's own words". No approval wording anywhere.
6. `profile_and_classes`: "Full profile: 21 controls" and "All six classes" (v4.1 labels, copied from the consumption record), the 21 control ids, and the four supplied-artifact controls 030/052/062/075 with source `SUPPLIED_DIGEST_BOUND_ARTIFACT`, shape basis `NO_REAL_EXEMPLAR`, the limitation `SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075`.
7. `endpoints`: `list_a` (built; method set, host, scheme, four templates, source-file path + sha256 from the AST read) and `list_b` (not built): one entry per distinct slot `source` code of the design record with `controls`, `evidence_classes`, `slot_ids`, status `NOT_BUILT`, const "concrete paths and methods are not yet designed", const "needs allowlist growth v5.0 does not do", and the GraphQL entry carrying the named note (`ALLOWED_HTTP_METHODS` is exactly GET today; a future amendment would have to say so explicitly).
8. `hand_offs`: the four Phase 37 limitations unchanged (copied from `FIXTURE_RUN_COMPARISON.json`); the const that a real acquisition must meet the slot-naming rule (`source_slot_problems`: a record's `source` must start with the acquisition fixture prefix and name exactly its own design slot; compared case-insensitively by the entry, exactly by the collector -- CR37-W3).
9. `w1_request`: path + sha256 of `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json` (3791ab58…), const NOT_TRANSMITTED, "sending is the developer's act", "not a precondition of the run decision".

**Interpretation the planner must state in the record (not decided by CONTEXT):** D38-10 says List B is "every further source the 21 design rows name". Two of the eleven source codes are not GitHub API paths: `REPOSITORY_BLOB_AT_PINNED_SHA` (5 slots, controls 011, 017, 033, 039, 042) is plainly read through List A's tree and blob endpoints, and `SUPPLIED_DIGEST_BOUND_ARTIFACT` (4 slots) is a developer-supplied file, not an endpoint. Recommend three labelled groups, all derived by code from the same slot walk: "covered by List A" (the blob code), "needs a supplied artifact, no endpoint" (the supplied code, per D38-08), and "List B, NOT BUILT" (the nine GitHub codes: eight REST + one GraphQL). Whether `GITHUB_REST_REPOSITORY_METADATA` is served by List A's repository path is **not** established by any committed record (paths are undesigned); do not assert it either way: leave it in List B with the code-level note. Which group a code falls in must be a pinned mapping with a test, not prose.

### Pattern 4: The draft Scope amendment and the "not applied" check (Question 6)

Phase 27's draft lived in the packet (`27-REVIEW-PACKET.md` § SCOPE) under the bold heading **`AGENT DRAFT -- NOT ADOPTED.`**, with placeholders `<TARGET as ruled>`, `<SHA as ruled>`, `<OWNER as ruled>`, `<PROFILE as ruled>`, `<CLASSES as ruled>`, and the sentence "CLAUDE.md is not edited in v4.0." `tests/test_demo1a_certification_gate_record.py:2634` asserts `"AGENT DRAFT -- NOT ADOPTED" in body` for AUTHZ and SCOPE. The adopted v4.1 text was later appended to CLAUDE.md (commit `de26f2aedd`, append-only), and `tests/test_demo1a_phase28_governance.py:3170` reads CLAUDE.md by `claude_text[claude_text.index("## Scope amendment"):]`; `tests/test_demo3_w1_request.py:142` checks `repository in claude`. Both are substring reads that survive an append. There is no existing "draft is not applied" test.

**Recommended carry-over for the draft's un-discussed clauses** (CONTEXT note allows it): reuse the v4.1 amendment's bounds ("No push, merge, workflow dispatch, binding activation, evidence promotion or target mutation"; consumed by the first run started under it; "Everything else § Scope forbids stays forbidden, including any second run"; "Who starts it": the developer runs the agent-prepared command with `! <command>`, supplying the read-only credential in the developer's own environment; no agent holds the credential or starts the run; no run starts before a blocking go/no-go checkpoint) as labelled carry-overs, and leave the expiry "to be set by the developer", as Phase 27 did. Mark each as carried, not newly drafted. Keep the draft as constants in `demo3_run_request_builder.py` and render it into both the `.md` view and the packet from that one source.

**Proposed named tests (a plan must create them; none exists):**
- `test_the_draft_amendment_is_marked_not_adopted_and_authorizes_no_run`: the draft text contains the heading `AGENT DRAFT -- NOT ADOPTED`, the const "authorizes no run", and each slot is a literal placeholder (`<OWNER as ruled>` ...) with no value in it; the request record and the packet each contain the no-run statement. Banned-phrase sweep with a planted control per term (the W1 `ANSWER_OR_EMS_VALUE_TERMS` pattern), e.g. "is hereby", "is authorized" (careful: the negated const must not contain a banned term).
- `test_the_draft_amendment_is_not_applied_to_claude_md`: an `applied_problems(claude_text, draft)` predicate reports a problem if CLAUDE.md contains (i) the draft's **sentinel heading** (a unique heading string, e.g. a `## Scope amendment -- v5.x ...` line the draft defines as a const), (ii) the substring `AGENT DRAFT -- NOT ADOPTED`, (iii) the request id const, or (iv) the draft's first distinctive sentence. Passes on the current 9477-byte CLAUDE.md. **Survives unrelated append-only edits** because it asserts absence of draft-specific strings, never line numbers or whole-file hashes. Negative control: plant each of the four strings into an in-memory copy of CLAUDE.md and require a problem; plant an unrelated appended section and require none.
- `test_claude_md_is_unedited_in_place`: pin the sha256 of the **prefix** `CLAUDE.md[:N]` where N is the byte length measured at the planning commit (measured now: 9477 bytes, sha256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`; the planner re-measures at execution). A later append leaves the prefix unchanged; an in-place edit changes it. Negative control: edit one byte of an in-memory copy. (CLAUDE.md is currently unmodified in `git status`, and memory notes it is line-number-cited 15 times, so in-place edit protection is the real concern.) Add a `git diff --quiet -- CLAUDE.md` exit-0 command to the plan's verify step.

### Anti-Patterns to Avoid
- **Importing `demo1b_github_transport` in any Phase 38 file** (builder, test, helper). Use the AST route.
- **Typing a figure.** Every number in the request and packet is read from the source JSON; the fidelity test must read the sources by an independent path (regex over the rendered text vs `json.load` of the source), not by calling the renderer under test.
- **A "type it via Other" option label** for free-text items (see Pitfall 2).
- **Offering a recommendation** anywhere: no `(Recommended)`, and `PREFERENCE_RE`/`AGENT_CONCLUSION_PATTERN` over the packet and the agent-authored parts of the checkpoint.
- **A packet sentence that assesses a weakness.** D38-16 items are quoted by code from the phase records with their ids; no "this is acceptable" or "low risk".
- **`with pytest.MonkeyPatch.context() as monkeypatch:`** or any rebinding of the name `monkeypatch` (consumption-record sweep, rule (u): `monkeypatch` may only be a `def` parameter). Use the `monkeypatch` fixture parameter, or `patch = pytest.MonkeyPatch()` + `.undo()` as `test_demo3_fixture_run_comparison.py` does.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Closed-schema checks, cap gate, undeclared-key injection | new schema helpers | `tests/demo3_schema_checks.py` (`canonical_text`, `cap_problems`, `open_object_problems`, `dict_node_paths`, `inject_at`) | the one cap gate (D34-03) |
| K-before-R and R-only-the-record proof | a `git` shell-out | `hayes_verify.demo1a_git_reader` (`is_ancestor`, `read_commit`, `diff_tree_blobs`, `read_blob_bytes`) | no `merge-base` verb; already used by both earlier ruling-record tests |
| Hygiene sweep (discovery tokens, Hayes EMS values, synthetic prefix) | new regexes | `tests/demo3_fixture_run_hygiene.hygiene_problems` | existing, with planted controls |
| Parser for the checkpoint record | a fresh parser | copy the Phase 36 parser from `demo3_criteria_gate.py` lines 1314-1615 | holds the post-review fixes |
| The allowlist | a hand-copied list in the builder | the AST read above | a hand copy is a figure typed by hand |

**Key insight:** The only invention required is the free-text item grammar and the request's field layout. Everything else is transcription of a pattern that survived review rounds.

## Measured Values (Question 4; every row measured 2026-10-11 at HEAD `54680dd1cd`)

Digests are of **raw committed bytes**; all files are LF-only (`b'\r'` count 0, `git ls-files --eol` reports `i/lf w/lf`), so raw and CRLF-normalised digests are identical. The existing digest tests (`test_demo3_fixture_run_comparison.py::_sha256`) hash raw bytes; `test_demo2_layer_confinement._normalised_sha256` normalises CRLF for the two orchestrators.

| File | Measured sha256 | Matches CONTEXT |
|------|-----------------|-----------------|
| `docs/demo3/EXPECTED_COUNTS.json` | `ae2c49c034ae17392fcb02a9d50610c31afe47d4c80b5c0d858c67f52343f46e` | yes (`ae2c49c0…`) |
| `docs/demo3/EXPECTED_COUNTS_POST_CRITERIA.json` | `8c42d50442c146652993365d0a17957def9438c69a471d28f5202c5daaea3229` | yes (`8c42d504…`) |
| `docs/demo3/FIXTURE_RUN_PACKAGE.json` | `94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3` | yes (`94826fc0…fe2a3`) |
| `docs/demo3/FIXTURE_RUN_TEST_ONLY_ARTIFACT.json` | `a11b01b23146b8552f6c4d1d34f63cc74b5206e7ed5a8d329bd41cecfff663bf` | yes (`a11b01b2…63bf`) |
| `docs/demo3/PER_CONTROL_DESIGN_RECORD.json` | `275c8f5c6bc46accb520a036e7145a3381853841756a79343dcf76928d8d8d60` | equals `FROZEN_DESIGN_RECORD_SHA256` |
| `docs/demo3/FIXTURE_RUN_COMPARISON.json` | `63c1234309362989051ed1f973794082ba6776960079c7b5d538fc5b08a55dcf` | (new fact) |
| `docs/demo3/W1_NOT_APPLICABLE_RULE_REQUEST.json` | `3791ab5820bfe833dd25b01fbc91d0f421142370ef11281b112ec2f09262810e` | (new fact) |
| `docs/demo3/FIELD_LENGTH_MEASUREMENT.json` | `10263d20470bb605ff02afb7d3bd43efbb6d6e0ee907222ebcdb4ed8df36b9fd` | (new fact) |
| `src/hayes_verify/demo1b_github_transport.py` | `47b45c976ae3b31bd66c49e6a5890949a2578a172c0fc064529893ec4fa0e6f0` | (new fact) |

Command: a `./.venv/Scripts/python.exe -c` loop over `open(path,'rb').read()` with `hashlib.sha256`.

Slot `source` counts in `PER_CONTROL_DESIGN_RECORD.json` (21 rows, 24 slots): `GITHUB_REST_BRANCH_PROTECTION` 4, `REPOSITORY_BLOB_AT_PINNED_SHA` 5, `GITHUB_REST_REPOSITORY_METADATA` 3, `GITHUB_REST_VULNERABILITY_ALERTS` 2, one each of `GITHUB_REST_RULESETS`, `GITHUB_GRAPHQL_PULL_REQUESTS`, `GITHUB_REST_LICENSE`, `GITHUB_REST_DEPENDENCY_GRAPH_SBOM`, `GITHUB_REST_ENVIRONMENTS`, `GITHUB_REST_COMMUNITY_PROFILE`, and `SUPPLIED_DIGEST_BOUND_ARTIFACT` 4 (shape basis `NO_REAL_EXEMPLAR`) -- **identical to CONTEXT's pre-registration**. Row-level `evidence_class`: repository 15, platform 2, service 1, organizational 1, application 1, EMS 1 -- **identical**.

Note for "one entry per source with the controls and evidence classes that read it": slot-level classes differ from row-level ones, and the per-source sets are (measured): `REPOSITORY_BLOB_AT_PINNED_SHA` controls 011, 017, 033, 039, 042, classes {PLATFORM, REPOSITORY}; `GITHUB_REST_REPOSITORY_METADATA` controls 015, 018, 022, classes {PLATFORM, REPOSITORY}; `GITHUB_REST_VULNERABILITY_ALERTS` controls 019, 022, classes {PLATFORM, REPOSITORY}; `GITHUB_REST_BRANCH_PROTECTION` 009-012 {REPOSITORY}; RULESETS 013; GRAPHQL 014; LICENSE 020; DEPENDENCY_GRAPH_SBOM 021; ENVIRONMENTS 039; COMMUNITY_PROFILE 079 (all {REPOSITORY}); `SUPPLIED_DIGEST_BOUND_ARTIFACT` 030, 052, 062, 075, classes {APPLICATION, EMS, ORGANIZATIONAL, SERVICE}. The builder must derive these, not copy this table.

Comparison record (`FIXTURE_RUN_COMPARISON.json`): count pairs `fixture_evaluable` vs Phase 34 expected 0 observed 16 DIFFER; vs post-criteria expected 16 observed 16 AGREE; `live_reachable` vs Phase 34 0/0 AGREE; vs post-criteria 0/0 AGREE. `differ_marks` 18 against Phase 34, 0 against post-criteria. All 21 observed live_reachable reasons are `EMS_NOT_APPLICABLE_RULE_ABSENT`. fixture_evaluable true for 16 (`FIXTURE_EVALUABLE_UNDER_RULING`); false reasons `OWNER_ISSUED_RECORD_ONLY` 2, `CTRL_033_UNSUPPORTED_BY_DESIGN_RULED` 1, `SHAPE_UNKNOWN` 1, `EMS_ISSUED_RECORD_ONLY` 1. Limitation codes `REAL_REPLY_SHAPES_UNVERIFIED_079_013`, `SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075`, `FIXTURE_EVALUABLE_DEPENDS_ON_TEST_ONLY_SEAM`, `CLEAN_FIXTURE_AUTHORED_TO_RULED_VALUES_013_042` -- **identical**. Mismatch run: failing controls 009 and 013 (`FIELD_VALUE_MISMATCH`), 042 (`ARTIFACT_NOT_OBSERVED`), reported beside the comparison and not counted. **No mismatch against any pre-registered figure.** Both pre-registrations state `live_reachable_count: 0`, `live_reachable_reason_counts: [{21, EMS_NOT_APPLICABLE_RULE_ABSENT}]`; Phase 34 states `fixture_evaluable_count: 0`, post-criteria 16.

## The D38-04 fix (Question 2)

**Current rule** (`tests/demo3_fixture_run_comparison_builder.py`, `observed_reason`, lines 171-178, regime `EMS_AUTHORITY`):
```python
invoked = evaluators.EVALUATOR_NOT_INVOKED not in codes
if evaluator_output["applicability_source"] == evaluators.EMS_AUTHORITY and invoked:
    return {"value": True, "reason": first}
following = codes.index(evaluators.EVALUATOR_NOT_INVOKED) + 1 if not invoked else 0
if following and following < len(codes):
    return {"value": False, "reason": codes[following]}
return {"value": False, "reason": first}
```
**Codes that exist.** The applicability gate's four stops are `evaluators.APPLICABILITY_CODES = ('APPLICABILITY_RECORD_ABSENT', 'APPLICABILITY_RECORD_MALFORMED', 'APPLICABILITY_SOURCE_UNSTAMPED', 'EVALUATOR_NOT_INVOKED')` (first match wins, `_APPLICABILITY_CHECKS`). Only `EVALUATOR_NOT_INVOKED` is emitted with a following record code; the other three are emitted alone (`codes = (code,)`), and a misbound or extra-key record also produces `APPLICABILITY_RECORD_MALFORMED` (CR37-W7). The remaining result codes (past applicability) are the evidence-quality, criteria-availability and verdict codes in `_EVALUATOR_CODE_NAMES` of the builder (23 names) plus `CRITERION_MATCHED`, `FIELD_VALUE_MISMATCH`, `PRESENCE_OBSERVED_HUMAN_REVIEW`, `ARTIFACT_NOT_OBSERVED`, `COMPARISON_NOT_COMPARABLE`. **Measured defect:** for a result stamped `EMS_AUTHORITY` the old rule returns `value True` for each of `APPLICABILITY_RECORD_ABSENT`, `APPLICABILITY_RECORD_MALFORMED` and `APPLICABILITY_SOURCE_UNSTAMPED` (three of four stops, not only MALFORMED); the new rule returns `False` for all four.

**Tightened rule** (it is CR37-W7's own recommended fix, "count a result as reached only when the stamp is `EMS_AUTHORITY` and no code is a member of `evaluators.APPLICABILITY_CODES`"):
```python
stops = [c for c in codes if c in evaluators.APPLICABILITY_CODES]
if evaluator_output["applicability_source"] == evaluators.EMS_AUTHORITY and not stops:
    return {"value": True, "reason": first}
if evaluators.EVALUATOR_NOT_INVOKED in codes:
    following = codes.index(evaluators.EVALUATOR_NOT_INVOKED) + 1
    if following < len(codes):
        return {"value": False, "reason": codes[following]}
return {"value": False, "reason": first}
```
Note the old line 175 would raise `ValueError` from `.index` if the not-invoked guard were widened without this restructuring; keep `.index` behind the `in` test. Every line stays <= 100 columns, LF, no tab (the file is in `PHASE_37_FILES`; `_one_file_shape_holds` checks it).

**Byte identity, measured.** A one-liner applying the new rule to all 21 golden package results gave results identical to `b.observed_reason` (`golden package identical: True 21`); the four existing table rows of `test_the_reason_rule_is_one_function` (rule-absent -> NOT_APPLICABLE; PASS+matched under ems -> True; seam-stamped under ems -> False/first) are unchanged by the new rule. Therefore `FIXTURE_RUN_COMPARISON.json`, `.md` and `.schema.json` rebuild to identical bytes, and no existing assertion changes.

**Which existing tests prove rebuild equality** (run today in 1.02 s: `4 passed`): `test_the_comparison_record_equals_a_fresh_build` (raw bytes == `canonical_text(fresh)`, uses the cached mismatch run), `test_the_comparison_schema_is_closed_and_equals_its_builder`, `test_the_comparison_view_is_the_rendered_record`, plus `test_the_reason_rule_is_one_function`. Also `test_demo3_fixture_run_goldens.py::test_committed_goldens_equal_a_fresh_run` and `test_both_pre_registrations_are_byte_unchanged`. Add the command `git diff --quiet -- docs/demo3/FIXTURE_RUN_COMPARISON.json docs/demo3/FIXTURE_RUN_COMPARISON.md docs/demo3/FIXTURE_RUN_COMPARISON.schema.json` (exit 0) to the plan.

**RED test, failing today for the right reason** (an assertion failure, not an ImportError): in a **new** `tests/test_demo3_live_reachable_rule.py` (NOT named `test_demo3_fixture_run_*`, so the Phase 37 discovery list is untouched), for each code in `evaluators.APPLICABILITY_CODES` build `_result(evaluators.STOP_OUTCOME, [code], evaluators.EMS_AUTHORITY)` (the `_result` helper shape is `{"applicability_source": s, "control_result": {"outcome": o, "rationale": {"condition_codes": codes}}}`) and assert `b.observed_reason(out, evaluators.EMS_AUTHORITY)["value"] is False`; today three of the four rows return `True` (AssertionError, measured). Add a full-matrix leg: a deep copy of the package with one control's codes replaced by `[APPLICABILITY_RECORD_MALFORMED]` stamped EMS must give an observed `live_reachable` count of 0 (pair mark AGREE on the count) rather than 1. Disarm-and-restore leg (the repo convention): rebind `evaluators.APPLICABILITY_CODES` to `()` via the `monkeypatch` fixture and show the old behaviour returns, then `undo()` and show it restored. Also assert the table rows of the old test still hold (additive).

**Schema consequence to state in the plan.** The new rule returns `reason = APPLICABILITY_RECORD_MALFORMED` for such an input, which is **not** in `reason_vocabulary()` (the schema enum: `pcb.REASON_VOCABULARY` plus `_EVALUATOR_CODE_NAMES`, none of the three stop codes). Do **not** add them: that would change `FIXTURE_RUN_COMPARISON.schema.json` bytes (a stop). It is safe as is: such an input differs from the expected `EMS_NOT_APPLICABLE_RULE_ABSENT` (a `DIFFER` mark), so `post_criteria_difference` makes `write_outputs` raise `PostCriteriaDifferenceError` before any write, and the schema would also refuse the reason. Add a test that says exactly that (halt, no file written), reusing `test_a_post_criteria_difference_halts_before_any_write`'s tmp-dir pattern.

**Flag, not a stop:** the forced-assertion-change stop applies only if an existing assertion must change; none must. If the executor finds one, it stops.

## Field caps (Question 5)

How earlier phases did it: `cap_problems(schema, cap_basis=CAP_BASIS, measurement=json.loads(FIELD_LENGTH_MEASUREMENT.json))` (`tests/demo3_schema_checks.py`). Every string node of a schema must be (a) a `const`, (b) an `enum`, (c) a pinned grammar pattern without min/max length, or (d) have an entry in the test's `CAP_BASIS` dict keyed by JSON pointer: `"MEASURED:<SOURCE_ID>:<field>"` (a length cap must admit the measured max; a fixed-width pattern must equal the measured width; not allowed on a `SYNTHETIC_COMMITTED_FIXTURE` source) or `"NO_REAL_EXEMPLAR:<kind>"` with `kind` in the measurement's `no_real_exemplar` list and **no `maxLength`** (an invented cap is refused). Allowed patterns: `STRUCTURAL_PATTERN` (`^\S(?:[^\r\n\t]*\S)?$`), the two grammar patterns, `^EMS-CTRL-[0-9]{3}$` (width 12), `^[0-9a-f]{64}$` (64), `^[0-9a-f]{40}$` (40). Each earlier ruling-record test pins the cap with a named test (`test_the_criteria_schema_caps_are_pinned_by_measured_values`, `test_the_ruling_schema_caps_are_pinned_by_measured_values`) and three controls (clean, a wrong pattern width, an invented `maxLength: 10`).

**Reuse the criteria record's `CAP_BASIS` verbatim** for the ruling record's `checkpoint.ruling_commit`, `checkpoint.sha256_at_ruling_commit`, the cited-record sha256s and `review_packet.commit/sha256` (bases `MEASURED:ACCEPTANCE_RECORD:checkpoint.ruling_commit` / `...checkpoint.sha256_at_ruling_commit` / `...packet.sha256`, which is how Phase 36 did it) and `NO_REAL_EXEMPLAR:CHECKPOINT_VERBATIM_TEXT` for every free-text notes field. The measurement's `no_real_exemplar` list has `CHECKPOINT_VERBATIM_TEXT`; the measurement's `sources` are `APPROVED_PROFILE, EMS_APPLICABILITY_AUTHORITY, EMS_CONTROL_CATALOG, EMS_SCOPE_REGISTRY, DEMO0_REPORT_NARRATIVE, W1_PREDICTION, ACCEPTANCE_PACKET, ACCEPTANCE_RECORD, TRANSPORT_CORPUS, DEMO1B_SEALED_PACKAGE`. If a new field has no measured source (a source code, a limitation code, a repository URL), make it a **const or an enum derived by code** (exempt from caps) instead of a capped string; that is the cheapest way to never be wrong.

**Real lengths measured** (so no cap is set below a real value; Phase 32 capped codes at 31 when real ones were 33-36):
- slot `source` codes: max **33** (`GITHUB_REST_DEPENDENCY_GRAPH_SBOM`; the 11 codes range up to 33); slot ids max 25 (`S009_BRANCH_PROTECTION` style).
- Phase 37 limitation codes: **36, 56, 43, 46** (max 56: `SUPPLIED_FIXTURES_SYNTHETIC_PLACEHOLDERS_030_052_062_075`); limitation statements 62-139 chars.
- repository URL: 42 chars; commit SHA 40; digests 64; control id 12.
- quoted weakness texts (D38-16): the `### CR37-W2`, `### CR37-W3`, `### CR37-W7` Issue paragraphs in `37-REVIEW.md` run to roughly 800-1,000 characters and contain newlines and fenced code. **Put them in the markdown packet only, never in a schema'd JSON field**; the packet has no schema and its fidelity test compares text.
- a free-text verbatim ruling: unknown and must not be capped; `STRUCTURAL_PATTERN` forbids newlines, tabs and leading/trailing spaces, so a multi-line answer is recorded on one line with ` / ` for each break (the Phase 34 convention, disclosed in the plan's SUMMARY).

## Gate items and call grouping (Question 3, continued)

Eleven items. Constraints: AskUserQuestion <= 4 questions per call, <= 4 options per question, `Other` automatic and not counted, headers <= 12 chars (asserted by the earlier gate tests), each item offers `Not ruling now`, no recommendation label. Proposed ids/order (planner's discretion): `REQUEST, TARGET, SHA, OWNER | SCOPE, W1, CARRIED_RESHARD, CARRIED_CODE | CARRIED_CRLF, CARRIED_WARNINGS, CARRIED_REPAIR`: **three calls of 4, 4, 3**. Rationale: call 1 holds the decision and the three values the draft's slots bind, so the developer sees them together; call 2 holds the amendment wording, W1 and the first two carried items; call 3 the remaining three carried items. (Phase 34 used 3+4; Phase 36 used 4,4,4,4,4,4,1.) `TOPIC_FOUR_NOTICE`'s analog should tell the developer the call grouping before asking.

| Item | Options (labels are proposals; pin by test) | Count | Note |
|------|---------------------------------------------|-------|------|
| REQUEST | `Run A`, `Run B`, `Neither run`, `Not ruling now` | **4 (at the limit)** | "Neither" is a ruling (declines both); `Not ruling now` is no ruling. Do not add "Both" or any fifth label |
| TARGET | `Confirm the proposal`, `Not ruling now` | 2 | `Other` = another repository, verbatim, unverified |
| SHA | `Confirm the proposal`, `Not ruling now` | 2 | `Other` = a 40-hex SHA, verbatim, unverified |
| OWNER | `Decline to give approval`, `Not ruling now` | 2 | `Other` = the approval statement in the developer's words |
| SCOPE | `Adopt as drafted`, `Do not adopt`, `Not ruling now` | 3 | `Other` = "adopt with edits", edited wording in the notes. This avoids Phase 27's failure |
| W1 | `Send it (developer's act)`, `Do not send`, `Not ruling now` | 3 | `Other` = recipient or condition, verbatim. Nothing is sent by an agent |
| Five carried | `Let stand`, `Not ruling now` | 2 each | `Other` = overrule, text verbatim |

No item exceeds four options. If SCOPE is written with a literal `Adopt with edits` label (D38-13's wording) it is `Adopt as drafted`, `Adopt with edits`, `Do not adopt`, `Not ruling now` = 4, still at the limit, but then the typed edit needs a second orchestrator question, and Phase 27's OWNER/TARGET/SHA record shows what happened: the label came back with no typed value and a follow-up AskUserQuestion was needed (`27-CHECKPOINT-DEMO1B-GATE.md` provenance lines). Recommend the `Other`-carries-the-text design for every free-text item.

## Common Pitfalls

### Pitfall 1: The transport allowlist is pinned to one repository
**What goes wrong:** the request offers "confirm or replace the target" while List A cannot serve any other repository.
**Why:** `_OWNER_REPO` = `re.escape("oscarmackjr-twg")/re.escape("RiskMVP")` is inside every `RULED_URL_PATTERNS` regex; `repository_url()` etc. use the same constants.
**How to avoid:** the request must state that List A is valid for the proposed repository only and that any other target needs allowlist growth v5.0 does not do. Add a test that the extracted templates contain the owner/repo placeholders and that the record's const sentence says so. Not a developer stop; it is a fact the developer should see beside the TARGET question (put it in the TARGET packet section).
**Warning signs:** a TARGET `Other` answer being described as "ready".

### Pitfall 2: Free-text items break the inherited grammar
**What goes wrong:** (a) the notes line grammar is `^\*\*Free-text notes \(verbatim\):\*\* ("(?:[^"]*)"|none)$`, so a verbatim answer containing `"` cannot be recorded and the builder raises `CheckpointMalformedError` (`test_notes_beside_an_offered_selection_are_refused` row `inner_quote`); (b) both earlier gates treat `Other` as "item stays not ruled"; D38 says that is true only for non-free-text items; (c) Phase 27: a "Type it via Other" label returned with no text and needed a follow-up.
**How to avoid:** decide the grammar in the gate module before the gate: a per-item `FREE_TEXT_ITEMS` set whose `Other` selection with non-empty notes is a ruled value of kind `OTHER_FREE_TEXT` (value `FREE_TEXT_RECORDED`, never mapped onto an option) while every other item keeps the old rule; a quote-safe notes encoding (e.g. a fixed escape, pinned by a round-trip test with planted `"` and `\`); record-and-parse tests for each. Never offer a label whose job is "type it via Other".
**Warning signs:** an executor "simplifying" by dropping the quote test.

### Pitfall 3: Phase 37 file-hygiene discovery globs
`test_demo3_fixture_run_file_hygiene.py` (`DISCOVERY_PATTERNS`) globs `docs/demo3/FIXTURE_RUN_*`, `tests/demo3_run_fixtures/**/*`, `tests/demo3_fixture_run_*.py`, `tests/test_demo3_fixture_run_*.py` and fails `FILE_LIST_DIFFERS` if the matches differ from the pinned 26-file list. Name no Phase 38 file with those prefixes. The D38-04 builder edit is inside the pinned list: it must keep <= 100 columns, LF, no tab, one trailing newline.

### Pitfall 4: Hygiene and wording sweeps
Phase 38 files are not in any sweep list until a plan adds `PHASE_38_FILES` (copy the Phase 37 file: `discover()` globs, a pinned tuple, three checks each with a plant / stub / undo leg). The sweeps to satisfy: `confinement.discovery_token_hits` (`applicability_state`, `run_evaluation`, `EvaluatorRegistry`, `collect_repository_evidence`, `live_evaluat`), `BARE_WORD` `(?i)\bsupported\b`, `w1_builder.hayes_ems_value_problems` (patterns incl. `"not_applicable_rule"\s*:\s*+(?!null)`, `KNOWN_TRUE`, `HAYES_HYPOTHETICAL_`), the `SYNTHETIC_ONLY_` prefix, and `docs/demo3/*` is already inside `LIVE_PATH_GLOBS` for `test_no_hayes_ems_value_on_the_live_path`. Consequences: write `not_applicable_rule` only as a **value** string, never as a JSON key with a non-null value; write "approved profile" and cite the path `DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (the underscore keeps `\b` from matching), never "supported-control profile" or "supported". The comparison builder's `WORDING_PATTERN` (`score|grade|rating|percent|compliant|compliance|certif*|verdict`) is not applied to Phase 38 files; if the planner reuses `wording_problems`, the words "certified" (the transport and orchestrators are called certified) and "compliance" would trip it.

### Pitfall 5: D38-14 item 4 and the opening plan overlap
The "eight Warnings of `37-REVIEW.md`" are CR37-W1..W8; CR37-W7 is fixed by the opening plan. Word item 4 as "the eight Warnings, of which CR37-W7 is closed by plan 38-01; seven remain carried", with the commit, so the developer is not asked to let stand something already fixed. Likewise G7 = CR37-W3 and G2 = CR37-W2 are among the eight and appear in the packet; do not describe them as separate findings.

### Pitfall 6: Running the suite or shards
Full suite and shards take hours (Phase 37: 5005 s, 4443 s, 4519 s). Targeted files only, one pytest process at a time, background anything over a minute, never judge by a piped exit code. Phase 38 tests are seconds-scale except any that call `mismatch_run` (the comparison tests cache it).

### Pitfall 7: Untracked files and the line-length gate
`tests/test_lint_line_length_regression.py` derives its surface from `git ls-files`: a new file enters the gate only once committed. `ruff` clean is not enough: the single-token carve-out set is pinned exactly (a long unbroken string literal passes ruff and fails the pin). Keep every line <= 100 columns, break long literals, no tab, no East-Asian-wide character (`test_the_swept_surfaces_contain_no_tab_or_wide_character`). Commit new tests/ files before judging a full-suite GREEN (memory: untracked edits are invisible to it). Lint only the files the task edits; never repo-wide ruff.

## Pins and sweeps a new `tests/test_demo3_*` / `tests/demo3_*` file can trip (Question 8)

| Pin / sweep (test) | Rule | Phase 38 consequence |
|--------------------|------|----------------------|
| `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` | every `tests/test_*.py` (discovered by pytest rules) is in exactly one shard's `files` list in `tests/suite_shards.json`; lists sorted; no duplicates; non-test helper modules (`demo3_*.py`) are not listed | add each new `test_demo3_*` file to **shard-2** (lowest measured load: 4443 s vs 5005 s / 4519 s at Phase 37 close; shard 2 already holds the three Phase 34/36 gate tests); keep the list sorted; the file is edited by hand |
| `test_the_recorded_collected_counts_sum_and_clear_the_ast_floor` | recorded `collected` (1985/1443/1567, sum 4995) must sum to `unsharded_collected` and sit above an AST floor | do not edit the counts; adding tests only raises the AST floor, so it stays green (Phase 37 left them stale and green) |
| `test_every_measured_shard_is_under_the_sixty_minute_ceiling` | the **recorded** `seconds` (2375.44/2321.62/2423.84, Phase 33 values) < 3600 | unaffected; the real shards exceed 3600 s and that is the open D38-14 #1 item, not a test input |
| `tests/test_lint_line_length_regression.py` | see Pitfall 7 | |
| `tests/test_aa4_suite_credential_sweep.py` | patterns `gh[pousr]_[A-Za-z0-9]{36,}`, `github_pat_[A-Za-z0-9_]{40,}`, PEM, over `git ls-files` | write no token-shaped example; the env-var name `HAYES_DEMO1B_GITHUB_TOKEN` is not a pattern |
| `test_suite_wide_network_capable_imports_are_confined` | AA4-named files only; exact offender map | unaffected by `demo3_*` names; **never name a Phase 38 file `aa4_*`/`test_aa4_*`** |
| D35-15 `test_every_demo2_and_demo3_module_closure_is_network_free` | `src/hayes_verify/demo2_*`, `demo3_*` only | unaffected; add **no** `src/hayes_verify/demo3_*.py` module (it would be swept and need a SEC-23-01 pre-registration + import-closure test) |
| SEC-23-01 outside-glob tripwire (`tests/test_demo1a_profile_boundaries.py`, lines ~509-1048) | measures `src/hayes_verify` modules outside the `demo1a_*` glob that assign a per-control outcome | tests-resident builders are outside it (`demo1b_acceptance_builder.py` says so); no `src` file is added |
| v4.1 consumption-record sweep (`tests/test_demo1b_consumption_record.py::test_no_test_writes_the_real_consumption_record`, rules `_real_record_reach_problems`, `_indirect_reach_problems`, `_binding_reach_problems`) | walks **every** `tests/**/*.py`; bans reaching the real record/marker, fragment needles (`CONSUMPTION`+`.json`, `AUDIT`+`.md`, `demo1b-`+`riskmvp-`) outside their home files, dynamic calls, `monkeypatch` bound by anything but a `def` parameter | **measured:** `_reach_offenders` returns `{}` for a source containing the target URL and SHA and for the path `docs/demo1b/DEMO_1B_W1_PREDICTION.json` and the phrase "v4.1 consumption record" (and for `demo3_w1_builder.py`'s full text). Naming the URL/SHA is safe. Do **not** write the literal path `.planning/v4.1-DEMO1B-CONSUMPTION.json` or the run directory `evidence/demo1a_runs/demo1b-riskmvp-42aa362c7698` in a tests file; read the consumption JSON with a path built from fragments, or cite it only in the markdown. Run `_reach_offenders({"x.py": src})` on each new tests file's text before committing |
| `tests/test_demo3_layer_hygiene.py`, `test_demo3_module_surface.py`, `test_demo3_seam_isolation.py`, `test_demo3_w1_reach.py` | explicit stem lists / `src` sweeps / live-path file sweep over `docs/demo3/*` | the first three are unaffected by new tests-side files; `test_demo3_w1_reach` sweeps `docs/demo3/*` for Hayes EMS values (Pitfall 4) |
| `tests/test_aa4_run_record_sink.py` | `evidence/` digest-pinned | no Phase 38 file writes under `evidence/` |
| `tests/test_demo1a_reconciliation.py` | `.gitignore` pinned | do not touch `.gitignore`; confirm the new `docs/demo3/RUN_*` and `.planning/phases/38-*/` paths are not ignored (a `generated/`-style path is) with `git check-ignore -v` |
| any test enumerating `docs/demo3/` | **none found** (grep of `iterdir/glob/rglob` in `tests/*demo3*`): only the Phase 37 discovery globs (Pitfall 3) and `swept_files(docs)` content sweeps | new records appear safely if they pass the content sweeps |

Baseline measured (foreground, `-p tests.aa4_suite_netblock`): `tests/test_demo3_design_gate.py tests/test_demo3_design_ruling_record.py tests/test_demo3_w1_request.py tests/test_demo2_layer_confinement.py` -> `53 passed in 108.91s`; `tests/test_demo3_fixture_run_comparison.py -k "equals_a_fresh_build or reason_rule or schema_is_closed or view_is_the_rendered"` -> `4 passed in 1.02s`.

## D38-16 and D38-14 sources (Question 7)

The packet quotes by code: a `QUOTES` table `{id: (file, start_marker, end_marker)}`, the renderer slices the committed file between markers, and the fidelity test (1) re-slices independently from the file and requires equality with the quoted block in the packet, (2) asserts each marker occurs exactly once (a marker that moved fails loudly), (3) has a planted control (edit one character in a copy of the source, require a problem). Quote verbatim including the heading line, with the file path and the `Reproduced:`/`Severity:` line. Do not paraphrase. Do not use line numbers as the locator (the planning docs are edited; use headings).

| Item | Committed source | Locator (heading / marker) |
|------|------------------|----------------------------|
| G2 / CR37-W2 (schema-valid document over a refused acquisition run) | `.planning/phases/37-fixture-end-to-end-package/37-REVIEW.md` | `### CR37-W2: A package is sealed over an acquisition run that was refused` to the next `### ` (Issue, probe output, Fix) |
| G7 / CR37-W3 (slot ids case-insensitive in the entry, exact in the collector) | same | `### CR37-W3: The slot-naming check and the collector disagree on a case-variant `slot_id`` |
| G3 / CR37-W7 (closed by 38-01; cited in the packet as fixed) | same | `### CR37-W7: ...` |
| G5 (certified git reader honours replace refs; only the Phase 37 launcher binds the authority blob) | `37-10-SUMMARY.md` `## Carried for the developer` items 1-3; `37-VERIFICATION.md` disclosure "e. CR37-C2 is closed for the launcher only..."; `37-REVIEW-GAP.md` `### CR37G-I3` | quote items 1-3 of the SUMMARY list (the first states the root cause remains for every other caller) |
| CR37G-W1 (entry and launcher are Windows-only; developer: carry) | `37-REVIEW-GAP.md` `### CR37G-W1: the network rule refuses every output location on a platform without drive letters`; the developer's words in `37-EXECUTION-RULINGS.md` `## E4`: "fix W2 now, carry W1 as Windows-only" | quote both, labelled which is the reviewer's and which the developer's |
| The 11 known failures at `abbba1edb9` | `37-SUITE-RUN.md` `## Failed ids, by id` (nine known + two S13 ids) and `## Results` (5/2/4 failed = 11; 6737 passed, 1 skipped = 6749) | quote the id list as written |
| Carried 1: 3600 s re-sharding threshold | `37-SUITE-RUN.md` `## Notes` ("All three shards are over the 3600 s re-sharding threshold (5005 s, 4443 s, 4519 s)... Re-sharding is a developer decision, open since Phase 34") and `37-CONTEXT.md` § Deferred "Open with the developer" | |
| Carried 2: reuse of `OUTPUT_UNDER_PROTECTED_TREE` | `37-EXECUTION-RULINGS.md` `## Orchestrator decisions made without a developer instruction`, bullet 1; `37-10-SUMMARY.md` Carried item 4 | |
| Carried 3: 37-07 stdout test admits the one CR of a final CRLF | same section, bullet 2; `37-REVIEW.md` `## Known items`, first bullet | |
| Carried 4: the eight Warnings | same section, bullet 3; `37-REVIEW.md` `## Warnings` (CR37-W1..W8); see Pitfall 5 | |
| Carried 5: test file repaired at phase close (`5436f413a3`) | same section, bullet 4; `37-SUITE-RUN.md` "Earlier runs ... superseded", first bullet | |

The untracked `.planning/v5.0-MILESTONE-AUDIT.md` is orientation only. Its G-numbers (G2, G3, G5, G7) map to the review ids above; the packet should cite the phase records and may print the mapping as a const table with both ids.

## Threat-model inputs (Question 9)

CLAUDE.md rule: each `mitigate` row names an executable enforcing check that exists or is created by a task in the **same plan**, or carries `accept` with a rationale. A human checkpoint is a valid mitigation only when the human performs it. "Exists" below means in the tree today; "plan must create" means no test currently enforces it.

| # | Threat (STRIDE) | Enforcing check | Status |
|---|-----------------|-----------------|--------|
| 1 | Agent-authored or relayed ruling recorded as the developer's (Spoofing/Repudiation) | the human checkpoint itself (valid only when performed); `asked_item_problems` requires the AskUserQuestion provenance line for a ruled item; sibling test `test_asked_item_check_fires_on_an_altered_question_or_label` family; the packet/header agent-conclusion scan | the **pattern** exists (`test_demo3_design_gate.py`, `test_demo3_criteria_gate.py`); sibling tests for the new item set: **plan must create**. The checkpoint row cannot be marked satisfied until the human performs it |
| 2 | Auto-approval by `workflow.auto_advance` etc. (Elevation) | task type `checkpoint:human-verify gate="blocking"`, plan `autonomous: false`; header test `test_checkpoint_record_states_it_is_never_auto_approvable` analog (ten pinned phrases) | the analog: **plan must create** for the sibling record |
| 3 | The ruling commit R carries extra files (Tampering) | `git show --name-status --format= HEAD` lists exactly the record (command in the checkpoint task); post-R test: parent count 1 and `diff_tree_blobs(parent, R) == [checkpoint path]` | command in plan; structural test **plan must create** (post-R plan) -- pattern `test_criteria_record_binds_to_the_ruling_commit` |
| 4 | A tracking write between K and R (Tampering) | `git rev-list --count "$K..$T"` prints `0` immediately before R (fallback `git log --format=%H "$K..$T" \| wc -l`); `git diff --quiet "$K" HEAD -- $PS` exits 0 | **no test exists in either earlier gate**; it is a named command in the plan task. State it as a command, not a test |
| 5 | Draft amendment leaks into CLAUDE.md (Tampering/Elevation) | `test_the_draft_amendment_is_not_applied_to_claude_md`, `test_claude_md_is_unedited_in_place`, `git diff --quiet -- CLAUDE.md` | **plan must create** (Pattern 4) |
| 6 | A figure typed by hand (Tampering/integrity) | fidelity tests reading the three source records independently; rebuild-equals-committed for the request and the packet | **plan must create**; analog `test_review_packet_is_the_renderers_output` exists for Phase 36 |
| 7 | The request reads as an authorization (Spoofing/Elevation) | required const statements present in record, view and packet; banned-phrase sweep with planted controls; the draft heading test | **plan must create**; pattern `answer_text_problems` + `test_request_is_not_transmitted_and_states_no_answer` |
| 8 | An agent contacts, resolves or inspects the target (Info disclosure/Tampering) | `-p tests.aa4_suite_netblock` socket block on every pytest run (runtime backstop); new test that no Phase 38 file imports a network-capable module or `demo1b_github_transport` (closure via `import_closure`, with planted `import urllib.request`); CLAUDE.md § Scope; no credential in the environment | closure test **plan must create**; netblock exists (`test_an_unstubbed_fetch_is_refused_by_the_netblock`) |
| 9 | Allowlist or network-import growth (Tampering) | `test_the_http_verb_allowlist_is_pinned_to_exactly_get`, `test_only_the_four_ruled_repository_paths_are_admitted` (`tests/test_demo1b_github_transport.py`); the request record binds the transport's sha256 so any change breaks the rebuild test; `git diff --quiet -- src/hayes_verify/demo1b_github_transport.py` | transport tests **exist**; the digest-binding rebuild test **plan must create** |
| 10 | Pinned bytes change (Tampering) | `test_both_pre_registrations_are_byte_unchanged`, `test_committed_goldens_equal_a_fresh_run`, `test_the_comparison_record_equals_a_fresh_build`, `test_the_demo1a_and_demo1b_orchestrators_are_byte_stable`, `test_design_record_digest_is_pinned`; plus `git diff --quiet -- docs/demo3 .gitignore pyproject.toml` | **exist** |
| 11 | A malformed-applicability stop counted as live_reachable (Tampering/integrity) | the new `test_demo3_live_reachable_rule.py` tests | **plan 38-01 creates** |
| 12 | A ruling record built from an unperformed or malformed checkpoint (Repudiation) | `CheckpointNotPerformedError` / `CheckpointMalformedError` tests in the sibling ruling builder | **plan must create** (pattern `test_the_ruling_builder_refuses_an_unperformed_checkpoint`) |
| 13 | `Other` answer silently mapped onto an option / free text lost (Tampering) | `test_ruled_values_follow_the_label_map_and_never_map_free_text` analog; round-trip test for a quote-bearing answer | **plan must create** (Pitfall 2) |

## Code Examples

### Binding test skeleton (post-R plan), from `test_demo3_criteria_ruling_record.py`
```python
# Source: tests/test_demo3_criteria_ruling_record.py (read 2026-10-11)
ruling = record["checkpoint"]["ruling_commit"]
assert reader.is_ancestor(ruling, _head(), repository_root=m.REPO_ROOT)
parents = reader.read_commit(ruling, repository_root=m.REPO_ROOT)["parents"]
assert len(parents) == 1
changed = reader.diff_tree_blobs(parents[0], ruling, repository_root=m.REPO_ROOT)
assert sorted(changed) == [g.CHECKPOINT_RELATIVE_PATH]
blob_raw = cb.blob_bytes_at(ruling, g.CHECKPOINT_RELATIVE_PATH)
assert hashlib.sha256(blob_raw).hexdigest() == record["checkpoint"]["sha256_at_ruling_commit"]
rebuilt = cb.build_from_commits(ruling_commit=ruling, packet_commit=record["review_packet"]["commit"])
assert raw == checks.canonical_text(rebuilt).encode("utf-8")
```
Pre-R, the same module must hold over the unperformed state: add `test_no_ruling_record_exists_while_the_checkpoint_is_unperformed` -- if `checkpoint_state(checkpoint at HEAD) == "NOT_PERFORMED"` then `docs/demo3/RUN_REQUEST_RULING_RECORD.json` must not exist; if `PERFORMED` the record may be absent (the post-R plan has not run) or must satisfy the binding test. This is the "cannot exist without it" half and holds before and after the gate.

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| Draft amendment as prose in the packet only (Phase 27) | draft as code constants rendered into record, view and packet, with a not-applied test | Phase 38 (this plan) | no hand-typed amendment text; one source |
| `git merge-base --is-ancestor` in gate plans (34-06 text) | `git rev-list HEAD \| grep -cx <K>`, or the pure-Python `reader.is_ancestor` in tests | guard rule, developer ruling 2026-10-04 | do not copy the old command |
| "Type it via Other" option (Phase 27) | `Other` is the free-text channel; no label that promises text | Phase 27 experience | avoids a label returned with no value |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | New test modules are best placed in shard 2 (lowest measured load at Phase 37 close) | Pins table | Low: any shard passes the partition test; only timing differs |
| A2 | The proposed item labels (`Run A`, `Neither run`, `Confirm the proposal`, `Decline to give approval`, `Let stand`, ...) are acceptable wording | Gate items | Low: planner's discretion; they are pinned by test once chosen. `Decline to give approval` as OWNER's second real option is my construction to satisfy the two-option minimum without a "type it" label |
| A3 | `REPOSITORY_BLOB_AT_PINNED_SHA` is served by List A's tree and blob endpoints, and `SUPPLIED_DIGEST_BOUND_ARTIFACT` is not an endpoint, so List B is the nine GitHub codes | Request record | Medium: D38-10 says "every further source"; if the developer reads it as all eleven minus nothing, the groups differ. Mitigate by keeping the pinned mapping explicit and labelled an interpretation |
| A4 | Reading the allowlist by AST is acceptable as "built by code from" the transport (D38-09) | Pattern 1 | Low: it reads the transport's own source; the digest binding makes any drift fail |
| A5 | The exact prefix length N for the CLAUDE.md prefix pin is 9477 bytes at planning time | Pattern 4 | Low: the planner re-measures at execution; CLAUDE.md is unmodified in `git status` now |
| A6 | Per-quote lengths of the CR37-W2/W3/W7 Issue paragraphs are about 800-1,000 characters | Field caps | Low: quotes stay in markdown, uncapped |

## Open Questions

1. **Free-text grammar for quote-bearing answers.**
   - Known: the inherited notes grammar cannot hold `"`; `Other` means not ruled in both earlier gates.
   - Unclear: which escape the sibling should adopt.
   - Recommendation: the planner fixes it in 38-03 (a fixed escape, a round-trip test with planted `"` and `\`), before the gate; if the developer's real answer later contains a character the grammar cannot carry, that is an honest "recorded as not representable" outcome, never a silent edit.
2. **Whether the draft amendment is one text with a run slot or one text per candidate run** (CONTEXT: discretion). Recommend one text with a run slot bound to the REQUEST ruling (mechanically, post-R), so there is one wording to adopt; both runs differ only in the slot and the precondition.
3. **Where the bound text lives after R.** CONTEXT: "a slot bound mechanically to that text; no draft contains words of approval before they are given." Recommend the ruling record carry a derived `bound_draft` field (built by code from the verbatim items, `NOT_APPLIED` const) only; no file outside the ruling record carries it.
4. **Packet and checkpoint file names.** Not specified; recommend `38-REVIEW-PACKET.md` and `38-CHECKPOINT-RUN-REQUEST-GATE.md` (the sibling pattern).

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `./.venv/Scripts/python.exe` | everything | yes | 3.12.10 | -- |
| pytest | tests | yes | 8.4.2 | -- |
| jsonschema | closed schemas | yes | 4.26.0 | -- |
| git (read-only verbs) | K/R proofs, `git cat-file`, `git diff --quiet` | yes | -- | `hayes_verify.demo1a_git_reader` in tests |
| Network / GitHub / credentials | nothing | not used and must not be | -- | -- |

**Missing dependencies with no fallback:** none. **Missing dependencies with fallback:** none. The guard hook denies bare `python`, `git merge-base`, `--basetemp`, concurrent pytest and the `state.*`/`roadmap.*` helpers; read tracking files directly and write them by hand.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 with `-p tests.aa4_suite_netblock` (socket block) |
| Config file | `pyproject.toml` (do not edit); `.planning/config.json` `workflow.test_command` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock tests/test_demo3_<file>.py` (one file, foreground only if seconds-scale) |
| Full suite command | three serial shards per `.planning/suite-runtime/SUITE-SHARD-PROCEDURE.md`, background, ~75-85 min each; never during planning or execution of a plan |

### Phase Requirements -> Test Map
| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| (D38-04) | tightened live_reachable rule; bytes unchanged | unit + rebuild | `... tests/test_demo3_live_reachable_rule.py tests/test_demo3_fixture_run_comparison.py` | Wave 0: new file; second exists |
| GATE-01 | request names target, List A, List B, both pre-registrations, observed figure; fidelity vs sources | unit / fidelity | `... tests/test_demo3_run_request.py` | Wave 0 |
| GATE-01 | List A is read from source text; no network import; digest bound | unit | same file, `test_the_allowlist_is_read_from_source_text_and_the_builder_imports_no_network_module` | Wave 0 |
| GATE-01 | request and draft state no run is authorized; heading `AGENT DRAFT -- NOT ADOPTED`; banned-phrase sweep | unit | same | Wave 0 |
| GATE-01 | draft is not applied to CLAUDE.md; CLAUDE.md prefix unedited | unit + negative control | `test_the_draft_amendment_is_not_applied_to_claude_md`, `test_claude_md_is_unedited_in_place` | Wave 0 |
| GATE-01 | packet carries Phase 37 figures unchanged, no agent conclusion; quotes equal sources | fidelity | `... tests/test_demo3_run_request_gate.py` | Wave 0 |
| GATE-02 | questions/options pinned, <= 4 per call, `Not ruling now` last, no recommendation | unit | same | Wave 0 |
| GATE-02 | skeleton reads NOT YET ASKED / NOT YET RULED; state NOT_PERFORMED; header never-auto-approvable | unit | same | Wave 0 |
| GATE-02 | no ruling record exists while unperformed; record bound to R, parent count 1, only the checkpoint changed, rebuild equal | structural | `... tests/test_demo3_run_request_ruling_record.py` | Wave 0 (record part post-R) |
| GATE-02 | the human ruling itself | manual-only | `checkpoint:human-verify gate="blocking"`, orchestrator's AskUserQuestion | by design not automatable |

### Sampling Rate
- **Per task commit:** the one new/edited test file, plus `tests/test_demo3_fixture_run_comparison.py` for 38-01 and `tests/test_demo3_fixture_run_file_hygiene.py` whenever that builder is touched.
- **Per wave merge:** the Phase 38 test files, `tests/test_demo2_layer_confinement.py`, `tests/test_demo3_w1_request.py`, `tests/test_suite_shard_partition.py`, and the consumption sweep `tests/test_demo1b_consumption_record.py` (it walks every tests file).
- **Phase gate:** the three shards (orchestrator, background) and `tests/test_demo0_*.py`; compare to the known 11 failures at `abbba1edb9`; no new failure id.

### Wave 0 Gaps
- [ ] `tests/test_demo3_live_reachable_rule.py` -- D38-04 RED/GREEN with disarm leg
- [ ] `tests/demo3_run_request_builder.py`, `tests/test_demo3_run_request.py` -- GATE-01 request, AST allowlist, fidelity, caps, hygiene
- [ ] `tests/demo3_run_request_gate.py`, `tests/test_demo3_run_request_gate.py` -- packet, draft, skeleton, parser, pinned questions
- [ ] `tests/demo3_run_request_ruling_builder.py`, `tests/test_demo3_run_request_ruling_record.py` -- GATE-02 binding (record half post-R)
- [ ] `tests/test_demo3_run_request_hygiene.py` (`PHASE_38_FILES`, discovery globs that do **not** match the Phase 37 ones)
- [ ] `tests/suite_shards.json` -- assign every new `test_*` file to shard-2, list sorted
- [ ] Framework install: none needed.

## Security Domain

`security_enforcement` is not set to false in `.planning/config.json`, so this section applies. This phase builds documents and tests; there is no service, auth or runtime input.

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|------------------|
| V2 Authentication | no | -- (no credential is held or used; none may be) |
| V3 Session Management | no | -- |
| V4 Access Control | yes (process) | blocking human checkpoint; orchestrator-only AskUserQuestion; CLAUDE.md § Scope |
| V5 Input Validation | yes | closed JSON schemas (`additionalProperties: false`), `STRUCTURAL_PATTERN`, quote-safe grammar for verbatim text |
| V6 Cryptography | no (digests only) | `hashlib.sha256` over raw bytes; never hand-rolled |
| V10 Malicious Code / V14 Config | yes | no new dependency; no network-capable import; byte-pinned certified files |

### Known Threat Patterns for this stack
| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Forged or inferred ruling | Spoofing/Repudiation | human checkpoint + provenance line + R-binding test (rows 1-3, 12) |
| Silent edit of pinned bytes | Tampering | digest tests and `git diff --quiet` (rows 5, 10) |
| Instruction injection through quoted weakness text | Tampering | quotes are inert markdown slices with a fidelity test and the agent-conclusion scan; no quote is executed or interpreted |
| Credential or target contact | Info disclosure | netblock, no-network-import closure test (row 8) |

## Sources

### Primary (HIGH confidence) -- read in this session
- `tests/test_aa4_suite_offline.py` lines 311-680 (the AA4 sweep, `_derive_aa4_suite_surface`, `_import_targets`)
- `tests/test_demo2_layer_confinement.py` (D35-15 sweep, `network_reach_problems`, `ORCHESTRATOR_PINS`)
- `src/hayes_verify/demo1b_github_transport.py` lines 26-210 and the `CAPABILITY_CONTROL_GATES` map
- `tests/demo3_fixture_run_comparison_builder.py`, `tests/test_demo3_fixture_run_comparison.py` (full)
- `src/hayes_verify/demo3_control_evaluators.py` lines 95-125, 250-385 (applicability stops)
- `tests/demo3_design_gate.py`, `tests/demo3_criteria_gate.py` (structure + parser), `tests/demo3_ruling_builder.py`, `tests/test_demo3_design_gate.py` (260-471), `tests/test_demo3_criteria_ruling_record.py` (full), `tests/test_demo3_pregate_refusals.py` (index)
- `tests/demo3_w1_builder.py`, `tests/test_demo3_w1_request.py`, `tests/demo3_schema_checks.py`, `tests/demo3_fixture_run_hygiene.py`, `tests/test_demo3_fixture_run_file_hygiene.py`
- `tests/test_demo1b_consumption_record.py` (sweep rules + `_reach_offenders` executed on candidate text), `tests/test_suite_shard_partition.py`, `tests/suite_shards.json`, `tests/test_lint_line_length_regression.py`, `tests/test_aa4_suite_credential_sweep.py`
- `.planning/phases/34-.../34-06-PLAN.md` (K/R protocol), `34-CHECKPOINT-DESIGN-GATE.md`, `27-REVIEW-PACKET.md`, `27-CHECKPOINT-DEMO1B-GATE.md` (read as patterns only; not re-ruled), `36-18-SUMMARY.md`, `36-19-PLAN.md`
- `.planning/phases/37-.../37-REVIEW.md`, `37-REVIEW-GAP.md`, `37-EXECUTION-RULINGS.md`, `37-SUITE-RUN.md`, `37-10-SUMMARY.md`, `37-CONTEXT.md`
- `CLAUDE.md`, `.planning/REQUIREMENTS.md`, `.planning/v4.1-DEMO1B-CONSUMPTION.json`, `.planning/v4.1-RISKMVP-REPOSITORY-ID.md`
- Measurement commands: `./.venv/Scripts/python.exe -c ...` (digests, slot/class counts, comparison figures, AST prototype, new-vs-old rule over 21 golden results, `_reach_offenders`), and two targeted pytest invocations (53 passed in 108.91 s; 4 passed in 1.02 s)

### Secondary / Tertiary
- None. No web source was consulted (D38-10).

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH -- no new package; versions measured in the venv.
- Architecture: HIGH -- every pattern read from its source file and its tests.
- Allowlist route: HIGH -- both sweeps read in full and the AST extraction run; the only residual is the A3 interpretation of List B.
- D38-04 fix: HIGH -- rule measured against all 21 golden results and the existing rebuild tests ran green.
- Gate grammar for free-text items: MEDIUM -- a real gap, with a recommended design that has not been prototyped.

**Research date:** 2026-10-11
**Valid until:** until HEAD moves any file named above; the pins (digests, line numbers cited by function name) are the early-warning signal.
