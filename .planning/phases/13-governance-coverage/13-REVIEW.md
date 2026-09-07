---
phase: 13-governance-coverage
reviewed: 2026-09-07T00:00:00Z
depth: standard
files_reviewed: 2
files_reviewed_list:
  - tests/test_governance_coverage_phase_seven_security.py
  - tests/test_governance_coverage_certification_recommendation.py
findings:
  critical: 6
  warning: 11
  info: 6
  total: 23
status: issues_found
---

# Phase 13: Code Review Report

**Reviewed:** 2026-09-07
**Depth:** standard
**Files Reviewed:** 2
**Status:** issues_found

## Summary

Two governance gates were reviewed adversarially against their stated purpose: making a false or
malformed governance record detectable. Both files are green today
(`./.venv/Scripts/python.exe -m pytest -q tests/test_governance_coverage_phase_seven_security.py
tests/test_governance_coverage_certification_recommendation.py` → **12 passed in 0.98s**), and
green is not the question. The question is whether each gate would still go red if the property it
claims were false. For six paths, it would not.

Every Critical finding below was **executed, not reasoned about**: each carries a concrete input,
built in the scratch probe, that the gate accepts while the property it asserts is false. Two of
the six are already live in the tree today (CR-04's two dropped citations, CR-05's `T-7-34`).

The concentration is not random. Five of the six Criticals share one root shape: **a detector that
recognises a token but never checks that the token asserts anything**, and **a slice that drops
malformed input rather than reporting it**. That is the same shape `CLAUDE.md` § "Threat models: a
mitigation must name what enforces it" was written about after Phase 1 — prose asserting a control
reads exactly like a control until someone checks. Here the checker itself has the defect.

Both files are otherwise high quality: no debug artifacts, no bare `except`, no hardcoded secrets,
no `eval`, no bare `python`, both within the repository's enforced 100-column limit (maxima 99 and
100), and both carry genuine non-vacuity legs that do bind. The findings are about the gaps between
each docstring's claim and the code beneath it — which, in a gate, is the only defect class that
matters.

---

## Critical Issues

### CR-01: `_summary_state`'s PARTIAL branch never checks for a response, so an empty ruling classifies PARTIAL

**File:** `tests/test_governance_coverage_certification_recommendation.py:290-317` (defect at
`309-310`)

**Issue:** The function's own docstring defines DEFECT as including "*a marker is present with no
non-empty line following it*". The RULED branch (line 312) and the NOT PERFORMED branch (lines
314-316) both enforce that with `_has_nonempty_line_after`. The PARTIAL branch does not:

```python
if has_verbatim and has_not_performed:
    return "PARTIAL" if PARTIAL_MARKER in section else "DEFECT"
```

A section carrying `DEVELOPER RESPONSE (VERBATIM):` with **nothing after it**, plus
`PARTIAL RULING` and `RULING NOT PERFORMED`, classifies `PARTIAL` — a passing state. Confirmed by
execution:

```
partial_empty = f'{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n{PARTIAL_MARKER}\n{NOT_PERFORMED_MARKER} for the remainder\n'
_summary_state(partial_empty)  ->  'PARTIAL'      # expected DEFECT
```

This is the exact defect class the file exists to catch: a governance record asserting that a
developer partially ruled, with zero recorded developer words. `DEFECT control 4 (CR-03)` at lines
374-379 covers only the RULED path, so the test suite does not see it. `CLAUDE.md` § Human
checkpoints: "A partial ruling closes only the part ruled on" — a partial ruling with no recorded
response closes nothing and must not classify as one.

**Fix:**

```python
    if has_verbatim and has_not_performed:
        if PARTIAL_MARKER not in section:
            return "DEFECT"
        if not _has_nonempty_line_after(section, VERBATIM_MARKER):
            return "DEFECT"
        if not _has_nonempty_line_after(section, NOT_PERFORMED_MARKER):
            return "DEFECT"
        return "PARTIAL"
```

And add the matching control alongside DEFECT control 4:

```python
    # DEFECT control 5: PARTIAL shape whose verbatim response is empty.
    partial_empty = (
        f"{RULING_HEADING}\n\n{VERBATIM_MARKER}\n\n"
        f"{PARTIAL_MARKER}\n{NOT_PERFORMED_MARKER} for the remainder\n"
    )
    assert _summary_state(partial_empty) == "DEFECT"
```

---

### CR-02: `_has_nonempty_line_after` scans from the first *substring* occurrence while presence is *line-anchored*, so an empty ruling classifies RULED

**File:** `tests/test_governance_coverage_certification_recommendation.py:276-287` (used at `306`,
`312`)

**Issue:** `_marker_line_present` deliberately requires the marker to **open a line of its own**
(line 273). `_has_nonempty_line_after` then uses `section.index(marker)` — the first occurrence
*anywhere*, including inline in prose. When a section discusses the marker narratively before
recording it, the two functions look at different occurrences, and the emptiness check is satisfied
by the tail of the prose sentence rather than by a developer response. Confirmed by execution:

```
## Checkpoint — Phase 13 CERT-03 re-put (...)

The convention is that a ruling is recorded under DEVELOPER RESPONSE (VERBATIM): on its own line.

DEVELOPER RESPONSE (VERBATIM):

## Verification
All tests pass.
```

```
_marker_line_present(s, V)     -> True    # the second, line-anchored occurrence
_has_nonempty_line_after(s, V) -> True    # " on its own line." after the FIRST occurrence
_summary_state(s)              -> 'RULED' # expected DEFECT — no response was recorded
```

This is not contrived. This module's own docstring (lines 25-32) records that Phase 13's planning
prose discusses these markers narratively "the same way" Phase 9's did, and
`13-CERTIFICATION-RECOMMENDATION.md:38` records that `13-08-SUMMARY.md` already once carried
`RULING_HEADING`'s literal value in its own prose and turned this gate red. A SUMMARY that
similarly quotes `VERBATIM_MARKER` while discussing the convention, and then records an empty
response, reads as `RULED`.

**Fix:** anchor both functions to the same occurrence.

```python
def _has_nonempty_line_after(section: str, marker: str) -> bool:
    """...scoped to the marker's own *line-anchored* occurrence, so an earlier inline prose
    mention of the same marker can never satisfy 'the developer wrote something after it'."""
    lines = section.splitlines()
    for index, line in enumerate(lines):
        if not line.strip().startswith(marker):
            continue
        trailing = line.strip()[len(marker):].strip()
        if trailing:
            return True
        for following in lines[index + 1 :]:
            if following.lstrip().startswith("#"):
                break
            if following.strip():
                return True
        return False
    return False
```

Add a control asserting the inline-then-empty document above classifies `DEFECT`.

---

### CR-03: `_section_one_rows` silently drops a malformed row, so a section-1 row that omits its Bound command column is never reported unattributed

**File:** `tests/test_governance_coverage_certification_recommendation.py:117-118` (and `119`)

**Issue:**

```python
        if len(cells) < 3:
            continue
```

A section-1 row written `| Fact | Measured |` — the exact shape of a row that states a figure with
no command a reader can re-run — parses to two cells and is **discarded**, never handed to
`_row_names_a_bound_command`. The gate's stated property (module docstring §2, line 12: "Every row
of the document's section 1 names the bound command it was measured with") is therefore not
enforced against precisely the rows most likely to violate it. Confirmed by execution against a
synthetic section 1 of six good rows plus one column-dropping row:

```
rows parsed: 6 ['F0','F1','F2','F3','F4','F5']    # F-UNATTRIBUTED vanished
unattributed found: []                            # gate green
```

`_is_table_separator_row` (line 94) compounds it: `all(...)` over an empty generator is `True`, so a
row of entirely blank cells `|  |  |  |` is also classified a separator and dropped
(`blank row parsed count: 6`).

The `>= 6` floor does not compensate — the real document has **12** section-1 rows, so up to six can
be dropped this way and the gate still passes. The non-vacuity control at lines 187-196 tests only
the *too-few-rows* direction, never the *silently-dropped-row* direction.

**Fix:** report malformed rows instead of discarding them.

```python
    malformed: list[str] = []
    for line in section_lines:
        if not line.strip().startswith("|"):
            continue
        cells = _split_table_row(line)
        if _is_table_separator_row(cells) and any(cell.strip() for cell in cells):
            continue
        if len(cells) < 3 or not any(cell.strip() for cell in cells):
            malformed.append(line.strip())
            continue
        if cells[0].strip().lower() == "fact" and cells[1].strip().lower() == "bound command":
            continue
        data_rows.append((cells[0].strip(), cells[1].strip(), cells[2].strip()))

    if malformed:
        raise AssertionError(f"section 1 holds malformed table row(s): {malformed}")
```

Note the reordering: the separator test must run before the width test and must require at least
one non-blank cell, or an all-blank row still escapes. Add a control asserting `_section_one_rows`
raises for a document whose section 1 carries a two-cell row.

---

### CR-04: `_cell_citations` discards every `path::test_name` written inside a command span, so an invented enforcing check in that form is never resolved

**File:** `tests/test_governance_coverage_phase_seven_security.py:193-197` (spans built at
`162-173`)

**Issue:** Any token lexically inside a backtick span whose first word is `git`, `pytest`, or the
pinned interpreter is skipped outright (line 197-198). The docstring at lines 188-190 calls these
"shell-command citations, classified separately" — but they are not classified separately as
*citations*; they are never resolved at all. `_row_enforcement_kind` only sees the row-level
`"command"` verdict, and `test_every_phase_seven_security_test_citation_resolves` never receives
the name.

The result: a mitigation cell can name a test function that **does not exist**, and D13-02's
resolver — the gate built specifically to catch that — never looks at it. Confirmed by execution:

```
cell = 'enforced by `./.venv/Scripts/python.exe -m pytest -q ' \
       'tests/test_stream_portfolio_reader.py::test_a_control_that_was_never_written -x` staying green'

_cell_citations(cell, stems)  -> frozenset()   # nothing extracted, nothing resolved
_row_enforcement_kind(row)    -> 'command'     # row credited as enforced
```

This is not hypothetical in the live register. Two genuine, resolvable citations are already inside
the hole today — measured directly against `07-SECURITY.md`:

```
raw test_* tokens in mitigation cells (minus stems/globs): 73
extracted by _cell_citations:                              71
dropped by the command-span exclusion:
  test_no_real_credential_or_key_material_in_the_repository
  test_suite_wide_network_capable_imports_are_confined
```

Both are cited in `T-7-13`'s `07-10` block as `"tests/test_aa4_suite_offline.py::test_..."`
arguments to a pytest command. They resolve, so nothing is red — but the gate is not what proved
that, and a third name in the same position that did *not* resolve would be equally invisible.

**Fix:** extract `path::name` pairs from inside command spans too, and resolve them; keep the span
exclusion only for the *classification* decision, which is what the docstring actually justifies.

```python
_COMMAND_ARG_CITATION_PATTERN: Final[re.Pattern[str]] = re.compile(
    rf"(?P<file>{_FILE_PATH_PATTERN})::(?P<name>test_[a-z0-9_]+)"
)


def _command_span_citations(cell_text: str) -> frozenset[tuple[str | None, str]]:
    """`path::name` pairs passed as arguments to a command citation. These are real citations of
    real functions -- the command form is a classification fact, not a licence to skip resolving
    the name it names."""
    found: set[tuple[str | None, str]] = set()
    for start, end in _command_backtick_spans(cell_text):
        for match in _COMMAND_ARG_CITATION_PATTERN.finditer(cell_text[start:end]):
            found.add((match.group("file"), match.group("name")))
    return frozenset(found)
```

Union this into `_cell_citations`' return value, and add a control leg asserting an invented name
written as a pytest argument is reported unresolved.

---

### CR-05: `_cell_has_command_citation` credits any backticked `git`/`pytest` string, including one that asserts nothing, so a row naming no control classifies `"command"`

**File:** `tests/test_governance_coverage_phase_seven_security.py:162-173`, `219-222`, used at
`436-437`

**Issue:** The detector's whole test is *"a backtick span whose first token is `git`, `pytest`, or
the interpreter exists somewhere in this cell"*. It checks neither that the command **enforces**
anything nor that an assertion is attached to it. A cell that names a command as the *threat*
rather than as the control classifies `"command"` and passes D13-04's fail-closed rule. Confirmed
by execution:

```
cell = 'The risk is that a stray `git clean -fd` would destroy the worktree; nothing prevents it.'
_row_enforcement_kind(row(cell)) -> 'command'
```

That row names no control at all. Under `CLAUDE.md` it is precisely a `mitigate` row with no named
enforcing check — "a description of an intention, and it must not be written" — and this gate,
whose stated job is to make exactly that detectable, passes it.

The live register already contains the weaker form of this. `T-7-34` classifies `"command"` on
`` `git status --porcelain` ``, which `07-SECURITY.md`'s own Verification Method (line 248)
describes as *"a one-time Task-3 attestation from `07-03`, **not independently re-runnable
today**"*. `CLAUDE.md` § "What satisfies the rule" requires "**A named command with its
assertion**"; a historical, non-re-runnable attestation satisfies neither half, and the gate
credits it.

**Fix:** require the command citation to carry an adjacent assertion, and exclude spans introduced
as risks rather than controls.

```python
_COMMAND_ASSERTION_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"exits?\s+0|prints?\s+0|stays?\s+green|passes|is unchanged|shows",
    re.IGNORECASE,
)


def _cell_has_command_citation(cell_text: str) -> bool:
    """`True` only when a `git`/`pytest`/interpreter backtick span is followed, within its own
    sentence, by the assertion it is claimed to make -- `CLAUDE.md` requires 'a named command
    *with its assertion*', so a command named as a threat rather than as a control is not one."""
    for _, end in _command_backtick_spans(cell_text):
        trailing = cell_text[end : end + 120].split(";")[0]
        if _COMMAND_ASSERTION_PATTERN.search(trailing):
            return True
    return False
```

Then add a control leg asserting the `git clean -fd` risk-mention row classifies `"unclassified"`,
and record `T-7-34` in `07-SECURITY.md`'s `## Findings` as declared-unclassifiable (its command is
not re-runnable) if that reclassification turns the main gate red.

---

### CR-06: per-plan mitigation cells are aggregated into one register row, so a plan block naming no control is undetectable

**File:** `tests/test_governance_coverage_phase_seven_security.py:417-438`, `468-481`

**Issue:** `07-SECURITY.md` transcribes **91 plan-time register rows** into **53 table rows**,
concatenating each plan's verbatim mitigation cell inside one `Mitigation Plan` cell separated by
`<br><br>` (see the register's own note at line 89-91: *"every plan's own cell is transcribed
verbatim below, labelled by plan"*). `_row_enforcement_kind` classifies the concatenation as a
single unit, and `any(...)` at line 434 means **one** citation anywhere in the aggregate satisfies
the whole row.

Confirmed by execution: a row whose first nine plan blocks name no control whatsoever, and whose
tenth cites one resolvable test, classifies `"test"`:

```
mit = '**07-01:** no control is named at all <br><br> ' * 9 + '**07-10:** `tests/....py::test_real`'
_row_enforcement_kind(row(mit)) -> 'test'
```

`T-7-13` alone carries ten plan blocks; `T-7-01`, `T-7-07`, `T-7-17`, `T-7-24`, `T-7-38` and others
carry three to five. 38 of the register's 91 plan-time mitigation cells are therefore never
individually subjected to D13-04's rule. `CLAUDE.md`'s rule is per-cell — "**every row's
Mitigation Plan cell** must either name the executable check that enforces it, or carry `accept`" —
and this gate enforces it per distinct threat identifier instead. That is the Phase 1 failure shape
exactly: an unenforced mitigation ships beneath a green gate.

**Fix:** split each aggregate cell on its per-plan delimiter and classify each block, so the gate's
granularity matches the register's own accounting.

```python
_PLAN_BLOCK_PATTERN: Final[re.Pattern[str]] = re.compile(r"\*\*(?P<plan>07-\d{2}):\*\*")


def _plan_blocks(mitigation_cell: str) -> tuple[tuple[str, str], ...]:
    """Each `**07-NN:**`-labelled block of an aggregate mitigation cell, as `(plan, text)`. A cell
    with no plan labels is one block, labelled by the row's own single `Plans` entry."""
    marks = list(_PLAN_BLOCK_PATTERN.finditer(mitigation_cell))
    if not marks:
        return (("", mitigation_cell),)
    bounds = [m.start() for m in marks] + [len(mitigation_cell)]
    return tuple(
        (marks[i].group("plan"), mitigation_cell[bounds[i] : bounds[i + 1]])
        for i in range(len(marks))
    )
```

Classify every `(row_id, plan)` pair, and make
`test_every_phase_seven_register_row_is_one_of_the_three_enforcement_kinds` compare the
per-`(row, plan)` unclassified set against `07-SECURITY.md`'s Findings. Expect the total to be 91,
matching the register's own frontmatter (`threats_total: 91`) — which today it does not (see
WR-01).

---

## Warnings

### WR-01: `_enforcement_kind_census` cannot re-derive the split its own docstring promises to plan `13-03`

**File:** `tests/test_governance_coverage_phase_seven_security.py:441-450`

**Issue:** The docstring states the census is "*exposed so plan `13-03` can re-derive the measured
split rather than quote it from this file's own commit*". `07-SECURITY.md`'s recorded measured
split (line 245, and its Headline at 45-52) is **80 test / 2 command / 8 accept / 1 unclassifiable
= 91**. The census returns:

```
table rows: 53
census: {'test': 47, 'command': 3, 'accept': 2, 'unclassified': 1}
```

Different denominator (53 vs 91) *and* different per-kind values (command 3 vs 2, accept 2 vs 8).
Nothing in this file reconciles them, so a reader of `13-03`'s record who follows the docstring's
instruction re-derives numbers that contradict the register they are meant to confirm. Either
per-plan granularity (CR-06) or an explicit, documented statement of the denominator is required.

**Fix:** after implementing CR-06 and WR-03, assert the census against the register's own
frontmatter rather than leaving it unpinned:

```python
    assert census == {"test": 80, "command": 2, "accept": 8, "unclassified": 1}, (
        f"census {census} no longer matches 07-SECURITY.md's recorded split "
        f"(frontmatter mitigate_rows/accept_rows and the Headline)"
    )
```

---

### WR-02: the census "non-vacuity" assertion is a tautology

**File:** `tests/test_governance_coverage_phase_seven_security.py:534-538`

**Issue:** The test's docstring claims a sixth leg proving "*the real register's own census is
non-vacuous*". The assertion is:

```python
    assert sum(census.values()) == real_row_count
```

`_row_enforcement_kind` returns one of exactly the four keys `_enforcement_kind_census`
pre-initialises, and the loop increments exactly one key per row. `sum(census.values()) ==
len(rows)` is therefore unconditionally true for every possible register, every possible
classifier bug, and every possible document. It cannot fail. It is presented as a control and is
not one — the same class of defect `CLAUDE.md` records for Phase 1's unwritten gates.

**Fix:** assert something falsifiable.

```python
    assert census["test"] > 0 and census["accept"] > 0 and census["command"] > 0, (
        f"census {census} has an empty kind -- the classifier is not exercising all three kinds "
        f"against the real register"
    )
    assert census == EXPECTED_CENSUS, f"register split moved: {census} != {EXPECTED_CENSUS}"
```

---

### WR-03: `disposition == "accept"` exact-matches, so a compound disposition is silently mis-classified

**File:** `tests/test_governance_coverage_phase_seven_security.py:427-429`

**Issue:** Line 427-429 compares the lowered cell to the literal `"accept"`. The live register's
`T-7-21` row carries `accept / mitigate` (accept in `07-04`/`07-05`, mitigate in `07-06` — see
Finding 3 at line 205), which fails the equality and falls through to the citation branch,
classifying `"test"`. The two genuinely accepted plan occurrences recorded as **AR-3** in the
Accepted Risks Log are therefore invisible to the classifier, and the census reports 2 accept rows
against the register's recorded 8. Measured:

```
'accept / mitigate' -> 'unclassified'   (with no citation in the cell)
'Accept'            -> 'accept'
'accepted'          -> 'unclassified'
```

The `accepted` and `accept (see AR-1)` forms fail closed, which is safe; the compound form produces
a *wrong classification*, which is not.

**Fix:**

```python
    disposition_cell = row_cells[_column_index(header, "Disposition")].strip().lower()
    dispositions = {part.strip() for part in re.split(r"[/,]", disposition_cell) if part.strip()}
    if dispositions == {"accept"}:
        return "accept"
    if "accept" in dispositions:
        # A compound disposition cannot be classified as one kind at row granularity; see CR-06.
        return "unclassified"
```

---

### WR-04: a declared Finding converts an unresolvable citation into `"test"` enforcement

**File:** `tests/test_governance_coverage_phase_seven_security.py:433-435`

**Issue:** `if any(name in collected or name in declared for _, name in citations)` treats a name
that exists **only** as a declared-unresolvable Finding as satisfying the `"test"` kind. Combined
with `test_every_phase_seven_security_test_citation_resolves` (which passes when
`unresolved == declared`), a register can name an enforcing check that does not exist, declare it
in `## Findings`, and both gates go green with the row classified as test-enforced. The escape
hatch is prose-satisfiable: writing a Finding paragraph containing the substring `unresolv` and the
name is sufficient.

`declared` is empty today (measured: `declared unresolvable: []`), so there is no live exposure —
but this is the mechanism, and it is the one `CLAUDE.md` § "What does not satisfy it" names first.

**Fix:** a declared Finding should suppress the *resolution* failure, not manufacture an
*enforcement* kind.

```python
    if any(name in collected for _, name in citations):
        return "test"
    if any(name in declared for _, name in citations):
        # A declared-unresolvable citation is a known gap, not an enforcing check.
        return "unclassified"
```

`07-SECURITY.md` must then declare such a row in its unclassifiable Findings as well as its
unresolved ones — which is the correct governance record.

---

### WR-05: the anti-fabrication sweep is effectively single-file, and its docstring says otherwise

**File:** `tests/test_governance_coverage_certification_recommendation.py:320-330`, `441-456`

**Issue:** `test_no_phase_thirteen_summary_claims_a_ruling_without_the_verbatim_marker` documents
itself as sweeping "**every** `*-SUMMARY.md` in `PHASE_DIR`". `_claims_ruling_without_verbatim_marker`
returns `False` immediately when `_ruling_section` is `None`, i.e. whenever the document does not
contain the exact 118-character `RULING_HEADING` string. Measured over the real directory:

```
13-01..13-08-SUMMARY.md  heading=False   -> swept: False (unconditionally)
13-09-SUMMARY.md         heading=True    -> swept: False
```

Eight of nine files are examined and pass without any content being inspected. An approval
fabricated in `13-05-SUMMARY.md` under any other heading — or under a near-miss of this one — is
invisible. `RULING_HEADING` additionally contains a U+2014 em dash and a long parenthetical; any
whitespace, dash, or wording drift silently disables both this sweep and the DEFECT check for the
affected file.

The one live checkpoint record is protected by the first loop of
`test_the_phase_thirteen_ruling_record_classifies_into_exactly_one_state` (a drifted heading in
`13-09-SUMMARY.md` yields DEFECT, which is loud), so the exposure is confined to non-checkpoint
SUMMARYs. It is still wider than the docstring admits.

**Fix:** sweep the whole document for the fabrication shape, and use the ruling section only to
scope the *exemption*:

```python
def _claims_ruling_without_verbatim_marker(text: str) -> bool:
    """Whether `text` asserts an approval anywhere, without `VERBATIM_MARKER` opening a line
    somewhere in the same document. Not scoped to `RULING_HEADING`: a fabricated ruling recorded
    under a drifted or absent heading is the same defect, and scoping to an exact heading string
    is what would let it through."""
    lower = text.lower()
    if not any(word in lower for word in _APPROVAL_ASSERTION_WORDS):
        return False
    return not _marker_line_present(text, VERBATIM_MARKER)
```

If that over-fires on ordinary SUMMARY prose (it will — `accepted` and `approv` occur in normal
technical writing), scope it instead to any `## `-level section whose heading contains
`Checkpoint`, and add a control asserting a fabricated approval under `## Checkpoint — something
else entirely` fires.

---

### WR-06: no row-width validation before positional cell indexing

**File:** `tests/test_governance_coverage_phase_seven_security.py:99-104`, `139-141`, `417-438`

**Issue:** `_mitigation_cell` and `_row_enforcement_kind` index `row_cells` by header-derived
position with no assertion that the row has the same number of cells as the header. All 53 live
rows currently have exactly 7 (measured: `cell-count distribution: Counter({7: 53})`), so nothing
is broken today. But an unescaped `|` introduced into any cell during a future register edit
shifts every subsequent cell — silently truncating the mitigation cell (dropping citations) or
raising a bare `IndexError` with no diagnostic. For a document whose entire premise is
verbatim transcription of prose that routinely contains shell pipelines, this is a live
maintenance hazard, and the escaping convention is enforced nowhere.

**Fix:** in `_register_rows`, before returning:

```python
    rows = tuple(_split_table_row(line) for line in lines)
    width = len(_header_cells(document_text))
    ragged = [row[0] for row in rows if len(row) != width]
    assert not ragged, (
        f"register row(s) do not have the header's {width} cells -- an unescaped `|` shifts every "
        f"later cell and silently truncates the Mitigation Plan: {ragged}"
    )
    return rows
```

---

### WR-07: `_FILE_PATH_PATTERN` permits `..`, and the resolver reads whatever path the document names

**File:** `tests/test_governance_coverage_phase_seven_security.py:146`, `324-326`

**Issue:** `_FILE_PATH_PATTERN = r"tests/[A-Za-z0-9_./-]+\.py"` admits `.` and `/` without
restriction, so `tests/../../anywhere/x.py` matches. `test_every_phase_seven_security_test_citation_resolves`
then does `REPO_ROOT / file` and `candidate_path.read_text(...)` on it. Confirmed:

```
_cell_citations('see `tests/../../etc/foo.py::test_x`', stems)
  -> frozenset({('tests/../../etc/foo.py', 'test_x')})
```

The input is a repository-controlled planning document, so the practical risk is low, and the
outcome is a read plus an `ast.parse` — not execution. But a gate that treats a document as
untrusted input (which is the entire premise: the document may be wrong or adversarially authored)
should not let that document select an arbitrary filesystem path to open.

**Fix:**

```python
_FILE_PATH_PATTERN: Final[str] = r"tests/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*\.py"
```

and, at the read site:

```python
        candidate_path = (REPO_ROOT / file).resolve()
        assert candidate_path.is_relative_to(TESTS_DIR), (
            f"cited file {file} resolves outside tests/: {candidate_path}"
        )
```

---

### WR-08: `_row_enforcement_kind` mixes injected and ambient dependencies, weakening its own synthetic controls

**File:** `tests/test_governance_coverage_phase_seven_security.py:417-438`, `484-538`

**Issue:** The function accepts `module_stems` and `collected` as parameters but sources
`_real_header_cells()` (line 426) and `_declared_unresolvable(_security_document_text())`
(line 433) from module-level real-document state. Consequences:

1. The six "synthetic" rows in
   `test_the_enforcement_kind_classifier_fires_on_each_kind_and_on_none_of_them` are 7-tuples whose
   positions are interpreted using the **real** register's column order. If `07-SECURITY.md`'s
   header is ever reordered, every synthetic control silently starts asserting about different
   cells, and the failures that result will be attributed to the classifier rather than the fixture.
2. A synthetic row is classified against the real document's Findings, so adding a Finding to
   `07-SECURITY.md` can change what a synthetic control means.
3. The function cannot classify a row from any other document, which forecloses the obvious
   negative-control shape (a whole synthetic register).

**Fix:** pass the header and the declared set explicitly, defaulting to the real document only at
the two real call sites (`_enforcement_kind_census`, `_unclassified_row_ids`), and build the
synthetic rows against a synthetic header declared in the test body.

---

### WR-09: the whole gate errors if `07-SECURITY.md` ever carries zero Findings

**File:** `tests/test_governance_coverage_phase_seven_security.py:228-235`, `254-268`, `271-284`

**Issue:** `_declared_unresolvable` calls `_section_text(document_text, "## Findings")`, which
asserts the heading exists, then `_finding_subsections`, which asserts at least one
`### Finding N` heading exists. `_declared_unresolvable` is called by `_row_enforcement_kind` for
**every row**, so a clean register — one with no findings at all, which is the desirable end state
— makes both Task 1 and Task 2 gates raise `AssertionError: no '### Finding N' subsections
found -- vacuous derivation`. The failure message names vacuity, but the condition is "the register
has nothing to declare", which is the opposite of a defect.

**Fix:** distinguish "the section is missing" (loud) from "the section is empty" (fine).

```python
def _finding_subsections(findings_section_text: str) -> tuple[str, ...]:
    """...Returns an empty tuple when the section exists but declares no findings -- a clean
    register is a valid state, distinct from a renamed or deleted `## Findings` heading, which
    `_section_text` already fails on."""
    headings = list(_FINDING_HEADING_PATTERN.finditer(findings_section_text))
    if not headings:
        return ()
```

The `unresolved == declared` and `unclassified == declared` equalities then still bind against the
empty set, which is the correct behaviour.

---

### WR-10: `NOT_PERFORMED_MARKER` is matched as an unanchored substring, so a quoted developer response can flip RULED to DEFECT

**File:** `tests/test_governance_coverage_certification_recommendation.py:307`

**Issue:** `has_not_performed = NOT_PERFORMED_MARKER in section` — plain substring, deliberately
unanchored (the asymmetry is documented at lines 266-273 and is correct in intent). The consequence
is that a genuine verbatim developer response that *quotes* the phrase — e.g. "don't record this as
RULING NOT PERFORMED, I'm approving it" — sets both flags, and without `PARTIAL RULING` the record
classifies **DEFECT**. That is fail-closed and therefore not a Critical, but it corrupts the report:
a genuinely-performed checkpoint is reported as a malformed record, and `CLAUDE.md` § "Never
re-open a genuinely-performed checkpoint" makes that an expensive false positive to adjudicate.

This file's own history is the evidence that marker strings leak into swept surfaces:
`13-CERTIFICATION-RECOMMENDATION.md:38` records exactly such a self-inclusion in
`13-08-SUMMARY.md`, and the phase brief records three occurrences.

**Fix:** exclude the verbatim response's own block from the `NOT_PERFORMED_MARKER` scan, or require
the marker to open a line that is not inside the verbatim block:

```python
    verbatim_start = section.find(VERBATIM_MARKER)
    scannable = section if verbatim_start < 0 else section[:verbatim_start] + _after_block(section)
    has_not_performed = NOT_PERFORMED_MARKER in scannable
```

At minimum, add a control documenting the behaviour so a future adjudicator recognises it.

---

### WR-11: the checkpoint-plan set is hard-coded twice, contradicting the docstring that says it is derived

**File:** `tests/test_governance_coverage_certification_recommendation.py:388-391`, `404-407`

**Issue:** `_checkpoint_plans`' docstring states it is "*derived from the directory, never
hard-coded to a single plan number*". Both
`test_phase_thirteen_contains_at_least_one_checkpoint_plan` and
`test_the_phase_thirteen_checkpoint_plan_detector_ignores_a_prose_mention_and_finds_real_plan`
then assert `== ["13-09-PLAN.md"]` — the identical hard-coded expectation, duplicated verbatim
including its assertion message. A future plan `13-10` carrying a checkpoint fails both tests as a
*gate defect* rather than being classified, which is the wrong failure: the correct behaviour is to
classify the new plan's SUMMARY too.

**Fix:** keep the non-vacuity assertion (`plans != []`) and the "contains the real plan" assertion,
and drop the exact-set pin:

```python
    assert plans != [], "no checkpoint:human-verify plan found under PHASE_DIR"
    assert "13-09-PLAN.md" in [path.name for path in plans], (
        f"the known checkpoint plan is absent from the derived set: {[p.name for p in plans]}"
    )
```

Remove the duplicate from the second test, which already exercises the detector in both directions
over `tmp_path`.

---

## Info

### IN-01: probable dead branch in the citation-binding condition

**File:** `tests/test_governance_coverage_phase_seven_security.py:212-214`

**Issue:** `bound = preceding.endswith("::") or (current_file is not None and
preceding.endswith(current_file))`. The second disjunct requires the text immediately before a
`test_[a-z0-9_]+` match to end with a full `tests/....py` path with no separator — but
`_FILE_PATH_PATTERN` is greedy over `[A-Za-z0-9_./-]`, so a path directly abutting a `test_` token
is consumed as part of the path match. No live citation exercises it (69 of 73 bound, all via
`::`), and none of the six control legs covers it.

**Fix:** delete the disjunct, or add a control leg that demonstrates the form it is meant to catch.

### IN-02: `PHASE_DIR` / `PHASE_THIRTEEN_DIR` aliasing makes monkeypatching partial

**File:** `tests/test_governance_coverage_certification_recommendation.py:52-54`, `425`

**Issue:** `PHASE_DIR = PHASE_THIRTEEN_DIR` are two names for one path. `_checkpoint_plans` reads
`PHASE_DIR`; `_phase_thirteen_governance_record_documents` reads `PHASE_THIRTEEN_DIR`. The
monkeypatch at line 425 redirects only the former, so any future test that expects to redirect "the
phase directory" will silently still sweep the real tree.

**Fix:** use one name, and monkeypatch it.

### IN-03: `_COMMAND_FIRST_TOKENS` omits command forms the live register actually uses

**File:** `tests/test_governance_coverage_phase_seven_security.py:151`

**Issue:** The allowlist is `("git", "pytest", "./.venv/Scripts/python.exe")`. `07-SECURITY.md`
names `grep`-based enforcing checks in `T-7-15`, `T-7-38` and `T-7-46` (e.g. ``grep -c "def
assert_pure\|def import_closure"`` printing 0). Those rows also cite tests, so they classify
`"test"` and nothing is red today — but a future row whose only control is a `grep` gate would
classify `"unclassified"`. That direction is fail-closed and therefore safe; it is recorded so the
narrowness is a known choice rather than an oversight.

**Fix:** document the allowlist's exhaustiveness in the module docstring, or widen it and rely on
CR-05's assertion requirement to keep it honest.

### IN-04: `lru_cache(maxsize=None)` keyed on full document text

**File:** `tests/test_governance_coverage_phase_seven_security.py:271`

**Issue:** `_declared_unresolvable` memoises on the entire `07-SECURITY.md` string (~40 KB) with no
bound. The real call site passes the same cached object every time, and the tests pass a handful of
synthetics, so growth is trivial — but an unbounded cache keyed on arbitrary caller-supplied text
is a shape worth avoiding in a helper that is public to the module.

**Fix:** `@lru_cache(maxsize=8)`.

### IN-05: two untyped parameters in an otherwise fully annotated module

**File:** `tests/test_governance_coverage_certification_recommendation.py:395`

**Issue:** `def test_..._finds_real_plan(tmp_path, monkeypatch) -> None:` — every other function in
both files annotates its parameters and return type.

**Fix:** `tmp_path: Path, monkeypatch: pytest.MonkeyPatch`.

### IN-06: interpreter prefix has no trailing delimiter

**File:** `tests/test_governance_coverage_certification_recommendation.py:59`, `134-140`

**Issue:** `_ALLOWED_BOUND_COMMAND_PREFIXES = ("./.venv/Scripts/python.exe", "git ")`. The `git`
entry carries a trailing space so `github-something` cannot match; the interpreter entry does not,
so a cell reading `./.venv/Scripts/python.exeX` would be accepted. Cosmetic asymmetry, no live
instance.

**Fix:** compare on the first whitespace-delimited token rather than on prefixes.

---

_Reviewed: 2026-09-07_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
