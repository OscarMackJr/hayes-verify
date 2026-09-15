# Phase 20: Read-Only Reconciliation of origin/main - Pattern Map

**Mapped:** 2026-09-15
**Files analyzed:** 14 new files (5 `src/hayes_verify/demo1a_*.py`, 6 `tests/test_demo1a_*.py`,
2 `schemas/demo1a_*.schema.json`, 1 hand-authored judgement-input JSON) + 2 amended docs
(`.planning/REQUIREMENTS.md`, possibly `.planning/ROADMAP.md`)
**Analogs found:** 14 / 14 (all have a tracked, git-ls-files-confirmed analog)

All analog paths below were verified with `git ls-files -- <path>` this session; every path
printed non-empty (tracked source, not a gitignored mirror).

## Open design point (do not resolve here)

RESEARCH.md Pitfall 1 leaves unresolved whether `UNTRACKED_SAME`/`UNTRACKED_DIFF` presence-class
comparison is computed by **(A)** a separate `demo1a_local_blob_hasher.py` module that shells out
to `git hash-object` with its own one-verb allowlist, tested independently of `demo1a_git_reader`,
or **(B)** an in-Python comparison folded into the four-verb `demo1a_git_reader`/population reader
itself. Both shapes are mapped below against the same analog family
(`stream_git_object_provider.py` capability-control triplet); the planner picks the shape, not
this document.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo1a_git_reader.py` | service (git-object reader) | request-response (subprocess read) | `src/hayes_verify/demo0_git_reader.py` | exact — same copy-and-scope-from-`stream_git_object_provider.py` shape, same "argue every ADDED/DROPPED verb" docstring convention |
| `src/hayes_verify/demo1a_local_blob_hasher.py` (shape A only) | utility | transform (local hash) | `src/hayes_verify/stream_git_object_provider.py` (capability-control triplet: `ALLOWED_GIT_VERBS`, `ALLOWED_GIT_ENV_NAMES`, `GIT_CONFIG_OVERRIDES`, `_run_git`) | role-match — narrower single-verb variant of the same pattern |
| `src/hayes_verify/demo1a_population.py` | service (build script) | batch / transform | `src/hayes_verify/demo0_git_reader.py` (tree/blob enumeration helpers) + `stream_git_object_provider.py` (`_require_object_name`, `resolve_object`) | role-match |
| `src/hayes_verify/demo1a_reconciliation.py` | service (derived-state predicate) | transform | `src/hayes_verify/demo0_component_reuse_matrix.py::derive_component_reuse_state` (lines 908-933) | exact — D20-05 explicitly mirrors D18-07's precedence shape |
| `src/hayes_verify/demo1a_adoption_manifest.py` | service (empty-partition gate) | CRUD (validate-only, empty today) | `src/hayes_verify/demo0_component_reuse_matrix.py` (superseded-partition arm, lines ~908-921) | role-match |
| `tests/test_demo1a_git_reader.py` | test | request-response | `tests/test_demo0_git_reader.py` | exact |
| `tests/test_demo1a_population.py` | test | batch | `tests/test_demo0_component_reuse_matrix.py` (non-vacuity / count-pin sections) | role-match |
| `tests/test_demo1a_reconciliation.py` | test (mutation-kill + schema + import-closure) | transform | `tests/test_demo0_component_reuse_matrix.py::test_the_authority_arm_outranks_every_technical_arm` (line 438) + `tests/test_demo0_summary.py::assert_reach_only_sanctioned_subprocess_readers` (line 739) | exact for both sub-concerns |
| `tests/test_demo1a_readonly_proof.py` | test (RECON-02 3-layer proof) | request-response | new pattern (see below) — closest existing analog is `stream_git_object_provider.py`'s own `ALLOWED_GIT_VERBS` guard tests in `tests/test_stream_git_object_provider.py` | role-match |
| `tests/test_demo1a_adoption_manifest.py` | test (empty-partition + RED control) | CRUD | `tests/test_demo0_component_reuse_matrix.py::test_the_superseded_partition_is_empty_and_stays_empty` (line 551) | exact |
| `tests/test_demo1a_demo0_byte_unchanged.py` | test (byte-unchanged proof) | file-I/O | `tests/test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit` (line 519) | exact |
| `schemas/demo1a_reconciliation_record.schema.json` | config (JSON Schema) | — | `schemas/demo0_component_reuse_matrix.schema.json` | exact |
| `schemas/demo1a_adoption_manifest.schema.json` | config (JSON Schema) | — | `schemas/demo0_component_reuse_matrix.schema.json` | role-match |
| `.planning/reconciliation/demo1a_judgements.json` (hand-authored input) | model (data) | batch | no direct analog; closest shape is any `demo0_*` generated JSON keyed by path — treat as authoring input, not generator output | partial |

## Pattern Assignments

### `src/hayes_verify/demo1a_git_reader.py` (service, request-response)

**Analog:** `src/hayes_verify/demo0_git_reader.py` (itself a copy-and-scope of
`src/hayes_verify/stream_git_object_provider.py`)

**Docstring/justification convention** (`demo0_git_reader.py` lines 1-13, verified tracked):
```python
"""A hardened, read-only, dual-repository git reader for Phase 15 (D15-03: copy-and-scope).

This is a *new sibling* module, not an edit of `src/hayes_verify/stream_git_object_provider.py` --
that module's allowlist is exactly `{"cat-file", "rev-parse", "for-each-ref", "merge-base"}`,
pinned by its own tests ... this module carries the same three capability controls copied
verbatim, scoped to its own <N>-verb allowlist, and does **not** widen
`stream_git_object_provider.py`'s own four-verb allowlist by one entry.
```
D20-14 requires the *opposite* verb delta from Phase 15's example: `demo1a_git_reader` keeps the
allowlist at exactly the same four verbs as `stream_git_object_provider.py` (`{cat-file,
rev-parse, for-each-ref, merge-base}`), adding and dropping nothing. Write the same
"ADDED/DROPPED, one line of justification each" section but every line should read "KEPT,
unchanged" — do not invent a widening this phase does not have authority for.

**Capability-control triplet to copy verbatim** (`stream_git_object_provider.py` lines 96-138,
verified tracked):
```python
ALLOWED_GIT_VERBS: Final[frozenset[str]] = frozenset(
    {"cat-file", "rev-parse", "for-each-ref", "merge-base"}
)

ALLOWED_GIT_ENV_NAMES: Final[frozenset[str]] = frozenset(
    {"PATH", "PATHEXT", "SYSTEMROOT", "SystemRoot", "WINDIR", "COMSPEC", "TEMP", "TMP",
     "TMPDIR", "HOME", "USERPROFILE", "HOMEDRIVE", "HOMEPATH", "APPDATA", "LOCALAPPDATA",
     "PROGRAMDATA", "LANG", "LC_ALL"}
)

GIT_CONFIG_OVERRIDES: Final[tuple[str, ...]] = (
    "core.fsmonitor=false",
    "core.hooksPath=hayes-verify-hooks-intentionally-absent",
    "core.pager=cat",
    "core.askPass=",
    "core.sshCommand=false",
    "credential.helper=",
    "protocol.ext.allow=never",
)
```

**`_run_git` guard-before-subprocess ordering** (`stream_git_object_provider.py` lines ~180-212):
```python
def _run_git(verb: str, *args: str, repository_root: Path) -> tuple[int, bytes, str]:
    if verb not in ALLOWED_GIT_VERBS:
        raise UnsupportedGitVerbError(
            f"git verb {verb!r} is not on the read-only allowlist {sorted(ALLOWED_GIT_VERBS)!r}"
        )
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    cp = subprocess.run(
        ["git", "-C", str(repository_root), *config_args, verb, *args],
        capture_output=True, check=False, env=_git_env(),
        timeout=GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", errors="replace")
```
This is the concrete "raises before any subprocess call" ordering the D20-14 forbidden-verb test
must exercise: the allowlist check happens strictly before `subprocess.run` is constructed.

**Untrusted-input fencing** (`stream_git_object_provider.py`, `_require_object_name`, referenced
by `resolve_object`): any caller-supplied object name (e.g. a path or SHA drawn from the population
diff) must be fenced through an equivalent guard before it reaches `_run_git`'s argv, refusing a
leading `-` before git's own option parser sees it.

**Tests to mirror, by name** (`tests/test_demo0_git_reader.py`, all lines verified via `grep -n`):
```
test_the_allowlist_is_exactly_the_six_declared_verbs          -> rename to "...four_declared_verbs"
test_an_unallowlisted_verb_raises_before_any_subprocess_call
test_the_git_environment_is_rebuilt_from_the_allowlist_not_filtered_from_ambient
test_every_invocation_carries_the_full_config_override_tuple
test_every_path_argument_is_fenced_behind_a_bare_double_dash
test_a_malformed_commit_name_never_reaches_the_argv
test_no_reader_call_writes_the_index_of_the_repository_it_reads
test_every_invocation_disables_optional_locks_before_the_verb
```
For D20-14's own required assertion (verb set pinned `==`, not `issubset`), the exact-set test is
line 175-182 of `tests/test_demo0_git_reader.py`:
```python
def test_the_allowlist_is_exactly_the_six_declared_verbs():
    assert ALLOWED_GIT_VERBS == frozenset({...})
    assert ALLOWED_GIT_VERBS.isdisjoint(_WRITE_VERBS)
```
Copy this shape with the literal four-verb set and rename accordingly.

---

### `src/hayes_verify/demo1a_local_blob_hasher.py` (utility, transform) — shape A only

**Analog:** `stream_git_object_provider.py`'s capability-control triplet, narrowed to one verb.

Build an `ALLOWED_GIT_VERBS = frozenset({"hash-object"})` sibling module reusing the identical
`ALLOWED_GIT_ENV_NAMES`/`GIT_CONFIG_OVERRIDES`/`_run_git`-shaped guard, with its own
`UnsupportedGitVerbError`-style raise and its own test file (or a section of
`test_demo1a_git_reader.py`, if the planner instead folds this into shape B). It must never accept
an `origin/main` SHA as an argument — only a repository-relative working-tree path — per RESEARCH.md
Pitfall 1 item 3. This module, if it exists, must be explicitly disclosed in RECON-02's own
proof text as the one place a fifth verb is used and why it does not weaken the read-only claim.

**Concrete correct-vs-wrong comparison** (RESEARCH.md, this session, verified):
```python
# WRONG — misclassifies ~24/48 untracked rows under core.autocrlf=true:
local_blob = hashlib.sha1(raw_bytes).hexdigest()

# RIGHT — respects core.autocrlf + .gitattributes, matches git's own object id:
rc, out, err = run(["hash-object", "--", path])
local_blob = out.decode().strip()
cls = "UNTRACKED_SAME" if local_blob == origin_blob else "UNTRACKED_DIFF"
```

---

### `src/hayes_verify/demo1a_population.py` (service, batch)

**Analog:** `demo0_git_reader.py` combined with `stream_git_object_provider.py::resolve_object`.

Production tree walk must use `cat-file -p <tree-or-commit>` recursively (D20-14's four-verb
allowlist has no `ls-tree`), following `tree`-typed entries in the pretty-print output
(`<mode> <type> <sha>\t<name>`) to reproduce `git ls-tree -r` exactly. The `ls-tree`-based script
in RESEARCH.md is a verification aid only, not a template — flag this in the module docstring the
way `demo0_git_reader.py` flags its own verb deltas.

**Population pin count test** (new, no direct precedent — pin `==` in the style of
`ALLOWED_GIT_VERBS == frozenset({...})` above): assert `len(population) == 289`, `282` added +
`7` modified, against `git diff --name-status c10105fd7f..ee9aa25545` re-run inside the test.

---

### `src/hayes_verify/demo1a_reconciliation.py` (service, transform)

**Analog:** `src/hayes_verify/demo0_component_reuse_matrix.py::derive_component_reuse_state`
(lines 908-933, verified tracked and read this session).

**Core precedence-predicate pattern to mirror, verbatim shape:**
```python
def derive_component_reuse_state(inputs: dict) -> dict:
    """Evaluates `PRECEDENCE_ARMS` top to bottom, first match wins. Never assigns a literal
    outside this function -- every caller reads its return value."""
    superseded_by = inputs.get("superseded_by")
    if superseded_by is not None:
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
    if not inputs["reuse_context_relevant"]:
        return {"classification": NOT_RELEVANT_TO_DEMO, "arm": OUTSIDE_REUSE_CONTEXT,
                 "rationale": "reuse_context_relevant is False"}
    # ... falls through to technical-state arms
```
For D20-05, rename `BLOCKED_PENDING_AUTHORITY` literal usage to match whatever casing the schema
enum pins (CONTEXT.md prose spells it hyphenated `blocked-pending-authority`; the existing
codebase literal is `BLOCKED_PENDING_AUTHORITY` — pick one, do not carry both, per RESEARCH.md
Code Example #6's own note). The two override inputs are the authority pair (analogous to
`carrier_authority_admitted`/`governing_authority_admitted`), overriding the D20-04 technical
state (`reuse`/`adapt`/`reference-only`/`not-relevant`) exactly like the authority arm overrides
`REUSE_AS_IS`/`NOT_RELEVANT_TO_DEMO` here.

**Mutation-kill test to mirror** (`tests/test_demo0_component_reuse_matrix.py` lines 438-460,
verified tracked and read this session):
```python
def test_the_authority_arm_outranks_every_technical_arm() -> None:
    baseline = m.derive_component_reuse_state(_BASE_PREDICATE_INPUTS)
    assert baseline["classification"] == m.REUSE_AS_IS

    carrier_blocked = dict(_BASE_PREDICATE_INPUTS, carrier_authority_admitted=False)
    result = m.derive_component_reuse_state(carrier_blocked)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY
    assert result["arm"] == m.AUTHORITY_BLOCKED

    governing_blocked = dict(_BASE_PREDICATE_INPUTS, governing_authority_admitted=False)
    result = m.derive_component_reuse_state(governing_blocked)
    assert result["classification"] == m.BLOCKED_PENDING_AUTHORITY
    assert result["arm"] == m.AUTHORITY_BLOCKED

    # A live authority record is read from disk, never typed into the test:
    record_path = REPO_ROOT / "schemas" / "aa4_one_run_authorization.json"
    parsed = json.loads(record_path.read_text(encoding="utf-8"))
    assert parsed["status"] != "active"
```
This IS the CLAUDE.md-satisfying named mitigation for D20-05's "mutation test proves neither input
is inert" requirement — name this test (or its `demo1a_` equivalent) directly in the plan's threat
model row, not a description of intent.

**Import-closure / sanctioned-subprocess-reach test to mirror**
(`tests/test_demo0_summary.py::assert_reach_only_sanctioned_subprocess_readers`, line 739,
verified tracked and read this session):
```python
def assert_reach_only_sanctioned_subprocess_readers(
    source: Path, module_name: str, monkeypatch, *, sanctioned: frozenset
) -> None:
    """Two legs: (1) the whole transitive first-party closure's top-level import set must be
    disjoint from `_NETWORK_MODULES`; (2) for every first-party module the closure actually
    reaches, a direct (non-recursive) scan of that module's own file must show `subprocess`
    imported only by a module named in `sanctioned`."""
    tops, _dynamic = purity.import_closure(source, module_name)
    network_hits = tops & _NETWORK_MODULES
    if network_hits:
        raise AssertionError(f"{module_name}: network imports present: {sorted(network_hits)}")
    recorded = _recorded_first_party(source, module_name, monkeypatch)
    for name in recorded | {module_name}:
        target_path = source if name == module_name else purity._spec_path(name)
        if target_path is None:
            continue
        if "subprocess" in _direct_import_names(target_path) and name not in sanctioned:
            raise AssertionError(...)
```
This is exactly D20-14's "import-closure test proves the builder never imports `subprocess`
itself" requirement — call it against `demo1a_reconciliation.py`/`demo1a_population.py` with
`sanctioned={"demo1a_git_reader"}` (or `{"demo1a_git_reader", "demo1a_local_blob_hasher"}` under
shape A).

---

### `src/hayes_verify/demo1a_adoption_manifest.py` (service, empty-partition gate)

**Analog:** the superseded-partition arm's shape in `demo0_component_reuse_matrix.py`, and its
test in `tests/test_demo0_component_reuse_matrix.py::test_the_superseded_partition_is_empty_and_stays_empty`
(line 551, D15-09 pattern, verified tracked).

**Pattern:** the manifest builder reads a tracked JSON file (empty list today), the schema pins
`additionalProperties: false` and a closed enum on each entry's fields, and the test asserts
emptiness AND ships a RED control — a planted fixture entry with a wrong blob that must fail the
provenance recomputation. Structure the test file with two functions: one asserting
`len(manifest["entries"]) == 0` today, one (the RED control) constructing a fixture entry whose
blob does not match `git cat-file -p <sha>` and asserting the provenance-check function raises or
reports non-agreement.

---

### `tests/test_demo1a_readonly_proof.py` (test, RECON-02 three-layer proof)

**Analog:** no single existing test file matches this shape exactly; assemble from the verified
commands in RESEARCH.md Code Examples #2-#3 (all confirmed this session):

```bash
# Strong layer
git merge-base HEAD ee9aa255451591e1e64c611b2ffbcb6e60e43ede
# -> must equal c10105fd7f86c09882089fe1b98e28a910d6f544

# Ref layer (D20-13)
git for-each-ref refs/remotes/origin/main
# -> ee9aa255451591e1e64c611b2ffbcb6e60e43ede commit refs/remotes/origin/main
tail -1 .git/logs/refs/remotes/origin/main
# -> newest entry must still be the 2026-08-27 13:09:32 -0400 "fetch origin main: fast-forward"

# Moderate layer — read .git/logs/HEAD as plain text via Python file I/O, NOT a git verb
# (Claude's Discretion, resolved in RESEARCH.md): assert no line names ee9aa25545 or any of the
# 83 origin-only SHAs. Do NOT pin the total line count (1409 -> 1411 already drifted between
# CONTEXT.md and RESEARCH.md, nine hours apart) — assert the negative condition only.
```
Follow the byte-unchanged pattern below for reading `.git/logs/HEAD` safely (raw bytes, no
decoding surprises) — see `tests/test_demo0_terminal_determinism.py:407`'s "reading an artifact's
committed bytes at a named commit" precedent cited in CONTEXT.md's canonical refs.

**Disclosure-text requirement (Pitfall 3):** the written disclosure must attribute cherry-pick
coverage to the reflog (moderate) layer, not the merge-base (strong) layer — a cherry-pick creates
a new commit with different parentage that a merge-base check cannot detect, but `git cherry-pick`
does write a reflog entry naming the source SHA.

---

### `tests/test_demo1a_demo0_byte_unchanged.py` (test, RECON-04 byte-unchanged proof)

**Analog:** `tests/test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit`
(line 519, verified tracked and read this session):
```python
def test_the_original_review_is_byte_unchanged_since_its_commit() -> None:
    """`git hash-object` of the working file must equal `git rev-parse <commit>:<path>` -- both
    read-only calls, `--no-optional-locks`."""
    working_hash = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(_REPO_ROOT), "hash-object", "--", _REL_PATH],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    committed_hash = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(_REPO_ROOT), "rev-parse",
         f"{_COMMIT}:{_REL_PATH}"],
        capture_output=True, text=True, check=True,
    ).stdout.strip()
    assert working_hash == committed_hash, (working_hash, committed_hash)
```
D20-16 needs a third leg added (`v3.0:<path>` alongside HEAD and working-tree), and a literal
blob-id pin per path (the ten blobs table in RESEARCH.md Code Example #5) so a moved tag cannot
pass silently. RED control: a `tmp_path` copy with one byte changed, asserting the comparison then
fails.

## Shared Patterns

### Read-only git subprocess boundary
**Source:** `src/hayes_verify/stream_git_object_provider.py` lines 96-212 (verified tracked)
**Apply to:** `demo1a_git_reader.py` (and `demo1a_local_blob_hasher.py` if shape A is chosen)
Verb allowlist checked strictly before `subprocess.run` is constructed; environment rebuilt from
an allowlist, never inherited-and-filtered; `-c` config overrides precede the verb, outranking any
config file; all path arguments fenced behind a bare `--`. Every subprocess-reaching module must
pass `assert_reach_only_sanctioned_subprocess_readers` with `demo1a_git_reader` (and, if used,
`demo1a_local_blob_hasher`) as the only sanctioned name.

### Derived-state precedence with a mutation-kill test
**Source:** `src/hayes_verify/demo0_component_reuse_matrix.py::derive_component_reuse_state`
(lines 908-933) + `tests/test_demo0_component_reuse_matrix.py::test_the_authority_arm_outranks_every_technical_arm`
(line 438)
**Apply to:** `demo1a_reconciliation.py`'s D20-05 authority-override predicate.
First-match-wins top-to-bottom evaluation; the overriding input (authority) is tested by flipping
each of its two flags independently against an otherwise-favourable baseline, proving neither flag
alone is inert — this is the CLAUDE.md-required "name the enforcing check" citation for D20-05's
threat-model row.

### Empty-partition gate with a RED control
**Source:** `tests/test_demo0_component_reuse_matrix.py::test_the_superseded_partition_is_empty_and_stays_empty`
(line 551)
**Apply to:** `demo1a_adoption_manifest.py`'s D20-09 empty-adoption enforcement.
Assert `len(partition) == 0` today, plus a second test that plants a fixture entry with a wrong
blob and asserts the check fails the moment the partition is populated incorrectly.

### Byte-unchanged-since-commit proof
**Source:** `tests/test_demo0_review_dispositions.py::test_the_original_review_is_byte_unchanged_since_its_commit`
(line 519) — same primitive already used at `tests/test_demo0_terminal_determinism.py:407`.
**Apply to:** RECON-04's ten-path DEMO-0 pin (`demo1a` test), and any presence-class hashing that
needs `--no-optional-locks` discipline.
`git hash-object` of the working file compared against `git rev-parse <ref>:<path>`, both
`--no-optional-locks`, both read via `subprocess.run(..., check=True)`.

### JSON Schema shape for generated records
**Source:** `schemas/demo0_component_reuse_matrix.schema.json` (lines 1-50, verified tracked)
**Apply to:** `schemas/demo1a_reconciliation_record.schema.json`,
`schemas/demo1a_adoption_manifest.schema.json`.
`additionalProperties: false` at every object level; closed `enum`/`const` vocabularies for every
classification field (presence class, technical state, final D20-05 state); validated with
`jsonschema.Draft202012Validator` — already the project's only schema-validation dependency
[VERIFIED: pyproject.toml:12].

## No Analog Found

| File | Role | Data Flow | Reason |
|---|---|---|---|
| `.planning/reconciliation/demo1a_judgements.json` | model (hand-authored input) | batch | No prior phase ships a hand-authored, schema-validated judgement-input file separate from its generated output; closest available shape is any `demo0_*` generated JSON, but those are machine-derived, not authored — RESEARCH.md's own Population Batching section (5 named-group tasks + 2-3 bulk tasks) is the only guidance, not an existing file. |
| `.planning/REQUIREMENTS.md` amendment (D20-06) | config (spec doc) | — | Textual edit, not a code file; follow the D19-18 precedent cited in CONTEXT.md (a phase task amends the requirement text, dated, citing the discussion) and the raw-byte LF verification memory note — no code analog applies. |

## Metadata

**Analog search scope:** `src/hayes_verify/`, `tests/`, `schemas/` (Phase 7, 15, 18, 19 modules and
tests already in the tree).
**Files scanned:** `stream_git_object_provider.py`, `demo0_git_reader.py`,
`demo0_component_reuse_matrix.py`, `test_demo0_git_reader.py`, `test_demo0_component_reuse_matrix.py`,
`test_demo0_review_dispositions.py`, `test_demo0_summary.py`, `test_stream_git_object_provider.py`,
`schemas/demo0_component_reuse_matrix.schema.json` — all confirmed tracked via `git ls-files`
this session.
**Pattern extraction date:** 2026-09-15
