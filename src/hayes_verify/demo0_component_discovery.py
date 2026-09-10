"""DEMO-0 component discovery: declare each of spec § 4's 17 Hayes components by signature,
discover the current tree independently, and pin the two `==` -- never assume a component still
lives at a historical path (SC4, D15-15).

Six statuses, not SC4's three (`found` / `moved` / `absent`):
    - `found` -- the signature resolves, and the resolved path set equals the declared path set.
    - `moved` -- the signature resolves, but to a different path; both paths are recorded.
    - `folded-into-sibling` -- no standalone artifact exists, but the capability is discovered
      inside a named sibling component's own file (D15-16). Research already found this shape once
      in this tree (component 3, onboarding/applicability, folded into orchestration.py), so it is
      known to occur, not hypothetical.
    - `absent` -- the signature was searched for and matched nothing, and no sibling folding was
      found. `search_commands` always records what was searched, so an absence is never a claim
      that outruns its own evidence.
    - `unresolved` -- the *search itself* failed: an `OSError` walking a directory or reading a
      file, a `json.JSONDecodeError` reading a schema, or a `UnicodeDecodeError` reading a
      non-UTF-8 file. Never a bare `AssertionError` escaping an empty-search-space guard, either --
      every resolver reports `SEARCH_SPACE_EMPTY` explicitly instead of asserting, so this holds
      even with assertions stripped under `-O`. `_walk_files` raises on an unreadable directory
      anywhere beneath a search root instead of `rglob`'s own silent skip (GC-WR-03 leg 2,
      `test_an_unreadable_directory_makes_the_search_unresolved_not_absent`). A folded component
      whose sibling's own search comes back anything other than `found`, `moved` or `absent` --
      `unresolved` or `signature_ambiguous` -- is itself `unresolved`, naming the sibling and its
      status (GC-WR-03 leg 1,
      `test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved`). The
      Claude's-Discretion ruling in `15-CONTEXT.md` made executable: a read failure must never
      collapse into an `absent` finding, and must never crash the inventory build (WR-09).
    - `signature_ambiguous` -- a component declared `one`-cardinality resolved to two or more
      paths. `15-RESEARCH.md` Pitfall 1 names the exact failure this exists to prevent: a signature
      loose enough to match several files, with a discovery function silently picking the first it
      iterated, producing a `found` result that is actually wrong. Every matched path is recorded;
      none is ever picked as a default.

`DECLARED_COMPONENTS` is typed out by hand from spec § 4's verbatim list and from
`15-COMPONENT-INVENTORY.md` § 1's resolution record for components 2, 9, 12 and 16 -- never
generated from a first run of the discovery function below it. A pin that compared a derivation to
itself would prove nothing (`tests/test_portfolio_enforced_claim_gate.py`'s own words for the same
discipline). `tests/test_the_declared_table_is_not_derived_from_a_discovery_pass` is the structural
check enforcing that this module scope carries no discovery call above the declaration.

Every resolver is scoped to `src/hayes_verify/`, `schemas/`, `contracts/` and `generated/` -- never
the repository root, which would sweep the repository's own untracked, unrelated Wave 2D paths
(T-1-11). Every resolver that walks the tree checks its own enumerated search space is non-empty
before it may report a zero-match result, returning an explicit `SEARCH_SPACE_EMPTY`-prefixed
`search_error` rather than asserting, so "no candidate files exist" and "no candidate file
matched" are never silently the same answer.

`tests/test_demo0_component_discovery.py` names the gate for each control:
`::test_all_seventeen_declared_components_resolve_to_a_declared_status`,
`::test_the_component_discovery_pin_is_not_vacuous`,
`::test_a_one_cardinality_signature_matching_two_paths_is_ambiguous_not_first_match`,
`::test_a_failed_search_is_unresolved_and_never_absent`,
`::test_a_zero_match_search_records_what_it_searched_for`,
`::test_every_search_space_is_non_empty_before_a_zero_match_is_reported`,
`::test_the_declared_table_is_not_derived_from_a_discovery_pass`,
`::test_an_unreadable_symbol_file_is_unresolved_not_absent`,
`::test_a_non_utf8_file_is_unresolved_not_a_crash`,
`::test_an_unreadable_folded_sibling_is_unresolved_not_absent`,
`::test_an_empty_search_space_is_unresolved_even_without_assertions`,
`::test_a_folded_sibling_that_cannot_be_resolved_leaves_the_folded_component_unresolved`
(GC-WR-03 leg 1), `::test_an_unreadable_directory_makes_the_search_unresolved_not_absent`
(GC-WR-03 leg 2).
"""

from __future__ import annotations

import fnmatch
import json
import os
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Final

# ---------------------------------------------------------------------------------------------
# The six component statuses (SC4's three, plus D15-16 / Claude's-Discretion / Pitfall 1's three)
# ---------------------------------------------------------------------------------------------

FOUND: Final[str] = "found"
MOVED: Final[str] = "moved"
FOLDED_INTO_SIBLING: Final[str] = "folded-into-sibling"
ABSENT: Final[str] = "absent"
UNRESOLVED: Final[str] = "unresolved"
SIGNATURE_AMBIGUOUS: Final[str] = "signature_ambiguous"

# `search_error` prefix a resolver uses when its own enumerated search space (the files it would
# walk) is empty -- as opposed to a non-empty search space that simply matched nothing. Replaces
# the bare truthiness guards every resolver used to carry (an AssertionError-raising `if not
# files` shape): those guards are stripped under `-O`, and `discover_component` did not catch
# that exception when it fired (WR-09 / T-15-183). Every resolver below returns this explicit
# error, checked rather than raised.
SEARCH_SPACE_EMPTY: Final[str] = "SEARCH_SPACE_EMPTY"

COMPONENT_STATUSES: Final[tuple[str, ...]] = (
    FOUND,
    MOVED,
    FOLDED_INTO_SIBLING,
    ABSENT,
    UNRESOLVED,
    SIGNATURE_AMBIGUOUS,
)

SIGNATURE_KINDS: Final[frozenset[str]] = frozenset(
    {
        "module_symbol",
        "schema_id",
        "registry_key",
        "directory_shape",
        "file_content",
        "filename",
        "source_token",
    }
)

# The four directories every resolver walk is scoped to -- never the repository root, which would
# sweep the ~256 untracked Wave 2D paths this repository's own CLAUDE.md names (T-15-51).
_DEFAULT_SEARCH_ROOTS: Final[tuple[str, ...]] = (
    "src/hayes_verify",
    "schemas",
    "contracts",
    "generated",
)


@dataclass(frozen=True)
class Signature:
    """A small frozen structure carrying whatever the declared `signature_kind` needs. Every field
    defaults to `None`/`()` so each `ComponentDeclaration` only sets the handful its own kind uses.
    """

    # module_symbol
    defines_symbol: str | None = None
    module_stem: str | None = None
    entry_point_script: str | None = None
    imported_by: str | None = None
    broad_filename_glob: str | None = None
    content_tokens: tuple[str, ...] | None = None
    scoped_content_glob: str | None = None
    scoped_content_token: str | None = None

    # schema_id
    schema_id: str | None = None
    id_substrings: tuple[str, ...] | None = None
    schema_dirs: tuple[str, ...] | None = None

    # registry_key
    required_top_level_keys: tuple[str, ...] | None = None
    filename_stem: str | None = None
    registry_dirs: tuple[str, ...] | None = None

    # directory_shape
    directory: str | None = None
    min_sibling_modules: int | None = None

    # file_content
    content_key: str | None = None
    content_value: str | None = None
    content_dirs: tuple[str, ...] | None = None

    # filename
    filename_glob: str | None = None
    filename_dirs: tuple[str, ...] | None = None

    # source_token
    token: str | None = None
    token_dirs: tuple[str, ...] | None = None
    exclude_paths: tuple[str, ...] | None = None


@dataclass(frozen=True)
class ComponentDeclaration:
    spec_item: int
    spec_phrase: str
    signature_kind: str
    signature: Signature
    cardinality: str  # "one" or "set"
    declared_paths: tuple[str, ...]
    folded_into: int | None
    notes: str


# ---------------------------------------------------------------------------------------------
# DECLARED_COMPONENTS -- typed out by hand from spec § 4 and from 15-COMPONENT-INVENTORY.md § 1.
# "A pin that compared a derivation to itself would prove nothing" (this repository's own words,
# tests/test_portfolio_enforced_claim_gate.py:102-103). Never generate this table from a first run
# of discover_all_components below.
# ---------------------------------------------------------------------------------------------

DECLARED_COMPONENTS: Final[tuple[ComponentDeclaration, ...]] = (
    ComponentDeclaration(
        spec_item=1,
        spec_phrase="CLI",
        signature_kind="module_symbol",
        signature=Signature(entry_point_script="hayes-verify"),
        cardinality="one",
        declared_paths=("src/hayes_verify/cli.py",),
        folded_into=None,
        notes=(
            "Module named by pyproject.toml's [project.scripts] hayes-verify entry, "
            "confirmed to define main()."
        ),
    ),
    ComponentDeclaration(
        spec_item=2,
        spec_phrase="orchestration",
        signature_kind="module_symbol",
        signature=Signature(defines_symbol="run_evaluation", imported_by="src/hayes_verify/cli.py"),
        cardinality="one",
        declared_paths=("src/hayes_verify/orchestration.py",),
        folded_into=None,
        notes=(
            "A1 resolved: cli.py imports run_evaluation from orchestration.py. "
            "'imported by cli.py' is load-bearing -- without it the plain symbol search would not "
            "by itself distinguish this file from aa4_run_orchestration.py (spec item 10, its own "
            "separate entry) or pilots/orchestration.py, each of which defines a different "
            "top-level function of its own."
        ),
    ),
    ComponentDeclaration(
        spec_item=3,
        spec_phrase="onboarding/current-policy applicability",
        signature_kind="source_token",
        signature=Signature(
            token="applicability_state",
            token_dirs=("src/hayes_verify",),
            exclude_paths=(
                "src/hayes_verify/orchestration.py",
                "src/hayes_verify/pilots/orchestration.py",
            ),
        ),
        cardinality="one",
        declared_paths=(),
        folded_into=2,
        notes=(
            "No standalone onboarding module exists anywhere in the Hayes tree. The primary search "
            "excludes orchestration.py and pilots/orchestration.py (already known carriers of the "
            "token) so it reports zero matches on its own, letting the folded-into-sibling check "
            "against component 2's own discovered file decide the outcome."
        ),
    ),
    ComponentDeclaration(
        spec_item=4,
        spec_phrase="evaluator registry",
        signature_kind="module_symbol",
        signature=Signature(defines_symbol="EvaluatorRegistry"),
        cardinality="one",
        declared_paths=("src/hayes_verify/evaluator_registry.py",),
        folded_into=None,
        notes="Module also defines EvaluatorBinding; EvaluatorRegistry alone is unique here.",
    ),
    ComponentDeclaration(
        spec_item=5,
        spec_phrase="evaluator families",
        signature_kind="directory_shape",
        signature=Signature(directory="src/hayes_verify/evaluator_families", min_sibling_modules=2),
        cardinality="one",
        declared_paths=("src/hayes_verify/evaluator_families",),
        folded_into=None,
        notes="Package directory containing __init__.py plus two or more family modules.",
    ),
    ComponentDeclaration(
        spec_item=6,
        spec_phrase="generic collectors",
        signature_kind="module_symbol",
        signature=Signature(defines_symbol="collect_repository_evidence"),
        cardinality="one",
        declared_paths=("src/hayes_verify/collectors.py",),
        folded_into=None,
        notes="",
    ),
    ComponentDeclaration(
        spec_item=7,
        spec_phrase="AA4 real-evidence support",
        signature_kind="module_symbol",
        signature=Signature(module_stem="aa4_real_evidence"),
        cardinality="one",
        declared_paths=("src/hayes_verify/aa4_real_evidence.py",),
        folded_into=None,
        notes="One of the four spec items 7-10 AUTH-04's 'the AA4 modules' collapses (D15-14).",
    ),
    ComponentDeclaration(
        spec_item=8,
        spec_phrase="AA4 live runtime",
        signature_kind="module_symbol",
        signature=Signature(module_stem="aa4_live_runtime"),
        cardinality="one",
        declared_paths=("src/hayes_verify/aa4_live_runtime.py",),
        folded_into=None,
        notes="One of the four spec items 7-10 AUTH-04's 'the AA4 modules' collapses (D15-14).",
    ),
    ComponentDeclaration(
        spec_item=9,
        spec_phrase="AA4 live evaluator",
        signature_kind="module_symbol",
        signature=Signature(
            broad_filename_glob="*live_evaluat*",
            content_tokens=("live_evaluat",),
            scoped_content_glob="aa4_*.py",
            scoped_content_token="evaluator",
        ),
        cardinality="one",
        declared_paths=("src/hayes_verify/aa4_live_evaluator.py",),
        folded_into=None,
        notes=(
            "D15-16: three independent searches, none narrowed to the prior session's single "
            "filename guess -- a broad *live_evaluat* filename sweep of the whole src/hayes_verify "
            "tree, a content grep for 'live_evaluat' across every .py file there, and a content "
            "grep for the bare noun 'evaluator' scoped to every aa4_*.py module (including a full "
            "read of aa4_live_runtime.py, which carries no evaluator logic of its own). All three "
            "search this same live tree fresh at discovery time, not a cached prior finding."
        ),
    ),
    ComponentDeclaration(
        spec_item=10,
        spec_phrase="AA4 run orchestration",
        signature_kind="module_symbol",
        signature=Signature(module_stem="aa4_run_orchestration"),
        cardinality="one",
        declared_paths=("src/hayes_verify/aa4_run_orchestration.py",),
        folded_into=None,
        notes="One of the four spec items 7-10 AUTH-04's 'the AA4 modules' collapses (D15-14).",
    ),
    ComponentDeclaration(
        spec_item=11,
        spec_phrase="evidence/result schemas",
        signature_kind="schema_id",
        signature=Signature(
            id_substrings=("result", "evidence"),
            schema_dirs=("schemas", "contracts/schemas"),
        ),
        cardinality="set",
        declared_paths=(
            "contracts/schemas/wave2d_evaluation_result.schema.json",
            "contracts/schemas/wave2d_evidence_record.schema.json",
            "schemas/aa4_governed_result.schema.json",
        ),
        folded_into=None,
        notes=(
            "Measured at plan time (this task): every *.schema.json under schemas/ or "
            "contracts/schemas/ whose $id contains 'result' or 'evidence' -- three files, not the "
            "two the plan's own example list named 'among them'. The third, "
            "contracts/schemas/wave2d_evaluation_result.schema.json, is a tracked, clean file this "
            "repository's own Wave 2D work committed; it is in scope because it lives inside the "
            "committed contracts/schemas/ tree the signature is scoped to, not the untracked "
            "root-level Wave 2D scratch paths CLAUDE.md warns against sweeping."
        ),
    ),
    ComponentDeclaration(
        spec_item=12,
        spec_phrase="evaluation status vocabulary",
        signature_kind="registry_key",
        signature=Signature(
            required_top_level_keys=("result_states", "evaluation_states"),
            registry_dirs=("contracts", "schemas", "generated"),
        ),
        cardinality="one",
        declared_paths=("contracts/registry/evaluation_status_vocabulary.json",),
        folded_into=None,
        notes=(
            "A3 resolved: the declared registry-key signature run across contracts/, schemas/ and "
            "generated/ matches exactly this one file. Research's own narrow grep searched only "
            "src/hayes_verify/*.py and therefore could not have found a contracts/-resident file "
            "-- a search-scope gap, not an absence."
        ),
    ),
    ComponentDeclaration(
        spec_item=13,
        spec_phrase="consumer manifest",
        signature_kind="registry_key",
        signature=Signature(filename_stem="consumer_manifest", registry_dirs=("contracts",)),
        cardinality="one",
        declared_paths=("contracts/consumer_manifest.json",),
        folded_into=None,
        notes="",
    ),
    ComponentDeclaration(
        spec_item=14,
        spec_phrase="published AA4 authorities",
        signature_kind="file_content",
        signature=Signature(
            content_key="record_kind",
            content_value="AUTHORIZATION_OF_RECORD",
            content_dirs=("schemas", "contracts", "generated"),
        ),
        cardinality="set",
        declared_paths=("schemas/aa4_one_run_authorization.json",),
        folded_into=None,
        notes=(
            "The only tracked instance carrying record_kind == AUTHORIZATION_OF_RECORD "
            "(AA4-BLUTO-ONE-RUN-002, expired unused)."
        ),
    ),
    ComponentDeclaration(
        spec_item=15,
        spec_phrase="AA4 authority candidates",
        signature_kind="filename",
        signature=Signature(filename_glob="*.candidate.json", filename_dirs=("generated",)),
        cardinality="set",
        declared_paths=(
            "generated/aa4/d2-reviewer-authority-preparation/"
            + "ems_aa4_release_approver_authority_1.0.0.candidate.json",
        ),
        folded_into=None,
        notes="",
    ),
    ComponentDeclaration(
        spec_item=16,
        spec_phrase="readiness certifications",
        signature_kind="schema_id",
        signature=Signature(
            schema_id=(
                "https://hayes-verify.local/schemas/portfolio_certification_outcome.schema.json"
            ),
            schema_dirs=("schemas", "contracts/schemas"),
        ),
        cardinality="one",
        declared_paths=("schemas/portfolio_certification_outcome.schema.json",),
        folded_into=None,
        notes=(
            "A2 resolved as a recorded judgement, not a measurement: the outcome schema is the "
            "referent, over three rejected candidates (the gate module, the written declaration, "
            "and the many per-control instance files) -- see 15-COMPONENT-INVENTORY.md § 1."
        ),
    ),
    ComponentDeclaration(
        spec_item=17,
        spec_phrase="one-run execution authorization model",
        signature_kind="schema_id",
        signature=Signature(
            schema_id="https://hayes-verify.local/schemas/aa4_one_run_authorization.schema.json",
            schema_dirs=("schemas", "contracts/schemas"),
        ),
        cardinality="one",
        declared_paths=("schemas/aa4_one_run_authorization.schema.json",),
        folded_into=None,
        notes="Readers: aa4_fixture_evidence_provider.py, stream_adapter_aa4.py (grep-confirmed).",
    ),
)

assert len(DECLARED_COMPONENTS) == 17, (
    f"DECLARED_COMPONENTS lost or gained an entry -- found {len(DECLARED_COMPONENTS)}, "
    "expected exactly 17 (spec § 4's own count); a table that silently lost an entry must fail "
    "loudly, not report 16 clean results"
)
assert tuple(d.spec_item for d in DECLARED_COMPONENTS) == tuple(range(1, 18)), (
    "DECLARED_COMPONENTS' spec_item values are not exactly 1..17 in order"
)


def _declaration_by_spec_item(spec_item: int) -> ComponentDeclaration:
    for declaration in DECLARED_COMPONENTS:
        if declaration.spec_item == spec_item:
            return declaration
    raise KeyError(f"no declared component for spec_item {spec_item}")


def _relpath(path: Path, repository_root: Path) -> str:
    return str(path.relative_to(repository_root)).replace("\\", "/")


def _dotted_module(path: Path, repository_root: Path) -> str:
    rel = path.relative_to(repository_root / "src")
    return ".".join(rel.with_suffix("").parts)


def _defines_symbol(path: Path, symbol: str) -> bool:
    """Whether `path` defines `symbol` at module scope. A read failure (`OSError`, e.g. an
    unreadable file, or `UnicodeDecodeError`, e.g. a non-UTF-8 file) is deliberately NOT caught
    here -- it propagates to the caller, which propagates in turn to `discover_component`'s own
    `except (OSError, ValueError)` handler, so the search reports `unresolved` rather than
    silently reading as "does not define" and collapsing the whole component into `absent`
    (WR-09 / T-15-181)."""
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(rf"^(def|class)\s+{re.escape(symbol)}\b", re.MULTILINE)
    return pattern.search(text) is not None


def _parse_script_entry(pyproject_text: str, script_name: str) -> tuple[str, str] | None:
    """Extract `(module_dotted, symbol)` for `script_name` under `[project.scripts]`. A small
    hand-written parser, not a TOML library, since this module's only use of pyproject.toml is
    this one well-known `name = "module:symbol"` line shape."""
    in_scripts_section = False
    for line in pyproject_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("["):
            in_scripts_section = stripped == "[project.scripts]"
            continue
        if not in_scripts_section or "=" not in stripped:
            continue
        key, _, value = stripped.partition("=")
        if key.strip() != script_name:
            continue
        value = value.strip().strip('"').strip("'")
        if ":" not in value:
            return None
        module_dotted, _, symbol = value.partition(":")
        return module_dotted.strip(), symbol.strip()
    return None


_SELF_PATH: Final[Path] = Path(__file__).resolve()


def _reraise_walk_error(exc: OSError) -> None:
    """`os.walk`'s `onerror` callback: propagate rather than silently skip. `pathlib.rglob` on
    this platform swallows a `PermissionError` walking an unreadable subdirectory instead of
    raising it -- measured live for component 15 (`gc_probe_a.py`'s WR-09 residual probe,
    GC-WR-03 leg 2): the directory was silently skipped, and the component whose only candidate
    lived inside it read `absent` with `search_error: None`. `os.walk` calls this callback
    instead of continuing past the failed directory, so the failure reaches
    `discover_component`'s own `except (OSError, ValueError)` handler and reports `unresolved`,
    never a silently narrowed `absent`."""
    raise exc


def _walk_files(base: Path) -> tuple[Path, ...]:
    """Every file under `base`, walked via `os.walk(base, onerror=_reraise_walk_error,
    followlinks=False)` so an unreadable subdirectory anywhere beneath `base` raises rather than
    is silently skipped -- the behaviour `pathlib.rglob` does not provide on this platform
    (GC-WR-03 leg 2). `followlinks=False` matches `rglob`'s own default of not following
    symlinked directories. Returns every file path, sorted; callers filter and pattern-match the
    result themselves, exactly as they did against `rglob`'s own output."""
    if not base.is_dir():
        return ()
    files: list[Path] = []
    for dirpath, _dirnames, filenames in os.walk(
        base, onerror=_reraise_walk_error, followlinks=False
    ):
        files.extend(Path(dirpath) / name for name in filenames)
    return tuple(sorted(files))


def _python_files(base: Path) -> tuple[Path, ...]:
    """Every `.py` file under `base`, excluding `__pycache__` and this module's own file.

    Self-exclusion is required, not cosmetic: this module's own source text necessarily contains
    the literal signature tokens it declares (e.g. the string `"live_evaluat"` appears in
    component 9's `content_tokens` tuple and in this file's own docstrings describing it), so a
    content-token search that swept this file too would match itself and misreport a genuinely
    absent component as `moved`. Measured live during Task 2: without this exclusion, component 9
    resolved `moved` to `src/hayes_verify/demo0_component_discovery.py`.
    """
    return tuple(
        sorted(
            p
            for p in _walk_files(base)
            if fnmatch.fnmatch(p.name, "*.py")
            and "__pycache__" not in p.parts
            and p.resolve() != _SELF_PATH
        )
    )


# ---------------------------------------------------------------------------------------------
# Per-signature-kind resolvers. Each returns
# `(paths: tuple[str, ...], search_error: str | None, search_commands: tuple[str, ...])`.
# ---------------------------------------------------------------------------------------------


def _resolve_module_symbol(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    base = repository_root / "src" / "hayes_verify"
    files = _python_files(base)
    commands: tuple[str, ...] = ("walk src/hayes_verify/**/*.py",)
    if not files:
        return (
            (),
            f"{SEARCH_SPACE_EMPTY}: module-symbol search space empty under src/hayes_verify",
            commands,
        )

    if signature.entry_point_script is not None:
        pyproject = repository_root / "pyproject.toml"
        commands += (f"read pyproject.toml [project.scripts] {signature.entry_point_script}",)
        try:
            text = pyproject.read_text(encoding="utf-8")
        except (OSError, ValueError) as exc:
            return (), f"{type(exc).__name__}: {exc} reading pyproject.toml", commands
        target = _parse_script_entry(text, signature.entry_point_script)
        if target is None:
            return (), None, commands
        module_dotted, symbol = target
        candidate = repository_root / "src" / Path(*module_dotted.split(".")).with_suffix(".py")
        commands += (f"confirm {module_dotted}.py defines def {symbol}(",)
        if candidate.is_file() and _defines_symbol(candidate, symbol):
            return (_relpath(candidate, repository_root),), None, commands
        return (), None, commands

    if signature.module_stem is not None:
        commands += (f"match filename stem == {signature.module_stem!r}",)
        matches = [p for p in files if p.stem == signature.module_stem]
        return (
            tuple(sorted(_relpath(p, repository_root) for p in matches)),
            None,
            commands,
        )

    if signature.broad_filename_glob is not None:
        commands += (f"glob src/hayes_verify/**/{signature.broad_filename_glob}",)
        glob_matches = {p for p in files if p.match(signature.broad_filename_glob)}
        content_matches: set[Path] = set()
        for token in signature.content_tokens or ():
            commands += (f"grep -r {token!r} src/hayes_verify/**/*.py",)
            for p in files:
                try:
                    text = p.read_text(encoding="utf-8")
                except (OSError, ValueError) as exc:
                    return (), f"{type(exc).__name__}: {exc} while reading {p}", commands
                if token in text:
                    content_matches.add(p)
        scoped_matches: set[Path] = set()
        if signature.scoped_content_glob is not None and signature.scoped_content_token is not None:
            scoped_files = [p for p in files if p.match(signature.scoped_content_glob)]
            commands += (
                f"grep {signature.scoped_content_token!r} within "
                + f"src/hayes_verify/{signature.scoped_content_glob}",
            )
            for p in scoped_files:
                try:
                    text = p.read_text(encoding="utf-8")
                except (OSError, ValueError) as exc:
                    return (), f"{type(exc).__name__}: {exc} while reading {p}", commands
                if signature.scoped_content_token in text:
                    scoped_matches.add(p)
        combined = sorted(glob_matches | content_matches | scoped_matches)
        return (
            tuple(_relpath(p, repository_root) for p in combined),
            None,
            commands,
        )

    assert signature.defines_symbol is not None, "module_symbol signature needs defines_symbol"
    _sym = signature.defines_symbol
    commands += (f"grep top-level 'def {_sym}(' or 'class {_sym}'",)
    matches = [p for p in files if _defines_symbol(p, signature.defines_symbol)]
    if signature.imported_by is not None:
        importer = repository_root / signature.imported_by
        commands += (f"filter to modules imported by {signature.imported_by}",)
        try:
            importer_text = importer.read_text(encoding="utf-8")
        except (OSError, ValueError) as exc:
            return (), f"{type(exc).__name__}: {exc} reading {signature.imported_by}", commands
        filtered = []
        for p in matches:
            dotted = _dotted_module(p, repository_root)
            if f"from {dotted} import {signature.defines_symbol}" in importer_text:
                filtered.append(p)
        matches = filtered
    return (
        tuple(sorted(_relpath(p, repository_root) for p in matches)),
        None,
        commands,
    )


def _resolve_schema_id(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    dirs = signature.schema_dirs or ("schemas", "contracts/schemas")
    files: list[Path] = []
    for d in dirs:
        base = repository_root / d
        files.extend(p for p in _walk_files(base) if fnmatch.fnmatch(p.name, "*.schema.json"))
    commands = tuple(f'walk {d}/**/*.schema.json for "$id"' for d in dirs)
    if not files:
        return (), f"{SEARCH_SPACE_EMPTY}: schema-id search space empty under {dirs}", commands
    matches: list[Path] = []
    for p in files:
        try:
            parsed = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            # ValueError covers both json.JSONDecodeError (malformed JSON) and
            # UnicodeDecodeError (a non-UTF-8 file) -- both are "the search itself failed", never
            # a zero-match result (WR-09 / T-15-182).
            return (), f"{type(exc).__name__}: {exc} while reading {p}", commands
        schema_id = parsed.get("$id") if isinstance(parsed, dict) else None
        if not isinstance(schema_id, str):
            continue
        if _schema_id_matches(schema_id, signature):
            matches.append(p)
    return tuple(sorted(_relpath(p, repository_root) for p in matches)), None, commands


def _schema_id_matches(schema_id: str, signature: Signature) -> bool:
    if signature.schema_id is not None:
        return schema_id == signature.schema_id
    if signature.id_substrings is not None:
        return any(substring in schema_id for substring in signature.id_substrings)
    return False


def _resolve_registry_key(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    dirs = signature.registry_dirs or _DEFAULT_SEARCH_ROOTS
    files: list[Path] = []
    for d in dirs:
        base = repository_root / d
        files.extend(p for p in _walk_files(base) if fnmatch.fnmatch(p.name, "*.json"))
    if not files:
        commands = tuple(f"walk {d}/**/*.json" for d in dirs)
        return (), f"{SEARCH_SPACE_EMPTY}: registry-key search space empty under {dirs}", commands
    if signature.filename_stem is not None:
        stem = signature.filename_stem
        commands = tuple(f"walk {d}/**/*.json matching stem == {stem!r}" for d in dirs)
        matches = [p for p in files if p.stem == stem]
        return tuple(sorted(_relpath(p, repository_root) for p in matches)), None, commands

    keys = signature.required_top_level_keys or ()
    commands = tuple(f"walk {d}/**/*.json for top-level keys {keys!r}" for d in dirs)
    matches = []
    for p in files:
        try:
            parsed = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            return (), f"{type(exc).__name__}: {exc} while reading {p}", commands
        if isinstance(parsed, dict) and all(k in parsed for k in keys):
            matches.append(p)
    return tuple(sorted(_relpath(p, repository_root) for p in matches)), None, commands


def _resolve_directory_shape(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    assert signature.directory is not None, "directory_shape signature needs directory"
    base = repository_root / signature.directory
    commands = (f"list {signature.directory}/*.py",)
    if not base.is_dir():
        return (), None, commands
    files = tuple(sorted(base.glob("*.py")))
    if not files:
        error = f"{SEARCH_SPACE_EMPTY}: directory-shape search space empty under " + str(
            signature.directory
        )
        return (), error, commands
    siblings = [p for p in files if p.name != "__init__.py"]
    if len(siblings) >= (signature.min_sibling_modules or 1):
        return (_relpath(base, repository_root),), None, commands
    return (), None, commands


def _resolve_file_content(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    dirs = signature.content_dirs or _DEFAULT_SEARCH_ROOTS
    files: list[Path] = []
    for d in dirs:
        base = repository_root / d
        files.extend(p for p in _walk_files(base) if fnmatch.fnmatch(p.name, "*.json"))
    key, value = signature.content_key, signature.content_value
    commands = tuple(f"walk {d}/**/*.json for {key} == {value!r}" for d in dirs)
    if not files:
        return (), f"{SEARCH_SPACE_EMPTY}: file-content search space empty under {dirs}", commands
    matches: list[Path] = []
    for p in files:
        try:
            parsed = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            return (), f"{type(exc).__name__}: {exc} while reading {p}", commands
        if isinstance(parsed, dict) and parsed.get(key) == value:
            matches.append(p)
    return tuple(sorted(_relpath(p, repository_root) for p in matches)), None, commands


def _resolve_filename(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    assert signature.filename_glob is not None, "filename signature needs filename_glob"
    dirs = signature.filename_dirs or _DEFAULT_SEARCH_ROOTS
    all_files: list[Path] = []
    for d in dirs:
        all_files.extend(_walk_files(repository_root / d))
    commands = tuple(f"walk {d}/** matching glob {signature.filename_glob!r}" for d in dirs)
    if not all_files:
        return (), f"{SEARCH_SPACE_EMPTY}: filename search space empty under {dirs}", commands
    # Every DECLARED_COMPONENTS filename_glob is a bare basename pattern -- grepped at plan time
    # (GC-WR-03 Task 2 Step C): "*.candidate.json" (component 15) is the only production value,
    # and it contains no path separator (the test file's own two synthetic filename_glob values,
    # "*.schema.json" and "*.this-extension-matches-nothing-anywhere", are separator-free too).
    # `fnmatch.fnmatch(p.name, pattern)` is therefore sufficient and is case-normalising on this
    # platform, matching pathlib's own Windows `rglob` behaviour it replaces. A future
    # filename_glob containing a path separator would need `PurePath.match` against the relative
    # path instead -- deliberately not added speculatively, since nothing declared today needs it.
    matches = [p for p in all_files if fnmatch.fnmatch(p.name, signature.filename_glob)]
    return tuple(sorted(_relpath(p, repository_root) for p in matches)), None, commands


def _resolve_source_token(
    signature: Signature, repository_root: Path
) -> tuple[tuple[str, ...], str | None, tuple[str, ...]]:
    assert signature.token is not None, "source_token signature needs token"
    dirs = signature.token_dirs or ("src/hayes_verify",)
    files: list[Path] = []
    for d in dirs:
        files.extend(_python_files(repository_root / d))
    commands = tuple(f"grep -r {signature.token!r} {d}/**/*.py" for d in dirs)
    if not files:
        return (), f"{SEARCH_SPACE_EMPTY}: source-token search space empty under {dirs}", commands
    exclude = set(signature.exclude_paths or ())
    matches: list[str] = []
    for p in files:
        rel = _relpath(p, repository_root)
        if rel in exclude:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (OSError, ValueError) as exc:
            return (), f"{type(exc).__name__}: {exc} while reading {p}", commands
        if signature.token in text:
            matches.append(rel)
    return tuple(sorted(matches)), None, commands


_ResolverResult = tuple[tuple[str, ...], str | None, tuple[str, ...]]
_Resolver = Callable[[Signature, Path], _ResolverResult]

_RESOLVERS: Final[dict[str, _Resolver]] = {
    "module_symbol": _resolve_module_symbol,
    "schema_id": _resolve_schema_id,
    "registry_key": _resolve_registry_key,
    "directory_shape": _resolve_directory_shape,
    "file_content": _resolve_file_content,
    "filename": _resolve_filename,
    "source_token": _resolve_source_token,
}


def discover_component(declaration: ComponentDeclaration, *, repository_root: Path) -> dict:
    """Resolve one declaration independently against the real tree (or a caller-supplied
    `repository_root`, which is how the test file drives this against synthetic trees)."""
    resolver = _RESOLVERS[declaration.signature_kind]
    try:
        paths, search_error, search_commands = resolver(declaration.signature, repository_root)
    except (OSError, ValueError) as exc:
        # A resolver that raises rather than returning a handled error tuple is the same "the
        # search itself failed" condition its internal try/except blocks already convert --
        # caught here too so a monkeypatched or future resolver can never bypass the
        # never-collapse-into-absent rule by raising instead of returning. `ValueError` covers
        # both `json.JSONDecodeError` (malformed JSON) and `UnicodeDecodeError` (a non-UTF-8
        # file) -- both are subclasses of `ValueError` (WR-09 / T-15-182).
        paths, search_error, search_commands = (), f"{type(exc).__name__}: {exc}", ()

    result: dict = {
        "spec_item": declaration.spec_item,
        "spec_phrase": declaration.spec_phrase,
        "status": None,
        "declared_paths": declaration.declared_paths,
        "discovered_paths": paths,
        "search_error": search_error,
        "search_commands": search_commands,
    }

    if search_error is not None:
        result["status"] = UNRESOLVED
        return result

    if declaration.cardinality == "one" and len(paths) >= 2:
        result["status"] = SIGNATURE_AMBIGUOUS
        return result

    if not paths:
        if declaration.folded_into is not None:
            sibling = _declaration_by_spec_item(declaration.folded_into)
            sibling_result = discover_component(sibling, repository_root=repository_root)
            if sibling_result["status"] not in (FOUND, MOVED, ABSENT):
                # The sibling's own search itself failed or came back ambiguous -- GC-WR-03 leg
                # 1. A folded component must never read `absent` on the strength of a sibling
                # result that is not itself settled; fail closed, naming the sibling and its
                # status, rather than falling through to the ABSENT branch below (D15-11).
                result["status"] = UNRESOLVED
                result["search_error"] = (
                    f"folded-into sibling spec item {sibling.spec_item} is "
                    f"{sibling_result['status']}: {sibling_result['search_error']}"
                )
                return result
            if sibling_result["status"] in (FOUND, MOVED) and sibling_result["discovered_paths"]:
                token = declaration.signature.token
                carries_token = False
                if token is not None:
                    for rel in sibling_result["discovered_paths"]:
                        try:
                            text = (repository_root / rel).read_text(encoding="utf-8")
                        except (OSError, ValueError) as exc:
                            # A read failure on the folded-sibling candidate is the same "the
                            # search itself failed" condition as any other resolver read -- it
                            # must report `unresolved`, never silently `continue` past it into an
                            # `absent` finding for the folded component (WR-09 / T-15-181).
                            result["status"] = UNRESOLVED
                            result["search_error"] = (
                                f"{type(exc).__name__}: {exc} while reading folded-sibling "
                                f"candidate {rel}"
                            )
                            return result
                        if token in text:
                            carries_token = True
                            break
                if carries_token:
                    result["status"] = FOLDED_INTO_SIBLING
                    result["discovered_paths"] = sibling_result["discovered_paths"]
                    return result
            # A genuinely ABSENT sibling still leaves the folded component ABSENT -- there is
            # nothing to fold into.
        result["status"] = ABSENT
        return result

    if sorted(paths) == sorted(declaration.declared_paths):
        result["status"] = FOUND
        return result

    result["status"] = MOVED
    return result


def component_discovery_drift(
    discovered: dict[str, str], expected: dict[str, str]
) -> tuple[frozenset[str], frozenset[str], dict[str, tuple[str, str]]]:
    """`(missing, unexpected, moved)` -- `expected - discovered`, `discovered - expected`, and every
    name present in both with a differing path, mapped to `(declared, discovered)`. Factored out of
    the filesystem-touching functions above, exactly as `_discovery_drift` is in
    `tests/test_portfolio_enforced_claim_gate.py`, so the non-vacuity legs can drive it against
    synthetic sets without touching the filesystem at all."""
    declared_names = frozenset(expected)
    discovered_names = frozenset(discovered)
    missing = declared_names - discovered_names
    unexpected = discovered_names - declared_names
    moved = {
        name: (expected[name], discovered[name])
        for name in declared_names & discovered_names
        if expected[name] != discovered[name]
    }
    return missing, unexpected, moved


def discover_all_components(*, repository_root: Path) -> dict:
    """Run all 17 declared components' discoveries and summarize the result."""
    assert len(DECLARED_COMPONENTS) == 17, (
        f"DECLARED_COMPONENTS lost or gained an entry -- found {len(DECLARED_COMPONENTS)}"
    )
    results = tuple(
        discover_component(declaration, repository_root=repository_root)
        for declaration in sorted(DECLARED_COMPONENTS, key=lambda d: d.spec_item)
    )
    status_counts: dict[str, int] = {}
    for result in results:
        status_counts[result["status"]] = status_counts.get(result["status"], 0) + 1
    unresolved_components = tuple(r["spec_item"] for r in results if r["status"] == UNRESOLVED)
    ambiguous_components = tuple(
        r["spec_item"] for r in results if r["status"] == SIGNATURE_AMBIGUOUS
    )
    return {
        "components": results,
        "status_counts": status_counts,
        "unresolved_components": unresolved_components,
        "ambiguous_components": ambiguous_components,
    }
