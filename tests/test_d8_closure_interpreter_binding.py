"""T-6-20/32/44/58/70: the interpreter-binding gate over Phase 6's seven plan documents.

Five Phase 6 threat rows -- T-6-20, T-6-32, T-6-44, T-6-58 and T-6-70 -- each said, in substance,
"every command in this plan invokes `./.venv/Scripts/python.exe` explicitly (T-1-28)". Each named
no test, no schema constraint and no runnable command. Under `CLAUDE.md` § "Threat models: a
mitigation must name what enforces it" that is a description of an intention, not a mitigation.
Two rows in the same family did name a check -- T-6-09 names a `grep -c`, T-6-83 names the
interpreter-origin preflight -- so the capability was present and was used twice out of seven.
This file is the check the five rows lacked.

**What the underlying threat is.** A sibling worktree at
`C:\\temp\\standars\\hayes-aa4-runtime-promotion\\src` shadows `hayes_verify` on the system
interpreter. A command written as bare `python` therefore resolves the *other* repository's package
and silently analyses and tests the wrong tree. That was measured, not hypothesised (T-1-28), and
it is why every command in this repository is written `./.venv/Scripts/python.exe`.

**Why this scans invocations rather than the word.** The string `python` occurs in these plans in
three shapes: inside the bound path `./.venv/Scripts/python.exe`, inside prose that *names* the
threat ("bare `python` resolves `hayes_verify` from a shadowing sibling worktree"), and inside
prose about the language ("this plan edits no Python file"). A complement scan for the bare word
reports the second and third as offenders -- the audit measured nine such prose hits across the
seven plans -- so a word scan is a gate that cries wolf on the very rows it is supposed to close.
`_python_invocations` instead requires an argument to follow the executable token, which is what
distinguishes `python -m pytest -q` from `` `python` `` sitting in a sentence.
`test_prose_naming_bare_python_is_not_read_as_an_invocation` drives that distinction against the
real prose forms, so the narrowing cannot silently widen back into a word scan.

**Why the input set is asserted before it is scanned.** `assert offenders == []` is a negative, and
a negative over a sweep that reached no files passes exactly as loudly as one over a clean tree.
That defect class -- a gate that cannot fail -- is this milestone's single most repeated finding
(T-4-45, T-6-52, CR-01's sibling). `_plan_files` therefore fails when the glob does not return
exactly seven non-empty plans, `test_the_gate_fails_on_an_empty_plan_set` drives that guard against
an empty directory, and `test_every_plan_contributes_at_least_one_bound_invocation` proves the
scanner reached real commands in every one of the seven files rather than reaching nothing
seven times.

**Its reach, stated plainly.** This gate reads the seven `06-*-PLAN.md` documents and nothing else.
It does not gate the phase's SUMMARY files, any other phase's plans, the prose records under
`docs/`, or -- the important one -- any command a future operator actually types at a shell. It
closes the hop "a Phase 6 plan document instructs a reader to run a command", which is the hop the
five rows describe, and it closes no other. T-6-83's preflight remains the check on the
*executing* interpreter; the two are complements, and citing T-6-83's runtime check for these five
rows would resolve perfectly while enforcing nothing about the plans.

Naming note: this file is `tests/test_d8_closure_interpreter_binding.py`, deliberately not
`tests/test_aa4_*.py`. A `test_aa4_` prefix would be swept into Phase 5's already-committed golden
surface by `tests/aa4_suite_coverage_analyser.py` and `tests/test_aa4_suite_lint.py`, turning a
closed prior phase red far from its cause (T-6-02, T-6-80).

It imports only the standard library and `pytest`, reads only `.planning/` paths as text, and
writes nothing outside the pytest-provided `tmp_path`.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
PHASE_DIR = REPO_ROOT / ".planning" / "phases" / "06-d8-gate-closure"
PLAN_GLOB = "06-*-PLAN.md"
EXPECTED_PLAN_COUNT = 7

# An interpreter token used as a command: `python`, `python3`, `python3.12` or any of those with a
# `.exe` suffix, followed by whitespace and then an argument -- a flag (`-m`, `-c`, `--version`) or
# a script path ending `.py`. The `prefix` group captures the run of non-whitespace characters
# immediately preceding the token, which is where the binding lives; the engine backtracks to the
# last `python` in that run, so `./.venv/Scripts/python.exe` yields the path as its prefix.
# Requiring the argument is what keeps a fenced ```python language tag, and prose that merely says
# `python`, out of the result set.
_INVOCATION = re.compile(
    r"(?P<prefix>\S*)"
    r"python(?:3(?:\.\d+)?)?(?:\.exe)?"
    r"(?P<rest>\s+(?:-|\S+\.py\b))"
)

# A prefix that binds the invocation to this repository's own interpreter. Both `./.venv/Scripts/`
# and a bare `.venv/Scripts/` are accepted, as is an absolute path ending in the same two segments,
# and the Windows backslash spelling. `CLAUDE.md` writes the `./` form; the shorter and the
# absolute forms resolve the same interpreter, so treating them as offenders would report a false
# positive rather than a real one.
_BOUND_PREFIX = re.compile(r"\.venv[/\\][Ss]cripts[/\\]\Z")


@dataclass(frozen=True)
class Invocation:
    """One `python`-as-a-command occurrence, with the binding verdict for its prefix."""

    path: Path
    lineno: int
    line: str
    prefix: str
    bound: bool

    def located(self) -> str:
        return f"{self.path.name}:{self.lineno}: {self.line}"


def _plan_files(phase_dir: Path) -> tuple[Path, ...]:
    """Return the phase's plan documents, or fail loudly rather than return a short set.

    A gate over zero files passes vacuously, and a gate over six of seven files passes while the
    seventh goes unread. Both are indistinguishable from a clean result at the assertion, so the
    input set is checked here, before anything is scanned.
    """
    plans = tuple(sorted(phase_dir.glob(PLAN_GLOB)))
    if len(plans) != EXPECTED_PLAN_COUNT:
        raise AssertionError(
            f"expected exactly {EXPECTED_PLAN_COUNT} {PLAN_GLOB} documents under {phase_dir}, "
            f"found {len(plans)}: {[plan.name for plan in plans]} -- a scan over a missing or "
            "shrunken input set passes vacuously and proves nothing"
        )
    empty = [plan.name for plan in plans if not plan.read_text(encoding="utf-8").strip()]
    if empty:
        raise AssertionError(
            f"these plan documents are empty and would contribute nothing to the scan: {empty}"
        )
    return plans


def _python_invocations(paths: tuple[Path, ...]) -> list[Invocation]:
    """Every `python`-as-a-command occurrence across `paths`, each carrying its binding verdict."""
    found: list[Invocation] = []
    for path in paths:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            for match in _INVOCATION.finditer(line):
                prefix = match.group("prefix")
                found.append(
                    Invocation(
                        path=path,
                        lineno=lineno,
                        line=line.strip(),
                        prefix=prefix,
                        bound=_BOUND_PREFIX.search(prefix) is not None,
                    )
                )
    return found


def _bare_python_invocations(paths: tuple[Path, ...]) -> list[Invocation]:
    """The subset of `_python_invocations` whose prefix does not bind to `.venv/Scripts/`."""
    return [invocation for invocation in _python_invocations(paths) if not invocation.bound]


# ---- The gate ----------------------------------------------------------------------------------


def test_no_phase_six_plan_invokes_a_bare_python() -> None:
    """T-6-20/32/44/58/70: no `06-*-PLAN.md` instructs a reader to run an unbound interpreter."""
    plans = _plan_files(PHASE_DIR)
    invocations = _python_invocations(plans)

    bound = [invocation for invocation in invocations if invocation.bound]
    assert bound, (
        "the scan found no bound `./.venv/Scripts/python` invocation in any of the seven plans -- "
        "the scanner reached nothing, so the offender assertion below would pass vacuously"
    )

    offenders = _bare_python_invocations(plans)
    assert not offenders, "bare `python` invocation(s) found:\n" + "\n".join(
        f"  {offender.located()}" for offender in offenders
    )


def test_every_plan_contributes_at_least_one_bound_invocation() -> None:
    """The sweep reached all seven documents, not one document seven times.

    A global count floor is satisfied by a scanner that reads a single plan deeply and the other
    six not at all. Per-file coverage is the property that makes the gate's silence meaningful.
    """
    plans = _plan_files(PHASE_DIR)
    invocations = _python_invocations(plans)

    per_plan = {
        plan.name: sum(1 for i in invocations if i.path == plan and i.bound) for plan in plans
    }
    unreached = sorted(name for name, count in per_plan.items() if count == 0)
    assert not unreached, (
        f"no bound interpreter invocation was found in {unreached} -- either the plan carries no "
        f"command at all or the scanner is not reading it. Per-plan counts: {per_plan}"
    )


# ---- Controls: the gate is driven red, driven green, and driven on an empty input ---------------


def test_a_bare_invocation_is_reported_with_its_file_and_line(tmp_path: Path) -> None:
    """The positive arm: a synthetic plan carrying `python -m pytest -q` is reported, by
    location."""
    plan = tmp_path / "06-02-PLAN.md"
    plan.write_text(
        "# Synthetic plan\n"
        "\n"
        "Run `./.venv/Scripts/python.exe -m pytest -q` first.\n"
        "Then run `python -m pytest -q` to confirm.\n",
        encoding="utf-8",
    )

    offenders = _bare_python_invocations((plan,))

    assert len(offenders) == 1, (
        f"expected exactly one offender, got {[o.located() for o in offenders]}"
    )
    assert offenders[0].lineno == 4
    assert offenders[0].located() == "06-02-PLAN.md:4: Then run `python -m pytest -q` to confirm."


def test_a_bound_invocation_is_not_reported(tmp_path: Path) -> None:
    """The negative arm, without which the predicate could call everything an offender.

    A detector that reports every occurrence would satisfy the positive arm above and make the real
    assertion unfalsifiable. This drives the same predicate over the forms that must pass: the `./`
    spelling `CLAUDE.md` writes, the bare-relative spelling, an absolute path, and a `.py` script
    argument rather than a flag.
    """
    plan = tmp_path / "06-02-PLAN.md"
    plan.write_text(
        "Run `./.venv/Scripts/python.exe -m pytest -q`.\n"
        "Or `.venv/Scripts/python.exe -m ruff check tests/x.py`.\n"
        "Or `C:/temp/standars/hayes-verify/.venv/Scripts/python.exe scripts/build.py`.\n",
        encoding="utf-8",
    )

    invocations = _python_invocations((plan,))

    assert len(invocations) == 3, (
        f"expected three invocations, got {[i.line for i in invocations]} -- the scanner is not "
        "seeing the bound forms it must accept"
    )
    assert _bare_python_invocations((plan,)) == []


def test_prose_naming_bare_python_is_not_read_as_an_invocation(tmp_path: Path) -> None:
    """The false-positive arm: the real prose forms these plans use are not commands.

    Every line below is a verbatim or near-verbatim shape taken from the seven plans. A word scan
    reports all of them; the audit measured nine such hits. If a future edit widens the matcher
    back into a word scan, this test is what goes red.
    """
    plan = tmp_path / "06-03-PLAN.md"
    plan.write_text(
        "because bare `python` resolves `hayes_verify` from a shadowing sibling worktree\n"
        "this plan edits no Python file so no lint invocation is needed at all\n"
        "they are Python literals inside the generator, not hand-typed into the artifact\n"
        "```python\n"
        "value = 1\n"
        "```\n"
        "Run `./.venv/Scripts/python.exe -m pytest -q`.\n",
        encoding="utf-8",
    )

    invocations = _python_invocations((plan,))

    assert [i.lineno for i in invocations] == [7], (
        "the scanner read prose about `python` as a command: "
        f"{[i.located() for i in invocations]}"
    )
    assert _bare_python_invocations((plan,)) == []


def test_the_gate_fails_on_an_empty_plan_set(tmp_path: Path) -> None:
    """An empty input must fail, not pass vacuously -- and a short input must fail too."""
    with pytest.raises(AssertionError) as empty_case:
        _plan_files(tmp_path)
    assert "found 0" in str(empty_case.value)

    for name in ("06-01-PLAN.md", "06-02-PLAN.md"):
        tmp_path.joinpath(name).write_text("Run `./.venv/Scripts/python.exe -m pytest -q`.\n",
                                           encoding="utf-8")
    with pytest.raises(AssertionError) as short_case:
        _plan_files(tmp_path)
    assert "found 2" in str(short_case.value)


def test_a_plan_that_is_present_but_empty_is_caught(tmp_path: Path) -> None:
    """Seven files that exist is not seven files that carry text."""
    for index in range(1, EXPECTED_PLAN_COUNT + 1):
        tmp_path.joinpath(f"06-0{index}-PLAN.md").write_text("", encoding="utf-8")

    with pytest.raises(AssertionError) as excinfo:
        _plan_files(tmp_path)
    assert "06-01-PLAN.md" in str(excinfo.value)


def test_the_real_gate_goes_red_on_a_plan_set_carrying_one_bare_invocation(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Drive `test_no_phase_six_plan_invokes_a_bare_python` itself, not a restatement of it.

    A control that asserts "an offender would be detected" by re-implementing the detector proves
    the control author's arithmetic and nothing about the gate -- the T-4-45 / T-6-52 shape this
    milestone found three times. This copies the seven real plans, appends one bare invocation to
    one of them, repoints `PHASE_DIR`, and calls the real gate function, which must raise and must
    name the file and the offending line.
    """
    staged = tmp_path / "06-d8-gate-closure"
    staged.mkdir()
    for plan in _plan_files(PHASE_DIR):
        staged.joinpath(plan.name).write_text(plan.read_text(encoding="utf-8"), encoding="utf-8")

    offender = staged / "06-02-PLAN.md"
    offender.write_text(
        offender.read_text(encoding="utf-8") + "\nRun `python -m pytest -q` to verify.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(sys.modules[__name__], "PHASE_DIR", staged)

    with pytest.raises(AssertionError) as excinfo:
        test_no_phase_six_plan_invokes_a_bare_python()

    message = str(excinfo.value)
    assert "06-02-PLAN.md" in message
    assert "python -m pytest -q" in message
