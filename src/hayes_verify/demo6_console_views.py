"""Phase 90 console views: pure renderers for the DEMO-6 review console's inspection screens.

This module turns the core's run status, results, control detail and run listing values into
HTML text, and renders the coded-refusal view (D90-05, D90-08, D90-09, D90-10, D90-11). It reads
no file, clock, entropy source, environment or network; the server passes every value in. Every
value a view interpolates goes through the pages module's one escaping home, `pages.escape`, and
every view is framed by `pages._page`, both called as module attributes at call time (D89-07).

Agent pick (Q8), not a ruling: one new module, apart from the pages and the server, holds the
inspection views; the module-count pin moves from 71 to 72 under OQ-9.
Agent pick (Q8), not a ruling: the views call the pages helpers as module attributes and do not
import html, so the pages module stays the one escaping home and the one page frame.
Agent pick (Q8), not a ruling: a resolved value is shown as sorted, indented ASCII JSON, cut at
CAP_BYTES with a visible note; the full value is in the results JSON export.
Agent pick (Q8), not a ruling: each demo5 and store refusal code has one fixed plain sentence;
the console's own codes keep the pages explanations.
Agent pick (Q8), not a ruling: the store codes are taken from the store module's constants,
never retyped.
Agent pick (Q8), not a ruling: Run Status lists each recorded event's sequence and state, then
the results and export links for a sealed run, or the results step's code as a coded notice.
Agent pick (Q8), not a ruling: a run listing row that is not a run directory is shown as one
fixed sentence, with no name and no link.
Agent pick (Q8), not a ruling: each row's outcome and outcome display are shown verbatim; no
outcome is spelled here.
"""

from __future__ import annotations

from typing import Final

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_report as report
from hayes_verify import demo5_semantics as semantics
from hayes_verify import demo6_console_pages as pages
from hayes_verify import run_service_store as store

CAP_BYTES: Final[int] = 4096
TRUNCATED_NOTE: Final[str] = (
    "Value truncated at 4096 bytes; the full value is in the results JSON export."
)
FIXTURE_LABEL: Final[str] = pages.FIXTURE_LABEL

DEMO5_REFUSAL_MODULES: Final[tuple] = (citations, labels, read_model, report, semantics)
STORE_CODES: Final[tuple[str, ...]] = (
    store.STORE_RUN_ABSENT,
    store.STORE_LOG_NOT_INTACT,
    store.STORE_LEDGER_NOT_INTACT,
    *store.ROOT_REFUSAL_CODES,
)

DEMO5_EXPLANATIONS: Final[dict[str, str]] = {}  # 90-07 skeleton
STORE_EXPLANATIONS: Final[dict[str, str]] = {}  # 90-07 skeleton


def explanation(code: object) -> str:
    """The fixed plain explanation of a code."""
    return ""  # 90-07 skeleton


def capped_json(value: object) -> tuple[str, bool]:
    """The value as sorted, indented ASCII JSON, cut at CAP_BYTES, and whether it was cut."""
    return ("", False)  # 90-07 skeleton


def render_coded_refusal(code: str, run_id: object, *, count: int | None = None) -> str:
    """The coded-refusal view (D90-10)."""
    return ""  # 90-07 skeleton


def render_runs_index(rows) -> str:
    """The runs index (D90-05)."""
    return ""  # 90-07 skeleton


def render_run_status(status: dict) -> str:
    """Run Status (D90-08)."""
    return ""  # 90-07 skeleton


def render_results(run_id: str, results: dict) -> str:
    """The Results screen."""
    return ""  # 90-07 skeleton


def render_control_detail(run_id: str, detail: dict) -> str:
    """Control Detail (D90-09)."""
    return ""  # 90-07 skeleton


def render_export(run_id: str) -> str:
    """The Export screen (D90-11)."""
    return ""  # 90-07 skeleton
