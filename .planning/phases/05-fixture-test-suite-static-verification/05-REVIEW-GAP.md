---
phase: 05-fixture-test-suite-static-verification
reviewed: 2026-08-30T18:09:19Z
depth: standard
review_kind: gap-closure re-review (baseline 05-REVIEW.md, diff 427bf1ad44..HEAD)
files_reviewed: 11
files_reviewed_list:
  - tests/aa4_suite_coverage_analyser.py
  - tests/aa4_suite_netblock.py
  - tests/aa4_suite_structural_map.py
  - tests/fixtures/aa4_suite/aa4_suite_governance_map.json
  - tests/test_aa4_suite_analyser.py
  - tests/test_aa4_suite_coverage.py
  - tests/test_aa4_suite_credential_sweep.py
  - tests/test_aa4_suite_governed_stops.py
  - tests/test_aa4_suite_lint.py
  - tests/test_aa4_suite_offline.py
  - tests/test_aa4_suite_structural_map.py
findings:
  critical: 3
  warning: 14
  info: 0
  total: 17
status: issues_found
---

# Phase 5 gap-closure: Code Review Report

**Reviewed:** 2026-08-30T18:09:19Z
**Depth:** standard
**Files Reviewed:** 11
**Status:** issues_found

## Summary

### Are CR-01..CR-04 closed?

**As literally written, yes — all four.** Each fix carries at least one standing control that fails
if the fix is reverted; I checked that property specifically rather than taking it on trust.

| Baseline finding | Closed? | Control that fails on revert (measured) |
|---|---|---|
| CR-01 disconnected naming/driving | **Yes** | Reverting the connectedness rule re-credits exactly 14 extra codes to `test_primary_reason_precedence_is_frozen`; `test_the_launcher_tautology_credits_only_the_one_code_it_genuinely_drives` pins the credited set to `{LAUNCH_INSTALLATION_STATE_UNAVAILABLE}` and would fail with a readable diff. |
| CR-02 blind noqa regex | **Yes, for the four named forms** | `_noqa_codes_in_source` now returns `{'*'}` / `{'SIM103'}` / `{'E501'}` for bare, `ruff:` blanket, `ruff:`-coded and upper-case forms; five inline assertions pin all five shapes. |
| CR-03 PEM / token gaps | **Yes, for the named shapes** | Bare PKCS#8 and all five `gh?_` prefixes are detected; parametrized temp-path controls fail if either pattern is narrowed; `test_a_mismatched_pem_header_and_footer_do_not_match` pins the back-reference. |
| CR-04 suppression pin scanned 8 of 48 | **Yes** | Scan is now the derived 47-file surface (measured `len(_lint_surface_paths()) == 47`); `assert len(surface) > 8` plus the `tests/`-membership assertion plus `found == documented` all fail on a narrowing back to `src/`. |

The widening of `MODULE_ENTRY_POINTS` by three guard functions is **precisely scoped** — I re-ran
the analyser against the pre-widening allowlist and the delta is exactly the three residual codes
and four crediting locations, nothing else:

```
codes newly covered: ORCH_EXECUTION_STATE_SUBSTITUTION_REFUSED,
                     ORCH_RESULT_STATE_SUBSTITUTION_REFUSED,
                     RUNTIME_FROZEN_BINDING_SUBSTITUTION_REFUSED
new crediting locations: 4 (all three named tests, plus governed_stops' own result-state test)
```

That claim in the allowlist comment holds. So does the tautology-credit-of-1 claim.

### But the same class of defect is still live, in three places

The question I was asked to weight above all others — *did closing these findings introduce or leave
findings of the same class?* — answers yes, and I can prove all three by execution:

1. **CR-01's rule is suspended entirely on the `@pytest.mark.parametrize` path**, which is now
   load-bearing for **13 of 75 codes (17%)**. On that path there is no connectedness requirement
   *and no polarity requirement*: I measured that a code named only in a decorator and asserted only
   as **absent**, in a function that drives anything at all, is credited as positively covered. That
   is simultaneously CR-01's shape and the negative-only shape the analyser's own docstring says it
   refuses. The path has positive controls only.
2. **CR-02's regex still cannot see `# flake8: noqa`**, which I measured this session: `ruff
   --isolated` reports 2 findings on a probe file and **0** with that one line added. Same blanket
   effect as `# ruff: noqa`, same invisibility, same file.
3. **WR-03's nested-install guard is inert in the one configuration the module exists for.** Under
   `-p tests.aa4_suite_netblock` the plugin module and the module the tests import are two distinct
   objects with two distinct `_INSTALLED` flags. I ran it: the second install is **not** refused, and
   it records the first module's stubs as "originals" — verbatim the corruption the guard's own
   docstring says it prevents.

Two of these are prose asserting a control that does not exist where it matters. Per `CLAUDE.md`
that is the class weighted heaviest here, so they are classified BLOCKER rather than WARNING.

### What is genuinely good, and should not be re-litigated

`covered_by` (WR-08), the `_ABSENT` sentinel design (WR-03), the derived 47-file suppression scan
(CR-04), the `-z` NUL-delimited git parse and visible skip accounting (WR-07), the phase-derived
exclusion classifier with its refusal branch (WR-09), the long-form claim sentences replacing bare
substrings (WR-06), the `zip_longest` + trailing-byte diagnosis (WR-11), `min(...)` for the
tier-two default plus parametrizing all 24 (WR-02), and `_called_names` skipping nested scopes
(WR-01) are all real, correctly implemented, and each carries a control that fails on revert. I
verified WR-01 and WR-02 by direct probe. This is a substantially stronger artifact than the one
reviewed at 427bf1ad44.

---

## Critical Issues

### CR-G01: The `parametrize` exemption suspends both the connectedness rule and the polarity rule, and 13 of 75 codes depend on it

**File:** `tests/aa4_suite_coverage_analyser.py:24-27, 43-46, 261-263`;
`tests/test_aa4_suite_analyser.py:191-210`

**Issue:**
`_function_named_codes` applies CR-01's connectedness check only to `ast.Assert` statements. Any code
named inside a `@pytest.mark.parametrize` decorator is added to `positive` unconditionally
(`:261-263`), and `_polarity_refs` is never consulted for it. The only gate on the whole decorator
is `_function_drives_entry_point` over the *whole function body* — which is exactly the co-residence
predicate CR-01 was raised to remove.

Measured against the live tree (all via the analyser's own predicates, not a reimplementation):

```
codes whose ONLY credit is a parametrize-decorator reference: 13 of 75  (17% of the gate)
  EVIDENCE_CLOCK_MALFORMED, EVIDENCE_CLOCK_UNAVAILABLE,
  LAUNCH_IDENTITY_INSTALLATION_MISMATCH, LAUNCH_PERMISSION_UNRECOGNIZED,
  LAUNCH_SCOPE_NOT_TARGET_LIMITED, ORCH_AUTHORIZATION_NOT_ACTIVE, ORCH_CLOCK_MALFORMED,
  ORCH_{EVIDENCE,LAUNCHER,RUNTIME}_ENVELOPE_MALFORMED,
  ORCH_{EVIDENCE,LAUNCHER,RUNTIME}_ENVELOPE_PROVIDER_UNAVAILABLE
suppressing the exemption drops coverage 75 -> 62
```

Two independent holes, both measured through the shipped predicates:

```python
# (a) CR-01's shape, reconstituted under a decorator -- both codes credited, bound names = {}
@pytest.mark.parametrize("code", [EVIDENCE_SYNTHETIC_CODE, EVIDENCE_OTHER_CODE])
def test_example(code):
    assert code in PRECEDENCE_TUPLE      # a pure shape assertion
    acquire_governed_evidence()          # an unrelated drive
# -> drives=True  CREDITED=['EVIDENCE_OTHER_CODE', 'EVIDENCE_SYNTHETIC_CODE']

# (b) negative-only, credited as positive
@pytest.mark.parametrize("absent", [EVIDENCE_SYNTHETIC_CODE])
def test_example(absent):
    result = acquire_governed_evidence()
    assert absent not in result
# -> positive={'EVIDENCE_SYNTHETIC_CODE'}  negative_only=set()  drives=True
```

Hole (b) is not hypothetical in shape. `tests/test_aa4_run_orchestration.py:960-1013`'s decorator
carries both an `expect_present` and an `expect_absent` column naming the same two codes, and
`ORCH_AUTHORIZATION_NOT_ACTIVE`'s **only** crediting location in the entire tree is that function.
Its credit is correct today by the arrangement of the fixture data, not by any rule the analyser
applies.

The justification given for the blanket exemption (`:24-27`, `:43-46`) is that the verified real
case "supplies its code that way with no assert-level data dependency on it at all." Read the real
case (`tests/test_aa4_real_evidence.py:296-319`): line 314 is
`assert expected_code in codes`, where `expected_code` is the decorator's own parameter and `codes`
is transitively bound from the driving `_run` call. The real case has a positive, connected,
assert-level dependency on the parametrized value. The exemption granted is far wider than the case
cited requires, and the difference is precisely CR-01.

Finally, the two synthetic parametrize controls
(`test_synthetic_parametrize_with_same_file_helper_indirection_is_covered`,
and the real `test_parametrize_fed_case_with_helper_indirection_is_covered`) are **both positive**.
There is no control anywhere asserting that a disconnected or negated parametrize reference is
refused — the exact asymmetry that let CR-01 ship green.

**Fix:** Narrow the exemption to what the real case actually needs — the decorator's own parameter
names, referenced positively in a connected assert:

```python
def _parametrize_bound_param_names(decorator: ast.Call) -> set[str]:
    """The argument names a parametrize decorator binds: its first positional argument, whether a
    single "a" or a comma-joined "a, b" or an ("a", "b") tuple."""
    ...

def _function_named_codes(func_node, target_codes, connected_names):
    ...
    for decorator in func_node.decorator_list:
        if not _is_parametrize_decorator(decorator):
            continue
        bound_params = _parametrize_bound_param_names(decorator)
        # A decorator code counts only when one of the names the decorator binds is itself
        # referenced under POSITIVE polarity in a connected assert in this function's own body.
        if not _positively_referenced_and_connected(func_node, bound_params, connected_names):
            continue
        positive.update(_codes_in_node(decorator, target_codes))
```

and add the two missing negative controls — hole (a) and hole (b) above, verbatim — alongside the
existing positive ones. If a narrowing this large is judged out of scope for this phase, the honest
alternative is to **stop claiming the negative-polarity rule applies at all** (`:38-46` currently
says it does) and to record in the analyser docstring that 13 of 75 codes are credited by
co-residence, so a reader of the governance map knows which 13.

---

### CR-G02: `# flake8: noqa` is a whole-file blanket suppression ruff honours, and the widened CR-02 regex still cannot see it

**File:** `tests/test_aa4_suite_lint.py:273-275, 299-311`

**Issue:**
`_NOQA_DIRECTIVE` is `#\s*(?:ruff\s*:\s*)?noqa(...)`. The optional prefix group admits only `ruff:`.
Ruff also honours the flake8-compatibility form. Measured this session against this tree's own ruff,
with `--isolated` so no repository configuration is involved:

```
probe_a.py  (no directive)          -> BLE001 + F841, "Found 2 errors."
probe_b.py  (+ "# flake8: noqa")    -> "All checks passed!"
probe_c.py  (+ "# ruff: noqa")      -> "All checks passed!"
```

and against the shipped scanner:

```
'# flake8: noqa'          -> []      (should be ['*'])
'# flake8: noqa: BLE001'  -> []      (should be ['BLE001'] or ['*'])
```

This is CR-02 unclosed for one form, with identical impact: a single line at the top of
`src/hayes_verify/aa4_real_evidence.py` turns the entire named lint command green for that file,
`test_the_only_ruff_suppression_is_the_documented_one` reports the pinned set unchanged, and the
gate's own five non-vacuity assertions cannot surface it because none of them exercises this form.
The module docstring's claim at `:35-38` — "recognises every directive form ruff itself honours
(CR-02)" — is therefore false as written, which is the same defect class the file exists to gate.

**Fix:**

```python
_NOQA_DIRECTIVE = re.compile(
    r"#\s*(?:(?:ruff|flake8)\s*:\s*)?noqa(?:\s*:\s*(?P<codes>[A-Za-z0-9,\s]+))?", re.IGNORECASE
)
```

and add the two shapes to the mandatory control block, assembled through `_assemble_directive` like
the others:

```python
assert _noqa_codes_in_source(_assemble_directive("flake8: noqa")) == {_BLANKET_SUPPRESSION_SENTINEL}
assert _noqa_codes_in_source(_assemble_directive("flake8: noqa: BLE001")) == {"BLE001"}
```

Note ruff treats `# flake8: noqa: CODE` as a *blanket* file suppression, not a coded one, so
reporting the sentinel for that form is arguably the more truthful mapping — either is defensible,
silence is not.

---

### CR-G03: WR-03's nested-install guard is inert under the module's own named command, and the docstring states it as fact

**File:** `tests/aa4_suite_netblock.py:47-51, 149-181`;
`tests/test_aa4_suite_offline.py:120-132, 89-117`

**Issue:**
`_INSTALLED` is a module-level global. The baseline review already recorded that under
`-p tests.aa4_suite_netblock` the plugin is imported as `tests.aa4_suite_netblock` while
`test_aa4_suite_offline.py` imports it as `aa4_suite_netblock`, producing two distinct module
objects. The WR-03 fix did not remove that split; it added a guard that the split defeats. Measured
this session:

```
distinct module objects: True
a.install_network_block()           # what pytest_configure does under -p
b.install_network_block()           # what every channel test then does
NESTED INSTALL WAS NOT REFUSED across module objects
b recorded originals: every one of the 7 targets is module a's stub
after b.restore(...): socket.getaddrinfo is a._blocked_getaddrinfo == True
b._INSTALLED = False   a._INSTALLED = True
```

That is verbatim the failure `install_network_block`'s own docstring (`:152-157`) says the guard
prevents: "a second `install_network_block()` while already installed would snapshot the stubs this
call is about to install as though they were the real originals." It happens. The consequence is
benign *only* because module `a`'s stubs are also blocking stubs, i.e. the same accident the
baseline review called "a very thin guarantee to rest on" is still the thing holding this up.

`test_nested_install_is_refused` passes because it calls `install` twice through the *same* module
object, so it never exercises the configuration the module is designed for.

Second-order consequence, also measured: under `-p`, module `a` has already put `connect` into
`socket.socket.__dict__` before any test runs, so module `b`'s install never takes the `_ABSENT`
branch (`:175-176`) and `test_restore_network_block_puts_the_originals_back`'s `__dict__`-membership
assertion (`:114-117`) — WR-03's *second* fix — is vacuous under exactly the command this phase
names as its own. It is non-vacuous only under a plain `pytest` run, where the plugin never loads.

**Fix:** Anchor the installed-state on the interpreter, not on a module object, so the two module
identities share one flag:

```python
import sys

_STATE_KEY = "_hayes_verify_aa4_netblock_installed"

def _is_installed() -> bool:
    return getattr(sys, _STATE_KEY, False)

def install_network_block() -> dict[str, object]:
    if _is_installed():
        raise RuntimeError(
            "install_network_block() called while already installed (possibly through a second "
            "module object: `tests.aa4_suite_netblock` vs `aa4_suite_netblock`); a nested install "
            "would record the stub functions as originals"
        )
    ...
    setattr(sys, _STATE_KEY, True)
```

and add a control that reproduces the two-module-object shape rather than the same-module one:

```python
def test_nested_install_is_refused_across_both_module_identities() -> None:
    plugin = importlib.import_module("tests.aa4_suite_netblock")
    assert plugin is not aa4_suite_netblock, "the two-identity precondition no longer holds"
    originals = plugin.install_network_block()
    try:
        with pytest.raises(RuntimeError, match="already installed"):
            aa4_suite_netblock.install_network_block()
    finally:
        plugin.restore_network_block(originals)
```

Also correct or delete the "Idempotence (WR-03)" paragraph (`:47-51`) until the guard actually holds
in that configuration.

---

## Warnings

### WR-G01: "Connectedness" is name co-occurrence inside one assert, not dataflow, and is flow-insensitive

**File:** `tests/aa4_suite_coverage_analyser.py:250-260, 345-398`

**Issue:** `_function_named_codes` computes `referenced_names` over the *whole* `stmt.test` and
accepts the assert if any bound name appears anywhere in it. Nothing requires the bound value to
reach the compared expression. `_entry_point_bound_names` iterates `assigns` without regard to
statement order or rebinding. Measured, through the shipped predicates:

```
C  result = drive(); result = PRECEDENCE_TUPLE; assert CODE in result   -> CREDITED
D  codes = _describe(outcome); outcome = drive(); assert CODE in codes  -> CREDITED (bound before the drive exists)
E  outcome = drive(); assert PRECEDENCE == (CODE,) or outcome           -> CREDITED
```

Case E matters most: appending ` or outcome` to `test_primary_reason_precedence_is_frozen`'s frozen
tuple assert re-credits all 15 launcher codes with one token. `test_the_launcher_tautology_credits_
only_the_one_code_it_genuinely_drives` would catch it *for that one named function*; nothing catches
it anywhere else. The synthetic regression control
(`test_synthetic_tautology_plus_unrelated_drive_is_not_covered`) is defeated by the same token.

The module docstring (`:14-24`) describes what the code does accurately — this is not a false claim
— but "connectedness" as implemented is one predicate away from co-residence, and the phase record
should not describe it as dataflow.

**Fix:** Require the bound name to appear on the *opposite side of the comparison from the code
reference*, or at minimum inside the same `ast.Compare` node rather than anywhere in `stmt.test`;
and add case E as a named negative control. Seeding could also be made order-aware by walking
statements in source order and clearing a target's binding on rebinding to a non-driving value.

---

### WR-G02: The `_own_parameter_names` term is provably inert on the live tree and is the widest weakening of the connectedness rule

**File:** `tests/aa4_suite_coverage_analyser.py:319-328, 448, 454`

**Issue:** Measured: removing the parameter term from `connected_names` leaves coverage at
**75/75, with no code lost**. It buys nothing today. What it costs is that any test taking a pytest
fixture parameter can connect a pure shape assertion by naming the fixture:

```python
def test_example(tmp_path):
    acquire_governed_evidence()
    assert EVIDENCE_SYNTHETIC_CODE in PRECEDENCE and tmp_path is not None
# -> bound=[]  drives=True  CREDITED=['EVIDENCE_SYNTHETIC_CODE']
```

Every `_seal`-driven test in `tests/test_aa4_suite_governed_stops.py` takes `tmp_path`, so this is a
live shape in this phase's own file, not an imported one. A rule that is measurably inert and
measurably weakening should be deleted, not documented.

**Fix:** Delete the `| param_names` term (`:454`) and its helper, or narrow it to parameters the
function's own `parametrize` decorators bind — which is the only case the module docstring's
justification actually describes. Re-run the analyser to confirm 75/75 is unchanged (it is), then
add `test_synthetic_fixture_parameter_does_not_connect_a_shape_assertion` as the standing control.

---

### WR-G03: Driving calls bound by walrus, `for` target, or `with ... as` seed nothing and vanish from every diagnostic bucket

**File:** `tests/aa4_suite_coverage_analyser.py:357-361`

**Issue:** The seed is restricted to `ast.Assign`/`ast.AnnAssign`. Measured:

```
assert CODE in (result := drive())     -> positive=set()  drives=True  (no bucket at all)
for code in drive(): assert CODE == code -> positive=set()  drives=True
with drive() as result: assert CODE in result -> positive=set()  drives=True
```

The direction is safe (under-crediting, so the code lands in `uncovered` and the gate goes red), but
the code is reported neither in `named_but_not_driven` nor in `negative_only`, so a maintainer who
writes one of these three perfectly ordinary shapes gets "uncovered" with no indication why — and
the cheapest apparent remedy is another `MODULE_ENTRY_POINTS` widening, which is how the allowlist
grows without anyone deciding to grow it.

**Fix:** Extend the seed to `ast.NamedExpr` targets, `ast.For.target`, and `ast.withitem.
optional_vars`; or, at minimum, record such a case in a fifth `CoverageReport` bucket
(`driven_but_unseedable`) so the diagnostic names its own limitation.

---

### WR-G04: `tests/test_aa4_suite_analyser.py`'s docstring asserts the analyser is unchanged, and its allowlist-boundary test names a count that no longer exists

**File:** `tests/test_aa4_suite_analyser.py:38-39, 345-352`

**Issue:** Two stale claims in the file whose job is to pin the allowlist boundary.

1. `:38-39` — "No allowlist widening or helper-indirection change was made as a result of this
   validation -- `aa4_suite_coverage_analyser.py` is unchanged from Task 1." The allowlist **was**
   widened by three entries, as the comment 25 lines below (`:63-70`) records in full. The module
   docstring and the in-file comment now contradict each other, and the docstring is the one a
   reviewer reads first.
2. `:348` — "If empirical validation ever shows one of these **six** genuinely must be an entry
   point..." `_DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST` has **three** entries. The
   sanctioned-widening path this docstring describes was taken, and the count it quotes was not
   updated with it.

**Fix:** Rewrite `:38-39` to state what is true — the allowlist was widened by three guard
functions in 05-07 Task 2, and the Open Question 2 validation itself prompted none of it — and
change "six" to "three". Better: make the count derived rather than written, e.g.
`f"one of these {len(_DESCRIPTIVE_HELPERS_EXCLUDED_FROM_EVERY_ALLOWLIST)}"` is not available in a
docstring, so drop the number entirely.

---

### WR-G05: `test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name` is logically implied by its sibling and can never independently fail

**File:** `tests/test_aa4_suite_coverage.py:66-89`; `tests/aa4_suite_coverage_analyser.py:464-472`

**Issue:** WR-12(3) asked for the `-= set(covered)` subtraction to move out of the analyser so the
diagnostic buckets stay faithful. The analyser side was done — `negative_only` now holds 26 codes
and `named_but_not_driven` holds 6, all genuinely observed. The *gate* side was not touched: it
still computes `set(report.negative_only) - covered`. Whenever
`test_all_reason_codes_are_behaviour_coupled_covered` is green, `covered` is the complete 75-code
vocabulary, so both subtractions are empty by construction. Measured:

```
negative_only ⊆ covered            : True
named_but_not_driven ⊆ covered     : True
```

The assertion can only fire in a run where the primary gate is already red, and then it adds
nothing the primary gate has not already said. Its docstring — "A diagnostic bucket must never be,
on its own, a route to a green gate" — is enforced by nothing. The finding was relocated, not
closed.

**Fix:** Give the test an independent claim. The useful one is per-location, not per-code: assert
that no code's `covered_by` tuple consists *entirely* of locations that also appear in
`negative_only`'s provenance, or simply pin the two bucket sizes so a silent collapse of the
diagnostic (e.g. a future edit that empties `negative_only`) is visible:

```python
assert len(report.negative_only) >= 20, (
    "the negative-only diagnostic bucket has collapsed -- it is derived, not decorative"
)
```

---

### WR-G06: The noqa code class swallows prose, producing a "rule code" that is a whole sentence

**File:** `tests/test_aa4_suite_lint.py:273-275, 299-311`

**Issue:** The codes group is `[A-Za-z0-9,\s]+`, which matches letters and spaces. Measured:

```
'# noqa: SIM103 deliberately uniform shape' -> {'SIM103 DELIBERATELY UNIFORM SHAPE'}
'# noqa: BLE001 -- rationale after a dash'  -> {'BLE001'}
```

The existing suppressions all happen to use ` -- ` as the separator, which is why the gate is green.
A future contributor who writes the rationale without a punctuation separator — the more common
style — gets a red gate whose message names a rule code that does not exist, and the real code is
never reported under its own name. Ruff parses codes as alphanumeric runs and stops.

**Fix:** Match code tokens individually rather than slurping a span:

```python
_NOQA_DIRECTIVE = re.compile(
    r"#\s*(?:(?:ruff|flake8)\s*:\s*)?noqa(?:\s*:\s*(?P<codes>[A-Za-z]+[0-9]+(?:\s*,\s*[A-Za-z]+[0-9]+)*))?",
    re.IGNORECASE,
)
```

and add `'# noqa: SIM103 deliberately uniform shape' -> {'SIM103'}` as a control.

---

### WR-G07: The suppression rationale check is a whole-file substring search, not the adjacent-comment check its own comment claims

**File:** `tests/test_aa4_suite_lint.py:378-384, 445-450`

**Issue:** The constant's comment says "The rationale words each phase-added suppression's
**adjacent comment** must carry (D5-05)". The check is
`word.lower() in (REPO_ROOT / entry).read_text().lower()` — the whole file, lower-cased. The words
may sit in a docstring 400 lines from the suppression, in an unrelated comment, or in a string
literal, and the check passes. An edit that strips the inline explanation and leaves the phrase
anywhere else in the file — including in a comment *about* the stripping — satisfies T-5-36.

Related, same function: `_find_ruff_suppressions` scans raw file text, so a directive quoted inside
a docstring or string literal (where ruff does not honour it) is scored as a real suppression. The
scan surface is now 47 files including every AA4 test file, which makes that a live way for the gate
to go red for a non-suppression — and the cheapest apparent remedy is to relax the gate.

**Fix:** Locate the suppression's own line and check the rationale within it (or the comment lines
immediately above it):

```python
for entry, code in _PHASE_5_ADDED_RUFF_SUPPRESSIONS:
    lines = (REPO_ROOT / entry).read_text(encoding="utf-8").splitlines()
    carrier = [ln for ln in lines if code in ln and _NOQA_DIRECTIVE.search(ln)]
    assert len(carrier) == 1, f"{entry}: expected exactly one {code} directive, found {len(carrier)}"
    for word in _SUPPRESSION_RATIONALE_WORDS[(entry, code)]:
        assert word.lower() in carrier[0].lower(), (
            f"{entry}: {code}'s own line does not carry the rationale phrase {word!r}"
        )
```

and restrict the scanner to comment tokens via `tokenize.generate_tokens` filtered to
`tokenize.COMMENT`, so a quoted directive is not miscounted.

Minor, same block: `_SUPPRESSION_RATIONALE_WORDS[(entry, code)]` raises `KeyError` rather than a
readable assertion if a third suppression is pinned without a rationale entry.

---

### WR-G08: The widened PEM pattern's controls are drawn from the pattern's own alphabet, so they cannot surface what it still misses

**File:** `tests/test_aa4_suite_credential_sweep.py:99-101, 341, 360-378`

**Issue:** CR-03's named shapes are closed — I confirmed bare PKCS#8 and all five `gh?_` prefixes
now match. But `[A-Z ]+` admits only upper-case letters and spaces, and the fence must terminate at
`PRIVATE KEY`. Measured against `_is_offender`, complete blocks written with matching fences:

```
PRIVATE KEY                  detected=True
RSA PRIVATE KEY              detected=True
OPENSSH PRIVATE KEY          detected=True
EC PRIVATE KEY               detected=True
ENCRYPTED PRIVATE KEY        detected=True
SSH2 ENCRYPTED PRIVATE KEY   detected=False   <- digit in the key type
PGP PRIVATE KEY BLOCK        detected=False   <- gpg --export-secret-keys, the fence ends in BLOCK
rsa private key              detected=False   <- lower case
```

`_KEY_TYPE_FRAGMENTS = ("", "RSA ", "EC ", "DSA ", "OPENSSH ", "ENCRYPTED ")` is a strict subset of
the alphabet the pattern already accepts, so the parametrized control set is structurally incapable
of detecting the alphabet's boundary. That is the same relationship the baseline review flagged for
the pre-CR-03 controls: the widening moved the boundary and moved the controls with it.

A GPG-exported secret key is a plausible artifact for this repository to acquire — it is the one
credential form a governance-record repository is most likely to end up holding.

**Fix:**

```python
PEM_PATTERN: re.Pattern[str] = re.compile(
    r"-----BEGIN ((?:[A-Z0-9 ]+ )?PRIVATE KEY(?: BLOCK)?)-----.*?-----END \1-----",
    re.DOTALL | re.IGNORECASE,
)
```

and extend `_KEY_TYPE_FRAGMENTS` with `"SSH2 ENCRYPTED "` and add a `_KEY_FENCE_SUFFIXES`
parametrize axis covering `""` and `" BLOCK"`, plus one lower-case case — so each of the three
alphabet dimensions has a control that fails if the class is narrowed back.

Note: `re.IGNORECASE` on `[A-Z0-9 ]+` also widens what the back-reference can bridge; keep
`test_a_mismatched_pem_header_and_footer_do_not_match` and add a mixed-case mismatch arm to it.

---

### WR-G09: `errors="replace"` reintroduces name-based exclusion from the sweep for non-UTF-8 paths outside the six protected prefixes

**File:** `tests/test_aa4_suite_credential_sweep.py:115-139, 285-297`

**Issue:** WR-07's `-z` change closes the quoting and embedded-newline halves of the problem. It does
not close the third: `cp.stdout.decode("utf-8", errors="replace")` turns any non-UTF-8 path byte
into U+FFFD, so `REPO_ROOT / entry` names a file that does not exist, `path.is_file()` is false, and
the entry becomes a skip. The skip is now *visible*, which is the real improvement — but the only
assertions on it are (a) no skip under `src/ tests/ schemas/ scripts/ pilots/ .planning/`, and (b)
`read_count >= 0.9 * len(surface)`. On the ~980-entry surface that permits **~98 paths to go unread
with no diagnostic at all**, provided none is under those six prefixes. The docstring's claim
"every tracked-plus-untracked path in the repository" is still not what is enforced.

**Fix:** Decode with `surrogateescape` and open through the same encoding so a non-UTF-8 name is
still openable:

```python
decoded = cp.stdout.decode("utf-8", errors="surrogateescape")
```

and either tighten the floor to `read_count == len(surface) - len(_PINNED_UNREADABLE_PATHS)` with the
unreadable set pinned the way `_PINNED_EXCLUDED_FILES` is, or state the 10% allowance in the module
docstring where the "repository-wide" claim is made.

---

### WR-G10: WR-10's value-shape check misses the timestamp form this repository actually uses

**File:** `tests/aa4_suite_structural_map.py:112-136`;
`tests/test_aa4_suite_structural_map.py:239-249`

**Issue:** Measured against `_value_looks_volatile`:

```
'2026-08-30T14:51:06Z'        -> True    <- the form the control uses
'2026-08-29T00:00:00+00:00'   -> False   <- the form this repo's own fixtures and provenance use
'2026-08-30 14:51:06Z'        -> False   <- space separator
'a4617a4cb4dd0000'  (16 hex)  -> False   <- falls in the hole between {7,12} and {40,}
'defaced'                     -> True    <- false positive: an ordinary word of hex letters
{'stamp': 1756500000}         -> False   <- integer epoch under an innocuous key
```

`_ISO_TIMESTAMP_VALUE_PATTERN` ends `(?:\.\d+)?Z?`, so a numeric UTC offset fails `fullmatch`. Every
`collected_at_utc` / `window_start_utc` value in this phase's own fixtures uses `+00:00`. The single
control (`:247`) uses the `Z` form, so the gap is invisible to the suite. The 13-to-39-hex hole
covers short git object ids longer than `--short` default. And `contains_volatile_measurement`
inspects `str` values only, so an epoch integer or a float duration under a non-marker key passes.

None of these is currently in the committed map, so the gate is not wrong today — but WR-10's whole
point was to catch what a key-name predicate cannot see, and its controls prove only the shapes its
patterns already match.

**Fix:**

```python
_ISO_TIMESTAMP_VALUE_PATTERN = re.compile(
    r"\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?"
)
_HEX_ID_VALUE_PATTERN = re.compile(r"[0-9a-fA-F]{7,}")   # one range, no 13-39 hole
```

Keep a small allowlist for hex-letter words if `defaced`-class false positives matter, add controls
for the `+00:00` and space-separator forms, and either add an integer/float shape check or state in
the docstring that only string values are inspected.

---

### WR-G11: `_diverging_map_message`'s `next(...)` has no default — the trailing comma only looks like one

**File:** `tests/test_aa4_suite_structural_map.py:53-62`

**Issue:**

```python
    first_diff = next(
        ( i for i, (a, b) in enumerate(itertools.zip_longest(...)) if a != b ),
    )
```

The trailing comma closes a one-argument call; `next()` therefore raises `StopIteration` on an empty
iterator rather than returning a default. It is unreachable today because the caller has already
established `produced_lines != golden_lines`, which guarantees a differing index. But `_missing =
object()` plus the trailing comma read exactly like a default argument that was dropped during the
WR-11 edit, and the failure mode — `StopIteration` raised while constructing the diagnostic message
that WR-11 exists to produce — is the worst possible place for it.

**Fix:** `next((...), -1)` with an explicit guard, or restructure so the sentinel case is impossible
by construction and say so:

```python
    first_diff = next(
        (i for i, (a, b) in enumerate(itertools.zip_longest(produced_lines, golden_lines,
                                                            fillvalue=_missing)) if a != b),
        None,
    )
    assert first_diff is not None, "unreachable: the line lists were already known to differ"
```

---

### WR-G12: The netblock's title says eight entry points; `_PATCH_TARGETS` has seven

**File:** `tests/aa4_suite_netblock.py:1, 58-66`

**Issue:** Line 1: "A `-p`-loaded pytest plugin that blocks **eight** in-process socket entry
points." The paragraph immediately below names seven, `_PATCH_TARGETS` holds seven, `_STUBS` holds
seven, and `test_network_block_raises_on_each_patched_channel` parametrizes over seven. Nothing
asserts the count, so the discrepancy is invisible to the suite. `sendmsg` was considered and
correctly rejected (`:18-22`); the title appears to have been written for the eight-target version
and not adjusted.

This is small, but it is the file whose docstring the phase pins as an executable claim
(`_NETBLOCK_REQUIRED_CLAIMS`) — a wrong count in a pinned docstring is exactly the artifact class
Phase 6 reads.

**Fix:** Change "eight" to "seven", and make the count derived rather than written by adding it to
the pinned-claim mechanism:

```python
def test_the_netblock_docstring_names_its_own_target_count() -> None:
    assert f"blocks {len(aa4_suite_netblock._PATCH_TARGETS)} in-process socket entry points" in (
        aa4_suite_netblock.__doc__ or ""
    )
```

---

### WR-G13: The test-pinned offline claim overclaims relative to the netblock's own WR-04 paragraph

**File:** `tests/test_aa4_suite_offline.py:6-7, 432-435`

**Issue:** `_OFFLINE_REQUIRED_CLAIMS[0]` pins the sentence "the socket block covers the in-process
channel and not the subprocess channel", and `test_offline_claim_records_both_channels_and_their_
limits` asserts it is present. The netblock's own docstring (`:13-23`) says the opposite about the
first half: `socket.socket.listen` and `socket.socket.accept` remain open, direct use of
`_socket.socket` remains open, `sendmsg` remains open. The block covers *part* of the in-process
channel.

So the phase now has a test that *enforces the presence of* a sentence that a sibling module's
docstring explicitly contradicts. WR-06's fix made the claim enforceable; it did not check that the
claim was true.

**Fix:** Narrow the pinned sentence to the true one and update the docstring it is drawn from:

```python
_OFFLINE_REQUIRED_CLAIMS: tuple[str, ...] = (
    "the socket block covers the seven named in-process entry points and not the subprocess "
    "channel, and not every in-process channel",
    "that opt-in limit is what keeps the block from silently becoming unconditional",
)
```

---

### WR-G14: The named-transitive import closure records one edge of at least four of identical shape — including one in the file it was written for

**File:** `tests/test_aa4_suite_offline.py:192-208, 300-311, 242-256`

**Issue:** `_TRANSITIVE_NETWORK_CAPABLE_IMPORTS` records `test_aa4_suite_credential_sweep ->
{subprocess}` and nothing else. Its own comment justifies rejecting a generic closure ("incidental
co-residence, not real capability") — sound reasoning, but by that same standard three further edges
qualify and are absent. Measured against the shipped helpers:

```
tests/aa4_suite_structural_map.py       reported=['subprocess']  sanctioned=['subprocess']
   sibling AA4 imports = aa4_suite_coverage_analyser, test_aa4_suite_credential_sweep,
                         test_aa4_suite_lint
   -> aa4_suite_coverage_analyser is itself sanctioned for 'importlib'; that edge is unrecorded

tests/test_aa4_suite_structural_map.py  reported=[]              sanctioned=[]
   sibling AA4 imports = aa4_suite_coverage_analyser (importlib),
                         aa4_suite_structural_map (subprocess, transitively)
   -> reports nothing at all

tests/test_aa4_suite_credential_sweep.py reported=['subprocess']
   sibling AA4 imports = test_aa4_launcher_purity, itself sanctioned for 'importlib'
```

The file WR-05 was raised about — `tests/aa4_suite_structural_map.py` — still under-reports its own
capability set. `test_suite_wide_network_capable_imports_are_confined`'s docstring says the gate is
"closed against WR-05's dynamic ... and named-transitive import holes"; it is closed against one
named edge.

**Fix:** Either record all four edges explicitly (keeping the hand-maintained discipline, since it is
a small and stable set), or compute a closure restricted to modules that are *already sanctioned*
— which is exactly the "real capability, not co-residence" criterion the comment states, and cannot
pull in the dozen phantom entries the comment warns about, because an unsanctioned sibling
contributes nothing:

```python
def _sanctioned_capability_of(head: str) -> frozenset[str]:
    for entry, caps in _SANCTIONED_NETWORK_CAPABLE_IMPORTS.items():
        if Path(entry).stem == head:
            return caps
    return frozenset()
```

Then widen `_SANCTIONED_NETWORK_CAPABLE_IMPORTS` to the set the closure actually finds and record
the widening, so the gate says what it enforces.

---

## Method note

Every measurement above was produced with `./.venv/Scripts/python.exe` (T-1-28), read-only, against
the live tree. No repository file was modified; the only writes were to the session scratchpad and
to this review file. No `ruff --fix`, no repo-wide `ruff check`, no `git clean`/`reset`/`stash`/
`checkout --`. The one ruff invocation was `ruff check --isolated` against two throwaway files in
the scratchpad, outside the repository, to establish `# flake8: noqa` behaviour independently of
this repository's configuration.

---

_Reviewed: 2026-08-30T18:09:19Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
