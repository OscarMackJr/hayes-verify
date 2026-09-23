# Phase 26: Assessment Package & Orchestration Entry Point - Pattern Map

**Mapped:** 2026-09-23
**Files analyzed:** 11 (2 new source, 3 new test, 3 modified test, 1 modified source, 1 config,
1 fixture family of 3 goldens)
**Analogs found:** 11 / 11 (every file has at least a role-match analog; one gap is disclosed
explicitly rather than papered over — see the note under the writer's confinement pattern)

All citations below were read directly from the file at the stated line range in this session
(HEAD at time of mapping, same tree RESEARCH.md measured at `2bca79e1a9`). None is reconstructed
from memory or from RESEARCH.md's prose alone — where RESEARCH.md cites a slightly different line
range than confirmed here, the confirmed range is what is printed.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo1a_assessment_package_writer.py` | service (filesystem-capable writer) | file-I/O | `src/hayes_verify/aa4_run_record_sink.py` (whole file) | exact — "the single deliberately-impure module" precedent, same job (confine, serialize, atomically write, refuse a re-seal) |
| `src/hayes_verify/demo1a_run_entrypoint.py` | controller / orchestrator (library fn + `python -m`) | batch / pipeline composition | `src/hayes_verify/aa4_run_orchestration.py` (Protocol seams + `_call_*` wrappers) **and** `src/hayes_verify/demo1a_reconciliation.py` (`main(argv)` CLI shape, lines 2097-2196) | role-match — no existing module is *both* a composed pipeline and a `python -m` surface; this phase is the first to need that combination, so two analogs are cited, one per half |
| `tests/test_demo1a_assessment_package_writer.py` | test (unit) | file-I/O | `tests/test_demo0_report.py::test_a_citation_resolving_through_a_link_outside_the_citable_directory_is_refused` (lines 348-407) | exact — the only junction/symlink test-construction precedent in the tree |
| `tests/test_demo1a_run_entrypoint.py` | test (integration) | request-response / batch | `tests/test_demo1a_target_allowlist_pins.py` (byte-unchanged pin, lines 46-147, 186-209) + `tests/test_demo1a_control_collectors.py` (cardinality negative control, lines 474-487) | role-match, composed from two analogs |
| `tests/test_demo1a_phase26_governance.py` | test (governance) | batch | `tests/test_demo1a_phase24_governance.py` (whole file, 656 lines) | exact — this **is** the established per-phase governance-test convention |
| `tests/fixtures/demo1a/golden/<scenario>/package.json` (×3) | fixture / data | file-I/O | `tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json` (existing golden, same schema) | exact — same schema, same directory convention, different scenario |
| `src/hayes_verify/demo1a_profile_ancestry.py` (modified) | config / module | batch | itself — `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` + `_require_cardinality` (lines 115-124, 200-226) | exact — mechanical widening of an existing pinned set, not a new pattern |
| `tests/test_demo1a_golden_package_sweep_coverage.py` (modified) | test (integration) | file-I/O | itself (whole file, 205 lines) — widen `EXPECTED_GOLDEN_FILES` (line 60-62) | exact |
| `tests/test_demo1a_control_collectors.py` (modified) | test (governance) | batch | itself — `_FORBIDDEN_PROVIDER_MODULES` (lines 84-94) | exact |
| `tests/test_demo1a_control_evaluators.py` (modified) | test (governance) | batch | itself — `_FORBIDDEN_MODULES` (line 71, `len(...) == 7` at line 151) | exact |
| `.gitattributes` (modified) | config | file-I/O | itself (whole file, 47 lines) — three existing `-text` pin blocks | exact |

---

## Pattern Assignments

### `src/hayes_verify/demo1a_assessment_package_writer.py` (service, file-I/O)

**Analogs:** `src/hayes_verify/aa4_run_record_sink.py` (confinement + serialize + exclusive-write +
digest), `src/hayes_verify/demo1a_reconciliation.py` (atomic `.tmp` + `os.replace` write shape),
`src/hayes_verify/demo0_report.py` (confinement via `.parents` membership, non-strict resolve),
`src/hayes_verify/demo0_summary.py` (`strip_volatile_fields`, reused by import not restated).

**Module docstring / purity framing** — `aa4_run_record_sink.py:1-31` (verified read in full):
The module docstring states plainly what makes a module "the one deliberately-impure module": it
is the only file in its phase permitted to call `open`, enforced by a purity test naming it by
identity, and it owns exactly two directories (its committed fixtures, and its own injected write
root). It never deletes and never overwrites a sealed record — exclusive creation (`"x"` mode)
refuses a second seal rather than silently truncating. **Copy this framing pattern**: state in the
new writer's own docstring which directories it owns (the golden fixtures path plus
`evidence/demo1a_runs/`), and which purity/import-boundary test will enforce it stays the only
filesystem-capable module the collectors/evaluators can reach only by *not* importing.

**Confinement pattern** (`aa4_run_record_sink.py:83-98`, verified read):
```python
def _require_in_root(candidate: Path, root: Path, error: type[RuntimeError]) -> Path:
    """Resolve both `candidate` and `root`, and raise `error` unless the resolved candidate is the
    resolved root or the resolved root is among the candidate's parents.
    """
    resolved_root = root.resolve()
    resolved_candidate = candidate.resolve()
    if resolved_candidate != resolved_root and resolved_root not in resolved_candidate.parents:
        raise error(
            f"path resolved outside its required root: {candidate!r} -> {resolved_candidate} "
            f"(required root: {resolved_root})"
        )
    return resolved_candidate
```
The structural twin, `demo0_report.py:336-348` (verified read):
```python
def _citation_resolves_inside_citable_dir(path_part: str, *, repository_root: Path) -> bool:
    """... membership, never a string-prefix test, so a directory junction or symlink that
    `Path.resolve()` follows outside `generated/demo/` is caught even when its own name textually
    extends the citable directory's ... Any OSError or ValueError raised while resolving is
    treated as not confined."""
    try:
        full = (Path(repository_root) / path_part).resolve()
        citable = (Path(repository_root) / CITABLE_ARTIFACT_DIR).resolve()
    except (OSError, ValueError):
        return False
    return citable in full.parents
```
**Both use `Path.resolve()` non-strict + `.parents` membership, never a string-prefix test.** Copy
this shape exactly for the traversal and case-variant-junction legs of PACKAGE-01 — it is proven in
this tree by `test_demo0_report.py`'s own junction test (below) to actually distinguish
`generated/demo` from `generated/demo-sibling`.

**Disclosed gap — this precedent does NOT cover a symlink/junction cycle.** Both helpers above use
non-strict `resolve()`. This session's RESEARCH.md documents a *measured* correction: on this exact
build (Python 3.12.10, win32), **neither** `resolve(strict=False)` **nor** `resolve(strict=True)`
raises for a true two-node symlink or junction cycle — a 40-hop cycle resolves cleanly under both
modes, and `RuntimeError` is never observed. The only exception `resolve(strict=True)` was measured
to raise is `FileNotFoundError`, which fires for *any* absent leaf and says nothing about a cycle.
**No existing helper in this tree closes the cycle leg** — this is confirmed by reading both
`_require_in_root` and `_citation_resolves_inside_citable_dir` in full above; neither's `except`
clause names `RuntimeError`, and neither would need to, because neither has ever been asked to
detect a cycle. The planner must choose and name an explicit new mechanism (bounded hop count,
`is_symlink()` + a visited-set of resolved real paths, or `st_dev`/`st_ino` identity tracking with
its Windows applicability verified first) and prove it fires with a negative control — do not
present `resolve(strict=True)` as if it were this leg's mitigation; RESEARCH.md's own MEASUREMENT
CORRECTION block is unambiguous that it is not.

**Atomic write pattern** (`demo1a_reconciliation.py:2097-2120`, verified read):
```python
def write_markdown(text: str, *, output_path: Path) -> None:
    """... an atomic `.tmp` write plus `os.replace`, unlinking the temporary file on any failure."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if not text.endswith("\n"):
        text = text + "\n"
    data = text.encode("utf-8")
    tmp_path = output_path.with_name(output_path.name + ".tmp")
    try:
        with tmp_path.open("wb") as handle:
            handle.write(data)
        os.replace(tmp_path, output_path)
    except BaseException:
        try:
            tmp_path.unlink()
        except FileNotFoundError:
            pass
        raise
```
Binary mode (`"wb"`), never text mode — this is what makes it immune to Windows newline
translation regardless of `core.autocrlf`. Copy this shape verbatim for the package's own atomic
seal, feeding it `canonical_json_bytes(package)` (below) rather than re-deriving JSON bytes.

**Exclusive-creation / no-silent-replace pattern** (`aa4_run_record_sink.py:210-227`, verified
read): the sink writes with `open(resolved, "x", encoding="utf-8", newline="\n")` and classifies
`FileExistsError` as a named refusal (`RECORD_ALREADY_SEALED`) rather than truncating. If PACKAGE-01
wants "no silent overwrite of an already-sealed run" as an additional refusal (beyond the three
named ones), this is the shape to copy — note it is `"x"` + `newline="\n"` (text mode with an
explicit newline argument), a second valid way to avoid CRLF translation, distinct from the binary
write above; either is acceptable, but binary mode is what `demo1a_reconciliation.write_markdown`
already uses in the `demo1a_` namespace, so it is the closer-in-family choice.

**Serializer / digest reuse — do not restate** (`demo1a_contracts.py:515-530`, verified read):
```python
def canonical_json_bytes(document: dict) -> bytes:
    """Delegates to aa4_run_record_sink.serialize_record (D21-05) ..."""
    return serialize_record(document).encode("utf-8")

def document_sha256(document: dict) -> str:
    """... Insertion-order independent, because it is derived from the sorted-key serialization ..."""
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
```
Underlying `serialize_record` (`aa4_run_record_sink.py:101-109`, verified read):
`json.dumps(record, indent=2, sort_keys=True) + "\n"`. **Call `canonical_json_bytes`/
`document_sha256` from `demo1a_contracts`; never call `json.dumps` a second time anywhere in the
new writer.**

**Volatile-field stripping reuse** (`demo0_summary.py:1589-1601`, verified read in full):
```python
def strip_volatile_fields(record: dict, pointers=VOLATILE_FIELD_POINTERS) -> dict:
    """A deep copy of `record` with each pointer in `pointers` (a JSON pointer, RFC 6901) removed
    from the copy. Raises `Demo0SummaryInvalidError` if a pointer does not resolve to a present
    location -- an allowlist entry can never silently point at nothing (D19-22)."""
    stripped = copy.deepcopy(record)
    for pointer in pointers:
        try:
            _delete_json_pointer(stripped, pointer)
        except (KeyError, IndexError, TypeError, ValueError) as exc:
            raise Demo0SummaryInvalidError(
                f"strip_volatile_fields: pointer does not resolve: {pointer!r}: {exc}"
            ) from exc
    return stripped
```
`pointers` defaults to `VOLATILE_FIELD_POINTERS` (a `demo0`-shaped set, lines 1554-1565) — call
with a **new** `PACKAGE_VOLATILE_FIELD_POINTERS` tuple instead (RESEARCH.md's Code Example 3 already
names the three RFC 6901 pointers: `/run_manifest/run_id`, `/run_manifest/started_at_utc`,
`/run_manifest/finished_at_utc`). **Import-closure cost, disclosed**: `demo0_summary.py`'s own
import block (`demo0_summary.py:37-51`, verified read) pulls in `argparse`, `os`, `sys`, and
several `demo0_control_support_matrix`-adjacent names. This is a real, non-trivial closure widening
for a `demo1a_` module — Claude's discretion (per CONTEXT.md) is whether to accept it or duplicate
the four-line `_delete_json_pointer` body (`demo0_summary.py:1568-1586`, verified read) with
attribution instead.

**Raise, never `assert`, for a load-bearing pin (IN-06)** — two exact precedents, both confirmed
by reading the source:
- `demo1a_profile_ancestry.py:115-124` (`_require_cardinality`, verified read):
  ```python
  def _require_cardinality(name: str, paths: frozenset[str], expected: int) -> None:
      """Raise `PathSetCardinalityError` unless `paths` holds exactly `expected` members.
      A raise rather than an `assert` ... these pins are load-bearing for the predicate's
      soundness (IN-06)."""
      if len(paths) != expected:
          raise PathSetCardinalityError(f"{name} holds {len(paths)} paths, expected {expected}")
  ```
- `demo1a_control_collectors.py:110-125` (`_require_binding_cardinality`, verified read):
  ```python
  def _require_binding_cardinality(
      name: str, table: tuple[tuple[str, str, str], ...], expected: int
  ) -> None:
      """Raise `ControlBindingCardinalityError` unless `table` holds exactly `expected` entries.
      WR-01: a raise rather than an `assert` ... Held against regression by
      `test_no_phase_twenty_five_module_carries_a_bare_assert`."""
      if len(table) != expected:
          raise ControlBindingCardinalityError(
              f"{name} holds {len(table)} controls, expected {expected}"
          )
  ```
Any load-bearing pin PACKAGE-01/02/03 needs inside the new writer (e.g. a refusal-code enum's own
count, or a "exactly three volatile pointers" check) should follow this exact shape: a function
that raises a purpose-named exception, never a bare `if`/`assert` inline.

**Negative-control convention for the pins above** — both are proven to fire, not merely asserted
to exist:
- `tests/test_demo1a_profile_ancestry.py:689-...` — `test_the_cardinality_pin_fires_on_a_planted_short_set`
  (verified present at line 689; drives `pytest.raises(ancestry.PathSetCardinalityError)` at lines
  718 and 727 with a short and a long planted set).
- `tests/test_demo1a_control_collectors.py:474-487` (verified read in full):
  ```python
  def test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table() -> None:
      assert issubclass(collectors.ControlBindingCardinalityError, ValueError)
      with pytest.raises(collectors.ControlBindingCardinalityError) as short_error:
          ...
      with pytest.raises(collectors.ControlBindingCardinalityError) as long_error:
          ...
  ```
This is the exact convention CLAUDE.md's threat-model rule and 26-VALIDATION.md's blocking gap both
demand for PACKAGE-01's three refusals (and any new cardinality pin): a short-input test AND a
long-input test, both driving the real function, both asserting the exact exception type.

---

### `src/hayes_verify/demo1a_run_entrypoint.py` (controller/orchestrator, batch)

**Analog 1 — injectable-seam composition, never a filesystem call of its own:**
`aa4_run_orchestration.py` (Protocol classes at lines 456-532, verified read). Concretely:
```python
class ClockProvider(Protocol):
    """Zero-argument callable returning one instant as a dict.
    Contract: `instant_utc: str | None`, read with `.get()`.
    """
    def __call__(self) -> dict: ...

class RunRecordSink(Protocol):
    """Callable taking the record this module itself built and returning a write verdict.
    Contract: `written: bool`, `relative_path: str | None`, `record_sha256: str | None`,
    `refusal: str | None`, `refusal_detail: dict`. ... the sink derives its own path from its own
    root constant and the record's own `run_id`."""
    def __call__(self, record: dict) -> dict: ...
```
This is the pattern the entry point should copy for its own composition: **accept the writer as an
injected Protocol-typed callable, never import a concrete filesystem call directly into the
orchestration function's own body.** It is also the shape Pitfall 2's non-vacuity test needs: a
`ClockProvider`-shaped seam that production feeds from `datetime.now(UTC)` and a test feeds two
fixed, distinct instants — `aa4_run_record_sink.FixedInstantClock` (`aa4_run_record_sink.py:369-379`,
verified read) is the concrete zero-argument seam this Protocol is written against:
```python
class FixedInstantClock:
    """Zero-argument seam returning a fixed instant rather than a clock read. D4-03 makes
    determinism a hard constraint on every field of the sealed record ..."""
    def __init__(self, instant: str) -> None:
        self._instant = instant
    def __call__(self) -> dict:
        return {"instant_utc": self._instant}
```

**Analog 2 — the `python -m` / argparse surface, in the `demo1a_` namespace itself:**
`demo1a_reconciliation.py:2128-2196` (verified read in full):
```python
def main(argv: list[str] | None = None) -> int:
    """... Reproduction is always `./.venv/Scripts/python.exe -m hayes_verify.demo1a_reconciliation`
    (T-1-28)."""
    parser = argparse.ArgumentParser(description="...")
    parser.add_argument("--repository-root", default=None, ...)
    parser.add_argument("--output", default=None, ...)
    args = parser.parse_args(argv)
    ...
    try:
        record = build_record(repository_root=repository_root)
    except ReconciliationRefusedError as exc:
        print(f"ReconciliationRefusedError: {exc}", file=sys.stderr)
        return EXIT_RECORD_REFUSED
    ...
    print(json.dumps(summarize_record(record), sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```
Named exit codes are module-level constants (`EXIT_RECORD_INVALID: Final[int] = 3`,
`EXIT_RECORD_REFUSED: Final[int] = 6`, confirmed present via grep at `aa4_run_orchestration.py:521-522`
— note: that module names the constants, `demo1a_reconciliation.py` uses and returns them). **Copy
this exact three-part shape** for ENTRY-01/D26-02: `main(argv) -> int` doing argument parsing, a
try/except around the pipeline call classifying a refusal into a named exit code and a stderr
message, and `print(json.dumps(..., sort_keys=True))` to stdout for the machine-readable half —
then also write the same JSON to the run root via the package writer (the two outputs D26-02 asks
for both come from one already-built `dict`, never two separate builds).

**Composition inputs — five already-shipped seams, each verified by direct read:**
1. `demo1a_target_resolution.py:293-305` (verified read):
   `def require_resolved_target(contract: dict, *, registry: Mapping[str, TargetRegistration]) -> dict`
   — returns `contract` unchanged or raises `TargetResolutionRefusedError` carrying the refusal
   code and a `detail=f"repository_name={repository_name!r}"` string.
2. `demo1a_profile_consumption_gate.py:376-389` (verified read):
   `def require_consumable_profile(profile: dict, *, repository_root: Path, reachable_from: str) -> dict`
   — same shape, raises `ProfileConsumptionRefusedError`.
3. `demo1a_control_collectors.py:402-...` (verified read):
   `def assemble_control_evidence(*, profile_provider, target_provider, repository_evidence_provider, platform_evidence_provider) -> dict`
   — all four arguments are Protocol-typed seams from `demo1a_evidence_acquisition`, calls the
   acquisition entry exactly once (D25-04).
4. `demo1a_control_evaluators.py:848-...` (verified read):
   `def evaluate_every_control(*, collected: object, applicability_records: object) -> dict` —
   returns `{schema_version, module, control_results, unresolved_conditions, input_problems,
   run_status}`; `control_results` is already ordered by `control_id` via `_ordered_results`
   (lines 836-845, verified read) and is the **frozen `control_result` builder's output** — pass it
   through into the package's `control_results` array with no transformation.
5. `run_status_of` (`demo1a_control_evaluators.py:817-834`, verified read) — total over a malformed
   `results` argument, returns `NO_CONTROL_RESOLVED` on empty/malformed input.

**Refusal-shortcut pattern (the refusal golden's shape):** every seam above follows the identical
"return unchanged or raise a named-code exception" contract (`require_resolved_target`,
`require_consumable_profile`). The entry point's own composition should therefore be one `try` per
stage, each `except` classifying the specific refused-exception type into a package with zero
`control_results` and the exact refusal code recorded — never a bare `except Exception`, which
would blur a genuine refusal with a programming error.

---

### `tests/test_demo1a_assessment_package_writer.py` (test, file-I/O)

**Analog:** `tests/test_demo0_report.py:348-407` (verified read in full) — the only
directory-link test construction in the tree:
```python
link = inside_dir / "link"
junction_error: Exception | None = None
symlink_error: Exception | None = None
link_kind = "junction"
try:
    import _winapi
    _winapi.CreateJunction(str(sibling_dir), str(link))
except Exception as exc:  # noqa: BLE001 -- fallback attempted below, both errors reported
    junction_error = exc
    link_kind = "symlink"
    try:
        os.symlink(sibling_dir, link, target_is_directory=True)
    except OSError as exc2:
        symlink_error = exc2

if junction_error is not None and symlink_error is not None:
    pytest.fail(
        f"could not create a directory link: junction failed with {junction_error!r}, "
        f"symlink failed with {symlink_error!r}"
    )
```
**Junction-first, symlink-fallback, `pytest.fail` loudly if both fail — never `pytest.skip`.** Copy
this exact shape for all three of PACKAGE-01's negative controls (traversal, case-variant junction,
cycle). The test also asserts the *specific* refusal, never a bare `pytest.raises(SomeError)`:
```python
with pytest.raises(
    demo0_report.Demo0ReportRefusedError,
    match=demo0_report.CITATION_OUTSIDE_CITABLE_DIR,
):
    demo0_report.resolve_citation(
        "generated/demo/link/outside.json#/a", repository_root=tmp_path
    )
```
For the cycle leg specifically: per RESEARCH.md's measured correction, do not write
`pytest.raises(RuntimeError)` for the cycle case — it will never fire on this build. Whatever
mechanism the writer implements, this test must assert its exact named refusal code, and must also
prove (per `test_demo1a_control_collectors.py`'s cardinality-negative-control convention above)
that a *non*-cyclic confined path is accepted — a control with only the positive or only the
negative leg is not a control.

**Privilege-question analog:** the same test's cleanup (`os.unlink(link)` for a symlink,
`os.rmdir(link)` for a junction, lines 400-404) shows the two artifact kinds must be torn down
differently. Copy this `finally` block's `link_kind` branch exactly, and follow RESEARCH.md's
explicit instruction to decide, in the test itself, what happens on an account that cannot create a
true symlink (fail loudly if the symlink leg is required; or scope that leg's assertion to the
junction case, which needs no elevation, and state the symlink leg is unproven — never silently
skip).

---

### `tests/test_demo1a_run_entrypoint.py` (test, request-response / batch)

**Byte-unchanged pin analog** — `tests/test_demo1a_target_allowlist_pins.py` (verified read in
full, lines 1-209):
```python
PHASE_TWENTY_FOUR_PIN_REVISION: Final[str] = "b2abf6084aed39d72a2242fc6c3b806681e5daf5"
_REVISION_PATTERN: Final[str] = r"^[0-9a-f]{40}$"
_REVISION_RE: Final[re.Pattern[str]] = re.compile(_REVISION_PATTERN)

def _git_diff_quiet(revision: str, paths: tuple[str, ...]) -> int:
    """`git diff --quiet <revision> -- <paths>`'s own return code ... `revision` is validated
    against `_REVISION_PATTERN` before it ever reaches argv, so no caller-supplied string can
    become a flag."""
    if not _REVISION_RE.fullmatch(revision):
        raise ValueError(f"revision {revision!r} does not match {_REVISION_PATTERN!r}")
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "diff", "--quiet",
         revision, "--", *paths],
        check=False, capture_output=True, cwd=REPO_ROOT, env=_hardened_git_env(),
    )
    return completed.returncode

def test_the_three_pinned_allowlists_are_byte_unchanged() -> None:
    for path in PINNED_ALLOWLIST_PATHS:
        assert (REPO_ROOT / path).is_file(), path
    assert _REVISION_RE.fullmatch(PHASE_TWENTY_FOUR_PIN_REVISION), PHASE_TWENTY_FOUR_PIN_REVISION
    assert _git_diff_quiet(PHASE_TWENTY_FOUR_PIN_REVISION, PINNED_ALLOWLIST_PATHS) == 0
```
Copy this exactly for ENTRY-01's `cli.py`/`orchestration.py` byte-unchanged check, with a **new**
pin revision resolved fresh via `git rev-parse` to a commit strictly before Phase 26's first
commit (RESEARCH.md suggests the Phase 25 close commit `0632ad220b` or an ancestor — re-resolve
this, do not hand-type it). **Do not write a bare `git diff --quiet -- <paths>`** — this file's own
module docstring (lines 26-32, verified read) states explicitly why: a bare, no-revision diff
compares the working tree to the index and passes vacuously the instant a change is committed. This
same file also carries the required non-vacuity leg for a byte-unchanged pin
(`test_the_byte_unchanged_pin_fires_on_a_planted_revision`, lines 195-209, verified read) — mirror
its shape: derive a *real* revision where the target path differed (via `git log`/`git rev-parse`
on a file's own history), assert `_git_diff_quiet` reports non-zero against it, and `pytest.skip`
only with an explicit reason if the target has no prior differing revision (never a silent skip).

**Non-vacuity / negative-control convention for the allowlist stripping test** — same shape as the
writer's cardinality pins above (`test_the_binding_cardinality_pin_rejects_a_short_and_a_long_table`,
`demo1a_control_collectors.py` tests, lines 474-487, already quoted above). PACKAGE-03's
non-vacuity test should drive `strip_volatile_fields` (or the package-level wrapper around it)
with two packages differing only in `started_at_utc`/`finished_at_utc` (via the `ClockProvider`
injection point named above) and assert the stripped comparison is equal, then assert the
*unstripped* comparison is **not** equal — proving the stripping mechanism actually discriminates a
real difference, per RESEARCH.md's "two distinct tests, not one" recommendation.

---

### `tests/test_demo1a_phase26_governance.py` (test, governance)

**Analog:** `tests/test_demo1a_phase24_governance.py` (verified read in full, 656 lines) — the
established per-phase governance-test convention, with three scopes:
1. **Interpreter-binding / bare-runner sweep** over this phase's own `26-*.md` documents, reusing
   imported detectors, never reimplemented:
   ```python
   from test_aa4_suite_credential_sweep import (
       _is_offender, _read_text_or_none, _scanned_surface, _tracked_paths, _untracked_paths,
   )
   from test_demo0_phase_governance import (
       _line_has_offending_interpreter, _line_has_offending_runner,
   )
   ```
2. **Raw-byte check** (`_raw_byte_offences`, lines 160-162, verified read) — no `26-*.md` carries a
   CR, NUL, U+2028 or U+2029, read from raw bytes (never text-mode, which would translate a CR
   away).
3. **This phase's own fixture-coverage claim** — `PHASE_TWENTY_FOUR_FIXTURE_DIRECTORIES` (lines
   300-303, verified read) is Phase 24's own declared tuple; the docstring states its limit
   explicitly: "A later phase's fixture directory is covered by the repository-wide sweep the
   moment it is tracked ... but it is not *named* here until the phase that creates it names it."
   Phase 26's governance file must declare its own equivalent tuple — the three golden directories
   under `tests/fixtures/demo1a/golden/` this phase adds — and prove coverage the same way
   (`test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory`, lines 408-441,
   verified read), including the negative leg proving a gitignored-directory placement would be
   invisible to the same claim (`test_the_fixture_coverage_check_would_miss_a_gitignored_directory`,
   lines 444-522, verified read) — directly relevant here since PACKAGE-02 requires `evidence/
   demo1a_runs/` to be **off** this same sweep surface.

Every non-vacuity leg in this file follows the same two-test convention seen throughout this
mapping: a "clean" assertion plus a "fires on a planted offender" assertion
(`test_no_phase_twenty_four_document_invokes_an_unbound_interpreter` /
`test_the_bare_runner_sweep_fires_on_an_injected_line`, lines 170-244, verified read). Reuse that
pairing for every new governance claim this phase adds.

---

### `tests/fixtures/demo1a/golden/<scenario>/package.json` ×3 (fixture, file-I/O)

**Analog:** `tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json` — same schema
(`schemas/demo1a_assessment_package.schema.json`), same directory convention (D4's ruling:
`tests/fixtures/demo1a/golden/<scenario>/package.json`, tracked, never a run's own output). This
existing file is also the one `test_demo1a_golden_package_sweep_coverage.py::
test_the_golden_fixture_package_is_schema_valid` (lines 131-135, verified read) already validates
via `demo1a_contracts.assessment_package_problems(document) == []` — the new goldens must pass the
same check, and per that test file's own docstring (lines 1-43, verified read) a golden is **never**
the byte output of a real run (D21-16's own prohibition) — except this phase's refusal golden is
explicitly asked (D26-01) to come from a refusal the real entry point can reach, which is a
narrower, deliberate exception to that same rule and should be stated as such in the plan, not
silently reconciled.

**Line-ending pin** — `.gitattributes` (verified read in full, 47 lines) carries three prior
incidents (WR-02, N1, N2) of a byte assertion passing or failing spuriously on line endings because
`core.autocrlf` mismatched an LF blob against a CRLF checkout. Each existing pin follows the same
one-line-per-path shape with a comment block explaining the measured incident, e.g.:
```
schemas/aa4_d8_closure_record.json -text
tests/fixtures/aa4_suite/aa4_suite_governance_map.json -text
tests/fixtures/aa4_runs/golden_sealed_run_002_FIXTURE_NOT_A_REAL_RUN.json -text
```
Copy this shape exactly for the three new goldens — one `<path> -text` line per
`tests/fixtures/demo1a/golden/<scenario>/package.json`, each with its own short comment, appended
(never inserted into an existing comment block), never a repository-wide `* text=auto` (T-1-11).

---

## Shared Patterns

### Confinement (`Path.resolve()` + `.parents` membership, never a string-prefix test)
**Source:** `src/hayes_verify/aa4_run_record_sink.py:83-98` (`_require_in_root`) and
`src/hayes_verify/demo0_report.py:336-348` (`_citation_resolves_inside_citable_dir`)
**Apply to:** `demo1a_assessment_package_writer.py`'s traversal and case-variant-junction refusals
**Gap, disclosed:** neither analog detects a symlink/junction *cycle* — see the writer's own
Pattern Assignment section above; do not present either as covering that leg.

### Atomic write (`.tmp` sibling + `os.replace` + unlink-on-any-exception, binary mode)
**Source:** `src/hayes_verify/demo1a_reconciliation.py:2097-2120` (`write_markdown`) — a
seven-instance house style per RESEARCH.md, this is the one instance already in the `demo1a_`
namespace
**Apply to:** `demo1a_assessment_package_writer.py`'s seal operation

### Canonical JSON serialization and digest (never restate `json.dumps`)
**Source:** `src/hayes_verify/demo1a_contracts.py:515-530` (`canonical_json_bytes`,
`document_sha256`), delegating to `src/hayes_verify/aa4_run_record_sink.py:101-116`
(`serialize_record`, `record_sha256`)
**Apply to:** `demo1a_assessment_package_writer.py` (content) and `demo1a_run_entrypoint.py`
(replay comparison)

### Volatile-field stripping (generic function, new pointer tuple)
**Source:** `src/hayes_verify/demo0_summary.py:1568-1601` (`_delete_json_pointer`,
`strip_volatile_fields`)
**Apply to:** `demo1a_run_entrypoint.py`'s replay/determinism comparison (PACKAGE-03, ENTRY-02)

### Raise-never-assert for a load-bearing pin, proven by a short/long negative control (IN-06)
**Source:** `src/hayes_verify/demo1a_profile_ancestry.py:115-124`
(`_require_cardinality`/`PathSetCardinalityError`) and
`src/hayes_verify/demo1a_control_collectors.py:110-125`
(`_require_binding_cardinality`/`ControlBindingCardinalityError`), each proven non-vacuous by
`tests/test_demo1a_profile_ancestry.py:689-...` and `tests/test_demo1a_control_collectors.py:474-487`
**Apply to:** every new cardinality-shaped pin this phase adds, and — per CLAUDE.md's threat-model
rule — to PACKAGE-01's cycle refusal once a mechanism is chosen: the mechanism's own test must
follow this exact "raises, and a negative control proves it fires" shape, never an `assert`.

### Byte-unchanged pin against a stated historical revision, never a bare no-revision diff
**Source:** `tests/test_demo1a_target_allowlist_pins.py:46-147` (`_git_diff_quiet`,
`_hardened_git_env`, `PHASE_TWENTY_FOUR_PIN_REVISION`), non-vacuity leg at lines 195-209
**Apply to:** `tests/test_demo1a_run_entrypoint.py`'s ENTRY-01 check on `cli.py`/`orchestration.py`

### Injectable clock seam, never a live `datetime.now()` read inside pure composition
**Source:** `src/hayes_verify/aa4_run_orchestration.py:485-493` (`ClockProvider` Protocol) and
`src/hayes_verify/aa4_run_record_sink.py:369-379` (`FixedInstantClock`)
**Apply to:** `demo1a_run_entrypoint.py`'s `started_at_utc`/`finished_at_utc` production, and the
PACKAGE-03 non-vacuity test's two-fixed-instant drive

### Per-phase governance test file (interpreter/runner sweep + raw-byte check + fixture-coverage claim)
**Source:** `tests/test_demo1a_phase24_governance.py` (whole file)
**Apply to:** `tests/test_demo1a_phase26_governance.py`

### `python -m` entry surface (`main(argv) -> int`, named exit codes, JSON to stdout)
**Source:** `src/hayes_verify/demo1a_reconciliation.py:2128-2196`
**Apply to:** `demo1a_run_entrypoint.py`'s `__main__` block (D26-02)

---

## No Analog Found

None. Every file in the expected set has at least a role-match analog above. The one place a
precedent is genuinely absent — a working symlink/junction-cycle detector — is not a *file*
without an analog; it is a *leg of one function* (the writer's confinement check) with no existing
twin in this tree, and it is called out explicitly under the writer's own Pattern Assignment rather
than folded into this section, per the quality bar's instruction not to present a loose match as a
close one.

## Metadata

**Analog search scope:** `src/hayes_verify/` (aa4_run_record_sink.py, aa4_run_orchestration.py,
demo0_report.py, demo0_summary.py, demo1a_contracts.py, demo1a_reconciliation.py,
demo1a_profile_ancestry.py, demo1a_control_collectors.py, demo1a_control_evaluators.py,
demo1a_target_resolution.py, demo1a_profile_consumption_gate.py); `tests/`
(test_demo0_report.py, test_demo1a_target_allowlist_pins.py,
test_demo1a_golden_package_sweep_coverage.py, test_demo1a_control_collectors.py,
test_demo1a_phase24_governance.py, test_demo1a_profile_ancestry.py); `.gitattributes`;
`tests/fixtures/demo1a/golden/`.
**Files scanned (read, not merely grepped):** 15 source/test files plus `.gitattributes`, all
confirmed at the line ranges cited above in this session.
**Pattern extraction date:** 2026-09-23
**Interpreter used for every read/grep in this mapping:** none — all extraction was via the Read
and Grep tools (no Python execution needed); no bare `python`/`pytest` invoked, per the hard
environment rules.
