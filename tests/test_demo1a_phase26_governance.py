"""Phase 26's own governance file: the `26-*.md` document sweep, and PACKAGE-02's fixture-coverage
proof for the three phase-26 golden directories.

**Three scopes**, the same shape `tests/test_demo1a_phase24_governance.py` established. First, the
interpreter-binding and bare-runner sweep over every `26-*.md` document, with a content-addressed
exemption set (CLAUDE.md's own threat-model rule: a `mitigate` row must name a real, existing
check, and this file is that check for T-26-55/T-26-56/T-26-57). Second, the raw-byte check, plus a
byte-unchanged pin over the four source documents a verbatim developer ruling lives in. Third,
PACKAGE-02's own fixture-coverage claim for the three golden directories plan 26-05 created.

**Four controls added by plan 26-06**, closing review findings CR-03, WR-09, IN-04 and WR-12:

- **The raw-byte scope (CR-03).** The raw-byte test reads `_raw_byte_paths`, the unfiltered
  `26-*.md` glob, and asserts the append-only ledger `26-RED-OBSERVATIONS.md` is a member. Before
  this, it read `_scanned_paths` and so never saw the ledger.
- **The ledger's prefix pin and suffix sweep (WR-09).** `_scanned_paths` still excludes the whole
  ledger. In its place, the interpreter/runner test asserts the ledger starts with its pinned,
  already-reviewed prefix (`_ledger_prefix_problems`), then adds every offending line appended
  after that prefix (`_ledger_suffix_text`) to its set-equality check. The prefix pin also makes
  the ledger's append-only rule a tested property.
- **The D26-05 record pin (IN-04).** `26-DECISION-RUN-ID.md` is byte-pinned against
  `D26_05_RULING_RECORD_REVISION`, with a discrimination leg against the earlier
  `D26_05_RULING_RECORDING_COMMIT` that never skips.
- **The `.gitattributes` raw-byte pin (WR-12).** `.gitattributes` carries no CR, starts with its
  blob at `GITATTRIBUTES_PRE_PHASE_REVISION`, and adds only the three phase-26 `-text` pins.

**Why an exemption set exists at all, and why it is content-addressed.** This phase's own planning
documents describe D26-02's module-execution (`-m`) orchestration surface in prose, in table cells
and in a quoted developer ruling -- and every one of those mentions trips the same two detectors
that catch a genuine unbound-interpreter instruction, because the detectors cannot distinguish
naming that surface from invoking it. Every offending line this file's own sweep finds is prose or
a table cell **naming** the surface, never a command a reader would actually run -- confirmed by
reading each one (see `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` below) -- and three of them are the
**verbatim text of developer ruling D26-02's own selected-option citation**
(`26-CONTEXT.md:47`'s "Selected verbatim:" line, and `26-DISCUSSION-LOG.md:56,59`'s "Options
offered" and "Selected (verbatim):" lines). CLAUDE.md's own § Human checkpoints closes this
directly for the developer-ruling case: rewriting a verbatim ruling to satisfy a lint is forbidden.
The exemption set is what makes rewriting unnecessary -- it is keyed on the line's own **stripped
text**, never on a line number, so appending to any of these documents later can never silently
invalidate it (a stale line number would; stripped text cannot drift out from under an edit that
never touches it).

**Self-scanning discipline (T-1-28's own second-order hazard).** This file is itself a
`tests/test_demo1a_*.py` module, so it is on `tests/test_demo1a_phase_governance.py`'s own scanned
surface -- a Phase 20 sweep that applies the same two detectors to every such file's raw source
text, with no awareness that a member of `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` is quoted DATA, not an
instruction. Spelling the interpreter or runner word contiguously anywhere in this file's own
source would therefore make this file flag *itself* to that other sweep. Every exemption string
below is written with the `{PY}`/`{PYTEST}` placeholder in place of the real word, reconstructed
once at import time by `_reveal`. This file's own trailing self-check test proves the substitution
actually closes the gap.

**A measured correction to 26-05-PLAN.md's own `<measured_ground_truth>`, disclosed rather than
silently absorbed.** The plan's own final bullet measured **19** offending lines, all inside
`26-CONTEXT.md` (3), `26-DISCUSSION-LOG.md` (4), `26-PATTERNS.md` (3) and `26-RESEARCH.md` (9) --
measured at planning time, before plans 26-03 and 26-04 had executed. Re-running the same two
detectors over every `26-*.md` document at this plan's own execution time finds **23**: the same 19,
plus **4 more in `26-03-SUMMARY.md`** (lines 19, 95, 191 and 193 -- all prose describing or
narrating D26-02's own surface, one of them literally narrating the fix for a bare-interpreter
false-positive in the entry point's own docstring). `26-03-SUMMARY.md` is an executor-authored
record, not a developer ruling and not one of the four source documents this file's own
byte-unchanged check protects, so widening the exemption set to include its four lines -- rather
than rewriting a closed SUMMARY after the fact, which this codebase's own convention (CLAUDE.md's
"Never re-open a genuinely-performed checkpoint" entry; `26-03-SUMMARY.md`'s own Deviations section
is itself a governance record of what was actually done) treats as out of bounds -- is the
"declared, not hidden" reading T-26-56 asks for. Using the plan's own stale 19 here would have been
exactly the silent-narrowing failure T-26-56 exists to catch: a real, current offender the plan's
own measurement never saw.

**The detectors and the credential-sweep surface are imported, never reimplemented**
(`test_demo0_phase_governance._line_has_offending_interpreter`/`_line_has_offending_runner`,
`test_aa4_suite_credential_sweep._scanned_surface`) -- the same identity-import convention
`test_demo1a_phase24_governance.py` follows, for the same reason: a second local copy would drift,
and the drift would always be in the direction of passing.

**The byte-unchanged pin reuses `PHASE_TWENTY_SIX_PIN_REVISION`** from
`tests/test_demo1a_run_entrypoint.py` by import, rather than a second hard-coded revision literal
that could quietly diverge from the one plan 26-03 already resolved and plan 26-04 already reused.

Reproduction (never an unbound interpreter, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_phase26_governance.py
"""

from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Final

import pytest
from test_aa4_suite_credential_sweep import _scanned_surface
from test_demo0_phase_governance import (
    _line_has_offending_interpreter,
    _line_has_offending_runner,
)
from test_demo1a_run_entrypoint import PHASE_TWENTY_SIX_PIN_REVISION
from test_demo1a_target_allowlist_pins import _REVISION_RE, _git_diff_quiet

from hayes_verify import demo1a_run_entrypoint as entrypoint
from hayes_verify.aa4_git_object_provider import ALLOWED_GIT_ENV_NAMES, GIT_CONFIG_OVERRIDES

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_TWENTY_SIX_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "26-assessment-package-orchestration-entry-point"
)

_DOCUMENT_GLOB: Final[str] = "26-*.md"

# The append-only RED ledger (D25-06). `_scanned_paths` excludes the whole file -- see its
# docstring for why an append-only artifact cannot sit inside a content-pinned offender set. The
# interpreter/runner sweep instead covers it in two parts (plan 26-06, WR-09): its already-reviewed
# prefix is byte-pinned by `_ledger_prefix_problems`, and everything appended after that prefix is
# swept through `_ledger_suffix_text`. The raw-byte test reads `_raw_byte_paths`, the unfiltered
# glob, so the whole ledger is on the CR/NUL/U+2028/U+2029 check (plan 26-06, CR-03).
_APPEND_ONLY_LEDGER_NAME: Final[str] = "26-RED-OBSERVATIONS.md"

# The ledger's already-reviewed prefix (plan 26-06, WR-09): the exact bytes the phase-26 code
# review read, last committed at `_LEDGER_REVIEWED_PREFIX_REVISION`. That revision is provenance
# only -- the pin is the length and the digest, checked against the file on disk.
_LEDGER_REVIEWED_PREFIX_LENGTH: Final[int] = 39569
_LEDGER_REVIEWED_PREFIX_SHA256: Final[str] = (
    "97505d59974961ed163ea067d5c4380de3c95c605f89161faca34972c962316a"
)
_LEDGER_REVIEWED_PREFIX_REVISION: Final[str] = "05be35a0664712595b869d86d54374f6757f5a44"


def _ledger_prefix_problems(data: bytes) -> list[str]:
    """Every way `data` fails to start with the ledger's pinned, already-reviewed prefix; `[]`
    when it does. "shorter than the reviewed prefix" and "reviewed prefix digest mismatch" are
    reported as distinct strings.

    An empty list is what makes the ledger append-only in fact rather than by assertion: any edit
    to an earlier section changes the prefix digest, and any truncation shortens it.

    **The pin moves forward only.** A later, reviewed append may move it forward deliberately --
    both literals, `_LEDGER_REVIEWED_PREFIX_LENGTH` and `_LEDGER_REVIEWED_PREFIX_SHA256`, in one
    commit whose message names the review that read the new prefix. The pin never moves
    backward, and it never moves to absorb an offender the suffix sweep has found: an offending
    appended line is fixed by a reviewed decision about that line, not by re-pinning past it.
    """
    problems: list[str] = []
    if len(data) < _LEDGER_REVIEWED_PREFIX_LENGTH:
        problems.append(
            f"shorter than the reviewed prefix: {len(data)} < {_LEDGER_REVIEWED_PREFIX_LENGTH}"
        )
    digest = hashlib.sha256(data[:_LEDGER_REVIEWED_PREFIX_LENGTH]).hexdigest()
    if digest != _LEDGER_REVIEWED_PREFIX_SHA256:
        problems.append(f"reviewed prefix digest mismatch: {digest}")
    return problems


def _ledger_bytes() -> bytes:
    """The ledger's raw bytes, read at call time through the module global `_PHASE_TWENTY_SIX_DIR`
    -- so a test that monkeypatches that global to a tmp copy is observed."""
    return (_PHASE_TWENTY_SIX_DIR / _APPEND_ONLY_LEDGER_NAME).read_bytes()


def _ledger_suffix_text() -> str:
    """Everything appended to the ledger after its pinned, already-reviewed prefix, decoded as
    UTF-8. Meaningful only when `_ledger_prefix_problems` of the same bytes is `[]` -- the one
    caller asserts that first."""
    return _ledger_bytes()[_LEDGER_REVIEWED_PREFIX_LENGTH:].decode("utf-8")


# The five plan files this phase ships, declared independently of the glob -- the measured-zero
# baseline `test_the_five_plan_files_carry_zero_exemptions` holds them to, and the clean document
# `test_the_phase_twenty_six_sweep_fires_on_an_injected_line` injects its synthetic offender into.
_PLAN_FILES: Final[tuple[str, ...]] = tuple(f"26-{number:02d}-PLAN.md" for number in range(1, 6))

_INJECTION_BASE_DOCUMENT: Final[Path] = _PHASE_TWENTY_SIX_DIR / "26-05-PLAN.md"


class ExemptionCardinalityError(ValueError):
    """`PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` not holding exactly its pinned count: an import-time
    invariant that does not hold, never a caller error (IN-06)."""


def _require_exemption_cardinality(name: str, exemptions: frozenset[str], expected: int) -> None:
    """Raise `ExemptionCardinalityError` unless `exemptions` holds exactly `expected` members.

    A raise, never an `assert` (IN-06): an assert statement is stripped under an optimised
    interpreter, and this pin is load-bearing -- a silently short or long exemption set would
    either hide a real offender behind a stale membership claim or hide a real offender's absence
    behind a stale one that no longer exists.
    """
    if len(exemptions) != expected:
        raise ExemptionCardinalityError(
            f"{name} holds {len(exemptions)} exemptions, expected {expected}"
        )


# The interpreter and runner words, fragmented exactly as `test_demo0_phase_governance.py`'s own
# "Self-scanning discipline" precedent fragments them -- so this file's own source, read as raw
# text by `test_demo1a_phase_governance.py`'s repo-wide `tests/test_demo1a_*.py` sweep, never
# carries either word contiguously. `_reveal` substitutes the `{PY}`/`{PYTEST}` placeholders back
# in at import time, so every frozenset member below is still the real external document's exact
# text once reconstructed.
_PY: Final[str] = "py" + "thon"
_PYTEST_WORD: Final[str] = "py" + "test"


def _reveal(text: str) -> str:
    """Substitute `{PY}` and `{PYTEST}` for the real words -- see the module docstring's
    "Self-scanning discipline" paragraph."""
    return text.replace("{PY}", _PY).replace("{PYTEST}", _PYTEST_WORD)


# The 23 stripped offending lines measured across every `26-*.md` document at this plan's own
# execution time (see the module docstring's "measured correction" paragraph for the 19 -> 23
# reconciliation with 26-05-PLAN.md's own `<measured_ground_truth>`). Every member is prose or a
# table cell naming the module-execution surface D26-02 chose, never a command a reader would run.
PHASE_TWENTY_SIX_PROSE_EXEMPTIONS: Final[frozenset[str]] = frozenset(
    _reveal(text)
    for text in (
        # 26-CONTEXT.md (3) -- one is D26-02's own "Selected verbatim:" citation.
        '- **D26-02:** Selected verbatim: **"Library fn + {PY} -m, JSON both (Recommended)"**.',
        (
            "tests drive directly and a `{PY} -m hayes_verify.<module>` runnable surface. "
            "Machine-readable"
        ),
        (
            "- Whether the `{PY} -m` surface and the library function share one implementation "
            "(expected) or"
        ),
        # 26-DISCUSSION-LOG.md (4) -- two are D26-02's own verbatim option-offer/selection record.
        "Options offered, in order: `Library fn + {PY} -m, JSON both (Recommended)`;",
        "`Library function only`; `{PY} -m only, JSON to stdout`",
        '**Selected (verbatim):** "Library fn + {PY} -m, JSON both (Recommended)"',
        (
            "certification packet something to cite. The `{PY} -m only` option was noted as "
            "costly in a suite"
        ),
        # 26-PATTERNS.md (3).
        (
            "| `src/hayes_verify/demo1a_run_entrypoint.py` | controller / orchestrator "
            "(library fn + `{PY} -m`) | batch / pipeline composition | "
            "`src/hayes_verify/aa4_run_orchestration.py` (Protocol seams + `_call_*` wrappers) "
            "**and** `src/hayes_verify/demo1a_reconciliation.py` (`main(argv)` CLI shape, lines "
            "2097-2196) | role-match — no existing module is *both* a composed pipeline and a "
            "`{PY} -m` surface; this phase is the first to need that combination, so two "
            "analogs are cited, one per half |"
        ),
        "**Analog 2 — the `{PY} -m` / argparse surface, in the `demo1a_` namespace itself:**",
        "### `{PY} -m` entry surface (`main(argv) -> int`, named exit codes, JSON to stdout)",
        # 26-RESEARCH.md (9) -- 2 interpreter, 7 runner (matches 26-05-PLAN.md's own count).
        (
            "| ENTRY-01 | One entry point, library fn + `{PY} -m`, JSON to stdout and file; "
            "`cli.py`/`orchestration.py` byte-unchanged | § Architecture (pipeline), Code "
            "Examples 4 (byte-unchanged pin pattern) |"
        ),
        (
            "| `{PY} -m` CLI surface | New entry-point module's `__main__` block | — | "
            "D26-02: shares one implementation with the library function |"
        ),
        (
            "| PACKAGE-01 | Atomic seal refuses path traversal | unit | `{PYTEST} "
            "tests/test_demo1a_assessment_package_writer.py -k traversal -x` | Wave 0 |"
        ),
        (
            "| PACKAGE-01 | Atomic seal refuses case-variant junction escape | unit | `{PYTEST} "
            "tests/test_demo1a_assessment_package_writer.py -k junction -x` | Wave 0 |"
        ),
        (
            "| PACKAGE-01 | Atomic seal refuses symlink cycle | unit | `{PYTEST} "
            "tests/test_demo1a_assessment_package_writer.py -k cycle -x` | Wave 0 |"
        ),
        (
            "| PACKAGE-02 | Golden packages under tracked path; credential sweep covers them | "
            "integration | `{PYTEST} tests/test_demo1a_golden_package_sweep_coverage.py -x` "
            "(widened `EXPECTED_GOLDEN_FILES`) | Existing file, needs widening |"
        ),
        (
            "| PACKAGE-03 | Two runs byte-identical except allowlist; unsorted-order RED leg | "
            "integration | `{PYTEST} tests/test_demo1a_run_entrypoint.py -k determinism -x` | "
            "Wave 0 |"
        ),
        (
            "| ENTRY-01 | `cli.py`/`orchestration.py` byte-unchanged | governance | `{PYTEST} "
            "tests/test_demo1a_run_entrypoint.py -k byte_unchanged -x` | Wave 0 |"
        ),
        (
            "| ENTRY-02 | Replay reproduces results under PACKAGE-03's rule | integration | "
            "`{PYTEST} tests/test_demo1a_run_entrypoint.py -k replay -x` | Wave 0 |"
        ),
        # 26-03-SUMMARY.md (4) -- the measured correction; see the module docstring.
        (
            '- "demo1a_run_entrypoint.main: the {PY} -m surface, JSON to stdout '
            'byte-identical to the'
        ),
        (
            "`{PY} -m` surface: argparse, the four provider seams built by "
            "`build_fixture_providers`, and"
        ),
        (
            'line described the D26-02 surface as "a library function and a `{PY} -m` '
            'surface", which reads'
        ),
        (
            '- **Fix:** Reworded to "a module-execution (`-m`) surface", removing the literal '
            "`{PY} -m`"
        ),
        # The 24th, added at phase close. `26-05-SUMMARY.md` records the collision described
        # immediately above, and recording it requires quoting the literal token that causes it --
        # so the act of documenting the offence is itself an offence the detector sees. The same
        # sentence appears in the append-only ledger, which `_scanned_paths` now excludes for the
        # structural reason given there; this copy lives in a SUMMARY, which legitimately stays in
        # scope, so it is pinned here instead.
        (
            '`{PY} -m` surface" in prose, inside `26-RED-OBSERVATIONS.md` -- itself a '
            "`26-*.md` document the"
        ),
    )
)
_require_exemption_cardinality(
    "PHASE_TWENTY_SIX_PROSE_EXEMPTIONS", PHASE_TWENTY_SIX_PROSE_EXEMPTIONS, 24
)


def _offenders(text: str) -> list[tuple[int, str]]:
    """Every line of `text` that trips either imported detector, as `(line_number, line)` pairs --
    1-indexed, the previous physical line carried in for the runner detector's soft-wrap guard,
    exactly `test_demo1a_phase24_governance.py::_offenders`'s own shape."""
    found: list[tuple[int, str]] = []
    previous_line = ""
    for number, line in enumerate(text.splitlines(), start=1):
        if _line_has_offending_interpreter(line) or _line_has_offending_runner(
            line, previous_line
        ):
            found.append((number, line))
        previous_line = line
    return found


def _scanned_paths() -> list[Path]:
    """Every `26-*.md` document under this phase's own directory, **except the append-only RED
    ledger**.

    The ledger is excluded for a structural reason, not for convenience. `26-RED-OBSERVATIONS.md`
    is append-only under D25-06 -- a later section is added at the end and an earlier one is never
    edited, with every commit's `git diff --numstat` deleted-lines column reading 0. An
    append-only artifact cannot live inside a scan whose offender set is pinned by exact line
    content: every future append can introduce a new offending line, and the append-only rule
    forbids editing that line back out. The two constraints are incompatible, so one of them has to
    give, and it cannot be the ledger's append-only guarantee.

    This was found the hard way. The gate went red at phase close on a line the ledger itself
    added while recording an earlier collision of exactly this kind -- prose quoting the
    module-execution token in order to explain that quoting it trips the detector. The literal is
    deliberately not written here either, for the same reason: this file's own source is swept
    too. Topping up the exemption set would have made the gate green only until the next append.

    What stays in scope is what actually matters: the four D26-02 source documents (which carry the
    verbatim developer ruling text) and the five plan files.
    `test_the_four_source_documents_are_byte_unchanged_across_this_phase` pins the former, and
    `test_the_five_plan_files_carry_zero_exemptions` pins the latter at zero offences.

    The ledger itself is not left unswept (plan 26-06, WR-09). The interpreter/runner test pins its
    already-reviewed prefix with `_ledger_prefix_problems` and sweeps everything appended after
    that prefix through `_ledger_suffix_text`. This function is not the raw-byte test's scope:
    that test reads `_raw_byte_paths`, which does not filter the ledger out (plan 26-06, CR-03).
    """
    return sorted(
        path
        for path in _PHASE_TWENTY_SIX_DIR.glob(_DOCUMENT_GLOB)
        if path.name != _APPEND_ONLY_LEDGER_NAME
    )


def _raw_byte_paths() -> list[Path]:
    """Every `26-*.md` document under this phase's own directory, **with no filter** -- the
    append-only ledger included. A CR byte is a property of the file, not of prose an append may
    add, so nothing that excludes the ledger from the interpreter sweep applies here (CR-03)."""
    return sorted(_PHASE_TWENTY_SIX_DIR.glob(_DOCUMENT_GLOB))


# ---------------------------------------------------------------------------------------------
# Scope 1: the interpreter/runner sweep, with the content-addressed exemption set
# ---------------------------------------------------------------------------------------------


def test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions() -> None:
    """T-26-55/T-26-56: the set of offending stripped lines found across every `26-*.md` document
    equals `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` exactly -- set equality in both directions, so a new
    offender fails (found holds a line the exemption set does not) **and** a stale exemption fails
    (the exemption set holds a line no longer found), never a one-directional `<=`/`issubset`
    check that would let the exemption set silently over-claim."""
    paths = _scanned_paths()
    assert paths, "the scan surface derivation found nothing -- this gate would pass vacuously"

    # WR-09: a suffix taken after a broken prefix means nothing, so the prefix pin is checked first.
    assert _ledger_prefix_problems(_ledger_bytes()) == []

    found: set[str] = set()
    for path in paths:
        for _number, line in _offenders(path.read_text(encoding="utf-8")):
            found.add(line.strip())
    for _number, line in _offenders(_ledger_suffix_text()):
        found.add(line.strip())

    assert found == PHASE_TWENTY_SIX_PROSE_EXEMPTIONS, (
        f"new offender(s) not in the pinned exemption set: "
        f"{found - PHASE_TWENTY_SIX_PROSE_EXEMPTIONS}; "
        f"stale exemption(s) no longer found: {PHASE_TWENTY_SIX_PROSE_EXEMPTIONS - found}"
    )


def test_the_phase_twenty_six_sweep_fires_on_an_injected_line() -> None:
    """The non-vacuity leg, mandatory (mirrors `test_demo1a_phase24_governance.py::
    test_the_bare_runner_sweep_fires_on_an_injected_line`). Both detector routes are exercised: an
    unbound interpreter with a module flag, and the bare test-runner console script opening a
    command as its first word, each injected into an in-memory copy of `26-05-PLAN.md` -- one of
    the five plan files this phase measures at zero exemptions, so the "before" assertion below is
    never vacuously satisfied by a document that already carries an exemption.

    Every synthetic offender is joined from fragments at test time, so this file's own source
    never carries the offending shape contiguously -- this file is itself on
    `tests/test_demo1a_phase_governance.py`'s scanned surface.
    """
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"

    original = _INJECTION_BASE_DOCUMENT.read_text(encoding="utf-8").rstrip("\n")
    assert _offenders(original) == []
    line_count = len(original.splitlines())

    injected_interpreter = f"{interpreter_word} {module_flag} {runner_word} -q tests"
    copy_one = original + "\n" + injected_interpreter + "\n"
    assert _offenders(copy_one) == [(line_count + 1, injected_interpreter)]

    injected_runner = f"{runner_word} tests/test_demo1a_run_entrypoint.py"
    copy_two = original + "\n\n" + injected_runner + "\n"
    assert _offenders(copy_two) == [(line_count + 2, injected_runner)]


def test_the_bound_interpreter_is_not_flagged() -> None:
    """The other side of the non-vacuity argument: the sweep must not be refusing everything. The
    repository-relative bound spelling every phase-26 document uses is not an offender, and neither
    is ordinary prose naming the subprocess channel."""
    runner_word = "py" + "test"
    bound = f"./.venv/Scripts/python.exe -m {runner_word} -q -p tests.aa4_suite_netblock tests"
    assert _offenders(bound) == [], bound

    prose = "The resolver reaches subprocess only through demo1a_git_reader's own allowlist."
    assert _offenders(prose) == []


def test_this_files_own_source_carries_no_unbound_interpreter_or_runner_shape() -> None:
    """The module docstring's "Self-scanning discipline" paragraph, made executable: this file is
    itself a `tests/test_demo1a_*.py` module, so it is on
    `tests/test_demo1a_phase_governance.py`'s own repo-wide scanned surface -- a sweep that applies
    the same two detectors to raw `.py` source text, with no awareness that a member of
    `PHASE_TWENTY_SIX_PROSE_EXEMPTIONS` is quoted DATA, not an instruction. Every exemption string
    is written with the `{PY}`/`{PYTEST}` placeholder rather than the real word, substituted back
    only at import time by `_reveal` -- this test proves that substitution actually closes the gap,
    by re-scanning this file's own real, on-disk source rather than trusting the placeholder
    convention was applied everywhere it needed to be."""
    text = Path(__file__).resolve().read_text(encoding="utf-8")
    offenders = [f"{number}: {line}" for number, line in _offenders(text)]
    assert offenders == [], offenders


def test_the_five_plan_files_carry_zero_exemptions() -> None:
    """The measured state `26-05-PLAN.md`'s own `<measured_ground_truth>` names ("the five plan
    files measure 0"), and the state every later plan in this phase must keep: no exemption's
    stripped text appears anywhere in any of the five `26-0*-PLAN.md` files."""
    for name in _PLAN_FILES:
        path = _PHASE_TWENTY_SIX_DIR / name
        assert path.is_file(), path
        text = path.read_text(encoding="utf-8")
        for exemption in PHASE_TWENTY_SIX_PROSE_EXEMPTIONS:
            assert exemption not in text, (name, exemption)


# ---------------------------------------------------------------------------------------------
# Scope 2: the raw-byte check, and the byte-unchanged pin over the four source documents
# ---------------------------------------------------------------------------------------------

# The four raw byte sequences no phase-26 document may carry, written as escapes: carriage return,
# NUL, and the UTF-8 encodings of U+2028 LINE SEPARATOR and U+2029 PARAGRAPH SEPARATOR -- the same
# four kinds `test_demo1a_phase24_governance.py` checks, authored locally here as that file's own
# precedent does (no canonical shared import exists for this pair across phase governance files).
_RAW_BYTE_KINDS: Final[tuple[tuple[str, bytes], ...]] = (
    ("CR", b"\x0d"),
    ("NUL", b"\x00"),
    ("U+2028", b"\xe2\x80\xa8"),
    ("U+2029", b"\xe2\x80\xa9"),
)


def _raw_byte_offences(data: bytes) -> list[str]:
    """One entry per kind among CR, NUL, U+2028 and U+2029 present in `data`, in that order."""
    return [kind for kind, sequence in _RAW_BYTE_KINDS if sequence in data]


def test_no_phase_twenty_six_document_carries_a_raw_byte_offence() -> None:
    """No `26-*.md` document carries a CR, NUL, U+2028 or U+2029 byte sequence, read from raw
    bytes -- a text-mode read would translate a CR away. Reads `_raw_byte_paths`, the unfiltered
    glob, and asserts the append-only ledger is a member before checking offences (CR-03)."""
    paths = _raw_byte_paths()
    assert paths, "the glob found nothing -- this gate would pass vacuously"
    assert _PHASE_TWENTY_SIX_DIR / _APPEND_ONLY_LEDGER_NAME in paths, paths
    offences = {
        path.name: found for path in paths if (found := _raw_byte_offences(path.read_bytes()))
    }
    assert offences == {}, offences


def test_the_raw_byte_check_fires_on_a_planted_carriage_return() -> None:
    """Non-vacuity for the raw-byte check: clean in-memory bytes report nothing, and each of the
    four kinds planted into an in-memory copy of `26-05-PLAN.md` is reported, alone, by name."""
    clean = _INJECTION_BASE_DOCUMENT.read_bytes()
    assert _raw_byte_offences(clean) == []
    for kind, sequence in _RAW_BYTE_KINDS:
        planted = clean + b"planted" + sequence + b"line\n"
        assert _raw_byte_offences(planted) == [kind], kind


# The four source documents a verbatim developer ruling (D26-02) lives in, pinned byte-unchanged
# against the same pre-phase revision plan 26-03 resolved and plan 26-04 reused -- imported by
# identity, never a second hard-coded literal.
PHASE_TWENTY_SIX_SOURCE_DOCUMENTS: Final[tuple[str, ...]] = (
    ".planning/phases/26-assessment-package-orchestration-entry-point/26-CONTEXT.md",
    ".planning/phases/26-assessment-package-orchestration-entry-point/26-RESEARCH.md",
    ".planning/phases/26-assessment-package-orchestration-entry-point/26-PATTERNS.md",
    ".planning/phases/26-assessment-package-orchestration-entry-point/26-DISCUSSION-LOG.md",
)


def test_the_four_source_documents_are_byte_unchanged_across_this_phase() -> None:
    """T-26-57: the exemption set exists precisely so these four documents never need editing.
    This is the check that makes that true rather than assumed: `_git_diff_quiet` (imported by
    identity from `tests/test_demo1a_target_allowlist_pins.py`) reports 0 for all four against
    `PHASE_TWENTY_SIX_PIN_REVISION` (imported by identity from
    `tests/test_demo1a_run_entrypoint.py`) -- the same pre-phase revision plan 26-03 resolved for
    `cli.py`/`orchestration.py` and plan 26-04 reused unchanged."""
    assert _REVISION_RE.fullmatch(PHASE_TWENTY_SIX_PIN_REVISION), PHASE_TWENTY_SIX_PIN_REVISION
    for relative in PHASE_TWENTY_SIX_SOURCE_DOCUMENTS:
        assert (REPO_ROOT / relative).is_file(), relative
    assert _git_diff_quiet(PHASE_TWENTY_SIX_PIN_REVISION, PHASE_TWENTY_SIX_SOURCE_DOCUMENTS) == 0


# ---------------------------------------------------------------------------------------------
# Scope 3: PACKAGE-02's fixture-coverage claim for the three phase-26 golden directories
# ---------------------------------------------------------------------------------------------

# The three golden directories plan 26-05 created (D26-01). A later phase's own fixture directory
# is covered by the repository-wide sweep the moment it is tracked -- that coverage does not
# depend on being named here -- but it is not *named* here until the phase that creates it names
# it, exactly as `test_demo1a_phase24_governance.py`'s own docstring states of its own tuple.
PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES: Final[tuple[str, ...]] = (
    "tests/fixtures/demo1a/golden/phase26-fixture-repository-run",
    "tests/fixtures/demo1a/golden/phase26-substituted-repository-run",
    "tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal",
)

# One `package.json` per declared directory. Pinned so a later deletion is visible as a failure
# rather than silently reducing the coverage this file claims to prove.
PHASE_TWENTY_SIX_FIXTURE_FILE_COUNT: Final[int] = 3

# The two gitignored directory prefixes this leg measures against -- `.gitignore` excludes
# `generated/` (line 11) and `evidence/` (line 12) and does **not** exclude `tests/fixtures/`.
_IGNORED_DIRECTORY_PREFIXES: Final[tuple[str, ...]] = ("generated/", "evidence/")
_IGNORED_DIRECTORY_PROBES: Final[tuple[str, ...]] = (
    "generated/a-phase-26-fixture-would-live-here.json",
    "evidence/a-phase-26-fixture-would-live-here.json",
)

_GIT_SUBPROCESS_TIMEOUT_SECONDS: Final[int] = 30

# A path may not begin with a dash and may carry only these characters, so no probe can become a
# flag on the way to argv (mirrors T-24-113's own guard).
_PROBE_PATH_PATTERN: Final[str] = r"[A-Za-z0-9_.][A-Za-z0-9_./-]*"
_PROBE_PATH_RE: Final[re.Pattern[str]] = re.compile(_PROBE_PATH_PATTERN)


def _hardened_git_env() -> dict[str, str]:
    """The child git's entire environment, rebuilt from an allowlist rather than inherited and
    filtered -- mirrors `test_demo1a_phase24_governance.py::_hardened_git_env`."""
    env = {name: value for name, value in os.environ.items() if name in ALLOWED_GIT_ENV_NAMES}
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    return env


def _git_check_ignore(path: str) -> int:
    """`git check-ignore -q --no-index -- <path>`'s own return code. Mirrors
    `test_demo1a_phase24_governance.py::_git_check_ignore` exactly, including the `--no-index`
    rationale documented there: without it, a *tracked* path under an ignored prefix reports "not
    ignored" for the wrong reason (the index, not the ignore rules)."""
    if not _PROBE_PATH_RE.fullmatch(path):
        raise ValueError(f"probe path {path!r} does not match {_PROBE_PATH_PATTERN!r}")
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            *config_args,
            "check-ignore",
            "-q",
            "--no-index",
            "--",
            path,
        ],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
        timeout=_GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )
    return completed.returncode


def _fixture_files(directory: str) -> tuple[str, ...]:
    """Every file under `directory`, as repository-relative POSIX paths, found by `rglob`."""
    root = REPO_ROOT / directory
    return tuple(
        sorted(
            path.relative_to(REPO_ROOT).as_posix()
            for path in root.rglob("*")
            if path.is_file()
        )
    )


def test_the_credential_sweep_covers_every_phase_twenty_six_fixture_directory() -> None:
    """T-26-47: every file in every fixture directory this phase created appears in the
    repository-wide credential sweep's own derived surface -- mirrors
    `test_demo1a_phase24_governance.py::
    test_the_credential_sweep_covers_every_phase_twenty_four_fixture_directory`."""
    surface = set(_scanned_surface())
    assert surface, "the scanned-surface derivation found nothing -- this gate would be vacuous"

    total = 0
    for directory in PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES:
        root = REPO_ROOT / directory
        assert root.is_dir(), f"declared fixture directory does not exist: {directory}"

        entries = _fixture_files(directory)
        assert entries, f"declared fixture directory holds no file: {directory}"

        missing = [entry for entry in entries if entry not in surface]
        assert missing == [], (
            f"fixture file(s) under {directory} are outside the credential sweep's surface: "
            f"{missing}"
        )
        total += len(entries)

    assert total == PHASE_TWENTY_SIX_FIXTURE_FILE_COUNT, (
        f"the declared fixture directories now hold {total} files, not "
        f"{PHASE_TWENTY_SIX_FIXTURE_FILE_COUNT} -- update the pin deliberately, with a reason"
    )


def test_the_fixture_coverage_check_would_miss_a_gitignored_directory(tmp_path: Path) -> None:
    """T-26-47's negative leg (mirrors `test_demo1a_phase24_governance.py::
    test_the_fixture_coverage_check_would_miss_a_gitignored_directory`): the coverage claim above
    is a property of placement, and this measures that the sweep genuinely honours it -- so the
    same claim would fail for a fixture placed under a gitignored directory, which is exactly why
    26-CONTEXT.md's own D4 record forbids one."""
    for probe in _IGNORED_DIRECTORY_PROBES:
        assert _git_check_ignore(probe) == 0, (
            f"{probe} is not reported ignored -- .gitignore's generated/ and evidence/ rules are "
            "the premise of this whole leg"
        )

    for directory in PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES:
        assert _git_check_ignore(directory) != 0, (
            f"{directory} is reported ignored -- this phase's fixtures would be invisible to the "
            "sweep's untracked half"
        )
        for entry in _fixture_files(directory):
            assert _git_check_ignore(entry) != 0, entry

    planted = tmp_path / "a-fixture-placed-under-an-ignored-directory.json"
    planted.write_text('{"fixture_kind": "NOT_A_CREDENTIAL"}\n', encoding="utf-8")
    assert tmp_path.is_relative_to(REPO_ROOT), (
        "pytest's basetemp no longer resolves inside this repository, so this arm no longer "
        "demonstrates anything about an in-repo gitignored directory"
    )
    planted_entry = planted.relative_to(REPO_ROOT).as_posix()
    assert _git_check_ignore(planted_entry) == 0, planted_entry

    surface = set(_scanned_surface())
    assert planted_entry not in surface, (
        f"a file written under the gitignored basetemp appeared in the credential sweep's "
        f"surface: {planted_entry}"
    )

    for directory in PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES:
        for entry in _fixture_files(directory):
            assert entry in surface, entry


def test_the_ignored_run_root_is_off_the_sweep_surface() -> None:
    """T-26-48, PACKAGE-02's other half: `evidence/demo1a_runs/` -- the gitignored run-output root
    D4/D26-01 name -- carries no member of the real repository-wide sweep's own scanned surface,
    while the three golden directories the coverage test above proves ARE covered sit one directory
    above it. One function, two placements, the contrast that makes the negative leg above matter
    here specifically."""
    surface = set(_scanned_surface())
    assert surface, "the scanned-surface derivation found nothing -- this gate would be vacuous"

    under_ignored_run_root = sorted(
        entry for entry in surface if entry.startswith("evidence/demo1a_runs/")
    )
    assert under_ignored_run_root == [], under_ignored_run_root

    for directory in PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES:
        for entry in _fixture_files(directory):
            assert entry in surface, entry


def test_the_run_output_root_is_the_gitignored_run_root() -> None:
    """R26-02 (developer ruling, plan 26-13; T-26-128, T-26-133, T-26-137): the shipped run-output
    root every sealed package lands under is `evidence/demo1a_runs/`, and a per-run package path
    under it is gitignored. This file has no autouse redirect, so it reads the shipped value -- the
    two test files that redirect the root to `tmp_path` cannot mask a change to it here."""
    assert entrypoint.RUN_OUTPUT_ROOT == REPO_ROOT / "evidence" / "demo1a_runs"
    probe = "evidence/demo1a_runs/RUN-20260923T000000Z-0a1b2c3d/package.json"
    assert _git_check_ignore(probe) == 0, probe


# ---------------------------------------------------------------------------------------------
# Scope 4 (plan 26-06): the append-only ledger under both detectors, the D26-05 record pin, and
# the `.gitattributes` raw-byte pin -- review findings CR-03, WR-09, IN-04 and WR-12
# ---------------------------------------------------------------------------------------------

# IN-04: the D26-05 ruling record. D26-05 was developer-ruled on 2026-09-23 and is recorded in
# `26-DECISION-RUN-ID.md`. `D26_05_RULING_RECORDING_COMMIT` recorded the ruling;
# `D26_05_RULING_RECORD_REVISION` restructured the record to its plan's contract and is the pin.
# This pin only detects an edit to the record. It never re-rules the ruling, and it never
# rewrites the record (CLAUDE.md § Human checkpoints).
D26_05_RULING_RECORD_REVISION: Final[str] = "a33aa0058712cc35bb7358b9f29b4d140d753139"
D26_05_RULING_RECORDING_COMMIT: Final[str] = "d91e15c2b720051b15b252bd936d2eaa6965e860"

# WR-12: the last revision before phase 26 touched `.gitattributes`. Its blob is LF-only, and the
# working file must be that blob followed only by the three phase-26 `-text` pins and comments.
GITATTRIBUTES_PRE_PHASE_REVISION: Final[str] = "2bca79e1a932416b71179c583dbfb5686126411d"


def _git_config_args() -> list[str]:
    """The `-c` arguments for every entry of `GIT_CONFIG_OVERRIDES`, in order."""
    config_args: list[str] = []
    for override in GIT_CONFIG_OVERRIDES:
        config_args += ["-c", override]
    return config_args


def _run_read_only_git(*arguments: str) -> subprocess.CompletedProcess[bytes]:
    """Run one read-only git command against this repository, under `_hardened_git_env`, the
    `GIT_CONFIG_OVERRIDES` `-c` arguments and `_GIT_SUBPROCESS_TIMEOUT_SECONDS`."""
    return subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), *_git_config_args(), *arguments],
        check=False,
        capture_output=True,
        cwd=REPO_ROOT,
        env=_hardened_git_env(),
        timeout=_GIT_SUBPROCESS_TIMEOUT_SECONDS,
    )


def _git_is_ancestor_of_head(revision: str) -> bool:
    """Whether `revision` is an ancestor of HEAD -- a read-only ancestry query. The revision is
    guarded by `_REVISION_RE` so it can never become a flag on the way to argv."""
    if not _REVISION_RE.fullmatch(revision):
        raise ValueError(f"revision {revision!r} is not a full hexadecimal object name")
    return _run_read_only_git("merge-base", "--is-ancestor", revision, "HEAD").returncode == 0


def _git_blob_bytes(revision: str, path: str) -> bytes:
    """The raw bytes of `path` at `revision`, read with `git cat-file blob`. Both are guarded:
    the revision by `_REVISION_RE`, the path by `_PROBE_PATH_RE`. Raises on any git failure, so
    a missing blob can never read as an empty, vacuously-matching prefix."""
    if not _REVISION_RE.fullmatch(revision):
        raise ValueError(f"revision {revision!r} is not a full hexadecimal object name")
    if not _PROBE_PATH_RE.fullmatch(path):
        raise ValueError(f"path {path!r} does not match {_PROBE_PATH_PATTERN!r}")
    completed = _run_read_only_git("cat-file", "blob", f"{revision}:{path}")
    if completed.returncode != 0:
        raise RuntimeError(f"git cat-file failed for {revision}:{path}: {completed.stderr!r}")
    return completed.stdout


def _copy_phase_documents(destination: Path) -> Path:
    """Copy every `26-*.md` document of this phase into `destination`, as raw bytes, and return
    the ledger copy's path -- the tmp-copy technique the non-vacuity legs below share."""
    for path in _PHASE_TWENTY_SIX_DIR.glob(_DOCUMENT_GLOB):
        (destination / path.name).write_bytes(path.read_bytes())
    return destination / _APPEND_ONLY_LEDGER_NAME


def test_the_raw_byte_sweep_fires_on_a_carriage_return_appended_to_the_ledger(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """CR-03's non-vacuity leg: a CR appended to a copy of the append-only ledger fails the
    raw-byte test, and the failure names the ledger."""
    ledger_copy = _copy_phase_documents(tmp_path)
    with ledger_copy.open("ab") as handle:
        handle.write(b"note\r\n")
    monkeypatch.setattr(sys.modules[__name__], "_PHASE_TWENTY_SIX_DIR", tmp_path)

    with pytest.raises(AssertionError) as raised:
        test_no_phase_twenty_six_document_carries_a_raw_byte_offence()
    assert _APPEND_ONLY_LEDGER_NAME in str(raised.value), str(raised.value)


def test_the_raw_byte_sweep_reads_the_append_only_ledger() -> None:
    """CR-03: the raw-byte test's own path list holds the append-only ledger."""
    assert _PHASE_TWENTY_SIX_DIR / _APPEND_ONLY_LEDGER_NAME in _raw_byte_paths()


def test_the_ledger_suffix_is_swept_for_unbound_commands(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """WR-09's non-vacuity leg: an unbound interpreter command appended to a copy of the ledger
    fails the interpreter sweep, and the failure carries the injected line. The offender is joined
    from fragments at test time, so this file's own source never carries it contiguously."""
    interpreter_word = "py" + "thon"
    module_flag = "-" + "m"
    runner_word = "py" + "test"
    injected = f"{interpreter_word} {module_flag} {runner_word} -q tests"

    ledger_copy = _copy_phase_documents(tmp_path)
    with ledger_copy.open("ab") as handle:
        handle.write(injected.encode("utf-8") + b"\n")
    monkeypatch.setattr(sys.modules[__name__], "_PHASE_TWENTY_SIX_DIR", tmp_path)

    with pytest.raises(AssertionError) as raised:
        test_no_phase_twenty_six_document_invokes_an_interpreter_outside_the_exemptions()
    assert injected in str(raised.value), str(raised.value)


def test_the_ledger_reviewed_prefix_is_byte_pinned() -> None:
    """WR-09: the ledger's already-reviewed prefix is byte-pinned, so append-only is enforced by a
    named test rather than asserted -- with a flipped-byte and a truncation negative control."""
    real = (_PHASE_TWENTY_SIX_DIR / _APPEND_ONLY_LEDGER_NAME).read_bytes()
    assert len(real) >= _LEDGER_REVIEWED_PREFIX_LENGTH, len(real)
    assert _ledger_prefix_problems(real) == []

    flipped_byte = b"X" if real[100:101] != b"X" else b"Y"
    flipped = real[:100] + flipped_byte + real[101:]
    assert _ledger_prefix_problems(flipped) != []

    truncated = real[: _LEDGER_REVIEWED_PREFIX_LENGTH - 1]
    assert _ledger_prefix_problems(truncated) != []

    assert real[_LEDGER_REVIEWED_PREFIX_LENGTH - 1 : _LEDGER_REVIEWED_PREFIX_LENGTH] == b"\n"


_D26_05_RULING_RECORD: Final[str] = (
    ".planning/phases/26-assessment-package-orchestration-entry-point/26-DECISION-RUN-ID.md"
)


def test_the_d26_05_ruling_record_is_byte_unchanged_since_it_was_recorded() -> None:
    """IN-04: the D26-05 ruling record is byte-unchanged since its pin revision, and the pin is
    proven able to report a difference against the commit that first recorded the ruling -- a
    discrimination leg that never skips. The pin never re-rules or rewrites the record."""
    assert _REVISION_RE.fullmatch(D26_05_RULING_RECORD_REVISION), D26_05_RULING_RECORD_REVISION
    assert _REVISION_RE.fullmatch(D26_05_RULING_RECORDING_COMMIT), D26_05_RULING_RECORDING_COMMIT
    assert (REPO_ROOT / _D26_05_RULING_RECORD).is_file(), _D26_05_RULING_RECORD

    assert _git_diff_quiet(D26_05_RULING_RECORD_REVISION, (_D26_05_RULING_RECORD,)) == 0
    assert _git_diff_quiet(D26_05_RULING_RECORDING_COMMIT, (_D26_05_RULING_RECORD,)) != 0

    for revision in (D26_05_RULING_RECORD_REVISION, D26_05_RULING_RECORDING_COMMIT):
        assert _git_is_ancestor_of_head(revision), revision

    text = (REPO_ROOT / _D26_05_RULING_RECORD).read_text(encoding="utf-8")
    assert "> A — Digest suffix, clock prefix" in text.splitlines()


def test_gitattributes_is_lf_and_extends_the_pre_phase_blob() -> None:
    """WR-12: `.gitattributes` carries no CR byte, starts with its pre-phase blob byte for byte,
    and adds nothing after it but comments, blank lines and the three phase-26 `-text` pins."""
    data = (REPO_ROOT / ".gitattributes").read_bytes()
    carriage_returns = data.count(b"\r")
    assert carriage_returns == 0, f"{carriage_returns} CR byte(s) in .gitattributes"

    pre_phase = _git_blob_bytes(GITATTRIBUTES_PRE_PHASE_REVISION, ".gitattributes")
    assert pre_phase, "the pre-phase blob read back empty -- the prefix leg would be vacuous"
    assert data.startswith(pre_phase)

    appended = [
        line
        for line in data[len(pre_phase) :].decode("utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    assert appended == [
        f"{directory}/package.json -text" for directory in PHASE_TWENTY_SIX_FIXTURE_DIRECTORIES
    ], appended
