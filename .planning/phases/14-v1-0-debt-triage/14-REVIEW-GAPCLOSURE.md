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
  critical: 2
  warning: 6
  info: 6
  total: 14
status: issues_found
---

# Phase 14 Gap Closure (plans 14-08..14-11): Code Review Report

**Reviewed:** 2026-09-08
**Depth:** standard
**Files Reviewed:** 3
**Status:** issues_found

## Summary

No `<structural_findings>` block was supplied with this review, so every finding below is narrative
(direct code review), reproduced against the live tree with `./.venv/Scripts/python.exe`.

The gap closure's central claim — that the checkpoint gate and the debt-closure gate are now
fence-aware, and that the two independently-written fence trackers agree — is **half true**. The
two trackers are byte-for-byte identical in body and regex (verified by `inspect.getsource`
comparison and `_FENCE_RE.pattern` equality), so the divergence risk the brief asked about does not
exist. But they are identically **wrong**: `_FENCE_RE` is `^(`{3,}|~{3,})\s*$`, which recognises
only a *bare* fence delimiter. A fence carrying an info string — ` ```python `, ` ```markdown `,
` ~~~text `, the overwhelmingly common Markdown form — is not recognised as opening a fence at all.

That single omission reopens CR-01 and WR-01 verbatim, and it is not hypothetical: `14-06-SUMMARY.md`
sits inside the very directory `test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response`
globs, uses three ` ```python ` fences, and is **already** parsed with a desynchronised mask —
189 of its 413 lines are wrongly masked and 12 real headings are invisible to the scanner today.

Separately, the CR-01 repair was applied only to `_checkpoint_sections`. `classify_checkpoint_section`
and its three helpers remain entirely fence-blind, so the fabrication CR-01 named still reproduces
one level down: a fenced *example* of a ruling, inside a genuine checkpoint section, classifies
`"RULED"` with no ruling given.

The remaining findings are narrower: one surviving instance of this phase's signature
assert-that-it-failed-without-asserting-why defect, a docstring-claim gate that enforces a single
inflection of a single word, a CWD-dependent assertion, an asymmetric structural pin, and dead code.

## Critical Issues

### GC-01: `_fenced_line_mask` misses every info-string fence, then inverts the mask for the rest of the document (BLOCKER)

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:204-242` and
`tests/test_governance_coverage_phase_fourteen_debt_closure.py:69,92-123` (identical defect, both
copies)

**Issue:** `_FENCE_RE = re.compile(r"^(`{3,}|~{3,})\s*$")` is matched against the *stripped* line, so
it accepts a delimiter run and trailing whitespace only. CommonMark permits — and this repository
routinely writes — an **info string** on the opening fence (` ```python `, ` ```markdown `,
` ```text `, ` ~~~json `). Such a line never opens a fence. Two independent failures follow, in
opposite directions:

**(a) The fabrication direction — CR-01 and WR-01 reproduce verbatim.** Content inside an
info-string fence is never masked, so it is a full heading/row candidate. Measured:

```
# checkpoint gate: a ```markdown block quoting a ruling record
_checkpoint_sections(doc) -> 2 sections
  '## Task 3 -- Checkpoint Status' -> NOT PERFORMED     (real)
  '## Task 9 -- Checkpoint Status' -> RULED             (fabricated, from inside the fence)

# debt-closure gate: a ```markdown / ~~~text block containing a row-shaped line
_closure_rows(doc) -> ['V1-01', 'V1-91']               (fenced impostor counted as real)
_closure_rows(doc) -> ['V1-01', 'V1-91']               (tilde + info string, same)
```

Every leg of `test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` (legs 1-7)
and of `test_the_closure_row_parser_ignores_rows_inside_a_fenced_block` (legs 1-6) uses a **bare**
fence, so the entire fence guarantee is proved only over the one delimiter form that happens to
work. The gates are green and the defect is untested.

**(b) The inversion direction — real sections silently vanish.** Because the opener is missed, the
block's *closing* bare ` ``` ` is read as an **opening** fence, and everything after it is masked
until the next bare delimiter or EOF. Measured:

```
lines:            '```python'  -> mask False   (opener missed)
                  "print('hi')" -> mask False   (fence body exposed)
                  '```'         -> mask True    (close read as OPEN)
                  '## Task 3 -- Checkpoint Status' -> mask True   (real heading suppressed)
_checkpoint_sections(doc) -> 0 sections
```

This is live, not synthetic. `14-06-SUMMARY.md` (in `PHASE_FOURTEEN_DIR`, globbed by
`_summary_paths`) has 3 info-string fences and 21 bare fence lines — an odd parity. Measured on the
real file: `413 lines, 189 masked, 12 real headings suppressed`, including `## Deviations from Plan`,
`## Verification`, and `## Threat Flags`. Any checkpoint heading placed in that file, or in any
future SUMMARY that uses a language-tagged fence, is silently dropped from the sweep —
`test_no_phase_fourteen_summary_claims_a_ruling_without_a_verbatim_response` cannot flag a section
it never sees, and `test_the_phase_fourteen_checkpoint_summary_is_present_once_it_exists` only
asserts the count is non-zero, so a dropped section is invisible there too.

Both module docstrings overclaim on this point: "a line inside an open backtick- or
tilde-delimited fence ... is never a heading candidate" (checkpoint `_fenced_line_mask`, and the
mirrored sentence in the debt-closure copy) is false for every info-string fence.

**Fix:** allow an info string on the opening delimiter only (the closing delimiter must stay bare,
per CommonMark), in **both** copies, and add legs covering ` ```python `, ` ~~~text `, and the
inversion shape to both fence tests:

```python
_FENCE_OPEN_RE = re.compile(r"^(`{3,})([^`]*)$|^(~{3,})(.*)$")

def _fenced_line_mask(lines: list[str]) -> list[bool]:
    mask = [False] * len(lines)
    fence_char: str | None = None
    fence_len = 0
    for index, line in enumerate(lines):
        stripped = line.strip()
        if fence_char is None:
            match = _FENCE_OPEN_RE.match(stripped)
            if match:
                run = match.group(1) or match.group(3)
                fence_char, fence_len = run[0], len(run)
                mask[index] = True
            continue
        mask[index] = True
        # closing delimiter is bare by definition -- unchanged
        if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
            fence_char, fence_len = None, 0
    return mask
```

New legs to add (each asserted individually, per this file's own convention):

```python
# leg 8 (info-string fence, fabrication direction)
doc = f"{genuine_section}\n## Appendix\n\n```markdown\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n```\n"
assert len(_checkpoint_sections(doc)) == 1, "leg 8: an info-string fence did not suppress its contents"

# leg 9 (inversion direction -- no over-suppression after an info-string fence)
doc = f"```python\nprint('hi')\n```\n\n{heading}\n\n{RULED_MARKER}\n\n{VERBATIM_MARKER}\napproved\n"
assert len(_checkpoint_sections(doc)) == 1, "leg 9: an info-string fence inverted the mask and hid a real heading"
```

### GC-02: `classify_checkpoint_section` is fence-blind — CR-01's fabrication survives inside a genuine section (BLOCKER)

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:117-201` (`_marker_line_present`,
`_has_nonempty_response_after`, `classify_checkpoint_section`, `_looks_like_a_ruling_attempt`)

**Issue:** The CR-01 repair was applied to `_checkpoint_sections` only. Once a section's text has
been sliced out, every downstream helper operates on raw lines with no fence mask. A checkpoint
section that quotes an *example* ruling in a fenced block — with no unfenced heading between the
real heading and the fence, so no second section is ever split out — classifies `"RULED"`.

Measured against the shipped code:

```python
doc = (
 "## Task 3 -- Checkpoint Status\n\n"
 "This checkpoint has not yet been put to the developer. For reference, a completed\n"
 "record looks like this:\n\n"
 "```\nRULED\n\nDEVELOPER RESPONSE (VERBATIM):\napproved, ship it\n```\n"
)
_checkpoint_sections(doc)                        # -> 1 section (correct)
classify_checkpoint_section(sections[0])         # -> 'RULED'   <-- fabricated
```

Note the fence here is **bare** — this is independent of GC-01 and is not fixed by fixing
`_FENCE_RE`. The module docstring's claim that a fenced block quoting "a checkpoint heading,
`RULED`, and `DEVELOPER RESPONSE (VERBATIM):`" is neutralised is therefore only true for the
section-splitting path, not for classification. `_looks_like_a_ruling_attempt` has the same blind
spot in the other direction: a genuinely empty checkpoint section whose only marker text sits inside
a fenced illustration escapes CR-03's raise.

`test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block` never drives
`classify_checkpoint_section` over a section whose *own body* contains a fence — leg 1 classifies
only the pre-fence section, and legs 3-7 do not classify at all. This shape is untested.

**Fix:** strip fenced lines before classifying, so all four helpers see the same document the
scanner does:

```python
def _unfenced_text(section: str) -> str:
    """Section text with every fenced line removed -- CR-01 applied to classification, not only
    to section-splitting. A fenced illustration of a ruling is not a ruling."""
    lines = section.splitlines()
    mask = _fenced_line_mask(lines)
    return "\n".join(line for line, fenced in zip(lines, mask) if not fenced)


def classify_checkpoint_section(section: str) -> str:
    section = _unfenced_text(section)          # <-- add this line; body unchanged below
    ...
```

and apply the same in `_checkpoint_sections`' call to `_looks_like_a_ruling_attempt`. Pin it with a
leg asserting the `doc` above classifies `"DEFECT"`, plus a converse leg proving an unfenced ruling
in a section that *also* contains an unrelated fence still classifies `"RULED"` (no over-suppression).

## Warnings

### GC-03: three fabrication controls assert *that* resolution failed, never *which* assertion fired

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:379-424` (controls 1, 2 and 5
of `test_the_closure_record_resolver_can_actually_fire`, via `_fails_to_resolve`, lines 526-531)

**Issue:** This is the phase's own signature defect class, still present. `_fails_to_resolve` swallows
the `AssertionError` and returns a bare boolean, so each control proves only that *some* assertion in
`_resolve_citation` fired. `_resolve_citation` now has four sequential assertions (`::`-split,
containment, existence, `python_files`, module-level `ast` definition), and any of them satisfies the
control. Measured reasons today:

| control | citation | assertion that actually fires |
|---|---|---|
| 1 | `tests/test_does_not_exist.py::test_nothing` | file does not exist |
| 2 | `tests/test_aa4_run_orchestration.py::test_this_function_was_never_written` | not defined at module level |
| 5 | `tests/../../etc/passwd.py::test_nothing` | escapes tests/ (WR-07 containment) |

They fire for the right reasons *today*, by coincidence of the tree's contents. Control 2 degrades
silently to control 1's reason if that file is ever renamed; control 5 would equally be satisfied by
the existence check if containment were deleted. Legs 4 and 5 of the sibling
`test_the_python_files_predicate_discriminates_and_is_actually_called` (lines 620-630) demonstrate
the correct pattern — `pytest.raises(..., match=...)` — in the same file.

**Fix:** replace `_fails_to_resolve` with a reason-discriminating helper and pin each control's own
message:

```python
def _resolution_failure_message(citation: str) -> str:
    try:
        _resolve_citation(citation)
    except AssertionError as exc:
        return str(exc)
    raise AssertionError(f"citation unexpectedly resolved: {citation}")

assert "does not exist" in _resolution_failure_message(c1), "control 1 failed for the wrong reason"
assert "not defined at module level" in _resolution_failure_message(c2), "control 2 failed for the wrong reason"
assert "escapes tests/" in _resolution_failure_message(traversal_citation), "control 5 failed for the wrong reason"
```

### GC-04: the "claim matches what it enforces" gate is a single-inflection keyword ban, and it is scoped over a prose document

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:534,537-570`

**Issue:** `_RETIRED_WORD_PATTERN = re.compile(r"\bcollected\b")` bans exactly one inflection of one
word. Measured: `\bcollected\b` does **not** match `"proves pytest will collect it"` or
`"proves collection occurs"` — both of which are the same IN-01 overclaim the test exists to prevent.
The module's own docstring already contains `collect` twice (`"a necessary but not sufficient
condition for pytest to collect it"`), so the ban demonstrably permits the word family it names.
The test's name — `test_the_citation_resolvers_own_claim_matches_what_it_enforces` — asserts far
more than a keyword ban delivers; that is itself an instance of the IN-01 defect class.

Leg 3 additionally scans the whole of `14-DEBT-CLOSURE.md`'s prose. A future row whose evidence cell
legitimately says "evidence collected 2026-09-08" fails this gate for a non-defect, which is a
false-positive generator against a governance record. It also reads `CLOSURE_PATH` unguarded — a
missing file raises `FileNotFoundError`, not the `AssertionError` the rest of this module raises.

**Fix:** ban the word family, and confine the scan to the two `__doc__` values the test is actually
about:

```python
_RETIRED_CLAIM_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"\bcollect(?:s|ed|ing|ion|able)?\b(?![^.]*\bnot sufficient\b)", re.IGNORECASE
)
```

If leg 3's coverage of the record's prose is genuinely wanted, narrow it to the disposition table's
own evidence cells rather than the whole document, and state in the test's docstring that this is a
lexical proxy, not a semantic check.

### GC-05: CWD-dependent assertion, applied to a payload it does not correspond to

**File:** `tests/test_aa4_evidence_contract.py:411`

**Issue:** `assert Path("pyproject.toml").is_file() is True` resolves against the **process working
directory**, not the repository. Every other path in this file is anchored to `REPO_ROOT`. Running
pytest from anywhere but the repository root turns this into a spurious failure in a file that is
otherwise CWD-independent. The comment claims it proves "the traversal target genuinely exists" —
but the test is parametrised over three payloads, and this fixed check corresponds to none of them
directly: payload 1 is `../pyproject.toml` *relative to `CONTRACTS_SCHEMA_DIR`* (which resolves to
`contracts/pyproject.toml`, a file that does not exist), and payloads 2-3 are entirely different
targets. The assertion therefore does not establish what its comment says for any of the three cases.

**Fix:**

```python
@pytest.mark.parametrize(
    ("traversal_payload", "expected_target"),
    [
        ("../schemas", REPO_ROOT / "contracts" / "schemas"),
        ("../../src/hayes_verify/contracts.py", REPO_ROOT / "src" / "hayes_verify" / "contracts.py"),
        (str(Path(__file__).resolve()), Path(__file__).resolve()),
    ],
)
def test_schema_path_outside_the_frozen_bundle_is_refused(traversal_payload, expected_target):
    assert expected_target.exists(), (
        f"refusal would be vacuous -- {expected_target} does not exist"
    )
    with pytest.raises(aa4_evidence_contract.SchemaPathOutsideContractsBundleError):
        aa4_evidence_contract._read_schema_bytes(traversal_payload)
```

### GC-06: the N4 structural pin is asymmetric, and checks only the keyword's name

**File:** `tests/test_aa4_evidence_contract.py:216-254`

**Issue:** The audit risk this test closes is stated as "it would go silent if an edit dropped the
registry kwarg". Two gaps:

1. **Only one of the two call sites is pinned.** `src/hayes_verify/aa4_evidence_contract.py` builds a
   `Draft202012Validator(evidence_schema, registry=registry)` in **two** functions —
   `validate_evidence_record` (line ~166) and `evidence_record_errors` (line ~155). Only the former
   is pinned. `evidence_record_errors` is the function that
   `test_record_missing_provenance_is_rejected_for_the_right_reason`,
   `test_malformed_record_is_rejected_with_the_specific_message`,
   `test_control_id_constant_is_the_contracts_prefix_form` and
   `test_wellformed_record_validates_with_zero_errors` all drive, i.e. it carries more of this
   file's weight, and it has no structural pin at all. The test's own docstring justifies the
   structural pin as "not sensitive to what the frozen schema happens to require" — that argument
   applies identically to the unpinned sibling.
2. **The pin checks the keyword name, not its value.** `registry=None` satisfies
   `"registry" in keyword_names`. That specific mutation is caught behaviourally only while the
   frozen schema keeps a cross-file `$ref` — the exact sensitivity the structural pin was written
   to escape.

**Fix:** parametrise the pin over both function names and assert the keyword's value is not a
constant `None`:

```python
@pytest.mark.parametrize("function_name", ["validate_evidence_record", "evidence_record_errors"])
def test_validator_construction_carries_a_registry_kwarg(function_name):
    ...
    registry_kw = next(kw for kw in call.keywords if kw.arg == "registry")
    assert not (isinstance(registry_kw.value, ast.Constant) and registry_kw.value.value is None), (
        f"{function_name}: registry= is present but hard-coded to None"
    )
```

### GC-07: `discard_backtick_span_citations` and its two helpers are dead in the shipped suite

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:167-199`

**Issue:** A repo-wide grep finds no caller passing `discard_backtick_span_citations=True` in any
test file; the only occurrences outside this module are narrative text in `14-07-SUMMARY.md` and
`14-10-PLAN.md` describing an ad-hoc RED capture that was run by hand and is not in the tree. The
parameter's entire branch, and both helpers it exists to call (`_backtick_spans`,
`_inside_any_span`), are therefore never exercised by any executable check. An unexercised branch
inside a governance gate can rot without anyone noticing — and its docstring is the only thing
asserting the CR-04 capture reproduces on demand, which is precisely the "prose asserting a control"
shape CLAUDE.md § "Threat models" forbids.

To this file's credit, flipping the default to `True` fails closed (every citation in the record is
backticked, so `test_every_discharged_row_cites_a_resolvable_test` would report "carries no citation
at all"). The defect is dead code, not a fail-open.

**Fix:** either delete the parameter and its two helpers, or add the one-line test that makes the
claimed RED capture executable:

```python
def test_the_cr04_defect_reproduction_switch_still_reproduces_cr04() -> None:
    """The `discard_backtick_span_citations=True` branch exists to reproduce CR-04 on demand.
    Without this test the claim is prose, not a control."""
    cell = "closes via `tests/test_aa4_run_orchestration.py::test_anything`."
    assert _cell_citations(cell) != frozenset()
    assert _cell_citations(cell, discard_backtick_span_citations=True) == frozenset()
```

### GC-08: the duplicate-schema sweep is narrower than the test name claims

**File:** `tests/test_aa4_evidence_contract.py:34,354-384`

**Issue:** `test_no_duplicate_contracts_schema_exists_outside_the_frozen_bundle` searches only
`("schemas", "src", "tests")`. The repository also carries `generated/`, `registry/`, `scripts/`,
`examples/` and top-level `*.json`, none of which are swept — so a parallel copy of
`wave2d_evidence_record.schema.json` placed anywhere outside those three directories satisfies a test
whose name promises the opposite. (No live offender exists today: `grep` finds the forbidden strings
only in `contracts/` and in manifests that reference the filename as a string value, which
`_is_forbidden_duplicate` correctly ignores since it reads only top-level `$id`/`title`.)

The non-vacuity block compounds this — it iterates `("schemas", "tests")` only, so `src` could
contribute zero visited files and the loop over it would be silently vacuous.

**Fix:** sweep from `REPO_ROOT` with an explicit exclusion of the frozen bundle, and make the
non-vacuity assertion cover every searched directory:

```python
_DUPLICATE_IGNORED_DIRS = frozenset({"__pycache__", ".pytest-temp", ".venv", ".git", "node_modules"})
_FROZEN_BUNDLE = (REPO_ROOT / "contracts" / "schemas").resolve()
...
for path in sorted(REPO_ROOT.rglob("*.json")):
    if _FROZEN_BUNDLE in path.resolve().parents:
        continue
    ...
```

If a repo-wide walk is judged too broad for this tree, keep the directory list but rename the test to
say what it actually sweeps, and assert non-vacuity for every entry in `_DUPLICATE_SEARCH_DIRS`.

## Info

### GC-09: `_closure_rows`' "raise, never drop" claim does not cover a row missing its trailing pipe

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:67,126-160`

**Issue:** The docstring says a malformed row "**raises** `AssertionError` rather than being silently
dropped". That holds only for the ≠4-cells shape. A row written `| V1-05 | item | accept | rationale`
(no closing `|`) fails `_ROW_LINE_PATTERN` outright and is silently dropped — the shape CR-03 exists
to prevent. It is caught in practice only because
`test_the_closure_record_covers_all_nineteen_items` pins the count at 19; the raise the docstring
promises does not fire. Separately, `re.MULTILINE` on `_ROW_LINE_PATTERN` is dead — the pattern is
only ever `.match()`ed against individual lines.

**Fix:** narrow the docstring to the shape actually covered, or add a second candidate pattern
(`^\| V1-\d\d \|`) that raises when a row-shaped line lacks its terminator. Drop `re.MULTILINE`.

### GC-10: redundant binding in `classify_checkpoint_section`

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:183`

**Issue:** `ruling_claim = has_ruled` is a pure alias — the `has_partial` branch has already returned
by this point, so `ruling_claim` can never differ from `has_ruled`. It reads as if it once
incorporated `has_partial` and no longer does, which invites a reader to assume coverage that is not
there.

**Fix:** delete the binding and use `has_ruled` directly in the `and has_not_performed` guard.

### GC-11: duplicated mutation tables and a duplicated Unresolvable probe

**File:** `tests/test_aa4_evidence_contract.py:149-172` vs `264-284`; `113-123` vs `191-197`

**Issue:** The three-mutation table in
`test_validate_evidence_record_raises_only_where_the_frozen_schema_says_so` duplicates the
`@parametrize` table in `test_malformed_record_is_rejected_with_the_specific_message`, with weaker
expectations — the new `control_id` leg matches `r"does not match '\^EMS-CTRL-"`, dropping the
`[0-9]{3}$` anchor the older test pins. Separately, mutation A of
`test_validate_evidence_records_registry_kwarg_is_load_bearing` (lines 191-197) is the same
construction and assertion as `test_naive_no_registry_form_is_the_trap_this_module_avoids`
(lines 113-123). Two copies drifting apart is how the weaker regex arrived.

**Fix:** hoist the mutation table to a module-level constant and drive both tests from it, so the
error-list form and the raising form cannot pin different patterns.

### GC-12: magic threshold in `_is_substantive_rationale`

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:281`

**Issue:** `return len(without_markup) >= 40` — the 40 is undocumented and unnamed. Nothing records
why 40 rather than 20 or 100, and no test drives the boundary (control 4 uses whitespace only, far
from the threshold), so a future edit to the constant is unobservable.

**Fix:** `_MIN_RATIONALE_CHARS: Final[int] = 40` with a one-line rationale, plus boundary legs at 39
and 40 characters in `test_the_closure_record_resolver_can_actually_fire`.

### GC-13: `_marker_line_present` prefix-matches, and `_FENCE_RE`'s `\s*$` is dead

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:117-123,204`

**Issue:** `line.strip().startswith(marker)` treats `RULED OUT: option A was discarded` as a
line-anchored occurrence of `RULED_MARKER`, setting `has_ruled` on ordinary prose. The outcome is
fail-closed (`"DEFECT"` unless a verbatim response happens to follow), so this is noise rather than
fabrication — but it is a false-positive path in a gate whose whole purpose is precise
classification. Separately, `_FENCE_RE`'s trailing `\s*$` can never match anything, because the
pattern is only ever applied to an already-`strip()`ed string.

**Fix:** require the marker to be followed by end-of-line, whitespace, or punctuation
(`re.match(rf"{re.escape(marker)}(?![A-Za-z0-9_])", line.strip())`), and drop the dead `\s*$`.

### GC-14: the citation pattern's stated permissiveness is never exercised through `_cell_citations`

**File:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:72-75,420-424`

**Issue:** The comment above `_CITATION_PATTERN` states the pattern is "deliberately permissive,
including `.` so a `../` traversal probe still matches the pattern rather than being rejected by the
regex itself; WR-07's containment fix, not the regex, is what must catch a traversal". Control 5
tests the containment fix by handing the traversal string **directly** to `_resolve_citation`,
bypassing `_cell_citations` entirely — so the claim about the regex is asserted in prose and never
executed. If `_CITATION_PATTERN` were tightened to exclude `.`, a traversal citation written in a
real evidence cell would be silently dropped before reaching containment, and control 5 would still
pass.

**Fix:** route control 5 through the real path:

```python
traversal_cell = "closes via `tests/../../etc/passwd.py::test_nothing`."
extracted = _cell_citations(traversal_cell)
assert extracted, "control 5 setup: the citation regex must still extract a traversal probe"
assert all(_fails_to_resolve(c) for c in extracted), "control 5 (traversal) did not fail to resolve"
```

---

_Reviewed: 2026-09-08_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
