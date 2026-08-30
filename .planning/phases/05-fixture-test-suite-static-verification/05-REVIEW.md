---
phase: 05-fixture-test-suite-static-verification
reviewed: 2026-08-30T14:51:06Z
depth: standard
files_reviewed: 13
files_reviewed_list:
  - src/hayes_verify/aa4_real_evidence.py
  - tests/aa4_suite_coverage_analyser.py
  - tests/aa4_suite_netblock.py
  - tests/aa4_suite_structural_map.py
  - tests/fixtures/aa4_suite/aa4_suite_governance_map.json
  - tests/test_aa4_suite_analyser.py
  - tests/test_aa4_suite_checkpoint_record.py
  - tests/test_aa4_suite_coverage.py
  - tests/test_aa4_suite_credential_sweep.py
  - tests/test_aa4_suite_governed_stops.py
  - tests/test_aa4_suite_lint.py
  - tests/test_aa4_suite_offline.py
  - tests/test_aa4_suite_structural_map.py
findings:
  critical: 4
  warning: 12
  info: 0
  total: 16
status: issues_found
---

# Phase 5: Code Review Report

**Reviewed:** 2026-08-30T14:51:06Z
**Depth:** standard
**Files Reviewed:** 13
**Status:** issues_found

## Summary

Phase 5 builds four suite-wide gates (reason-code coverage, credential sweep, lint/suppression
pin, offline confinement) plus a committed structural map. The gates are unusually well-documented
and carry real non-vacuity controls. That is exactly why the defects below matter: every one of
them is a gate whose *narrative* claims more than its *assertions* enforce — the WR-04 / T-1-19
shape `CLAUDE.md` names as this repository's recurring failure.

Four findings are proven by execution against the live tree, not inferred:

- The coverage analyser credits a **vocabulary-shape tautology test with all 15 `LAUNCH_` codes**
  (20% of the 75-code gate). Measured. The gate cannot detect deletion of the genuinely dedicated
  launcher tests.
- The suppression gate's regex cannot see `# noqa` (bare), `# ruff: noqa` (file-level blanket, all
  rules), or `# NOQA:` — the three widest suppression forms ruff honours. Measured.
- The credential sweep's PEM pattern does not match `-----BEGIN PRIVATE KEY-----` (PKCS#8), and its
  token pattern does not match `gho_`/`ghu_`/`ghr_` — including the user-to-server token type
  GitHub Apps issue, which is this milestone's own subject matter. Measured.
- Phase 5 added a **second** ruff suppression (`# noqa: BLE001`,
  `tests/test_aa4_suite_checkpoint_record.py:223`), falsifying the pinned
  `_PHASE_5_ADDED_RUFF_SUPPRESSIONS` (`len == 1`) and D5-05's "exactly one documented exception".
  The gate is scoped to `src/hayes_verify/aa4_*.py` and structurally cannot see it.

The one `src/` edit this phase made (`# noqa: SIM103` plus rationale at
`aa4_real_evidence.py:289-293`) **is** behaviour-neutral — confirmed by diff against
`4740acc4fa^`: four comment lines and one trailing comment, no logic change. `SIM103` is confirmed
enabled in this tree's resolved ruff settings, so the suppression is not inert.

The structural-map generator and its byte comparison **are** genuinely coupled
(`serialize_structural_map(build_structural_map())` vs `GOLDEN_PATH.read_text`), and the committed
map's `module_code_counts` (15+15+16+29 = 75) reconciles with the derived vocabularies.

## Critical Issues

### CR-01: The coverage analyser credits a vocabulary-tautology test with all 15 `LAUNCH_` codes — the gate it defines cannot fail

**File:** `tests/aa4_suite_coverage_analyser.py:198-253`, `tests/test_aa4_suite_coverage.py:25-33`
**Issue:**
The analyser's own docstring states its purpose: "naming without driving, driving without naming,
or naming only under a negated comparison — is not coverage; it is the exact
`test_reason_vocabulary_is_internally_consistent` false-green shape this analyser is built to
refuse."

It does not refuse the shape. It refuses only *naming with no drive anywhere in the same function*.
Measured against the live tree:

```
tests/test_aa4_github_app_launcher.py::test_primary_reason_precedence_is_frozen
  positively named codes: 15   (the entire aa4_github_app_launcher vocabulary)
  drives entry point:     True
```

That function is a frozen-tuple shape assertion — `assert PRIMARY_REASON_PRECEDENCE == (...)`
listing all 15 codes (`:443-459`) — followed by one *unrelated* `_build(...)` call whose only
behavioural assertion is `result["primary_reason"] == LAUNCH_INSTALLATION_STATE_UNAVAILABLE`
(`:461-465`). The analyser credits it with covering all fifteen, because "names a code" and "drives
an entry point" are evaluated as two independent predicates over the whole function body, never
connected to each other.

Consequences, all real today:

1. **The gate cannot detect loss of the genuine tests.** Delete `test_scope_refusals` and
   `test_provider_exception_is_converted` and `analyse_coverage()` still reports
   `LAUNCH_SCOPE_NOT_TARGET_LIMITED`, `LAUNCH_CREDENTIAL_PROVIDER_UNAVAILABLE` and
   `LAUNCH_INSTALLATION_STATE_UNAVAILABLE` as covered, and
   `test_all_reason_codes_are_behaviour_coupled_covered` stays green. Twenty percent of the 75-code
   gate rests on one tautology test.
2. **The committed reviewer-facing artifact records the wrong test.** The golden map
   (`tests/fixtures/aa4_suite/aa4_suite_governance_map.json:112,118,125`) names
   `test_primary_reason_precedence_is_frozen` as the covering test for those three codes. It is
   not; the dedicated tests are `test_provider_exception_is_converted` (`:399`) and
   `test_scope_refusals` (`:266`). `covered[code]` records the first hit in sorted-function order
   and `"test_pri…" < "test_pro…" < "test_sco…"`, so the tautology always wins the attribution.
   Phase 6 reads this map.
3. `tests/test_aa4_suite_governed_stops.py:263-286` documents doing exactly this on purpose: it
   adds a `_seal(tmp_path=tmp_path)` call "so the assertion sits alongside a real governed-stop
   drive rather than standing alone" for a code the entry point structurally cannot produce. The
   rule is already known to be satisfiable by co-location.

**Fix:** Require the drive and the naming to be *connected*, not merely co-resident. The minimal
version: only count a code named in an `assert` whose test expression is data-dependent on a name
bound from an entry-point (or one-level-helper) call in the same function.

```python
def _entry_point_result_names(func_node, top_level_funcs, allowlist) -> set[str]:
    """Names bound by `x = entry_point(...)` / `x = helper(...)` in this function's own body."""
    bound: set[str] = set()
    for stmt in _statements_in_function(func_node):
        if not isinstance(stmt, (ast.Assign, ast.AnnAssign)):
            continue
        value = stmt.value
        if not isinstance(value, ast.Call):
            continue
        callee = value.func
        name = callee.id if isinstance(callee, ast.Name) else getattr(callee, "attr", None)
        drives = name in allowlist or (
            name in top_level_funcs
            and _called_names(top_level_funcs[name]) & allowlist
        )
        if not drives:
            continue
        targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
        for target in targets:
            if isinstance(target, ast.Name):
                bound.add(target.id)
    return bound
```

then, in `_function_named_codes`, count an assert's codes only when
`_codes_in_node(stmt.test, ...)` co-occurs with a reference to one of those bound names (or to a
`pytest.mark.parametrize` argument consumed by such an assert). If that is judged too large a
change for this phase, the honest alternative is to **narrow the docstring claim** and add an
explicit named exclusion list of shape-assertion functions
(`test_primary_reason_precedence_is_frozen`, `test_reason_vocabulary_is_internally_consistent`)
that may never be a covering location — with `test_the_tautology_test_covers_nothing` generalised
to assert that no code's covering location is any of them.

---

### CR-02: The ruff suppression gate cannot see the three widest suppression forms

**File:** `tests/test_aa4_suite_lint.py:201-211`
**Issue:**
`_NOQA_PATTERN = re.compile(r"#\s*noqa:\s*([A-Z0-9]+(?:\s*,\s*[A-Z0-9]+)*)")` requires a colon and
lowercase `noqa`. Measured against the pattern:

| source line | ruff effect | `_noqa_codes_in_source` |
|---|---|---|
| `x = 1  # noqa` | suppresses **every** rule on that line | `None` |
| `# ruff: noqa` | suppresses **every rule in the whole file** | `None` |
| `# ruff: noqa: SIM103` | file-level SIM103 suppression | `None` |
| `y = 2  # NOQA: E501` | suppresses E501 (ruff matches case-insensitively) | `None` |

`test_the_only_ruff_suppression_is_the_documented_one` exists so that "'passes clean' must not
come to mean 'everything inconvenient was suppressed'" (`:266-267`). A single `# ruff: noqa` line
added to `src/hayes_verify/aa4_real_evidence.py` turns the entire named lint command green for that
file, and this gate reports the pinned set unchanged. The gate's own non-vacuity control
(`:287`) uses `# noqa: SIM999` — the one form the pattern does match — so the hole is invisible to
the test suite.

The gate also does not pin ruff's *configuration*: `pyproject.toml`'s `[tool.ruff]` currently
carries only `line-length`, but a later `[tool.ruff.lint] ignore = [...]` or
`per-file-ignores = {...}` would suppress rules repository-wide with no `# noqa` anywhere and no
detection here.

**Fix:**

```python
# Detect every directive ruff honours: bare, coded, file-level, any case.
_NOQA_DIRECTIVE = re.compile(r"#\s*(?:ruff\s*:\s*)?noqa(?:\s*:\s*(?P<codes>[A-Za-z0-9, ]+))?", re.IGNORECASE)

def _noqa_codes_in_source(source_text: str) -> set[str]:
    """Every rule code named by a noqa directive. A bare/blanket directive is reported as the
    sentinel "*" so it can never be silently absent from the pinned set."""
    codes: set[str] = set()
    for line in source_text.splitlines():
        for match in _NOQA_DIRECTIVE.finditer(line):
            raw = match.group("codes")
            if raw is None:
                codes.add("*")
            else:
                codes.update(code.strip().upper() for code in raw.split(",") if code.strip())
    return codes
```

Add controls for all four rows of the table above, and extend
`test_pytest_configuration_is_unmodified_and_declares_no_addopts_change` to assert
`config["tool"]["ruff"]` carries no `lint.ignore`, `lint.per-file-ignores`, `exclude`, or
`extend-exclude` key.

---

### CR-03: The credential sweep misses PKCS#8 private keys and three of five GitHub token prefixes

**File:** `tests/test_aa4_suite_credential_sweep.py:66-70`
**Issue:**
This sweep is the *only* enforcing check behind TEST-03 ("no credential or key material in the
repository"). Measured against the committed patterns:

```
PEM_PATTERN  -----BEGIN PRIVATE KEY-----          -> NO MATCH   (PKCS#8, the modern default)
PEM_PATTERN  -----BEGIN RSA PRIVATE KEY-----      -> match
PEM_PATTERN  -----BEGIN OPENSSH PRIVATE KEY-----  -> match
PEM_PATTERN  -----BEGIN EC PRIVATE KEY-----       -> match
TOKEN_PATTERN ghp_<36>  -> match      (personal access token)
TOKEN_PATTERN ghs_<36>  -> match      (installation token)
TOKEN_PATTERN gho_<36>  -> NO MATCH   (OAuth token)
TOKEN_PATTERN ghu_<36>  -> NO MATCH   (GitHub App user-to-server token)
TOKEN_PATTERN ghr_<36>  -> NO MATCH   (refresh token)
```

`[A-Z ]+PRIVATE KEY` demands at least one character *before* `PRIVATE KEY`, so the bare PKCS#8
header — what `openssl pkcs8`, `ssh-keygen -m PKCS8`, and most key-conversion paths emit — is
structurally unmatchable. `gh[ps]_` covers two of the five prefixes GitHub issues; `ghu_` is the
user-to-server token type a GitHub App produces, which is precisely the credential class this
milestone is about.

Both mandatory controls (`:249-292`) exercise only `RSA PRIVATE KEY` and `ghp_`, so the gate's own
non-vacuity proof cannot surface either gap. This is a green gate whose scan surface is real but
whose patterns cannot match the shapes it claims to detect.

**Fix:**

```python
TOKEN_PATTERN: re.Pattern[str] = re.compile(r"gh[pousr]_[A-Za-z0-9]{36,}")
PEM_PATTERN: re.Pattern[str] = re.compile(
    r"-----BEGIN ((?:[A-Z ]+ )?PRIVATE KEY)-----.*?-----END \1-----", re.DOTALL
)
```

and extend `test_the_sweep_reports_real_shaped_material_written_to_a_temp_path` to parametrize over
every prefix in `{ghp_, gho_, ghu_, ghs_, ghr_}` and every key type in
`{"", "RSA ", "EC ", "DSA ", "OPENSSH ", "ENCRYPTED "}`, each written to a `tmp_path` file, so a
future narrowing of either pattern fails a named control.

---

### CR-04: Phase 5 added a second ruff suppression; the pinned "exactly one" claim is false and the gate cannot see it

**File:** `tests/test_aa4_suite_checkpoint_record.py:223`, `tests/test_aa4_suite_lint.py:248-254,265-283`
**Issue:**
`_PHASE_5_ADDED_RUFF_SUPPRESSIONS` is documented as "the single suppression this phase adds —
D5-05's one documented byte-level exception. A second suppression added by this phase requires a
deliberate edit to this constant and cannot arrive quietly (T-5-35)", and pinned by
`assert len(_PHASE_5_ADDED_RUFF_SUPPRESSIONS) == 1`.

Phase 5 added a second one:

```python
# tests/test_aa4_suite_checkpoint_record.py:223
except BaseException as exc:  # noqa: BLE001 -- must observe pytest's own Skipped type too
```

`BLE001` is confirmed enabled in this tree's resolved ruff settings (`ruff check --show-settings`,
ruff 0.16.3), and `tests/test_aa4_*.py` is inside the named lint command's surface
(`_LINT_COMMAND_PATTERNS[2]`), so this is a live suppression on the linted surface. It arrived
quietly, exactly as T-5-35 says it must not.

The gate cannot see it because `test_the_only_ruff_suppression_is_the_documented_one` scans
`(REPO_ROOT / "src" / "hayes_verify").glob("aa4_*.py")` only — 8 files out of the 48-file lint
surface the committed structural map records. The narrowing is disclosed in the docstring, but the
D5-05 claim it protects ("SIM103 is closed by exactly one line-scoped suppression, this phase's one
documented exception") is a claim about the phase, not about `src/`.

Separately, the deviation comment at `:223-234` records a measured fact that is measurably wrong:
"ruff's own error output — which never reports rule `BLE001` because it is not in ruff's default
rule selection (`pyproject.toml` selects nothing explicitly)". `BLE001` **is** in the enabled rule
set for this tree. Ruff does not report it because the seven `# noqa: BLE001` comments suppress it.
A written-down measurement that inverts cause and effect is the same class of defect this file
exists to gate.

**Fix:** Widen the scanner to the full lint surface and pin the test-side suppressions too:

```python
def _lint_surface_paths() -> list[Path]:
    return sorted(REPO_ROOT / entry for entry in _derive_aa4_lint_surface())

_PHASE_5_ADDED_RUFF_SUPPRESSIONS: frozenset[tuple[str, str]] = frozenset(
    {
        ("src/hayes_verify/aa4_real_evidence.py", "SIM103"),
        ("tests/test_aa4_suite_checkpoint_record.py", "BLE001"),
    }
)
assert len(_PHASE_5_ADDED_RUFF_SUPPRESSIONS) == 2
```

and correct the `:223-234` comment to state the true reason (`BLE001` is enabled and suppressed by
the seven existing comments), or delete the incorrect sentence.

## Warnings

### WR-01: `_called_names` walks into nested functions, contradicting its own module's stated rule

**File:** `tests/aa4_suite_coverage_analyser.py:172-187, 221-234`
**Issue:** `_statements_in_function` appends a nested `FunctionDef`/`ClassDef` to `statements`
(`:180`) *before* the `continue` that stops descending into it (`:181-182`). `_called_names` then
runs `ast.walk(stmt)` over that whole nested node (`:226`), collecting every call inside it. The
docstring says the traversal recurses "never into a nested function, async function, or class
definition — 'in that function's own body' (D5-02), not in a helper it calls."

Measured:

```python
def test_example():
    def _never_called():
        return acquire_governed_evidence()
    assert EVIDENCE_SYNTHETIC_CODE in [1]
# _function_drives_entry_point(...) -> True
```

A defined-but-never-invoked nested function credits the drive. The asymmetry runs in the
false-green direction: asserts inside nested functions are correctly *excluded* from naming, while
calls inside them are *included* for driving.

**Fix:** Track the two traversals separately — keep `_statements_in_function` for naming, and give
`_called_names` its own walk that skips nested scopes:

```python
def _called_names(func_node) -> set[str]:
    names: set[str] = set()
    for stmt in _statements_in_function(func_node):
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue          # the enclosing walk already refused to descend; do not re-enter here
        for node in ast.walk(stmt):
            ...
```

---

### WR-02: `_DEFAULT_TIER_TWO_CODE` is drawn nondeterministically from a `frozenset`

**File:** `tests/test_aa4_suite_governed_stops.py:85, 232`
**Issue:** `next(iter(orch_module.UPSTREAM_TIER_TWO_REASON_CODES))` selects an arbitrary element of
a 24-element `frozenset` of strings. String hashing is randomised per process, so the selected code
differs on every run — measured across five interpreter invocations:

```
RUNTIME_EVIDENCE_REQUEST_METHOD_REFUSED
LAUNCH_PERMISSION_SHORTFALL
LAUNCH_IDENTITY_APP_MISMATCH
RUNTIME_TARGET_REVISION_MISMATCH
EVIDENCE_AUTHORIZATION_EXPIRED
```

This value is the default `evidence_envelope_provider` for **every** `_seal(...)` call in the file,
including `test_seal_blocked_run_compliant_seams_reach_the_sink` — the declared non-vacuity control
"every dedicated test below relies on". A phase whose structural map docstring states "Determinism
is a hard constraint on every field" should not seed its own governed-stop tests from hash order.
If any one of the 24 codes ever classifies differently, the failure will be intermittent and
unreproducible.

**Fix:** `_DEFAULT_TIER_TWO_CODE = sorted(orch_module.UPSTREAM_TIER_TWO_REASON_CODES)[0]`, and the
same at `:232`. Better still, parametrize `test_underlying_result_failed_is_a_governed_stop` over
`sorted(...)` so all 24 are exercised rather than one at random.

---

### WR-03: `install_network_block` is not idempotent; a double install then restore leaves the stubs permanently in place

**File:** `tests/aa4_suite_netblock.py:76-101`
**Issue:** `install_network_block` snapshots whatever is currently bound, so a second call records
the *stubs* as "originals". Measured:

```
install(); install(); restore(second_originals)
  -> socket.getaddrinfo is _blocked_getaddrinfo  ==  True
```

`restore_network_block` then reports success while leaving the process permanently network-blocked,
and any later test that legitimately needs `getaddrinfo` fails for a reason that points nowhere near
this module. Today this is masked only by an accident: under
`-p tests.aa4_suite_netblock`, the plugin is imported as `tests.aa4_suite_netblock` while
`test_aa4_suite_offline.py` imports it as `aa4_suite_netblock`, producing two distinct module
objects with distinct stub function objects — which is also the only reason
`test_restore_network_block_puts_the_originals_back`'s `assert socket.getaddrinfo is not before`
(`:71`) holds under that named command. That is a very thin guarantee to rest on.

Relatedly, `restore_network_block` does not "put them back exactly" as its docstring claims: before
installation `connect`/`connect_ex` are **inherited** from `_socket.socket` and absent from
`socket.socket.__dict__`; after restore they are permanently present in it (measured). And
`test_restore_network_block_puts_the_originals_back` checks 1 of the 4 patch targets, so a dropped
restore of `socket.socket.connect` would go unnoticed despite the test's name.

**Fix:**

```python
_INSTALLED: bool = False

def install_network_block() -> dict[str, object]:
    global _INSTALLED
    assert not _INSTALLED, "network block is already installed; nested installs corrupt the originals"
    ...
    _INSTALLED = True
    return originals

def restore_network_block(originals: dict[str, object]) -> None:
    global _INSTALLED
    ...
    _INSTALLED = False
```

and assert all four targets in `test_restore_network_block_puts_the_originals_back`, driving the
list from `_PATCH_TARGETS` so a fifth target added later is covered automatically.

---

### WR-04: The netblock's stated scope ("the in-process network channel") exceeds what four patches deliver

**File:** `tests/aa4_suite_netblock.py:1, 40-45`
**Issue:** The module title says it "blocks the in-process network channel" and the docstring
carefully bounds the *subprocess* hole — but not the in-process ones it leaves open.
`socket.socket.sendto` sends UDP with no prior `connect`; `socket.socket.bind`/`listen`/`accept`
accept inbound; `socket.socketpair` and direct use of `_socket.socket` (whose `connect` is never
patched — only the `socket.socket` subclass attribute is) all walk through untouched. The file's
own careful "what this covers, and what it does not (D5-08)" section is the right shape; it is
simply incomplete on its own side of the boundary.

**Fix:** Either add `sendto`, `sendmsg`, `bind`, and `socket.socketpair` to `_PATCH_TARGETS` (with
matching rows in `test_network_block_raises_on_each_patched_channel`'s parametrize list), or amend
the docstring to say "blocks the four named outbound-TCP/DNS entry points" and name the unpatched
in-process channels explicitly, the way the subprocess channel is already named.

---

### WR-05: The import-confinement gate is first-level-static only; `importlib` and transitive imports are invisible

**File:** `tests/test_aa4_suite_offline.py:114-127, 166-185, 223-255`
**Issue:** `test_suite_wide_network_capable_imports_are_confined` is described as "the mechanism
that bounds the subprocess channel the in-process socket block cannot touch." Two ways past it
exist in this phase's own code:

1. **Dynamic import.** `importlib` is not in `_NETWORK_CAPABLE_MODULES`, and
   `tests/aa4_suite_coverage_analyser.py:101` uses `importlib.import_module(...)` — a file *inside*
   the derived surface. Any AA4 file can reach `subprocess` via `importlib.import_module("subprocess")`
   and pass this gate. Phase 1 already ships a `violator_dynamic_import.py` fixture, so the class is
   known here.
2. **Transitive import.** `tests/aa4_suite_structural_map.py:64` imports
   `test_aa4_suite_credential_sweep`, which imports `subprocess`. The structural-map module
   therefore holds full subprocess capability at run time while appearing clean to a per-file
   first-level scan, and is not among the nine sanctioned entries.

**Fix:** Add `importlib` and `__import__` detection to the scan (flag `ast.Call` to
`importlib.import_module` / `__import__` as a network-capable import unless sanctioned), and add
`importlib` to `_NETWORK_CAPABLE_MODULES`. For the transitive case, either compute a first-party
import closure over the AA4 surface (the shape `violator_transitive_first_party.py` already
anticipates) or record `tests/aa4_suite_structural_map.py` as a tenth sanctioned entry with its
reason, so the widening is deliberate rather than invisible.

---

### WR-06: `test_offline_claim_records_both_channels_and_their_limits` asserts three bare substrings, not the sentences it claims

**File:** `tests/test_aa4_suite_offline.py:261-273`
**Issue:** The docstring says "removing either sentence from either module's docstring makes this
test fail." It does not. The test asserts only that the substrings `"subprocess"`, `"in-process"`
and `"opt-in"` appear somewhere in each `__doc__`. `test_aa4_suite_offline.__doc__` contains
`"in-process"` three times and `"subprocess"` twice; deleting the D5-08 limits sentence leaves both
words present elsewhere and the test green. This is precisely a check whose name and docstring claim
more than its assertion enforces.

**Fix:** Assert the load-bearing *claims*, not the words — e.g. require each docstring to contain a
sentence naming both channels together:

```python
_REQUIRED_CLAIMS: tuple[str, ...] = (
    "does **not** cover the subprocess channel",
    "blocks exactly one channel: in-process socket calls",
    "opt-in",
)
```

with per-module tuples, so the assertion fails when the sentence is removed rather than when the
word is.

---

### WR-07: The "repository-wide" credential sweep silently drops files from its own surface

**File:** `tests/test_aa4_suite_credential_sweep.py:84-113, 140-171, 192-214`
**Issue:** Three silent-skip paths, none accounted for anywhere:

1. **Git path quoting.** `git ls-files` quotes and C-escapes any path containing non-ASCII or
   special bytes (`"pa\303\251th"`) unless `core.quotePath=false` is set. `GIT_CONFIG_OVERRIDES`
   does not set it, and `_run_git_ls_files` does not pass `-z`. A quoted entry fails
   `path.is_file()` and hits `continue` (`:166-167`, `:203-204`) with no diagnostic — the file is
   never scanned. A credential file is excluded from the sweep by its *name alone*.
2. **Undecodable files.** `_read_text_or_none` returns `None` for anything that is not valid UTF-8,
   and the caller `continue`s. A UTF-16 or binary-wrapped key is silently out of scope.
3. **Newlines in filenames** break `splitlines()` parsing entirely.

`test_no_real_credential_or_key_material_in_the_repository` asserts only `surface` is non-empty; it
never asserts how much of `surface` was actually read. The claim "every tracked-plus-untracked path
in the repository" is therefore not enforced.

**Fix:** Add `-z` and `--` handling (or `-c core.quotePath=false`) to `_run_git_ls_files`, and make
the skips visible:

```python
skipped: list[str] = []
...
if text is None:
    skipped.append(entry)
    continue
...
assert len(skipped) <= _EXPECTED_UNDECODABLE_COUNT, (
    f"sweep silently skipped unreadable path(s): {sorted(skipped)}"
)
```

pinning `_EXPECTED_UNDECODABLE_COUNT` the same way `_PINNED_EXCLUDED_FILES` is pinned.

---

### WR-08: `test_the_tautology_test_covers_nothing` only proves the tautology test is not the *first* credit

**File:** `tests/test_aa4_suite_analyser.py:97-106`
**Issue:** `analyse_coverage` records `covered[code]` only on first hit in sorted file/function
order (`aa4_suite_coverage_analyser.py:296-297`), so `report.covered.values()` is an *attribution*
map, not a set of all crediting functions. The assertion "if the analyser ever credits this function
with covering anything, the analyser is wrong" is therefore not what the code checks: a tautology
function credited for a code already claimed by an alphabetically-earlier function is invisible
here. CR-01 shows this is not hypothetical — `test_primary_reason_precedence_is_frozen` credits 15
codes and the map shows only 3.

**Fix:** Have `CoverageReport` carry every crediting location (`covered_by: dict[str, tuple[str, ...]]`)
alongside the first-hit attribution, and assert against the full set:

```python
assert not any(
    location.endswith("::test_reason_vocabulary_is_internally_consistent")
    for locations in report.covered_by.values()
    for location in locations
)
```

---

### WR-09: `_credential_sweep_exclusion_reasons` infers reasons from path shape and can state a false one

**File:** `tests/aa4_suite_structural_map.py:103-123`
**Issue:** The docstring claims each reason "is derived from its own path shape … so the reason
cannot silently drift from the entry it describes." The derivation is three crude branches:
`startswith("tests/")` → "**prior-phase** gate test file"; `endswith("SUMMARY.md")` → "committed
governance record"; everything else → "**this phase's own** planning document". A Phase 5 test file
added to the exclusion tuple would be labelled "prior-phase"; a Phase 4 `04-PATTERNS.md` would be
labelled "this phase's own planning document". The committed map is the artifact Phase 6 reads, so a
wrong reason is a wrong governance record, not a cosmetic one.

**Fix:** Derive the phase from the path rather than assuming it, and refuse to invent a reason for
an unrecognised shape:

```python
    if entry.startswith(".planning/phases/05-"):
        reasons[entry] = "this phase's own planning document: …"
    elif entry.startswith(".planning/phases/"):
        reasons[entry] = f"prior-phase governance record ({entry.split('/')[2]}): …"
    elif entry.startswith("tests/"):
        reasons[entry] = "gate test file: carries the known synthetic PEM control …"
    else:
        raise AssertionError(f"unclassifiable credential-sweep exclusion: {entry}")
```

---

### WR-10: `contains_volatile_measurement` checks key names only, and its marker list has obvious gaps

**File:** `tests/aa4_suite_structural_map.py:73-100`, `tests/test_aa4_suite_structural_map.py:98-112`
**Issue:** The test is named `test_the_map_contains_no_volatile_measurement` and its docstring says
the map "must carry no key whose name mentions a count of passing tests, a tool version, a
timestamp, or a duration" — but the predicate inspects only dict *keys*, never values. A field such
as `{"generated": "2026-08-30T14:51:06Z"}` or `{"head": "a4617a4cb4"}` passes. `VOLATILE_KEY_MARKERS`
also omits the most likely volatile names actually reachable here — `count`, `total`, `sha`,
`commit`, `version` (only `ruff_version`/`tool_version` are listed), `elapsed`, `generated`, `run`.

**Fix:** Add value-shape detection alongside the key check (an ISO-8601-looking string, a 40-hex
string, a bare integer under a non-count key), and widen the marker tuple. Add a control per new
marker so the widening is proved rather than asserted.

---

### WR-11: The golden-diff reporter yields `<missing>` / `<missing>` for the most likely divergence

**File:** `tests/test_aa4_suite_structural_map.py:47-62`
**Issue:** `zip(produced_lines, golden_lines)` stops at the shorter list, and the `next(...)` default
is `min(len(produced_lines), len(golden_lines))`. When `produced != golden` but their `splitlines()`
results are identical — a trailing-newline difference, exactly what an editor or a `.gitattributes`
CRLF setting produces on this Windows tree — `first_diff` lands one past the end of both lists and
the message reads:

```
golden structural map diverged at line 173:
  produced: <missing>
  golden:   <missing>
```

The docstring's stated purpose ("a golden failure must be diagnosable") is defeated for the case
most likely to occur.

**Fix:** Compare with an explicit sentinel fill and report the byte-level difference when the line
lists match:

```python
    if produced_lines == golden_lines:
        raise AssertionError(
            "golden structural map differs only in trailing bytes: "
            f"produced ends {produced[-8:]!r}, golden ends {golden[-8:]!r}"
        )
```

before the line-scan, and use `itertools.zip_longest(..., fillvalue=None)` for the scan itself.

---

### WR-12: Dead assertion, unverified section, and redundant subtraction

**File:** `tests/test_aa4_suite_analyser.py:135`, `tests/test_aa4_suite_structural_map.py:65-95`, `tests/aa4_suite_coverage_analyser.py:302-303` / `tests/test_aa4_suite_coverage.py:79-89`
**Issue:** Three smaller defects in the same family — assertions that do not test what they appear to:

1. `test_synthetic_docstring_only_reference_is_not_covered:135` —
   `assert not (bool(positive) and drives)` is unreachable-as-a-check: `positive == set()` was
   already asserted two lines above, so the conjunction is constant-`False` regardless of `drives`.
   `drives` is computed and never meaningfully used.
2. `test_the_committed_map_carries_the_expected_structural_properties` — presented as the
   "self-standing artifact" check, but never touches `record["module_code_counts"]`, and checks the
   two `file_surfaces` lists only for non-emptiness. A map whose `lint_surface` had collapsed to one
   entry, or whose counts summed to 3, passes this test.
3. `analyse_coverage` already applies `negative_only -= set(covered)` and
   `named_but_not_driven -= set(covered)` (`:302-303`), so
   `test_no_code_is_covered_only_by_a_negative_assertion_or_an_undriven_name` subtracting `covered`
   again is a no-op. The test's docstring describes a semantics ("must *also* appear in `covered`")
   that the analyser has already made unobservable — the diagnostic buckets can no longer
   distinguish "closed elsewhere" from "never seen".

**Fix:** (1) delete the dead assertion or replace it with `assert drives is False`; (2) assert
`sum(record["module_code_counts"].values()) == len(record["reason_codes"])` and that each
`file_surfaces` list contains at least the Phase 5 files by name; (3) drop the subtraction at
`:302-303` and let the gate test own it, so `report.negative_only` remains a faithful diagnostic.

---

_Reviewed: 2026-08-30T14:51:06Z_
_Reviewer: Claude (gsd-code-reviewer)_
_Depth: standard_
