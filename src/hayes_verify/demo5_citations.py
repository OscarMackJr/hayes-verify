"""The citation mechanism of the DEMO-5 Markdown report (Phase 77).

D5TRACE-01: every printed value re-resolves through its citation. This module is the resolver
half: it builds and parses citations and resolves a store citation against a records map the
caller built, `{store-relative path: bytes}`. The report renderer and checker stand on it.

D77-04: the inline claim form `**value** (source: `citation`)` is demo0_report's.
`CLAIM_PATTERN_TEXT`, `render_claim_value`, `render_claim` and `extract_claims` are copied from
demo0_report with the same behaviour, because importing demo0_report brings `subprocess` into
this module's closure. A test pins the copy to the original. R77-E1 (developer ruling, "Pattern
as text (Recommended)"): the pattern is held as plain text, never as a compiled object.

D77-01: a store citation is `runs/<run_id>/<file>#<pointer>`, built only by `store_citation` from
a run id matching `RUN_ID_PATTERN` and a fixed file name, so it never carries a store root. A
store citation resolves only as a key of the caller's records map; a path that is not one of the
run's records is refused, whatever its shape.

D77-02: a value held by no single record cites a named derivation, `derive:<name>` or
`derive:<name>/<arg>/...`, parsed by `parse_derivation`.

Agent picks (not rulings):
- Citation grammar (agent pick (not a ruling)): file one of `RUN_FILES` or an event record
  matching `EVENT_FILE_PATTERN`; run id `RUN_ID_PATTERN`; pointer RFC 6901. Derivation name
  `DERIVATION_NAME_PATTERN`; each argument non-empty and free of backtick, `#`, `**` and `/`.
- Pointer strictness (agent pick (not a ruling)): `""` is the whole document; `"/"` is the key
  `""` (RFC 6901, unlike demo0_report's whole-document reading of `"/"`); a list index must match
  `0|[1-9][0-9]*` and be in range, so `01`, `-1` and ` 1` are refused.
- Refusal codes (agent pick (not a ruling)): `CITATION_FORM_INVALID`,
  `CITATION_NOT_IN_RUN_RECORDS`, `CITATION_POINTER_INVALID`, `CITATION_RECORD_UNREADABLE`, raised
  as `CitationRefused` with `.code`; no message echoes a path, a cited text or a value.
- An empty path half (`#/run_id`) is refused `CITATION_NOT_IN_RUN_RECORDS` (agent pick (not a
  ruling)): no record has the empty name.

It reads only its arguments: no file, no clock, no environment, no network, and it writes nothing.
"""

from __future__ import annotations

import json
import re
from collections.abc import Mapping
from typing import Final

# ---------------------------------------------------------------------------------------------
# A. The claim form (D77-04), copied from demo0_report with the same behaviour.
# ---------------------------------------------------------------------------------------------

CLAIM_PATTERN_TEXT: Final[str] = r"\*\*(.+?)\*\* \(source: `([^`]+)`\)"


def render_claim_value(value: object) -> str:
    """The one canonical claim-value render: compact, sorted-key JSON."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))


def render_claim(value: object, citation: str) -> str:
    """`**<rendered value>** (source: `<citation>`)`."""
    return f"**{render_claim_value(value)}** (source: `{citation}`)"


def extract_claims(text: str) -> tuple[dict, ...]:
    """Every claim in `text`, in document order, as `{"printed", "citation", "offset"}` dicts."""
    return tuple(
        {"printed": match.group(1), "citation": match.group(2), "offset": match.start()}
        for match in re.finditer(CLAIM_PATTERN_TEXT, text)
    )


# ---------------------------------------------------------------------------------------------
# B. Grammar constants and refusal codes.
# ---------------------------------------------------------------------------------------------

DERIVE_PREFIX: Final[str] = "derive:"
RUN_ID_PATTERN: Final[str] = "SVC-[0-9a-f]{64}"
EVENT_FILE_PATTERN: Final[str] = r"events/[0-9]{4}-[A-Z_]+\.json"
DERIVATION_NAME_PATTERN: Final[str] = r"[a-z][a-z_]*"
_ARRAY_INDEX_PATTERN: Final[str] = r"0|[1-9][0-9]*"
RUN_FILES: Final[tuple[str, ...]] = ("manifest.json", "package.json", "terminal.json")

CITATION_FORM_INVALID: Final[str] = "CITATION_FORM_INVALID"
CITATION_NOT_IN_RUN_RECORDS: Final[str] = "CITATION_NOT_IN_RUN_RECORDS"
CITATION_POINTER_INVALID: Final[str] = "CITATION_POINTER_INVALID"
CITATION_RECORD_UNREADABLE: Final[str] = "CITATION_RECORD_UNREADABLE"

_FORBIDDEN_ARGUMENT_PARTS: Final[tuple[str, ...]] = ("`", "#", "**", "/")


class CitationRefused(ValueError):
    """A refused citation. `code` names the rule; the message never carries a path or value."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code


# ---------------------------------------------------------------------------------------------
# C. Building and parsing citations (D77-01, D77-02).
# ---------------------------------------------------------------------------------------------


def escape_pointer_segment(segment: str) -> str:
    """RFC 6901 encode: `~` before `/`, the inverse order of decoding."""
    return segment.replace("~", "~0").replace("/", "~1")


def store_citation(run_id: str, file_name: str, *segments: str | int) -> str:
    """`runs/<run_id>/<file_name>#<pointer>` from a run id and a fixed file name (D77-01)."""
    if not isinstance(run_id, str) or re.fullmatch(RUN_ID_PATTERN, run_id) is None:
        raise CitationRefused(CITATION_FORM_INVALID, "the run id is not a run-service run id")
    known_file = isinstance(file_name, str) and (
        file_name in RUN_FILES or re.fullmatch(EVENT_FILE_PATTERN, file_name) is not None
    )
    if not known_file:
        raise CitationRefused(CITATION_FORM_INVALID, "the file is not one of a run's records")
    pointer = "".join("/" + escape_pointer_segment(str(segment)) for segment in segments)
    citation = f"runs/{run_id}/{file_name}#" + pointer
    if "`" in citation or "**" in citation:
        raise CitationRefused(CITATION_FORM_INVALID, "the citation would break the claim form")
    return citation


def parse_derivation(citation: str) -> tuple[str, tuple[str, ...]]:
    """`derive:<name>[/<arg>...]` -> `(name, args)`, refused unless well formed (D77-02)."""
    if not isinstance(citation, str) or not citation.startswith(DERIVE_PREFIX):
        raise CitationRefused(CITATION_FORM_INVALID, "a derivation citation needs its prefix")
    body = citation[len(DERIVE_PREFIX) :]
    if any(part in body for part in ("`", "#", "**")):
        raise CitationRefused(CITATION_FORM_INVALID, "a derivation citation has a banned part")
    name, *args = body.split("/")
    if re.fullmatch(DERIVATION_NAME_PATTERN, name) is None:
        raise CitationRefused(CITATION_FORM_INVALID, "the derivation name is not well formed")
    if any(arg == "" for arg in args):
        raise CitationRefused(CITATION_FORM_INVALID, "a derivation argument is empty")
    return name, tuple(args)


def derive_citation(name: str, *args: str) -> str:
    """`derive:<name>` or `derive:<name>/<arg>/...`, validated by parsing it back (D77-02)."""
    for arg in args:
        if not isinstance(arg, str) or any(part in arg for part in _FORBIDDEN_ARGUMENT_PARTS):
            raise CitationRefused(CITATION_FORM_INVALID, "a derivation argument has a banned part")
    citation = DERIVE_PREFIX + "/".join((name, *args))
    parse_derivation(citation)
    return citation


# ---------------------------------------------------------------------------------------------
# D. RFC 6901 pointer walk and closed-set resolution (D5TRACE-01).
# ---------------------------------------------------------------------------------------------


def walk_pointer(document: object, pointer: str) -> object:
    """The node `pointer` names in `document`, strictly per RFC 6901."""
    if pointer == "":
        return document
    if not pointer.startswith("/"):
        raise CitationRefused(CITATION_POINTER_INVALID, "a pointer must start with a slash")
    node = document
    for raw_segment in pointer.split("/")[1:]:
        segment = raw_segment.replace("~1", "/").replace("~0", "~")
        if isinstance(node, list):
            if re.fullmatch(_ARRAY_INDEX_PATTERN, segment) is None:
                raise CitationRefused(CITATION_POINTER_INVALID, "a list index is not well formed")
            index = int(segment)
            if index >= len(node):
                raise CitationRefused(CITATION_POINTER_INVALID, "a list index is out of range")
            node = node[index]
        elif isinstance(node, dict):
            if segment not in node:
                raise CitationRefused(CITATION_POINTER_INVALID, "a pointer key is absent")
            node = node[segment]
        else:
            raise CitationRefused(CITATION_POINTER_INVALID, "a pointer descends into a scalar")
    return node


def _record_bytes(records: Mapping[str, bytes], path: str) -> bytes:
    """The bytes of `path` when it is one of the run's records; nothing else is ever reached."""
    if path in records:
        return records[path]
    raise CitationRefused(
        CITATION_NOT_IN_RUN_RECORDS, "the cited record is not one of the run's records"
    )


def resolve_store_citation(citation: str, records: Mapping[str, bytes]) -> object:
    """The value a store citation names, resolved only inside `records` (D5TRACE-01, D77-01)."""
    if not isinstance(citation, str) or "#" not in citation:
        raise CitationRefused(CITATION_FORM_INVALID, "a store citation needs a pointer half")
    path, pointer = citation.split("#", 1)
    # Called by its module-global name at call time, so an in-memory disarm reaches it.
    raw = _record_bytes(records, path)
    try:
        document = json.loads(raw)
    except ValueError as exc:
        raise CitationRefused(
            CITATION_RECORD_UNREADABLE, "the cited record is not readable JSON"
        ) from exc
    return walk_pointer(document, pointer)
