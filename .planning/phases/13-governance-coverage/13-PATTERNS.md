# Phase 13: Governance Coverage - Pattern Map

**Mapped:** 2026-09-07
**Files analyzed:** 2 new test files, 3 new documents, 2 plan-edit targets, 24 SUMMARY frontmatter
edit targets (sampled 5 representative states)
**Analogs found:** 7 / 7 (every named surface has a concrete, already-shipped analog; none required
a codebase search — RESEARCH.md § "GOV-01's resolver gate", § "GOV-04 — the CERT-03 re-put" and
§ "Cross-cutting constraints" already name every symbol this document excerpts)

**Governing discipline, stated once:** every pattern below is a **copy-and-scope**, never a widen.
Each section names the exact constant/tuple/path the analog pins, states what the Phase 13 copy
must define as its *own*, separate constant, and states explicitly that the original is touched by
nothing this phase does. Where a `git diff --quiet` command exists to prove non-widening, it is
named.

---

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/test_governance_coverage_phase_seven_security.py` | test (AST citation-resolver gate) | batch/transform (static analysis over planning-doc text) | `tests/test_portfolio_envelope_boundary_agreement.py` (plan `10-08`'s resolver + plan `10-10`'s citation gates) | exact — same role, same data flow, same non-vacuity shape |
| `tests/test_governance_coverage_certification_recommendation.py` | test (copy-and-scope four-state classifier + marker/attribution gates) | batch/transform (static analysis over planning-doc text) | `tests/test_portfolio_certification_record.py` | exact — explicitly named as the copy-and-scope source by D13-15 |
| `.planning/phases/07-stream-evidence-readers/07-SECURITY.md` | config/governance-record (produced by `/gsd:secure-phase`, not hand-authored) | batch (one-shot document) | `09-SECURITY.md` (condensed shape) and `08-SECURITY.md` (one-row shape) | exact — both are named alternatives; auditor's discretion per 13-CONTEXT.md |
| `.planning/phases/13-governance-coverage/13-COVERAGE-RECORD.md` | config/governance-record (standalone disclosure) | batch (one-shot document) | `10-BOUNDARY-DECISIONS.md` §6 and `11-CONTROL-DECISIONS.md` | exact — both are named the standalone-disclosure-record precedent |
| `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md` | config/governance-record (non-binding recommendation) | batch (one-shot document) | `09-CERTIFICATION-RECOMMENDATION.md` | exact — named the document being superseded-by-citation, never edited |
| `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-05-PLAN.md` (edit) | config (acceptance-criteria text edit) | transform (in-place text correction) | itself, pre-edit — a two-character-class diff | exact — same file, D13-05/D13-06 govern the diff shape |
| `.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-07-PLAN.md` (edit) | config (acceptance-criteria text edit) | transform (in-place text correction) | itself, pre-edit | exact |
| 24× `.planning/phases/{07,08,09}-*/*-SUMMARY.md` (frontmatter edit) | config (YAML frontmatter field fill) | transform (per-file, evidence-gated) | three states already on disk: `08-03-SUMMARY.md` (absent), `07-04-SUMMARY.md` (present, `[]`), `07-02-SUMMARY.md` (non-empty) — plus `08-06`/`08-07` (third key `provides_requirements`) | exact — the three target states already exist in the tree as their own analogs |

---

## Pattern Assignments

### `tests/test_governance_coverage_phase_seven_security.py` (test, batch/transform)

**Analog:** `tests/test_portfolio_envelope_boundary_agreement.py` — plan `10-08`'s cross-file
citation resolver (`_test_module_stems`, `_cited_test_names`, `_collected_test_function_names`,
`test_the_envelope_boundary_decision_record_cites_only_tests_that_exist`) and plan `10-10`'s AST
citation gates (`_line_citation_pattern`, `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`,
`_module_level_names`, `_MODULE_SYMBOL_CITATION_PATTERN`,
`test_the_envelope_boundary_cited_module_symbols_all_resolve`).

**Resolution mechanism — AST over source text, never `pytest --collect-only`.** RESEARCH.md is
explicit that this is the deliberate, correct choice (no subprocess, no `.pytest-temp` contention).
Copy this shape verbatim; do not reach for `--collect-only`.

**How the file set is declared** (`tests/test_portfolio_envelope_boundary_agreement.py:2383-2390`):
```python
_CITATION_SOURCE_FILES: Final[tuple[Path, ...]] = (
    Path(__file__).resolve(),
    _PHASE_9_GATE_TEST_FILE,
)
# Why exactly these two: the decision record's 12 measured citations (this plan's own
# <measured_facts> block) resolve entirely within them -- 9 in this file, 3 in
# `_PHASE_9_GATE_TEST_FILE`. A third file would be added the day a citation needs it, not
# pre-emptively; this tuple is the single place that day's edit would touch.
```
**Phase 13 scoping:** define an independent module-level tuple (a fresh name — do **not** append
to `_CITATION_SOURCE_FILES`) enumerating the *test files* Phase 7's mitigation cells actually cite
(the resolver's target set is real `tests/*.py` files across the whole tree, since Phase 7's
citations are mostly `tests/test_stream_*.py` / `tests/test_aa4_*.py` files, not this new test file
itself — the resolver only needs to *collect from* whichever files a citation names, so this may be
better derived than enumerated; see "Derive, never enumerate", D10-01/D11-02, in Established
Patterns). **Tempting widen to resist:** appending Phase 7 files onto `_CITATION_SOURCE_FILES`
itself. Do not touch that tuple; `git diff --quiet -- tests/test_portfolio_envelope_boundary_agreement.py`
must exit 0 after this phase.

**Module stem derivation** (`:2393-2403`) — copy exactly, deriving from the tree, never
hand-listing exclusions:
```python
def _test_module_stems() -> frozenset[str]:
    """Every real `tests/test_*.py` module stem, derived from the tree rather than hand-written
    -- the "derive from a glob, assert it non-empty" discipline `_portfolio_module_files()`
    already uses. A bare module name mentioned in the decision record's prose (e.g. this test
    file's own stem, named as the file containing the gate itself) must not be mistaken for a
    cited test function."""
    stems = frozenset(
        p.stem for p in _ENVELOPE_BOUNDARY_REPO_ROOT.joinpath("tests").glob("test_*.py")
    )
    assert stems, "test module stem derivation found nothing -- vacuous derivation"
    return stems
```
This is the exact answer to RESEARCH.md's citation-form 6 (`test_aa4_*`, `test_stream_*` glob
mentions in Phase 7 prose): subtract derived stems, never hand-list the two glob patterns.

**Citation extraction — the stem-aware `\btest_[a-z0-9_]+` extractor** (`:2406-2412`):
```python
def _cited_test_names(document_text: str, module_stems: frozenset[str]) -> frozenset[str]:
    """Every `test_[a-z0-9_]+` identifier named in `document_text`, regardless of how many times
    a given name repeats, minus `module_stems` -- so a bare module filename mentioned in prose is
    not mistaken for a cited test function. `module_stems` is always derived from the real
    `tests/` directory (`_test_module_stems()`), never hand-written."""
    raw = frozenset(re.findall(r"\btest_[a-z0-9_]+", document_text))
    return raw - module_stems
```
**Phase 7-specific wrinkle this extractor does not yet handle**, named in RESEARCH.md citation
forms 2 and 4 and required by D13-04: the `` `::test_name` `` bare-continuation form (a second
citation in the same cell implicitly resolving against the file just named) and shell-command
citations containing `test_*` substrings that must be *classified as commands*, not resolved as
test citations. The executor must extend this shape with per-cell, stem-tracking logic — the
existing extractor is the base to build on, not to paste unmodified.

**AST collector** (`:2415-2426`):
```python
def _collected_test_function_names(source_text: str) -> frozenset[str]:
    """Every top-level `def test_...`/`async def test_...` name in `source_text`, found by
    parsing the AST rather than by grepping for the substring `def test_` -- which would also
    match a `test_` name mentioned inside a string literal or a comment."""
    tree = ast.parse(source_text)
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name.startswith(
            "test_"
        ):
            names.add(node.name)
    return frozenset(names)
```
Copy verbatim — no Phase 7-specific change needed here; the collector operates on whatever file
text it is given.

**The gate itself, and the four-leg mandatory non-vacuity control** (`:2429-2551`, abbreviated —
read the full block at that range before writing the Phase 13 copy). The four legs, reproduced
verbatim in shape per RESEARCH.md's instruction:

1. Invented, prefixed name → must be extracted and reported unresolved.
2. Real, shipped name → must not be reported unresolved.
3. Invented, *unprefixed* name → must also be reported unresolved (proves the widened `\btest_`
   regex, not a narrower prefixed-only one, is doing the extracting).
4. A document naming both a real cross-file function and the module stem it lives in → cited set
   contains the function, excludes the stem.

```python
# Non-vacuity leg 1 (from :2509-2519)
invented_name = "test_the_envelope_boundary_this_name_was_never_shipped_anywhere"
synthetic_offender = f"this synthetic record cites `{invented_name}` as its enforcing check."
offender_cited = _cited_test_names(synthetic_offender, stems)
assert offender_cited == frozenset({invented_name}), offender_cited
offender_unresolved = offender_cited - collected
assert offender_unresolved == frozenset({invented_name}), (
    "non-vacuity control failed: an invented citation was not reported as unresolved -- the "
    f"detector cannot fire (got {offender_unresolved})"
)
```
The Phase 13 copy's non-vacuity control must substitute Phase 7's own citation-source-file set for
`_CITATION_SOURCE_FILES` and use Phase-7-shaped invented names (e.g.
`test_this_name_was_never_shipped_in_phase_seven`), per RESEARCH.md's explicit instruction.

**D13-04's three-way classification — no analog exists for this half; it is new logic.** The
resolver above only proves test-name resolution. D13-04 additionally requires classifying every row
into exactly one of: resolvable test / named shell command / `accept` disposition — and failing
closed (a Finding) on anything that is none of the three. There is no existing three-way classifier
to copy; RESEARCH.md's § "Concerns for the planner" C-2 flags one row (`T-7-52`, a
`checkpoint:human-verify` task citation) that is a genuine fourth shape and must be recorded as a
Finding, not silently folded into one of the three.

**Line-citation ban — not applicable to `07-SECURITY.md` itself, applicable to what Phase 13
writes.** `_line_citation_pattern()` / `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`
(`:2589-2601`) scans a fixed `_CITATION_SCANNED_FILES` tuple (5 entries, none of which is anything
Phase 13 writes — RESEARCH.md § Concern C-3). **This gate must not be widened** to include
`07-SECURITY.md`; D11-04's symbol-form-citation rule is, for Phase 13's own new prose, a
**manual-discipline requirement, not a gate-enforced one**, unless this plan explicitly builds its
own copy-scoped sibling gate. State this plainly in the phase's own threat register per CLAUDE.md's
threat-model rule — do not claim an existing gate covers it.

**Non-vacuity control is mandatory (D10-04/D11-02).** Every predicate this new gate depends on
(citation extraction, AST collection, the three-way classifier) needs its own proven-can-fire /
proven-does-not-cry-wolf pair, following the four-leg shape above.

**E501 budget:** this is a brand-new `.py` file entering the AA4/tests lint surface automatically
(`git ls-files`-derived, not enumerated). Keep every line ≤ 100 columns; do not add a 13th
`# noqa: E501` residual or a new documented-residual line (Phase 12 closed with exactly 12).

---

### `tests/test_governance_coverage_certification_recommendation.py` (test, batch/transform)

**Analog:** `tests/test_portfolio_certification_record.py`, itself copied from
`tests/test_d8_closure_checkpoint_d4_15.py`. Below, for each named symbol: what it asserts today,
what the Phase 13 sibling must assert, and — the single highest-value column per the task brief —
**the tempting widen and what to do instead.**

#### `RECOMMENDATION_PATH` (`:67`)

```python
REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_NINE_DIR = (
    REPO_ROOT / ".planning" / "phases" / "09-coverage-matrix-portfolio-certification-gate"
)
RECOMMENDATION_PATH = PHASE_NINE_DIR / "09-CERTIFICATION-RECOMMENDATION.md"
```
**Asserts:** the path to Phase 9's non-binding recommendation, pinned by path, consumed by every
gate in this file (marker presence, §1 attribution, closed-judgement citation).

**Phase 13 scoped analogue:** a wholly separate pair of constants in the *new* file —
`PHASE_THIRTEEN_DIR = REPO_ROOT / ".planning" / "phases" / "13-governance-coverage"` and
`RECOMMENDATION_PATH = PHASE_THIRTEEN_DIR / "13-CERTIFICATION-RECOMMENDATION.md"` (same local name
is fine since it lives in a different module's namespace).

**The tempting widen, and what must not happen:** editing the existing `RECOMMENDATION_PATH` in
`tests/test_portfolio_certification_record.py` to point somewhere else, or adding a second path
constant to that same file for "convenience." D13-14's own text is explicit: *"Phase 13 must ship
copy-and-scope siblings for its own document — never widen the Phase 9 constant or its gates."*
Verify with `git diff --quiet -- tests/test_portfolio_certification_record.py
09-CERTIFICATION-RECOMMENDATION.md` (both must exit 0) after the phase lands.

#### `VERBATIM_MARKER` / `NOT_PERFORMED_MARKER` (`:655-656`)

```python
VERBATIM_MARKER = "DEVELOPER RESPONSE (VERBATIM):"
NOT_PERFORMED_MARKER = "RULING NOT PERFORMED"
PARTIAL_MARKER = "PARTIAL RULING"
```
**Asserts:** the three literal marker strings the four-state classifier keys on.

**Phase 13 scoped analogue:** copy these three string literals **verbatim, unchanged** — they are
project-wide governance-record vocabulary (used identically in `test_d8_closure_checkpoint_d4_15.py`
and here), not Phase-9-specific text. Re-declaring identical literals in the new module is correct;
there is nothing to widen because the strings themselves are shared convention, not a Phase-9-owned
constant.

**Tempting widen:** none, for the marker strings themselves — but the *heading* they sit under
(`RULING_HEADING`, `:651-654`) is phase-specific and must be a **new, Phase-13-authored heading**
naming the CERT-03 re-put checkpoint, never Phase 9's literal heading text.

#### The four-state `_summary_state` classifier and its seven state controls (`:735-762`, controls
at `:941-970`)

```python
def _summary_state(text: str) -> str:
    """Classify a SUMMARY's ruling section into one of four machine-distinguishable states.

    - `"RULED"`: the section contains `VERBATIM_MARKER` followed by at least one non-empty line,
      and does not contain `NOT_PERFORMED_MARKER`.
    - `"NOT PERFORMED"`: the section contains `NOT_PERFORMED_MARKER` followed by at least one
      non-empty line (the reason), and does not contain `VERBATIM_MARKER`.
    - `"PARTIAL"`: the section contains both markers **and** `PARTIAL_MARKER`.
    - `"DEFECT"`: the heading is absent; the heading is present but neither marker follows it;
      both markers are present without `PARTIAL_MARKER`; or a marker is present with no non-empty
      line following it.
    """
    section = _ruling_section(text)
    if section is None:
        return "DEFECT"

    has_verbatim = _marker_line_present(section, VERBATIM_MARKER)  # CR-02: own line, not substring
    has_not_performed = NOT_PERFORMED_MARKER in section

    if has_verbatim and has_not_performed:
        return "PARTIAL" if PARTIAL_MARKER in section else "DEFECT"
    if has_verbatim:
        return "RULED" if _has_nonempty_line_after(section, VERBATIM_MARKER) else "DEFECT"
    if has_not_performed:
        return (
            "NOT PERFORMED" if _has_nonempty_line_after(section, NOT_PERFORMED_MARKER) else "DEFECT"
        )
    return "DEFECT"
```

Two of the seven state controls, in full (`:941-963`):
```python
ruled_text = f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\napproved\n"
assert _summary_state(ruled_text) == "RULED"

not_performed_text = f"{RULING_HEADING}\n\n{NOT_PERFORMED_MARKER}\nno ruling given\n"
assert _summary_state(not_performed_text) == "NOT PERFORMED"

partial_text = (
    f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\npoint 1 only\n\n"
    f"{PARTIAL_MARKER}\n{NOT_PERFORMED_MARKER} for the remainder\n"
)
assert _summary_state(partial_text) == "PARTIAL"

# DEFECT control 1: heading absent entirely.
assert _summary_state("no heading at all") == "DEFECT"

# DEFECT control 2: heading present, neither marker follows it.
assert _summary_state(f"{RULING_HEADING}\n\nlooks correct to me\n") == "DEFECT"

# DEFECT control 3: both markers present, but without PARTIAL_MARKER.
both_no_partial = (
    f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\nsome text\n\n{NOT_PERFORMED_MARKER}\nreason\n"
)
assert _summary_state(both_no_partial) == "DEFECT"
```
(The seventh, CR-03's control, is `:965-970` — marker present, immediately followed by a blank line
then a later unrelated heading with content — also `DEFECT`.)

**Asserts:** exactly the four states named in ROADMAP SC4, keyed on marker presence plus
at-least-one-non-blank-line-after (`_has_nonempty_line_after`), with `_marker_line_present`'s own-line
anchoring applied to `VERBATIM_MARKER` only (never `NOT_PERFORMED_MARKER`) — a deliberate asymmetry
that makes fabricating a *ruling* harder, not fabricating a *decline* harder.

**Phase 13 scoped analogue:** the classifier body, `_marker_line_present`, `_has_nonempty_line_after`,
and `_ruling_section` should be copied **verbatim in structure**, scoped to Phase 13's own
`RULING_HEADING` and its own `13-NN-SUMMARY.md`. All seven state controls must be reproduced (not a
subset) — CLAUDE.md's rule that a mitigation names its enforcing check applies equally to a
classifier's own tests.

**Tempting widen:** editing the existing `_summary_state` in `test_portfolio_certification_record.py`
to accept a second `RULING_HEADING` (e.g. an `if heading in (RULING_HEADING, PHASE_13_HEADING)`
branch) rather than writing a wholly separate function in the new file. Do not do this — the whole
point of two named copies (per D13-15, "two copies is what this project's precedent has already
chosen, twice") is that Phase 9's gate scopes to Phase 9's own SUMMARY surface and never touches
Phase 13's.

#### `_phase_nine_governance_record_documents` (`:473-491`)

```python
def _phase_nine_governance_record_documents() -> tuple[Path, ...]:
    """Every `*-SUMMARY.md` under the Phase 9 planning directory -- the phase's actual
    governance-record surface, as distinct from its planning/design surface (`*-PLAN.md`,
    `09-CONTEXT.md`, `09-RESEARCH.md`, `09-PATTERNS.md`, `09-DISCUSSION-LOG.md`).
    ...
    """
    discovered = tuple(sorted(PHASE_NINE_DIR.glob("*-SUMMARY.md")))
    assert discovered, "phase nine SUMMARY surface derivation found nothing -- vacuous derivation"
    return discovered
```
**Asserts:** the phase's governance-record surface is `*-SUMMARY.md` only (never `*-PLAN.md`),
derived by glob, asserted non-empty (a non-vacuity guard on the derivation itself).

**Phase 13 scoped analogue:** `_phase_thirteen_governance_record_documents()` gloobing
`PHASE_THIRTEEN_DIR.glob("*-SUMMARY.md")`, same non-vacuity assertion. **Tempting widen:** adding
Phase 13's directory into a shared, parameterised version of this function inside the *existing*
Phase 9 module. Do not — each phase's sweep function stays local to its own file, per the two
already-shipped copies' own precedent (this function itself is `test_d8_closure_checkpoint_d4_15.py`'s
equivalent, scoped to Phase 6, never touched when Phase 9's copy was written).

#### `test_the_phase_nine_documents_do_not_re_present_a_closed_judgement` (`:546-563`) and its
three-leg non-vacuity control (`:566-605`)

```python
def test_the_phase_nine_documents_do_not_re_present_a_closed_judgement() -> None:
    """Sweeps the phase's own governance-record surface (`*-SUMMARY.md`) for a closed identifier
    paired, within `_PAIRING_WINDOW_CHARS` characters, with a re-presentation needle. ..."""
    offenders: dict[str, tuple[str, ...]] = {}
    for path in _phase_nine_governance_record_documents():
        text = _summary_text_outside_the_prior_judgements_section(
            path.read_text(encoding="utf-8", errors="replace")
        )
        for identifier in CLOSED_JUDGEMENT_IDS:
            hits = _pairs_identifier_with_a_needle(text, identifier)
            if hits:
                offenders[f"{path.name}:{identifier}"] = hits
    assert offenders == {}, f"closed judgement paired with a re-presentation needle: {offenders}"
```
The three-leg control (`test_the_summary_sweep_still_fires_outside_the_bounded_section`, `:566-605`):
Leg A — a pairing outside the bounded section is still caught; Leg B — the identical pairing inside
the bounded section is exempt; Leg C — a document with no bounded section at all is swept whole.
```python
pairing = "D4-15 is being re-presented here for a fresh ruling."

outside_doc = (
    "# Synthetic summary\n\n"
    f"{pairing}\n\n"
    f"{SUMMARY_PRIOR_JUDGEMENTS_HEADING}\n\nNothing to declare.\n\n"
    "## Later section\n\nUnrelated.\n"
)
swept = _summary_text_outside_the_prior_judgements_section(outside_doc)
assert _pairs_identifier_with_a_needle(swept, "D4-15"), (
    "leg A: the sweep no longer fires outside the bounded section -- the exclusion is vacuous"
)
# ... legs B and C follow the same shape, see :590-605
```

**Asserts:** Phase 9's `*-SUMMARY.md` surface never pairs `D4-15`/`D5-13`/`D7-02` with a
re-presentation needle outside one named, bounded exclusion section.

**Phase 13 scoped analogue:** the analogous gate for Phase 13's own `13-NN-SUMMARY.md` and its own
CERT-03 re-put — but note the Phase 13 case is narrower: Phase 13's checkpoint is *about* CERT-03,
not about the three already-terminal identifiers (`D4-15`, `D5-13`, `D7-02`, which D13-13 confirms
stay untouched and unre-presented). If the Phase 13 copy needs a closed-judgement sweep at all, its
`CLOSED_JUDGEMENT_IDS` tuple must be its own, scoped constant — **never append to or reuse the
existing `CLOSED_JUDGEMENT_IDS = ("D4-15", "D5-13", "D7-02")`** in the Phase 9 file. Whether Phase
13 needs this leg at all is a planner judgement (Phase 13 has no third-party closed judgement to
re-present accidentally the way Phase 9 did — this leg's applicability should be re-examined, not
mechanically copied, but the *mechanism* — bounded-section exclusion, three-leg control — is the
reusable shape if a planner decides a "CERT-03 is not itself re-presented as D4-15/D5-13/D7-02"
check is warranted).

**Tempting widen:** adding Phase 13's `13-NN-SUMMARY.md` glob into
`_phase_nine_governance_record_documents()`'s own tuple/glob call. Do not — that function's glob is
hard-scoped to `PHASE_NINE_DIR` and must stay that way.

#### The recommendation-only marker gate (`:368-376`)

```python
def test_the_recommendation_carries_the_recommendation_only_marker() -> None:
    """The document's own header asserts its non-binding status, so a future edit that quietly
    promotes it turns this red."""
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    first_line = real_text.splitlines()[0]
    assert RECOMMENDATION_ONLY_MARKER in first_line, (
        f"the recommendation's first heading line does not carry {RECOMMENDATION_ONLY_MARKER!r}: "
        f"{first_line!r}"
    )
```
where `RECOMMENDATION_ONLY_MARKER = "RECOMMENDATION ONLY"` (`:69`).

**Asserts:** the literal string `RECOMMENDATION ONLY` appears in the document's first heading line.

**Phase 13 scoped analogue:** identical logic, `RECOMMENDATION_PATH` re-pointed at
`13-CERTIFICATION-RECOMMENDATION.md`. The marker string itself (`"RECOMMENDATION ONLY"`) is shared
governance vocabulary — copy unchanged, do not invent a new phrase. **Tempting widen:** relaxing
the check to "anywhere in the document" rather than "first heading line" for convenience if Phase
13's document is drafted with the marker elsewhere. Do not relax it — keep the same-line assertion;
if drafting makes this awkward, fix the document's first line, not the assertion.

#### T-9-t's every-§1-row-names-its-command gate (`:265-324`)

```python
_ALLOWED_BOUND_COMMAND_PREFIXES: tuple[str, str] = ("./.venv/Scripts/python.exe", "git ")

def _row_names_a_bound_command(cells: tuple[str, str, str]) -> bool:
    """`True` only when the middle cell (`Bound command`), stripped of whitespace and backticks,
    begins `./.venv/Scripts/python.exe` or `git `. An empty cell, a prose cell, and a cell naming
    the bare interpreter are all `False` -- the last is the T-1-28 direction.
    """
    bound_command = cells[1].strip().strip("`").strip()
    return any(bound_command.startswith(prefix) for prefix in _ALLOWED_BOUND_COMMAND_PREFIXES)


def test_every_section_one_row_names_the_bound_command_it_was_measured_with() -> None:
    """T-9-t's enforcing check. Parses the real document's section 1 rows and asserts
    `_row_names_a_bound_command` holds for every one, naming the offending Fact cell in the
    assertion message. A section 1 row that states a figure with no command a reader can re-run
    turns this red.
    """
    real_text = RECOMMENDATION_PATH.read_text(encoding="utf-8")
    rows = _section_one_rows(real_text)
    assert len(rows) >= 6, f"expected at least six section 1 data rows, found {len(rows)}"

    unattributed = [row[0] for row in rows if not _row_names_a_bound_command(row)]
    assert unattributed == [], f"section 1 row(s) with no re-runnable bound command: {unattributed}"
```
Its non-vacuity control (`test_the_bound_command_detector_rejects_an_unattributed_row`, `:327-365`)
exercises accepted forms (`./.venv/Scripts/python.exe -m pytest -q`, `git diff --quiet -- pyproject.toml`)
and rejected forms (empty cell, prose cell, bare-interpreter cell) in both directions, plus three
`_section_one_rows` raise-on-malformed-document controls (no heading, no table, fewer than the
required minimum rows).

**Phase 13 scoped analogue:** `_ALLOWED_BOUND_COMMAND_PREFIXES` and `SECTION_ONE_HEADING` are
shared project vocabulary/format — reuse the same tuple value and section-heading text pattern, but
declare them as Phase 13's own module-level constants in the new file, pointed at the new
`RECOMMENDATION_PATH`. **Tempting widen:** importing `_row_names_a_bound_command` /
`_section_one_rows` directly from `test_portfolio_certification_record` instead of duplicating them.
Do not import across governance-record test modules — each is self-contained per the existing
precedent (neither `test_portfolio_certification_record.py` nor
`test_d8_closure_checkpoint_d4_15.py` imports from the other; `test_stream_phase_governance.py`'s
own precedent of importing `_bare_python_invocations` from `test_d8_closure_interpreter_binding` is
the *sole* exception in this codebase and is for a shared invocation-scanner utility, not a
governance-record classifier).

#### `_checkpoint_plans()` (`:680-689`) — house recipe diff between copy 1 and copy 2

`test_d8_closure_checkpoint_d4_15.py`'s original (`:96-109`):
```python
CHECKPOINT_TASK_MARKER = "checkpoint:human-verify"

def _checkpoint_plans() -> list[Path]:
    """Every `*-PLAN.md` under `PHASE_DIR` whose text contains `CHECKPOINT_TASK_MARKER`, sorted.
    ..."""
    return sorted(
        path
        for path in PHASE_DIR.glob("*-PLAN.md")
        if CHECKPOINT_TASK_MARKER in path.read_text(encoding="utf-8")
    )
```
`test_portfolio_certification_record.py`'s copy (`:649,680-689`) — **tightened**:
```python
CHECKPOINT_TASK_OPENING_TAG_MARKER = 'type="checkpoint:human-verify"'

def _checkpoint_plans() -> list[Path]:
    """Every `*-PLAN.md` under `PHASE_DIR` whose text contains a task's opening tag carrying
    `CHECKPOINT_TASK_OPENING_TAG_MARKER`, sorted. Derived from the directory, never hard-coded to a
    single plan number, exactly as the D4-15/D5-13 precedent's `_checkpoint_plans` is.
    """
    return sorted(
        path
        for path in PHASE_DIR.glob("*-PLAN.md")
        if CHECKPOINT_TASK_OPENING_TAG_MARKER in path.read_text(encoding="utf-8")
    )
```
**Exactly what changed, and why (this is "the house recipe for copy 3" per the task brief):** the
bare-substring marker `"checkpoint:human-verify"` was replaced by the *task-opening-tag* form
`'type="checkpoint:human-verify"'`, because Phase 9's own planning prose (this very test module's
docstring, `09-CONTEXT.md`, `09-PATTERNS.md`, `CLAUDE.md`) discusses the marker in narrative text
more than once, and a bare-substring match over-detects those prose mentions as checkpoint plans.
`test_the_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_the_real_plan` proves the
tightening fires in both directions. **Phase 13's own copy must re-examine this same question
fresh**: does any Phase 13 planning document discuss `checkpoint:human-verify` in prose (this
13-PATTERNS.md file itself does, right here) enough to risk over-detection if the bare-substring
form were used? If so, copy the tightened opening-tag form; the diff above is the exact template.
**Tempting widen:** loosening the Phase 9 copy's already-tightened marker back to the bare
substring for the *new* file's convenience, or importing `_checkpoint_plans` from the Phase 9 file
parametrised by `PHASE_DIR`. Do neither — declare a fresh, Phase-13-scoped
`PHASE_DIR = PHASE_THIRTEEN_DIR` and a fresh `_checkpoint_plans()` in the new module, using
whichever marker form the fresh over-detection check above calls for.

**E501 / lint:** same budget note as the GOV-01 file above — this is a second new `.py` file; keep
under 100 columns, add no `# noqa: E501`.

---

### `.planning/phases/07-stream-evidence-readers/07-SECURITY.md` (governance record, GOV-01)

**Two permitted shapes — both excerpted, auditor's call (13-CONTEXT.md § Claude's Discretion).**

#### Shape A — `09-SECURITY.md` (condensed, 24 rows over 55 occurrences)

**Header/frontmatter** (`:1-29`):
```yaml
---
phase: 9
slug: coverage-matrix-portfolio-certification-gate
status: verified
threats_open: 0
asvs_level: 1
created: 2026-09-03
register_authored_at_plan_time: true
threats_total: 55
threats_distinct: 26
threats_closed: 55
mitigate_rows: 47
accept_rows: 8
cited_enforcing_checks: 99
unresolved_citations: 0
audit_mode: verify-mitigations-exist
---

# Phase 9 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

**Audit date:** 2026-09-03
**Input state:** B — no prior SECURITY.md; register built from the seven `09-*-PLAN.md`
`<threat_model>` blocks and their SUMMARYs.
**Mode:** verify-mitigations-exist. Every one of the seven plans carries a parseable
`<threat_model>`, so `register_authored_at_plan_time` is `true` and the register is taken as
complete. This audit did not scan for new threats; it verified that each row's named control
exists.
```
**Phase 7 scoping note:** Phase 7 has ten plans (not seven), 53 distinct IDs / 91 occurrences (not
26/55) — the frontmatter counts must be re-derived for Phase 7, never copied from Phase 9's figures.
`T-7-23`'s absence (per Discretion note) should be stated explicitly, the way this shape has no
existing precedent for an absent-ID gap — add a one-line note near the register's top.

**One representative row** (`:74`, condensed shape — multiple plans cited per row):
```
| T-9-a | Tampering | matrix columns; any portfolio-level row/column/key | 02, 03 | mitigate | `test_the_three_streams_asymmetry_survives_the_matrix`, `test_the_matrix_carries_no_row_or_column_that_spans_the_streams` + span-detector control | closed |
```

**Findings shape** (`:106-176`, one full example — Finding 1's opening and closing, abbreviated;
read `09-SECURITY.md:108-142` in full before drafting a Phase 7 Finding):
```
## Findings

### Finding 1 — T-9-j's control was present, named, passing, and scoped to the wrong failure mode

**Severity: significant. Already remediated 2026-09-03.**

Plan 09-04's own trust-boundary table names the envelope → gate boundary and says plainly: ...
```
D13-03 governs Phase 7's Findings: **recorded, not repaired.** Every Phase 7 Finding stops at "here
is the row, here is what's missing, here is what stays unprotected" — it must not carry a
"Remediated in ..." commit-hash line the way Finding 1 above does, since Phase 7 is closed and this
phase does not repair it.

**Verification Method table** (`:191-205`):
```
## Verification Method

Read-only throughout. No implementation file was modified by this audit.

| Check | Method | Result |
|---|---|---|
| Interpreter binding | `./.venv/Scripts/python.exe -c "import hayes_verify; print(hayes_verify.__file__)"` | `C:\temp\standars\hayes-verify\src\hayes_verify\__init__.py` ✓ |
| Register completeness | Parsed `<threat_model>` from all 7 `09-*-PLAN.md` | 7/7 present → `register_authored_at_plan_time: true` |
| Citation resolution | Extracted every `::test_*` / `` `test_*` `` token from all 47 `mitigate` Mitigation Plan cells; matched against the 772 `def test_*` under `tests/` | 99 cited, **0 unresolved** |
```
This is the section D13-02 asks the written record to satisfy, distinct from the executable
resolver gate. Reuse this exact table shape, filling in Phase 7's own figures.

**Accepted Risks Log shape** (`:180-187`, two rows shown — reuse table columns
`Risk ID | Threat Ref | Rationale | Accepted By | Date`).

#### Shape B — `08-SECURITY.md` (one-row-per-threat, 67 rows)

**Header/frontmatter** (`:1-26`):
```yaml
---
phase: 8
slug: identity-preservation-non-substitution
status: verified
threats_open: 0
asvs_level: 1
created: 2026-09-02
updated: 2026-09-02
---

# Phase 8 — Security

> Per-phase security contract: threat register, accepted risks, and audit trail.

This audit verifies, by reading the current tree (post code-review, post 14-commit fix cycle
`bc7c812b7d`..`618a5a43a7`), that every threat row's named enforcing check exists and fires. ...
```

**One representative row** (`:57`, one-per-threat, no condensation):
```
| T-8-01 | Repudiation | mitigate | CLOSED | `tests/test_stream_adapter_cpp3.py:699 test_a_record_that_no_longer_declares_review_git_blob_oid_diverges` — present, exercises `declared_fields` |
```

**`## Unregistered Flags` section** (`:291-298`):
```
## Unregistered Flags

None. This project's SUMMARY.md template does not carry a `## Threat Flags` section (`## Threat Model
Resolution` is used instead, one row per register entry, checked against the register above). No new
attack surface without a threat mapping was found. ...
```
Phase 7's SUMMARYs **do** carry the `## Threat Flags` heading form D13-01/`secure-phase` reads (per
RESEARCH.md's mechanics section), so this section, if the auditor chooses Shape B, should state
what was cross-checked against Phase 7's own SUMMARYs specifically, not copy this paragraph's
Phase-8-specific claim about template shape.

**Re-audit block** (`:201-271`, header + structure only — the block is long; read in full at that
range if the auditor's register needs a re-audit precedent):
```
## Re-Audit 2026-09-02

Scope: only the seven previously-OPEN rows (T-8-04, T-8-13, T-8-21, T-8-32, T-8-43, T-8-54, T-8-66).
The other 60 rows were not re-verified and are unchanged from the 2026-09-02 initial audit above.
Trigger: commit `2227e9f300` ...
```
Not needed unless Phase 7's `/gsd:secure-phase` run itself needs a follow-up pass — noted here
because the shape exists and is a Phase 8 precedent, not because GOV-01 is expected to need it.

**Choosing between A and B:** RESEARCH.md's own recommendation (§ "The model to copy for
`07-SECURITY.md`") favors Shape A (condensed) because Phase 7's 53 distinct IDs recur across
multiple plans citing the *same* enforcing check (e.g. `T-7-13` in `07-01`/`07-02`/`07-03`), which
Shape A's per-row plan-list column handles without repeating full mitigation text three times. This
is a recommendation, not a lock — the auditor's call per 13-CONTEXT.md.

---

### `.planning/phases/13-governance-coverage/13-COVERAGE-RECORD.md` (governance record, GOV-03)

**Analogs:** `10-BOUNDARY-DECISIONS.md` §6 and `11-CONTROL-DECISIONS.md` (the second instance of
the same shape).

**The standalone-disclosure-record shape, from `11-CONTROL-DECISIONS.md:1-27`:**
```
# Phase 11 — Controls That Actually Enforce: Decision Record

**Status:** Closed disclosure record. Governance-sensitive edits, discretionary choices, and
accepted limits from this phase, recorded per D11-07's explicit instruction that editing a shipped
Phase 9 document requires disclosure, not silent repair. Follows
`10-BOUNDARY-DECISIONS.md`'s structural shape, section for section.

**Rule applied throughout.** Per `CLAUDE.md` § *Threat models*, a row asserting that something is
enforced names the executable check that enforces it. A row with no named check says so plainly.

---

## Section 1 — Why this record is standalone

Three reasons, settled at plan time (`11-CONTEXT.md` § *Claude's Discretion*, exercised in
`11-08-PLAN.md` `<context>`):

1. **The disclosure spans several plans**, not one: ...
2. **`11-CONTEXT.md` names `10-BOUNDARY-DECISIONS.md` as the precedent**, and that precedent is a
   standalone file, not a section of a plan SUMMARY. Following the precedent's shape means following
   its placement too.
3. **A governance-sensitive edit to another phase's shipped record should be citable at a stable
   path** — findable without knowing which of eight SUMMARYs happens to carry it.
```
This maps directly onto D13-11's own three rejected-alternative reasoning (scattering disclosure
across 24 files vs. one standalone citable record) — `13-COVERAGE-RECORD.md`'s own opening section
should state the same three-reason shape, scoped to GOV-03's 24-file frontmatter edit instead of
GOV-04's two-site prose edit.

**The before/after disclosure shape, from `11-CONTROL-DECISIONS.md:37-59`:**
```
### Site 1 — `09-CONTEXT.md:391-394` (the `stream_identity_authority` bullet)

**Before:**
```
- `src/hayes_verify/stream_identity_authority.py` — **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. ...
```

**After:**
```
- `src/hayes_verify/stream_identity_authority.py` — **the precedent D9-12 follows verbatim.** Its
  four `CLAIM_*` constants and the docstring paragraph at `:66-69` explaining why they are not
  `PORT_`-prefixed. ... `evaluate_claim` is consumed at the test tier only, by
  `tests/test_portfolio_certification_gate.py::test_no_certification_refusal_rests_on_another_streams_authority`;
  no production module calls it, ... *(Corrected by plan 11-08, D11-07 — this clause previously
  implied production consumption of `evaluate_claim` by Phase 9's gate; measured, no production
  module calls it. ...)*
```
```
**GOV-03 scoping:** for a frontmatter-only edit (D13-11), the analogous shape is per-file:
`### <SUMMARY filename> — <REQ-IDs written>` with a **Before**/**After** pair over the frontmatter
key, the body passage cited as the evidence, and — per D13-17's consequence clause — for the seven
files carrying the "contributes to, not completes" disclaimer, an explicit third block quoting the
disclaimer verbatim and naming the `07-VERIFICATION.md` row that overrides it (RESEARCH.md's C-1/
D13-17 language is exact on this point: *"`13-COVERAGE-RECORD.md` must disclose that contradiction
per file, quoting the disclaimer verbatim and naming the `07-VERIFICATION.md` row that overrides
it"*). Also include the files left empty (`[]`) with the reason (D13-11's explicit ask), and the
`08-06`/`08-07` `provides_requirements` co-existence note (D13-09's premise correction).

**The no-collateral-change proof, named and run, from `11-CONTROL-DECISIONS.md:89-95`:**
```
### The no-collateral-change proof, named and run

Two commands, named rather than merely asserted, both run against commit `8b41f979d4`:

```
git diff --stat -- .planning/phases/09-coverage-matrix-portfolio-certification-gate/
```
```
GOV-03's analogous command is a `git diff --stat` scoped to the 24 SUMMARYs' own directories,
confirming only frontmatter lines changed (a `git diff -U0` grep for `^[+-]requirements-completed`
lines with nothing else touched is the sharper form, following `10-BOUNDARY-DECISIONS.md:208-211`'s
`git diff -U0 ... | grep -E "^[+-][[:space:]]*assert"` precedent for "prove nothing else moved").

**The `10-BOUNDARY-DECISIONS.md` §6 fixture-repair disclosure shape** (`:184-224`, GOV-02's own
disclosure analog too — a before/after with the measuring command, e.g. the "no assertion's expected
outcome changed" framing at `:206-211`) is the template for GOV-02's `-k` count disclosure table:
name the file:line, the wrong stated count, the correct measured count, and the exact
`--collect-only` command used to measure it (D13-05's explicit requirement).

---

### `.planning/phases/13-governance-coverage/13-CERTIFICATION-RECOMMENDATION.md` (governance record, GOV-04)

**Analog:** `09-CERTIFICATION-RECOMMENDATION.md` — read in full, **never edited by this phase**
(D13-14). The new document supersedes by citation.

**§1 row format — every figure names its command** (`09-CERTIFICATION-RECOMMENDATION.md:23-35`,
table header + two representative rows):
```
| Fact | Bound command | Measured |
|---|---|---|
| Full suite result | `./.venv/Scripts/python.exe -m pytest -q` | **1162 passed, 0 failed, 0 skipped** in 536.74s (0:08:56) — re-measured 2026-09-03 by plan 09-07 Task 3. This row read **1155 passed** in 408.62s when the document was put to the checkpoint; ... No other row changed. |
| Certification gate outcome and refusal codes over the three real envelopes | `./.venv/Scripts/python.exe -c "from hayes_verify.stream_portfolio_reader import read_all_streams; from hayes_verify.portfolio_certification_gate import evaluate_portfolio_certification; import json; print(json.dumps(evaluate_portfolio_certification(*read_all_streams())))"` | `outcome: "BLOCKED"`, `refusals: [...]` |
```
Note the first row's own internal before/after note (*"This row read 1155 passed ... No other row
changed"*) — this is the precedent for re-measuring a figure in place while preserving the prior
value in the row's own text, rather than silently overwriting it. Phase 13's §1 must re-measure
every row fresh (RESEARCH.md's own re-measurement table gives the exact current values and commands
for six of these rows already, plus flags the untracked-path-count drift 249→250 as a "must
re-measure, not copy" example).

**The literal `RECOMMENDATION ONLY` marker, placement** (`09-CERTIFICATION-RECOMMENDATION.md:1-11`):
```
# Phase 9 — prepared portfolio certification recommendation — **RECOMMENDATION ONLY**

> ## ⚠︎ NO RULING IS RECORDED IN THIS DOCUMENT
>
> This is an agent-prepared recommendation, authored 2026-09-03. Per `CLAUDE.md` § Human
> checkpoints, an agent **may prepare a recommendation; it may not rule, and it may not record a
> ruling that was not given.** Nothing here sets `outcome:`, nothing here ticks a box in any
> checkpoint SUMMARY, and nothing here changes any prior governance record.
>
> The decision belongs to the developer. If it is not made, the correct record is that it has not
> been made.
```
The gate this document is tested against (`test_the_recommendation_carries_the_recommendation_only_marker`)
checks only the **first heading line** — the marker must appear there, in the Phase 13 title line
too (e.g. `# Phase 13 — re-put portfolio certification recommendation — **RECOMMENDATION ONLY**`).

**§3's cite-without-re-presenting shape** (`09-CERTIFICATION-RECOMMENDATION.md:69-80`):
```
## 3. Prior judgements, closed

Three questions have been genuinely presented to the developer and genuinely declined. **None is
re-presented here.** This section is a citation of what already happened, not a fresh question, and
nothing outside this section names any of the three identifiers below.

- **D4-15** — the Phase 4 write capability and the `PASS`-capable aggregation. Presented at Phase 6's
  GATE-02 on 2026-08-31 and recorded as `RULING NOT PERFORMED` under its own heading in
  `06-07-SUMMARY.md`, verbatim: *"The developer was presented with the prepared, non-binding
  recommendation at the GATE-02 re-presentation on 2026-08-31 and explicitly chose to leave this
  checkpoint unperformed rather than rule on the substance."* Terminal, not pending.
```
**Phase 13's own §3 (if it carries one at all) must be scoped to CERT-03's own prior context** — the
2026-09-03 decline recorded in `09-07-SUMMARY.md`, not D4-15/D5-13/D7-02 (D13-13: those three stay
untouched and are explicitly out of scope for this re-put). If Phase 13's document cites D4-15/D5-13/
D7-02 at all (e.g. to explain why they are *not* being re-put), it must use the identical bounded-
section technique — one named heading, the citation confined inside it — so the copy-and-scope
sibling gate (mirroring `test_the_recommendation_names_the_three_closed_judgements` /
`test_the_phase_nine_documents_do_not_re_present_a_closed_judgement`) has the same bounded surface to
check, if the planner decides that gate is warranted for the new document too.

**Full seven-section skeleton** (from RESEARCH.md's own reading): §1 re-measured facts; §2 what was
built and deliberately not; §3 prior judgements, closed; §4 what is not true today; §5
Recommendation (the actual question, phrased as a choice, with an explicit instruction that a
decline is "a complete and correct record — not a placeholder"); §6 proposed replacement text
(explicitly non-adopted until ruled, ruling belongs in the checkpoint SUMMARY, never this document);
§7 what I did not do (negative-space checklist). Copy this section skeleton; only the content is new.

---

### Edit target — `09-05-PLAN.md` Task 2 acceptance criteria (GOV-02)

**Exact lines being edited, in context** (`09-05-PLAN.md:225-231`):
```
  <acceptance_criteria>
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x` exits 0 and collects at least 20 tests.
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x -k "capable_of_firing or reachable_at_all or colliding_code"` exits 0 and collects exactly 3 tests.
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_gate.py -q -x -k "disjoint or another_streams_authority"` exits 0 and collects exactly 2 tests.
    - `tests/test_portfolio_certification_gate.py` contains `evaluate_claim` and `Claim(` — the shipped predicate is consumed, not reimplemented; it contains no local `def evaluate_claim` and no local `def derive_authority_stream`.
    - `git diff --quiet -- src/hayes_verify/ schemas/` exits 0 — this plan changes no source and no schema.
    - `./.venv/Scripts/python.exe -m ruff check tests/test_portfolio_certification_gate.py` exits 0.
  </acceptance_criteria>
```
**The one line to edit** (line 228): `collects exactly 2 tests` → `collects exactly 3 tests` (the
`-k` expression itself, `"disjoint or another_streams_authority"`, is untouched — RESEARCH.md
re-confirms 3 collected, `real 0m1.330s`). **Nothing else on this line, or any other line in this
block, changes** — D13-06 keeps the `exactly` form; the two test names inside the `-k` expression
are exactly what T-9-p's mitigation cell cites verbatim and must not be touched.

---

### Edit target — `09-07-PLAN.md` Task 1 acceptance criteria (GOV-02)

**Exact lines being edited, in context** (`09-07-PLAN.md:179-187`):
```
  <acceptance_criteria>
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x` exits 0. Before Task 3 runs, the main gate reports a skip naming `09-07-SUMMARY.md` as unexecuted — and that skip is emitted *after* every DEFECT assertion and every non-vacuity control, never from inside the loop.
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -rs -x` shows the skip reason naming `09-07-SUMMARY.md`.
    - `tests/test_portfolio_certification_record.py` contains exactly one `pytest.skip(` call, and it is not lexically inside any `for` block.
    - `./.venv/Scripts/python.exe -m pytest tests/test_portfolio_certification_record.py -q -x -k "needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or defect_in_a_later_plan"` exits 0 and collects exactly 4 tests.
    - `./.venv/Scripts/python.exe -c "import sys;sys.path.insert(0,'tests');import test_portfolio_certification_record as r;print(len(r._checkpoint_plans()))"` prints `1`.
    - `git diff --quiet -- tests/test_d8_closure_checkpoint_d4_15.py tests/test_d8_closure_checkpoint_d5_13.py` exits 0 — neither prior instance was widened.
    - `./.venv/Scripts/python.exe -m ruff check tests/test_portfolio_certification_record.py` exits 0.
  </acceptance_criteria>
```
**The one line to edit** (line 183): `collects exactly 4 tests` → `collects exactly 5 tests` (the
`-k` expression, `"needles_each_fire or checkpoint_plan_detector or at_least_one_checkpoint_plan or
defect_in_a_later_plan"`, is untouched — RESEARCH.md re-confirms 5 collected, `real 0m0.434s`).
**Confirmed safe against the checkpoint-plan detector:** this file's own checkpoint task opens at
line 194 (`Task 2`), while the edit target is Task 1's block above (lines 175-188) — editing this
digit does not touch the `type="checkpoint:human-verify"` opening tag `_checkpoint_plans()` detects.

---

### GOV-03 frontmatter — three representative v2.0 SUMMARY states, plus the third-key wrinkle

**State 1 — field absent entirely** (`08-03-SUMMARY.md`, frontmatter spans lines 1-66, confirmed by
grep to contain no `requirements-completed`/`requirements_completed` key at all):
```yaml
---
phase: 08-identity-preservation-non-substitution
plan: 03
subsystem: testing
tags: [ident-01, independent-re-read, byte-comparability, non-vacuity, personal-identifier]

# Dependency graph
requires:
  - phase: 08-02
    provides: >-
      the per-stream identity map (`identity` field, `IDENTITY_SOURCES` constants, three presence
      states) this plan proves byte-comparable
provides:
  - >-
    Two independent-re-read comparison legs (value equality, blob-hash equality) over every
...
---
```
Body evidence for the fill (RESEARCH.md's own per-file table): `:67` opening sentence, unhedged —
*"IDENT-01 is now executable: 16 new tests..."* — a clean, unhedged home for `IDENT-01`.

**State 2 — field present but empty** (`07-04-SUMMARY.md:38`):
```yaml
requirements-completed: []
```
This file's own body carries the "contributes to, not completes" disclaimer (RESEARCH.md
`:52-54`) — one of the seven files D13-17's admissible-evidence widening applies to. Per D13-17,
`ADAPT-03` is written into this file's `requirements-completed` (making it non-empty) **citing the
`07-VERIFICATION.md` Requirements Coverage row as the passage**, not this file's own body — and
`13-COVERAGE-RECORD.md` must quote the disclaimer verbatim and name the overriding
`07-VERIFICATION.md` row per file, per D13-17's explicit consequence.

**State 3 — field non-empty** (`07-02-SUMMARY.md:33`):
```yaml
requirements-completed: [ADAPT-01, REF-01]
```
Already filled, pre-existing, **not GOV-03's to touch** — this file was apparently written before
the "orchestrator's correction" convention (the disclaimer) took hold in `07-03` onward.

**The third-key wrinkle — `provides_requirements`** (`08-06-SUMMARY.md:29`,
`08-07-SUMMARY.md:26`):
```yaml
# 08-06-SUMMARY.md
provides_requirements: [IDENT-03]
```
```yaml
# 08-07-SUMMARY.md
provides_requirements: [REF-02, REF-03]
```
Neither hyphen (`requirements-completed`) nor underscore (`requirements_completed`) — a third,
independent key. **GOV-03 must add `requirements-completed` to both files as an addition, not a
rename**, and must not delete `provides_requirements` (D13-09 only corrects the requirement
*documents*, not the tree). `13-COVERAGE-RECORD.md` must name this co-existence explicitly per
file, per RESEARCH.md's own flag: *"leaving two different requirement-tracking keys on the same two
files without a note ... would look like an oversight rather than a deliberate non-conflict."*

---

## Shared Patterns

### Interpreter binding (T-1-28)

**Source:** every command excerpted above; canonical statement `CLAUDE.md:66-69`.
**Apply to:** every command any Phase 13 document, test, or plan names.
```
./.venv/Scripts/python.exe -m pytest -q
```
Never bare `python`. `_ALLOWED_BOUND_COMMAND_PREFIXES = ("./.venv/Scripts/python.exe", "git ")`
(`tests/test_portfolio_certification_record.py:73`) is the executable form of this rule for §1
figure attribution — reuse the same tuple value (as a fresh, locally-declared constant) in the new
recommendation gate.

### Copy-and-scope, never widen

**Source:** D12-13/D12-14/D12-19, restated at every analog site above. **Apply to:** both new test
files, both new gate modules, and the new recommendation document. The concrete non-widening checks
named above: `git diff --quiet -- tests/test_portfolio_certification_record.py
09-CERTIFICATION-RECOMMENDATION.md`; `git diff --quiet -- tests/test_d8_closure_checkpoint_d4_15.py
tests/test_d8_closure_checkpoint_d5_13.py` (already a T-9-p-adjacent acceptance criterion in
`09-07-PLAN.md:185`, reusable verbatim as a Phase 13 acceptance criterion pinned to the newly-touched
files instead).

### Mandatory non-vacuity control (D10-04/D11-02)

**Source:** the four-leg citation-resolver control (`test_portfolio_envelope_boundary_agreement.py:2509-2551`)
and the seven-state classifier control (`test_portfolio_certification_record.py:938-970`). **Apply
to:** every new predicate this phase's two test files introduce, including the new three-way
citation classifier (test/command/accept) that has no existing analog and must invent its own
non-vacuity legs (at minimum: a synthetic row of each of the three kinds resolves correctly, and a
synthetic row of none of the three kinds is reported as a Finding/failure).

### File-naming outside the `aa4_`/`test_aa4_` prefix (D12-19)

**Source:** `tests/test_aa4_suite_offline.py::_derive_aa4_suite_surface()` (`:538`). **Apply to:**
both new test files. Confirmed compliant names, already checked against the tree
(`grep -rl` for both stems returns nothing):
- `tests/test_governance_coverage_phase_seven_security.py`
- `tests/test_governance_coverage_certification_recommendation.py`

### E501 at 100 columns (Phase 12's live gate)

**Source:** `tests/test_lint_line_length_regression.py` (12 named residuals via
`_D12_20_IRREDUCIBLE_TEST_NAMES` + `_ENFORCED_BY_MARKER_PATTERN`) and
`tests/test_aa4_suite_lint.py::test_the_only_ruff_suppression_is_the_documented_one`. **Apply to:**
every line of both new `.py` files (both enter the derived, `git ls-files`-based surface
automatically). Per-file lint command, never repo-wide:
```
./.venv/Scripts/python.exe -m ruff check --select E501 --no-cache <specific-file-path>
```
No 13th residual, no new `# noqa: E501`.

### Symbol-form citations, not line numbers (D11-04)

**Source:** `test_the_envelope_boundary_cross_module_citations_name_a_symbol_not_a_line`, scoped to
a fixed `_CITATION_SCANNED_FILES` tuple that excludes everything Phase 13 writes (RESEARCH.md §
Concern C-3). **Apply to:** manual discipline only in this phase's own new prose — not gate-enforced
unless a plan explicitly builds a Phase-13-scoped sibling gate. State this distinction plainly in
whatever threat register this phase writes, per CLAUDE.md's own rule against asserting an enforcing
check that does not exist.

---

## No Analog Found

None. Every file this phase creates or edits has a concrete, already-shipped analog named in
CONTEXT.md/RESEARCH.md, with one partial exception noted inline above: **D13-04's three-way
citation classifier** (resolvable test / named shell command / `accept` disposition, fail-closed on
the unclassifiable) has no existing analog to copy — RESEARCH.md confirms this is new logic to
build on top of the copied resolver shape, not a fourth file to find. This is flagged in the
`tests/test_governance_coverage_phase_seven_security.py` section above rather than listed here as a
missing analog, because the *resolver* it extends is fully analogous; only the classification layer
is new.

## Metadata

**Analog search scope:** none required — every analog was named by symbol in `13-CONTEXT.md` and
`13-RESEARCH.md`; this document's work was reading and excerpting those named files, not searching
the codebase.
**Files read for excerpting:** `tests/test_portfolio_envelope_boundary_agreement.py` (lines
2370-2551), `tests/test_portfolio_certification_record.py` (lines 1-75, 190-390, 440-620, 629-780,
900-980), `tests/test_d8_closure_checkpoint_d4_15.py` (lines 40-150, grepped for structure 1-590),
`.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-SECURITY.md` (full),
`.planning/phases/08-identity-preservation-non-substitution/08-SECURITY.md` (lines 1-70, 201-300),
`.planning/phases/10-envelope-boundary-agreement/10-BOUNDARY-DECISIONS.md` (lines 184-238),
`.planning/phases/11-controls-that-actually-enforce/11-CONTROL-DECISIONS.md` (lines 1-95),
`.planning/phases/09-coverage-matrix-portfolio-certification-gate/09-CERTIFICATION-RECOMMENDATION.md`
(lines 1-80), `09-05-PLAN.md` (lines 218-231), `09-07-PLAN.md` (lines 175-188), five `*-SUMMARY.md`
frontmatter blocks (`08-03`, `07-04`, `07-02`, `08-06`, `08-07`).
**Pattern extraction date:** 2026-09-07
