"""The Phase 78 one-render driver (D5REAL-01, D78-02).

It reads the v6.7 store and the retained set read-only, in place, through the store's public
readers and the pinned retained child. It renders the report twice, runs the imported check
battery over the text, and writes one file under the output directory only when both renders are
byte-equal and every check reports zero hits. A refusal, a hit or a non-empty output directory
writes nothing (D78-06).

It checks everything, then writes (D82-01): the shadowed-package, output-directory, refusal, hit
and listing checks all run, and both after-listings are taken, before the one write. That write
goes to a temporary name in the output directory and is then replaced to the final name. An
output directory equal to or inside the store root, the retained parent or the repository root is
refused before any listing or render (D82-03), and so is an output directory not spelled as a
plain drive-letter path, such as a verbatim, device or UNC spelling (CR82-CR-01). An unexpected
exception in a detector, or in the results, render, re-verification or figure step, counts as one
hit and is printed as its step and class name only, never a traceback, a path or a value; absent
figures count as a hit (D82-02, R82-P4).

It opens no network connection, starts no subprocess and reads no process settings. It never
calls the report's claim checker (CR77-WR-01), and its standard output carries hashes, counts,
codes, step and class names and listing rows only (D78-05).

The only way to start it is `./.venv/Scripts/python.exe scripts/demo5_real_render.py`, run from
the repository root.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Final, NamedTuple

import hayes_verify
from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import run_service_store as store

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
STORE_ROOT: Final[Path] = Path("C:/temp/v67-run/store")
RETAINED_PARENT: Final[Path] = Path("C:/temp/v67-run/retained-parent")
RETAINED_CHILD_NAME: Final[str] = "retained-riskmvp-42aa362c"
RUN_ID: Final[str] = "SVC-51a577381af2d289c0a60e92cab749a20bf829d540f308120c03f9f89a3d3833"
OUTPUT_DIR: Final[Path] = Path("C:/temp/v70-render")
OUTPUT_NAME: Final[str] = "riskmvp-42aa362c-report.md"
FIXTURE_MANIFEST_RELATIVE: Final[str] = "tests/demo3_run_fixtures/clean/manifest.json"
NOT_IDENTICAL: Final[str] = "RENDER_NOT_BYTE_IDENTICAL"
CHECK_NAMES: Final[tuple[str, ...]] = (
    "redaction",
    "percentage",
    "banned word",
    "sections",
    "category order",
    "empty sections",
    "header order",
    "limitations",
    "summary counts",
    "membership",
    "reverification lines",
    "figures",
)
PRE_REGISTERED: Final[dict[str, object]] = {
    "terminal_state": read_model.SEALED,
    "controls": 21,
    "events": 7,
    "known_limitations": 2,
    "origin_counts": "14/2/1/4",
    "category_counts": "0/5/5/0/1/10/0",
    "reverified_rows": 3,
    "run_label_case": labels.RUN_CASE_AUTHORIZED,
}
_REFUSALS: Final = (
    report.ReportRefused,
    read_model.ReadModelRefused,
    labels.LabelRefused,
    citations.CitationRefused,
)
_LISTING_KEYS: Final[tuple[str, ...]] = (
    "store before",
    "store after",
    "retained before",
    "retained after",
)
_MODULE_FILE: Final[str | None] = getattr(hayes_verify, "__file__", None)
_SHADOWED: Final[str] = "hayes_verify is not the repository's src"
_NOT_DRIVE_LETTER: Final[str] = "output directory is not a plain drive-letter path"


def _tests_on_path() -> None:
    """Make the tests/ helpers importable, once, without disturbing an earlier entry."""
    tests = str(REPO_ROOT / "tests")
    if tests not in sys.path:
        sys.path.insert(0, tests)


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def build_inputs(
    *, store_root: Path, retained_child: Path, repository_root: Path, run_id: str
) -> dict:
    """The seven render inputs, read only and without any glob."""
    _tests_on_path()
    from demo5_report_support import store_records

    records = store_records(store_root, repository_root, run_id)
    inputs = dict(report.run_inputs(records))
    inputs["fixture_manifest"] = (repository_root / FIXTURE_MANIFEST_RELATIVE).read_bytes()
    inputs["retained_set"] = (
        (retained_child / "materialised" / "manifest.json").read_bytes(),
        (retained_child / "retained_index.json").read_bytes(),
    )
    record_path = repository_root / ".planning" / store.V67_CONSUMPTION_RECORD_NAME
    inputs["consumption"] = record_path.read_bytes()
    return inputs


def reverified_rows(inputs: dict) -> int:
    """The number of target-fetched cited records, from the inputs and never from the render."""
    package = inputs["package"]
    if package is None:
        return 0
    if json.loads(inputs["terminal"])["terminal_state"] != read_model.SEALED:
        return 0
    origins = labels.cited_record_origins(
        json.loads(package), json.loads(inputs["manifest"]), json.loads(inputs["fixture_manifest"])
    )
    return sum(1 for kinds in origins.values() for kind in kinds if kind == labels.ORIGIN_TARGET)


def _counts_text(counts: Sequence[int]) -> str:
    return "/".join(str(count) for count in counts)


def derived_figures(results: dict, rows_reverified: int) -> dict:
    """The eight pre-registered figures, derived from the read model's results."""
    rows = results["controls"]
    run = results["run"]
    origin_counts = [
        sum(1 for row in rows if row["evidence_origin"] == label)
        for label in report.ORIGIN_COUNT_ORDER
    ]
    category_counts = [
        sum(1 for row in rows if row["category"]["category"] == word)
        for word in semantics.load_table()["categories"]
    ]
    return {
        "terminal_state": run["terminal_state"],
        "controls": len(rows),
        "events": len(run["event_states"]),
        "known_limitations": len(run["known_limitations"]),
        "origin_counts": _counts_text(origin_counts),
        "category_counts": _counts_text(category_counts),
        "reverified_rows": rows_reverified,
        "run_label_case": run["run_label"]["case"],
    }


def figure_problems(derived: dict, expected: dict) -> list[str]:
    """The sorted keys whose values differ, never the values."""
    keys = set(derived) | set(expected)
    return sorted(key for key in keys if derived.get(key) != expected.get(key))


def membership_problems(text: str, results: dict) -> list[str]:
    """Each control not exactly once in its own category section and in no other."""
    _tests_on_path()
    from demo5_report_support import section

    rows = results["controls"]
    words = list(semantics.load_table()["categories"])
    lines = text.split("\n")
    bodies: dict[str, list[str]] = {}
    problems: list[str] = []
    for word in words:
        heading = "## " + report.category_heading(word)
        if heading not in lines:
            problems.append(f"no section for {word}")
            continue
        bodies[word] = section(text, heading)
    for row in rows:
        control_id = row["control_id"]
        prefix = "- **" + citations.render_claim_value(control_id) + "**"
        own = row["category"]["category"]
        for word, body in bodies.items():
            found = sum(1 for line in body if line.startswith(prefix))
            wanted = 1 if word == own else 0
            if found != wanted:
                problems.append(f"{control_id} in {word}: {found}")
    members = sum(1 for body in bodies.values() for line in body if line.startswith("- **"))
    if members != len(rows):
        problems.append(f"{members} member lines for {len(rows)} controls")
    return problems


def reverification_problems(text: str, *, expected_rows: int, set_supplied: bool) -> list[str]:
    """The re-verified and not-re-verified evidence rows against the expected split."""
    lines = text.split("\n")
    got_yes = sum(1 for line in lines if line.endswith("; " + report.REVERIFIED))
    got_no = sum(1 for line in lines if line.endswith("; " + report.NOT_REVERIFIED))
    want_yes, want_no = (expected_rows, 0) if set_supplied else (0, expected_rows)
    problems: list[str] = []
    if got_yes != want_yes:
        problems.append(f"re-verified {got_yes} for {want_yes}")
    if got_no != want_no:
        problems.append(f"not re-verified {got_no} for {want_no}")
    return problems


def _hits(problems: Sequence[str]) -> int:
    return len(problems)


def _error_entry(step: str, error: Exception) -> str:
    """The one form an exception is ever reported in: its step and its class name (D82-02)."""
    return step + ": " + type(error).__name__


def _guarded(call, *arguments, errors: list[str] | None = None, **keywords) -> int:
    """A detector's hit count; a detector that raises counts as one hit (D82-02).

    Only the detector's name and the exception's class name are kept, in `errors` when given.
    """
    try:
        return _hits(call(*arguments, **keywords))
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        if errors is not None:
            errors.append(_error_entry(call.__name__, error))
        return 1


def _count_expectations(results: dict) -> tuple[str, dict]:
    """The limitation sentence and the expected citation counts, from the results (CR82-WR-02)."""
    rows = results["controls"]
    words = list(semantics.load_table()["categories"])
    values = [len(rows)] + [
        sum(1 for row in rows if row["evidence_origin"] == label)
        for label in report.ORIGIN_COUNT_ORDER
    ]
    fragments = report.LIMIT_ORIGIN_COUNT_FRAGMENTS
    sentence = fragments[0] + "".join(
        str(value) + fragment for value, fragment in zip(values[:], fragments[1:], strict=True)
    )
    expected = {
        citations.derive_citation("category_count", word): sum(
            1 for row in rows if row["category"]["category"] == word
        )
        for word in words
    }
    for label, count in zip(report.ORIGIN_COUNT_ORDER, values[1:], strict=True):
        expected[citations.derive_citation("origin_count", label)] = count
    return sentence, expected


def check_counts(
    text: str,
    *,
    results: dict,
    rows_reverified: int,
    set_supplied: bool,
    store_roots: Sequence[Path],
    figures: dict | None,
    errors: list[str] | None = None,
) -> dict[str, int]:
    """One zero-hit count per name of CHECK_NAMES, each from an imported detector."""
    _tests_on_path()
    from demo5_report_support import claim_values, redaction_problems
    from test_demo5_report import (
        empty_section_problems,
        header_order_problems,
        limitation_problems,
        order_problems,
        section_problems,
        summary_count_problems,
    )
    from test_demo5_results_schema import percent_problems
    from test_demo5_semantics_table import banned_word_problems

    def _limitation_hits(text: str, sentence: str) -> list[str]:
        return limitation_problems(claim_values(text), sentence)

    words = list(semantics.load_table()["categories"])
    sentence, expected = _count_expectations(results)
    counts = {
        "redaction": _guarded(
            redaction_problems, text, store_roots=store_roots, errors=errors
        ),
        "percentage": _guarded(percent_problems, text, errors=errors),
        "banned word": _guarded(banned_word_problems, {"render": text}, errors=errors),
        "sections": _guarded(section_problems, text, errors=errors),
        "category order": _guarded(order_problems, text, words, errors=errors),
        "empty sections": _guarded(empty_section_problems, text, errors=errors),
        "header order": _guarded(header_order_problems, text, errors=errors),
        "limitations": _guarded(_limitation_hits, text, sentence, errors=errors),
        "summary counts": _guarded(summary_count_problems, text, expected, errors=errors),
        "membership": _guarded(membership_problems, text, results, errors=errors),
        "reverification lines": _guarded(
            reverification_problems,
            text,
            expected_rows=rows_reverified,
            set_supplied=set_supplied,
            errors=errors,
        ),
    }
    if figures is None:
        counts["figures"] = 1
    else:
        try:
            derived = derived_figures(results, rows_reverified)
            counts["figures"] = _hits(figure_problems(derived, figures))
        except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
            counts["figures"] = 1
            if errors is not None:
                errors.append(_error_entry("figures", error))
    return {name: counts[name] for name in CHECK_NAMES}


class RenderResult(NamedTuple):
    """One checked render: the text and its digest, or the refusal code, plus the counts."""

    text: str | None
    refusal: str | None
    sha256: str | None
    byte_size: int | None
    counts: dict[str, int]
    figures: dict | None
    errors: tuple[str, ...] = ()


def _refused(code: str) -> RenderResult:
    return RenderResult(None, code, None, None, {}, None)


def _errored(step: str, error: Exception) -> RenderResult:
    """A step that raised: one hit under `figures`, its step and class name only (D82-02)."""
    counts = {name: 1 if name == "figures" else 0 for name in CHECK_NAMES}
    return RenderResult(None, None, None, None, counts, None, (_error_entry(step, error),))


def render_checked(
    inputs: dict, *, store_roots: Sequence[Path], figures: dict | None, render_fn=None
) -> RenderResult:
    """Render twice, require byte equality, run every check; never writes or prints."""
    render = report.render_report if render_fn is None else render_fn
    errors: list[str] = []
    try:
        results = read_model.build_results(**inputs)
    except _REFUSALS as refused:
        return _refused(refused.code)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _errored("results", error)
    try:
        first = render(**inputs)
        second = render(**inputs)
    except _REFUSALS as refused:
        return _refused(refused.code)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _errored("render", error)
    if first != second:
        return _refused(NOT_IDENTICAL)
    try:
        encoded = first.encode("utf-8")
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _errored("render", error)
    try:
        rows_reverified = reverified_rows(inputs)
    except _REFUSALS as refused:
        return _refused(refused.code)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _errored("reverification", error)
    try:
        counts = check_counts(
            first,
            results=results,
            rows_reverified=rows_reverified,
            set_supplied=inputs["retained_set"] is not None,
            store_roots=store_roots,
            figures=figures,
            errors=errors,
        )
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _errored("checks", error)
    try:
        derived = derived_figures(results, rows_reverified)
    except _REFUSALS as refused:
        return _refused(refused.code)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _errored("figures", error)
    return RenderResult(
        first,
        None,
        _sha256(encoded),
        len(encoded),
        counts,
        derived,
        tuple(errors),
    )


def deliver(result: RenderResult, output_dir: Path, name: str) -> str:
    """The one write: only a clean result, only into an empty directory, as bytes.

    The bytes go to a temporary name in the output directory, are re-hashed there, and only
    then replace to the final name; the temporary name never outlives the call (D82-01).
    """
    not_clean = result.refusal is not None or result.text is None
    if not_clean or any(result.counts.values()) or result.errors:
        return "refused: not clean"
    output_dir.mkdir(parents=True, exist_ok=True)
    if any(output_dir.iterdir()):
        return "refused: output directory not empty"
    target = output_dir / name
    partial = output_dir / ("." + name + ".partial")
    try:
        partial.write_bytes(result.text.encode("utf-8"))
        if _sha256(partial.read_bytes()) != result.sha256:
            raise RuntimeError("written bytes differ")
        partial.replace(target)
    finally:
        partial.unlink(missing_ok=True)
    return "written"


def listing(root: Path) -> str:
    """Path-sorted `sha256  relpath` rows over every file under `root`, LF, trailing LF."""
    root = Path(root)
    rows = sorted(
        (path.relative_to(root).as_posix(), _sha256(path.read_bytes()))
        for path in root.rglob("*")
        if path.is_file()
    )
    return "".join(f"{digest}  {relative}\n" for relative, digest in rows)


def listing_digest(text: str) -> str:
    return _sha256(text.encode("utf-8"))


def shadow_problems(module_file: str | None, repository_root: Path) -> list[str]:
    """A hayes_verify that does not come from the repository's own src (T-1-28).

    The check reports a shadow found after import; it does not stop a shadowing package's code
    from having run. A module with no file (None) is reported before any path is built
    (CR78-IN-03).
    """
    if module_file is None:
        return [_SHADOWED]
    source = (Path(repository_root) / "src").resolve()
    if Path(module_file).resolve().is_relative_to(source):
        return []
    return [_SHADOWED]


def output_overlap_problems(output_dir: Path, roots: Sequence[Path]) -> list[str]:
    """One problem per input root the output directory equals or lies inside (D82-03).

    An output directory or any input root not spelled as a plain drive-letter path (a verbatim,
    device or UNC spelling), lexically or once resolved, is one fixed-phrase problem, since the
    overlap cannot be shown not to exist (CR82G-WR-01); each other problem names a root's
    position in `roots`. Neither ever names a path (CR82-CR-01, D82-02, D82-03).
    """
    spelled = Path(output_dir)
    target = spelled.resolve()
    resolved_roots = [Path(root).resolve() for root in roots]
    drives: list[str] = []
    for lexical, resolved in [(spelled, target)] + [
        (Path(root), done) for root, done in zip(roots, resolved_roots, strict=True)
    ]:
        if lexical.drive:
            drives.append(lexical.drive)
        drives.append(resolved.drive)
    not_plain = [
        drive
        for drive in drives
        if not (len(drive) == 2 and drive[0].isascii() and drive[0].isalpha() and drive[1] == ":")
    ]
    problems = [_NOT_DRIVE_LETTER] if not_plain else []
    return problems + [
        f"output directory overlaps input root {position}"
        for position, root in enumerate(resolved_roots)
        if target.is_relative_to(root)
    ]


def summary_lines(
    result: RenderResult, listings: dict[str, str], input_digests: dict[str, str]
) -> list[str]:
    """Every output line: a hash, a count, a code or a listing row; never render text."""
    lines: list[str] = []
    if result.refusal is not None:
        lines.append(f"refusal: {result.refusal}")
    else:
        lines.append(f"render_sha256: {result.sha256}")
        lines.append(f"render_bytes: {result.byte_size}")
    lines += [f"check {name}: {count}" for name, count in result.counts.items()]
    lines += [f"error {entry}" for entry in result.errors]
    if result.figures is not None:
        lines += [f"figure {key}: {value}" for key, value in result.figures.items()]
    lines += [f"{key}: {value}" for key, value in input_digests.items()]
    for key in _LISTING_KEYS:
        if key not in listings:
            continue
        text = listings[key]
        rows = text.splitlines()
        lines.append(f"listing {key}: {listing_digest(text)} files={len(rows)}")
        lines.append(f"--- {key} ---")
        lines += rows
    return lines


def _fail(stage: str, error: Exception, code: int) -> int:
    """Print a failed stage as its step and class name only (D82-02) and return its code."""
    print("error " + _error_entry(stage, error))
    return code


def main(
    argv: Sequence[str] | None = None,
    *,
    repository_root: Path = REPO_ROOT,
    store_root: Path = STORE_ROOT,
    retained_parent: Path = RETAINED_PARENT,
    retained_child_name: str = RETAINED_CHILD_NAME,
    run_id: str = RUN_ID,
    figures: dict | None = PRE_REGISTERED,
    module_file: str | None = _MODULE_FILE,
    render_fn=None,
    build_inputs_fn=None,
) -> int:
    """Check everything, then write (D82-01); the keywords default to the module values (D82-04).

    The shadow check is bound to this file's own repository root, never the injected one.
    A failure to resolve, list, build the inputs or parse the manifest returns 7, 8, 9 or 10
    before any render is written (D85-05); the output-directory probe counts as resolve (7).
    """
    parser = argparse.ArgumentParser(description="The Phase 78 one-render driver.")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR)
    arguments = parser.parse_args(argv)
    output_dir: Path = arguments.output_dir
    try:
        shadowed = shadow_problems(module_file, REPO_ROOT)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("resolve", error, 7)
    if shadowed:
        print("refusal: SHADOWED_PACKAGE")
        return 6
    try:
        occupied = output_dir.exists() and (not output_dir.is_dir() or any(output_dir.iterdir()))
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("resolve", error, 7)
    if occupied:
        print("refusal: OUTPUT_DIR_NOT_EMPTY")
        return 5
    roots = [store_root, retained_parent, repository_root]
    try:
        overlapping = output_overlap_problems(output_dir, roots)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("resolve", error, 7)
    if overlapping:
        print("refusal: OUTPUT_DIR_OVERLAPS_INPUT")
        return 5
    retained_child = retained_parent / retained_child_name
    try:
        listings = {
            "store before": listing(store_root),
            "retained before": listing(retained_parent),
        }
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("listing", error, 8)
    build = build_inputs if build_inputs_fn is None else build_inputs_fn
    try:
        inputs = build(
            store_root=store_root,
            retained_child=retained_child,
            repository_root=repository_root,
            run_id=run_id,
        )
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("build_inputs", error, 9)
    try:
        retained_set_sha256 = json.loads(inputs["manifest"])["retained_set_sha256"]
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("manifest", error, 10)
    result = render_checked(inputs, store_roots=roots, figures=figures, render_fn=render_fn)
    try:
        listings["store after"] = listing(store_root)
        listings["retained after"] = listing(retained_parent)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        return _fail("listing", error, 8)
    input_digests = {
        "consumption_sha256": _sha256(inputs["consumption"]),
        "fixture_manifest_sha256": _sha256(inputs["fixture_manifest"]),
        "retained_set_sha256": retained_set_sha256,
    }
    for line in summary_lines(result, listings, input_digests):
        print(line)
    if result.refusal is not None:
        return 2
    if any(result.counts.values()) or result.errors:
        return 3
    if listings["store before"] != listings["store after"]:
        return 4
    if listings["retained before"] != listings["retained after"]:
        return 4
    try:
        written = deliver(result, output_dir, OUTPUT_NAME)
    except Exception as error:  # noqa: BLE001 -- a hit, never a traceback (D82-02)
        print("error " + _error_entry("deliver", error))
        return 5
    if written != "written":
        return 5
    return 0


if __name__ == "__main__":
    sys.exit(main())
