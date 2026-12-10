"""The DEMO-5 Markdown report and its checker, over the Phase 76 read model (Phase 77).

D5RPT-01: `render_report` prints one run as Markdown: the run header, the executive summary, one
section per category, the control detail, and the limitations. D5TRACE-01: every printed value is
a claim that re-resolves; `claim_mismatches` is its checker. D5LIM-01: the limitations section
carries the developer's ruled wording verbatim; any change to those words goes back to the
developer.

Rulings implemented, with their verbatim selections (77-DISCUSSION-LOG.md, 77-CONTEXT.md):
- D77-01 "Store record (Recommended)": a printed store value cites a store-relative record and a
  JSON pointer, built by `demo5_citations.store_citation`; the cited path never holds a store root.
- D77-02 "Named derivation (Recommended)": a value held by no single record cites a named
  derivation, re-resolved by re-running `demo5_read_model.build_results` over the same bytes.
- D77-04 "Inline (Recommended)": demo0_report's inline claim form `**value** (source: `citation`)`.
- D77-05 "Full (Recommended)", D77-06 "Plain (Recommended)", D77-07 "All four (Recommended)",
  D77-08 "Phrase + reason (Recommended)", D77-09 "Yes, verbatim (Recommended)".
- D77-10 "Ruled table order (Recommended)", D77-11 "Always present (Recommended)", D77-12 "Own
  section (Recommended)", D77-13 "Separate section (Recommended)", D77-14 "Render, state up top
  (Recommended)".
- R77-P1 "Read-model fields (Recommended)": the support dimension is the control's category, its
  condition codes and `unresolved_condition`; the applicability dimension is
  `applicability_source`, `authority_gap_reason` and `input_problem`; each is cited, and the
  renderer takes no input beyond the read model's.

Recorded agent picks (not rulings), 77-PLANNING-RULINGS.md: AP77-01, a null fixture statement on
a run that did not seal is cited `derive:fixture_statement`; AP77-02, the summary lists all seven
category counts read from the semantics table; AP77-03, the D77-07 sentence renders unchanged with
zero counts on a BLOCKED or FAILED run.

Agent picks of this plan (each an agent pick (not a ruling)):
- Layout and structural strings (agent pick (not a ruling)): the headings and structural lines
  below; a category heading is the table word with its first letter upper-cased, read from data.
  `EMPTY_CATEGORY` is D77-11's ruled line. No structural text holds a digit.
- Derivation names (agent pick (not a ruling)): the names of `DERIVATION_NAMES`.
- The D77-07 sentence held as six literal fragments around N, a, b, c, d (agent pick (not a
  ruling)), so the ruled words are never re-typed with values in them.
- Filling the reason-code slot (agent pick (not a ruling)): the run state display with the
  terminal's reason code, a not-evaluated control's display with its accounting reason code; a
  display still holding a slot is refused REPORT_DISPLAY_UNFILLED.
- In-code refusal (agent pick (not a ruling)): a claim value whose rendering holds a backtick or a
  double asterisk could forge or split a claim, so it is refused REPORT_VALUE_UNSAFE.
- The checker (agent pick (not a ruling)) catches every exception per claim and reports only its
  offset, the exception type and its code, never the message or the cited text.
- Index by id (agent pick (not a ruling)): package and accounting pointers index by control id,
  never by manifest position.

D5TRACE-02 (Phase 77, plan 77-03): each evaluated control's detail lists every cited evidence
record, in the package's cited order, with its `evidence_record_id` and `content_sha256` (store
claims), its own record origin (`derive:record_origin/<control>/<m>`, from
`demo5_labels.cited_record_origins`, never re-derived here) and its source class
(`derive:source_class/<evidence id>`, from the bound fixture manifest's `evidence_source_class`).

D77-03, selected "Refuse + state (Recommended)": "Mismatch refuses the render; passing records show
're-verified against the retained set'; without the set 'not re-verified: retained set not
supplied'". When the retained set is supplied, each target-fetched record's cited digest must be
the sha256 of the materialised record's `content_text` (UTF-8, `demo5_labels.content_digest`,
the one formula: CR77-IN-02, D81-08), or the render is refused REPORT_RETAINED_DIGEST_DIFFERS.
The two states are `REVERIFIED` and `NOT_REVERIFIED`, verbatim; any change goes back to the
developer.

Agent picks of plan 77-03 (each an agent pick (not a ruling)):
- Re-verification covers only records whose own origin is target-fetched, as D77-03 words it.
- A target-fetched record missing from the materialised manifest is refused with the same code.
- Re-verification runs before any text is built, so a refused render yields no partial text.
- The evidence row form and `NO_EVIDENCE_CITED` for a control that was not evaluated.

CR77-IN-03, D81-03 (Phase 81): `render_report` re-raises a citation refusal as `ReportRefused`
carrying the citation refusal's own code, so a caller sees one refusal class for a citation.

It reads its arguments and, through demo5_read_model and demo5_semantics, the results schema and
the semantics table. It reads no clock, no environment and no network, and it writes nothing.
"""

from __future__ import annotations

import json
from collections.abc import Mapping, Sequence
from typing import Final

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_semantics as semantics

# ---------------------------------------------------------------------------------------------
# A. Codes, structural strings and the ruled limitation texts.
# ---------------------------------------------------------------------------------------------

REPORT_VALUE_UNSAFE: Final[str] = "REPORT_VALUE_UNSAFE"
REPORT_DISPLAY_UNFILLED: Final[str] = "REPORT_DISPLAY_UNFILLED"
REPORT_DERIVATION_UNKNOWN: Final[str] = "REPORT_DERIVATION_UNKNOWN"
REPORT_RECORDS_NOT_ONE_RUN: Final[str] = "REPORT_RECORDS_NOT_ONE_RUN"
REPORT_RETAINED_DIGEST_DIFFERS: Final[str] = "REPORT_RETAINED_DIGEST_DIFFERS"

REASON_CODE_SLOT: Final[str] = "<reason_code>"

TITLE: Final[str] = "# Run report"
HEADING_RUN: Final[str] = "## Run"
HEADING_SUMMARY: Final[str] = "## Executive summary"
HEADING_DETAIL: Final[str] = "## Control detail"
HEADING_LIMITATIONS: Final[str] = "## Limitations"
HEADING_RECORD_TEXT: Final[str] = "### From the run record"
EMPTY_CATEGORY: Final[str] = "No controls in this category."
NOT_EVALUATED_OUTPUT: Final[str] = "No evaluator output: this control was not evaluated."
NO_ORIGIN_NOT_EVALUATED: Final[str] = "no evidence origin: not evaluated"
NO_EVIDENCE_CITED: Final[str] = "No evidence record is cited."
# The two re-verification states, verbatim (D77-03); any change goes back to the developer.
REVERIFIED: Final[str] = "re-verified against the retained set"
NOT_REVERIFIED: Final[str] = "not re-verified: retained set not supplied"

DERIVATION_NAMES: Final[frozenset[str]] = frozenset(
    {
        "control_count",
        "category_count",
        "origin_count",
        "category",
        "outcome_display",
        "origin",
        "origin_display",
        "accounting_display",
        "run_label",
        "run_state_display",
        "placeholder_controls",
        "fixture_statement",
        "record_origin",
        "source_class",
    }
)
ORIGIN_COUNT_ORDER: Final[tuple[str, ...]] = (
    labels.ORIGIN_SYNTHETIC,
    labels.ORIGIN_TARGET,
    labels.ORIGIN_MIXED,
    labels.ORIGIN_PLACEHOLDER,
)

# The ruled limitation texts, verbatim (77-DISCUSSION-LOG.md, D77-05..D77-08); any change goes
# back to the developer.
LIMIT_NOT_PROMOTED: Final[str] = (
    "This report is not promoted evidence. Its run package stays outside this repository, "
    "and nothing it states has been entered as evidence of record."
)
LIMIT_KEYLESS_CHAIN: Final[str] = (
    "The run's event chain is tamper-evident, not tamper-proof: it carries no key, "
    "so anyone who controls the run files can recompute every digest."
)
LIMIT_ORIGIN_COUNT_FRAGMENTS: Final[tuple[str, ...]] = (
    "Of ",
    " controls, ",
    " rest only on synthetic fixture evidence, ",
    " on evidence fetched from the target, ",
    " on mixed evidence, and ",
    " are supplied placeholders.",
)
LIMIT_ARTIFACT_PRESENCE: Final[str] = (
    "Artifact presence is not operating effectiveness: a PASS here means the cited artifact "
    "matched its criterion, not that the control operates."
)

_MANIFEST: Final[str] = "manifest.json"
_PACKAGE: Final[str] = "package.json"
_TERMINAL: Final[str] = "terminal.json"
_EVENTS_PREFIX: Final[str] = "events/"


class ReportRefused(ValueError):
    """A refused render or check. `code` names the rule; the detail never holds a path or value."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code


# ---------------------------------------------------------------------------------------------
# B. Displays, the derivation registry and the records map.
# ---------------------------------------------------------------------------------------------


def category_heading(word: str) -> str:
    """The section title of a table category: its first letter upper-cased."""
    return word[:1].upper() + word[1:]


def _filled_display(display: str | None, reason_code: object) -> str | None:
    """A ruled display with its reason-code slot filled; refused while a slot remains."""
    if display is None:
        return None
    filled = display
    if REASON_CODE_SLOT in filled:
        if not isinstance(reason_code, str):
            raise ReportRefused(REPORT_DISPLAY_UNFILLED, "the display slot has no reason code")
        filled = filled.replace(REASON_CODE_SLOT, reason_code)
    if "<" in filled:
        raise ReportRefused(REPORT_DISPLAY_UNFILLED, "the display still holds a slot")
    return filled


def _registry(results: dict) -> dict[str, object]:
    """Every named derivation's value, from the read model's output only (D77-02)."""
    derive = citations.derive_citation
    rows = results["controls"]
    run = results["run"]
    registry: dict[str, object] = {derive("control_count"): len(rows)}
    for word in semantics.load_table()["categories"]:
        registry[derive("category_count", word)] = sum(
            1 for row in rows if row["category"]["category"] == word
        )
    for label in ORIGIN_COUNT_ORDER:
        registry[derive("origin_count", label)] = sum(
            1 for row in rows if row["evidence_origin"] == label
        )
    for row in rows:
        control_id = row["control_id"]
        registry[derive("category", control_id)] = row["category"]["category"]
        if row["accounting_state"] == read_model.EVALUATED:
            registry[derive("outcome_display", control_id)] = row["outcome_display"]
            registry[derive("origin", control_id)] = row["evidence_origin"]
            registry[derive("origin_display", control_id)] = row["origin_display"]
        else:
            registry[derive("accounting_display", control_id)] = _filled_display(
                row["category"]["display"], row["accounting_reason_code"]
            )
    registry[derive("run_label")] = run["run_label"]["text"]
    registry[derive("run_state_display")] = _filled_display(
        run["run_state"]["display"], run["reason_code"]
    )
    registry[derive("placeholder_controls")] = run["placeholder_controls"]
    registry[derive("fixture_statement")] = run["fixture_statement"]
    return registry


def _derivations(
    *,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes,
    events: Sequence[tuple[str, bytes]],
    fixture_manifest: bytes,
    retained_set: tuple[bytes, bytes] | None,
    consumption: bytes | None,
) -> tuple[dict, dict, dict[str, tuple[str, ...]]]:
    """The read model's results, the registry built from them, and each cited record's origin.

    The per-record origins come from `demo5_labels.cited_record_origins`, never re-derived here;
    they are empty when the run did not seal.
    """
    results = read_model.build_results(
        package=package,
        manifest=manifest,
        terminal=terminal,
        events=events,
        fixture_manifest=fixture_manifest,
        retained_set=retained_set,
        consumption=consumption,
    )
    registry = _registry(results)
    record_origins: dict[str, tuple[str, ...]] = {}
    if package is not None and json.loads(terminal)["terminal_state"] == read_model.SEALED:
        derive = citations.derive_citation
        fixture_dict = json.loads(fixture_manifest)
        record_origins = labels.cited_record_origins(
            json.loads(package), json.loads(manifest), fixture_dict
        )
        for control_id, origins in record_origins.items():
            for m, origin in enumerate(origins):
                registry[derive("record_origin", control_id, str(m))] = origin
        for entry in [*fixture_dict["records"], *fixture_dict["supplied"]]:
            registry[derive("source_class", entry["evidence_record_id"])] = entry[
                "evidence_source_class"
            ]
    return results, registry, record_origins


def _retained_digest_matches(record: dict | None, cited_sha256: str) -> bool:
    """D77-03: True exactly when the cited digest is the retained record's content digest."""
    return record is not None and labels.content_digest(record) == cited_sha256


def _reverify(
    package: bytes | None,
    retained_set: tuple[bytes, bytes] | None,
    record_origins: dict[str, tuple[str, ...]],
) -> None:
    """D77-03: each target-fetched record's cited digest against the retained set, or refuse."""
    if retained_set is None or package is None or not record_origins:
        return
    materialised = json.loads(retained_set[0])
    by_id = {record["evidence_record_id"]: record for record in materialised["records"]}
    controls = {control["control_id"]: control for control in json.loads(package)["controls"]}
    for control_id, origins in record_origins.items():
        cited = controls[control_id]["cited_records"]
        for entry, origin in zip(cited, origins, strict=True):
            if origin != labels.ORIGIN_TARGET:
                continue
            record_id = entry["evidence_record_id"]
            record = by_id.get(record_id)
            if record is None:
                raise ReportRefused(
                    REPORT_RETAINED_DIGEST_DIFFERS, f"record {record_id} is not in the retained set"
                )
            # Called by its module-global name at call time, so an in-memory disarm reaches it.
            if not _retained_digest_matches(record, entry["content_sha256"]):
                raise ReportRefused(
                    REPORT_RETAINED_DIGEST_DIFFERS,
                    f"record {record_id} does not match the retained set",
                )


def _record_path(run_id: str, file_name: str) -> str:
    return citations.store_citation(run_id, file_name).split("#", 1)[0]


def _run_records(
    run_id: str,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes,
    events: Sequence[tuple[str, bytes]],
) -> dict[str, bytes]:
    """The store-relative records map of one run, as `store_citation` names its paths."""
    records = {
        _record_path(run_id, _MANIFEST): manifest,
        _record_path(run_id, _TERMINAL): terminal,
    }
    if package is not None:
        records[_record_path(run_id, _PACKAGE)] = package
    for name, data in sorted(events):
        records[_record_path(run_id, _EVENTS_PREFIX + name)] = data
    return records


# ---------------------------------------------------------------------------------------------
# C. Claims.
# ---------------------------------------------------------------------------------------------


def _value_safe(rendered: str) -> bool:
    """False when a rendered value could forge or split a claim: a backtick or a double star."""
    return "`" not in rendered and "**" not in rendered


def _claim(value: object, citation: str) -> str:
    """The inline claim of `value`, refused when its rendering could forge a claim."""
    rendered = citations.render_claim_value(value)
    # Called by its module-global name at call time, so an in-memory disarm reaches it.
    if not _value_safe(rendered):
        kind = "derive" if citation.startswith(citations.DERIVE_PREFIX) else "store"
        raise ReportRefused(REPORT_VALUE_UNSAFE, f"a {kind} claim value could forge a claim")
    return citations.render_claim(value, citation)


# ---------------------------------------------------------------------------------------------
# D. The renderer.
# ---------------------------------------------------------------------------------------------


def render_report(
    *,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes,
    events: Sequence[tuple[str, bytes]],
    fixture_manifest: bytes,
    retained_set: tuple[bytes, bytes] | None = None,
    consumption: bytes | None = None,
) -> str:
    """The Markdown report of one run; every printed value a self-resolving claim (D5RPT-01).

    A citation refusal is re-raised as ReportRefused with the citation refusal's own code
    (CR77-IN-03, D81-03)."""
    try:
        return _render_report(
            package=package,
            manifest=manifest,
            terminal=terminal,
            events=events,
            fixture_manifest=fixture_manifest,
            retained_set=retained_set,
            consumption=consumption,
        )
    except citations.CitationRefused as exc:
        raise ReportRefused(exc.code, "a citation was refused") from exc


def _render_report(
    *,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes,
    events: Sequence[tuple[str, bytes]],
    fixture_manifest: bytes,
    retained_set: tuple[bytes, bytes] | None = None,
    consumption: bytes | None = None,
) -> str:
    """The body of `render_report`; it may raise `demo5_citations.CitationRefused`."""
    # 1. The read model and the registry; its refusals propagate.
    results, registry, record_origins = _derivations(
        package=package,
        manifest=manifest,
        terminal=terminal,
        events=events,
        fixture_manifest=fixture_manifest,
        retained_set=retained_set,
        consumption=consumption,
    )
    # 1b. D77-03: re-verify before any text is built, so a refusal leaves no partial text.
    _reverify(package, retained_set, record_origins)

    # 2. The records map and the id-keyed indexes (never manifest positions for k and j).
    manifest_dict = json.loads(manifest)
    terminal_dict = json.loads(terminal)
    package_dict = None if package is None else json.loads(package)
    run_id = manifest_dict["run_id"]
    records = _run_records(run_id, package, manifest, terminal, events)
    i_of = {control_id: i for i, control_id in enumerate(manifest_dict["control_ids"])}
    j_of = {
        row["control_id"]: j for j, row in enumerate(terminal_dict["control_accounting"])
    }
    k_of = (
        {}
        if package_dict is None
        else {control["control_id"]: k for k, control in enumerate(package_dict["controls"])}
    )

    def store(file_name: str, *segments: str | int) -> str:
        citation = citations.store_citation(run_id, file_name, *segments)
        return _claim(citations.resolve_store_citation(citation, records), citation)

    def derived(name: str, *args: str) -> str:
        citation = citations.derive_citation(name, *args)
        if citation not in registry:
            raise ReportRefused(REPORT_DERIVATION_UNKNOWN, "a derivation is not in the registry")
        return _claim(registry[citation], citation)

    def output(control_id: str, *segments: str) -> str:
        return store(_PACKAGE, "controls", k_of[control_id], "evaluator_output", *segments)

    def result(control_id: str, *segments: str) -> str:
        return output(control_id, "control_result", *segments)

    def accounting(control_id: str, field: str) -> str:
        return store(_TERMINAL, "control_accounting", j_of[control_id], field)

    def id_claim(control_id: str) -> str:
        return store(_MANIFEST, "control_ids", i_of[control_id])

    def evidence_rows(control_id: str) -> list[str]:
        """D5TRACE-02: each cited record's id, digest, own origin and source class (D77-03)."""
        k = k_of[control_id]
        cited = package_dict["controls"][k]["cited_records"]

        def field(m: int, name: str) -> str:
            return store(_PACKAGE, "controls", k, "cited_records", m, name)

        rows = ["- Evidence:"]
        for m, (entry, origin) in enumerate(zip(cited, record_origins[control_id], strict=True)):
            row = (
                f"  - Record {field(m, 'evidence_record_id')}"
                f"; content digest {field(m, 'content_sha256')}"
                f"; origin {derived('record_origin', control_id, str(m))}"
                f"; source class {derived('source_class', entry['evidence_record_id'])}"
            )
            if origin == labels.ORIGIN_TARGET:
                row += "; " + (REVERIFIED if retained_set is not None else NOT_REVERIFIED)
            rows.append(row)
        return rows

    rows = results["controls"]
    categories = semantics.load_table()["categories"]
    lines: list[str] = [TITLE, ""]

    # 3a. The run header (D77-14): state, reason code and stopped_at before the summary.
    lines += [HEADING_RUN, ""]
    lines += [
        f"- Run id: {store(_MANIFEST, 'run_id')}",
        f"- Target repository: {store(_MANIFEST, 'target_repository')}",
        f"- Commit: {store(_MANIFEST, 'commit_sha')}",
        f"- Run label: {derived('run_label')}",
        f"- Terminal state: {store(_TERMINAL, 'terminal_state')}",
        f"- Reason code: {store(_TERMINAL, 'reason_code')}",
        f"- Stopped at: {store(_TERMINAL, 'stopped_at')}",
        f"- Cause code: {store(_TERMINAL, 'cause_code')}",
        f"- Run state: {derived('run_state_display')}",
        f"- Manifest digest: {store(_TERMINAL, 'manifest_sha256')}",
        f"- Package digest: {store(_TERMINAL, 'package_sha256')}",
        f"- Retained set digest: {store(_MANIFEST, 'retained_set_sha256')}",
        f"- Synthetic controls: {store(_TERMINAL, 'synthetic_controls_label')}",
        f"- Placeholder controls: {derived('placeholder_controls')}",
        "- Events:",
    ]
    for name, _ in sorted(events):
        lines.append(
            f"  - Event entered state: {store(_EVENTS_PREFIX + name, 'entered_state')}"
        )
    lines.append("")

    # 3b. The executive summary (D77-11, AP77-02): every category and every origin, zeros too.
    lines += [HEADING_SUMMARY, "", "Controls by category:", ""]
    lines += [f"- {word}: {derived('category_count', word)}" for word in categories]
    lines += ["", "Controls by evidence origin:", ""]
    lines += [f"- {label}: {derived('origin_count', label)}" for label in ORIGIN_COUNT_ORDER]
    lines.append("")

    # 3c. One section per table category, in table order (D77-10, D77-11, D77-12).
    for word in categories:
        lines += ["## " + category_heading(word), ""]
        members = [row for row in rows if row["category"]["category"] == word]
        if not members:
            lines.append(EMPTY_CATEGORY)
        for row in members:
            control_id = row["control_id"]
            if row["accounting_state"] == read_model.EVALUATED:
                lines.append(
                    f"- {id_claim(control_id)}: {derived('outcome_display', control_id)}; "
                    f"evidence origin {derived('origin', control_id)}"
                )
            else:
                lines.append(
                    f"- {id_claim(control_id)}: {derived('accounting_display', control_id)}; "
                    + NO_ORIGIN_NOT_EVALUATED
                )
        lines.append("")

    # 3d. Control detail, in manifest order (D77-13, R77-P1).
    lines += [HEADING_DETAIL, ""]
    for row in rows:
        control_id = row["control_id"]
        lines += [f"### Control {id_claim(control_id)}", ""]
        if row["accounting_state"] == read_model.EVALUATED:
            lines += [
                f"- Outcome: {result(control_id, 'outcome')}",
                f"- Outcome display: {derived('outcome_display', control_id)}",
                (
                    f"- Evidence origin: {derived('origin', control_id)}; "
                    f"{derived('origin_display', control_id)}"
                ),
                f"- Accounting state: {accounting(control_id, 'accounting_state')}",
                "- Support dimension:",
                f"  - Category: {derived('category', control_id)}",
                "  - Condition codes: "
                + result(control_id, "rationale", "condition_codes"),
                f"  - Unresolved condition: {output(control_id, 'unresolved_condition')}",
                "- Applicability dimension:",
                f"  - Applicability source: {output(control_id, 'applicability_source')}",
                f"  - Authority gap reason: {result(control_id, 'authority_gap_reason')}",
                f"  - Input problem: {output(control_id, 'input_problem')}",
            ]
            lines += evidence_rows(control_id)
        else:
            lines += [
                f"- Outcome: {accounting(control_id, 'outcome')}",
                f"- Display: {derived('accounting_display', control_id)}",
                f"- Accounting state: {accounting(control_id, 'accounting_state')}",
                "- Support dimension:",
                f"  - Category: {derived('category', control_id)}",
                "  - Unresolved condition: "
                + accounting(control_id, "unresolved_condition"),
                "  - " + NOT_EVALUATED_OUTPUT,
                "- Applicability dimension:",
                "  - " + NOT_EVALUATED_OUTPUT,
                "- Evidence: " + NO_EVIDENCE_CITED,
            ]
        lines.append("")

    # 3e. Limitations (D77-05..D77-09, AP77-01, AP77-03).
    counts = [derived("control_count")]
    counts += [derived("origin_count", label) for label in ORIGIN_COUNT_ORDER]
    fragments = LIMIT_ORIGIN_COUNT_FRAGMENTS
    sentence = fragments[0] + "".join(
        count + fragment for count, fragment in zip(counts, fragments[1:], strict=True)
    )
    lines += [HEADING_LIMITATIONS, ""]
    lines += [LIMIT_NOT_PROMOTED, "", LIMIT_KEYLESS_CHAIN, "", sentence, ""]
    lines += [LIMIT_ARTIFACT_PRESENCE, ""]
    lines += [HEADING_RECORD_TEXT, ""]
    if terminal_dict["terminal_state"] == read_model.SEALED and package is not None:
        lines.append(f"- Fixture statement: {store(_PACKAGE, 'fixture_statement')}")
    else:
        lines.append(f"- Fixture statement: {derived('fixture_statement')}")
    for n in range(len(terminal_dict["known_limitations"])):
        lines.append(f"- Known limitation: {store(_TERMINAL, 'known_limitations', n)}")

    # 4. The text.
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------------------------
# E. The checker (D5TRACE-01).
# ---------------------------------------------------------------------------------------------


def run_inputs(records: Mapping[str, bytes]) -> dict:
    """`build_results`' run inputs from a store-relative records map of exactly one run."""
    run_ids = {key.split("/")[1] for key in records if key.startswith("runs/")}
    if len(run_ids) != 1 or any(not key.startswith("runs/") for key in records):
        raise ReportRefused(REPORT_RECORDS_NOT_ONE_RUN, "the records are not one run's")
    (run_id,) = run_ids
    try:
        prefix = _record_path(run_id, _MANIFEST)[: -len(_MANIFEST)]
    except citations.CitationRefused as exc:
        raise ReportRefused(REPORT_RECORDS_NOT_ONE_RUN, "the run id is not well formed") from exc
    events_prefix = prefix + _EVENTS_PREFIX
    events = sorted(
        (key[len(events_prefix) :], data)
        for key, data in records.items()
        if key.startswith(events_prefix)
    )
    return {
        "package": records.get(prefix + _PACKAGE),
        "manifest": records[prefix + _MANIFEST],
        "terminal": records[prefix + _TERMINAL],
        "events": events,
    }


def claim_mismatches(
    text: str,
    *,
    records: Mapping[str, bytes],
    fixture_manifest: bytes,
    retained_set: tuple[bytes, bytes] | None = None,
    consumption: bytes | None = None,
) -> list[str]:
    """Every claim of `text` that does not re-resolve, one line each; [] when all do."""
    state: dict[str, object] = {}

    def registry() -> dict:
        if "registry" not in state and "error" not in state:
            try:
                state["registry"] = _derivations(
                    **run_inputs(records),
                    fixture_manifest=fixture_manifest,
                    retained_set=retained_set,
                    consumption=consumption,
                )[1]  # the registry; the results and the record origins are not needed here
            except Exception as exc:  # noqa: BLE001 - reported per derive claim, never echoed
                state["error"] = exc
        if "error" in state:
            raise state["error"]  # type: ignore[misc]
        return state["registry"]  # type: ignore[return-value]

    problems: list[str] = []
    for claim in citations.extract_claims(text):
        offset, citation, printed = claim["offset"], claim["citation"], claim["printed"]
        try:
            if citation.startswith(citations.DERIVE_PREFIX):
                name, _ = citations.parse_derivation(citation)
                known = registry()
                if name not in DERIVATION_NAMES or citation not in known:
                    raise ReportRefused(
                        REPORT_DERIVATION_UNKNOWN, "the derivation is not in the registry"
                    )
                value = known[citation]
            else:
                value = citations.resolve_store_citation(citation, records)
            rendered = citations.render_claim_value(value)
        except Exception as exc:  # noqa: BLE001 - every refusal is a reported mismatch
            problems.append(f"{offset}: refused: {type(exc).__name__} {getattr(exc, 'code', '')}")
            continue
        if rendered != printed:
            problems.append(f"{offset}: {citation}: printed {printed} resolved {rendered}")
    return problems
