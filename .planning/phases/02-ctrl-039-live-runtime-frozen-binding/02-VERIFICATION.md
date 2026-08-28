---
phase: 02-ctrl-039-live-runtime-frozen-binding
verified: 2026-08-28T22:59:45Z
status: passed
score: 5/5 must-haves verified
overrides_applied: 0
re_verification:
  round: 2
  previous_status: passed
  previous_score: 5/5
  previous_verified: 2026-08-28T21:24:11Z
  previous_head: f69cfe9a33
  head: 872eb9996f
  trigger: >-
    The advisory code-review gate (02-REVIEW.md) found three critical defects after the initial
    verification passed. All three, plus the root cause under CR-01, were fixed in three commits.
    This round re-verifies the five success criteria and independently falsifies each fix.
  scope:
    - "Re-run every criterion-proving test"
    - "Construct each defect input independently and observe the governed stop fire"
    - "Spot-check the new gates for non-vacuity by neutralising the controls they guard"
    - "Confirm no tier-2 regression and PRIMARY_REASON_PRECEDENCE unchanged"
    - "Re-confirm scope compliance and the protected-worktree baseline"
  gaps_closed:
    - "CR-01 -- whitespace-only committed field yields READY_STATIC with identity_collision PASS"
    - "CR-02 -- ambient GIT_DIR redirects the frozen tuple to any repository with clean codes"
    - "CR-03 -- injected core.fsmonitor makes the allowlisted `status` verb execute a program"
    - "WR-04 -- the binding artifact's own schema is inert on the reconstruction path"
  gaps_remaining: []
  regressions: []
  suite: "292 passed (was 246)"
human_gates_satisfied:
  - gate: "02-06-PLAN.md Task 2 -- checkpoint:human-verify, gate=blocking"
    disposition: PERFORMED
    ruling_recorded: "approved"
    corroboration: "I read them end to end"
    ruled_on: 2026-08-28
    note: >-
      Ruling obtained interactively from the developer and recorded verbatim in 02-06-SUMMARY.md
      § Task 2. Not re-opened, not re-ruled, and not treated as suspect by either verification
      round. A prior subagent flagged this as fabricated; that was a false positive arising
      because the ruling was relayed into that subagent's prompt and so appeared nowhere in its
      own transcript.
outstanding_review_findings: # Deliberately out of scope for this fix pass -- not gaps
  - "WR-01, WR-02, WR-03, WR-05, WR-06, WR-07"
  - "WR-08 part 2 (cwd=/shutil.which PATH resolution; the timeout half is done)"
  - "IN-01 through IN-05"
---

# Phase 2: CTRL-039 Live Runtime & Frozen Binding — Verification Report

**Phase Goal:** Operator can produce a frozen local binding object for the immutable AA4 target
tuple, reconstructed from committed Git objects, and a live environment source for CTRL-039 that
stays separately identified from that binding — with governed stops on revision mismatch, non-GET
requests, and reviewer/operator identity collision.

**Status:** passed — **5/5** truths verified at both rounds.

| Round | Verified | HEAD | Suite | Status |
|---|---|---|---|---|
| 1 (initial) | 2026-08-28T21:24:11Z | `f69cfe9a33` | 246 passed | passed, 5/5 |
| 2 (re-verification, this round) | 2026-08-28T22:59:45Z | `872eb9996f` | **292 passed** | passed, 5/5 |

Every command in both rounds was run with `./.venv/Scripts/python.exe` from the repository root,
per `CLAUDE.md` § Environment invariants (threat T-1-28). No `git clean`, `reset`, `stash`,
`checkout --`, `ruff --fix`, or repo-wide lint was run in either round (T-1-11).

---

# Round 2 — Re-verification After the Code-Review Fixes

The round-1 verdict below is preserved unchanged. This section records what changed, and what this
verifier independently established rather than accepted.

## What changed

Three commits, all landing after round 1:

| Commit | Finding | Change |
|---|---|---|
| `f27da92fae` | CR-01 | Committed-field guards `.strip()`-guarded instead of bare truthiness. 29 new fixtures. |
| `5c04721694` | CR-02, CR-03 | `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES`, `repository_root_confirmed`, `timeout=30`. 4 new gates. |
| `872eb9996f` | WR-04 | The binding schema's value constraints restated as pure predicates on the reconstruction path, with an equivalence gate. 13 new gates. |

The three commits touch exactly four files: `src/hayes_verify/aa4_live_runtime.py`,
`src/hayes_verify/aa4_git_object_provider.py`, `tests/test_aa4_live_runtime.py`,
`tests/test_aa4_git_object_provider.py`. No plan, schema, or configuration file was modified.

## Success criteria — re-run at HEAD `872eb9996f`

| # | Truth | Status | Evidence observed this round |
|---|---|---|---|
| 1 | Frozen binding captures exactly the target tuple, reconstructed from local Git objects, not from a narrative document or caller parameter | VERIFIED | `test_frozen_binding_matches_target_tuple` PASSED. Re-closed independently: a throwaway repo in the scratchpad committed `REPO-111`/`committed-reviewer`, then the *working copy* diverged to `REPO-222`/`worktree-reviewer`. Reconstruction returned the committed values, `binding_source_ref="HEAD"`, and independently flagged `RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT`. Signature re-checked: no parameter of `build_ctrl039_runtime_binding` accepts any tuple element. |
| 2 | Code inspection **and** fixture test confirm the live environment source and the frozen binding are distinct constructs, never conflated | VERIFIED | Three distinctness tests PASSED. Code re-inspected at HEAD: module-level mutable containers = NONE; the ten names WR-04 added are all `str`/`int`/`tuple`; Binding∩LiveSource, Binding∩Request, LiveSource∩Request all empty; a `FrozenTargetBinding` **subclass** is still refused by `describe_frozen_target_binding`; the live source still retains no callable. Human half ruled on in round 1 and not re-opened. |
| 3 | Fixture test proves a governed stop naming the mismatch on revision divergence | VERIFIED | `test_revision_mismatch_blocks_with_named_reason` PASSED. |
| 4 | Fixture test proves the runtime rejects a non-GET evidence request | VERIFIED | `test_non_get_request_rejected` PASSED across all 6 parametrizations. |
| 5 | Fixture test proves a named block when the CTRL-039 reviewer identity and the operator identity resolve to the same value | VERIFIED | `test_operator_reviewer_collision_blocks` PASSED across all 5 parametrizations. Re-closed against the literal reviewer of record: with a valid tuple and `operator == "jo2082"`, the record is `BLOCKED / RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION`. |

**Score: 5/5.** No criterion regressed.

## The fixes are real — independent falsification

The SUMMARY and commit messages were not accepted as evidence. For each finding this verifier
constructed the defect input itself and ran it through **both** the fixed module at HEAD and the
pre-fix module extracted from `f69cfe9a33` into the scratchpad, in the same process, with all type
identities preserved. A real fix must flip the verdict.

### CR-01 / WR-04 — differential over 19 constructed inputs

| Constructed input | FIXED (HEAD) | PRE-FIX (`f69cfe9a33`) |
|---|---|---|
| **blank reviewer, operator IS the reviewer of record** | `BLOCKED` / `RUNTIME_BINDING_ARTIFACT_UNPARSABLE` / collision=FAIL | `READY_STATIC` / `None` / **collision=PASS** |
| tab-only reviewer, operator IS reviewer | `BLOCKED` / UNPARSABLE / FAIL | `READY_STATIC` / `None` / **PASS** |
| newline-only reviewer, operator IS reviewer | `BLOCKED` / UNPARSABLE / FAIL | `READY_STATIC` / `None` / **PASS** |
| blank committed revision | `BLOCKED` / UNPARSABLE | `BLOCKED` / **`RUNTIME_TARGET_REVISION_MISMATCH`** (tier-2 inversion) |
| blank scope / registry / repository identity | `BLOCKED` / UNPARSABLE | `READY_STATIC` / `None` |
| revision `"not-a-sha"` | `BLOCKED` / UNPARSABLE | `BLOCKED` / **`RUNTIME_TARGET_REVISION_MISMATCH`** |
| revision uppercase-hex, or 39 hex chars | `BLOCKED` / UNPARSABLE | `READY_STATIC` / MISMATCH |
| lowercase scope | `BLOCKED` / UNPARSABLE | `READY_STATIC` / `None` |
| registry `"REPO-1"`, `"ACME-001"` | `BLOCKED` / UNPARSABLE | `READY_STATIC` / `None` |
| repository identity without `/` | `BLOCKED` / UNPARSABLE | `READY_STATIC` / `None` |
| reviewer 200 chars, or containing `@` | `BLOCKED` / UNPARSABLE | `READY_STATIC` / `None` |
| five violations at once + extra root key | `BLOCKED` / UNPARSABLE | `BLOCKED` / MISMATCH |
| **CONTROL** valid tuple, distinct operator | `READY_STATIC` / `None` | `READY_STATIC` / `None` |
| **CONTROL** valid tuple, operator IS reviewer | `BLOCKED` / COLLISION | `BLOCKED` / COLLISION |

**17 of 19 verdicts changed; both controls unchanged in both directions.** CR-01 reproduced exactly
as reported — a whitespace-only committed `reviewer_identity` produced `READY_STATIC` with a
*verified non-collision* while the operator was the reviewer of record. WR-04 reproduced too, and
is not subsumed by CR-01: `"not-a-sha"` and uppercase-hex survive `.strip()` and were reached only
by the schema predicates. Both are closed. The two controls prove the fix is not blocking
unconditionally.

### CR-02 — ambient `GIT_DIR` redirect

A victim repo and a decoy repo were built in the scratchpad, each with its own committed binding
artifact. The provider was constructed with `repository_root = VICTIM` and invoked with ambient
`GIT_DIR`/`GIT_WORK_TREE` pointing at the DECOY.

| Configuration | Reconstructed from |
|---|---|
| **as shipped** (all three controls active) | `reviewer='victim-reviewer' repo='Victim/repo'` — redirect closed |
| env allowlist neutralised (control 1 off) | `parse_error='REPOSITORY_CONFINEMENT_FAILED'`, no binding — control 3 catches it |
| env allowlist **and** confinement neutralised | `reviewer='decoy-reviewer' repo='Decoy/repo'`, `parse_error=None` — **the vulnerability is real** |
| controls restored | `reviewer='victim-reviewer'` |

The child git's environment was inspected directly: `ALLOWED_GIT_ENV_NAMES` admits **no** `GIT_*`
name, and the 16 keys actually passed are `PATH`, `PATHEXT`, `SYSTEMROOT`, `WINDIR`, `COMSPEC`,
`TEMP`, `TMP`, `HOME`, `HOMEDRIVE`, `HOMEPATH`, `USERPROFILE`, `APPDATA`, `LOCALAPPDATA`,
`PROGRAMDATA`, plus the two the module sets itself.

### CR-03 — injected `core.fsmonitor` executing a program

Three injection vectors were tried against the allowlisted `status` verb, each writing a marker
file if the program ran.

| Vector | Both controls OFF | As shipped |
|---|---|---|
| `sh <script>` | **marker written** | not written |
| bare script path | **marker written** | not written |
| `sh -c` inline | **marker written** | not written |

Single-layer neutralisation, using the vector that fired:

| Configuration | Program executed |
|---|---|
| env allowlist OFF, `-c` overrides ON | no |
| env allowlist ON, `-c` overrides OFF | no |
| both OFF | **yes** |

The vector is real and reproduces in this environment; each of the two controls independently
closes it. `UnsupportedGitVerbError` was never raised on any path, confirming CR-03's central
point — the verb allowlist bounds the verb, not the capability. `GIT_SUBPROCESS_TIMEOUT_SECONDS`
is `30` and reaches `subprocess.run` (WR-08 part 1).

## The new gates are non-vacuous — independently spot-checked

The developer's neutralisation results were not taken on trust. Each guard was reverted **in
memory** (never on disk; the worktree was never modified) and the suite re-run.

| Guard reverted | Gates that fail |
|---|---|
| `.strip()` only (CR-01 clause), predicates kept | **0** — see Finding 1 |
| schema predicates only (WR-04), `.strip()` kept | **12 failed, 93 passed** — matches the reported 12 |
| both (full pre-fix guard) | **41 failed, 64 passed** — 12 + **29**, matching the reported 29 |

| Control neutralised | `ambient_git_dir` | `injected_fsmonitor` | `confinement_failure` | `git_env_allowlist` |
|---|---|---|---|---|
| none (as shipped) | PASS | PASS | PASS | PASS |
| env allowlist | **FAIL** | PASS | PASS | **FAIL** |
| `-c` overrides | PASS | PASS | PASS | PASS |
| env allowlist + overrides | **FAIL** | **FAIL** | PASS | **FAIL** |
| confinement | PASS | PASS | **FAIL** | PASS |
| all three | **FAIL** | **FAIL** | **FAIL** | **FAIL** |

This reproduces the developer's report exactly: the redirect gate fails when the env allowlist is
removed, and the fsmonitor gate fails when both the allowlist and the `-c` overrides are removed.
None of the four gates **skipped** in this environment — their positive controls fired, so each is
proving a vector that actually works here rather than passing on a vector that failed to reproduce.

**Anti-drift gate, independently mutated.** `test_runtime_value_constraints_match_the_schema`
reads the schema file's five regexes and asserts predicate/regex equivalence over a 34-entry
corpus, plus a both-verdicts corpus check. Widening `_is_well_formed_revision` to accept uppercase
hex made it fail with a precise message naming the field, the pattern, and the disagreeing value.
Separately, on this verifier's own 47-entry corpus, all five predicates agreed with
`re.fullmatch` of the schema's own patterns with **zero** disagreements — the restatement is
faithful.

## Tier discipline — no regression

- `PRIMARY_REASON_PRECEDENCE` is **byte-identical** to `f69cfe9a33`; `ALL_REASON_CODES` likewise.
  Both compared directly against the pre-fix module object in the same process.
- `RUNTIME_BINDING_ARTIFACT_UNPARSABLE` remains at index 5 — inside the could-not-verify group
  (entries 1–10), so it outranks every verified-and-failed code.
- All **17** constructed defect inputs route to that tier-1 code. **Zero** produced a tier-2
  verified-and-failed `primary_reason`. The fixes did not merely relabel a failure; the pre-fix
  module produced tier-2 `RUNTIME_TARGET_REVISION_MISMATCH` on three of them, which the fix
  corrects to tier 1 — the D-11 inversion Phase 1's Finding A named.

## Scope compliance — unchanged

**Verdict: COMPLIANT.** Swept the four changed files:

- **Network — none.** No `requests`, `urllib`, `http.client`, `socket`, `httpx`, `aiohttp`,
  `api.github.com`, `urlopen`, `ls-remote`, `clone`, or `pull`. The single `gh api` hit is the
  pre-existing docstring at `tests/test_aa4_live_runtime.py:790` describing what
  `github_collectors.py` does **not** enforce; it invokes nothing.
- **Persistence — none in `src/`.** Zero write-shaped calls in either source module. The only
  write sites are in `tests/test_aa4_git_object_provider.py` (lines 245, 246, 304, 309, 336), all
  building or cleaning the decoy fixture, all rooted at `tmp_path`.
- **Dispatch / activation — none.** The runtime still imports **nothing** but `__future__` and
  `typing` (verified by AST over every import statement) and does not import the provider.
  `assert_pure` — the launcher's own analyser — accepts the runtime and correctly **rejects** the
  provider (`disallowed imports: ['json', 'os', 'pathlib', 'subprocess']`), so the gate is
  non-vacuous at HEAD.
- **New `os` import in the provider is confined.** `os` appears on exactly two lines: the import,
  and `os.environ.items()` inside `_git_env`. No `os.system`, `os.popen`, `os.remove`, or
  `os.execv`.
- **Debt markers — none.** Zero `TBD`, `FIXME`, or `XXX` across all four changed files.
- **Scoped lint clean.** `ruff check` on exactly the four changed files: `All checks passed!`
  No repo-wide lint was run (T-1-11).

**Test-created git repositories.** `tests/test_aa4_git_object_provider.py` builds decoy repos in
`_decoy_repo(tmp_path)`. `pyproject.toml` sets `addopts = "--basetemp=.pytest-temp"`, so they
materialise at `C:\temp\standars\hayes-verify\.pytest-temp\<test-name>\decoy` — gitignored
(`.gitignore:9`). Confirmed: the protected worktree is never a decoy's `repository_root`; no test
writes to any tracked path; and a filesystem sweep for files modified during this verification
found nothing outside `.pytest-temp/`, `.ruff_cache/`, and the four files the fix commits wrote.
See Finding 3 on the docstring's wording.

## Protected-worktree baseline

| Metric | Expected | Observed |
|---|---|---|
| Modified tracked paths | 8 (7 Wave 2D + `.planning/STATE.md`) | **8** ✓ |
| Untracked paths | 250 (248 Wave 2D + `02-REVIEW.md` + `02-VERIFICATION.md`) | **250** ✓ |
| Wave 2D protected paths | all 7 present, unchanged | all 7 present ✓ |
| Phase source/test files vs `HEAD` | clean | clean ✓ |

The three fix commits touched none of the seven Wave 2D paths. No `git clean`, `reset`, `stash`,
or `checkout --` was run; no `ruff --fix`; no repo-wide lint.

## Suite and lint

| Check | Command | Result |
|---|---|---|
| Full suite | `./.venv/Scripts/python.exe -m pytest -q` | **292 passed in 7.22s**, 0 failed, 0 skipped, 0 xfail |
| Five phase test files | same, scoped | **155 passed** (was 109) |
| Criterion tests | `pytest -v <8 named tests>` | **17 passed** (with parametrizations) |
| Provider tests, skip report | `pytest tests/test_aa4_git_object_provider.py -rs` | **23 passed**, no skips |
| Scoped lint | `ruff check <4 changed files>` | All checks passed |

## Round-2 Findings

None blocking. All are informational; the phase goal is achieved.

**1. CR-01's `.strip()` clause now has no gate that discriminates it (Info).**
Reverting `.strip()` alone, with WR-04's predicates in place, leaves the suite fully green
(105 passed, 0 failed). All five schema predicates already reject whitespace-only values, so the
29 CR-01 fixtures are non-vacuous against the *combined* guard but not against the `.strip()`
clause specifically. The commit message's "all 29 fail against the pre-fix guard" was true at
`f27da92fae`'s baseline and this verifier confirmed it there (41 = 29 + 12 with both reverted);
it is no longer true at HEAD. The defect is closed either way — WR-04 subsumes it — so this is
defence-in-depth redundancy, not a hole. It is recorded because `CLAUDE.md` asks that a control
name the check that would fail if it regressed, and this one currently has none.

**2. The anti-drift gate's oracle is `re.match`, not `re.fullmatch` (Info).**
Python's `$` also matches before a trailing newline, so `re.match(r"^REPO-[0-9]{3}$", "REPO-001\n")`
is truthy while the predicate returns `False`. The 34-entry corpus contains no trailing-newline
entry, so the gate passes today. Were one added, the gate would fail on a case where the runtime
is **stricter** than the schema — the fail-closed direction. No action needed; noted so the
divergence is on the record rather than discovered later as a surprise.

**3. `_decoy_repo`'s docstring says "Never under `REPOSITORY_ROOT`" — literally inaccurate (Info).**
`--basetemp=.pytest-temp` is relative and resolves from the rootdir, so `tmp_path` is under
`REPOSITORY_ROOT`. The substantive protections all hold: the directory is gitignored, no decoy is
ever at a tracked path, the protected worktree is never a decoy's `repository_root`, and no write
outside `.pytest-temp/` was observed. Since `CLAUDE.md` treats a module docstring as an auditable
control, the wording is worth narrowing to "never at a tracked path; pytest's gitignored
`.pytest-temp/` only".

**4. Known review findings remain open, as scoped (Info, not gaps).**
Re-confirmed still in their reported state, neither fixed nor newly broken: WR-01, WR-02, WR-03,
**WR-05** (blank `path` → `READY_STATIC`; blank `method` → tier-2 `..._METHOD_REFUSED` where
could-not-verify is correct — the same `.strip()` conflation class as CR-01, in the
evidence-request guard), WR-06 (`BINDING_SOURCE_REF` still never compared), WR-07, **WR-08 part 2**
(no `cwd=`, no `shutil.which`; the `timeout` half is done), and IN-01 through IN-05. Note that the
one surviving tier-2 conflation is WR-05's, on the evidence-request guard — a path none of these
three fixes touched. Tier discipline on the reconstruction path the fixes *did* touch is clean.

**5. Round-1 findings carried forward (Info).** The `fixture-reviewer` composition under D2-04 and
the `REPO-001` needle omission from `_TARGET_LITERALS` are unchanged and remain non-issues; see
round 1 below.

## Human Gate

Unchanged and **not re-opened**. Plan 02-06 Task 2's `checkpoint:human-verify` was performed and
ruled on by the developer on 2026-08-28 (`approved`, plus `I read them end to end`), recorded
verbatim in `02-06-SUMMARY.md` § Task 2. This round did not re-rule it, did not author any part of
it, and does not treat it as suspect. The three fixes changed no code the ruling covered in a way
that would invalidate it: criterion 2's distinctness properties were re-verified mechanically above
and all still hold. **No new human verification items.**

## Round-2 Gaps Summary

None. All five criteria hold at HEAD `872eb9996f`. All four defects are closed, each confirmed by a
defect input this verifier constructed and ran rather than by a test name. The new gates are
non-vacuous, confirmed by neutralising each guarded control in turn and observing the specific gate
fail. Tier discipline is intact and the precedence ordering is byte-identical. Scope compliance and
the protected-worktree baseline are unchanged.

---

# Round 1 — Initial Verification (preserved unchanged)

**Verified:** 2026-08-28T21:24:11Z
**HEAD:** `f69cfe9a33` (branch `planning/aa4-d8-milestone`)
**Status:** passed — 5/5

## Goal Achievement

### Observable Truths (ROADMAP Success Criteria)

| # | Truth | Status | Evidence |
|---|-------|--------|----------|
| 1 | Fixture test proves the frozen binding captures exactly the target tuple, reconstructed from local Git objects, not from a narrative document or caller parameter | VERIFIED | `test_frozen_binding_matches_target_tuple` PASSED — injects the **real** `GitObjectSnapshotProvider`, asserts all four tuple values plus `reviewer_identity` and `binding_source_ref == "HEAD"`. Corroborated by an independent falsification (below). |
| 2 | Code inspection **and** fixture test confirm the live environment source and the frozen binding are distinct constructs, never conflated — no shared mutable state, no silent substitution | VERIFIED | `test_binding_and_live_source_are_not_interchangeable`, `test_binding_and_live_source_share_no_mutable_state`, `test_passing_a_binding_as_the_live_source_blocks_by_name` all PASSED. Independent code inspection performed by this verifier (below), plus the developer's recorded human ruling. |
| 3 | Fixture test proves a governed stop naming the mismatch when a supplied revision differs from the frozen binding | VERIFIED | `test_revision_mismatch_blocks_with_named_reason` PASSED. Live spot-check against the real binding: `state=BLOCKED`, `primary_reason=RUNTIME_TARGET_REVISION_MISMATCH`. |
| 4 | Fixture test proves the runtime rejects a non-GET evidence request within the collector's GET-only constraint | VERIFIED | `test_non_get_request_rejected` PASSED across 6 parametrizations (POST/PUT/DELETE/PATCH/HEAD/`get`). Live spot-check: `primary_reason=RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED`, `permitted_methods=['GET']`. |
| 5 | Fixture test proves the runtime blocks with a named reason when the CTRL-039 reviewer identity (`jo2082`) and the operator identity resolve to the same value | VERIFIED | `test_operator_reviewer_collision_blocks` PASSED across 5 parametrizations. Closed against the literal `jo2082` reviewer of record by an independent out-of-repo check (below). |

**Score: 5/5 truths verified.**

### Independent Falsification Evidence

The bar set by `CLAUDE.md` is "name the executable check and run it", not "the record says so".
Beyond re-running the phase's own tests, this verifier constructed independent checks that would
fail if the claimed properties did not hold.

**Criterion 1 — reconstruction really reads committed Git objects, not the working tree.**
A throwaway repository was created in the scratchpad (never touching the protected worktree), a
binding artifact committed with `COMMITTED-REG`, and the *working copy* then diverged to
`WORKTREE-REG`. `reconstruct_frozen_target_binding` against the real provider returned:

```
registry identity reconstructed : COMMITTED-REG
revision reconstructed          : 1111111111111111111111111111111111111111
reviewer reconstructed          : committed-reviewer
source ref                      : HEAD
codes                           : ['RUNTIME_BINDING_ARTIFACT_WORKTREE_DRIFT']
worktree_matches_head           : False
```

The committed values won over the divergent working-tree values, and the drift was independently
flagged. This is decisive for RUNTIME-03 and for criterion 1's "rather than accepted from a
narrative document".

**Criterion 5 — closed against the real reviewer of record.** The phase's own collision test uses
the synthetic `fixture-reviewer`, because decision D2-04 confines the literal `jo2082` to the single
pinning test. Criterion 5 is therefore satisfied in the phase suite by composition (pinning test
proves the reviewer of record is `jo2082`; mechanism test proves collision blocks). To close the
criterion exactly as worded, this verifier ran the real binding through the runtime out-of-repo:

```
C5 collision(jo2082)   state= BLOCKED  primary= RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION
C5 collision(JO2082  ) state= BLOCKED  primary= RUNTIME_OPERATOR_REVIEWER_IDENTITY_COLLISION
C5 leak check: reviewer literal absent from record -> True
```

**Non-vacuity baseline.** The same real binding with a distinct operator, matching revision and
`GET` yields `state=READY_STATIC, primary_reason=None`. Without this control, an implementation
that blocked unconditionally would satisfy criteria 3, 4 and 5 vacuously. The phase supplies this
control itself as `test_compliant_inputs_yield_ready_static` (PASSED).

### Criterion 2 — Code Inspection Half (performed by this verifier)

`src/hayes_verify/aa4_live_runtime.py` was read in full (669 lines). Machine-confirmed:

```
module-level MUTABLE containers : NONE
FrozenTargetBinding fields  : 7 fields
LiveEnvironmentSource fields: 4 fields
field overlap Binding/LiveSource : set()
field overlap Binding/Request    : set()
field overlap LiveSource/Request : set()
dispatcher stored in live source?: False
```

- **Distinct constructs.** Three `NamedTuple` types with pairwise-disjoint field names. Neither is
  structurally substitutable for the other.
- **No shared mutable state.** Every module-level name is a `Final` str or tuple; `_MESSAGES` is a
  tuple of tuples; `detail_by_code` is function-local. `NamedTuple` instances are immutable and
  carry no `__dict__`.
- **No silent substitution.** `describe_frozen_target_binding` / `describe_live_environment_source`
  test **exact type identity** (`type(value) is X`) — a subclass or same-shaped anonymous tuple is
  refused — and return a named refusal code that propagates to `BLOCKED` via `_check_request_method`.
- **No route to dispatch.** `build_live_environment_source` stores only `dispatcher is not None`,
  never the callable itself, so the live source cannot become a dispatch route. Confirmed above:
  no callable is retained.

The human half of this criterion was ruled on by the developer and is recorded verbatim in
`02-06-SUMMARY.md` § Task 2. See "Human Gate" below.

### Required Artifacts (Levels 1–4)

All ten Phase 2 files exist, are substantive, are wired, and carry flowing data. All ten are clean
against `HEAD` (no uncommitted drift).

| Artifact | Lines | Status | Wiring / data flow |
|---|---|---|---|
| `schemas/aa4_ctrl039_target_binding.json` | 11 | VERIFIED | The committed tuple of record; read at `HEAD` by the provider. |
| `schemas/aa4_ctrl039_target_binding.schema.json` | 33 | VERIFIED | Shape-only by design (D2-02); `additionalProperties: false` at both levels. |
| `schemas/aa4_governed_result.schema.json` | 111 | VERIFIED | Every asserted record validated against it before field assertions. |
| `src/hayes_verify/aa4_git_object_provider.py` | 137 | VERIFIED | Sole impure module; injected into the runtime, never imported by it. |
| `src/hayes_verify/aa4_live_runtime.py` | 669 | VERIFIED | Pure; import closure exactly `{__future__, typing}`. |
| `tests/test_aa4_ctrl039_target_binding_schema.py` | 103 | VERIFIED | Conformance plus malformation negatives. |
| `tests/test_aa4_git_object_provider.py` | 166 | VERIFIED | Allowlist ordering proved by sentinel. |
| `tests/test_aa4_governed_result_schema.py` | 168 | VERIFIED | Includes stray-token-key rejection negative control. |
| `tests/test_aa4_live_runtime.py` | 725 | VERIFIED | Behavioural suite for RUNTIME-01..06. |
| `tests/test_aa4_live_runtime_purity.py` | 318 | VERIFIED | Structural gates; non-vacuity independently confirmed. |

> **Round-2 note.** Four of these files grew with the fixes: `aa4_live_runtime.py` 669 → 761,
> `aa4_git_object_provider.py` 137 → 274, `test_aa4_live_runtime.py` 725 → 974,
> `test_aa4_git_object_provider.py` 166 → 361. All ten remain VERIFIED at all four levels and
> clean against `HEAD` `872eb9996f`.

### Key Link Verification

| From | To | Via | Status | Detail |
|---|---|---|---|---|
| `aa4_live_runtime` | Git objects | injected `GitObjectProvider` Protocol | WIRED | Runtime never imports the provider; `test_runtime_does_not_import_the_git_provider` asserts by AST. |
| `aa4_git_object_provider` | local object store | `git -C root {cat-file,rev-parse,status}` | WIRED | Read-only verbs only; no network-capable verb reachable. |
| `GitObjectSnapshotProvider` | `reconstruct_frozen_target_binding` | seven-key snapshot dict | WIRED | `test_snapshot_contract_keys_are_exactly_seven` PASSED; live reconstruction confirmed. |
| runtime envelope | `aa4_governed_result.schema.json` | `Draft202012Validator.validate` | WIRED | `_build` validates before returning, so validation is by construction. |
| `EvidenceRequest` | any dispatcher | (deliberately absent) | CORRECTLY ABSENT | `test_dispatcher_is_never_invoked` PASSED for all 6 methods including the accepted `GET` path. |

> **Round-2 note.** A sixth link now exists and is WIRED: `aa4_live_runtime` →
> `schemas/aa4_ctrl039_target_binding.schema.json`, via predicates restated in the runtime and
> pinned by `test_runtime_value_constraints_match_the_schema`. WR-04 was precisely the observation
> that this link did not exist.

### Purity Gate — Non-Vacuity Independently Confirmed

`CLAUDE.md` exists because Phase 1 shipped mitigations naming gates that did not exist. This
verifier therefore did not accept the purity gate on its name. `assert_pure` is imported from
`tests/test_aa4_launcher_purity.py` (asserted by `test_purity_analyser_is_the_launcher_gates_analyser`,
which prevents substitution of an unproved local copy) and is proved there against 8 violator
fixtures plus a clean control — all green in the run below.

Independent mutation check by this verifier — pointing the gate at the known-impure module:

```
runtime import closure   : ['__future__', 'typing']
runtime dynamic calls    : []
provider import closure  : ['__future__', 'json', 'pathlib', 'subprocess', 'typing']
MUTATION CHECK: gate correctly REJECTS the impure module
  -> disallowed imports: ['json', 'pathlib', 'subprocess']
```

The gate is non-vacuous: it accepts the runtime and rejects a genuinely impure module. The
runtime's import closure is exactly `__future__` + `typing`, as required.

### Behavioural Spot-Checks

| Behaviour | Command | Result | Status |
|---|---|---|---|
| Full suite | `python -m pytest -q` | `246 passed in 2.74s` | PASS |
| Five phase test files | `pytest <5 files> -q` | `109 passed` | PASS |
| Nine criterion tests | `pytest -v <named tests>` | `18 passed` (with parametrizations) | PASS |
| Committed-over-worktree reconstruction | throwaway-repo divergence probe | committed values won; drift flagged | PASS |
| Criterion 3/4/5 against real binding | live envelope construction | correct named `primary_reason` each | PASS |
| Purity gate mutation | `assert_pure` on impure module | correctly rejected | PASS |

**Full suite: 246 passed, 0 failed, 0 skipped, 0 xfail** — matching the reported baseline exactly.

### Requirements Coverage

| Requirement | Description | Status | Evidence |
|---|---|---|---|
| RUNTIME-01 | Frozen local binding capturing the AA4 target tuple | SATISFIED | `test_frozen_binding_matches_target_tuple` |
| RUNTIME-02 | Live environment source separately identified, never conflated | SATISFIED | Three distinctness tests + independent code inspection |
| RUNTIME-03 | Tuple reconstructed from committed Git objects, not narrative/caller | SATISFIED | `test_build_function_signature_has_no_tuple_parameter`, `test_supplied_revision_is_compared_never_adopted`, `test_no_target_literal_in_runtime_module`, plus the divergence probe |
| RUNTIME-04 | Rejects non-matching revision with a governed stop naming the mismatch | SATISFIED | `test_revision_mismatch_blocks_with_named_reason` |
| RUNTIME-05 | GET-only; rejects non-GET evidence requests | SATISFIED | `test_non_get_request_rejected` (6 parametrizations) |
| RUNTIME-06 | Reviewer distinct from operator; blocks on collision | SATISFIED | `test_operator_reviewer_collision_blocks` (5 parametrizations) |

No orphaned requirements: REQUIREMENTS.md maps exactly RUNTIME-01..06 to Phase 2, and all six are
claimed and covered.

> **Round-2 note.** All six remain SATISFIED at HEAD. RUNTIME-03 and RUNTIME-06 are now
> materially stronger: CR-02's confinement controls close the "reconstructed from *this*
> repository" premise RUNTIME-03 depends on, and CR-01 closes the path by which RUNTIME-06's
> collision control could be silently defeated.

## Scope Compliance

Milestone scope forbids live run, live evidence acquisition, result persistence, assessment,
GitHub App use against the target repository, workflow dispatch, push, merge, and binding
activation. Authorization `AA4-BLUTO-ONE-RUN-002` expired unused.

**Verdict: COMPLIANT.** Swept all ten phase files:

- **Network / live API surface — none.** No `requests`, `urllib`, `http.client`, `socket`,
  `httpx`, `aiohttp`, `api.github.com`, `gh api` invocation, or `urlopen`. The single grep hit is
  a docstring in `test_aa4_live_runtime.py:541` *describing* `github_collectors.py`'s behaviour;
  it invokes nothing.
- **Persistence — none.** No `open(`, `write_text`, `write_bytes`, `.write(`, `json.dump(`,
  `shutil`, `os.remove`, or `mkdir` anywhere in the phase surface. The runtime returns dicts; it
  writes nothing.
- **Dispatch / activation — none.** `test_dispatcher_is_never_invoked` proves no dispatcher is
  invoked on any method path, including the accepted `GET` path. No `EvidenceDispatcher`
  implementation exists in this milestone — the capability is absent by construction, not guarded.
- **Remaining grep hits are benign:** the refused-verb parametrization list
  (`push`/`merge`/`commit`/`rm`/`config`/`fetch`), the pre-existing `credential` enum value in the
  Phase 1 envelope schema, and a negative-control test asserting the schema *rejects* a stray
  `token` key.

**`subprocess` confinement.** `src/hayes_verify/aa4_git_object_provider.py` is the sole Phase 2
module importing `subprocess`, confirmed both by
`test_git_provider_module_is_the_only_subprocess_importer_in_phase_two` and by this verifier's own
import-closure analysis.

**Allowlist ordering — confirmed BEFORE `subprocess.run`.** In `_run_git`, the membership test is
at line 47 and raises `UnsupportedGitVerbError`; `subprocess.run` is not reached until line 52.
This ordering is not merely visual: `test_verb_allowlist_refuses_mutating_verbs` and
`test_verb_allowlist_refuses_every_verb_not_on_the_list` monkeypatch `subprocess.run` to a
`pytest.fail` sentinel and assert the refusal still raises — so if the check ever moved after the
call, the sentinel would fire. Ten mutating verbs are covered: `checkout`, `reset`, `clean`,
`stash`, `push`, `merge`, `commit`, `rm`, `config`, `fetch`. `ALLOWED_GIT_VERBS` is pinned to
exactly `{cat-file, rev-parse, status}` by `test_allowed_verbs_are_exactly_the_three_read_only_verbs`.

**Local object store only, never the network.** All three allowlisted verbs are local-only: none
of `cat-file`, `rev-parse`, or `status` contacts a remote. The allowlist is a whitelist (refusing
everything not named) rather than a denylist, so no unnamed network-capable verb such as `fetch`,
`pull`, `clone`, or `ls-remote` can reach `subprocess.run`. Argv is fixed as
`["git", "-C", root, verb, *args]` with the verb validated first.

> **Round-2 correction of emphasis.** This round-1 paragraph was accurate about the *verb* and
> incomplete about the *capability* — exactly the gap CR-02/CR-03 named. The allowlist ordering
> still holds (now at lines 139/147, still check-before-`run`, still sentinel-proved), but argv is
> now `["git", "-C", root, *(-c overrides), verb, *args]` and three further controls bound what an
> allowlisted verb can do. Verified in round 2 above.

## Human Gate

Plan 02-06 Task 2 was a `checkpoint:human-verify` gate (`gate="blocking"`), covering the code
inspection that ROADMAP criterion 2 requires. It was **performed**. `02-06-SUMMARY.md` § Task 2
records the developer's ruling verbatim — `approved` — and separately records a witnessed
confirmation of the end-to-end reading claim, `I read them end to end`, obtained because the
original clause asserted conduct no agent had observed.

The record meets the `CLAUDE.md` § Human checkpoints standard: it quotes the developer verbatim,
labels every agent inference explicitly as an agent orchestration note rather than attributing it
to the developer, and does not infer approval beyond what was said. This verifier did **not**
re-open, re-rule, or author any part of it, and does not treat it as suspect. No fresh human
ruling is needed.

**Status: SATISFIED.** No human verification items remain outstanding for this phase. No plan
deferred any `<verify><human-check>` block to end-of-phase (grep count is 0 across plans 02-01
through 02-05; the single occurrence in 02-06 is this closed checkpoint).

## Anti-Patterns Found

| File | Line | Pattern | Severity | Impact |
|---|---|---|---|---|
| — | — | `TBD` / `FIXME` / `XXX` | — | **None found.** The mandatory debt-marker gate is clean across all ten files. |
| `src/hayes_verify/aa4_live_runtime.py` | 344 | word "placeholder" | Info | False positive — prose stating reconstruction returns `None` and *never* a placeholder tuple. Describes an implemented property, not missing work. |

No skipped or xfail tests; no bare `pass` bodies; no empty-return stubs in the phase surface.

> **Round-2 note.** Re-swept the four changed files at HEAD: still zero `TBD`/`FIXME`/`XXX`.

## Findings

**1. Working tree is 8 modified tracked paths, not the expected 7 (Info).**
The eighth is `.planning/STATE.md`, whose diff is six lines of GSD session-continuity bookkeeping
recording that this closing pipeline resumed and re-spawned the verifier. All seven protected
Wave 2D paths are present and unchanged, and untracked count is 248 as expected. The protected
baseline is intact. Not "fixed" — reported only, per instruction.

**2. Criterion 5's phase test uses `fixture-reviewer`, not the literal `jo2082` (Info).**
This is a consequence of decision D2-04, which confines the target literals to the single pinning
test and enforces that confinement with an AST-span gate. The criterion is satisfied in the phase
suite by composition of two tests. This verifier additionally closed the exact wording with an
out-of-repo check against the real reviewer of record (evidence above), so nothing is left resting
on inference. No action needed.

**3. The literal-confinement needle set omits `REPO-001` (Info).**
`_TARGET_LITERALS` is `("oscarmackjr", "bluto", "controlled_non_production", "7d3e12a2", "jo2082")`.
The registry identity `REPO-001` is not a needle, so a duplicate of that one value elsewhere in the
phase surface would not be caught by `test_target_literals_confined_to_the_artifact_and_the_single_pinning_test`.
This affects no success criterion — the pinning test does assert `REPO-001`, and the value is a
low-sensitivity generic registry identifier rather than a target-identifying secret. Noted for
completeness, not as a gap.

## Gaps Summary

None. All five ROADMAP success criteria are verified against the codebase, each by a named test
function that this verifier confirmed exists and ran, and four of the five additionally by
independent falsification evidence constructed outside the phase's own test suite. The one
structural gate the phase relies on (`assert_pure`) was confirmed non-vacuous by mutation rather
than accepted on its name. Scope compliance holds: no network capability, no persistence, no
dispatch path exists in the phase surface, and the sole impure module's read-only verb allowlist is
enforced before `subprocess.run` by a test that would fail if that ordering changed.

The phase goal is achieved.

---

_Round 1 verified: 2026-08-28T21:24:11Z at `f69cfe9a33`_
_Round 2 re-verified: 2026-08-28T22:59:45Z at `872eb9996f`_
_Verifier: Claude (gsd-verifier)_
