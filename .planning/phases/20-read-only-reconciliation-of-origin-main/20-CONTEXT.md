# Phase 20: Read-Only Reconciliation of origin/main - Context

**Gathered:** 2026-09-15
**Status:** Ready for planning

<domain>
## Phase Boundary

Phase 20 produces a written reconciliation record. It classifies every artifact that public `origin/main`
(`ee9aa255451591e1e64c611b2ffbcb6e60e43ede`) adds or modifies relative to this branch. It reads committed objects
only, and it runs before Phase 21 freezes any DEMO-1A contract. It also ships the named checks that back that
record:
- RECON-02: the read was read-only.
- RECON-03: the provenance gate for adoption, plus 46/34 recorded as non-authoritative.
- RECON-04: DEMO-0's scope limit is disclosed, and DEMO-0's artifacts are byte-unchanged.

**Not in this phase:**
- Copying any `origin/main` code onto this branch. That happens in Phase 22 and later (D20-11).
- Merge, checkout, fetch, cherry-pick or push. These are forbidden: start ruling Q7, CLAUDE.md § Scope.
- Re-opening or editing DEMO-0: start ruling Q8.
- Re-classifying this branch's own AA4 modules, which Phase 18 already accepted.
- Any live access.

</domain>

<decisions>
## Implementation Decisions

### Population boundary (RECON-01)

- **D20-01: The population is the whole net diff `c10105fd7f..ee9aa25545`, enumerated mechanically and pinned
  `==` by a named test.** That is 289 paths: 282 added and 7 modified. RECON-01's five named groups are classified
  in full:
  - the WS1-WS10 onboarding modules;
  - their tests and schemas;
  - the evaluator registry and families;
  - `aa4_live_evaluator.py`;
  - the AA4 authority records.

  Every other path still gets a row, and may take `not-relevant` with a one-line reason.

  **Why:** a narrow search is how an `absent` gets recorded that isn't (the D15-16 and D18-03 lesson). "Charter-relevant" is a
  judgement made per row, not a filter that decides which rows exist.

  **Measured 2026-09-15, committed objects only:** no path was added and then deleted inside the 83 commits (0
  paths touched in the range but missing from the net diff), so the net diff is the complete population. Outside the
  named groups, the diff also covers:
  - `registry/`: v1.5-v1.11 registries, rules files, and the batch/runtime specs;
  - `certifications/aa4` (11), `contracts/bindings/aa4` (2), and `contracts/contract_freeze.json` and
    `consumer_manifest.json` (both modified);
  - two modified wave2d schemas, `contract_hashing.py`, and `wave2d_targets.py`;
  - `generated/onboarding` (57), `generated/wave2d` (58), `generated/archive-assessment` (7) and
    `generated/external-review` (3);
  - 28 scripts, docs, `.gitignore` and `.gitattributes`.
  — **Reversibility:** costly — the pinned population defines the record's row identity. Phases 21, 22 and 27
  consume it.

- **D20-02: One row per path.** Each of the 289 rows cites its own commit, path and blob, as RECON-01 requires
  for each artifact. A group label is carried as descriptive metadata so a reader can collapse the generated
  outputs. Groups never replace rows.

- **D20-03: Each row records a derived presence class, measured against this branch.**
  - **The five classes, with their 2026-09-15 counts:**
    - `ABSENT` 219;
    - `TRACKED_DIFF` 19;
    - `TRACKED_SAME` 3;
    - `UNTRACKED_SAME` 38;
    - `UNTRACKED_DIFF` 10.
  - **Derived, not typed:** the class is computed by the builder, never written by hand.

  The collision rows are real:
  - `evaluator_registry.py`, three family modules, six family tests, and registries v1.6-v1.8 are byte-identical
    to untracked Wave 2D files here.
  - `aa4_live_runtime.py`, `aa4_real_evidence.py`, `aa4_run_orchestration.py` and their tests are tracked on
    both sides with different content. On origin/main they are 52, 60 and 36 lines; here they are 809, 881 and
    1334.

### Classification rules (RECON-01, amended)

- **D20-04: `reuse` follows D18-06's strict test.** The meaning of each technical state:
  - **`reuse`:** usable byte-for-byte against the DEMO-1A charter on fixtures, at a new path, with no code
    edit. Import rewrites count as an edit (see D20-12).
  - **`adapt`:** works after scoping or parameterisation. One example is removing `onboarding_checkout`'s
    `subprocess` call.
  - **`reference-only`:** its value is the design, the schema shape or the wording.
  - **`not-relevant`:** serves no charter clause.

  **Why:** a concept-transfer reading would blur reuse and adapt and make the record look more reusable than the
  code is. That is exactly the success-shaped failure REQUIREMENTS.md's organising principle names.

- **D20-05: A fifth state, `blocked-pending-authority`, is added, and it overrides `reuse` and `adapt`.** A
  pinned precedence predicate computes the final state from the technical state and an authority input. A
  mutation test proves neither input is inert (the D18-07 pattern).
  - **Scope:** any row, code or record, whose use would need authority this branch does not hold. That includes:
    - CANDIDATE and DRAFT registries;
    - everything under `contracts/authority_candidates/`;
    - issued authorizations, whatever their status text says;
    - bindings;
    - code that only works under such an authority.
  - **Still reachable:** `reference-only` and `not-relevant`. A blocked authority record can still be cited as a
    design reference.
  - **The live case this settles:** on `origin/main`,
    `contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json` reads `"status":
    "ISSUED_ACTIVE_NOT_CONSUMED"`. CLAUDE.md § Scope and the ROADMAP's Standing Scope Constraint record
    `AA4-BLUTO-ONE-RUN-002` as expired unused. The row records the artifact's own status verbatim, labelled
    non-authoritative, and cites the governing expired-unused record beside it. An artifact's self-described
    status is never read as live authority.
  - **Other measured statuses:**
    - `wave2d_evaluator_registry_v1_10.json`: `status: DRAFT`, `registry_state: CANDIDATE_FROZEN`;
    - v1.11: `DRAFT` / `CANDIDATE_RECONCILED`;
    - v1.9: `CANDIDATE_FROZEN`;
    - `ems_aa4_runtime_binding_and_governed_result_contract_1.0.0.json`: `PUBLISHED`. That is published on
      origin/main, which is not authority this branch holds; the planner decides how that input resolves, and
      must not treat origin/main's `PUBLISHED` as this branch's.
  — **Reversibility:** costly — the predicate defines every row's final value. Phase 22's adoption scope is read
  from it.

- **D20-06: RECON-01's text is amended in REQUIREMENTS.md to name five states.**
  - **What the task writes:** a dated amendment line citing this discussion (2026-09-15, D20-05). The D19-18
    precedent applies: a phase task edits the requirement so that the verifier and plan-checker test against the
    text as written.
  - **Line endings:** measured 2026-09-15, `.planning/REQUIREMENTS.md` is pure LF (262 lines, 0 CRLF). Verify
    raw bytes after the edit (see memory: the Edit tool normalizes lines in mixed-ending files).
  - **ROADMAP criterion 1:** it names the same four words. Whether it gets the same amendment is the planner's
    call. If it does, apply the same raw-byte check.

- **D20-07: The technical state is judged, with a mandatory rationale and role-typed citations.** Only the
  authority precedence (D20-05) is derived.
  - **What every row must carry:**
    - a non-empty rationale;
    - at least one `commit:path:blob` citation;
    - the charter clause the artifact serves or fails.
  - **Enforcement:** the schema rejects a row missing any of these, with a RED control.
  - **Why not derived:** "usable against the charter" is not a mechanical property of code, and crude
    signals would misclassify rows that would then need a separate override record.

- **D20-08: Only origin/main's committed blob is classified.**
  - **What sits beside it:** the presence class (D20-03), plus this branch's blob where the path is tracked here.
  - **Untracked copies:** named by path only. They are never hashed into the record as evidence, never read as
    classification input, and never modified (T-1-11).
  - **Collisions:** a collision is a fact recorded on the row, not a second classification. A same-name AA4 module
    row is never a statement about this branch's module, which Phase 18 classified and which stays accepted.

### Adoption in this phase (RECON-03)

- **D20-09: Phase 20 copies nothing from origin/main.** It classifies and builds RECON-03's enforcement, and
  nothing else.
  - **Enforcement:** a named provenance test. Any file claiming origin/main provenance must match its commit,
    path and blob, and must have its own test.
  - **Empty set:** the test proves the adoption set is empty today, with the D15-09 empty-partition treatment:
    a test that fails the moment an unregistered or mismatched adoption appears. Its RED control is a planted
    fixture adoption with a wrong blob.
  - **Who adopts:** Phases 22 and later, after Phase 21 freezes the contracts. ROADMAP Phase 22 already says it
    "adopts whatever applicability code the reconciliation classified reusable".

  **Why:** nothing should be adopted against a contract the developer has not yet reviewed.
  — **Reversibility:** reversible — a later phase adopts through the same gate.

- **D20-10: 46/34 is recorded non-authoritatively, beside DEMO-0's 0 of 80.**
  - **Source:** origin/main's `generated/onboarding/new_repository_onboarding_capability_inventory.json` records
    `supported_control_count` 46 and `unsupported_control_count` 34 against `baseline_registry_version` 1.10, and
    the v1.10 registry reads `DRAFT` / `CANDIDATE_FROZEN`.
  - **Placement:** beside DEMO-0's 0 of 80 and never as a correction of it. The two figures use different
    definitions of support: onboarding's own versus DEMO-0's ten-condition eligibility. The record says so.
  - **Enforcement:** a named check guards the wording against "correction" language. The exact wording test is
    the planner's.

- **D20-11: Future adoptions land at new `demo1a_` paths.** Example:
  `src/hayes_verify/demo1a_onboarding_applicability.py`.
  - **Why new paths:** they never collide with the 48 untracked Wave 2D files or the 19 tracked
    different-content paths, and they match the `demo0_` copy-and-scope precedent.
  - **Consequence:** imports are rewritten, so an import-bearing copy is at best `adapt` (D20-04).

- **D20-12: Provenance takes two forms, and the test checks both.**
  - **Manifest:** one tracked adoption manifest is the source of truth. Each entry records source commit,
    source path, source blob, destination path and deviations. Phase 20 creates it empty.
  - **Header:** each adopted code file also carries a short header citing its manifest entry.
  - **What the named test checks:** it recomputes each source blob from committed objects, then checks that
    manifest, headers and the on-disk adopted-file set all agree.
  - **JSON files** can't carry a header; see Claude's Discretion.

### Read-only proof (RECON-02, RECON-04)

- **D20-13: RECON-02 pins the ref and its newest reflog entry.** The named check asserts that
  `refs/remotes/origin/main == ee9aa255451591e1e64c611b2ffbcb6e60e43ede`. It also asserts that the ref's newest
  reflog entry is still the 2026-08-27 13:09:32 -0400 `fetch origin main: fast-forward`.
  - **Measured:** the ref was last moved by that fetch, and `.git/FETCH_HEAD`'s mtime matches it (Aug 27).
  - **Shared ref:** sibling worktrees share this ref, so a fetch from any of them turns the check red. That is
    correct while v4.0 forbids fetching.
  - **When v4.1 fetches legitimately,** the check is superseded by a dated record, never edited silently.
  - **All reads** address the commit by SHA, never by ref name.
  — **Reversibility:** reversible — superseded by a dated record in v4.1.

- **D20-14: The builder reads git through a copy-and-scope `demo1a_git_reader` with exactly four verbs.**
  - **Source:** it copies `stream_git_object_provider.py`'s three capability controls, with the allowlist
    pinned `==` `{cat-file, rev-parse, for-each-ref, merge-base}`. Nothing is added.
  - **Enough for the job:** tree walks use `cat-file -p <tree>`, and ancestry uses `merge-base --is-ancestor`.
  - **What the tests prove:**
    - `fetch`, `checkout`, `merge`, `cherry-pick`, `push`, `switch`, `reset` and `ls-tree` each raise before
      any subprocess call;
    - an import-closure test proves the builder never imports `subprocess` itself.
  - **Precedent:** the same D15-03 pattern `demo0_git_reader.py` used.

  **Why not add `rev-list` or `ls-tree`:** a verb allowlist alone is not read-only (CR-01), and widening a proven
  allowlist would need a separate justification for each added verb.

- **D20-15: The proof has three evidence layers, and a written disclosure of what they cannot prove.**
  - **Strong:** no `origin/main`-only commit is reachable from HEAD, and the merge base is still `c10105fd7f`.
  - **Ref:** D20-13.
  - **Moderate:** no HEAD reflog entry names `ee9aa25545` or any of the 83 origin/main-only SHAs. Measured
    2026-09-15: HEAD's reflog has 1409 entries, and none checks out, merges or cherry-picks origin/main. The
    reader has no `reflog` verb, so how the reflog is read is the planner's call (see Claude's Discretion).
  - **Disclosed as unprovable:**
    - a fetch that moved nothing;
    - an operation performed and reverted in another clone;
    - reflog expiry;
    - push, which is a remote-side fact.

  A `FETCH_HEAD` digest layer was offered and declined as prone to false reds from unrelated sibling-worktree
  activity.

- **D20-16: RECON-04's baseline is the `v3.0` tag plus literal blob ids.**
  - **File set:** the tracked files under `generated/demo/` and `docs/demo/` are pinned `==` the 10 paths
    below.
  - **Assertion:** for each path, the HEAD blob and the working-file bytes must equal both `v3.0:<path>` and a
    literal blob id written in the test, so a moved tag cannot pass silently.
  - **RED control:** a `tmp_path` copy with one byte changed.
  - **Measured 2026-09-15:** all 10 paths are clean, and their last commit `8d6d4aa104` is contained in `v3.0`.
  - **Short HEAD blobs** (the test pins the full ids):

    | Blob | Path |
    |---|---|
    | `661893f15f` | `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` |
    | `08b386b491` | `docs/demo/DEMO_0_REPORT_NARRATIVE.json` |
    | `10ee4327ec` | `generated/demo/demo_0_authority_record.json` |
    | `bd3cfd9c25` | `generated/demo/demo_0_component_reuse_matrix.json` |
    | `7120311e7f` | `generated/demo/demo_0_control_support_matrix.json` |
    | `b6b96865f2` | `generated/demo/demo_0_evaluator_code_manifest.json` |
    | `cc32613bc6` | `generated/demo/demo_0_execution_path_reconciliation.json` |
    | `9be5952caf` | `generated/demo/demo_0_external_target_criteria.json` |
    | `cf74b19a67` | `generated/demo/demo_0_runtime_gap_matrix.json` |
    | `6c4c263200` | `generated/demo/demo_0_summary.json` |

  The record also carries the Q8 disclosure: DEMO-0 reconciled this branch's tree only. Its component statuses
  `folded-into-sibling` (onboarding applicability) and `absent` (`aa4_live_evaluator`) describe this branch, not
  origin/main. That is a scope limitation, not an error, and the 2026-09-15 acceptance is not re-opened.

### Claude's Discretion

- **Record format and location.** The expected shape follows Phase 17-19 precedent: a generated JSON record
  with its own schema (`additionalProperties: false`, closed state enum), plus a rendered or authored narrative.
  The likely home is `generated/demo1a/` with the schema under `schemas/`. The layout of 46/34 beside 0 of 80
  and the placement of the DEMO-0 scope disclosure are open, within D20-10 and D20-16.
- **Named test and module names.** The only fixed name is `demo1a_git_reader` (D20-14).
- **How the HEAD and `origin/main` reflogs are read** without a `reflog` verb: for example, reading the reflog
  files as bytes. `for-each-ref` covers the ref value.
- **Provenance for adopted JSON or schema files** (no header possible): manifest-only is acceptable for those,
  as long as the D20-12 test still checks the manifest against the file set.
- **Whether ROADMAP Phase 20 criterion 1 gets the same five-state amendment as RECON-01** (D20-06).
- **How the authority input resolves** for records that read `PUBLISHED` on origin/main (D20-05).

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Governing direction and rulings
- `.planning/v4.0-MILESTONE-START-RULINGS.md`: the DEMO-1 charter (verbatim), Q1-Q6, and the § "Addendum
  2026-09-15 -- origin/main finding (Q7-Q8)", including "What Q7-Q8 say, and nothing more". This is the
  "charter clause" every row's rationale cites (D20-07).
- `.planning/REQUIREMENTS.md`: § "Read-Only Reconciliation of origin/main" (RECON-01..04, amended per D20-06),
  and § Out of Scope (merge, checkout, fetch and cherry-pick of origin/main; DEMO-0 artifacts; untracked Wave 2D
  files).
- `.planning/ROADMAP.md`: § "Phase 20: Read-Only Reconciliation of origin/main" (4 success criteria); the Phase
  21 and 22 "Depends on" lines naming Phase 20's adoption findings; § Standing Scope Constraint
  (`AA4-BLUTO-ONE-RUN-002` expired unused).
- `.planning/PROJECT.md`: the read-only reconciliation bullet, the dated "DEMO-0 scope limitation" note, and the
  Out of Scope entry for origin/main.
- `CLAUDE.md`:
  - § Threat models: every `mitigate` row must name its enforcing check, and D20-09/13/15/16 name the checks it
    needs;
  - § Environment invariants: `./.venv/Scripts/python.exe` only, and the protected worktree;
  - § Scope.

### Research and prior decisions
- `.planning/research/SUMMARY.md`: § Orchestrator Corrections, items 1 and 6 (the onboarding compiler blob
  `bd1fdc6662` on 49 refs; the full origin/main tree measurement).
- `.planning/phases/18-aa4-reuse-runtime-gap-classification/18-CONTEXT.md`:
  - D18-06: the strict reuse test, adopted as D20-04;
  - D18-07: the derived precedence with mutation kill, adopted as D20-05;
  - D18-08: copy-and-scope is not supersession;
  - D18-03: broad discovery.
- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-CONTEXT.md`: D19-18 (a phase task
  amending REQUIREMENTS.md and ROADMAP.md, with line-ending care).
- `.planning/phases/15-authority-resolution-discovery/15-CONTEXT.md`: D15-03 (copy-and-scope git reader), D15-09
  (empty-partition treatment), D15-16 (narrow-search lesson).

### Code precedents
- `src/hayes_verify/stream_git_object_provider.py:96-97`: the four-verb allowlist D20-14 copies, and its
  environment allowlist and capability controls.
- `src/hayes_verify/demo0_git_reader.py`: the copy-and-scope precedent, and its "verb allowlist alone is not
  read-only (CR-01)" docstring.
- `tests/test_demo0_review_dispositions.py`: `test_the_*_is_byte_unchanged_since_its_commit`, the
  byte-unchanged-against-a-commit pattern for D20-16.
- `tests/test_demo0_terminal_determinism.py:407`: reading an artifact's committed bytes at a named commit.

### Non-normative context
- `EMS_Hayes_Verify_User_Facing_External_Codebase_Demo_Roadmap_2026-09-09.md` (repo root, untracked):
  planning context only, by its own Part 04. It names origin/main as "public Hayes main". It authorizes nothing.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- **`stream_git_object_provider.py`:** its hardened read-only git reader (verb allowlist, rebuilt environment,
  `-c` protections) is the copy source for `demo1a_git_reader` (D20-14).
- **Phase 15 discovery machinery and Phase 18's `demo0_component_reuse_matrix.py`:** the precedent for a
  derived precedence predicate with mutation kills, and for a schema'd generated matrix.
- **`demo0_*` byte-unchanged tests:** the pattern for RECON-04's DEMO-0 pin.

### Established Patterns
- **Derived, never written:** CTRL-04, D17-12, D18-07. Here it applies only to the authority precedence and
  the presence class. The technical state is judged (D20-07).
- **Empty partition backed by a failing-when-populated test** (D15-09): used for the empty adoption set (D20-09).
- **RED-first controls:** every named check ships with its observed RED control.
- **Sequential waves:** concurrent pytest is unsafe here (the fixed `--basetemp`). Background any pytest run
  longer than a minute (executor watchdog).

### Integration Points
- **Phase 21:** the record's reuse findings are an input to the contracts review gate.
- **Phase 22 and later:** adopt through the D20-12 manifest and the named provenance test, at `demo1a_` paths.
- **Phase 27:** the certification package cites the reconciliation record.

### Hazards specific to this phase
- **Name collisions:** 48 population paths collide with protected untracked Wave 2D files. A builder that
  resolves a path against the working tree instead of `ee9aa25545:<path>` would silently classify the wrong bytes.
- **Coupling:** `onboarding_orchestrator.py` imports 9 sibling onboarding modules plus
  `hayes_verify.contracts.ContractBundle` and `evaluator_families.test_quality`, which differs from the untracked
  copy here.
  - `onboarding_checkout.py` and `onboarding_orchestrator.py` call `subprocess`.
  - `onboarding_bundle.py` uses `shutil`.
  - `onboarding_classification.py` and `onboarding_applicability.py` import `jsonschema`, which is already a
    dependency here; `pyproject.toml` dependencies are identical on both sides.
- **Stale status text:** the issued_002 authorization's own status text is stale relative to the governing
  record (D20-05).

</code_context>

<specifics>
## Specific Ideas

- Every "X doesn't exist" claim in the record must be checked across refs (`for-each-ref` plus
  `rev-parse <ref>:<path>`), not HEAD alone. The origin/main finding itself came from a claim that was true only
  for one branch.
- The builder must classify `ee9aa25545:<path>` bytes, never working-tree bytes. Several population paths have
  byte-identical or divergent untracked twins on disk.

</specifics>

<deferred>
## Deferred Ideas

- **Supersession of the D20-13 ref pin when a fetch is legitimately authorized.** This belongs to v4.1
  (DEMO-1B) or whichever later authorization permits a fetch, and it is recorded there by a dated record.
- **Actual adoption of any `origin/main` code.** This belongs to Phases 22 and later, through the D20-12 gate.

</deferred>

---

*Phase: 20-read-only-reconciliation-of-origin-main*
*Context gathered: 2026-09-15*

---

## Addendum 2026-09-15 (plan-phase) -- D20-17: presence-class comparison stays within the four verbs

**Why this addendum exists.** 20-RESEARCH.md § Pitfall 1 found that D20-03's `UNTRACKED_SAME` /
`UNTRACKED_DIFF` split cannot be computed by a raw-byte comparison in this repository:
`core.autocrlf=true` makes it misclassify 24 of the 48 untracked rows (14/34 instead of 38/10). The
researcher proposed adding `git hash-object` in a separate helper module, which would put a fifth git
verb in the phase's code beside D20-14's "nothing is added".

**Orchestrator measurement (agent inference, recorded as such).** A read-only probe over all 289
population rows compared three methods on the 48 untracked rows: raw bytes (14 same / 34 diff),
working bytes with CRLF→LF normalisation compared to the `cat-file blob` bytes of `ee9aa25545:<path>`
(38 / 10), and `git hash-object -- <path>` compared to the origin blob id (38 / 10). The normalised
comparison disagreed with `hash-object` on **0** rows, and the full class counts reproduced D20-03
exactly (ABSENT 219, TRACKED_DIFF 19, TRACKED_SAME 3, UNTRACKED_SAME 38, UNTRACKED_DIFF 10).

**Developer ruling, obtained 2026-09-15 by AskUserQuestion during `/gsd-plan-phase 20`.** Question
asked, verbatim: "D20-14 pins demo1a_git_reader to exactly {cat-file, rev-parse, for-each-ref,
merge-base}. With core.autocrlf=true, a raw-byte compare mislabels 24 of the 48 untracked collision
rows. How should the builder decide UNTRACKED_SAME vs UNTRACKED_DIFF?" Option selected, verbatim:
**"CRLF→LF compare (Recommended)"**. Options not selected: "Separate hash-object helper", "Widen the
reader's allowlist".

- **D20-17: The presence class is decided in memory by comparing the working-file bytes, after CRLF→LF
  normalisation, against the origin blob bytes read through `demo1a_git_reader`'s `cat-file`.**
  - `demo1a_git_reader`'s allowlist stays pinned `==` the four D20-14 verbs. No `hash-object` helper
    module is created in shipped code.
  - Nothing about an untracked file is hashed or persisted into the record (D20-08 holds); only the
    derived class is recorded.
  - The pinned five-class counts are the guard that the normalisation rule is still right. A test may
    additionally cross-check the rule against `git hash-object` from test code only, as the Phase 19
    byte-unchanged tests already shell out to git from tests.
  - The option this ruling did not choose is not re-offered by planning agents; a later change needs
    a fresh developer ruling.

---

## Addendum 2026-09-15 (plan-check) -- D20-18: the scope of D20-17, as adjudicated

**What raised it.** The `gsd-plan-checker` gate over the ten Phase 20 plans returned exactly one
BLOCKER (`context_compliance`, plan 20-04 Task 1): `src/hayes_verify/demo1a_adoption_manifest.py`
exports `git_blob_id(data: bytes) -> str`, a pure-Python SHA-1 over `blob <len>\0` plus the bytes.
The checker read D20-17's "no `hash-object` helper module is created in shipped code" as forbidding
any shipped computation of a git blob id, whatever the mechanism.

**Orchestrator verification (agent inference, recorded as such).** The function runs no git
subprocess and adds no git verb. It is applied to `demo1a_`-namespace files only, to detect a file
whose normalised bytes equal an origin population blob with no manifest entry
(`UNREGISTERED_BYTE_COPY_OF_ORIGIN_BLOB`, RECON-03's adoption gate). It is never applied to an
untracked origin twin and is not part of the presence-class computation D20-17 governs.

**Developer ruling, obtained 2026-09-15 by AskUserQuestion during `/gsd-plan-phase 20`.** Option
selected, verbatim: **"Narrow: allow it (Recommended)"** -- "D20-17 governs the presence class and
the four-verb reader. `git_blob_id` adds no git verb, never touches an untracked origin twin, and
serves RECON-03's adoption gate." Options not selected: "Broad: send back to planner", "Broad, and
drop the check".

- **D20-18: D20-17's prohibition is scoped to the presence-class computation and to
  `demo1a_git_reader`'s verb allowlist.** It does not forbid a shipped, subprocess-free blob-id
  computation over `demo1a_`-namespace files serving a different requirement.
  - `demo1a_git_reader`'s allowlist remains pinned `==` the four D20-14 verbs. No shipped module
    invokes `git hash-object`.
  - `git_blob_id` stays in `src/hayes_verify/demo1a_adoption_manifest.py`, pinned by
    `tests/test_demo1a_adoption_manifest.py::test_the_git_blob_id_function_agrees_with_git_hash_object`.
  - The plan-checker BLOCKER is adjudicated as a false positive on this reading. It was not
    discarded, and it was not settled by an agent: this entry is the record of the ruling given.
  - A future reviewer re-raising it should read this entry first, exactly as CLAUDE.md § "Never
    re-open a genuinely-performed checkpoint" requires.
