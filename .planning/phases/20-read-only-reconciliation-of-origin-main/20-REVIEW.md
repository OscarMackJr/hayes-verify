---
phase: 20-read-only-reconciliation-of-origin-main
reviewed: 2026-09-16T00:00:00Z
depth: deep
reviewer: gsd-code-reviewer (adversarial)
diff_base: 53f244eb7dd59c9fc5cf3c42ebf1ecd979472ecb
head: af05e63ea8
files_reviewed: 16
files_reviewed_list:
  - src/hayes_verify/demo1a_git_reader.py
  - src/hayes_verify/demo1a_reconciliation.py
  - src/hayes_verify/demo1a_readonly_proof.py
  - src/hayes_verify/demo1a_adoption_manifest.py
  - tests/test_demo1a_git_reader.py
  - tests/test_demo1a_reconciliation.py
  - tests/test_demo1a_reconciliation_schema.py
  - tests/test_demo1a_reconciliation_markdown.py
  - tests/test_demo1a_reconciliation_mutation_kills.py
  - tests/test_demo1a_readonly_proof.py
  - tests/test_demo1a_adoption_manifest.py
  - tests/test_demo1a_capability_figures.py
  - tests/test_demo1a_demo0_byte_unchanged.py
  - tests/test_demo1a_phase_governance.py
  - schemas/demo1a_reconciliation_record.schema.json
  - schemas/demo1a_adoption_manifest.schema.json
findings:
  critical: 2
  warning: 7
  info: 8
  total: 17
status: issues_found
---

# Phase 20: Code Review Report

**Reviewed:** 2026-09-16
**Depth:** deep (cross-file: import graph, call chains, schema-to-builder-to-test consistency)
**Files Reviewed:** 16 (all read in full)
**Status:** issues_found

## Summary

This is unusually disciplined work. The refusal logic is overwhelmingly fail-closed, every
structural constraint I checked in `schemas/demo1a_reconciliation_record.schema.json` carries a
negative control in `tests/test_demo1a_reconciliation_schema.py`, all three RECON-02 layers have an
observed RED control against a throwaway repository or a synthetic reflog, and the three
"test-local" property checks (`named_group_rationale_problems`, `collision_phrasing_problems`,
`completion_problems`) are deliberately computed from the record rather than from the builder, which
is the right answer to the self-confirming-check problem. `_planted_divergent_row`,
`_planted_authority_row` and `_planted_collision_row` all normalise before selecting, which closes
the positional-selection hole 20-06 lost two controls to. I could not find a fabricated or vacuous
control among them.

The findings below are of one dominant kind, and it is the kind CLAUDE.md § Threat models exists to
catch: **prose in a shipped docstring or schema description asserting a control that is not
written**. Two are blockers under this repository's own severity conventions.

- **CR-01** — `demo1a_git_reader`'s docstring declares three capability controls "copied verbatim in
  shape" from `stream_git_object_provider.py`. The third, `repository_root_confirmed`, is defined at
  line 267 and **never called by anything** — not by the reader, not by any of the three consumer
  modules, not by any test. The copy source calls it at five call sites; `demo0_git_reader.py` calls
  it at three. The confinement check that stops a Phase 20 build from silently reading a *different*
  repository is described and absent, and `demo1a_reconciliation.main` accepts `--repository-root`
  from the command line.
- **CR-02** — `ruling_claim_hits` sweeps judgement rationales only. The three authored narrative
  blocks — which are the prose a Phase 21 reviewer reads in sections 3, 4 and 5 of the rendered
  markdown — are never swept, so a text claiming a developer ruling reaches the tracked record and
  the rendering unchallenged. `demo1a_reconciliation.py:33-37` states the builder "never accepts …
  a text claiming a ruling nobody gave," which is true of judgement text and false of narrative text.

Neither blocker means any currently-committed artifact is wrong. I verified that
`DEMO_1A_RECONCILIATION_NARRATIVE.json` carries no ruling claim (all three blocks end "This
statement is agent-authored: it records no developer review, and none has taken place"), and the
record was built from this repository's own root. Both are gaps between the claim and the control,
which is exactly the class this phase's own subject matter is about.

I found no fabricated mutation kill, no vacuous negative control, and no path by which the CRLF→LF
normalisation (D20-17) is bypassed on a row that exists today. The four-verb allowlist is enforced
at a single choke point ahead of argv construction and I could not construct an argument-injection
path through it.

I did **not** run pytest (forbidden by scope, and the fixed `--basetemp` makes a concurrent run
unsafe). Every mutation-kill confirmation below is therefore a static confirmation; see § Coverage.

---

## Critical Issues

### CR-01: `repository_root_confirmed` is a declared capability control with no call site and no test

**File:** `src/hayes_verify/demo1a_git_reader.py:42-52` (docstring, control 3),
`:267-282` (`repository_root_confirmed`)
**Severity:** BLOCKER

**What is wrong.** The module docstring states:

> **The three capability controls, copied verbatim in shape from `stream_git_object_provider.py`:**
> … 3. `repository_root_confirmed` -- defence in depth behind (1): the child git must agree that
> its toplevel *is* the root the call was made with.

The function exists. Nothing calls it. I grepped the whole tree: the only references to
`demo1a_git_reader.repository_root_confirmed` are its own `def` and that docstring line. Contrast
the two modules this one claims to copy:

- `stream_git_object_provider.py` — guards at `:256`, `:324`, `:373`, `:415`, `:475`, and reports it
  at `:575`.
- `demo0_git_reader.py` — guards at `:501`, `:547`, `:594`.
- `aa4_git_object_provider.py` — guards at `:233`.

So the *shape* was copied and the *enforcement* was not. It is also absent from the docstring's own
"`tests/test_demo1a_git_reader.py` names the gate for each control" list at `:70-80` — ten gates are
named, and none of them is this one. `tests/test_demo1a_git_reader.py` never imports or calls it.
(`tests/test_stream_git_object_provider.py:501-502` and `tests/test_aa4_git_object_provider.py:356-360`
both test the copy sources' versions, so the omission is specific to Phase 20.)

**The concrete input that reaches the bad path.** `demo1a_reconciliation.main` (`:1955`) exposes
`--repository-root` and passes it straight through to `build_record` and thence to every
`demo1a_git_reader` call and to `build_read_only_proof`:

```
./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation \
    --repository-root C:\temp\standars\<any other checkout of this repository> \
    --output docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json
```

Nothing asks git whether that root is the repository the record claims to describe. If the foreign
checkout carries the two pinned commits — which any clone or linked worktree of this repository
does — the build succeeds and the record is written. The rows would be near-identical (same
commits), but two blocks would silently describe the wrong tree:

- `read_only_proof` — `build_read_only_proof` resolves `head_commit` via `resolve_head_commit`,
  resolves `refs/remotes/origin/main` in that root, and opens *that* root's
  `logs/HEAD` and `logs/refs/remotes/origin/main`. RECON-02's entire claim ("this branch never
  incorporated origin/main") would then be a statement about a repository nobody audited.
- `presence_class` — `derive_presence_class` reads working files under `workspace_root`, which
  defaults to `repository_root`.

CLAUDE.md § Environment invariants records that a sibling checkout at
`C:\temp\standars\hayes-aa4-runtime-promotion` exists and has already caused a measured
wrong-repository incident (T-1-28). This is the same hazard one layer down: T-1-28's mitigation
binds the *interpreter*; nothing binds the *repository root*.

**Why it matters.** Independent of exploitability, CLAUDE.md § Threat models is explicit: a
mitigation that names no enforcing check "is not a mitigation. It is a description of an intention,
and it must not be written." A docstring enumerating three capability controls where the third is
unreachable dead code is the Phase-1 failure this repository exists to stop reproducing — and, as
there, the invariant happens to hold today, so nothing failed and nothing noticed.

**Fix.** Either wire it up or delete the claim. Wiring it up is one guard per entry point and one
test:

```python
# src/hayes_verify/demo1a_reconciliation.py, at the top of build_record
if not repository_root_confirmed(repository_root=repository_root):
    raise ReconciliationRefusedError(
        f"REPOSITORY_ROOT_UNCONFIRMED: git does not report {repository_root} as its toplevel"
    )
```

plus the same guard at the top of `demo1a_readonly_proof.build_read_only_proof` and
`demo1a_adoption_manifest.check_adoption_provenance`, and in
`tests/test_demo1a_git_reader.py` the control the copy sources already have:

```python
def test_the_repository_root_confinement_check_refuses_a_foreign_root(tmp_path) -> None:
    assert repository_root_confirmed(repository_root=_HAYES_ROOT) is True
    assert repository_root_confirmed(repository_root=_HAYES_ROOT / "schemas") is False
    assert repository_root_confirmed(repository_root=tmp_path) is False
```

If instead the decision is that Phase 20 does not need the control, delete
`repository_root_confirmed` and rewrite the docstring to say **two** capability controls, so the
record does not cite a third that is not there.

---

### CR-02: the ruling-claim sweep does not reach the three authored narrative statements

**File:** `src/hayes_verify/demo1a_reconciliation.py:1415-1436` (`ruling_claim_hits`),
`:344-345` (`RULING_CLAIM_FIELDS`), `:1561-1591` (`_check_record`), `:33-37` (the claim)
**Severity:** BLOCKER

**What is wrong.** `ruling_claim_hits` iterates `record.get("rows", [])` and reads exactly two
fields per judgement (`rationale`, `authority_dependency_reason`). The record also carries three
free-text blocks authored outside the rows and loaded by `load_narrative`:

- `read_only_proof.statement`
- `capability_figures.statement`
- `demo0_scope_limitation.statement`

None is swept. The two content guards that *do* run over them are orthogonal to ruling claims:
`capability_statement_problems` (`:877-893`) checks only the thirteen `CORRECTION_TERMS` stems plus
two required phrases, and `disclosure_statement_problems` (`:1027-1046`) checks only the eleven
`DISCLOSURE_FORBIDDEN_TERMS` stems plus three required phrases. `read-only-proof-limits` has no
content guard in shipped code at all beyond `len(block) >= 80` (`load_narrative`, `:614`). None of
those term lists contains `approved`, `ruled`, `reviewed`, `signed-off` or `ratified`.

The module docstring at `:33-37` asserts more than this:

> It never accepts a judgement its own origin blob contradicts, a citation that does not resolve,
> **or a text claiming a ruling nobody gave.** … `ruling_claim_hits` sweeps every rationale and
> authority reason -- all three before the writer puts anything on disk.

The second sentence is accurate. The first is not: "a text" is unqualified, and the three narrative
texts are exempt.

**The concrete input that reaches the bad path.** One edit to a tracked authored file, then the
normal build command:

1. In `docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json`, append to the `capability-figures`
   block: `" The developer reviewed and approved this side-by-side placement on 2026-09-16."`
2. `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation`

Trace through `_check_record`: schema valid (`statement` is `{"type":"string","minLength":80}`);
`_semantic_contradictions` does not read statements; `ruling_claim_hits` returns `[]` because the
text is not in a row; `capability_statement_problems` finds no correction stem and both required
phrases are still present; `disclosure_statement_problems` is applied to a different block;
`adoption_gate.problems` is empty. The record is written, and
`render_record_markdown` (`:1848`) prints the sentence verbatim into section 4 of
`DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` — the document 20-CONTEXT.md § Integration Points names as
Phase 21's contracts-review input.

The one check that would catch it is `tests/test_demo1a_reconciliation.py::test_no_judgement_text_claims_a_developer_ruling`, and it calls
`ruling_claim_hits` on the same two row fields.

**Why it matters.** This is the exact prohibition CLAUDE.md § Human checkpoints states ("An agent …
may not record a ruling that was not given") and the converse of the anti-pattern it marks
**Severity: blocking**. The record's own `judgement_review_state` const is the structural half of
that guarantee; the prose half stops one field short of the three most prominently rendered blocks.

**Note, stated so the finding is not read as worse than it is.** I read
`docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json` in full. All three blocks are currently clean and
each voluntarily ends "This statement is agent-authored: it records no developer review, and none
has taken place." Only one of the three has that sentence enforced —
`tests/test_demo1a_readonly_proof.py:728` asserts `"no developer review" in lowered` for the proof
statement. The capability and disclosure blocks carry it by author discipline alone.

**Fix.** Two lines in the sweep and one in the writer:

```python
# demo1a_reconciliation.py
NARRATIVE_STATEMENT_LOCATIONS: Final[tuple[tuple[str, str], ...]] = (
    ("read_only_proof", "statement"),
    ("capability_figures", "statement"),
    ("demo0_scope_limitation", "statement"),
)

def ruling_claim_hits(record: dict) -> list[str]:
    hits: list[str] = []
    for block, field in NARRATIVE_STATEMENT_LOCATIONS:
        value = (record.get(block) or {}).get(field)
        if isinstance(value, str):
            for pattern, regex in zip(RULING_CLAIM_PATTERNS, _RULING_CLAIM_REGEXES, strict=True):
                if regex.search(value):
                    hits.append(f"{block}: {field}: {pattern}")
    ...  # then the existing per-row sweep, unchanged
```

and extend
`::test_the_ruling_claim_sweep_fires_on_an_injected_claim` to parametrize over the three block
locations as well as the two judgement fields, so the widened sweep carries its own non-vacuity leg.
Separately, promote the "no developer review" phrase to a `REQUIRED_*` phrase for all three blocks
rather than for one.

---

## Warnings

### WR-01: `build_read_only_proof` applies no non-vacuity floor; `ORIGIN_ONLY_COMMIT_COUNT` is unread in shipped code

**File:** `src/hayes_verify/demo1a_readonly_proof.py:94-97`, `:511-578` (`build_read_only_proof`),
`:367-397` (`strong_layer`), `:441-503` (`moderate_layer`)

**What is wrong.** `ORIGIN_ONLY_COMMIT_COUNT: Final[int] = 83` carries this comment:

> A measurement, never a target: a build that disagrees with it is reporting a defect in the walk or
> a moved pin, not a reason to edit this.

"a build that disagrees with it" implies the build compares. It does not. The constant is read in
exactly one place in the whole tree — `tests/test_demo1a_readonly_proof.py:232` — and nowhere in
`src/`. `build_read_only_proof` emits `origin_only_commit_count: len(origin_only)` with no floor,
`_semantic_contradictions` (`demo1a_reconciliation.py:1530-1542`) checks `proof["unprovable"]` and
each layer's `covers` but not the count, and the schema (`:182`) requires only
`{"type":"integer","minimum":0}`.

**The sequence that reaches the bad path.** `build_read_only_proof` takes `origin_commit` and
`merge_base_commit` as free parameters and asserts no relationship between them. If
`merge_base_commit` is `origin_commit` or any descendant of it, `_walk_origin_only` returns `{}` at
its first `is_ancestor` test (`:328`), and then:

- `strong_layer` — `reachable` is `sum(... for commit in ())` = 0, so the reachability leg holds
  over an empty set;
- `moderate_layer` — `origin_only_subjects` is empty and `watched` is `{origin_commit}` alone, so
  `subject_hits` can only ever be 0;
- `all_layers_hold` reports `True`, and a schema-valid record ships a RECON-02 proof whose two
  strongest layers measured nothing.

Today `MERGE_BASE_COMMIT` is a module literal in `demo1a_reconciliation` and the pinned pair is
right, so the live record is fine — but the guard against this is one assertion in one test file,
not the builder, and `build_read_only_proof` is a public entry point.

**Fix.** Make the constant load-bearing where the docstring already says it is, and refuse a
degenerate walk:

```python
# demo1a_readonly_proof.build_read_only_proof, after the walk
if not origin_only:
    raise ReadOnlyProofRefusedError(
        f"ORIGIN_ONLY_SET_EMPTY: {merge_base_commit}..{origin_commit} yields no origin-only "
        "commit, so the strong and moderate layers would hold vacuously"
    )
```

and add `origin_only_commit_count` to `_semantic_contradictions`' checks against
`ORIGIN_ONLY_COMMIT_COUNT`, or — if the count must stay a measurement the record may legitimately
supersede — delete the "a build that disagrees with it" sentence, because no build does.

---

### WR-02: `--repository-root` is only half honoured — a build can read git objects from one tree and its authored inputs from another

**File:** `src/hayes_verify/demo1a_reconciliation.py:95-115` (module path constants),
`:1196-1212` (`build_record`), `:1949-2008` (`main`)

**What is wrong.** `build_record(repository_root=X)` routes git reads, `workspace_root` and
`build_adoption_gate` to `X`, but resolves five inputs from the module-level `REPOSITORY_ROOT`
(`Path(__file__).resolve().parents[2]`) regardless of `X`:

| input | resolved from |
|---|---|
| `GROUP_RULES_PATH` (`:1209`) | module `REPOSITORY_ROOT` |
| `NARRATIVE_PATH` (`:1293`) | module `REPOSITORY_ROOT` |
| `JUDGEMENTS_DIR` (`:1205`, when the argument is `None`) | module `REPOSITORY_ROOT` |
| `SCHEMA_PATH` (`:553`, `:1564`) | module `REPOSITORY_ROOT` |
| `RECORD_PATH` / `MARKDOWN_PATH` defaults (`:1969-1972`) | module `REPOSITORY_ROOT` |

**Input that reaches it.** `main(["--repository-root", "<other checkout>"])`. Every derived field
describes the other tree; every authored field comes from this one; the resulting record is
internally coherent and carries no marker of the split. No check fires. This is the same
argument-surface as CR-01 and would be closed by the same confinement guard, but it is a distinct
defect: even with a *legitimate* second root (a linked worktree of this same repository, which is a
supported git configuration), the two halves of the record come from different trees.

**Fix.** Resolve all six against the `repository_root` argument, with the module constants kept only
as the CLI defaults:

```python
def build_record(*, repository_root, judgements_dir=None, workspace_root=None):
    repository_root = Path(repository_root)
    rules = load_group_rules(repository_root / "docs" / "demo1a" / "DEMO_1A_POPULATION_GROUPS.json")
    narrative = load_narrative(repository_root / "docs" / "demo1a" / "DEMO_1A_RECONCILIATION_NARRATIVE.json")
    judgements_dir = (repository_root / "docs" / "demo1a" / "judgements") if judgements_dir is None else Path(judgements_dir)
```

Alternatively, if a foreign root is never meant to be usable, CR-01's confinement guard plus an
assertion that `repository_root == REPOSITORY_ROOT` closes it outright — but then `--repository-root`
should be removed rather than left as an argument that produces a mixed record.

---

### WR-03: `_origin_record` swallows decode and parse errors, so an unreadable `registry/*.json` blob silently takes `NONE_BY_RULE` and is not blocked

**File:** `src/hayes_verify/demo1a_reconciliation.py:694-707` (`_origin_record`),
`:656-671` (`derive_authority_basis`)

**What is wrong.** `_origin_record` returns `None` on `UnicodeDecodeError`, `OSError` or
`json.JSONDecodeError`, and also on a JSON document that is not an object. `derive_authority_basis`
then reaches its registry branch (`:666`) with `origin_record = None`, fails the
`isinstance(origin_record, dict)` test, falls through, and returns `NONE_BY_RULE`. Via
`derive_authority_blocked` (`:861-869`) that row is **not** authority-blocked, so a `reuse` or
`adapt` judgement of it stands under `TECHNICAL_STATE_STANDS`.

This is the fail-open shape the prompt names: an `except` that converts "I could not read this" into
the permissive answer. The four prefix rules at `:161-166` are checked first and are
path-only, so `contracts/authorities/`, `contracts/authority_candidates/`, `contracts/bindings/` and
`certifications/` are unaffected. The exposure is precisely the ten
`CANDIDATE_OR_DRAFT_REGISTRY` rows, whose blocking depends entirely on parsing the blob.

**Input that reaches it.** An origin `registry/*.json` blob that is UTF-16-encoded, contains a BOM
other than UTF-8's, or is a JSON array rather than an object. None of the ten in the pinned
population is, and the pinned `authority_basis_counts` would move if one became so — but the pin is
a test, not a refusal, and `_origin_record`'s own docstring calls the `None` case "a non-JSON or
unparseable blob" without saying that the consequence is *not blocked*.

**Fix.** Distinguish "this path's basis does not depend on the blob" from "this path's basis depends
on the blob and the blob could not be read":

```python
def _origin_record(path, origin_blob, *, read_blob):
    if not _needs_origin_record(path):
        return None
    try:
        parsed = json.loads(read_blob(origin_blob).decode("utf-8-sig"))
    except (UnicodeDecodeError, OSError, json.JSONDecodeError) as exc:
        raise ReconciliationRefusedError(
            f"ORIGIN_RECORD_UNREADABLE: {ORIGIN_MAIN_COMMIT}:{path}: {exc}"
        ) from exc
    if not isinstance(parsed, dict):
        raise ReconciliationRefusedError(f"ORIGIN_RECORD_NOT_AN_OBJECT: {path}")
    return parsed
```

A refusal is the right answer here for the same reason `load_manifest` refuses rather than returning
an empty set (`demo1a_adoption_manifest.py:147-154`): an unreadable authority input is the check
being unable to start, not a finding of "no authority".

---

### WR-04: the adoption byte-copy scan is confined to four `demo1a_` globs, while the docstring claims it fires "the moment … an unregistered byte copy of an origin blob appears"

**File:** `src/hayes_verify/demo1a_adoption_manifest.py:1-8` (docstring),
`:95-100` (`ADOPTION_SCAN_GLOBS`), `:326-352` (`_scan_problems`)

**What is wrong.** The module docstring says:

> `tests/test_demo1a_adoption_manifest.py` fails the moment an entry, an adoption header, or an
> unregistered byte copy of an origin blob appears without that test's own docstring being
> rewritten to record what was adopted and under what authority.

`_scan_problems` iterates exactly four globs: `src/hayes_verify/demo1a_*.py`,
`tests/test_demo1a_*.py`, `schemas/demo1a_*.schema.json`, `tests/fixtures/demo1a/**/*`. An origin
blob copied to **any other path** is invisible to both legs — no header check, no `git_blob_id`
comparison.

The manifest schema's `destination_path` pattern (`schemas/demo1a_adoption_manifest.schema.json:55`)
confines *registered* destinations to those same four namespaces, which is D20-11 enforced. But the
whole purpose of `_scan_problems` is to catch the **unregistered** copy — and it can only catch one
that landed in the namespace a registered copy is required to use. An author who ignores D20-11
escapes both halves at once.

**The sequence that reaches it.** Phase 22 copies `ee9aa25545:src/hayes_verify/onboarding_applicability.py`
to `src/hayes_verify/onboarding_applicability.py` (the obvious destination, and one of the 48 paths
with an untracked Wave 2D twin). `check_adoption_provenance` returns `[]`, the record's
`adoption_gate` still reads `entry_count 0 / EMPTY_ENFORCED / problems []`, and
`::test_the_adoption_set_is_empty_and_stays_empty` passes. RECON-03's claim that "any file claiming
origin/main provenance must match its commit, path and blob" (D20-09) is then true only of the
namespace nobody who skipped the gate would use.

**Fix.** Either scope the claim or widen the scan. Widening is cheap because the origin blob-id set
is already in hand; add a fifth glob pass over the destinations D20-11 is protecting against:

```python
ADOPTION_COLLISION_SCAN_GLOBS: Final[tuple[str, ...]] = (
    "src/hayes_verify/*.py",
    "tests/test_*.py",
    "schemas/*.json",
)
```
and report `UNREGISTERED_BYTE_COPY_OF_ORIGIN_BLOB` for any *tracked* file in that wider set whose
normalised bytes hash into `origin_blob_ids` — note the untracked Wave 2D twins must stay exempt
(D20-08 forbids hashing them), so restrict the wider pass to files git tracks, resolved from
`walk_blobs(BRANCH_MEASUREMENT_COMMIT)` rather than from disk. If that is judged out of scope for
Phase 20, amend the docstring to say "the moment a `demo1a_`-namespace file …" and say plainly that
an adoption landing outside the namespace is undetected by this gate.

---

### WR-05: the record schema's own description claims it "Encodes … D20-08 (branch_blob is null for an untracked twin)" — that constraint is not in the schema

**File:** `schemas/demo1a_reconciliation_record.schema.json:5` (root `description`),
`:690-695` (`row.presence_class` / `row.branch_blob`)

**What is wrong.** The root description enumerates what the schema encodes, including:

> D20-08 (branch_blob is null for an untracked twin; no twin digest or content is representable
> anywhere in this record)

The second clause is true — `additionalProperties: false` at every object level does make a twin
digest unrepresentable. The first is not encoded. `presence_class` is an open enum over five values
and `branch_blob` is `anyOf: [commit_sha, null]`, with **no** `if/then` coupling them. A record
carrying `{"presence_class": "UNTRACKED_SAME", "branch_blob": "<40 hex>"}` validates. There is also
no negative control for it in `tests/test_demo1a_reconciliation_schema.py`, whose docstring states
CLAUDE.md's rule that a structural constraint counts only "with the negative control that proves
rejection fires" — every other constraint in that file has one.

CLAUDE.md § What satisfies the rule names "a structural constraint … with the negative control that
proves rejection fires" as a valid mitigation. A description asserting a structural constraint that
is not there is the failure mode immediately below it.

**Mitigating fact, stated plainly.** The invariant *is* enforced on the built record:
`tests/test_demo1a_reconciliation.py::test_no_untracked_twin_content_or_digest_enters_the_record`
(`:343`) asserts `row["branch_blob"] is None` for every untracked row, and
`derive_presence_class` (`:537-543`) can only return `None` on that branch. So this is a false
claim about *where* the guarantee lives, not a missing guarantee. It matters because the schema is
the artifact a future phase will read to learn what the record is allowed to say.

**Fix.** Add the constraint and its control. In the `row` `allOf`:

```json
{
  "if": {
    "properties": { "presence_class": { "enum": ["UNTRACKED_SAME", "UNTRACKED_DIFF", "ABSENT"] } },
    "required": ["presence_class"]
  },
  "then": { "properties": { "branch_blob": { "type": "null" } } }
}
```

and in `tests/test_demo1a_reconciliation_schema.py`:

```python
def test_an_untracked_row_cannot_carry_a_branch_blob() -> None:
    record = _record()
    row = next(r for r in record["rows"] if r["presence_class"].startswith("UNTRACKED"))
    row["branch_blob"] = row["origin_blob"]
    _assert_rejected(record)
```

---

### WR-06: a `prefix_suffix` group rule with a null `suffix` is silently inert — the schema permits it and `derive_group` swallows it

**File:** `src/hayes_verify/demo1a_reconciliation.py:622-638` (`derive_group`),
`schemas/demo1a_reconciliation_record.schema.json:623-629` (`population_group_rules.rules`)

**What is wrong.** The schema declares `"suffix": { "type": ["string", "null"] }` unconditionally
and lists it in `required`, with no `if match == "prefix_suffix" then suffix: {"type":"string"}`.
`derive_group` then guards with `isinstance(rule["suffix"], str)` (`:633`) and, when the guard
fails, falls through to the next rule with no refusal and no diagnostic.

This is the `["string","null"]` union the review brief names: a null in a slot where a value is
mandatory is accepted, and the effect is that the rule stops matching anything.

**Input that reaches it.** `docs/demo1a/DEMO_1A_POPULATION_GROUPS.json:27` is the only
`prefix_suffix` rule in the file:
`{"group":"evaluator-registry-or-family","match":"prefix_suffix","value":"registry/","suffix":"_rules.json"}`.
Setting that `"_rules.json"` to `null` makes the rule inert; every `registry/*_rules.json` path falls
through to the `registry/wave2d_evaluator_registry_` prefix rule (which they do not match) and then
to `default_group` `other`. The record still builds and still validates.

**What does catch it:** the pinned `group_counts` (`test_the_group_counts_are_the_pinned_measurement`
and `killer_group_counts`). That is a real net, and unlike the presence counts it cannot be moved by
unrelated Wave 2D churn, so a shift is unambiguous. But the failure is silent at the point it
occurs, and the derivation that is supposed to be "read from tracked data rather than typed into
this module" gains an undetectable no-op mode.

**Fix.** Make the schema express the coupling and the loader refuse:

```json
"allOf": [{
  "if": { "properties": { "match": { "const": "prefix_suffix" } }, "required": ["match"] },
  "then": { "properties": { "suffix": { "type": "string", "minLength": 1 } } }
}]
```

and in `derive_group`, replace the `isinstance` guard with a refusal so a malformed rule cannot be a
silent no-op:

```python
if match == "prefix_suffix":
    if not isinstance(rule["suffix"], str) or not rule["suffix"]:
        raise ReconciliationRefusedError(f"GROUP_RULE_SUFFIX_MISSING: {rule!r}")
    if path.startswith(value) and path.endswith(rule["suffix"]):
        return rule["group"]
```

---

### WR-07: the presence-class comparison normalises only one side, and normalises unconditionally where git's clean filter does not

**File:** `src/hayes_verify/demo1a_reconciliation.py:508-544` (`normalise_line_endings`,
`derive_presence_class`), `:39-44` (the docstring paragraph)

**What is wrong.** Two asymmetries in one line (`:539`):

```python
same = normalise_line_endings(working_file.read_bytes()) == read_blob(origin_blob)
```

1. **One-sided normalisation.** The working bytes are normalised; the origin blob's bytes are not.
   An origin blob committed *containing* CRLF (which happens — `.bat`, `.cmd`, vendored files, or
   any repository that committed before `core.autocrlf` was set) would fail to compare equal against
   a byte-identical working copy, and the row would be labelled `UNTRACKED_DIFF`. This matches D20-17
   as the developer worded it ("comparing the working-file bytes, after CRLF→LF normalisation,
   against the origin blob bytes"), so the code is faithful to the ruling — but the ruling's own
   rationale ("a byte-identical untracked twin sits on disk with CRLF endings") assumes an LF blob,
   and nothing pins that assumption. No test asserts that no population origin blob contains CRLF.
2. **Unconditional normalisation.** `normalise_line_endings` replaces `\r\n` in *any* bytes, including
   binary. `git hash-object -- <path>` applies git's clean filter, which skips conversion for content
   the binary heuristic flags (a NUL byte in the first 8 KiB). So for a binary twin containing a
   `\r\n` sequence the builder and the cross-check disagree by construction.

**Why both are warnings and not blockers.** `tests/test_demo1a_reconciliation.py::test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row`
(`:239-256`) runs `git hash-object` over all 48 untracked rows and asserts the derived class matches
— so if either asymmetry bit today, that test would be red. It passes, so neither case exists in the
pinned population. The defect is that the rule is narrower than the docstring's general statement
("`normalise_line_endings` is applied to the working bytes before they are compared with the origin
blob's bytes … reproduces the measured counts exactly"), and the only thing standing between a
future population and a mislabelled row is a cross-check that is scoped to the untracked rows.

**Fix.** Normalise both sides and record the assumption as a check rather than leaving it implicit:

```python
same = normalise_line_endings(working_file.read_bytes()) == normalise_line_endings(read_blob(origin_blob))
```

This is a no-op for every row today (the cross-check proves it) and removes the asymmetry. For the
binary case, add to `tests/test_demo1a_reconciliation.py` an assertion that no untracked row's origin
blob contains a NUL byte, so the day one does, the rule is re-derived rather than silently
diverging from `hash-object`. Note that the `hash-object` cross-check is doing real work here and
should be widened, not narrowed, if a future wave adds rows.

---

## Info

### IN-01: `citation_resolution_problems` resolves judgement citations only, while the test that calls it is named `test_every_citation_resolves_to_its_recorded_blob`

**File:** `src/hayes_verify/demo1a_reconciliation.py:1385-1412`,
`tests/test_demo1a_reconciliation.py:802-806`

The function iterates `record["rows"]` and, within each, `judgement["citations"]`. Six other
citations live in the record and are never resolved by it: `charter_source_citation`,
`capability_figures.onboarding_figures.{inventory,registry}_citation`,
`capability_figures.demo0_figures.citation`,
`demo0_scope_limitation.authority_record_citation`, and the two
`demo0_scope_limitation.origin_main_counterparts[].citation`. 20-CLOSE-MEASUREMENTS.md § G lists the
test under RECON-01 without that qualification.

I traced all six and each is resolved by a different named test — `::test_every_charter_clause_quote_appears_verbatim_in_the_charter` (`:575`),
`::test_the_onboarding_figures_are_read_from_the_pinned_origin_blob` (`:114`),
`::test_the_onboarding_registry_is_candidate_state_and_the_figures_are_non_authoritative` (`:131`),
`::test_the_demo0_figures_are_read_from_the_committed_summary` (`:151`),
`::test_the_scope_limitation_block_reads_demo0_statuses_from_the_committed_record` (`:424`) and
`::test_the_scope_limitation_names_origin_main_counterparts_for_both_components` (`:478`). So there
is no coverage hole, only a name and a § G entry that promise more than the function does. Rename to
`test_every_judgement_citation_resolves_to_its_recorded_blob`, or widen
`citation_resolution_problems` to walk all seven citation sites.

### IN-02: `main()` catches two exception types; four others escape as tracebacks with exit 1

**File:** `src/hayes_verify/demo1a_reconciliation.py:1974-2004`

`main` catches `ReconciliationRefusedError` (exit `6`) and `ReconciliationInvalidError` (exit `3`).
Reachable from the same call stack and uncaught: `AdoptionManifestRefusedError`
(`build_adoption_gate` → `load_manifest`, raised when the manifest is deleted or truncated —
i.e. precisely the state `AdoptionManifestRefusedError`'s own docstring says must fail loudly),
`GitReadError`, `MalformedObjectNameError`, and `ReadOnlyProofRefusedError` /
`ReflogUnavailableError` escaping a malformed reflog line. Each exits 1 with a traceback rather than
the declared code. Not a fail-open — nothing wrong is written — but a caller scripting on the exit
codes cannot distinguish them.

### IN-03: `entry.reconciliation_final_state` is required by the manifest schema and never compared with the record

**File:** `schemas/demo1a_adoption_manifest.schema.json:71-74`,
`src/hayes_verify/demo1a_adoption_manifest.py:252-323` (`_entry_problems`)

The field is constrained to `{reuse, adapt}` and its description says Phase 22's adoption scope is
read from the precedence predicate. `_entry_problems` check 5 does enforce that, but against
`final_states[source_path]` from the live record — it never reads `entry["reconciliation_final_state"]`
at all. An entry may therefore declare `reuse` while the record derives `adapt` (or vice versa) with
no problem reported. The stronger check is the one that runs, so this is a stale-field risk rather
than a hole: add one comparison in `_entry_problems` and a
`RECONCILIATION_STATE_DISAGREES_WITH_RECORD` code, or drop the field.

### IN-04: the record's only mechanical judgement guard has zero live subjects

**File:** `src/hayes_verify/demo1a_reconciliation.py:816-835` (`judgement_consistency_refusals`)

The guard applies only when `path.endswith(".py")` **and** `technical_state == "reuse"`.
20-CLOSE-MEASUREMENTS.md § A records `final_state_counts` with `"reuse": 0`, and because
`derive_final_state` preserves `reuse` under `TECHNICAL_STATE_STANDS`, zero final `reuse` implies
zero judged `reuse`. So across all 289 committed rows the guard evaluates its first condition and
returns `[]` every time. It is exercised only by planted slices
(`::test_reuse_is_refused_for_code_with_a_first_party_import`,
`::test_reuse_is_refused_for_code_that_imports_subprocess`, and M20-14's killer), which is the right
way to prove it works — but worth stating in the record's own terms: the 41 `adapt` and 225
`reference-only` judgements carry no mechanical cross-check against their origin blob beyond
`rationale_identifier_problems` (which reaches only the divergent rows).

### IN-05: the interpreter-binding sweep covers Phase 20 documents and tests but not the four shipped modules

**File:** `tests/test_demo1a_phase_governance.py:121-134` (`_scanned_paths`)

The surface is `.planning/phases/20-.../20-*.md` plus `tests/test_demo1a_*.py`.
`src/hayes_verify/demo1a_*.py` is not scanned, and all four carry reproduction commands in their
docstrings (`demo1a_reconciliation.py:46`, `demo1a_adoption_manifest.py:45`,
`demo1a_readonly_proof.py:66`). All three are correctly bound today; none is gated.
20-CLOSE-MEASUREMENTS.md § G's wording ("swept across every phase-20 document and test") is accurate,
so this is a scope observation rather than a false claim. Add
`(REPO_ROOT / "src" / "hayes_verify").glob("demo1a_*.py")` to `_scanned_paths`.

### IN-06: `test_a_changed_premise_is_refused`'s first assertion compares a list to a filtered copy of itself

**File:** `tests/test_demo1a_capability_figures.py:235-239`

```python
assert m.capability_premise_problems({"status": "PUBLISHED"}) == [
    problem for problem in m.capability_premise_problems({"status": "PUBLISHED"})
    if "CAPABILITY_FIGURES_PREMISE_CHANGED" in problem
]
```

This says "every problem returned carries the code", which is weakly meaningful, but it is written in
the self-comparison shape that reads as a tautology. The next line (`assert
m.capability_premise_problems({"status": "PUBLISHED"})`) and the three non-vacuity legs below carry
the real weight. Rewrite as
`assert m.capability_premise_problems({"status": "PUBLISHED"}) == [f"{m.CAPABILITY_FIGURES_PREMISE_CHANGED}: [('status', 'PUBLISHED')]"]`.

### IN-07: `CANDIDATE_MARKERS` is matched as a substring, so a negated status reads as candidate

**File:** `src/hayes_verify/demo1a_reconciliation.py:669`, `:905`

`any(marker in value for marker in CANDIDATE_MARKERS)` with `CANDIDATE_MARKERS = ("CANDIDATE",
"DRAFT")` matches `NOT_A_CANDIDATE`, `CANDIDATE_SUPERSEDED`, `POST_DRAFT` and similar. The error
direction is conservative in both call sites — over-blocking in `derive_authority_basis`,
over-permissive only in the sense that `capability_premise_problems` would keep reporting the
premise as holding — so this is not a fail-open. Recorded because M20-10 mutates exactly this tuple
and a reader may reasonably expect exact matching.

### IN-08: two arrays in the record schema lack `uniqueItems`

**File:** `schemas/demo1a_reconciliation_record.schema.json:139-142` (`unjudged_paths`),
`:39-52` (`charter_clauses`)

`unjudged_paths` could repeat a path and `charter_clauses` could carry fourteen copies of one clause
id and still validate. Both are caught semantically —
`_semantic_contradictions` compares `unjudged_paths` against a `sorted(...)` derivation (`:1504`), and
`::test_the_schema_clause_vocabulary_equals_the_module_constant` compares the enum against
`CHARTER_CLAUSES` — so neither is reachable through the writer. The manifest schema does set
`uniqueItems: true` on `entries` (`demo1a_adoption_manifest.schema.json:14`); the record schema is
inconsistent with it.

---

## Coverage statement

**Files read in full:** all sixteen in `<files_to_review>`. `src/hayes_verify/demo1a_reconciliation.py`
was read in two passes covering lines 1-2013 with no gap. No file was sampled.

**Also read:** `CLAUDE.md`, `20-CONTEXT.md` (including the D20-17 and D20-18 addenda after the
footer), `20-CLOSE-MEASUREMENTS.md` §§ A-H, `20-MUTATION-LEDGER.md`,
`docs/demo1a/DEMO_1A_RECONCILIATION_NARRATIVE.json`, `docs/demo1a/DEMO_1A_POPULATION_GROUPS.json`,
and a directory listing of `docs/demo1a/` and `docs/demo1a/judgements/`.

**Not read:** `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (819 KB) and its `.md` rendering
(310 KB), and the ten judgement slices (532 KB total). I therefore verified **nothing about the
substance of the 289 judgements** — not one rationale, not one charter-clause assignment, not the
`judged_count: 289` claim itself. Everything I say about the record's contents is taken from
20-CLOSE-MEASUREMENTS.md § A, which is itself pinned against the record by
`::test_the_close_measurements_section_a_matches_the_record`. That is a real pin, but it is not an
independent reading, and a reviewer who has not opened the record has not reviewed the record.

**Not run:** pytest, in any form — forbidden by scope, and the fixed `--basetemp` makes a concurrent
run destructive. I ran no Python probe at all; the only commands executed were two directory
listings. Every statement below about a mutant being killed is therefore a **static** confirmation:
I traced that the mutation reaches the killer's observable, that the killer reads the mutated
attribute through the module (never a captured reference), and that no other refusal in
`build_record` or `_check_record` pre-empts the killer's assertion. I did not observe a single RED.

### M20-01 .. M20-16, one by one

| id | confirmed? | basis and caveat |
|---|---|---|
| M20-01..M20-05 | **Not a kill, and the ledger says so** | `kind: input`; `apply_mutant` yields without swapping anything (`test_..._mutation_kills.py:536-538`). The test asserts `killer() == mutant.message_substring`, and `test_the_mutation_ledger_matches_the_registry` asserts the ledger's cell contains that same string. These are table pins whose two sides come from the same `_MUTANTS` tuple. That is what the ledger declares them to be; I record it here so the count "16 mutants" is not read as "16 kills". Eleven are kills. |
| M20-06 | Confirmed statically | `_final_state_ignoring_authority` discards `authority_blocked`; `killer_override_outranks_reuse_and_adapt` asserts the exact dict for both blocked states. No other code path is involved — the killer calls `m.derive_final_state` directly. |
| M20-07 | Confirmed statically | Same shape, opposite arm. `_final_state_blocking_every_state` blocks all four states; the killer asserts `TECHNICAL_STATE_STANDS` for the two that must survive. |
| M20-08 | Confirmed statically | `_authority_basis_none_for_every_path` is reached via the module global in `build_record:1240`; the killer compares the whole six-key tally. Ledger quotes the observed 289-in-`NONE_BY_RULE` RED. |
| M20-09 | Confirmed statically, with a caveat | Reduces `REGISTRY_STATUS_FIELDS` to `("status",)`. Read at `derive_authority_basis:668` **and** at `origin_status_fields:679`, so the mutant changes two derived fields. The killer only compares `authority_basis_counts`; the ledger's quoted RED (10 → 7) is consistent. I could not confirm the 10→7 arithmetic without reading the ten registry blobs. |
| M20-10 | Confirmed statically, same caveat | Reduces `CANDIDATE_MARKERS` to `("DRAFT",)`. Ledger quotes 10 → 2. Same arithmetic caveat. |
| M20-11 | Confirmed statically — **and this is the sharpest one** | `_identity_line_endings` replaces `normalise_line_endings`, which `derive_presence_class:539` resolves as a module global at call time. I confirmed the mutant is not shadowed by the second consumer (`build_adoption_gate:1170` passes the same global, also resolved at call time). Ledger quotes the exact 38/10 → 14/34 shift. Measures the live tree. |
| M20-12 | Confirmed statically, **plus its re-arming guard** | `_group_default_for_every_path`. I specifically checked the disarming hazard the brief names: 20-05 disclosed that a scope block pre-empted this killer. The fix is real — `DEMO0_SCOPE_COUNTERPART_RULES` (`:271-274`) matches on `(prefix, suffix)` with no `group` term, and `::test_the_scope_limitation_does_not_depend_on_the_derived_group` (`test_demo1a_demo0_byte_unchanged.py:665-693`) drives `build_demo0_scope_limitation` with every row's group collapsed to `other` and asserts both counterparts still resolve. I traced `build_record` under the mutation and found no other refusal that raises before `killer_group_counts` asserts. |
| M20-13 | Confirmed statically | `_no_semantic_contradictions` replaces the function `_check_record:1567` looks up as a module global. I enumerated the other five checks in `_check_record` and confirmed that none of them sees a row whose `outcome.final_state` was flipped to `reference-only`: the schema accepts it (valid enum member), `ruling_claim_hits` reads only text, both statement guards read other blocks, and `adoption_gate.problems` is unrelated. So the killer's `DID NOT RAISE` is genuine. |
| M20-14 | Confirmed statically | `_no_consistency_refusals`. The killer plants a `reuse` judgement of `tests/test_aa4_live_evaluator.py` and expects `build_record` to raise `REUSE_REQUIRES_IMPORT_REWRITE`. Under the mutation, I traced the remainder of `build_record` and found nothing else that raises for that one-judgement slice. |
| M20-15 | Confirmed statically | `_authority_blocked_ignoring_the_judgement`. Uses `NEITHER_IMPORT_PATH` (`src/hayes_verify/evaluator_registry.py`) so that M20-14's refusal cannot fire first — I confirmed the two mutants' paths are deliberately disjoint for that reason. |
| M20-16 | Confirmed statically | `_authority_blocked_ignoring_the_basis`, on a `contracts/authorities/` path whose basis comes from the prefix rule alone. |

**Harness soundness, checked:** `_fingerprint` (`:148-149`) keys the rebuild cache on all nine
mutable attributes, and I verified that the eleven `_REPLACEMENTS` targets are a subset of
`_MUTABLE_ATTRIBUTES` — so a mutated run cannot be served an unmutated cached record. That was the
single most likely place for a silent disarm and it is closed.
`test_the_mutation_harness_restores_every_attribute` checks identity (`is`) after release.

### What I could not check, and why

1. **Anything about the 289 judgements' substance.** See above. The three authored-content property
   checks are sound *as checks*; whether the 289 rationales are true of their blobs is a human
   judgement no test settles (D20-07 says so) and one this review did not attempt.
2. **Any RED, anywhere.** Every mutation-kill and negative-control confirmation is static. I am
   relying on 20-MUTATION-LEDGER.md's quoted `EXIT=1` outputs for the eleven, and on
   20-CLOSE-MEASUREMENTS.md § E for the suite results. Both are evidence; neither is my measurement.
3. **The arithmetic behind the pinned counts** — 219/19/3/38/10, 289, the group tally, the basis
   tally, and the 83 origin-only commits. I confirmed the *derivations* are sound and that each has a
   pinning test; I re-measured none of them.
4. **Whether `origin_only_commit_count` in the committed record is 83.** WR-01 is about the absence
   of a builder-side comparison, not about the current value, which I read from
   20-CLOSE-MEASUREMENTS.md § B rather than from the record.
5. **CR-01's exploitability against the specific sibling worktree** at
   `C:\temp\standars\hayes-aa4-runtime-promotion`. I did not inspect it — doing so would have meant
   reading outside this repository. The finding stands on the missing control, which is
   independent of whether that particular tree happens to carry the two pinned commits; if it does
   not, the failure mode is a `GitReadError` rather than a silent wrong record.
6. **`stream_git_object_provider.py` and `demo0_git_reader.py` beyond their `repository_root_confirmed`
   call sites.** Both are outside this phase's surface; I grepped them only to establish what
   "copied verbatim in shape" was measured against.

### Constraints honoured

No source file was modified. No `git hash-object` helper is recommended for shipped code (D20-17).
The `git_blob_id` adjudication (D20-18) is not re-raised — I read the addendum first and treat the
subprocess-free blob id over `demo1a_`-namespace files as authorized; WR-04 concerns the *scan's
glob scope*, not the function's existence. No `git clean`/`reset`/`stash`/`checkout --`/`restore`/
`switch`, no `ruff --fix`, no repo-wide `ruff`, no fetch/merge/checkout/cherry-pick/push of
`origin/main`, and no pytest run. The only commands executed were two `ls` listings.

---

_Reviewed: 2026-09-16_
_Reviewer: Claude (gsd-code-reviewer), adversarial stance_
_Depth: deep_
