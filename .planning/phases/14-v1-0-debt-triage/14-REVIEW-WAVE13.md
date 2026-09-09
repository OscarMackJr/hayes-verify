---
phase: 14-v1-0-debt-triage
reviewed: 2026-09-09T00:00:00Z
depth: standard
files_reviewed: 5
files_reviewed_list:
  - tests/test_governance_coverage_phase_fourteen_checkpoint.py
  - tests/test_governance_coverage_phase_fourteen_debt_closure.py
  - tests/test_aa4_evidence_contract.py
  - tests/test_aa4_live_runtime_purity.py
  - tests/test_governance_gate_mutation_kills.py
findings:
  critical: 2
  warning: 10
  info: 0
  total: 12
status: issues_found
---

# Phase 14: Code Review Report — Wave 13

**Reviewed:** 2026-09-09
**Depth:** standard (in-process module loading; no full-suite run)
**Files Reviewed:** 5
**Status:** issues_found

## Summary

Wave 13's acceptance bar was mutation survival. The mutation harness itself is sound in the narrow
sense the brief asked about: I re-derived all eight mutants by hand and drove them in-process, and
**every mutant genuinely changes behaviour, every named killer genuinely fails, and for M-02..M-06
the credited spec case is measurably the *only* spec case that breaks** (probe output below). No
mutant is dead on arrival. That part of wave 13 holds.

The failures are elsewhere, and they are the same two shapes this phase keeps shipping.

**GE-01 (BLOCKER) is the fourth consecutive recurrence of the phase's defining defect, in the exact
control wave 13 was repairing.** GD-06 bound the fence *opener* to CommonMark's 0-3-space limit and
`_FENCE_SPEC_CASES` grew a negative case to pin it. The *closer* was left on `line.strip()`, which
is not a bound at all — any indentation, including a tab, closes a fence. So a 4-space-indented
delimiter run inside an open fence closes it early, and everything after becomes an unmasked
heading/row candidate. I reproduced the full CR-01 fabrication (a fenced illustration classifying
`RULED` with no ruling given) and the full WR-01 inflation (a fenced impostor row admitted as real)
against the shipped code. **The shape already occurs in the live phase corpus**
(`14-REVIEW-WAVE12.md:352-364` — ironically, GD-06's own fixture): under the shipped mask, lines
359-363 of that file, including `## Task 3 -- Checkpoint Status` and `RULING NOT PERFORMED`, escape
the mask entirely. That file is not a `*-SUMMARY.md`, so no gate scans it today; that is luck, not
enforcement. Both modules' docstrings assert a 0-3 bound on the closer that the code does not have,
no spec case exercises a closer indented past 3, and no mutant attacks the closer's indentation.

**GE-02 (BLOCKER) is a regression wave 13 introduced while closing GD-12.** Wave 12's
`test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` called
`_fenced_line_mask` directly (`git show 53c03c634a:...`, line 846). Wave 13's GD-12 repair replaced
that call with `_fenced_line_mask_with_openers` — a fresh, hand-duplicated copy of the same
algorithm — so the only live-corpus check of the checkpoint gate's mask no longer touches the mask.
Measured: under mutant M-01 (`fence_blind`), that test **passes**. A control that cannot fail when
the function its own name and docstring cite is completely broken is GD-02's class exactly.

The ten warnings are mostly the harness's and the ledger's own claims exceeding what they enforce:
`run_module_tests` cannot catch pytest's own outcome exceptions (they are `BaseException`, and the
`# noqa: BLE001 -- a non-AssertionError failure is still a kill` comment is therefore false);
"the unmutated baseline is fully green for every targeted module" silently excludes two parametrized
tests; the ledger↔registry test constrains two *sets* independently and leaves the ID↔name pairing
and both load-bearing columns free to drift; and `_ledger_rows` — in the one file in this phase that
should not have done it — is a fence-blind Markdown table parser.

**Verification method.** All findings below were reproduced in-process with
`./.venv/Scripts/python.exe`, loading the modules from `tests/` on `sys.path`. No full-suite run,
no nested pytest, no `.pytest-temp` contention. No source file was modified.

---

## Critical Issues (BLOCKER)

### GE-01: The fence closer accepts unbounded indentation — CR-01/WR-01 fabrication reproduces, live

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:338-342`,
`tests/test_governance_coverage_phase_fourteen_debt_closure.py:168-172`
**Also:** docstring claims at `..._checkpoint.py:309-311` and `..._debt_closure.py:146-148`;
spec-case gap at `..._checkpoint.py:540-546` / `..._debt_closure.py:277-283`

**Issue.** GD-06 bound the *opener* to `^ {0,3}` and switched it to `line.rstrip()`. The *closer*
was left unchanged on `line.strip()`:

```python
mask[index] = True
stripped = line.strip()                       # <-- discards ALL leading whitespace
if stripped and set(stripped) == {fence_char} and len(stripped) >= fence_len:
    fence_char = None
```

`line.strip()` is not a 0-3 bound; it is no bound. CommonMark §4.5: *"The closing code fence ... may
be preceded by up to three spaces of indentation."* Four or more spaces (or a tab, which advances to
the next 4-column tab stop) is fence **content**, not a closer. Consequences, all measured against
the shipped code:

```
mask(["```markdown", "content", "        ```", "## Task 3 -- Checkpoint Status"])
  -> [True, True, True, False]        # 8-space "closer" closed the fence; heading unmasked
mask(["```", "x", "\t```", "## H"])
  -> [True, True, True, False]        # tab-indented "closer" likewise
```

The full fabrication, driven through the shipped `_checkpoint_sections` /
`classify_checkpoint_section`:

```
## Task 3 -- Checkpoint Status      -> NOT PERFORMED   (genuine)
## Task 5 -- Checkpoint Status      -> RULED           (FABRICATED — it is inside a fence)
```
from a document whose second heading sits inside a ```` ```markdown ```` fence that contains a
4-space-indented ```` ``` ```` line. This is CR-01, verbatim, through a delimiter form wave 13 did
not close. The identical shape in the debt-closure parser admits the impostor row:
`_closure_rows(...) -> ['V1-01', 'V1-91']` where `['V1-01']` is correct — WR-01, verbatim.

**The shape is already in the live corpus.** `14-REVIEW-WAVE12.md:357` is `'    ```'` inside the
fence opened at line 352. Under the shipped mask it closes that fence, and lines 358-363 —
including `## Task 3 -- Checkpoint Status` (line 359) and `RULING NOT PERFORMED` (line 361) — come
back **unmasked**. Nothing catches this today only because that file is not a `*-SUMMARY.md`.

**Both docstrings assert the bound the code lacks.** `..._debt_closure.py:146-148`: *"The closer's
own indentation stays independently 0-3-bounded via its own strip"* — `strip()` does the opposite.
`..._checkpoint.py:310-311`: *"Because every check strips the line first, an indented fence
delimiter is handled identically to an unindented one"* — false for the opener since GD-06, and it
is precisely this defect stated as intent (see GE-12).

**Why wave 13's own machinery missed it.** `indented_closer_still_closes` tests a closer at 3
spaces only; there is no case at 4. No entry in `_MUTANTS` attacks the closer's indentation. So the
spec table and mutant registry built to catch exactly this class do not cover it.

**Fix.** Bind the closer to the same 0-3 limit, matched on `rstrip()` (declared fresh in each module
per their self-containment design):

```python
_FENCE_CLOSE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")
...
    mask[index] = True
    closer = _FENCE_CLOSE_RE.match(line.rstrip())
    if closer and closer.group(1)[0] == fence_char and len(closer.group(1)) >= fence_len:
        fence_char = None
        fence_len = 0
```

Then, in **both** `_FENCE_SPEC_CASES` tables, add the negative case that pins it, and a matching
mutant in `_MUTANTS` so it is not merely present but killed:

```python
(
    # Kills mutant M-09 (unbounded_closer_indent): a 4-space-indented delimiter run inside an
    # open fence is CommonMark CONTENT, never a closer -- GD-06's bound applied to the CLOSER.
    "four_space_indented_closer_does_not_close",
    ("```", "content", "    ```", "still inside", "```", "heading"),
    (True, True, True, True, True, False),
),
```

Correct the two docstring sentences named above in the same edit.

**Measured safety of the fix.** I ran the bounded-closer variant against all 14 `_FENCE_SPEC_CASES`
(0 failures) and against every file the two gates actually scan (13 `*-SUMMARY.md` plus
`14-DEBT-CLOSURE.md`): **the computed mask changes on 0 of 14 files.** The only line in the whole
phase directory whose masking changes is `14-REVIEW-WAVE12.md:357`, which no gate scans. The fix
closes the inversion without moving anything the live gates depend on.

---

### GE-02: Wave 13's GD-12 repair severed the only live-corpus test of `_fenced_line_mask`

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:1150-1176` (the duplicate),
`:1201` (the call), `:1179-1191` (the docstring that claims otherwise)

**Issue.** `test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries` is the
gate's only check of the mask against the real committed corpus. Its docstring says it is *"the
check that would have caught the 12 real headings the unrepaired mask hid"* — a claim about
`_fenced_line_mask`. It does not call `_fenced_line_mask`. GD-12's repair introduced
`_fenced_line_mask_with_openers`, described as *"`_fenced_line_mask`'s own algorithm, re-run here"*,
and the test calls that instead:

```python
mask, openers = _fenced_line_mask_with_openers(lines)   # line 1201 — a hand-copied duplicate
```

Wave 12's version called the real function (`git show 53c03c634a:tests/...py`, line 846). Wave 13
replaced it while closing GD-12 and did not restore the binding.

**Measured.** Applying mutant M-01 (`fence_blind`, `_fenced_line_mask` returns all-`False`) to the
checkpoint module and running its suite in-process:

```
M-01 fails in checkpoint: ['test_the_checkpoint_classifier_is_fence_aware_on_the_section_body',
                           'test_the_checkpoint_scanner_handles_every_fence_delimiter_form',
                           'test_the_checkpoint_section_scanner_ignores_headings_inside_a_fenced_block',
                           'test_the_fence_mask_conforms_to_the_declared_specification']
corpus-mask test killed by M-01? False
```

The control survives total destruction of the function it names. It shares only `_FENCE_OPEN_RE`
with the real mask, so a regex-level regression is still caught — but any change to the mask's
*body* (a special case, an early return, GE-01's closer repair itself) is invisible to it, and the
mutation harness credits it with nothing, so nothing notices. This is GD-02's class — a leg that
cannot fail — reintroduced by the wave that was briefed to eliminate it, in a governance gate whose
whole purpose is proving the mask behaves against real records.

**Fix.** Do not carry a second copy of the algorithm. Have the helper return openers only, and take
the mask from the real function, asserting the two agree:

```python
def _fence_opener_indices(lines: list[str]) -> set[int]:
    """Indices the mask's own state machine treated as fence OPENERS -- GD-12. The MASK itself
    comes from `_fenced_line_mask`, so this helper cannot drift into being the thing under test."""
    ...  # unchanged loop, but return only `openers`

def test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries() -> None:
    ...
    mask = _fenced_line_mask(lines)          # the real function, so M-01 kills this test
    openers = _fence_opener_indices(lines)
    assert all(mask[i] for i in openers), (
        "an index the opener scan called an opener is not masked by _fenced_line_mask -- the "
        "opener helper has drifted from the mask it claims to re-run"
    )
```

Then add a `MutantTarget` crediting this test in `_MUTANTS` (or extend M-01's targets), so the
binding is proved by the harness rather than by inspection.

---

## Warnings

### GE-03: `_ledger_rows` is a fence-blind Markdown table parser

**File:** `tests/test_governance_gate_mutation_kills.py:555-563`

**Issue.** `re.findall(r"^\| (M-\d\d) \| ([^|]+) \|", text, re.MULTILINE)` applies no fence mask.
This is WR-01/CR-01 — the defect the debt-closure gate exists to prevent, and for which wave 13
deliberately added a live regression pin to `14-DEBT-CLOSURE.md` — reproduced in wave 13's own new
file. Measured: appending

````
```markdown
| M-09 | phantom | x | y | z |
```
````

to the ledger takes the parse from 8 rows to 9. The ledger's own § "How to add a mutant" and
§ "Self-count" sections already put `M-\d\d`-shaped text inside fences; one keystroke of formatting
separates them from matching. The direction is fail-loud today (a phantom ID breaks set equality),
but the converse — a genuine row deleted while a fenced example carrying the same ID and name
survives — drifts undetected, and either way a routine documentation edit spuriously reds a
governance gate.

**Fix.** Reuse the mask that is already imported into this module's namespace:

```python
def _ledger_rows() -> tuple[tuple[str, str], ...]:
    assert LEDGER_PATH.is_file(), f"mutation ledger not found: {LEDGER_PATH}"
    lines = LEDGER_PATH.read_text(encoding="utf-8").splitlines()
    fenced = checkpoint_gate._fenced_line_mask(lines)
    row_re = re.compile(r"^\| (M-\d\d) \| ([^|]+) \|")
    return tuple(
        (m.group(1), m.group(2).strip())
        for line, is_fenced in zip(lines, fenced)
        if not is_fenced and (m := row_re.match(line))
    )
```

Add a leg to `test_the_mutation_kill_ledger_matches_the_registry` proving a synthetic fenced row is
not counted, so the fence-awareness is pinned rather than merely present.

---

### GE-04: `run_module_tests` cannot record pytest's own failures — they are `BaseException`

**File:** `tests/test_governance_gate_mutation_kills.py:119-126`

**Issue.** The handler is:

```python
except AssertionError as exc:
    fails[name] = str(exc)
except Exception as exc:  # noqa: BLE001 -- a non-AssertionError failure is still a kill
    fails[name] = f"{type(exc).__name__}: {exc}"
```

`_pytest.outcomes.OutcomeException` derives from **`BaseException`**, not `Exception`. Measured:

```
Failed mro: ['Failed', 'OutcomeException', 'BaseException', 'object']
Failed is Exception subclass? False
run_module_tests on a test whose pytest.raises did not fire -> ESCAPED: Failed -- DID NOT RAISE
```

So the noqa comment's stated justification is false: a `pytest.fail(...)`, an `xfail`, or — far
more likely here, since every one of these four modules uses `pytest.raises` — a **DID NOT RAISE**
propagates straight out of `run_module_tests`, out of
`test_every_declared_mutant_is_killed_by_its_named_control`, and aborts the sweep. Every mutant
after that point is silently never evaluated, and the traceback names neither the mutant nor the
module. `pytest.skip.Exception` works only because it is caught by name. No mutant triggers this
today; the exposure is a future control whose kill manifests as a raise that stopped happening —
exactly the direction a fence or marker repair breaks.

**Fix.**

```python
except pytest.skip.Exception:
    continue
except BaseException as exc:  # noqa: BLE001 -- pytest's own outcomes are BaseException subclasses
    fails[name] = str(exc) if isinstance(exc, AssertionError) else f"{type(exc).__name__}: {exc}"
```

Correct the comment to say why `BaseException` is required, and add a synthetic module leg to
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module` proving a DID-NOT-RAISE is
captured as a kill rather than escaping.

---

### GE-05: `_ALL_TARGET_MODULES` is hand-maintained, so a mutant target can escape the baseline-green check

**File:** `tests/test_governance_gate_mutation_kills.py:475-480`

**Issue.** The baseline-green assertions in
`test_the_mutation_harness_is_not_vacuous_and_restores_every_module` iterate `_ALL_TARGET_MODULES`,
a literal tuple, while the mutant sweep iterates `_MUTANTS`. If a future mutant names a fifth module
and the literal is not updated, that module's baseline is never asserted green — and a "kill"
recorded against it could be a test that was already red before the mutant was applied. That is
precisely the "killed by a different control than the one credited" hazard the harness exists to
foreclose, left open by a hand-maintained list.

**Fix.** Derive it, so the two can never disagree:

```python
_ALL_TARGET_MODULES: tuple[ModuleType, ...] = tuple(
    dict.fromkeys(target.module for mutant in _MUTANTS for target in mutant.targets)
)
```

---

### GE-06: The ledger↔registry test leaves the pairing and both load-bearing columns free to drift

**File:** `tests/test_governance_gate_mutation_kills.py:566-584`

**Issue.** The docstring claims *"so the document cannot drift from the code."* The test compares
two **independent sets** plus a row count:

```python
assert ledger_ids == registry_ids
assert ledger_names == registry_names
assert len(ledger_rows) == len(_MUTANTS)
```

Three things this does not constrain:

1. **The ID↔name pairing.** A ledger pairing `M-01 | drop_node_level` and `M-08 | fence_blind`
   passes every assertion above. The parser already returns pairs; they are immediately discarded
   into two separate sets.
2. **The "Control that kills it" column** — which names the killer test. Unchecked against
   `MutantTarget.killer_test`.
3. **The "Observed failure message (verbatim)" column** — the ledger's own strongest claim ("not
   paraphrased, not predicted in advance and left unchecked"). Unchecked against
   `MutantTarget.message_substring`.

Columns 4 and 5 are the ledger's entire evidentiary content, and they are exactly what a reader
would trust. They can be edited to say anything.

**Fix.** Parse all five columns and assert the mapping, not two sets:

```python
rows = {row_id: (name, surface, control, message) for row_id, name, surface, control, message in ...}
assert set(rows) == {m.mutant_id for m in _MUTANTS}, ...
for mutant in _MUTANTS:
    name, _surface, control, message = rows[mutant.mutant_id]
    assert name == mutant.name, f"{mutant.mutant_id}: ledger names {name!r}, registry {mutant.name!r}"
    for target in mutant.targets:
        assert target.killer_test in control, (
            f"{mutant.mutant_id}: ledger's control column does not name {target.killer_test!r}"
        )
        assert target.message_substring in message, (
            f"{mutant.mutant_id}: ledger's verbatim message does not contain the substring the "
            f"registry asserts on: {target.message_substring!r}"
        )
```

Until then, narrow the docstring to what it enforces: the ID and name *sets*, nothing else.

---

### GE-07: The mutant→spec-case credit depends on declaration order, and "sole named killer" is enforced by nothing

**File:** `tests/test_governance_gate_mutation_kills.py:311-439`;
`tests/test_governance_coverage_phase_fourteen_checkpoint.py:1225-1228` and
`tests/test_governance_coverage_phase_fourteen_debt_closure.py:961-964`

**Issue.** `test_the_fence_mask_conforms_to_the_declared_specification` asserts **inside** the loop,
so it raises on the *first* mismatching case and reports only that name. Every
`message_substring` in `_MUTANTS` for M-01..M-06 is therefore a claim about
`_FENCE_SPEC_CASES` **declaration order**, not about which case is diagnostic. Reordering the table
— a semantically neutral edit a future author would make without thought — turns the harness red
with "message did not contain", which reads like a control regression rather than a formatting
change.

Relatedly, both spec tables carry the comment *"Each of the five new negative cases is the sole
named killer of exactly one mutant"*. Nothing enforces it. I checked it by hand and today it
happens to hold:

```
M-01 fence_blind:            credited='bare_backtick'                      ALL broken=10 cases   sole=False (by design)
M-02 lenient_closer:         credited='info_string_line_does_not_close...' ALL broken=1          sole=True
M-03 cross_character_closer: credited='closer_of_the_other_character...'   ALL broken=1          sole=True
M-04 two_character_run:      credited='two_backticks_are_not_a_fence'      ALL broken=1          sole=True
M-05 backtick_in_info_string:credited='backtick_in_a_backtick_info...'     ALL broken=1          sole=True
M-06 unbounded_opener_indent:credited='four_space_indent_is_code...'       ALL broken=1          sole=True
```

That is a fact about today's tables, not a property any test preserves.

**Fix.** Collect every mismatch and report them all, so the message is order-independent and the
exclusivity claim becomes checkable:

```python
def test_the_fence_mask_conforms_to_the_declared_specification() -> None:
    mismatches = [
        f"fence mask spec case {name!r} did not conform to its declared specification"
        for name, lines, expected_mask in _FENCE_SPEC_CASES
        if _fenced_line_mask(list(lines)) != list(expected_mask)
    ]
    assert not mismatches, "\n".join(mismatches)
```

`message_substring` then continues to work unchanged, and the "sole killer" claim can be pinned by
counting `"fence mask spec case"` occurrences in the failure message for M-02..M-06 — or the comment
should be deleted rather than left as an unenforced assertion.

---

### GE-08: "the unmutated baseline is fully green for every targeted module" is an overclaim

**File:** `tests/test_governance_gate_mutation_kills.py:515-527`, `:100-118`

**Issue.** `run_module_tests` excludes any callable with a required positional parameter — correct
for parametrized tests, but it means the baseline assertion covers only the zero-argument subset.
Measured:

```
test_governance_coverage_phase_fourteen_checkpoint  -> run 13, skipped 0
test_governance_coverage_phase_fourteen_debt_closure -> run 14, skipped 0
test_aa4_evidence_contract                          -> run 13, skipped 2
    ['test_malformed_record_is_rejected_with_the_specific_message',
     'test_schema_path_outside_the_frozen_bundle_is_refused']
test_aa4_live_runtime_purity                        -> run 10, skipped 0
```

Two of `test_aa4_evidence_contract`'s tests — including the traversal-refusal gate — are never
executed by the harness, yet the docstring asserts the baseline is "fully green for every targeted
module". `run_module_tests`' own docstring explains the exclusion honestly; the caller's does not.
This is the IN-01/GC-04/GD-05 class again: a docstring claiming more than the code enforces.

**Fix.** Have `run_module_tests` also return the excluded names, and state the bound:

```python
baseline_before = {module: run_module_tests(module) for module in _ALL_TARGET_MODULES}
for module, fails in baseline_before.items():
    assert not fails, (
        f"unmutated baseline (zero-argument tests only -- parametrized tests are excluded, see "
        f"run_module_tests) is not green before the sweep in {module.__name__}: {fails}"
    )
```

and amend the docstring to "fully green over every zero-argument module-level test".

---

### GE-09: `_has_nonempty_response_after` terminates a paragraph on a bare `startswith("#")`

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:210`

**Issue.** GD-09's stated repair routes both marker scans through `_marker_line_re` so *"the two
scans used to apply different boundary rules ... Routing both through this one helper makes that
impossible by construction."* The heading half of the same boundary was left as:

```python
if stripped_following.startswith("#"):
    break
```

This is unanchored (`.strip()`, so a 4+-space-indented `#` — CommonMark code — terminates), and it
matches `#foo`, which is not an ATX heading in CommonMark at all. It diverges from `_HEADING_RE`
(:144), which GD-14 explicitly bound to 0-3 spaces and `\s+`. Measured, against the shipped
classifier:

```
"DEVELOPER RESPONSE (VERBATIM):\n#1 and #2 approved, ship it\n"   -> DEFECT
"DEVELOPER RESPONSE (VERBATIM):\n     # approved\n"                -> DEFECT
```

A genuine developer response whose first line opens with `#` is discarded and the section reported
malformed. The direction is fail-closed, so this is not a fabrication risk — but this module
documents and pins three other accepted residuals (WR-02, WR-10, GD-09) at length, and this one is
neither documented nor pinned, while sitting inside the very function GD-09 claims made divergence
structurally impossible.

**Fix.** Route the heading boundary through the same pattern the rest of the module uses, and pin
the residual:

```python
if _HEADING_RE.match(following.rstrip()):
    break
```

Add a leg to `test_the_two_marker_scans_apply_the_same_boundary_rule` asserting a response opening
with `#1 approved` is now retained (or, if the decline is deliberate, document it beside WR-02's and
name the test that pins it).

---

### GE-10: `_HEADING_RE` misses CommonMark's empty ATX heading, so a section boundary can be silently skipped

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:144`

**Issue.** `^ {0,3}(#{1,6})\s+(.*)$` requires at least one whitespace character after the hashes. A
bare `##` on its own line is a valid (empty) ATX heading in CommonMark and is not matched.
`_checkpoint_sections` uses the heading list to compute where a section **ends** (`:414-422`), so an
unrecognised heading means a checkpoint section silently absorbs everything down to the next
recognised heading — including a following section's `RULED` / `DEVELOPER RESPONSE (VERBATIM):`
markers. Measured, the absorbed case classifies `DEFECT` (fail-closed, because the first empty
`VERBATIM` occurrence decides under WR-02), so this is a robustness gap rather than a fabrication —
but it is unbounded prose absorption in a classifier that is otherwise scrupulous about paragraph
boundaries.

`test_the_heading_scan_accepts_commonmark_indentation_and_declines_setext` pins indentation 0-3, 4,
and the setext decline; `_checkpoint_sections`' docstring names setext as *the* deliberate decline.
Neither mentions the empty-ATX form, so this reads as an oversight rather than a choice.

**Fix.**

```python
_HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*))?$")
```

and add a leg asserting a bare `##` line is found as a heading (and therefore closes a preceding
section), or record the decline explicitly in `_checkpoint_sections`' docstring alongside setext,
with a test that fails if it is silently reversed.

---

### GE-11: The `_import_targets` unit test asserts a subset, so it cannot see the false-positive direction

**File:** `tests/test_aa4_evidence_contract.py:627` and `tests/test_aa4_live_runtime_purity.py:172`;
resolution logic at `..._evidence_contract.py:118-119` / `..._live_runtime_purity.py:110-111`

**Issue.** Both copies of `test_the_import_target_extractor_resolves_relative_imports` assert
`expected <= actual`. A subset assertion cannot detect **over**-resolution — which is the exact
direction GD-04's repair could have introduced, and the direction the review brief asks about. An
`_import_targets` that unconditionally unioned in `{"hayes_verify", "hayes_verify.contracts", ...}`
would pass this test unchanged; it would be caught only incidentally, by the offender sweeps two
tests away.

Second, the repair ignores `node.level`'s **magnitude** and the scanned module's own position:

```python
base = package if node.level else ""
```

For `from .x import y` inside a hypothetical `hayes_verify/sub/mod.py`, the correct target is
`hayes_verify.sub.x`; this yields `hayes_verify.x`. The offender filter (`== FIRST_PARTY` or
`startswith(FIRST_PARTY + ".")`) is unaffected, so there is no live false positive today —
`hayes_verify` is flat, and both scanned modules sit directly under it. But the docstring says the
function *"resolves a non-zero `ast.ImportFrom.level` against `package`"* with no qualification, and
the default `package=FIRST_PARTY` is applied to whatever source text is handed in — including the
eight test files scanned by `test_git_provider_module_is_the_only_subprocess_importer_in_phase_two`,
which are not in `hayes_verify` at all.

I confirmed the two copies are logic-identical (AST comparison of the function bodies excluding
docstrings: identical) and that both `FIRST_PARTY` constants are `"hayes_verify"`.

**Fix.** Tighten the assertion and add the negative direction, in both copies:

```python
for source, expected in cases.items():
    actual = _import_targets(source)
    assert expected <= actual, (
        f"{source!r}: expected {expected} to be a subset of {actual} -- a relative import "
        f"form escaped resolution"
    )
    over = {t for t in actual if t.startswith(FIRST_PARTY)} - expected
    assert not over, (
        f"{source!r}: over-resolved to first-party targets nothing in the source implies: {over}"
    )
# and the false-positive control the repair needs:
assert not {t for t in _import_targets("import json\nfrom os import path\n")
            if t.startswith(FIRST_PARTY)}, "a non-relative stdlib import resolved to first-party"
```

Amend the docstring to state the bound: resolution is correct for `level == 1` in a module directly
under `package`, and is a deliberate over-approximation otherwise (which keeps the offender filter
fail-closed).

---

### GE-12: A stale docstring sentence states GE-01's defect as intended behaviour

**File:** `tests/test_governance_coverage_phase_fourteen_checkpoint.py:309-311`
**Also:** `tests/test_governance_coverage_phase_fourteen_debt_closure.py:146-148`

**Issue.** `_fenced_line_mask`'s docstring ends:

> *"Because every check strips the line first, an indented fence delimiter is handled identically to
> an unindented one."*

This survived GD-06 unedited, and it is now wrong twice over. It is false for the **opener**, which
GD-06 deliberately bound to 0-3 spaces on `rstrip()` — the paragraph immediately above it in the
same docstring says so. And for the **closer** it is a true description of GE-01: the sentence
records the unbounded behaviour as a design property, which is why four repairs have walked past it.
The debt-closure sibling says the opposite and is equally wrong in the other direction: *"The
closer's own indentation stays independently 0-3-bounded via its own strip."*

Two byte-adjacent docstrings, one asserting the closer is bounded and one asserting it is unbounded,
describing the same behaviour, neither matching the code. This is the fourth appearance of the
IN-01 / GC-04 / GD-05 class in these files, and it is the sentence that concealed a BLOCKER.

**Fix.** Replace both sentences with what the repaired code (per GE-01) does, and name the test:

> *"Opener and closer are independently bounded to CommonMark's 0-3-space limit, both matched on
> `line.rstrip()` — a delimiter run indented four or more spaces (or by a tab) is CommonMark code
> when no fence is open, and CommonMark content when one is. `four_space_indent_is_code_not_a_fence`
> and `four_space_indented_closer_does_not_close` in `_FENCE_SPEC_CASES` are the cases that fail if
> either bound is removed; mutants M-06 and M-09 in
> `tests/test_governance_gate_mutation_kills.py` are what prove those cases are load-bearing."*

Consider adding the check CLAUDE.md's threat-model rule implies: a test asserting that every
docstring sentence naming a bound is accompanied by a spec case exercising that bound. The
alternative is a fifth recurrence.

---

_Reviewed: 2026-09-09_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard — in-process module loading, no full-suite run, no source file modified_
_Finding-ID prefix: `GE-` (distinct from `CR-`/`WR-`/`IN-`, `GC-`, `GD-`)_
