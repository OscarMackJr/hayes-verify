# Phase 7: Stream Evidence Readers - Research

**Researched:** 2026-09-01
**Domain:** Git-object-store reading, pure/impure decision-module architecture, JSON Schema
governance envelopes — all internal to this repository, no external services
**Confidence:** HIGH

<user_constraints>
## User Constraints (from CONTEXT.md)

### Locked Decisions

**Stream addressing and anchoring**

- **D7-01:** Address every stream by full 40-character commit name, pinned in a committed
  manifest. A gate asserts the abbreviated forms written inside the source records (`ADAPT-05`'s
  own `b51c050f63`, CPP3's six 10-character `required_evidence_commits`) expand to exactly those
  names.
- **D7-02:** The Ruby and C++ objects are not reachable from any ref. Report that; never repair
  it. The envelope carries anchor status as a first-class typed field. The layer does not create
  tags, branches, or any other ref. Phase 7 surfaces a named recommendation for a human; it does
  not act on it and does not rule on it.
- **D7-03:** An unresolvable pinned object produces both a governed `BLOCKED` envelope (its own
  reason code, never a silent omission) **and** a separate test asserting the three streams resolve
  against the live object store, so a pruned object turns the suite red.
- **D7-04:** All three adapters use one addressing mechanism against one provider. AA4 reads by
  pinned commit name too, not by path at `HEAD`.
- **D7-05:** AA4 pins to the `v1.0.1` tag's commit, `c40a4eb8cbd78d1023c51e7f59a9b447a130fd8b`.

**Envelope shape and reason vocabulary**

- **D7-06:** The portfolio envelope gets its own schema with its own `$id`, reusing
  `$defs`/`$ref` and `allOf`/`if`/`then` state-to-reason coupling. A **new** schema, not a
  widening of `schemas/aa4_governed_result.schema.json` (that schema pins `module` to
  `^aa4_[a-z0-9_]+$` and `mode` to const `STATIC` — reuse would force an `aa4_` prefix onto Ruby
  and C++, the identity blurring IDENT-03 exists to prevent).
- **D7-07:** A distinct reason-code namespace per stream — `PORT_AA4_*`, `PORT_RB_*`,
  `PORT_CPP3_*`.
- **D7-08:** Two typed top-level state fields, never one: `read_state` (`RESOLVED`/`BLOCKED`, the
  reader's own verdict about reading, nothing else) and `stream_recorded_state` (transcribed
  verbatim from that stream's own artifact, per stream, **never normalized into a shared enum**).
- **D7-09:** Pure adapters, one impure provider — the D2-07 shape, unchanged. The three adapters'
  transitive import closure is exactly `{__future__, typing}`, provable by `assert_pure`
  **verbatim**.
- **D7-10:** The impure provider is a new sibling module; `aa4_git_object_provider.py` stays
  byte-unchanged. It carries the same three capability controls **verbatim**, not by reference:
  `ALLOWED_GIT_VERBS` (whitelist), `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES`,
  `repository_root_confirmed`.

**The read-don't-recompute boundary**

- **D7-11:** Verbatim transcription of the source artifact — not projected, not curated. Nothing
  renamed, reordered, or summarized.
- **D7-12:** Cited-hash verification is reference integrity and it fails closed. A citation that
  resolves to different bytes sets `read_state: BLOCKED` with its own reason code.
- **D7-13:** The layer never adjudicates a stream's own numbers. The adapter transcribes and does
  not check internal-consistency claims like `22 == 22`.
- **D7-14:** "Transcribed, not derived" is proven by hash identity against the pinned object. The
  impure provider computes the source blob's `sha256` from the raw bytes it read; the envelope
  carries it; a gate asserts it equals the hash of the object at the pinned commit. An AST gate
  asserting no arithmetic on transcribed values was considered and **not chosen** (deferred).
- **D7-15:** Cross-stream assertions are carried verbatim *and* flagged in a typed
  `cross_stream_assertions` field (stream that made the claim, stream it is about, the key). No
  stated consumer rule in prose (that would be prose asserting a control).

**Citation resolution (REF-01)**

- **D7-16:** The citation set is the layer's direct citations plus one level inside the
  transcribed artifacts — nine objects total (enumerated below in Canonical Facts, all re-measured
  2026-09-01 in this research session and confirmed still resolving). Direct-only rejected as
  near-vacuous; full transitive closure rejected as unbounded across a 68,517-commit store.
- **D7-17:** Abbreviated OIDs are expanded to full names and the expansion is pinned; ambiguity is
  its own `BLOCKED` reason code. All six CPP3 abbreviations disambiguate to exactly one object
  (re-confirmed this session).
- **D7-18:** The `BLOCKED` path is observed red through the real adapter and the real provider — a
  fixture stream record citing a deliberately non-existent OID, plus an ambiguous-prefix case,
  driven through the real adapter and real provider against this repository. A monkeypatched
  provider was rejected: it would prove only the adapter's classification, not the provider's own
  not-found/ambiguity handling.
- **D7-19:** A fixed, named three-stream set, asserted by the reader itself. A run producing fewer
  than three envelopes fails in **Phase 7**, regardless of cause.

### Claude's Discretion

None at the decision level — the user selected the recommended option in all seventeen questions
across all four discussed areas. Downstream agents retain normal latitude on implementation shape:
module and schema file names, manifest key structure, envelope field names beyond the ones named
above, test function names, and plan/wave decomposition — subject to the D5-16 name-marker
collision rule, the no-`conftest.py` convention, and the credential-sweep rule about synthetic
controls (all detailed below in Architecture Patterns / Common Pitfalls).

### Deferred Ideas (OUT OF SCOPE)

- Creating local anchor tags for the Ruby and C++ commits — a human governance decision, prepared
  as a non-binding recommendation only.
- Byte-comparing every stream artifact before and after a full layer run — REF-03, Phase 8.
- Detecting merged/averaged/collapsed stream identities — IDENT-02, Phase 8.
- Failing a portfolio claim resting on the wrong stream's authority — IDENT-03, Phase 8 (Phase 7's
  `cross_stream_assertions` field is the surface it fires on).
- The technical coverage matrix and portfolio certification gate — CERT-01..03, Phase 9.
- An AST gate asserting no arithmetic on transcribed values — considered under D7-14, not chosen.
- Full transitive closure of citations — rejected under D7-16 as unbounded.
- D9-01..03, the one-run request package — deferred behind v2.0.
</user_constraints>

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| ADAPT-01 | Reader resolves each stream's evidence chain from committed Git objects, never a working-tree file, never another repository | Impure provider pattern (§ Architecture Patterns) built on `aa4_git_object_provider.py`'s three verbs (`cat-file`, `rev-parse`); § Canonical Facts confirms all pinned commits and citations resolve via `git cat-file`/`git rev-parse` against *this* object store only |
| ADAPT-02 | Governed envelope per stream; missing/ambiguous/unresolvable artifact -> governed `BLOCKED` with its own reason code, never inferred PASS, never silent omission | New portfolio schema's `allOf`/`if`/`then` state-reason coupling (§ Architecture Patterns, Pattern 1); D7-19's fixed three-stream assertion; § Validation Architecture maps each failure mode to a named test |
| ADAPT-03 | AA4 adapter reports recorded state (0 executions, expired/unconsumed authorization, D8 closed) by reading committed records, no recomputation | § Canonical Facts shows the exact four-record AA4 shape at `c40a4eb`; § Don't Hand-Roll on why the adapter must not assert `22==22`-style internal consistency (D7-13) |
| ADAPT-04 | Ruby adapter reports RB-6G closure chain's recorded state from committed governance objects | § Canonical Facts: measured RB6G18 record content, `published_closure.raw_git_blob_sha256` verified against the live blob (§ Code Examples) |
| ADAPT-05 | C++ adapter reports CPP3 closeout state (22 controls, 0 failures, 0 persistent control results), does not imply persistent evidence | § Canonical Facts: measured CPP3 record content including `persistent_control_results: 0`; D7-11's verbatim-transcription rule is what prevents an implied claim |
| REF-01 | Every cited artifact resolves to a committed object; unresolvable citation fails the gate, never skipped/dropped | § Canonical Facts: all nine D7-16 citations independently re-resolved this session with correct object types; § Common Pitfalls on OID-as-subprocess-argument injection; § Validation Architecture's negative control (D7-18) |
</phase_requirements>

## Summary

Phase 7 is a pure read-and-cite layer over three already-closed, already-governed evidence chains.
Nothing about this phase is exploratory: every one of the seventeen implementation questions was
already decided in `07-CONTEXT.md`, and this research's job was to (a) locate the exact reusable
code this plan must cite by name rather than invent, and (b) re-verify every measured claim
CONTEXT.md rests on, against the live repository, today. All of it held. `git for-each-ref
--contains` returns nothing for both non-AA4 commits, `git merge-base --is-ancestor` confirms
neither is reachable from `HEAD`, the sibling worktree at `C:/temp/hayes-rb0-benchmark` is
genuinely the only anchor, `v1.0.1` genuinely dereferences to `c40a4eb...`, and all nine D7-16
citation objects resolve today with the exact object types the manifest will pin. The RB6G18
citation's own `raw_git_blob_sha256` field was independently recomputed from the raw git blob bytes
and matches exactly — proof that D7-14's hash-identity gate is not merely well-designed, it is
provable against real data that already exists.

The two structural things a plan must get right that CONTEXT.md leaves to discretion: (1) the new
impure provider and the three pure adapters must be built as a *direct copy* of the D2-07
pure/impure split `aa4_git_object_provider.py` + `aa4_real_evidence.py` already demonstrate — this
research locates the exact reusable functions, gates, and their file:line anchors; (2) every new
file this phase adds must be checked against the D5-16 eleven-name-marker collision list *and*
against the four `aa4_*` glob patterns three separate Phase-5 gates sweep on (`src/hayes_verify/
aa4_*.py`, `tests/aa4_*.py`, `tests/test_aa4_*.py`, `tests/fixtures/aa4_*/**/*.py`) — a new file
matching any of those four patterns is silently pulled into Phase 5's already-closed, byte-pinned
golden governance map and turns a closed phase's gate red for a reason that has nothing to do with
Phase 7. Phase 6 solved this by deliberately choosing a non-`aa4_`-prefixed name (`d8_closure_*`)
for its own new `tests/` files while keeping the `aa4_` prefix only for a `schemas/` file (which no
sweep globs). Phase 7 should follow that precedent exactly: name new `tests/` and
`src/hayes_verify/` files with a non-`aa4_` stem (e.g. `stream_evidence_*` / `portfolio_*`), and if
any file's name is later judged to need the `aa4_` prefix, budget an explicit golden-artifact
regeneration task rather than let the sweep surprise a reviewer.

**Primary recommendation:** Copy `aa4_git_object_provider.py`'s three capability controls verbatim
into a new sibling impure module (per D7-10); build three pure adapter modules each importing only
`__future__`/`typing` and driven by an injected zero-argument Protocol (per D7-09, mirroring
`aa4_real_evidence.py`'s seam shape); author one new schema copying `aa4_governed_result.schema.json`'s
`$defs`/`allOf`/`if`/`then` mechanism with a widened `module` pattern and no `mode` const; name every
new file outside the four `aa4_*` glob patterns Phase 5's gates sweep on.

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Read raw bytes from Git object store (`cat-file`, `rev-parse`) | Impure provider (new sibling to `aa4_git_object_provider.py`) | — | Only tier permitted `subprocess`; D2-07/D7-10 shape |
| OID expansion/disambiguation, hash computation | Impure provider | — | Requires `git rev-parse --disambiguate` and `hashlib.sha256` over raw bytes; both need the subprocess/byte-reading boundary |
| Per-stream governed decision (RESOLVED vs BLOCKED, reason codes) | Pure adapter (3x, one per stream) | — | D7-09: closure exactly `{__future__, typing}`; classifies what the provider hands it, raises nothing (D-05) |
| Reference-integrity check (cited hash == stated hash) | Pure adapter | Impure provider (computes the hash) | D7-12/D7-14: the provider computes; the adapter classifies. Computation is impure I/O, judgement is pure decision |
| Envelope schema validation | Schema (JSON Schema, `jsonschema` lib already a project dependency) | Pure adapter (constructs conforming dict) | Same split `aa4_governed_result.schema.json` + its four producing modules already use |
| Pinned-manifest storage (full 40-char SHAs) | Committed repo artifact (`schemas/` or similar, static JSON) | — | D7-01/D6-02 derive/pin discipline; not code, a governance record |
| Anchor-status recommendation (worktree-only reachability) | Pure adapter (typed field) + prepared-recommendation doc | Human governance decision (out of scope for code) | D7-02: the layer reports, a human rules |

## Standard Stack

No new external dependency is introduced. Every capability this phase needs is already present in
the project's dependency set or the standard library.

### Core

| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| `jsonschema` | 4.23–4.x (already pinned, `pyproject.toml` `>=4.23,<5`) | Validates the new portfolio envelope schema, same as all four AA4 modules | Already the project's sole schema-validation dependency; `Draft202012Validator` is the class every existing schema test imports |
| Python stdlib `subprocess` | 3.12.10 (measured, `./.venv/Scripts/python.exe --version`) | The impure provider's sole means of reaching git | D2-07's confined boundary; no alternative library is sanctioned anywhere in this tree |
| Python stdlib `hashlib` | 3.12.10 | `sha256` for D7-14's hash-identity gate | Already used identically in `src/hayes_verify/aa4_run_record_sink.py:112-116` (`record_sha256`) — direct precedent for computing and carrying a digest through an impure module |
| Python stdlib `json` | 3.12.10 | Parsing the blob bytes the provider reads | Every existing provider (`aa4_git_object_provider.py:258`) does this identically: `json.loads(blob_bytes.decode("utf-8"))` inside a caught `except Exception` (D-05) |

### Supporting

| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| `git` CLI | 2.54.0.windows.1 (measured, `git --version`) | The only object-store reader; invoked via `subprocess.run(["git", "-C", ...])`, never a Python git binding (no `pygit2`/`GitPython` anywhere in this project) | Every read: `cat-file -e`/`cat-file blob`/`rev-parse`/`rev-parse --disambiguate` |

### Alternatives Considered

| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Shelling out to `git` | `pygit2` / `GitPython` (libgit2 bindings) | Not installed, not on the allowlist in `pyproject.toml`, and would be a genuinely new dependency requiring the D-01 pin discussion; the existing Phase 2 provider already proves the subprocess approach works and is auditable in one file. Not recommended — would contradict D7-10's "copy the Phase 2 shape verbatim" instruction. |

**Installation:** None. No `pip install` step belongs in this phase's plan.

**Version verification:**
```
./.venv/Scripts/python.exe -c "import jsonschema; print(jsonschema.__version__)"
git --version
```
Both already verified above; `jsonschema` version was not separately re-queried since `pyproject.toml`'s existing pin (`>=4.23,<5`) already governs it and this phase adds no new schema-validation feature beyond what all four v1.0 modules already exercise.

## Package Legitimacy Audit

**Not applicable.** This phase installs no new external package. `slopcheck` was not run because
there is nothing in scope for it to check — every import Phase 7's code will use (`__future__`,
`typing`, `subprocess`, `hashlib`, `json`, `pathlib`, `jsonschema`) is either Python stdlib or the
one pre-existing, already-pinned third-party dependency (`jsonschema`) every other AA4 module
already imports identically. No packages were removed, flagged, or approved because none were
evaluated.

## Architecture Patterns

### System Architecture Diagram

```
   Committed Git object store (this repository, read-only)
        │
        │  git -C <root> -c <config overrides> {cat-file|rev-parse} ...
        ▼
   ┌─────────────────────────────────────────────────────────┐
   │  Impure Git object provider (new sibling module,         │
   │  D7-10 -- copies aa4_git_object_provider.py's three      │
   │  capability controls verbatim)                           │
   │    - resolve_commit(oid_or_prefix) -> full 40-char SHA   │
   │        or AMBIGUOUS / NOT_FOUND marker                   │
   │    - read_blob_at(commit, path) -> (bytes | None,        │
   │        sha256_hex)                                       │
   │    - object_exists(oid) -> bool                          │
   │    - commit_reachable_from_any_ref(oid) -> bool           │
   │        (git for-each-ref --contains)                     │
   │    - is_ancestor_of_head(oid) -> bool                    │
   │        (git merge-base --is-ancestor)                    │
   └─────────────────────────────────────────────────────────┘
        │  raw bytes + sha256 + reachability booleans, as a plain dict
        │  (zero-argument Protocol call, everything bound at construction --
        │   the GitObjectSnapshotProvider contract shape)
        ▼
   ┌───────────────┐   ┌───────────────┐   ┌───────────────┐
   │ AA4 adapter    │   │ Ruby adapter   │   │ C++ adapter    │   (3x pure decision
   │ (pure)         │   │ (pure)         │   │ (pure)         │    modules, import
   │ reads 4 files  │   │ reads 1 file   │   │ reads 1 file   │    closure exactly
   │ @ c40a4eb...   │   │ @ 01954bdf...  │   │ @ b51c050f...  │    {__future__,typing},
   │                │   │                │   │                │    D7-09/assert_pure)
   └───────┬────────┘   └───────┬────────┘   └───────┬────────┘
           │ builds PORT_AA4_*      builds PORT_RB_*       builds PORT_CPP3_*
           │ reason codes           reason codes            reason codes
           ▼                        ▼                        ▼
   ┌─────────────────────────────────────────────────────────┐
   │  Portfolio envelope, one per stream                       │
   │  (validated against new schemas/*.schema.json --          │
   │   copies aa4_governed_result.schema.json's                │
   │   $defs/$ref + allOf/if/then mechanism, NOT $ref'd to it)  │
   │    read_state: RESOLVED | BLOCKED                          │
   │    stream_recorded_state: <verbatim per-stream string>     │
   │    cross_stream_assertions: [...]  (D7-15)                 │
   │    anchor_status: {reachable_from_ref, is_ancestor_of_head,│
   │                     anchoring_worktree}  (D7-02)            │
   │    citations: [{oid, type, hash_verified}, ...]  (D7-16)   │
   └─────────────────────────────────────────────────────────┘
           │
           ▼
   Fixed three-envelope result set (D7-19) -- exactly 3, asserted by the
   reader itself; fewer than 3 fails in Phase 7, not Phase 9.
```

Entry point: the reader is invoked (by a test, not by any live/automated trigger — this milestone
authorizes no execution surface beyond fixture tests) with the pinned-manifest full SHAs already in
hand. It calls the impure provider once per stream to obtain raw bytes + reachability, then calls
the corresponding pure adapter to classify. No adapter ever imports the provider module directly;
both are wired through an injected Protocol, exactly as `aa4_live_runtime.py` never imports
`aa4_git_object_provider.py` (enforced by
`tests/test_aa4_live_runtime_purity.py::test_runtime_does_not_import_the_git_provider`).

### Recommended Project Structure

```
src/hayes_verify/
├── <new_impure_provider>.py     # e.g. stream_git_object_provider.py — D7-10's new sibling module
├── <new_aa4_stream_adapter>.py  # pure, PORT_AA4_* codes
├── <new_ruby_stream_adapter>.py # pure, PORT_RB_* codes
└── <new_cpp_stream_adapter>.py  # pure, PORT_CPP3_* codes
schemas/
├── <new_portfolio_envelope>.schema.json   # D7-06: new $id, does not widen aa4_governed_result
└── <new_stream_manifest>.json             # D7-01: committed pinned full-SHA manifest (data, not schema)
tests/
├── test_<new_impure_provider>.py          # mirrors test_aa4_git_object_provider.py's conventions:
│                                            #   monkeypatched subprocess.run for verb-refusal tests,
│                                            #   real git for round-trip tests, tmp_path decoy repos
│                                            #   for CR-02/CR-03-style confinement controls
├── test_<aa4_stream_adapter>_purity.py    # assert_pure(...) imported from test_aa4_launcher_purity
├── test_<ruby_stream_adapter>_purity.py
├── test_<cpp_stream_adapter>_purity.py
├── test_<portfolio_envelope>_schema.py    # mirrors test_aa4_governed_result_schema.py
└── test_<reader>_citation_resolution.py   # D7-18's negative control: real adapter + real
                                             #   provider + synthetic non-existent/ambiguous OID
```
**Naming caution (see § Common Pitfalls, "The four-glob sweep"):** avoid stems matching
`aa4_*.py` / `test_aa4_*.py` under `tests/`, and `aa4_*.py` under `src/hayes_verify/`, unless the
plan explicitly budgets a Phase-5-golden-artifact regeneration task. `schemas/*.json` carries no
such sweep (per `d8_closure_structural_map.py`'s own F1 naming rationale), so an `aa4_`-prefixed
schema filename is safe.

### Pattern 1: Pure adapter / impure provider split (D2-07, D7-09/D7-10)

**What:** All git access and JSON parsing happen in exactly one impure module. Every consumer of
that module receives a plain dict (or a small set of typed values) through an injected
zero-argument callable; no consumer imports the impure module by name.

**When to use:** Any Phase 7 code that needs to read from the git object store or parse bytes.

**Example (from the existing shipped precedent, `src/hayes_verify/aa4_git_object_provider.py:214-273`):**
```python
# Source: src/hayes_verify/aa4_git_object_provider.py (Phase 2, D2-07)
class GitObjectSnapshotProvider:
    """Implements the `GitObjectProvider` Protocol `aa4_live_runtime.py` consumes.

    `__init__` takes the artifact path and repository root as construction arguments -- the
    Protocol contract itself is zero-argument, so anything the provider needs to know must be
    bound at construction time, not passed at call time.
    """

    def __init__(
        self,
        artifact_path: str = DEFAULT_BINDING_ARTIFACT_PATH,
        repository_root: Path = REPOSITORY_ROOT,
    ) -> None:
        self._artifact_path = artifact_path
        self._repository_root = repository_root

    def __call__(self) -> dict:
        # No caching, no module-level mutable state of any kind: every call re-executes git
        # fresh, so a dirty-check always observes current state (D2-03).
        ...
```
The new Phase 7 provider should follow this exact shape — construction-time binding, zero-argument
`__call__`, no memoization (confirmed still tested by
`tests/test_aa4_git_object_provider.py::test_provider_never_memoizes_git_results`) — but its
`__call__` contract will need to accept which of the three streams' commit/path pairs it is being
asked to resolve, since (unlike Phase 2's single fixed artifact) Phase 7 resolves nine distinct
citation objects across three commits. A per-call-site constructed instance (one instance per
citation to resolve, each bound at construction to its own `(commit, path_or_oid)` pair) is the
literal, minimal-deviation way to keep the zero-argument contract while covering nine objects — no
plan needs to widen the Protocol to accept call-time arguments.

### Pattern 2: The verb allowlist bounds the verb, not the capability (CR-02/CR-03, D7-10)

**What:** Three independent controls, not one, must all be copied verbatim into the new provider:
`ALLOWED_GIT_ENV_NAMES` (environment rebuilt, not filtered), `GIT_CONFIG_OVERRIDES` (`-c` flags
that outrank every config file, closing the `core.fsmonitor` arbitrary-program-execution vector
CR-03 measured), and `repository_root_confirmed` (defence in depth — the child git must agree its
toplevel is the constructed root).

**When to use:** Every subprocess invocation the new provider makes.

**Example (verbatim source to copy, `src/hayes_verify/aa4_git_object_provider.py:57-115`):**
```python
# Source: src/hayes_verify/aa4_git_object_provider.py:57-115
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset({"cat-file", "rev-parse", "status"})
ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset({
    "PATH", "PATHEXT", "SYSTEMROOT", "SystemRoot", "WINDIR", "COMSPEC", "TEMP", "TMP",
    "TMPDIR", "HOME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "APPDATA", "LOCALAPPDATA",
    "PROGRAMDATA", "LANG", "LC_ALL",
})
GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false", "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat", "core.askPass=", "core.sshCommand=false", "credential.helper=",
    "protocol.ext.allow=never",
)
```
Phase 7's provider needs no verb beyond `cat-file` and `rev-parse` (plus `rev-parse
--disambiguate` for D7-17 and `for-each-ref --contains` / `merge-base --is-ancestor` for D7-02's
anchor-status field — **these two are new verbs not on the Phase 2 allowlist** and must be added
deliberately, each with its own read-only justification, since D7-10 says the verbs Phase 7 needs
are "already on the Phase 2 allowlist" for `cat-file`/`rev-parse` but D7-02's anchor-status field
cannot be produced by either of those alone). See § Open Questions.

### Pattern 3: D-05, classify never raise

**What:** Every provider exception is caught at the consuming seam and converted to a governed
stop with a named reason code.

**Example (`src/hayes_verify/aa4_git_object_provider.py:256-260`):**
```python
# Source: src/hayes_verify/aa4_git_object_provider.py:256-260
if blob_bytes is not None:
    try:
        committed_parsed = json.loads(blob_bytes.decode("utf-8"))
    except Exception as exc:  # noqa: BLE001 -- classify, never propagate (D-05)
        committed_parse_error = type(exc).__name__
        committed_parsed = None
```

### Pattern 4: Schema-plus-runtime-validator, and the `allOf`/`if`/`then` state-reason coupling

**What:** `schemas/aa4_governed_result.schema.json:42-67` couples `state` to the shape of `reasons`
so a `BLOCKED` record with an empty `reasons` array (or a `READY_STATIC` record with a non-empty
one) is invalid by construction. D7-06 requires reproducing this *mechanism*, not `$ref`-ing across
to the existing schema.

**Example (the mechanism to reproduce, `schemas/aa4_governed_result.schema.json:42-67`):**
```json
"allOf": [
  {
    "if": { "required": ["state"], "properties": { "state": { "const": "READY_STATIC" } } },
    "then": { "properties": { "reasons": { "maxItems": 0 }, "primary_reason": { "type": "null" } } }
  },
  {
    "if": { "required": ["state"], "properties": { "state": { "const": "BLOCKED" } } },
    "then": { "properties": { "reasons": { "minItems": 1 }, "primary_reason": { "type": "string" } } }
  }
]
```
The new portfolio schema's `state` enum is `["RESOLVED", "BLOCKED"]` (D7-08's `read_state`), the
same two-value shape but a different vocabulary — copy the `if`/`then` pair, substitute the enum
values.

### Anti-Patterns to Avoid

- **Reusing `aa4_governed_result.schema.json` via `$ref` for the portfolio envelope:** forces an
  `aa4_` prefix onto Ruby/C++ modules (schema's own `module` pattern) — explicitly rejected by
  D7-06.
- **Folding `read_state` and `stream_recorded_state` into one field:** the D-11 conflation this
  project has caught three times already; would make every AA4 envelope (recorded state is
  blocked by design) indistinguishable from a total read failure.
- **Asserting a stream's own internal-consistency claims** (e.g. CPP3's `expected_records ==
  observed_records`): this is re-derivation, explicitly forbidden by D7-13 and by the milestone's
  hard boundary.
- **Building an AST gate that asserts the adapters perform no arithmetic:** considered and
  rejected under D7-14 — gates asserting an absence are the exact class Phase 1 shipped without
  ever writing (T-1-19/T-1-22), and CLAUDE.md names this failure mode directly.
- **A monkeypatched provider for the D7-18 negative control:** proves only the adapter's
  classification, not the provider's own not-found/ambiguity handling — rejected explicitly.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Reading a git object at a specific commit | A new subprocess wrapper from scratch | Copy `aa4_git_object_provider.py`'s `_run_git`/`_git_env` shape verbatim (D7-10) | Three independently-measured attack vectors (CR-02 ambient `GIT_DIR`, CR-03 `core.fsmonitor` arbitrary-program execution, confinement bypass) are already found and closed there; re-deriving them from scratch risks reproducing the same three defects Phase 2's own code review found |
| Verifying an abbreviated OID expands unambiguously | Custom prefix-matching logic against `git cat-file --batch-all-objects` output | `git rev-parse --disambiguate=<prefix>` (native git primitive, one line count = one match) | Re-measured this session: single command, single line of output per unambiguous match, empty or multi-line for ambiguous/absent — no reason to reimplement git's own object-name disambiguation |
| Detecting whether a commit is reachable from any ref | Walking `git log --all` and hand-checking ancestry | `git for-each-ref --contains <oid>` (empty output = unreachable) plus `git merge-base --is-ancestor <oid> HEAD` (exit code 0/1) | Both are the exact commands D7-02's own measurement used and that this research re-ran to confirm; native git plumbing, not a derived algorithm |
| Coupling envelope state to required reason shape | Hand-written `if state == "BLOCKED": assert reasons` logic scattered through the adapter | JSON Schema's own `allOf`/`if`/`then` (Pattern 4 above) | Makes the invariant "a BLOCKED envelope always carries at least one reason" a property of the *data*, checkable by any consumer, not a property only this code path happens to enforce |
| Computing a byte-identity hash of transcribed content | A bespoke normalized-JSON hash | `hashlib.sha256` over the *raw bytes the provider read*, never the parsed-and-re-serialized dict | `aa4_run_record_sink.py:112-116`'s `record_sha256` hashes a canonical *serialization*, which is the wrong precedent here — D7-14 needs the hash of the untouched blob bytes, proven this session to already equal RB6G18's own `raw_git_blob_sha256` field when computed that way |

**Key insight:** every hard part of this phase (safe git subprocess invocation, OID
disambiguation, ref-reachability) already has a proven, gate-tested implementation or a single
native git command in this repository or in git itself. The actual new work is composition — three
small pure adapters and one new schema — not new low-level mechanism.

## Common Pitfalls

### Pitfall 1: An externally-sourced OID string reaches `subprocess` as a leading-dash argument

**What goes wrong:** A citation OID beginning with `-` (e.g. a corrupted or adversarially-crafted
record field) is passed as a positional argument to `git cat-file`/`git rev-parse` and is
interpreted as a command-line option rather than an object name, producing a different failure
mode (a git usage error, exit 129) than the "not found" (exit 128) the classify-never-raise logic
expects.

**Why it happens:** git's own argument parser does not distinguish "this looks like an option" from
"this is an object name" unless a `--` separator is used or the caller pre-validates the string
shape.

**How to avoid:** Validate every OID string against `^[0-9a-f]{4,40}$` (git's own minimum
abbreviation length is 4 hex characters) *before* it ever reaches `subprocess.run`, and reject
anything else as a malformed-citation governed stop rather than letting it reach the git argv.

**Warning signs:** `[VERIFIED: measured this session]` — reproduced directly against this
repository's own git 2.54.0:
```
$ git cat-file -t "--upload-pack=x"
error: unknown option `upload-pack=x'
... (exit 129, not "Not a valid object name")
```
This is a genuinely different failure shape from a not-found OID (`fatal: Not a valid object name
--foo`, exit 128, when using `--` separation) and would need its own reason code if not pre-filtered.
The cleanest fix is a regex guard before the subprocess call, named and tested directly — this is
exactly the kind of check CLAUDE.md's threat-model rule requires a named enforcing test for, not
prose asserting the provider "only accepts valid OIDs."

### Pitfall 2: The four-glob sweep silently annexes a new `aa4_`-prefixed file into a closed phase's golden artifact

**What goes wrong:** Any new file matching `src/hayes_verify/aa4_*.py`, `tests/aa4_*.py`,
`tests/test_aa4_*.py`, or `tests/fixtures/aa4_*/**/*.py` is picked up by three independent,
already-shipped Phase 5 derivations: the lint surface
(`tests/test_aa4_suite_lint.py::_derive_aa4_lint_surface`), the coverage-analyser test surface
(`tests/aa4_suite_coverage_analyser.py::derive_test_surface`, which globs
`tests/test_aa4_*.py`), and the structural-map golden artifact
(`tests/aa4_suite_structural_map.py`, whose `GOLDEN_PATH` is
`tests/fixtures/aa4_suite/aa4_suite_governance_map.json`, byte-pinned since Phase 5 closed). A new
matching file turns `test_structural_map_matches_the_golden_byte_for_byte` (or the lint-surface
gate) red — for a file that has nothing to do with Phase 5.

**Why it happens:** The sweep is deliberately unscoped by phase — that is D5-08/D5-16's own
intentional design (a hand-written enumeration would itself be the "narrow the derivation to match
the map" defect class CLAUDE.md forbids). It reaches every file on disk matching the pattern,
including files a later phase adds.

**How to avoid:** Phase 6 already solved this exact problem for its own new `tests/` files — see
`tests/d8_closure_structural_map.py:26-44`'s "F1 naming rationale": name new `tests/` files with a
non-`aa4_`-prefixed stem (Phase 6 used `d8_closure_*`; Phase 7 should use something like
`stream_evidence_*` or `portfolio_*`). `schemas/*.json` carries no such sweep, so an
`aa4_`-prefixed *schema* filename remains safe if desired for consistency with the existing schema
directory's naming convention. Before adding any new filename, re-run
`tests/test_aa4_suite_structural_map.py` and `tests/test_aa4_suite_lint.py` and confirm they stay
green — this is the D5-16 "re-run the prior surface gates" discipline, made concrete for this
phase.

**Warning signs:** `test_structural_map_matches_the_golden_byte_for_byte` or
`test_the_lint_command_reaches_every_derived_aa4_file` turning red immediately after a new file is
added, with no content change to any Phase 5 file.

### Pitfall 3: `--basetemp=.pytest-temp` collision if the D7-18 negative control uses a throwaway repository

**What goes wrong:** `pyproject.toml` pins `addopts = "--basetemp=.pytest-temp"`. If the D7-18
negative-control test (or the provider's own fixture suite, following
`tests/test_aa4_git_object_provider.py`'s `_decoy_repo` pattern) builds a throwaway git repository
under `tmp_path`, two concurrent pytest processes in this tree delete each other's live
`tmp_path` content (a documented, previously-observed hazard in this project's memory).

**Why it happens:** `--basetemp` is a fixed, non-randomized path, so `tmp_path` resolves to the
same location across separate pytest invocations rather than a fresh temp directory per run.

**How to avoid:** D7-18 does **not** need a throwaway repository — it needs a synthetic stream
record (a fixture JSON citing a deliberately non-existent OID and an ambiguous prefix) driven
through the real adapter and the real provider *against this repository's own object store*
(`REPOSITORY_ROOT`), exactly as `tests/test_aa4_git_object_provider.py`'s non-decoy tests already
do for round-trip and confinement-failure cases. Only the CR-02/CR-03-style environment-redirect
controls (if Phase 7's provider needs its own confinement tests, mirroring Phase 2's) need a decoy
repository at all, and if so, follow `_decoy_repo`'s existing pattern exactly (it already lives
safely under `.pytest-temp/`, which is gitignored) rather than inventing a new temp-repo
convention. Before running the suite twice in the same session, check for a second live pytest
process.

**Warning signs:** A test that builds a repository under `tmp_path` intermittently fails or
reports missing files with no code change, especially when run alongside another pytest invocation
in a different terminal.

### Pitfall 4: A new git verb (`for-each-ref`, `merge-base`) is invoked without extending `ALLOWED_GIT_VERBS`

**What goes wrong:** D7-02's anchor-status field needs `git for-each-ref --contains <oid>` and
`git merge-base --is-ancestor <oid> HEAD` — **neither verb (`for-each-ref`, `merge-base`) is on
the existing three-verb allowlist** (`cat-file`, `rev-parse`, `status`). D7-10 states the verbs
Phase 7 needs "are already on the Phase 2 allowlist," which is true for citation resolution
(`cat-file`, `rev-parse`) but not for the anchor-status field D7-02 separately requires.

**Why it happens:** D7-10's own rationale was written before D7-02's anchor-status requirement was
cross-checked against the verb list; both are true statements about different parts of the phase.

**How to avoid:** The new provider's allowlist must be widened deliberately — as its own two-item
addition, each independently justified as read-only (both `for-each-ref` and `merge-base
--is-ancestor` are read-only plumbing commands, no working-tree or index mutation possible) —
rather than silently reusing the exact Phase 2 tuple and hoping it happens to cover the new need.
This is a genuine, small scope decision the plan must make explicitly, not an oversight to fix
later.

**Warning signs:** `UnsupportedGitVerbError` raised (the class already exists and is the correct
signal) the first time an anchor-status check is attempted without widening the allowlist.

## Code Examples

### Verifying a cited hash equals the pinned object's own bytes (D7-12/D7-14 proof, reproduced this session)

```python
# Source: this research session, ./.venv/Scripts/python.exe, reproducing D7-12's claim end to end
import hashlib, subprocess

blob = subprocess.run(
    ["git", "cat-file", "blob", "19dea0ade119f5ae04f29240300bd2177493f38b"],
    capture_output=True, check=True,
).stdout
digest = hashlib.sha256(blob).hexdigest()
assert digest == "cfd8b78daa134eec1b8e8ca9f1e8d4c96161c0ff6a8a91af418e077b6f75eb76"  # holds today
```
This is exactly the computation D7-14's gate needs: raw bytes in, `sha256` out, compared against
the value the RB6G18 record already states for itself (`published_closure.raw_git_blob_sha256`).
It held against the live object store on 2026-09-01 — this is not a hypothetical proof, the bytes
and the hash both exist right now.

### Disambiguating an abbreviated OID (D7-17)

```python
# Source: this research session, reproducing D7-17's claim for all six CPP3 abbreviations
import subprocess

def disambiguate(prefix: str) -> list[str]:
    cp = subprocess.run(
        ["git", "rev-parse", f"--disambiguate={prefix}"],
        capture_output=True, check=False,
    )
    return [line for line in cp.stdout.decode().splitlines() if line]

# Measured 2026-09-01: every one of the six CPP3 required_evidence_commits abbreviations
# ("19bf5b699a", "7f857e512d", "4de18ccf11", "b26268e772", "0a08693442", "a6e9f0fb2b")
# returns exactly one line -- unambiguous.
```

### Confirming a stream commit is unreachable from any ref, anchored only by a sibling worktree (D7-02)

```bash
# Source: this research session, exact commands D7-02 cites
git for-each-ref --contains b51c050f639b1c8dfe9440296021b928f6f8aec6   # empty output
git merge-base --is-ancestor b51c050f639b1c8dfe9440296021b928f6f8aec6 HEAD; echo $?  # 1
git worktree list   # C:/temp/hayes-rb0-benchmark ... b51c050f63 (detached HEAD)
```
All three re-confirmed exactly as CONTEXT.md states, 2026-09-01.

## State of the Art

Not applicable in the usual "framework version drift" sense — this phase touches no framework,
only this repository's own prior-phase conventions, which were themselves all authored within the
last several days of this same project. There is no external "current approach" to check against;
the relevant comparison is entirely internal (Phase 2's shape vs. what Phase 7 needs), and that
comparison is covered in full above.

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | The new provider's `__call__` contract will need to be constructed per-citation (one instance per `(commit, path_or_oid)` pair) to keep the zero-argument Protocol shape while covering nine distinct citation objects, rather than widening the Protocol to accept call-time arguments | § Architecture Patterns, Pattern 1 | If wrong, the plan may instead choose a wider provider contract (e.g. a single provider taking call-time arguments) — this is a legitimate alternative CONTEXT.md leaves to discretion, not a locked decision, so this is flagged as this researcher's recommendation, not a fact |
| A2 | `for-each-ref` and `merge-base` need to be added to the new provider's own verb allowlist, distinct from and in addition to the two verbs D7-10 says are "already on the Phase 2 allowlist" | § Common Pitfalls, Pitfall 4 | If the plan does not budget this, D7-02's anchor-status field cannot be built without either raising `UnsupportedGitVerbError` or silently widening the allowlist without the deliberate justification CLAUDE.md's threat-model rule requires |
| A3 | New `tests/` and `src/hayes_verify/` filenames should avoid the four `aa4_*` glob patterns entirely, following Phase 6's `d8_closure_*` precedent, rather than opting in and budgeting a golden-artifact regeneration task | § Common Pitfalls, Pitfall 2; § Architecture Patterns, Recommended Project Structure | If the plan instead chooses `aa4_`-prefixed filenames and forgets the regeneration task, Phase 5's closed golden-artifact gate turns red for reasons unrelated to Phase 7's own correctness — a real but avoidable risk either way this is decided, as long as it is decided deliberately |

**All claims not listed here** were either `[VERIFIED]` by a read-only git command executed and
observed in this research session, or `[CITED]` from the shipped source files and test modules
quoted with their file:line anchors above.

## Open Questions (both RESOLVED in planning, 2026-09-01 — see per-question markers below)

1. **Should the anchor-status field's two new git verbs (`for-each-ref`, `merge-base`) live on the
   new provider's own allowlist, or should the reader compute reachability once at a higher level
   and pass it into the adapters as already-resolved data?**
   - What we know: D7-02 requires the envelope to carry reachability/ancestor/anchoring-worktree
     status as a typed field; the two commands that answer this are read-only plumbing not
     currently on any allowlist in this tree.
   - What's unclear: whether CONTEXT.md's "one impure provider" (D7-09) is meant to include this
     capability, or whether it is a separate, smaller impure read confined even further (since it
     needs no per-stream commit, just the two pinned non-AA4 OIDs).
   - Recommendation: fold it into the same new provider module (one impure module total stays
     truest to D7-09's "one impure provider" framing and keeps the audit surface to one file), but
     name the two new verbs and their read-only justification explicitly in the plan's threat
     model, as their own row, rather than silently reusing D7-10's "already on the allowlist"
     claim which does not actually cover them.
   - **RESOLVED in plan 07-02 (wave 2), recommendation adopted with one addition:** both verbs live
     on the new provider's own allowlist as their own justified threat-model rows. Planning went
     further and *dropped* `status` — Phase 7 needs no dirty check, and `status` was CR-03's
     arbitrary-program vector — so the allowlist is exactly four read-only verbs, gated by
     `test_allowed_verbs_are_exactly_the_four_read_only_verbs`. `worktree` was deliberately **not**
     admitted (it is a verb family containing `add`/`remove`, so admitting it would bound the verb
     without bounding the capability); the anchoring-worktree identity is pinned in the manifest
     with its measurement date instead, and `test_the_anchoring_worktree_is_pinned_and_dated_not_derived`
     enforces that.

2. **Does the pinned manifest (D7-01) live as its own new `schemas/*.json` file, or as a field
   inside the new portfolio envelope schema's own directory?**
   - What we know: D6-02's derive/pin discipline and D6-03's repo-proper-location precedent both
     apply; `schemas/` is the existing convention for committed governance data (e.g.
     `aa4_d8_closure_record.json`, `aa4_one_run_authorization.json`).
   - What's unclear: CONTEXT.md's closing check explicitly left "where the manifest and schema
     files live" to research and planning, and this research did not find a stronger precedent
     than "put it in `schemas/`, matching every other committed governance record in this repo."
   - Recommendation: `schemas/<name>_stream_manifest.json` (data) alongside
     `schemas/<name>_portfolio_envelope.schema.json` (schema) — consistent with where every other
     committed record and schema pair already lives in this repository.
   - **RESOLVED in plan 07-01 (wave 1), recommendation adopted as written:** the manifest is its own
     file, `schemas/stream_manifest.json`, alongside `schemas/stream_portfolio_envelope.schema.json`.
     The `<name>` placeholders resolved to the `stream_*` stem rather than an `aa4_*` one, because
     four Phase-5 sweep gates glob bare `aa4_*` with no phase scoping and would have silently
     absorbed both files into closed, byte-pinned golden artifacts.

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| `git` CLI | The entire phase — sole means of reading the object store | ✓ | 2.54.0.windows.1 | — |
| `./.venv/Scripts/python.exe` | All test execution, per CLAUDE.md's interpreter-binding rule | ✓ | 3.12.10 | — |
| `jsonschema` (pip) | Portfolio envelope schema validation | ✓ | Pinned `>=4.23,<5` in `pyproject.toml`; already imported successfully throughout this session's verification reads | — |
| Sibling worktree `C:/temp/hayes-rb0-benchmark` | The sole anchor keeping the Ruby/C++ commits reachable at all (see D7-02) | ✓ (confirmed present via `git worktree list`, detached HEAD at `b51c050f63`) | — | None — if this worktree is ever removed, both non-AA4 stream commits become eligible for `git gc` and Phase 7's fixtures would need re-anchoring before they could run at all. This is exactly the fragility D7-02 exists to surface, not repair. |

**Missing dependencies with no fallback:** None — every dependency above is present and verified.

**Missing dependencies with fallback:** None.

## Validation Architecture

### Test Framework

| Property | Value |
|----------|-------|
| Framework | pytest 8.x (project pin `>=8,<9`, `pyproject.toml`) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` — `testpaths = ["tests"]`, `addopts = "--basetemp=.pytest-temp"` |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q tests/test_<new_provider>.py tests/test_<new_adapter>_purity.py -x` |
| Full suite command | `./.venv/Scripts/python.exe -m pytest -q` (baseline measured this session: **778 passed, 0 failed, 0 skipped**, 16.94s) |

### Phase Requirements → Test Map

| Req ID | Behavior | Test Type | Automated Command | File Exists? |
|--------|----------|-----------|-------------------|-------------|
| ADAPT-01 | Each stream resolves from committed Git objects, never a working-tree file or another repo | fixture/integration | `pytest tests/test_<reader>.py::test_all_three_streams_resolve_from_committed_objects -x` | ❌ Wave 0 |
| ADAPT-02 | A missing/ambiguous/unresolvable artifact yields governed `BLOCKED` with its own reason code, never silent omission | fixture, negative control | `pytest tests/test_<reader>.py::test_unresolvable_stream_object_yields_blocked_envelope -x` and `::test_ambiguous_prefix_yields_blocked_envelope -x` | ❌ Wave 0 (D7-18's dedicated negative control) |
| ADAPT-02 (cardinality) | Fewer than three envelopes fails in Phase 7 itself | fixture | `pytest tests/test_<reader>.py::test_reader_produces_exactly_three_named_envelopes -x` | ❌ Wave 0 (D7-19) |
| ADAPT-03 | AA4 adapter reports recorded state without recomputing | unit, pure adapter | `pytest tests/test_<aa4_adapter>.py -x` | ❌ Wave 0 |
| ADAPT-04 | Ruby adapter reports RB-6G recorded state from committed objects | unit, pure adapter | `pytest tests/test_<ruby_adapter>.py -x` | ❌ Wave 0 |
| ADAPT-05 | C++ adapter reports CPP3 closeout state, never implies persistent evidence | unit, pure adapter | `pytest tests/test_<cpp_adapter>.py::test_persistent_control_results_transcribed_as_zero -x` | ❌ Wave 0 |
| REF-01 | Every cited artifact resolves; unresolvable citation fails the gate, not skipped | fixture, live-object-store | `pytest tests/test_<reader>.py::test_nine_citation_objects_resolve_against_the_live_store -x` | ❌ Wave 0 |
| REF-01 (hash identity) | Reference integrity for cited hashes (D7-12/D7-14) | fixture, live-object-store | `pytest tests/test_<reader>.py::test_cited_hash_matches_pinned_object_bytes -x` | ❌ Wave 0 |
| (criterion 4) Import closure | Reader's transitive import closure carries no network/write capability | structural/AST | `pytest tests/test_<adapter>_purity.py::test_<adapter>_import_closure_is_allowlisted -x` (calls `assert_pure` from `test_aa4_launcher_purity`, imported not copied — Phase 2's own `02-05` precedent) | ❌ Wave 0 |

### Sampling Rate

- **Per task commit:** the specific test file(s) that task's action touches, `-x` (fail fast)
- **Per wave merge:** `./.venv/Scripts/python.exe -m pytest -q` (full 778+ baseline, must stay
  green; a regression from 778 is never absorbed, per this project's own standing convention)
- **Phase gate:** full suite green, plus the three D5-16-adjacent sweep gates re-run explicitly
  before `/gsd:verify-work`:
  `tests/test_aa4_suite_structural_map.py`, `tests/test_aa4_suite_lint.py`,
  `tests/test_aa4_suite_offline.py::test_suite_wide_network_capable_imports_are_confined`,
  `tests/test_aa4_suite_credential_sweep.py::test_no_real_credential_or_key_material_in_the_repository`
  (every new file this phase adds is new surface for all four)

### Wave 0 Gaps

- [ ] `tests/test_<new_provider>.py` — covers ADAPT-01, REF-01 (provider round-trip, verb
      allowlist, environment allowlist, confinement — mirrors
      `tests/test_aa4_git_object_provider.py`'s structure)
- [ ] `tests/test_<aa4_adapter>_purity.py`, `tests/test_<ruby_adapter>_purity.py`,
      `tests/test_<cpp_adapter>_purity.py` — covers criterion 4, ADAPT-03/04/05 (import
      `assert_pure`/`import_closure` from `tests/test_aa4_launcher_purity.py`, do not copy)
- [ ] `tests/test_<portfolio_envelope>_schema.py` — schema-level tests mirroring
      `tests/test_aa4_governed_result_schema.py`'s conventions (positive `READY`/`BLOCKED`-analog
      records, `additionalProperties: false` rejection, `if`/`then` coupling rejection)
- [ ] `tests/test_<reader>.py` — the reader-level integration tests: D7-19's cardinality assertion,
      D7-18's negative control (synthetic non-existent + ambiguous-prefix records through the real
      adapter and real provider), REF-01's nine-citation resolution sweep, D7-14's hash-identity
      gate
- [ ] `schemas/<name>_portfolio_envelope.schema.json` — new schema (no framework install needed;
      `jsonschema` already present)
- [ ] `schemas/<name>_stream_manifest.json` — the committed pinned full-SHA manifest (D7-01)
- [ ] `src/hayes_verify/<new_provider>.py`, three adapter modules — implementation, not test, but
      listed here since no code exists yet for any of them

## Security Domain

`security_enforcement` is absent from `.planning/config.json`, so treated as enabled per the
system's default. This phase has no HTTP surface, no authentication, no session, and no user input
in the conventional web-application sense — it is a read-only internal governance tool reading this
repository's own git history. The applicable ASVS categories below are the ones that translate
meaningfully to that domain (file/object read confinement, injection into a subprocess argument
list, and data-integrity/reference-integrity checking), not the ones that assume a network-facing
application.

### Applicable ASVS Categories

| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2 Authentication | No | No authentication surface in this phase |
| V3 Session Management | No | No session surface in this phase |
| V4 Access Control | No | No multi-principal access control; single-repository, single-operator read |
| V5 Input Validation | Yes | OID/commit-SHA strings from parsed JSON records must be validated against `^[0-9a-f]{4,40}$` before reaching `subprocess.run`'s argv (§ Common Pitfalls, Pitfall 1) — this is the phase's one genuine untrusted-input boundary, since citation strings originate from parsed artifact content, not from a hardcoded literal |
| V6 Cryptography | Partial | `hashlib.sha256` for D7-14's reference-integrity hash — this is data-integrity checking, not secrets/key management; no key material is generated, stored, or compared in this phase |

### Known Threat Patterns for this stack

| Pattern | STRIDE | Standard Mitigation |
|---------|--------|---------------------|
| Leading-dash OID string interpreted as a git CLI option rather than an object name | Tampering | Regex pre-validation (`^[0-9a-f]{4,40}$`) before the string reaches `subprocess.run`'s argv list; reproduced and confirmed this session as a real behavior difference (exit 129 vs 128) |
| Ambient environment variable (`GIT_DIR`, `GIT_CONFIG_*`) redirecting which repository/config the child git actually reads | Spoofing/Tampering | Environment allowlist rebuild (`ALLOWED_GIT_ENV_NAMES`) + `-c` config overrides outranking every config file — copied verbatim from `aa4_git_object_provider.py` per D7-10, already gate-tested by `test_ambient_git_dir_cannot_redirect_the_binding` and `test_injected_fsmonitor_config_cannot_execute_a_program` |
| A citation resolving to different bytes than its stated hash, silently accepted as valid | Tampering/Repudiation | D7-12/D7-14's hash-identity gate — fail closed (`read_state: BLOCKED`) on mismatch, never merely reported |
| A dropped stream (fewer than three envelopes) read as "two streams, nothing wrong" rather than a failure | Denial of coverage (portfolio-specific) | D7-19's fixed named three-stream assertion, enforced in Phase 7 itself, not deferred to Phase 9 |

## Sources

### Primary (HIGH confidence — read directly from the live repository this session)

- `src/hayes_verify/aa4_git_object_provider.py` — full read, the D2-07 impure-provider shape
- `src/hayes_verify/aa4_real_evidence.py` — the pure decision-module shape (partial read, first
  100 lines: reason vocabulary, precedence, docstring's D-05/purity claims)
- `src/hayes_verify/aa4_run_record_sink.py` — the `hashlib.sha256`/digest precedent (partial read)
- `schemas/aa4_governed_result.schema.json` — full read, the `allOf`/`if`/`then` mechanism to copy
- `tests/test_aa4_git_object_provider.py` — full read, CR-02/CR-03 gate shapes and decoy-repository
  convention
- `tests/test_aa4_launcher_purity.py` — full read, `assert_pure`/`import_closure` exact signatures
- `tests/test_aa4_suite_offline.py` — full read, the four-glob sweep and its sanctioned-import map
- `tests/test_aa4_suite_credential_sweep.py` — full read, repository-wide sweep conventions
- `tests/aa4_suite_coverage_analyser.py` — partial read (first 120 lines), coverage-analyser
  conventions and its own `derive_test_surface` glob
- `tests/d8_closure_structural_map.py` — partial read, the D5-16 eleven-marker list and the
  precedent for a non-`aa4_`-prefixed `tests/` filename
- `tests/test_aa4_governed_result_schema.py` — partial read, schema test conventions
- `.planning/phases/07-stream-evidence-readers/07-CONTEXT.md` — full read, all locked decisions
- `.planning/phases/07-stream-evidence-readers/07-DISCUSSION-LOG.md` — full read, alternatives
  considered
- `.planning/REQUIREMENTS.md`, `.planning/ROADMAP.md`, `.planning/STATE.md`, `./CLAUDE.md` — full
  reads

### Secondary (MEDIUM confidence)

None — every claim in this document that is not a direct file read was independently re-executed
against the live repository in this session (see Primary sources' companion git commands, listed
inline throughout § Canonical facts embedded in Summary and § Code Examples).

### Tertiary (LOW confidence)

None.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH — no new dependency; every library/tool version directly queried this
  session (`git --version`, `./.venv/Scripts/python.exe --version`, `pyproject.toml` read)
- Architecture: HIGH — every pattern cited is an existing, shipped, gate-tested module in this
  repository, read in full or in the relevant part this session, with file:line anchors
- Pitfalls: HIGH for Pitfalls 1–2 (both independently reproduced/measured this session); MEDIUM
  for Pitfall 3 (documented prior hazard in this project's own memory, not re-triggered this
  session since no throwaway repo was built); HIGH for Pitfall 4 (verb-list gap is a direct textual
  comparison between D7-10's claim and `ALLOWED_GIT_VERBS`'s actual three-element contents)
- Every D7-01/D7-02/D7-05/D7-16/D7-17 measured claim in CONTEXT.md: HIGH — independently
  re-verified against the live repository in this research session, 2026-09-01, all held with no
  drift found

**Research date:** 2026-09-01
**Valid until:** This research rests on measurements against a live, mutable git object store
(reachability of two unreachable-from-any-ref commits, anchored only by a sibling worktree's
detached HEAD). Re-verify the D7-02/D7-16/D7-17 measurements immediately before planning execution
if more than a few hours have elapsed, and especially if the sibling worktree at
`C:/temp/hayes-rb0-benchmark` may have been touched — that worktree's continued existence is the
single most load-bearing, most fragile fact this entire phase depends on.
