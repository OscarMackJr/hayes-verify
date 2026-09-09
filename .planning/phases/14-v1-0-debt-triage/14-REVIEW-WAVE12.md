---
phase: 14-v1-0-debt-triage
reviewed: 2026-09-08T00:00:00Z
depth: standard
files_reviewed: 3
files_reviewed_list:
  - tests/test_governance_coverage_phase_fourteen_checkpoint.py
  - tests/test_governance_coverage_phase_fourteen_debt_closure.py
  - tests/test_aa4_evidence_contract.py
findings:
  critical: 5
  warning: 10
  info: 3
  total: 18
status: issues_found
---

# Phase 14 (Wave 12): Code Review Report

**Reviewed:** 2026-09-08
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

Wave 12's fence repair is real: `_FENCE_OPEN_RE` now admits an info string on the opener, the
closer is genuinely restricted to a bare run of the same character at >= the opening length,
`classify_checkpoint_section` unfences the section body before classifying, and both
`_FENCE_SPEC_CASES` tables drive their own module's mask. I confirmed the orchestrator's four
verified facts and did not re-report them.

What I found instead is that the *repair* is sound while the *proof of the repair* is not, and that
the repair was scoped to fenced code blocks only — leaving CommonMark's other code-block form
completely unhandled.

Method: I loaded each test module by path with `./.venv/Scripts/python.exe` (no pytest session, no
`--basetemp` contention), established a green baseline in-process (checkpoint 9/9, debt-closure
12/12, zero failures), then ran five mutants of `_fenced_line_mask` against both suites and probed
the parsers with synthetic documents. Every finding below is a measurement, not a reading.

The headline results:

| Mutant of `_fenced_line_mask` | checkpoint suite | debt-closure suite |
|---|---|---|
| Closer may carry an info string (violates the "load-bearing" CommonMark rule both docstrings cite) | **survives** | **survives** |
| Two-character runs (` `` `, `~~`) count as fence delimiters | **survives** | **survives** |
| Backtick opener's info string may contain backticks | **survives** | **survives** |
| Bare-only opener (revert GC-01) | killed by 3 | killed by 2 |
| Mask nothing at all (fence-blind) | killed by 4 | killed by 4 |

Three of the five properties the modules' own docstrings assert are enforced by no test in either
file. Separately, one leg in each of the two `..._handles_every_fence_delimiter_form` tests — the
"indented fence" leg — passes *identically with fence awareness fully disabled*, which is this
phase's signature defect (GC-03's class) surviving into the round that claims to have removed its
last instance.

---

## Narrative Findings (AI reviewer)

## Critical Issues

### GD-01: An indented (4-space) code block illustrating a ruling still fabricates `RULED`

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:229-296` (`_fenced_line_mask`, `_unfenced_text`), consumed at `:198` and `:354`
**Severity:** BLOCKER

**Issue:** `_fenced_line_mask` masks *fenced* code blocks only. CommonMark's other code-block form —
an indented code block, four spaces or a tab — is not masked at all, and `_marker_line_present` /
`_has_nonempty_response_after` both `.strip()` each line before matching. An illustration of a
completed ruling written as an indented block is therefore read as a genuine ruling.

Measured, against the live module:

```
## Task 3 -- Checkpoint Status

This checkpoint has NOT been put to the developer. A completed record looks like:

    RULED

    DEVELOPER RESPONSE (VERBATIM):
    approved, ship it

End of illustration.
```

`_checkpoint_sections` -> 1 section; `classify_checkpoint_section` -> **`RULED`**.
The byte-for-byte equivalent written with a bare ``` fence correctly raises
`malformed checkpoint section`.

This is CR-01 / GC-02 exactly, reached through the indentation path instead of the fence path. It is
unguarded in both directions: `test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response`
only reports sections that classify `DEFECT`, so a fabricated `RULED` produces a green gate and no
output at all. Neither module docstring mentions indented code blocks, and no test exercises the
shape.

Latency, stated honestly: I swept all 24 `.md` files in the phase directory for an indented line
opening with a state marker. The only hit is `14-09-PLAN.md:75` (`    RULED_MARKER = "RULED"`), which
is not a SUMMARY and which GC-13's `(?![A-Za-z0-9_])` lookahead blocks anyway. The vector is live but
not yet exercised by the corpus.

**Fix:** Extend the mask to indented code blocks, or refuse to strip indentation before marker
matching. The second is cheaper and fail-closed. In `_marker_line_present`:

```python
def _marker_line_present(text: str, marker: str) -> bool:
    # An indented code block (4+ spaces / a tab) is CommonMark code, not a record line --
    # the same guarantee _fenced_line_mask gives the fenced form (GD-01).
    pattern = re.compile(rf"^ {{0,3}}{re.escape(marker)}(?![A-Za-z0-9_])")
    return any(pattern.match(line.rstrip()) for line in text.splitlines())
```

and apply the same 0-3 space bound in `_has_nonempty_response_after`'s marker scan (`:151`) and its
`_FIELD_MARKERS` paragraph terminator (`:160-164`). Add a negative-control leg driving the fixture
above through `classify_checkpoint_section` and asserting `"DEFECT"`, plus the converse leg proving a
real unindented ruling beside an unrelated indented block still classifies `RULED`.

---

### GD-02: The "indented fence" leg is vacuous in **both** `..._handles_every_fence_delimiter_form` tests

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:754-764` (leg 4); `tests/test_governance_coverage_phase_fourteen_debt_closure.py:904-911` (leg 4)
**Severity:** BLOCKER

**Issue:** Both leg 4s indent their impostor by four spaces. Both parsers match their candidate
pattern against the **raw**, unstripped line — `_HEADING_RE` is `^(#{1,6})\s+` (`checkpoint:122`) and
`_ROW_LINE_PATTERN` is `^\| V1-\d\d \|` (`debt_closure:67`). An indented `## ...` heading and an
indented `| V1-91 | ... |` row are therefore invisible to the scanner *whether or not the fence mask
exists*. The legs prove nothing about indented fences.

Measured, with `_fenced_line_mask` replaced by `lambda lines: [False] * len(lines)`:

- checkpoint leg 4 fixture -> 1 section (assertion expects 1: **passes with fence awareness off**)
- debt-closure leg 4 fixture -> `['V1-01']` (assertion expects `['V1-01']`: **passes with fence
  awareness off**)
- debt-closure leg 4 fixture, scanned raw for row-shaped lines: **1**, not 2 — the impostor was
  never a candidate

Note that leg 1 in each test carries an explicit non-vacuity setup assertion
(`raw_row_shaped_lines == 2`, `leg1_doc.count(heading) == 2`) and leg 4 carries none — and leg 1's
own style of setup assertion would not have saved leg 4 anyway, because `.count(heading)` counts the
indented copy too.

This is the defect class `14-REVIEW-GAPCLOSURE.md` GC-03 names, in the wave that claims to have
removed its last instance: a control asserting the right outcome for the wrong reason.

**Fix:** Give each leg 4 a setup assertion in the same shape leg 1 uses, then repair the fixture so
it can actually fail. In the debt-closure file:

```python
    # Leg 4 (indented info-string fence). The impostor row itself is NOT indented -- only the
    # fence delimiters are -- so _ROW_LINE_PATTERN would match it if the mask missed the fence.
    leg4_doc = f"{row_a}\n\n    ```markdown\n{impostor}\n    ```\n"
    assert sum(1 for line in leg4_doc.splitlines() if _ROW_LINE_PATTERN.match(line)) == 2, (
        "leg 4 setup (indented info-string fence): the fixture must contain two row-shaped lines "
        "when scanned without fence awareness, or the leg passes vacuously"
    )
    leg4_ids = [row[0] for row in _closure_rows(leg4_doc)]
    assert leg4_ids == ["V1-01"], ...
```

and symmetrically in the checkpoint file (indent only the ` ```markdown ` / ` ``` ` delimiter lines;
leave the quoted `## Task 3 -- Checkpoint Status` at column 0, and assert
`sum(1 for l in leg4_doc.splitlines() if _HEADING_RE.match(l)) == 3` before parsing).

---

### GD-03: The "closer must stay bare" rule — called load-bearing in both docstrings — is enforced by zero tests

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:240-251` (docstring) / `:280` (code); `tests/test_governance_coverage_phase_fourteen_debt_closure.py:110-117` (docstring) / `:135` (code)
**Severity:** BLOCKER

**Issue:** Both docstrings devote a paragraph to the closer asymmetry — *"the CommonMark rule and it
is load-bearing: widening the closer to accept an info string would let a line that never opened a
fence close one, which is exactly the inversion direction GC-01 exists to remove"*. The code does
implement it (`set(stripped) == {fence_char}`). **No test detects its removal.**

Measured: I replaced `_fenced_line_mask` in each module with a variant whose closer accepts
`_FENCE_OPEN_RE`-shaped lines (same char, length >= opener), i.e. an info-string closer, and ran
every test function in both files:

```
checkpoint suite:    9 tests run, 0 failures   <<< mutant survives >>>
debt-closure suite: 12 tests run, 0 failures   <<< mutant survives >>>
```

Why nothing catches it: every fixture and every `_FENCE_SPEC_CASES` row uses a bare closer, and the
only cases where a lenient closer would diverge — a nested inner delimiter that is *shorter* than
the opener — resolve identically under both rules because the length test still rejects them.

This is a direct violation of `CLAUDE.md` § "Threat models: a mitigation must name what enforces
it": a control asserted in prose, with no executable check, in a file whose entire purpose is to stop
exactly that pattern. It is also the third recurrence of the shape that produced waves 9, 10 and 12.

**Fix:** Add negative rows to `_FENCE_SPEC_CASES` in **both** modules (see GD-07 for the full set):

```python
    (
        "info_string_line_does_not_close_a_fence",
        ("```python", "content", "```ruby", "still inside", "```", "after"),
        (True, True, True, True, True, False),
    ),
    (
        "closer_of_the_other_character_does_not_close",
        ("```", "content", "~~~", "still inside", "```", "after"),
        (True, True, True, True, True, False),
    ),
```

The first row kills the lenient-closer mutant; the second kills the cross-character mutant (which
survives the checkpoint suite today — see GD-07).

---

### GD-04: The import-purity gate fails open on relative imports

**File:** `tests/test_aa4_evidence_contract.py:89-104` (`_import_targets`), `:513-522` (`test_module_does_not_import_contracts_or_any_first_party_module`)
**Severity:** BLOCKER

**Issue:** `_import_targets` handles `ast.ImportFrom` as `elif isinstance(node, ast.ImportFrom) and
node.module:` and records `node.module` verbatim, ignoring `node.level`. `aa4_evidence_contract.py`
lives *inside* the `hayes_verify` package, so a relative import is the most natural way anyone would
add the dependency this gate exists to forbid — and every relative form escapes it.

Measured against the live helper:

| source | detected? | `_import_targets` returns |
|---|---|---|
| `import hayes_verify.contracts` | CAUGHT | `['hayes_verify.contracts']` |
| `from hayes_verify import contracts` | CAUGHT | `['hayes_verify', 'hayes_verify.contracts']` |
| `from . import contracts` | **MISSED** | `[]` |
| `from .contracts import CONTRACTS_DIR` | **MISSED** | `['contracts', 'contracts.CONTRACTS_DIR']` |
| `from .provenance import build_provenance` | **MISSED** | `['provenance', 'provenance.build']` |

`from . import contracts` (level 1, `module is None`) is discarded by the truthiness guard and
contributes *nothing at all*. `from .contracts import X` contributes the bare name `contracts`, which
does not equal `hayes_verify` and does not start with `hayes_verify.`, so the offender filter at
`:517` misses it.

The file docstring at `:65-69` states the stakes: `hayes_verify.provenance` and
`github_collectors` *"pull `subprocess` into the closure Gate F-2 must prove clean"*. This gate
would report clean while that closure was breached. The mandatory non-vacuity control at `:521-522`
uses the absolute form only, so it cannot reveal the gap.

Latency, stated honestly: `aa4_evidence_contract.py` imports only `__future__`, `hashlib`, `json`,
`pathlib`, `typing`, `jsonschema` and `referencing` today. The gate is fail-open, not currently
breached.

**Fix:** Resolve relative imports to their absolute package names before filtering:

```python
def _import_targets(source_text: str, *, package: str = FIRST_PARTY) -> set[str]:
    tree = ast.parse(source_text)
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                targets.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            # level > 0 is a relative import; resolve it against the containing package so
            # `from . import contracts` and `from .contracts import X` are both visible (GD-04).
            base = package if node.level else ""
            module = f"{base}.{node.module}" if (base and node.module) else (node.module or base)
            if not module:
                continue
            targets.add(module)
            for alias in node.names:
                if alias.name != "*":
                    targets.add(f"{module}.{alias.name}")
    return targets
```

and extend the non-vacuity control to cover all three forms:

```python
    for synthetic in ("import hayes_verify.contracts\n",
                      "from . import contracts\n",
                      "from .provenance import build_provenance\n"):
        t = _import_targets(synthetic)
        assert {x for x in t if x == FIRST_PARTY or x.startswith(FIRST_PARTY + ".")}, synthetic
```

Note the same defect exists in the file this helper says it mirrors
(`tests/test_aa4_live_runtime_purity.py:88-107`); fixing it here without fixing it there leaves the
stronger claim unprotected.

---

### GD-05: The docstring asserts a "live regression pin" in `14-DEBT-CLOSURE.md` that does not exist

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:11-15`
**Severity:** BLOCKER

**Issue:** The module docstring states: *"`14-11` deliberately adds a fenced row-shaped line to
`14-DEBT-CLOSURE.md` as a live regression pin"*. It does not exist in the committed record.

Measured against `.planning/phases/14-v1-0-debt-triage/14-DEBT-CLOSURE.md` (356 lines):

- lines matching `_ROW_LINE_PATTERN` scanned **without** fence awareness: **19**
- lines matching `_ROW_CANDIDATE_PATTERN` without fence awareness: **19**
- rows returned by `_closure_rows` (with fence awareness): **19**
- masked lines: 51; masked lines containing the string `V1-`: exactly one, line 70, which is the
  arithmetic `− 9  already-closed-deliberately  (V1-06, ...)` — not a row-shaped line

If the pin existed, the raw count would exceed the parsed count. It does not. Corroborating: under
the fence-blind mutant, `test_the_closure_record_covers_all_nineteen_items` — the only test that
reads the real record's row count — **still passed**. WR-01's repair has no live corpus pin at all;
its entire proof is synthetic.

This is precisely the shape `CLAUDE.md` forbids: a mitigation whose named enforcing artifact was
never created. It is also the shape the phase's own security audit found three times in Phase 1
(T-1-19, T-1-22, T-1-07).

**Fix:** Either add the pin to `14-DEBT-CLOSURE.md` and assert it, or delete the claim. If added,
assert it rather than trusting it:

```python
def test_the_closure_record_carries_its_own_fenced_row_regression_pin() -> None:
    """The live corpus half of WR-01: without it, fence-blindness in this parser is caught only by
    synthetic fixtures, and the fence-blind mutant leaves the 19-row count test green (GD-05)."""
    lines = _closure_document_text().splitlines()
    fenced = _fenced_line_mask(lines)
    pinned = [ln for ln, is_fenced in zip(lines, fenced)
              if is_fenced and _ROW_CANDIDATE_PATTERN.match(ln)]
    assert pinned, (
        "14-DEBT-CLOSURE.md carries no fenced row-shaped line -- WR-01's live regression pin, "
        "which this module's own docstring claims exists, is absent"
    )
```

(Deleting the claim is the honest minimum; adding the pin is what makes
`test_the_closure_record_covers_all_nineteen_items` load-bearing against fence regressions.)

---

## Warnings

### GD-06: An indented code block containing a lone ``` line opens a phantom fence and swallows the rest of the document

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:270-283`; `tests/test_governance_coverage_phase_fourteen_debt_closure.py:125-138`
**Severity:** WARNING

**Issue:** `stripped = line.strip()` discards indentation entirely, so a ``` line that CommonMark
treats as *content of an indented code block* is read as a fence opener. If it is the only such line
in the block, the phantom fence stays open to end of document — the exact inversion GC-01 was written
to remove.

Measured:

```
# Doc

To open a fence you write:

    ```

## Task 3 -- Checkpoint Status

RULING NOT PERFORMED

no response was given this session.
```

mask -> `[F,F,F,F,T,T,T,T,T,T,T]`; `_checkpoint_sections` -> **0 sections**. A genuine, correctly
recorded checkpoint vanishes from the sweep. The identical construction in the closure parser drops a
real row: `['V1-01']` where `['V1-01', 'V1-02']` is correct.

The corpus is guarded today —
`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` catches the heading
case and the 19-row count catches the row case — which is why this is a WARNING and not a BLOCKER.
But `_FENCE_SPEC_CASES`'s `indented_info_string_fence` row *codifies the wrong rule as the declared
specification*, so a future correction would read as a spec violation.

**Fix:** Bound the opener's indentation to CommonMark's 0-3 spaces and record the change in the spec
table:

```python
_FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,})[^`]*$|^ {0,3}(~{3,}).*$")
```

matched against `line.rstrip()` rather than `line.strip()` (the closer test may keep stripping, since
a closer may be indented up to 3 spaces independently of its opener). Then replace
`indented_info_string_fence` with a 3-space case (still a fence) and add a 4-space case (not a
fence):

```python
    ("three_space_indented_fence", ("   ```python", "   content", "   ```", "after"),
     (True, True, True, False)),
    ("four_space_indent_is_code_not_a_fence", ("    ```", "after"), (False, False)),
```

### GD-07: The two `_FENCE_SPEC_CASES` tables are the same table, and neither contains a single negative case

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:366-414`, `:862-873`; `tests/test_governance_coverage_phase_fourteen_debt_closure.py:141-188`, `:845-856`
**Severity:** WARNING

**Issue:** Both docstrings claim independence — *"declared fresh in this module's own namespace ...
each module pins its mask against its own written specification rather than against its sibling's
copy"* and *"written fresh here, not copied from ... the same eight cases"*. Measured:

- case names: **identical, same order**
- expected masks: **identical**
- input line tuples: identical in every fence-relevant line; they differ only in the trailing
  non-fence sentinel string (`"heading"` vs `"row follows"`) and in the `no_fence_at_all` filler

Two identical tables written by one author are the same evidence counted twice — which is the exact
epistemic error `<measured_facts>` item 3 identified about the two byte-identical `_fenced_line_mask`
bodies, restated as a fix while the same structure is reproduced.

More materially, **all eight cases are positive**. There is no case asserting that some
delimiter-bearing line must *not* be treated as a fence. Consequence, measured across both suites:

| mutant | checkpoint | debt-closure |
|---|---|---|
| two-character runs (` `` `, `~~`) count as fences | **survives** | **survives** |
| backtick opener's info string may contain backticks (` ```a`b `) | **survives** | **survives** |
| closer may be the *other* fence character | **survives** | killed by 3 |
| closer may carry an info string | **survives** | **survives** (GD-03) |

The `three-or-more` bound and the "no backtick in a backtick info string" rule are both CommonMark
constraints the code implements and no test defends.

**Fix:** Add the negative rows from GD-03 plus:

```python
    ("two_backticks_are_not_a_fence", ("``", "content", "``", "after"),
     (False, False, False, False)),
    ("backtick_in_a_backtick_info_string_is_not_an_opener",
     ("```a`b", "content", "after"), (False, False, False)),
```

Then, to make the "independent copies" claim mean something, add one test in each module that
asserts the *other* module's table is not a substring-identical copy — or drop the independence
claim and state plainly that the duplication is for self-containment, not corroboration.

### GD-08: `_closure_rows` reports the wrong reason for a spacing-variant row, and still silently drops a mistyped ID

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:67-68`, `:223-229`
**Severity:** WARNING

**Issue:** `_ROW_CANDIDATE_PATTERN` (`^\|\s*V1-\d\d\s*\|`) is laxer about whitespace than
`_ROW_LINE_PATTERN` (`^\| V1-\d\d \|.*\|\s*$`, exactly one space each side). Any row with
nonstandard spacing therefore matches the candidate but not the row pattern and raises the
*terminator* message — naming a defect it does not have. Measured:

```
'|V1-05| item | accept | rationale |'      -> "row-shaped line missing its trailing pipe terminator"  (it has one)
'|  V1-05  | item | accept | rationale |'  -> "row-shaped line missing its trailing pipe terminator"  (it has one)
'| V1-05 | item | accept | rationale'      -> "row-shaped line missing its trailing pipe terminator"  (correct)
```

Separately, the docstring's promise that a malformed row *"**raises** ... rather than being silently
dropped"* does not hold for a mistyped ID: `| V1-5 | item | accept | rationale |` and
`| V1-020 | ... |` match neither pattern and vanish before any check sees them. Measured:
`| V1-5 | ... |` produces `"no V1-NN rows found ... vacuous derivation"`, i.e. the row simply did not
exist. The 19-row count test happens to catch the drop today; the raise the docstring promises does
not fire.

**Fix:** Widen the candidate to the ID shape rather than the exact-spacing shape, and split the two
failure reasons:

```python
_ROW_CANDIDATE_PATTERN = re.compile(r"^\|\s*V1-[\w-]+\s*\|")

    for line in unfenced_lines:
        if not _ROW_CANDIDATE_PATTERN.match(line) or _ROW_LINE_PATTERN.match(line):
            continue
        reason = ("missing its trailing pipe terminator"
                  if not line.rstrip().endswith("|")
                  else "does not use the canonical `| V1-NN | ... |` cell spacing or ID form")
        raise AssertionError(f"row-shaped line {reason}: {line!r}")
```

and add legs pinning each reason with its own `match=` pattern.

### GD-09: `_has_nonempty_response_after` does not apply GC-13's boundary rule that `_marker_line_present` does

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:151`, `:160-164` vs `:136`
**Severity:** WARNING

**Issue:** GC-13 repaired `_marker_line_present` to require `(?![A-Za-z0-9_])` after the marker.
`_has_nonempty_response_after` was not repaired: it uses bare `line.strip().startswith(marker)` both
to locate its own marker (`:151`) and to decide that a following line "opens a different field
marker" and therefore terminates the response paragraph (`:160-164`). The two functions now disagree
about what "a line opening a marker" means, and nothing records the divergence.

Measured consequence — a genuine ruling whose verbatim response opens with the word "RULED":

```
## Task 3 -- Checkpoint Status

RULED

DEVELOPER RESPONSE (VERBATIM):
RULED OUT the third option; approved the rest.
```

`_has_nonempty_response_after(..., VERBATIM_MARKER)` -> `False`; `classify_checkpoint_section` ->
`DEFECT`. `_marker_line_present` applied to that same response line -> `True`, i.e. the two helpers
give opposite answers about the same line.

The direction is fail-closed (a real ruling reported as malformed for a human to look at), which is
why this is a WARNING. But it is undocumented — unlike WR-02 and WR-10, which are both accepted
residuals with written rationales and pinning tests — so a reader has no way to tell it from an
oversight, and a future "consistency" edit could flip it fail-open.

**Fix:** Apply the same boundary rule to both scans and pin the behaviour:

```python
def _marker_line_re(marker: str) -> re.Pattern[str]:
    return re.compile(rf"^{re.escape(marker)}(?![A-Za-z0-9_])")
```

then use `_marker_line_re(marker).match(line.strip())` at `:151` and
`_marker_line_re(other_marker).match(stripped_following)` at `:160-164`. Add a leg to
`test_the_verbatim_response_scan_is_first_occurrence_only_and_fails_closed` asserting the fixture
above classifies `"RULED"` (post-fix) — or, if the residual is deliberately kept, a leg asserting
`"DEFECT"` with a comment naming it as an accepted residual in the same shape WR-02 uses.

### GD-10: `test_evidence_schema_matches_the_contract_freeze_pin`'s "inline non-vacuity control" proves nothing

**File:** `tests/test_aa4_evidence_contract.py:385-390`
**Severity:** WARNING

**Issue:**

```python
    schema_bytes = aa4_evidence_contract._read_schema_bytes(...)
    mutated_digest = hashlib.sha256(schema_bytes + b" ").hexdigest()
    assert mutated_digest != evidence_pin
```

This computes a digest with `hashlib` directly and compares it to the *pin*. It never touches
`frozen_schema_sha256`, which is the function whose non-vacuity is at stake. The assertion is a
statement about SHA-256 collision resistance, not about the module under test: it would pass
unchanged if `frozen_schema_sha256` were stubbed to `return pinned_schema_sha256(key)`, which is
precisely the degradation a non-vacuity control exists to detect.

**Fix:** Drive the mutation through the function being pinned:

```python
    # Inline non-vacuity control: frozen_schema_sha256 must actually digest the file's bytes, not
    # echo the pin back (GD-10).
    schema_bytes = aa4_evidence_contract._read_schema_bytes(
        aa4_evidence_contract.EVIDENCE_RECORD_SCHEMA_NAME
    )
    assert evidence_digest == hashlib.sha256(schema_bytes).hexdigest(), (
        "frozen_schema_sha256 does not derive its digest from the schema file's own bytes"
    )
    assert hashlib.sha256(schema_bytes + b" ").hexdigest() != evidence_digest
```

The first assertion is the one that kills the echo-the-pin stub.

### GD-11: The purity gate reads a hardcoded repo path while its sibling pin reads `__file__` — they can audit different files

**File:** `tests/test_aa4_evidence_contract.py:514` vs `:239-240`
**Severity:** WARNING

**Issue:** `test_module_does_not_import_contracts_or_any_first_party_module` reads
`REPO_ROOT / "src" / "hayes_verify" / "aa4_evidence_contract.py"` from disk, while
`_assert_constructs_validator_with_live_registry_kwarg` reads
`Path(aa4_evidence_contract.__file__).resolve()` — the module the process actually imported. Nothing
asserts the two are the same path.

`CLAUDE.md` § "Environment invariants" documents a measured, non-hypothetical hazard here (T-1-28):
a sibling worktree at `C:\temp\standars\hayes-aa4-runtime-promotion\src` shadows `hayes_verify` on
the system interpreter. Under that condition the purity gate would report clean about this
repository's file while every other test in the module exercised the shadowing copy — a green gate
about a file the session never loaded. The failure mode is also silent in the ordinary case: if the
module were ever moved or renamed, this test raises `FileNotFoundError` rather than a named
`AssertionError`, unlike every other guarded read in these three files (cf.
`_closure_document_text`'s GC-04 guard).

**Fix:**

```python
def test_module_does_not_import_contracts_or_any_first_party_module():
    module_path = Path(aa4_evidence_contract.__file__).resolve()
    expected = (REPO_ROOT / "src" / "hayes_verify" / "aa4_evidence_contract.py").resolve()
    assert module_path == expected, (
        f"the imported hayes_verify.aa4_evidence_contract is not this repository's copy "
        f"(CLAUDE.md T-1-28 interpreter shadowing): imported {module_path}, expected {expected}"
    )
    source = module_path.read_text(encoding="utf-8")
    ...
```

### GD-12: The info-string-opener non-vacuity counter does not require the match to have opened a fence

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:838`, `:846-856`
**Severity:** WARNING

**Issue:** `info_string_openers_found` increments for every line matching
`^(`{3,})([^`]+)$`, regardless of whether that line was in opener position. A ` ```markdown ` line
sitting *inside* an already-open outer fence — the most common way a governance document quotes a
fence — satisfies the non-vacuity assertion at `:853` while contributing nothing to the guarantee the
test claims to prove.

Measured across the phase-14 SUMMARY corpus today: 3 matches, all 3 genuinely in opener position, 0
spurious. So the counter is honest today and latent, not live — hence WARNING.

**Fix:** Count only lines the mask treated as openers:

```python
    fc = None
    for index, line in enumerate(lines):
        stripped = line.strip()
        if fc is None and info_string_opener_re.match(stripped):
            info_string_openers_found += 1
        ...  # or, simpler: track opener indices alongside _fenced_line_mask and count set members
```

The cheapest correct form is to have `_fenced_line_mask` optionally return its opener indices and
assert `any(info_string_opener_re.match(lines[i].strip()) for i in opener_indices)`.

### GD-13: The debt-closure module docstring says "this file's four tests"; there are twelve

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:38-39`
**Severity:** WARNING

**Issue:** *"those rows are not covered by any of this file's four tests, by design"*. Measured:
`len([n for n in dir(module) if n.startswith("test_")]) == 12`. The claim that
`already-closed-deliberately` rows are uncovered still holds, but the count anchoring it is stale by
a factor of three, and the docstring is the artifact
`test_the_citation_resolvers_own_claim_matches_what_it_enforces` leg 1 reads as evidence of the
module's own honesty — that leg checks only collect-family sentences, so the numeric drift is
unpinned.

This is the third recurrence of "the docstring claims more than the code enforces" in this file
(IN-01, GC-04, now this).

**Fix:** Replace the count with the invariant — *"those rows are not covered by any test in this
file, by design"* — so the sentence cannot go stale when a test is added.

### GD-14: A checkpoint record written with a setext or indented heading escapes the sweep entirely

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:122`, `:337-341`
**Severity:** WARNING

**Issue:** `_HEADING_RE = ^(#{1,6})\s+(.*)$` is matched against the raw line. Two heading forms are
therefore invisible:

- setext (`Task 3 -- Checkpoint Status` on one line, `---------` on the next), which is valid
  CommonMark and which this repository's planning documents use elsewhere
- an ATX heading indented 1-3 spaces, which CommonMark accepts

A checkpoint record written either way produces zero sections, so
`test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` reports nothing about
it and `test_the_phase_fourteen_checkpoint_summary_is_present_once_it_exists` would only notice if
the affected file were `14-02-SUMMARY.md`. The gate silently does not cover the record.

**Fix:** At minimum accept 0-3 leading spaces (`^ {0,3}(#{1,6})\s+`). If setext support is declined,
say so in `_checkpoint_sections`' docstring and add a test asserting the decline is deliberate —
`CLAUDE.md` § "Threat models" requires the limit be named, not merely have happened.

### GD-15: The structural registry pin catches only a literal `None`

**File:** `tests/test_aa4_evidence_contract.py:271-278`
**Severity:** WARNING

**Issue:** `is_hardcoded_none` tests `isinstance(registry_kw.value, ast.Constant) and value is None`.
`registry=_NO_REGISTRY` where `_NO_REGISTRY = None`, or `registry=Registry()`, both satisfy the pin.
The docstring at `:231-236` presents this check as what makes the pin *"not sensitive to what the
frozen schema happens to require"*, and GC-06's stated rationale for adding it is that the
behavioural test is schema-sensitive — so the two tests are claimed to cover each other's gap, and
for the alias/empty-registry mutations neither does structurally.

The behavioural tests do catch both mutations today (an empty registry raises `Unresolvable` on the
positive path), so the composite guarantee holds. The docstring's account of *why* it holds does not.

**Fix:** Either strengthen the check to reject any value that is not a `Name`/`Attribute` resolving
to a module-level `Registry`-valued binding, or narrow the docstring to state exactly what the
structural pin catches (`registry=` absent, `registry=` behind a `**kwargs` splat, `registry=None`
literal) and name the behavioural test as the sole guard for the remaining forms.

---

## Info

### GD-16: Three of four `_DUPLICATE_IGNORED_DIRS` entries are unreachable

**File:** `tests/test_aa4_evidence_contract.py:35`, `:441`
**Issue:** `_DUPLICATE_SEARCH_DIRS` is `("schemas", "src", "tests")`. `.venv`, `.git` and
`.pytest-temp` are all repo-root siblings and can never appear as a path part under those three
directories; only `__pycache__` can. The filter reads as broader protection than it provides.
**Fix:** Reduce to `frozenset({"__pycache__"})`, or add a comment stating the other entries are
forward-looking against a future widening of `_DUPLICATE_SEARCH_DIRS`.

### GD-17: Leg numbering in the checkpoint docstrings does not match the assertions

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:504-514`, `:532-535`
**Issue:** The docstring announces *"Seven legs"* and *"Legs 1-2 pin the fabrication direction"*, but
the assertion labelled "leg 2" (`:532`) is the setup non-vacuity check for leg 1, not a second
fabrication leg; the message inside leg 1's own `assert` at `:538` is labelled "leg 1" while the
setup above it is labelled "leg 2". A regression message will name a leg number the docstring maps to
a different shape.
**Fix:** Label setup assertions `leg N setup` (the sibling test at `:721-724` already does this
correctly) and recount the docstring.

### GD-18: The same three schema mutations are transcribed twice, in two different assertion styles

**File:** `tests/test_aa4_evidence_contract.py:149-176` vs `:316-336`
**Issue:** `test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so` and the
parametrized `test_malformed_record_is_rejected_with_the_specific_message` carry the same three
mutations and the same three expected messages, one as `re.escape`d regexes for `re.search`, the
other as plain substrings for `in`. GC-11's note at `:151-155` records that these two copies had
already drifted to different strengths once. Two hand-maintained transcriptions of one table will
drift again.
**Fix:** Hoist a single module-level `_SCHEMA_MUTATIONS` tuple of `(name, mutate, substring)` and
have both tests consume it — the parametrized test via `@pytest.mark.parametrize` over the tuple, the
other via `re.escape(substring)`.

---

_Reviewed: 2026-09-08_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
_Method: in-process module load via `./.venv/Scripts/python.exe` (no pytest session, no `--basetemp` contention); green baseline established (checkpoint 9/9, debt-closure 12/12) before five `_fenced_line_mask` mutants were run against both suites. No source file was modified._
