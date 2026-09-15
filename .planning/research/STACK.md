# Stack Research

**Domain:** Fixture-only, read-only-by-construction assessment-transaction build (Python 3.12,
evidence/contract/schema engine) — DEMO-1A: External Repository Assessment MVP, Build &
Certification
**Researched:** 2026-09-15
**Confidence:** HIGH (every recommendation is a citation of a pattern already shipped and tested
in this repository, not a general ecosystem survey; the "zero-new-dependency" finding is measured,
not inferred)

## Headline finding

**DEMO-1A needs zero new dependencies. `pyproject.toml` should stay byte-unchanged.** Every
capability the milestone charter names — recording/replaying platform responses as fixtures,
provenance, canonical JSON + digesting, package schema validation, and fixture repositories — has
an established, tested idiom already living in `src/hayes_verify/` and `tests/`, built entirely on
the stdlib plus the two dependencies already declared (`jsonschema`, `PyYAML`) and the two external
binaries this repository already shells out to (`git`, `gh`). This is not a new discipline DEMO-1A
must adopt; it is the discipline the repository has enforced since v1.0 (`pyproject.toml` "byte-
unchanged since v2.1" per PROJECT.md § Context) and the four AA4/DEMO-0 waves have never broken it.
DEMO-1A's contracts-first phase should write its three new schemas and its provenance/digest code
by copying the shape of existing modules named below, not by evaluating new packages.

Installed versions, verified live in this environment (`./.venv/Scripts/python.exe -c
"import importlib.metadata"`), both current per PyPI as of this research date:

| Package | Installed | Pin in `pyproject.toml` | Latest on PyPI (verified) |
|---|---|---|---|
| `jsonschema` | 4.26.0 | `>=4.23,<5` | 4.26.0 (2026-01-07) — installed is latest |
| `PyYAML` | 6.0.3 | `>=6.0,<7` | 6.0.3 — installed is latest |
| `referencing` | 0.37.0 | *(undeclared — transitive)* | current for this `jsonschema` |
| `pytest` | 8.4.2 | dev: `>=8,<9` | current for the `<9` pin |
| `ruff` | 0.16.3 | dev: `>=0.12,<1` | current for the `<1` pin |

No version bump is indicated anywhere. `referencing` (and `jsonschema-specifications`, `attrs`,
`rpds-py`) arrive transitively through `jsonschema`'s own `requires` — `aa4_evidence_contract.py`
already imports `referencing.Registry`/`Resource` directly without a direct pin, and that
precedent, not a new direct dependency, is what DEMO-1A should follow.

## Recommended Stack

### Core Technologies

| Technology | Version | Purpose | Why Recommended |
|---|---|---|---|
| `jsonschema.Draft202012Validator` | 4.26.0 (already declared) | Validates the three new DEMO-1A contract shapes (target, supported-control profile, assessment package) | Already the project's Draft 2020-12 validator for every `schemas/*.schema.json` file (`demo0_authority_record.py:618`, `demo0_control_support_matrix.py`, `portfolio_coverage_matrix.py`, seven more). Two proven call shapes exist in-tree, pick per schema below. |
| `referencing.Registry` / `Resource` | 0.37.0 (transitive via `jsonschema`) | Resolves cross-file `$ref` when a new schema must cite another file (e.g. an assessment-package schema embedding the existing evidence-record shape) | `aa4_evidence_contract.py:56-57,130+` proves the exact registry-construction idiom this repo needs, and documents the "vacuity trap" (a validator built *without* an explicit registry raises on any well-formed record touching the `$ref`, while a malformed record with the referenced key missing validates cleanly) — do not skip the registry. |
| `hashlib.sha256` (stdlib) | 3.12 | Digesting every evidence record, provenance envelope, and sealed assessment-package artifact | The project's one hashing primitive, used in 20+ call sites across `aa4_fixture_evidence_provider.py`, `aa4_run_record_sink.py`, `collectors.py`, `pilots/github_collectors.py`, every `demo0_*` module. No alternative hash or digest library appears anywhere in the tree. |
| `json` (stdlib), `sort_keys=True` idiom | 3.12 | Canonical serialization for both digesting and on-disk persistence | This repository's **named, cited determinism idiom**: `serialize_record`'s own docstring states "`sort_keys=True` is this repository's established determinism idiom (`pilots/github_collectors.py:66,78`)" (`aa4_run_record_sink.py:106-107`). Two call shapes, by purpose (see Stack Patterns below). |
| `subprocess` (stdlib), verb-allowlist wrapper | 3.12 | The *shape* every read-only acquisition surface in this repo takes — git object reads today, and the seam DEMO-1A's platform-evidence acquisition should mirror | Three independent, test-pinned implementations already exist: `aa4_git_object_provider.py` (Phase 2), `stream_git_object_provider.py` (four verbs: `cat-file`, `rev-parse`, `for-each-ref`, `merge-base`), `demo0_git_reader.py` (six verbs, dual-repository). All three share the identical three controls: an explicit verb allowlist checked *before* argv construction, a rebuilt-not-inherited environment, and `-c`-flag config overrides that outrank repository/user git config. |

### Supporting Libraries (stdlib only — nothing new to add)

| Library | Purpose | When to Use |
|---|---|---|
| `pathlib.Path` | Every filesystem boundary check in the codebase | Pair with the `_require_in_<root>` idiom (see Patterns) for every new fixture/write directory DEMO-1A introduces |
| `datetime` (`UTC`, `datetime.now(UTC)`) | UTC instant generation and normalization | Reuse `aa4_fixture_evidence_provider.UtcClock` and its injectable `now_factory` seam verbatim rather than writing a new clock; reuse `normalize_utc_instant` (same file) for the two live timestamp forms (`+00:00` and `Z`) this codebase's fixtures actually contain |
| `urllib.parse.quote` | Percent-encoding a branch/ref name for a `gh api`/`git` path segment | Only if a new platform-evidence route needs a ref name in a URL path, following `pilots/github_collectors.py:8,54-55` |
| `typing.Final`, `typing.Protocol` | Constants and the injectable-seam contracts (`ClockProvider`, `AuthorizationProvider`-style protocols) | Every zero-argument-`__call__` seam in Phases 3-4 is typed this way; DEMO-1A's platform-evidence and repository-acquisition seams should follow the identical zero-argument contract so the purity claim about the pure decision modules stays literally true, not merely green (see `aa4_fixture_evidence_provider.py:206-211`) |

### Development Tools (unchanged, already declared)

| Tool | Purpose | Notes |
|---|---|---|
| `pytest` | Test runner | Invoke only via `./.venv/Scripts/python.exe -m pytest`, never bare `python` (CLAUDE.md § Environment invariants, T-1-28) |
| `ruff` (`E501` extend-select, `line-length = 100`) | Lint | Lint only files the current task edits — never `ruff check --fix` or a repo-wide sweep (CLAUDE.md § Environment invariants, T-1-11) |
| `git` (external binary, not a Python package) | Fixture-repository construction and the read-only object-reader seams | Already load-bearing for three existing modules; DEMO-1A's "fixture repositories" should be built the same way (see Patterns) |
| `gh` (external CLI, not a Python package) | The *only* GitHub-platform access path this repository has ever used, live or not | `pilots/github_collectors.py` shells to `gh api <endpoint>` via `subprocess.run` and parses the JSON stdout — this is how the project avoids ever needing an HTTP client dependency for GitHub access. DEMO-1A's platform-evidence *interface* should mirror this call shape even though no live call is authorized this milestone. |

## Installation

```bash
# Nothing to install. pyproject.toml stays byte-unchanged (git diff --quiet -- pyproject.toml
# is itself a valid enforcing check for a "no new dependency" threat-model row, per CLAUDE.md's
# own worked example of what satisfies the mitigation rule).
```

## Alternatives Considered

| Recommended | Alternative considered | Why not, for DEMO-1A specifically |
|---|---|---|
| Hand-authored, committed JSON fixtures under `tests/fixtures/`, `SYNTHETIC`/`NOT_A_REAL_*`-named, read via a Provider seam (existing idiom) | `vcrpy` / `responses` / `requests-mock` cassette-recording libraries for "recording/replaying GitHub platform API responses" | These record real HTTP traffic through a client library the project does not have (see below) and store cassettes in a shape this repo's fixture convention does not use. DEMO-1A also **cannot record a live cassette this milestone at all** — CLAUDE.md § Scope and the milestone's own bounds forbid any live GitHub call in every phase. The only thing to build now is the *replay* side (a fixture reader), which is exactly `aa4_fixture_evidence_provider.FixtureEvidenceSource`'s pattern, already shipped. Recording becomes possible only in DEMO-1B (v4.1, not opened), and even then the established idiom is "capture `gh api`'s JSON stdout and wrap it in the evidence-record shape" (`pilots/github_collectors.py`), not a cassette library. |
| `subprocess.run(["gh", "api", ...])` + `json.loads` on stdout | `requests`, `httpx`, `PyGithub`, `gidgethub` | None is installed, none is imported anywhere in `src/`, and adding any one breaks the "byte-unchanged `pyproject.toml`" tradition for a capability DEMO-1A is not authorized to exercise this milestone anyway (no live call in any phase). If DEMO-1B ever needs a real HTTP client instead of `gh api`, that is a `pyproject.toml` change requiring the same developer act that authorizes the one live run — not a decision this research or this milestone should pre-empt. |
| `jsonschema.Draft202012Validator` (+ `referencing.Registry` when a schema needs cross-file `$ref`) | `pydantic` (v2), `fastjsonschema`, `cerberus`, `voluptuous` | `pydantic` would be a genuinely new dependency and a new validation *paradigm* (model classes vs. schema documents) sitting beside nine existing `schemas/*.schema.json` files validated the JSON-Schema way; it solves nothing those nine files don't already solve, and mixing paradigms would make "one way to validate a contract" false. `fastjsonschema` trades the already-proven registry-based `$ref` handling for a compile step this codebase has never needed at its schema sizes. |
| `json.dumps(obj, sort_keys=True)` → `hashlib.sha256(...).hexdigest()` (digest), `json.dumps(obj, indent=2, sort_keys=True) + "\n"` (persisted file) | `canonicaljson`, a hand-rolled RFC 8785 (JSON Canonicalization Scheme) implementation | No canonical-JSON package is installed, and the project's entire determinism proof surface (14+ call sites) already rests on `sort_keys=True`. Introducing a stricter canonicalization scheme now would silently change every existing digest DEMO-1A's new code touches, and RFC 8785's extra guarantees (canonical float formatting, NFC-normalized strings) are not needed: **note that this holds only because the payloads in this domain are strings/bools/ints/objects/arrays — no floats.** If a future evidence shape introduces a float field, `sort_keys=True` alone does not canonicalize its representation; that is a live gap to flag to the phase writing that schema, not one DEMO-1A's existing idiom silently covers. |
| `subprocess` + a verb-allowlisted `git` wrapper, fixture repositories built ephemerally under `tmp_path` via `git init -q` (`tests/test_stream_mutation_proof.py:20-24,235-236`) | `GitPython`, `dulwich`, `pygit2` | None is installed. Every git interaction in this codebase — reads *and* the one place tests construct a throwaway repository — goes through raw `subprocess.run(["git", ...])` with an explicit verb allowlist, a rebuilt environment, and `--no-optional-locks` to prevent an index write from an ostensibly read-only verb (`demo0_git_reader.py`'s `status` handling, CR-01). A binding library would both add a dependency and bypass the allowlist discipline the CLAUDE.md threat-model rule requires ("name the executable check that enforces it") — the allowlist tests (`test_the_allowlist_is_exactly_the_six_declared_verbs`, etc.) are exactly that named check, and they exist only because the calls go through raw `subprocess`. |
| A **new sibling reader module**, copy-and-scope from `demo0_git_reader.py`, scoped to DEMO-1A's own verb needs | Widening `stream_git_object_provider.py`'s pinned four-verb allowlist or `demo0_git_reader.py`'s pinned six-verb allowlist | Both existing allowlists are explicitly test-pinned and governed by the CONTROL-03 enforced-claim gate; `demo0_git_reader.py`'s own docstring states the rule this project already follows: "Widening a shipped, test-pinned v2.0 allowlist is a weakening TEST-03 forbids." DEMO-1A's target-contract binding (repository identity → exact commit SHA, for a repository *outside* the EMS/Hayes baselines) is a new capability surface (a third repository root, not the two `demo0_git_reader.py` reads), so it earns its own sibling reader under the same three capability controls rather than reopening either shipped file. |

## What NOT to Use

| Avoid | Why | Use Instead |
|---|---|---|
| Any HTTP client library (`requests`, `httpx`, `aiohttp`, `urllib3` as a direct dep) | No live GitHub call is authorized in any phase of this milestone (CLAUDE.md § Scope; PROJECT.md Constraints "Authority"); adding one now would be capability the milestone cannot exercise, sitting in the import graph of a "pure" module that the purity gates (`assert_pure`, `test_*_import_closure_is_allowlisted`) exist specifically to keep out | `gh api` via `subprocess`, exactly as `pilots/github_collectors.py` already does — and only ever from an explicitly impure, capability-holding module, never from a pure decision module |
| Any HTTP mocking/cassette library (`vcrpy`, `responses`, `httpretty`, `requests-mock`) | Nothing to record from this milestone (no live call authorized); the project's own fixture convention (committed, `NOT_A_REAL_*`/`SYNTHETIC`-named JSON, read through a Provider seam) already does everything "replay" needs, and a cassette format would be a second, parallel fixture convention alongside the one already governing `tests/fixtures/aa4_evidence/`, `tests/fixtures/aa4_runs/`, etc. | The `FixtureEvidenceSource` pattern (`aa4_fixture_evidence_provider.py:284-346`): glob a fixture directory in sorted order, wrap each file in the evidence-record shape, validate, and never let a read/parse failure raise |
| `pydantic`, `attrs`-as-a-modeling-layer, `dataclasses-json`, `marshmallow` | Would introduce a second contract-definition paradigm beside nine existing hand-maintained `schemas/*.schema.json` files; none of the nine new-capability areas in the charter (target contract, control profile, assessment package) needs anything these add beyond what `Draft202012Validator` + plain `dict`/`TypedDict` already provides | `jsonschema.Draft202012Validator` against a new `schemas/demo1a_*.schema.json` file, following `demo0_authority_record.py`'s direct-validator pattern (no external `$ref`) or `aa4_evidence_contract.py`'s registry pattern (cross-file `$ref`) depending on whether the new schema embeds another schema |
| `canonicaljson`, `rfc8785`, or any other canonical-JSON package | Not installed; would fork the digest semantics of every existing `sha256(json.dumps(x, sort_keys=True))` call the moment DEMO-1A's new code needs to interoperate with an existing digest (e.g. re-hashing an existing evidence record inside a new assessment package) | `json.dumps(x, sort_keys=True)` for digest input, `json.dumps(x, indent=2, sort_keys=True) + "\n"` for the one on-disk serializer, exactly as `aa4_run_record_sink.serialize_record`/`record_sha256` already split the two concerns |
| `GitPython`, `dulwich`, `pygit2`, or any git-binding package | Not installed; every existing git interaction is a raw, verb-allowlisted `subprocess.run(["git", ...])` call, and the allowlist tests are the CLAUDE.md-required "named enforcing check" for the read-only claim — a library call bypasses the exact mechanism that check inspects | `subprocess.run` behind a new verb-allowlisted reader module, copy-and-scope from `demo0_git_reader.py` per its own stated discipline |
| A real, committed nested `.git` directory as a "fixture repository" | Git does not track nested repositories as ordinary files (it silently records them as gitlinks/submodule entries or ignores them depending on how they were added), so a fixture built this way risks either polluting this repository's own object graph or silently vanishing on a future `git add`/`git status` — exactly the "protected worktree" hazard CLAUDE.md's Environment invariants section warns about | Ephemeral repositories built at test/fixture-setup time under `tmp_path`, via `git init -q` + `add` + `commit`, following `tests/test_stream_mutation_proof.py:20-24,235-236,404` verbatim — nothing ever lands in this repository's own tracked tree |
| Widening any of the three existing pinned git-verb allowlists | Test-pinned (`test_the_allowlist_is_exactly_the_*_declared_verbs`), governed by the CONTROL-03 enforced-claim gate from v2.1, and their own docstrings state the no-widen rule explicitly | A new sibling reader module scoped to exactly the verbs DEMO-1A's third repository root needs, following the "copy-and-scope" instruction `demo0_git_reader.py`'s own docstring gives for exactly this situation |

## Stack Patterns by Variant

**If the new schema is self-contained (no `$ref` to another schema file):**
- Use the direct pattern: `Draft202012Validator(json.loads(SCHEMA_PATH.read_text(encoding="utf-8")))`, called once per validation.
- Copy `demo0_authority_record.py:617-618`. This is the simpler of the two shapes and is correct whenever the new schema does not embed another.

**If the new schema embeds or cites another schema file** (e.g. an assessment-package schema that nests the existing `wave2d_evidence_record.schema.json` shape, or a per-control-result schema referencing a shared provenance-envelope `$def`):
- Build an explicit `referencing.Registry` from `Resource.from_contents(...)` over every schema file in the `$ref` chain, and pass `registry=` explicitly to the validator constructor.
- Copy `aa4_evidence_contract.py:56-57` and its surrounding `build_registry()`. **Do not** construct `Draft202012Validator(schema)` with no registry when a `$ref` is present — the module's own docstring documents the measured trap: such a validator *raises* on every well-formed record reaching the referenced key, while a record *missing* that key validates cleanly, which is exactly backwards from what a schema gate should do.
- Decide up front whether the new schema may cite the **frozen** `contracts/schemas/` bundle (Wave 2D's evidence-record and provenance-envelope shapes) or only the **project's own** `schemas/` directory. `aa4_run_record_sink.py:44-48`'s docstring states the existing rule: a module that needs the project's own schemas is deliberately pointed at `schemas/`, never at the frozen bundle, "D3-16: this is the repository's own top-level schema directory, never the frozen Wave 2D bundle a sibling module loads its two schemas from." If DEMO-1A's assessment package genuinely needs to nest an evidence record shaped like the Wave 2D contract, that is itself a decision for the contracts-first phase to make explicitly and record — not an incidental `$ref` target.

**If the new provenance envelope has the same 13/7/5-key shape an existing envelope already has:**
- Reuse the existing builder function rather than writing a new one. `provenance.build_provenance` (7-key, filesystem+git-shells-out form), `aa4_fixture_evidence_provider.build_contracts_provenance` (7-key, injected-arguments form) and `.build_governed_provenance` (5-key, narrower form for a single returned envelope) are three already-differentiated shapes for three already-differentiated purposes (D3-11 measured both directions: `repository_path_or_url` is required by one envelope and forbidden by the other). Pick the one matching what the new artifact actually needs; do not invent a fourth without first checking these three cover it.

**If the new capability needs to distinguish "absent" from "present but malformed":**
- Follow `aa4_fixture_evidence_provider._read_authorization_contract`'s key-combination classification (`authorization_present: False` + `parse_error: None` for absence vs. `authorization_present: True` + `authorization: None` + `parse_error: <exception type name>` for malformed) rather than raising and catching an exception type to distinguish the two. This is the repository's D-11 discipline: "a malformed value must not read as a valid one," applied by classifying, never by propagating.

**If a new impure module needs to hold filesystem, clock, or subprocess capability behind a pure decision module:**
- Expose it as a zero-argument-`__call__` `Protocol` seam, bound at `__init__` time, never as a function accepting a `Path`/config argument. `aa4_fixture_evidence_provider.py:206-211`'s docstring names the exact reason: a seam typed `(path: Path)` still passes the import-closure purity check while holding full filesystem capability, so the zero-argument contract — not the import allowlist alone — is what makes a purity claim about the consuming module literally true.

## Version Compatibility

| Package A | Compatible With | Notes |
|---|---|---|
| `jsonschema==4.26.0` | Python 3.12 (project's floor is `>=3.11`, `CLAUDE.md`'s stated stack is 3.12) | No compatibility concern; already running in this environment |
| `jsonschema==4.26.0` | `referencing>=0.28.4` (its own declared floor) | Installed `referencing==0.37.0` satisfies it; no direct pin needed in `pyproject.toml` — follow the existing transitive-import precedent, do not add one |
| `Draft202012Validator` | Draft 2020-12 `$schema` declarations only | Every schema DEMO-1A writes must declare `"$schema": "https://json-schema.org/draft/2020-12/schema"` (or omit it and rely on the validator class, matching the existing `schemas/*.schema.json` convention) to stay consistent with the nine schemas already validated this way |
| `jsonschema`'s optional `format` checking (`FormatChecker`, `rfc3339-validator`, etc.) | **Not installed** — confirmed live (`aa4_evidence_contract.py:36-42`'s docstring, cross-checked against the installed package list: no `rfc3339-validator`, `webcolors`, `fqdn`, etc. present) | Any new schema using `"format": "date-time"` will **not** get real format validation from `jsonschema` alone under this project's dependency set — this is inert today and must stay that way (D-01 forbids adding `rfc3339-validator` "or the project's zero-new-dependency discipline breaks). If a new timestamp field needs real well-formedness checking, follow `aa4_live_runtime.py:363-402`'s explicit-character-predicate pattern instead of assuming the schema's `format` keyword does anything |
| `git` (external binary) / `gh` (external CLI) | Neither is a Python package; both must already be on `PATH` for the existing test suite to pass (`demo0_git_reader.py`, `pilots/github_collectors.py`) | DEMO-1A adds no new binary dependency — it reuses both, and (for `gh`) does not invoke it live this milestone at all |

## Sources

- `src/hayes_verify/aa4_evidence_contract.py` (repository, read live) — the registry-based
  `jsonschema` + `referencing` validation pattern, the `$ref` vacuity trap, and the confirmed-inert
  `format` keyword
- `src/hayes_verify/aa4_fixture_evidence_provider.py` (repository, read live) — canonical digest
  idiom (`sha256(json.dumps(observation, sort_keys=True))`), fixture-as-Provider-seam pattern,
  zero-argument seam contract, absent-vs-malformed classification
- `src/hayes_verify/aa4_run_record_sink.py` (repository, read live) — the two-shape serializer
  split (`serialize_record` vs. digest input), exclusive-creation (`"x"` mode) write discipline,
  the project's own citation of `pilots/github_collectors.py:66,78` as "this repository's
  established determinism idiom"
- `src/hayes_verify/pilots/github_collectors.py` (repository, read live) — the `gh api` +
  `subprocess` + `json.loads(stdout)` pattern that is this project's *only* GitHub-platform access
  path, live or fixture
- `src/hayes_verify/demo0_git_reader.py`, `src/hayes_verify/stream_git_object_provider.py`,
  `src/hayes_verify/aa4_git_object_provider.py` (repository, read live) — three independently
  test-pinned verb-allowlist readers and the explicit "copy-and-scope, never widen" discipline
- `src/hayes_verify/demo0_authority_record.py:617-618` (repository, read live) — the simpler
  direct-validator pattern for schemas with no cross-file `$ref`
- `tests/test_stream_mutation_proof.py:20-24,235-236,404` (repository, read live) — the only
  existing precedent for building an ephemeral fixture git repository (`git init -q` under
  `tmp_path`, never a committed nested repo)
- `pyproject.toml` (repository, read live) — declared dependency pins, confirmed byte-unchanged
  per PROJECT.md § Context
- Live environment check, `./.venv/Scripts/python.exe -c "import importlib.metadata"` — installed
  versions of `jsonschema` (4.26.0), `referencing` (0.37.0), `PyYAML` (6.0.3), `pytest` (8.4.2),
  `ruff` (0.16.3), and `jsonschema`'s own declared `requires` (confidence: HIGH, directly measured)
- [PyPI/web search, jsonschema release history] — confirms 4.26.0 (2026-01-07) is current;
  confidence: MEDIUM (web search summary, not a primary changelog read, but consistent with the
  installed version being the newest satisfying the existing `<5` pin)
- [PyPI/web search, PyYAML release history] — confirms 6.0.3 is current; confidence: MEDIUM (same
  caveat)
- `CLAUDE.md` (repository, read live) — the mitigation-naming rule this research is scoped to
  satisfy for any future "no new dependency" threat-model row, and the environment invariants
  (interpreter binding, protected worktree) honored while conducting this research
- `.planning/PROJECT.md` § Constraints, § Key Decisions, § Context (repository, read live) — the
  "byte-unchanged since v2.1" dependency tradition, the pure/impure module split, and the eight
  existing AA4/portfolio/DEMO-0 modules this research draws every pattern from
- `.planning/v4.0-MILESTONE-START-RULINGS.md` (repository, read live) — the charter's exact
  wording for what DEMO-1A must build (target contract, supported-control profile, EMS
  classification, read-only acquisition with provenance, deterministic execution, the assessment
  package, one orchestration entry point) and its explicit fixtures-only bound

---
*Stack research for: DEMO-1A — External Repository Assessment MVP, Build & Certification (v4.0)*
*Researched: 2026-09-15*
