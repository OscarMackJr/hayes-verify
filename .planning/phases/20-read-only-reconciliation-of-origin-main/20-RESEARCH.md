# Phase 20: Read-Only Reconciliation of origin/main - Research

**Researched:** 2026-09-15
**Domain:** Read-only git-object forensics (population enumeration, presence-class diffing,
provenance-gated authoring) over a repository this branch must never mutate, fetch, or merge.
**Confidence:** HIGH for every re-measured figure (each is a command run this session, output
pasted below); MEDIUM for structural recommendations that extend an existing pattern to a new
shape; LOW/ASSUMED flagged explicitly where training knowledge fills a gap CONTEXT.md left open.

## Summary

Phase 20 is not a coding-heavy phase. It is an authoring-and-proof phase: a 289-row written record,
five to eight small `demo1a_*` modules that derive mechanical fields (presence class, precedence,
byte-unchanged proofs), and one narrowly-scoped git reader. The single highest-risk finding this
session produced is **not in CONTEXT.md**: the presence-class split (`UNTRACKED_SAME`/`UNTRACKED_DIFF`)
cannot be computed by hashing local file bytes directly — this repository's `core.autocrlf=true`
means a raw-byte SHA1 misclassifies roughly half the untracked population (measured: 14/34 instead
of the correct 38/10, a 24-row error). The correct primitive is `git hash-object -- <path>`, which
git itself already uses for exactly this purpose (`tests/test_demo0_terminal_determinism.py`'s
byte-unchanged pattern already does this). That verb is outside D20-14's four-verb
`demo1a_git_reader` allowlist, which forces an explicit architectural choice the planner must make:
a second, narrowly-scoped local-hash helper, separate from `demo1a_git_reader`, that never reads
`origin/main` and therefore sits outside the four-verb restriction's own rationale (see Pitfall 1).

Every other headline figure in CONTEXT.md's D20-01/D20-03/D20-13/D20-15/D20-16 was independently
re-measured this session from committed objects and confirmed exact, with one immaterial exception:
HEAD's reflog now has 1411 entries, not the 1409 CONTEXT.md recorded nine hours earlier — the delta
is exactly the two `docs:` commits visible in this session's own git log, not a discrepancy to
investigate. Every other number — 289 = 282A + 7M, merge-base `c10105fd7f`, 83 origin-only commits,
the five presence-class counts, the ref pin and its reflog timestamp, the ten DEMO-0 blob IDs at
HEAD/v3.0/working-tree, the 46/34 figures and their JSON path, and the two registry statuses — is
reproduced byte-for-byte below.

**Primary recommendation:** copy `stream_git_object_provider.py`'s three capability controls into
`demo1a_git_reader.py` unchanged (D20-14 already pins this); build the 289-row population as a tree
diff via two `git ls-tree -r` calls (both are `cat-file`-family reads, no new verb needed); compute
presence class with a *second*, non-`demo1a_git_reader` helper that shells out to `git hash-object`
for untracked comparisons only, with its own narrow test proving it makes no other git call; and
structure the 289 judged rows as a hand-authored, schema-validated JSON keyed by path, merged by a
builder with the derived fields, split into 5-8 plan-sized authoring tasks by population group (exact
counts below).

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Population enumeration (289-path diff) | Backend / build script | — | Pure git-object read, no runtime service involved |
| Presence-class derivation | Backend / build script | — | Derived field per D20-03, computed from git + local FS reads |
| Technical-state judgement (289 rows) | Authoring (human-directed content, agent-drafted) | Backend (schema enforcement) | D20-07: judged, not derived; schema is the enforcement tier |
| Authority precedence (blocked-pending-authority) | Backend / build script | — | D20-05: derived predicate, mirrors `derive_component_reuse_state` |
| Read-only proof (RECON-02) | Backend / build script + test suite | — | Named checks over git plumbing, no service boundary |
| DEMO-0 byte-unchanged proof (RECON-04) | Backend / test suite | — | `git hash-object` vs `git rev-parse <tag>:<path>` comparison |
| Provenance manifest + empty-adoption gate (RECON-03) | Backend / build script | — | Schema-enforced tracked JSON, no runtime component |

No browser, SSR, CDN, or database tier is implicated anywhere in this phase — everything is
build-time Python over git plumbing and the local filesystem, consistent with every other DEMO-0/AA4
phase in this repository.

## User Constraints

<user_constraints>
### Locked Decisions (from CONTEXT.md, verbatim)

D20-01 through D20-16 are **locked** — see `.planning/phases/20-read-only-reconciliation-of-origin-main/20-CONTEXT.md`
in full; this research does not restate every clause but treats all of the following as fixed and
researches only the HOW:

- **D20-01**: population = net diff `c10105fd7f..ee9aa25545`, 289 paths (282 A + 7 M), pinned `==`.
- **D20-02**: one row per path; group is metadata, never a row substitute.
- **D20-03**: derived presence class, five states, 2026-09-15 counts ABSENT 219 / TRACKED_DIFF 19 /
  TRACKED_SAME 3 / UNTRACKED_SAME 38 / UNTRACKED_DIFF 10.
- **D20-04**: `reuse`/`adapt`/`reference-only`/`not-relevant`, D18-06's strict test; import rewrite
  counts as an edit (at best `adapt`).
- **D20-05**: fifth state `blocked-pending-authority` overrides `reuse`/`adapt` via a derived
  precedence predicate with a mutation test proving neither input is inert.
- **D20-06**: RECON-01 text amended in REQUIREMENTS.md to name five states, dated citing D20-05;
  whether ROADMAP criterion 1 gets the same amendment is the planner's call.
- **D20-07**: technical state is *judged*, with mandatory rationale, ≥1 `commit:path:blob` citation,
  and a charter clause per row; schema rejects a row missing any of these.
- **D20-08**: only origin/main's committed blob is classified; untracked copies are named by path
  only, never hashed into the record as evidence, never read as classification input.
- **D20-09**: Phase 20 copies nothing; empty-adoption enforced by a named provenance test with the
  D15-09 empty-partition treatment (RED control: planted fixture adoption with a wrong blob).
- **D20-10**: 46/34 recorded non-authoritatively beside DEMO-0's 0 of 80, never as a correction; a
  named check guards the wording against "correction" language.
- **D20-11**: future adoptions land at new `demo1a_` paths (e.g.
  `src/hayes_verify/demo1a_onboarding_applicability.py`); import rewrite makes a copy at best
  `adapt`.
- **D20-12**: provenance has two forms (tracked manifest + per-file header where possible); the
  named test recomputes each source blob from committed objects and checks manifest, headers and
  on-disk set all agree; JSON files get manifest-only provenance.
- **D20-13**: named check asserts `refs/remotes/origin/main == ee9aa255451591e1e64c611b2ffbcb6e60e43ede`
  and that its newest reflog entry is still the 2026-08-27 13:09:32 -0400
  `fetch origin main: fast-forward`; all reads address the commit by SHA, never by ref name.
- **D20-14**: `demo1a_git_reader` is a copy-and-scope reader with exactly four verbs
  `{cat-file, rev-parse, for-each-ref, merge-base}`, pinned `==`, nothing added; forbidden-verb
  tests raise before any subprocess call; an import-closure test proves the builder never imports
  `subprocess` itself (outside the reader).
- **D20-15**: three evidence layers (strong: no origin-only commit reachable, merge-base still
  `c10105fd7f`; ref: D20-13; moderate: no HEAD reflog entry names `ee9aa25545` or any of the 83
  origin-only SHAs) plus a written disclosure of what none of them can prove (a fetch that moved
  nothing, an operation performed and reverted elsewhere, reflog expiry, push).
- **D20-16**: RECON-04's baseline is the `v3.0` tag plus ten literal blob IDs (table below);
  assertion compares HEAD blob, working-file bytes, and `v3.0:<path>` all three; RED control is a
  `tmp_path` copy with one byte changed.

### Claude's Discretion (from CONTEXT.md, verbatim)

- Record format and location: likely `generated/demo1a/` + `schemas/`, following Phase 17-19
  precedent (generated JSON + schema with `additionalProperties: false`, closed state enum, plus a
  rendered/authored narrative). Layout of 46/34 beside 0-of-80 and DEMO-0 scope disclosure placement
  are open within D20-10/D20-16.
- Named test and module names: only `demo1a_git_reader` is fixed.
- How HEAD and origin/main reflogs are read without a `reflog` verb (e.g. reading the log files as
  bytes); `for-each-ref` covers the ref value itself.
- Provenance for adopted JSON/schema files (no header possible): manifest-only acceptable.
- Whether ROADMAP Phase 20 criterion 1 gets the same five-state amendment as RECON-01.
- How the authority input resolves for records that read `PUBLISHED` on origin/main.

### Deferred Ideas (from CONTEXT.md, verbatim — OUT OF SCOPE for this phase)

- Supersession of the D20-13 ref pin when a fetch is legitimately authorized (belongs to v4.1).
- Actual adoption of any `origin/main` code (belongs to Phase 22 and later, through the D20-12 gate).
</user_constraints>

## Phase Requirements

<phase_requirements>
| ID | Description | Research Support |
|----|-------------|------------------|
| RECON-01 | Classify every charter-relevant origin/main artifact as reuse/adapt/reference-only/not-relevant (five states after D20-06), citing commit/path/blob | Population enumeration method (§ Code Examples #1), judgement authoring/batching strategy (§ Pitfall 4, § Population Batching) |
| RECON-02 | Named check proves read-only: no merge/checkout/fetch/cherry-pick/push, no origin/main-only commit in this branch's history | Three-layer proof, exact commands and outputs (§ Code Examples #2, #3), `demo1a_git_reader` design (§ Code Examples #4) |
| RECON-03 | Adoption lands as new files with provenance + own test; 46/34 recorded non-authoritative beside 0-of-80 | Empty-partition gate precedent (§ Don't Hand-Roll, § Code Examples #6), 46/34 exact blob/keys (§ Code Examples #7) |
| RECON-04 | DEMO-0 scope disclosed; every committed DEMO-0 artifact byte-unchanged | Ten-path blob table re-verified exact (§ Code Examples #5), `git hash-object` pattern already shipped in `test_demo0_terminal_determinism.py` |
</phase_requirements>

## Standard Stack

### Core

No new runtime dependency. Every primitive this phase needs is already in the tree:

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| `jsonschema` | `>=4.23,<5` [VERIFIED: pyproject.toml:12] | Schema validation for the generated record, manifest, and any new schema | Already the project's only schema-validation dependency; every `demo0_*` schema uses it |
| Python stdlib `subprocess` | 3.11+ (`requires-python = ">=3.11"` [VERIFIED: pyproject.toml:10]) | The only way any of the four allowlisted git verbs is invoked | `demo1a_git_reader` must copy `stream_git_object_provider.py`'s exact shape, which uses `subprocess.run` |
| Python stdlib `hashlib` | 3.11+ | `sha256` over raw blob bytes for record citations (never a re-serialized parse, D7-14 precedent) | Matches `stream_git_object_provider.read_blob_at`'s existing pattern exactly |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `git` CLI (external, not a Python package) | whatever is on `PATH` | Every object read in this phase | Confirm with `git --version` at plan time; already a hard requirement of every prior AA4/DEMO-0 phase |

### Package Legitimacy Audit

**Not applicable — no new external package is installed in this phase.** All work uses stdlib
(`subprocess`, `ast`, `hashlib`, `json`, `re`) plus the already-pinned `jsonschema>=4.23,<5`
[VERIFIED: pyproject.toml:12], confirmed present and in use by every `demo0_*` schema-validating
module (e.g. `src/hayes_verify/demo0_component_reuse_matrix.py:59` imports
`from jsonschema import Draft202012Validator`). Skip the Package Legitimacy Gate for this phase; the
planner should not add an install task.

**Installation:** none required.

## Architecture Patterns

### System Architecture Diagram

```
   ee9aa25545 (origin/main, immutable ref, addressed by SHA only)
        |
        | git ls-tree -r <sha>   (cat-file family; via demo1a_git_reader)
        v
  [origin tree: 795 tracked paths]
        |
        |  git diff --name-status c10105fd7f..ee9aa25545
        |  (== population: 289 paths, 282 A + 7 M)
        v
  [population enumerator] --writes--> generated/demo1a/demo1a_population.json (schema'd, 289 rows)
        |
        | for each row: is path in HEAD's own tree? (git ls-tree -r HEAD)
        |   tracked here -> compare HEAD blob vs origin blob (both via cat-file, no local read)
        |   not tracked  -> does it exist on disk?
        |                     no  -> ABSENT
        |                     yes -> compare via a SEPARATE local-hash helper
        |                            (git hash-object -- <path>, NOT demo1a_git_reader,
        |                             NOT a hash persisted as evidence -- D20-08)
        v
  [presence-class deriver] --writes--> presence_class per row (ABSENT/TRACKED_DIFF/TRACKED_SAME/
                                        UNTRACKED_SAME/UNTRACKED_DIFF)
        |
        |  hand-authored judgement input, keyed by path (tracked in git, schema-validated):
        |  { technical_state, rationale, citations[], charter_clause }
        v
  [judgement merge] --joins on path--> [authority input: CANDIDATE/DRAFT/authority_candidates/
                                         issued-authorization/binding lookups, also from
                                         origin tree reads]
        |
        v
  [D20-05 precedence predicate] (derive_final_state: authority_blocked overrides reuse/adapt,
                                   mirrors demo0_component_reuse_matrix.derive_component_reuse_state)
        |
        v
  generated/demo1a/demo1a_reconciliation_record.json  (289 rows, schema'd, additionalProperties:false)
        |
        +--> RECON-02 proof suite (three evidence layers, § below) -- independent, reads
        |    .git/logs/HEAD, .git/logs/refs/remotes/origin/main, for-each-ref, merge-base
        |
        +--> RECON-03 empty adoption-manifest + provenance test (empty today; RED control planted)
        |
        +--> RECON-04 DEMO-0 byte-unchanged proof (10 paths, git hash-object vs v3.0:<path>)
        |
        v
   narrative / disclosure doc (46/34 beside 0-of-80; DEMO-0 scope limitation)
```

### Recommended Project Structure

```
src/hayes_verify/
├── demo1a_git_reader.py                 # D20-14: copy-and-scope, 4 verbs, subprocess is HERE ONLY
├── demo1a_local_blob_hasher.py          # NEW, narrow: git hash-object over an untracked local path
│                                          # (see Pitfall 1 -- does NOT belong in demo1a_git_reader)
├── demo1a_population.py                 # builds the 289-row population + presence class
├── demo1a_reconciliation.py             # merges judged input + derived fields, applies D20-05 predicate
└── demo1a_adoption_manifest.py          # RECON-03 empty manifest + provenance check

generated/demo1a/
├── demo1a_population.json               # or folded into the reconciliation record -- planner's call
├── demo1a_reconciliation_record.json    # the 289-row written record
└── demo1a_adoption_manifest.json        # empty today

schemas/
├── demo1a_reconciliation_record.schema.json
└── demo1a_adoption_manifest.schema.json

.planning/reconciliation/                # SUGGESTED: the hand-authored judgement input, tracked,
└── demo1a_judgements.json               # keyed by path, schema-validated, group-batched (see below)

tests/
├── test_demo1a_git_reader.py            # mirrors test_demo0_git_reader.py's 12+ named gates
├── test_demo1a_population.py            # 289==289 pin, presence-class non-vacuity legs
├── test_demo1a_reconciliation.py        # D20-05 predicate mutation-kill (mirrors
│                                          # test_the_authority_arm_outranks_every_technical_arm)
├── test_demo1a_readonly_proof.py        # RECON-02's three evidence layers
├── test_demo1a_adoption_manifest.py     # D15-09 empty-partition pattern
└── test_demo1a_demo0_byte_unchanged.py  # RECON-04, mirrors
                                           # test_the_original_review_is_byte_unchanged_since_its_commit
```

### Pattern 1: Population enumeration via two tree walks (no new git verb)

**What:** `git ls-tree -r <ref>` on both `c10105fd7f..ee9aa25545`'s two endpoints (or `git diff
--name-status`) gives the 289-path population with per-path status. This is `cat-file`-family
(`ls-tree` is a porcelain wrapper around tree objects, itself allowed conceptually, but note it is
**not** in the D20-14 four-verb list — see Pitfall 2 below for the correction: use `cat-file -p
<tree>` directly, recursively, not `ls-tree`).

**When to use:** population enumeration, and per-row tracked/untracked classification against HEAD.

**Example (verification script used this session, confirmed against `git diff --name-status`):**
```python
# Source: this session's own verification (git ls-tree, not yet the 4-verb-compliant cat-file walk;
# ls-tree is the fast way to VERIFY figures during research -- the production demo1a_git_reader
# must instead recurse with `cat-file -p <tree>` per D20-14's own allowlist, see Pitfall 2)
rc, out, err = run(["ls-tree", "-r", "HEAD"])
head_tree = {}
for ln in out.decode().splitlines():
    meta, path = ln.split("\t")
    mode, typ, blob = meta.split()
    head_tree[path] = blob
```

### Pattern 2: Presence-class derivation, autocrlf-correct

**What:** compare origin's blob for each population path against (a) this branch's HEAD tree if
tracked, else (b) the local working-tree bytes if untracked-and-present, else ABSENT.

**When to use:** every one of the 289 rows, per D20-03.

**Example (measured this session — see Pitfall 1 for why the naive version is wrong):**
```python
# Source: this session's presence_classify.py, re-run twice (raw-byte SHA1 first, wrong;
# git hash-object second, correct and matching CONTEXT.md's counts exactly)
rc2, out2, err2 = run(["hash-object", "--", path])   # respects core.autocrlf + .gitattributes
local_blob = out2.decode().strip()
cls = "UNTRACKED_SAME" if local_blob == origin_blob else "UNTRACKED_DIFF"
```

### Anti-Patterns to Avoid

- **Raw-byte SHA1 over an untracked file's disk bytes.** Wrong here specifically because
  `core.autocrlf=true` is set [VERIFIED: `git config --get core.autocrlf` → `true`, this session].
  Measured error: 14/34 (wrong) vs 38/10 (correct, matches CONTEXT.md).
- **Widening `demo1a_git_reader`'s allowlist to include `hash-object` or `ls-tree`.** D20-14 pins
  the four verbs `==`, "nothing is added." Use a second, separately-tested helper instead (Pitfall 1).
- **Reading `origin/main` paths from the working tree.** Several population paths have untracked
  twins on disk with different bytes (D20-03's collision rows: `aa4_live_runtime.py` is 52 lines on
  origin/main, 809 here). The builder must resolve `ee9aa25545:<path>` bytes via `cat-file`, never
  `Path(path).read_text()`.
- **Treating the merge-base check alone as sufficient RECON-02 proof.** `git merge-base HEAD
  ee9aa25545` staying at `c10105fd7f` [VERIFIED, this session, exact command below] proves no
  origin-only commit has been incorporated by merge or fast-forward, but a cherry-pick creates a
  *new* commit with different parentage carrying the same tree content — merge-base would not
  detect that. This is why D20-15 requires three independent layers, not one.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Derived-state precedence with two inputs, neither inert | A fresh precedence function from scratch | Mirror `src/hayes_verify/demo0_component_reuse_matrix.py::derive_component_reuse_state` (lines 908+) exactly in shape: `BLOCKED_PENDING_AUTHORITY` already exists there as a literal state name, overriding technical state | D18-07 already solved this exact two-input-precedence problem for Phase 18; D20-05 is the same shape (authority input overrides technical state) |
| Empty-partition enforcement with a RED control | A bespoke "assert list is empty" test | Mirror `tests/test_demo0_component_reuse_matrix.py::test_the_superseded_partition_is_empty_and_stays_empty` (D15-09 pattern, reused in Phase 18) | Already-proven shape: assert emptiness AND ship a planted-fixture RED control that fails the moment the partition is populated |
| Byte-unchanged-since-commit proof | A new `git diff` wrapper | Mirror `tests/test_demo0_terminal_determinism.py::test_the_original_review_is_byte_unchanged_since_its_commit` (`git hash-object` of the working file `==` `git rev-parse <commit>:<path>`, both `--no-optional-locks`) | Already shipped, already the exact comparison RECON-04 needs |
| Subprocess-reach containment (only demo1a_git_reader may shell out) | A hand-rolled `ast.walk` import scanner | Mirror `tests/test_demo0_summary.py::assert_reach_only_sanctioned_subprocess_readers`, which wraps `test_aa4_launcher_purity.import_closure` | Already proves "the whole transitive closure reaches `subprocess` only through a named sanctioned module" — exactly D20-14's import-closure requirement |
| Verb-allowlist-refuses-before-subprocess test | A single happy-path test | Mirror `tests/test_stream_git_object_provider.py::test_verb_allowlist_refuses_mutating_verbs`, parametrized over `["checkout","reset","clean","stash","worktree","tag","branch","update-ref","push","status"]` with `monkeypatch.setattr(subprocess, "run", _fail_if_called)` | Proves the raise happens *before* any subprocess call, not just that it happens |

**Key insight:** Phase 18 (`demo0_component_reuse_matrix.py`) is a near-exact structural precedent
for Phase 20's hardest problem — a per-row derived state with two independent inputs, one of which
(authority) must be able to override the other (technical state) unconditionally, backed by a
mutation test. Do not re-derive this from first principles; copy the shape.

## Common Pitfalls

### Pitfall 1: The four-verb allowlist cannot compute the presence class it is asked to compute

**What goes wrong:** D20-03 requires `UNTRACKED_SAME` vs `UNTRACKED_DIFF` as a derived field, which
requires comparing an untracked local file's *filtered* bytes (as git would hash them) against
origin's blob. The only git-native way to do that comparison correctly is `git hash-object`, but
`hash-object` is not in D20-14's four-verb `demo1a_git_reader` allowlist, and D20-14 says "nothing is
added."

**Why it happens:** the four-verb allowlist was scoped to *reading origin/main's committed objects
read-only* (CR-01's read-only-proof concern). Hashing a **local, untracked** file never touches
`origin/main` at all — it is a fundamentally different operation that happens to also go through
`git` for convenience (to get autocrlf-correct filtering) rather than through raw Python I/O.

**How to avoid:** build a second, narrowly-scoped helper (e.g. `demo1a_local_blob_hasher.py`) that:
1. Is NOT `demo1a_git_reader` and is never imported by it.
2. Has an allowlist of exactly one verb, `hash-object`, with its own `UnsupportedGitVerbError`-style
   guard and its own "forbidden verb raises before subprocess" test (mirrors
   `test_verb_allowlist_refuses_mutating_verbs`'s shape, parametrized minimally).
3. Never receives an `origin/main` SHA as an argument — only a repository-relative path on this
   branch's working tree — so RECON-02's "read committed objects only [from origin/main]" claim is
   not weakened by its existence; it is a claim about `origin/main` access, and this helper never
   touches `origin/main`.
4. Is disclosed explicitly in the written record's own read-only-proof section as the one place a
   fifth verb is used, with the rationale above, rather than silently added to the four-verb count.

This is the single most consequential finding of this research session — it is not visible from
CONTEXT.md's text alone and only surfaced by attempting the computation.

**Warning signs:** a presence-class deriver whose `UNTRACKED_SAME`/`UNTRACKED_DIFF` split does not
match CONTEXT.md's pinned 38/10 counts when re-run (a raw-byte comparison instead reliably produces
something close to 14/34, this repository's own inverse split, because `core.autocrlf` converts most
committed text files at checkout/hash time).

### Pitfall 2: `ls-tree` is not on the four-verb allowlist either

**What goes wrong:** the natural way to enumerate a tree (`git ls-tree -r <ref>`) is a distinct verb
from `cat-file`, and is not in `{cat-file, rev-parse, for-each-ref, merge-base}`.

**Why it happens:** `ls-tree` and `cat-file -p <tree>` produce near-identical output for a flat
listing, so it is easy to reach for the more ergonomic one without checking the allowlist.

**How to avoid:** the production `demo1a_git_reader` must do the tree walk with `cat-file -p <tree
or commit>`, recursively resolving subtree entries by re-invoking `cat-file -p <subtree-sha>` (a
tree object's pretty-print lists `<mode> <type> <sha>\t<name>` per entry; a recursive walk following
`tree`-typed entries reproduces `ls-tree -r` exactly using only the allowed verb). This session's own
verification script used `ls-tree` for speed; that script is a *verification aid*, not a template
for the production reader — flag this distinction for the executor.

**Warning signs:** a `demo1a_git_reader` module whose `ALLOWED_GIT_VERBS` set does not equal exactly
`{"cat-file", "rev-parse", "for-each-ref", "merge-base"}` (the D20-14 pinned-`==` test would fail
immediately if this is respected as a locked decision, but only if the test is written strictly with
`==`, not `issubset`/`in`).

### Pitfall 3: merge-base alone does not detect a cherry-pick

**What goes wrong:** D20-15's "strong" evidence layer (`merge-base HEAD ee9aa25545 ==
c10105fd7f`) proves no origin-only commit has been **merged or fast-forwarded** into this branch's
history, but a cherry-pick creates a brand-new commit object (same tree delta, different parent and
metadata) that would not move the merge-base at all.

**Why it happens:** merge-base reasons over commit ancestry graphs, not tree content equivalence.

**How to avoid:** this is already disclosed in D20-15 as one of the "disclosed as unprovable" items
("an operation performed and reverted in another clone") but the cherry-pick case specifically is
closer to home — it is *provable*, just not by merge-base alone. The moderate reflog layer (no HEAD
reflog entry names any of the 83 origin-only SHAs) is the layer that actually covers a cherry-pick,
because `git cherry-pick <sha>` writes a reflog entry naming the source SHA. Make sure the written
disclosure text correctly attributes cherry-pick coverage to the *reflog* layer, not the merge-base
layer, or the record overstates what the strong layer alone proves.

**Warning signs:** a written disclosure that describes the strong (merge-base) layer as covering
"any incorporation" of origin-only commits without qualification.

### Pitfall 4: 289 judged rows is a real authoring-context problem, not a coding problem

**What goes wrong:** D20-07 requires every one of 289 rows to carry a non-empty rationale, ≥1
citation, and a charter clause, *judged* (not derived). Treating this as one task risks either a
context-budget blowout or a shallow, boilerplate rationale that does not actually distinguish rows.

**Why it happens:** the temptation is to write one script that emits 289 near-identical rationale
strings, which technically satisfies the schema's non-empty check but not D20-07's "usable against
the charter" substance requirement, nor CLAUDE.md's ban on unearned-confidence text.

**How to avoid:** batch authoring by population group, using the exact counts D20-01 already
provides (see § Population Batching below) — one plan-sized task per group, each producing a
judgement-input JSON slice the builder merges. Give the bulk-generated (`generated/`, script,
registry) groups a *group-level* rationale template with per-row citation substitution, and reserve
individual per-row authoring effort for the five named RECON-01 groups (WS1-10 onboarding modules,
their tests/schemas, evaluator registry/families, `aa4_live_evaluator.py`, AA4 authority records) —
these are exactly the rows a reviewer will actually read closely.

**Warning signs:** a rationale field that is byte-identical (modulo path substitution) across more
than a handful of rows in the five named groups specifically (acceptable for the bulk `generated/`
groups, per D20-02's own "group label is descriptive metadata" allowance).

## Code Examples

### 1. Population enumeration and diff-status (re-verified this session)

```bash
# Source: this session, C:/temp/standars/hayes-verify
git diff --name-status c10105fd7f86c09882089fe1b98e28a910d6f544..ee9aa255451591e1e64c611b2ffbcb6e60e43ede
# -> 289 lines total; 282 lines start with "A", 7 start with "M" [VERIFIED, this session]
```

### 2. RECON-02 strong evidence layer — merge-base

```bash
# Source: this session
git merge-base c10105fd7f86c09882089fe1b98e28a910d6f544 ee9aa255451591e1e64c611b2ffbcb6e60e43ede
# -> c10105fd7f86c09882089fe1b98e28a910d6f544  [VERIFIED]
git merge-base HEAD ee9aa255451591e1e64c611b2ffbcb6e60e43ede
# -> c10105fd7f86c09882089fe1b98e28a910d6f544  [VERIFIED -- this is the live-HEAD check RECON-02
#    actually needs, not the historical-pin check above; both currently agree]
git rev-list --count c10105fd7f86c09882089fe1b98e28a910d6f544..ee9aa255451591e1e64c611b2ffbcb6e60e43ede
# -> 83   [VERIFIED -- matches D20-01/D20-15's "83 origin-only commits" exactly]
```

### 3. RECON-02 ref-pin and reflog layers (this worktree is NOT a linked worktree)

```bash
# Source: this session. `.git` is a plain directory here (not a gitdir-file), and
# `git rev-parse --git-dir` == `git rev-parse --git-common-dir` == ".git" -- so there is exactly
# ONE HEAD reflog and it lives at .git/logs/HEAD (no per-worktree split to account for).
git rev-parse --git-dir            # -> .git
git rev-parse --git-common-dir     # -> .git

git for-each-ref refs/remotes/origin/main
# -> ee9aa255451591e1e64c611b2ffbcb6e60e43ede commit  refs/remotes/origin/main   [VERIFIED]

tail -1 .git/logs/refs/remotes/origin/main
# -> 19e7188c... ee9aa25545... oscarmackjr-twg <oscar.mack.jr@gmail.com> 1787850572 -0400
#    fetch origin main: fast-forward
# epoch 1787850572 == 2026-08-27T17:09:32Z == 2026-08-27 13:09:32 -0400   [VERIFIED, matches D20-13
#    exactly]

wc -l .git/logs/HEAD
# -> 1411   [MEASURED THIS SESSION -- CONTEXT.md recorded 1409 nine hours earlier; the delta is the
#    two `docs:` commits visible in this session's own `git log` (c70b2bd942, 4aa834df1d). This
#    number grows every session; do NOT pin it as a literal in a test -- assert the NEGATIVE
#    condition (no entry names ee9aa25545 or any of the 83 origin-only SHAs), never the count.]
grep -c "ee9aa25545" .git/logs/HEAD
# -> 0   [VERIFIED -- confirms the moderate evidence layer holds]
```

**Reading the reflog without a `reflog` verb (Claude's Discretion, resolved):** read
`.git/logs/HEAD` and `.git/logs/refs/remotes/origin/main` as plain text files via Python's own file
I/O — they are not git objects, they are files under `.git/`, so no git verb is needed to read them
at all. Line format (space-separated, tab-free):
`<old-sha> <new-sha> <name> <email> <timestamp> <tz>\t<message>`. This sidesteps the four-verb
allowlist question entirely for this specific evidence layer, since it is filesystem I/O, not a git
subprocess call.

### 4. `demo1a_git_reader` skeleton (copy-and-scope from `stream_git_object_provider.py`)

```python
# Source: src/hayes_verify/stream_git_object_provider.py:96-98 [VERIFIED: Read this session]
# Quoted verbatim:
#   ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
#       {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
#   )
# D20-14 requires this exact set, pinned ==, in demo1a_git_reader.py -- copy this constant, the
# _run_git guard-before-subprocess ordering (line 194-212), ALLOWED_GIT_ENV_NAMES (line 104-125),
# and GIT_CONFIG_OVERRIDES (line 130-138) verbatim.
```

### 5. RECON-04 — the ten DEMO-0 blob IDs, re-verified against HEAD, v3.0, and working tree

All ten paths matched exactly (HEAD blob == v3.0 blob == working-tree `git hash-object` output) this
session [VERIFIED]:

| Path | Blob (full, VERIFIED this session) |
|---|---|
| `docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md` | `661893f15f3f30716fb31d4e880a589cb35869e6` |
| `docs/demo/DEMO_0_REPORT_NARRATIVE.json` | `08b386b4911056f18157153e7dbab08c2aad238d` |
| `generated/demo/demo_0_authority_record.json` | `10ee4327ec2278405240166f689e5bc540a3a5a5` |
| `generated/demo/demo_0_component_reuse_matrix.json` | `bd3cfd9c255af540ba1fd267e7733cf9af12d314` |
| `generated/demo/demo_0_control_support_matrix.json` | `7120311e7f7f404e6d8b2b2c212d33ac3683236e` |
| `generated/demo/demo_0_evaluator_code_manifest.json` | `b6b96865f2f8a1bfc6d19c68bf3ceaf89e941c43` |
| `generated/demo/demo_0_execution_path_reconciliation.json` | `cc32613bc69237bc9cbf762e4ede213fd8de4053` |
| `generated/demo/demo_0_external_target_criteria.json` | `9be5952caf36c3b7b1ec71a3c1d2cace75acd585` |
| `generated/demo/demo_0_runtime_gap_matrix.json` | `cf74b19a670c1e05b7346612ccad6d0d2d11f93d` |
| `generated/demo/demo_0_summary.json` | `6c4c2632006453179efa759059e4c3ffc5946275` |

```bash
# Source: this session
git rev-parse HEAD:generated/demo/demo_0_summary.json    # -> 6c4c2632006453179efa759059e4c3ffc5946275
git rev-parse v3.0:generated/demo/demo_0_summary.json    # -> 6c4c2632006453179efa759059e4c3ffc5946275
git hash-object -- generated/demo/demo_0_summary.json    # -> 6c4c2632006453179efa759059e4c3ffc5946275
git log -1 --format=%H -- docs/demo/DEMO_0_CURRENT_CAPABILITY_RECONCILIATION.md generated/demo/demo_0_summary.json
# -> 8d6d4aa10462cbea0b02c551a341086d1129f821   [matches D20-16's "8d6d4aa104" exactly]
git merge-base --is-ancestor 8d6d4aa10462cbea0b02c551a341086d1129f821 v3.0 && echo ancestor
# -> ancestor   [VERIFIED]
```

**DEMO-0's 0-of-80 exact location** [VERIFIED: Read `generated/demo/demo_0_summary.json` this
session, lines 1-9]:
```json
{
  "control_population": 80,
  "machine_ready_count": 0,
  "demo_eligible_count": 0,
```
Path: `generated/demo/demo_0_summary.json`, keys `control_population` (80) and `demo_eligible_count`
(0) — this is the literal "0 of 80" figure RECON-03's placement rule must sit beside.

### 6. The D18-07 precedence predicate to mirror (D20-05)

```python
# Source: src/hayes_verify/demo0_component_reuse_matrix.py:908-933 [VERIFIED: Read this session]
# Quoted verbatim (the authority-override arm this session confirms is the exact shape to copy):
def derive_component_reuse_state(inputs: dict) -> dict:
    """Evaluates `PRECEDENCE_ARMS` top to bottom, first match wins. Never assigns a literal
    outside this function -- every caller reads its return value."""
    superseded_by = inputs.get("superseded_by")
    if superseded_by is not None:
        # ... (superseded arm, not directly relevant to D20-05)
        ...
    if not inputs["carrier_authority_admitted"] or not inputs["governing_authority_admitted"]:
        return {
            "classification": BLOCKED_PENDING_AUTHORITY,
            "arm": AUTHORITY_BLOCKED,
            "rationale": (
                f"carrier_authority_admitted={inputs['carrier_authority_admitted']!r}, "
                f"governing_authority_admitted={inputs['governing_authority_admitted']!r} -- a "
                "component nobody may lawfully use outranks any favourable technical state"
            ),
        }
    # ... (falls through to reuse-context and technical-state arms)
```
The literal string `"BLOCKED_PENDING_AUTHORITY"` already exists in this codebase as a Phase 18
state name — D20-05's fifth state can reuse the identical string, though D20-05 spells it
`blocked-pending-authority` (hyphenated) in CONTEXT.md prose; the planner should pick one casing
convention and pin it in the schema enum, not carry both.

**The mutation-kill test to mirror:**
`tests/test_demo0_component_reuse_matrix.py::test_the_authority_arm_outranks_every_technical_arm`
(line 438) [VERIFIED: `grep -n` this session] — proves flipping either authority-admitted flag alone
changes the outcome regardless of technical inputs, which is D20-05's own "a mutation test proves
neither input is inert" requirement.

### 7. 46/34 exact source (D20-10)

```bash
# Source: this session
git cat-file -p ee9aa255451591e1e64c611b2ffbcb6e60e43ede:generated/onboarding/new_repository_onboarding_capability_inventory.json | grep -n "supported_control_count\|unsupported_control_count\|baseline_registry_version"
# -> 2:  "supported_control_count": 46,
# -> 4:  "unsupported_control_count": 34,
# -> 61:  "baseline_registry_version": "1.10"
git rev-parse ee9aa25545:generated/onboarding/new_repository_onboarding_capability_inventory.json
# -> e9bf58f04bdfc64e849fb57a5d00fc207264970c   [the blob to cite]
```

### 8. Authority-status source values (D20-05)

```bash
# Source: this session, all read from ee9aa25545 (origin/main), never this branch's working tree
git cat-file -p ee9aa25545:contracts/authorities/aa4/aa4_d7_one_run_execution_authorization_issued_002.json | head -6
# -> "status": "ISSUED_ACTIVE_NOT_CONSUMED"                       [VERIFIED]
git cat-file -p ee9aa25545:registry/wave2d_evaluator_registry_v1_10.json | grep -n '"status"\|"registry_state"'
# -> "status": "DRAFT" ; "registry_state": "CANDIDATE_FROZEN"     [VERIFIED, matches D20-05 exactly]
git cat-file -p ee9aa25545:registry/wave2d_evaluator_registry_v1_11.json | grep -n '"status"\|"registry_state"'
# -> "status": "DRAFT" ; "registry_state": "CANDIDATE_RECONCILED" [VERIFIED, matches D20-05 exactly]
```

**The governing expired-unused record for `AA4-BLUTO-ONE-RUN-002`, on THIS branch** — it is
**prose, not a structured JSON record**: `CLAUDE.md` § Scope (line 80) and `.planning/ROADMAP.md` §
Standing Scope Constraint (line ~1211) both state it verbatim [VERIFIED: Read both files this
session]:
> "The one-run authorization `AA4-BLUTO-ONE-RUN-002` expired unused."

There is no `contracts/authorities/aa4/*.json` on this branch naming that ID as expired — the
governing record the row must cite beside origin/main's stale `ISSUED_ACTIVE_NOT_CONSUMED` text is
these two markdown citations, not a JSON blob. Cite them as `CLAUDE.md:80` and
`.planning/ROADMAP.md` § Standing Scope Constraint, not as a `commit:path:blob` triple (D20-07's
citation requirement is `commit:path:blob`, but this particular governing-record citation is a
different kind of source — flag this for the planner as an open question, § below).

## Population Batching

Re-derived from D20-01's own text and this session's `git diff --name-status` re-measurement
(counts below use the population's own status letter + path prefix, not a re-derivation of
"charter-relevant"):

| Group | Approx. count | Individual or group-level rationale |
|---|---|---|
| WS1-10 onboarding modules (`src/hayes_verify/onboarding_*.py`) | 11 | Individual — named RECON-01 group |
| Onboarding tests + schemas (`tests/test_onboarding_*.py`, `schemas/onboarding_*`) | ~20 (11 test files + 9 schemas, per the milestone-start-rulings addendum) | Individual — named RECON-01 group |
| Evaluator registry + families (`evaluator_registry.py`, `evaluator_families/*`) | ~9 (1 registry + 4 family modules + ~4 family tests, per the addendum's own count) | Individual — named RECON-01 group |
| `aa4_live_evaluator.py` (+ its test if present) | 1-2 | Individual — named RECON-01 group |
| AA4 authority records (`contracts/authorities/aa4/*`, `contracts/bindings/aa4/*`, `certifications/aa4/*`, `contracts/authority_candidates/aa4/*`) | 11 certifications + 2 bindings + N authority_candidates | Individual — named RECON-01 group |
| `registry/` (v1.5-v1.11, rules, batch/runtime specs) | multiple (D20-01 names this explicitly) | Group-level template, per-row citation |
| `generated/onboarding`, `generated/wave2d`, `generated/archive-assessment`, `generated/external-review` | 57 + 58 + 7 + 3 = 125 | Group-level template, per-row citation |
| Scripts, docs, `.gitignore`/`.gitattributes` | 28 + misc | Group-level, mostly `not-relevant` with a one-line reason |
| Remaining modified paths (`contracts/contract_freeze.json`, `consumer_manifest.json`, two wave2d schemas, `contract_hashing.py`, `wave2d_targets.py`) | 7 (all `M` rows) | Individual — these are the TRACKED_DIFF collision candidates D20-03 already names |

**Recommended split into plan-sized tasks:** one task per named RECON-01 group (5 tasks) covering
roughly 44 individually-judged rows, plus 2-3 tasks for the `generated/`+`registry/`+misc bulk (245
rows) using a group-level rationale template with per-row citation substitution, plus 1 task for the
7 TRACKED_DIFF collision rows (already flagged individually-interesting by D20-03). This keeps each
authoring task under a few dozen genuinely-distinct judgements, matching the "context budget" concern
in the orchestrator's priority item 6.

## Runtime State Inventory

Not applicable — this is a read-only reconciliation phase, not a rename/refactor/migration phase.
No stored data, live service config, OS-registered state, secrets, or build artifacts are being
renamed or migrated. Skipping this section per the trigger condition in the agent instructions.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `git` CLI | every verb this phase runs | ✓ [VERIFIED: commands above all succeeded] | not independently queried; repository already depends on it project-wide | — |
| `./.venv/Scripts/python.exe` | all script/test execution (T-1-28) | ✓ [VERIFIED: ran this session] | 3.12 [VERIFIED: `.pyc` filenames in `tests/__pycache__` read `cpython-312`] | — |
| `jsonschema>=4.23,<5` | schema validation | ✓ [VERIFIED: pyproject.toml:12, already installed and imported project-wide] | — | — |
| origin remote reachability | NONE — explicitly forbidden this phase | n/a | n/a | n/a (fetch is banned, not merely unavailable) |

No missing dependency blocks this phase.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.x [VERIFIED: pyproject.toml `dev` extra, `"pytest>=8,<9"`] |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` [VERIFIED: Read pyproject.toml this session; `.pytest-temp/` confirmed gitignored via `.gitignore:9`] |
| Quick run command | `./.venv/Scripts/python.exe -m pytest tests/test_demo1a_<module>.py -p tests.aa4_suite_netblock` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock` (no `--basetemp` override needed — the gitignored default already applies; Phase 19's own close run used exactly this shape, see `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-13-SUMMARY.md` line 91) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| RECON-01 | 289-row population, pinned `==` | unit | `pytest tests/test_demo1a_population.py -k population_count -x` | ❌ Wave 0 |
| RECON-01 | Every row has non-empty rationale, ≥1 citation, charter clause | schema | `pytest tests/test_demo1a_reconciliation.py -k required_fields -x` | ❌ Wave 0 |
| RECON-02 | Forbidden verbs raise before subprocess | unit | `pytest tests/test_demo1a_git_reader.py -k refuses_mutating_verbs -x` | ❌ Wave 0 |
| RECON-02 | Import-closure: subprocess reached only via `demo1a_git_reader` | structural (AST) | `pytest tests/test_demo1a_reconciliation.py -k sanctioned_subprocess -x` | ❌ Wave 0 |
| RECON-02 | Strong/ref/moderate evidence layers hold | unit | `pytest tests/test_demo1a_readonly_proof.py -x` | ❌ Wave 0 |
| RECON-03 | Adoption manifest empty, RED control fires on planted mismatch | unit | `pytest tests/test_demo1a_adoption_manifest.py -x` | ❌ Wave 0 |
| RECON-03 | 46/34 wording never reads as "correction" | text-guard | `pytest tests/test_demo1a_reconciliation.py -k wording_guard -x` | ❌ Wave 0 |
| RECON-04 | 10 DEMO-0 paths byte-unchanged vs v3.0 and HEAD | unit | `pytest tests/test_demo1a_demo0_byte_unchanged.py -x` | ❌ Wave 0 |

### Sampling Rate

- **Per task commit:** the quick-run command above, scoped to the new test file(s) that task added.
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -p tests.aa4_suite_netblock -k "demo1a"` (all new tests together).
- **Phase gate:** full suite green (per CERTIFY-03's later yardstick, but Phase 20 itself should not
  regress the current baseline — re-run the full suite once at phase close, backgrounded per the
  executor-watchdog memory note, since Phase 19's own runs took 776-927s).

### Wave 0 Gaps

- [ ] `tests/test_demo1a_git_reader.py` — mirrors `tests/test_demo0_git_reader.py`'s shape; needs the
  module it tests to exist first (standard TDD ordering within the same task is fine here).
- [ ] `tests/test_demo1a_population.py`, `tests/test_demo1a_reconciliation.py`,
  `tests/test_demo1a_readonly_proof.py`, `tests/test_demo1a_adoption_manifest.py`,
  `tests/test_demo1a_demo0_byte_unchanged.py` — all new, no existing coverage.
- [ ] `schemas/demo1a_reconciliation_record.schema.json`,
  `schemas/demo1a_adoption_manifest.schema.json` — new schemas, following the
  `demo0_component_reuse_matrix.schema.json` pattern (`additionalProperties: false` at every level,
  closed `enum`/`const` vocabularies) [VERIFIED: Read `schemas/demo0_component_reuse_matrix.schema.json`
  lines 1-50 this session].
- [ ] No framework install needed — pytest and jsonschema are already present.

## Security Domain

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | no | no authentication surface in this phase |
| V3 Session Management | no | n/a |
| V4 Access Control | yes (repository-scope, not user-scope) | `demo1a_git_reader`'s verb allowlist + capability controls (copied from `stream_git_object_provider.py`), enforced by `_run_git`'s check-before-subprocess ordering |
| V5 Input Validation | yes | `_require_object_name` / `OBJECT_NAME_PATTERN` guard on every caller-supplied object name before it reaches `subprocess.run`'s argv (copy verbatim, this is a genuine untrusted-input boundary per the source module's own docstring) |
| V6 Cryptography | n/a (no crypto; `sha256` used only for content-identity citation, not a security boundary) | — |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Argument injection via a malformed object name (e.g. leading `-`) reaching git's option parser | Tampering | `_require_object_name` refuses before `subprocess.run`'s argv is built (copy verbatim from `stream_git_object_provider.py`) |
| Ambient `GIT_DIR`/`GIT_WORK_TREE` env var silently redirecting a read to a different repository | Spoofing | Environment rebuilt from `ALLOWED_GIT_ENV_NAMES` allowlist, never inherited-and-filtered (copy verbatim) |
| `core.fsmonitor`/`core.hooksPath` config executing an arbitrary program via an allowlisted verb | Elevation of Privilege | `GIT_CONFIG_OVERRIDES` passed as `-c` before the verb, outranking every config file (copy verbatim) |
| An unallowlisted verb (`fetch`, `checkout`, `merge`, `cherry-pick`, `push`) reaching `subprocess.run` | Tampering / repudiation of the read-only claim | `ALLOWED_GIT_VERBS` checked before argv construction; RECON-02's own named tests are exactly this mitigation, parametrized over the forbidden verb list |
| A widened allowlist (e.g. adding `hash-object` directly to `demo1a_git_reader`) silently expanding what "read-only reconciliation" means | Tampering (of the governance record's own meaning) | Pitfall 1's separate-helper design keeps `demo1a_git_reader`'s four-verb `==` pin honest while still solving the presence-class problem |
| A fetch from a sibling worktree turning the D20-13 ref-pin check red | Denial of availability of the check, not of the repository | Already disclosed in D20-13 as "correct while v4.0 forbids fetching" — not a defect to fix, a behavior to document |

## Threat Model (STRIDE Register)

Per CLAUDE.md § Threat models, every `mitigate` row below names an executable check that either
already exists in this tree or is created by a task in the plan this research feeds.

| ID | Threat | STRIDE | Disposition | Mitigation Plan (named check) |
|----|--------|--------|-------------|-------------------------------|
| T-20-01 | `demo1a_git_reader` allowlist silently widened beyond the pinned four verbs | Tampering | mitigate | A new test `test_the_allowlist_is_exactly_the_four_declared_verbs` asserting `ALLOWED_GIT_VERBS == frozenset({"cat-file","rev-parse","for-each-ref","merge-base"})` by `==`, mirroring `test_allowed_verbs_are_exactly_the_four_read_only_verbs` in `tests/test_stream_git_object_provider.py:86-89` |
| T-20-02 | A forbidden verb (`fetch`/`checkout`/`merge`/`cherry-pick`/`push`) reaches `subprocess.run` | Tampering | mitigate | A new parametrized test mirroring `test_verb_allowlist_refuses_mutating_verbs` (`tests/test_stream_git_object_provider.py:107-117`), asserting `subprocess.run` is never called (via `monkeypatch.setattr`) and `UnsupportedGitVerbError` is raised for each forbidden verb |
| T-20-03 | Presence-class computation silently uses raw-byte hashing instead of `git hash-object`, misclassifying `UNTRACKED_SAME`/`UNTRACKED_DIFF` | Tampering (of the record's own factual content) | mitigate | A new test asserting the presence-class counts equal the pinned `{ABSENT:219, TRACKED_DIFF:19, TRACKED_SAME:3, UNTRACKED_SAME:38, UNTRACKED_DIFF:10}` against the live population, created by the population-enumeration task in this plan |
| T-20-04 | The local-blob-hash helper (Pitfall 1) is later imported into `demo1a_git_reader` or gains a second verb | Elevation of privilege (verb creep) | mitigate | A new test on the helper module itself, mirroring T-20-01's shape, asserting its own allowlist is exactly `{"hash-object"}`, plus an import-closure test proving `demo1a_git_reader.py` never imports the helper module (or vice versa) |
| T-20-05 | A row claims `origin/main` provenance without a real `commit:path:blob` match | Tampering / Repudiation | mitigate | D20-09's named provenance test, with the D15-09 empty-partition RED control (a planted fixture adoption with a wrong blob) — created by the adoption-manifest task in this plan |
| T-20-06 | 46/34 wording drifts into "correction of DEMO-0" language over time | Repudiation (of DEMO-0's own accepted record) | mitigate | A new wording-guard test asserting the narrative text does not contain a correction-implying phrase set (e.g. `"corrects"`, `"supersedes"`, `"replaces DEMO-0"`) adjacent to the 46/34 figures — created by the narrative-authoring task |
| T-20-07 | A DEMO-0 artifact under `generated/demo/`/`docs/demo/` is edited during this phase | Tampering | mitigate | `test_demo1a_demo0_byte_unchanged.py`, mirroring `tests/test_demo0_terminal_determinism.py`'s `test_the_original_review_is_byte_unchanged_since_its_commit` shape, over all ten pinned paths and blobs — created by this plan |
| T-20-08 | The D20-05 precedence predicate has an authority input that is inert (never actually overrides) | Tampering (of the record's authority-gating claim) | mitigate | A new mutation-kill test mirroring `test_the_authority_arm_outranks_every_technical_arm` (`tests/test_demo0_component_reuse_matrix.py:438`) — created by the reconciliation-predicate task |
| T-20-09 | The governing "AA4-BLUTO-ONE-RUN-002 expired unused" citation is a markdown line, not a structured record, and could be edited without the record noticing | Repudiation | accept | Rationale: CLAUDE.md § Scope and ROADMAP § Standing Scope Constraint are themselves governance documents under the same protected-worktree discipline as everything else; adding a structural test that greps two prose files for an exact string is lower value than the human review process that already guards CLAUDE.md/ROADMAP edits. Disclosed, not silently dropped. |
| T-20-10 | A sibling worktree's `git fetch` moves `refs/remotes/origin/main`, turning the D20-13 check red for a reason unrelated to this phase's own work | Denial of availability (of the check, not the repository) | accept | Rationale: this is explicitly disclosed in D20-13 as "correct while v4.0 forbids fetching" — it is a feature of the ref-pin proof, not a defect. No mitigation is appropriate; a false-red here is the check doing its job. |
| T-20-11 | An executor runs a bare `python` instead of `./.venv/Scripts/python.exe`, silently operating on the sibling `hayes-aa4-runtime-promotion` worktree's shadow `hayes_verify` package (T-1-28) | Tampering (wrong-repository analysis) | mitigate | Every task's dispatch prompt and every named command in this plan uses the full `./.venv/Scripts/python.exe` path, per CLAUDE.md § Environment invariants; the orchestrator's own pre-registration/audit step is the enforcing check (no code-level test can catch a bare `python` invocation after the fact) |

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|---------------|--------|
| Three-verb allowlist (`aa4_git_object_provider.py`, Phase 2) | Four-verb allowlist (`stream_git_object_provider.py`, Phase 7, adds `for-each-ref`/`merge-base`, drops `status`) | Phase 7 | `demo1a_git_reader` copies the four-verb shape, not the three-verb or six-verb (`demo0_git_reader.py`, Phase 15) shape — each prior reader widened/narrowed its allowlist for its own phase's needs; D20-14 explicitly re-selects the four-verb shape |
| Hand-typed classification literals | Derived-only classification via a pinned precedence predicate, with a semantic-contradiction refusal if a stored value disagrees with the predicate re-applied | Phase 18 (D18-07) | D20-05 explicitly adopts this pattern for the authority-precedence field only; the technical state itself stays judged (D20-07), a deliberate departure from Phase 18's "everything derived" stance |

**Deprecated/outdated:** none — every precedent cited here is from the same milestone's immediate
predecessor phases (15, 18, 19) and is still the current pattern.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The recommended separate `demo1a_local_blob_hasher.py` helper (Pitfall 1) is architecturally acceptable under D20-14's "nothing is added" clause because it is a distinct module from `demo1a_git_reader`, not a widening of its allowlist | § Pitfall 1, § Recommended Project Structure | If the planner or a future audit reads D20-14 as forbidding *any* additional git verb anywhere in the phase's own code (not just within `demo1a_git_reader`'s own allowlist), this design needs a different resolution — e.g. computing the local-file comparison without shelling out to git at all (harder: would require reimplementing git's clean/smudge filter logic in Python, which is itself a "don't hand-roll" red flag). Flagging as the top open question for the discuss-phase/plan-checker to confirm. |
| A2 | `blocked-pending-authority` (D20-05's hyphenated prose spelling) should be normalized to `BLOCKED_PENDING_AUTHORITY` (Phase 18's existing literal, upper-snake-case) in the schema enum, rather than introducing a second casing convention | § Code Examples #6 | Low risk — either casing satisfies D20-05's substance; only a minor consistency/lint concern if wrong |
| A3 | The AA4-BLUTO-ONE-RUN-002 "governing expired-unused record" citation (§ Code Examples #8) should be recorded as a markdown-file-and-line citation rather than forced into the `commit:path:blob` citation form D20-07 otherwise requires for every row | § Code Examples #8 | If the plan-checker or schema strictly requires every citation to be `commit:path:blob`, this specific row needs either a schema carve-out or a synthetic blob citation of the ROADMAP.md/CLAUDE.md commit that last touched that line — needs an explicit planner decision, not a silent default |
| A4 | No new pytest fixture or conftest addition is needed beyond the new test files themselves (Wave 0 gap analysis) | § Validation Architecture | If the new tests need a shared repository-root fixture beyond what `tests/conftest.py` (if any) already provides, an additional Wave 0 gap exists; this session did not open `tests/conftest.py` to confirm |

**Risk note:** every other claim in this document is `[VERIFIED]` — a command run this session with
its literal output pasted above, or a `Read` of the cited source line range with a verbatim quote
beside it. Only A1-A4 above rest on judgement rather than direct measurement.

## Open Questions

1. **Does the separate local-blob-hash helper (Pitfall 1 / Assumption A1) need its own
   `checkpoint:human-verify` or is it approvable as a natural reading of D20-14's scope?**
   - What we know: D20-14 pins `demo1a_git_reader`'s allowlist at exactly four verbs and says
     "nothing is added." It does not explicitly address a *second* module for a *different*
     operation (hashing local files, never touching `origin/main`).
   - What's unclear: whether the phase's own read-only-proof narrative needs to explicitly disclose
     this fifth verb's existence as a deliberate, scoped exception, or whether CONTEXT.md's silence
     on it means the presence-class comparison should be computed some other way entirely (e.g.
     without git at all, replicating autocrlf filtering in pure Python — not recommended, see
     Pitfall 1's rationale).
   - Recommendation: the plan should include this as an explicit design note in the phase's
     read-only-proof narrative, with the rationale given in Pitfall 1, rather than silently adding a
     fifth verb to the count anywhere.

2. **What citation form does D20-07 require for governing records that are prose, not JSON
   (Assumption A3)?**
   - What we know: D20-07 requires "at least one `commit:path:blob` citation" per row. The
     AA4-BLUTO-ONE-RUN-002 governing record is two markdown lines (CLAUDE.md:80, ROADMAP.md's
     Standing Scope Constraint section), not a JSON blob with its own natural citation shape.
   - What's unclear: whether `commit:path:blob` for a markdown file (which does have a real blob,
     just not one shaped like a data record) satisfies the intent, or whether the schema should
     admit a distinct citation kind for this case.
   - Recommendation: cite `commit:path:blob` for the CLAUDE.md/ROADMAP.md file itself (it has a real
     blob like any other tracked file) — this satisfies the letter of D20-07 without a schema
     carve-out. Confirm with the planner that this reading is acceptable.

3. **Whether ROADMAP Phase 20 criterion 1 gets the same five-state amendment as RECON-01 (D20-06,
   explicitly left to the planner).**
   - What we know: ROADMAP.md line 974-977 currently reads "as reuse, adapt, reference-only or
     not-relevant" — the same four words RECON-01 is being amended away from.
   - What's unclear: nothing technical — this is purely a scope choice CONTEXT.md defers.
   - Recommendation: apply the same amendment for internal consistency (a reader comparing
     REQUIREMENTS.md and ROADMAP.md side by side should not see four states in one and five in the
     other), using the same raw-byte line-ending verification this research already performed
     (ROADMAP.md is CRLF-dominant: 1240 CRLF / 2 lone-CR / 3 LF-only [VERIFIED this session] — any
     edit must preserve CRLF on the touched lines, per the memory note on the Edit tool's LF
     normalization hazard).

## Sources

### Primary (HIGH confidence — commands run or files Read this session)

- `git` plumbing commands against this repository, this session: `merge-base`, `rev-list --count`,
  `diff --name-status`, `ls-tree -r`, `for-each-ref`, `rev-parse`, `hash-object`, `cat-file -p`,
  `log -1 --format=%H --`, `config --get core.autocrlf`. Every output quoted above is pasted
  verbatim from this session's own tool calls.
- `src/hayes_verify/stream_git_object_provider.py` — Read in full this session.
- `src/hayes_verify/demo0_git_reader.py` — Read in full this session.
- `src/hayes_verify/demo0_component_reuse_matrix.py` (lines 1-100, 908-950) — Read this session.
- `schemas/demo0_component_reuse_matrix.schema.json` (lines 1-50) — Read this session.
- `tests/test_stream_git_object_provider.py` (lines 86-135) — Read this session.
- `tests/test_demo0_git_reader.py`, `tests/test_demo0_component_reuse_matrix.py`,
  `tests/test_demo0_summary.py` (lines 700-760), `tests/test_demo0_terminal_determinism.py`
  (lines 390-430) — grepped/Read for named-test precedent this session.
- `.planning/v4.0-MILESTONE-START-RULINGS.md` (lines 146-227, the Q7-Q8 addendum) — Read this session.
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md` (line-ending bytes and RECON-01/criterion-1
  text) — Read this session.
- `pyproject.toml`, `.gitignore`, `CLAUDE.md` (§ Scope line 80) — Read this session.
- `generated/demo/demo_0_summary.json` (lines 1-9) — Read this session.

### Secondary (MEDIUM confidence)

- `.planning/phases/19-outputs-tooling-guarantees-the-terminal-gate/19-13-SUMMARY.md` (grepped for
  the exact full-suite pytest invocation precedent).

### Tertiary (LOW confidence / carried forward from CONTEXT.md without independent re-verification)

- The exact per-file counts inside the WS1-10/evaluator/AA4 named groups (11 onboarding modules, 9
  onboarding schemas, 4 evaluator family modules, 11 certifications, 2 bindings) are carried forward
  from CONTEXT.md's D20-01 and the milestone-start-rulings addendum text, not independently
  recounted path-by-path this session. The population's 289-row *total* and its 282A/7M split ARE
  independently re-verified (§ Code Examples #1); only the finer per-group breakdown within that
  total is carried from CONTEXT.md as-is. If a group count matters for a plan's task-sizing
  decision, re-count that specific group from `git diff --name-status` before committing to a task
  split.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependency, everything already pinned and in use.
- Architecture (git-reader shape, presence-class computation): HIGH for what already exists and was
  Read this session (`stream_git_object_provider.py`, `demo0_git_reader.py`); MEDIUM for the new
  `demo1a_local_blob_hasher` design, which is this research's own recommendation, not a pattern
  already shipped elsewhere in the tree.
- Pitfalls: HIGH — Pitfall 1 (the autocrlf misclassification) was directly reproduced and corrected
  this session with pasted before/after output; Pitfall 2 and 3 follow directly from the verified
  four-verb allowlist and merge-base semantics.
- Population batching / judgement authoring strategy: MEDIUM — a reasoned recommendation, not a
  pattern copied from an existing shipped module (no prior phase authored 289 judged rows at once).

**Research date:** 2026-09-15
**Valid until:** this phase's own commit (the population diff, presence classes, and all blob IDs
are pinned to two immutable SHAs and will not change; however, the HEAD reflog entry count and the
full-suite runtime figures are living numbers that will have moved by the time this phase executes —
re-measure those two specifically, do not trust the literals pasted here for them).
