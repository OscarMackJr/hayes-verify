"""Phase 89 plan 03: the console pages (D89-07..D89-11; RCSRV-03, RCPREP-01).

* D89-07: every value a renderer interpolates goes through `pages.escape`, called by its bare
  module-global name; the escaping is load-bearing in memory (RED line `pages_escape`).
* D89-08: every console code has a fixed plain explanation; a refusal page shows the code and that
  text only; CONSOLE_ENVELOPE_MALFORMED also shows the exit code and the run-listing pointer.
* D89-09: every page has `lang`, one title, one h1, labelled controls and field errors as text
  directly after their fields; no script element, no inline style, no event attribute.
* D89-10: the preparation screens show the imported fixture label and the fixture-corpus notice;
  the target screen shows the request shape check and the package kind only.
* D89-11: the Review Plan lists the 21 approved controls and the pin, and offers no choice.

Agent picks (Q8), not rulings: the eleven page ids, the planted value and the fixed sentences the
target screen is checked for.

Reproduction (never a bare interpreter name, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo6_console_pages.py
"""

from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path
from typing import Final

import pytest
from test_run_service_authorization import TARGET, TARGET_COMMIT

from hayes_verify import demo3_fixture_run, demo5_labels
from hayes_verify import demo6_console_pages as pages
from hayes_verify import demo6_console_records as records
from hayes_verify import run_service_request as request_contract

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
PROFILE_PATH: Final[Path] = (
    REPO_ROOT / "docs" / "run_service" / "RUN_SERVICE_APPROVED_PROFILE_2_0_3.json"
)
PAGES_PATH: Final[Path] = REPO_ROOT / "src" / "hayes_verify" / "demo6_console_pages.py"

PLANT: Final[str] = "<script>alert(1)</script>\"'&"
REVIEW_ID: Final[str] = "REVIEW-20261216T101500-0A1B2C3D"
AUTHORIZATION_ID: Final[str] = "RSA-CONSOLE-20261216T101500-0A1B2C3D"
CREATED_AT: Final[str] = "2026-12-16T10:00:00Z"
APPROVED_AT: Final[str] = "2026-12-16T10:05:00Z"
APPROVER: Final[str] = "Ada Lovelace"
RUN_ID: Final[str] = "run-20261216T101600"

# Agent pick (Q8): the target screen's fixed sentences.
SHAPE_MATCH_TEXT: Final[str] = (
    "The repository address and the commit both match the shape a run request requires."
)
KIND_MISMATCH_TEXT: Final[str] = "The pinned package records are not of the fixture package kind."
NO_KIND_TEXT: Final[str] = "The pinned package records carry no recognised package kind."
OTHER_KIND_TEXT: Final[str] = "The pinned package records are of another kind:"

REVIEW: Final[dict] = records.build_review(
    review_id=REVIEW_ID,
    authorization_id=AUTHORIZATION_ID,
    target_repository=TARGET,
    commit_sha=TARGET_COMMIT,
    corpus="clean",
    created_at=CREATED_AT,
)
APPROVAL: Final[dict] = records.build_approval(
    approver=APPROVER,
    approved_at=APPROVED_AT,
    review_id=REVIEW_ID,
    authorization_id=AUTHORIZATION_ID,
)
PLANTED_REVIEW: Final[dict] = {key: PLANT for key in REVIEW}
PLANTED_APPROVAL: Final[dict] = records.build_approval(
    approver=PLANT,
    approved_at=APPROVED_AT,
    review_id=REVIEW_ID,
    authorization_id=AUTHORIZATION_ID,
)


class _Structure(HTMLParser):
    """Collects what the D89-09 checks read from one page."""

    def __init__(self) -> None:
        super().__init__()
        self.langs: list[object] = []
        self.titles: list[str] = []
        self.h1_count = 0
        self.label_for: set[str] = set()
        self.controls: list[dict] = []
        self.events: list[tuple[str, str, dict]] = []
        self.errors: dict[str, str] = {}
        self.li_texts: list[str] = []
        self._in_title = False
        self._in_li = False
        self._error_id: str | None = None

    def handle_starttag(self, tag, attrs) -> None:
        attributes = dict(attrs)
        self.events.append(("start", tag, attributes))
        if tag == "html":
            self.langs.append(attributes.get("lang"))
        elif tag == "title":
            self._in_title = True
            self.titles.append("")
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "label" and attributes.get("for") is not None:
            self.label_for.add(attributes["for"])
        elif tag == "li":
            self._in_li = True
            self.li_texts.append("")
        elif tag == "p" and attributes.get("class") == "field-error":
            self._error_id = attributes.get("id")
            self.errors[str(self._error_id)] = ""
        if (tag == "input" and attributes.get("type") not in ("submit", "hidden")) or tag in (
            "select",
            "textarea",
        ):
            self.controls.append(dict(attributes, tag=tag))

    def handle_endtag(self, tag) -> None:
        self.events.append(("end", tag, {}))
        if tag == "title":
            self._in_title = False
        elif tag == "li":
            self._in_li = False
        elif tag == "p":
            self._error_id = None

    def handle_data(self, data) -> None:
        if self._in_title:
            self.titles[-1] += data
        if self._in_li:
            self.li_texts[-1] += data
        if self._error_id is not None:
            self.errors[str(self._error_id)] += data


def _structure(page: str) -> _Structure:
    parser = _Structure()
    parser.feed(page)
    parser.close()
    return parser


def _tags(structure: _Structure) -> list[str]:
    return [tag for kind, tag, _attributes in structure.events if kind == "start"]


def _start_after_control(structure: _Structure, control_id: str) -> tuple[str, dict] | None:
    """The first start tag after the control (after its end tag, for a select)."""
    events = structure.events
    for index, (kind, tag, attributes) in enumerate(events):
        if kind == "start" and attributes.get("id") == control_id and tag != "p":
            rest = events[index + 1 :]
            if tag == "select":
                ends = [i for i, event in enumerate(rest) if event[:2] == ("end", "select")]
                if not ends:
                    return None
                rest = rest[ends[0] + 1 :]
            for later_kind, later_tag, later_attributes in rest:
                if later_kind == "start":
                    return later_tag, later_attributes
            return None
    return None


PAGE_IDS: Final[tuple[str, ...]] = (
    "new_review",
    "new_review_errors",
    "target",
    "plan",
    "authorize_open",
    "authorize_approved",
    "authorize_error",
    "result_answered",
    "result_malformed",
    "result_absent",
    "refusal",
)
PAGES: Final[dict] = {
    "new_review": lambda: pages.render_new_review(),
    "new_review_errors": lambda: pages.render_new_review(
        values={"target_repository": "x", "commit_sha": "y", "corpus": "z"},
        errors=pages.field_problems(target_repository="x", commit_sha="y", corpus="z"),
    ),
    "target": lambda: pages.render_target(REVIEW, demo3_fixture_run.PACKAGE_KIND),
    "plan": lambda: pages.render_plan(REVIEW),
    "authorize_open": lambda: pages.render_authorize(REVIEW, None),
    "authorize_approved": lambda: pages.render_authorize(REVIEW, APPROVAL),
    "authorize_error": lambda: pages.render_authorize(
        REVIEW, None, approver_value="", approver_error=pages.APPROVER_FIELD_ERROR
    ),
    "result_answered": lambda: pages.render_result(
        REVIEW_ID, (records.CONSOLE_RUN_ANSWERED, 0, RUN_ID)
    ),
    "result_malformed": lambda: pages.render_result(
        REVIEW_ID, (records.CONSOLE_ENVELOPE_MALFORMED, 7, None)
    ),
    "result_absent": lambda: pages.render_result(REVIEW_ID, None),
    "refusal": lambda: pages.render_refusal(records.CONSOLE_REVIEW_UNKNOWN),
}


# ---------------------------------------------------------------------------------------------
# D89-09: structure
# ---------------------------------------------------------------------------------------------


@pytest.mark.parametrize("page_id", PAGE_IDS)
def test_every_page_has_lang_title_one_h1_and_labelled_inputs(page_id: str) -> None:
    assert set(PAGES) == set(PAGE_IDS)
    structure = _structure(PAGES[page_id]())
    assert structure.langs == ["en"]
    assert len(structure.titles) == 1
    assert structure.titles[0].strip() != ""
    assert structure.h1_count == 1
    for control in structure.controls:
        assert control.get("id") in structure.label_for, control
    assert "script" not in _tags(structure)
    for _kind, _tag, attributes in structure.events:
        for name in attributes:
            assert name != "style", name
            assert not name.startswith("on"), name


def test_field_errors_appear_as_text_beside_their_fields() -> None:
    errors = pages.field_problems(target_repository="x", commit_sha="y", corpus="z")
    assert errors == {
        pages.FIELD_TARGET: pages.TARGET_FIELD_ERROR,
        pages.FIELD_COMMIT: pages.COMMIT_FIELD_ERROR,
        pages.FIELD_CORPUS: pages.CORPUS_FIELD_ERROR,
    }
    cases = (
        (pages.render_new_review(errors=errors), errors),
        (
            pages.render_authorize(REVIEW, None, approver_error=pages.APPROVER_FIELD_ERROR),
            {pages.FIELD_APPROVER: pages.APPROVER_FIELD_ERROR},
        ),
    )
    for page, expected in cases:
        structure = _structure(page)
        by_id = {control.get("id"): control for control in structure.controls}
        for field, error in expected.items():
            assert field in by_id, field
            error_id = f"{field}-error"
            assert by_id[field].get("aria-describedby") == error_id, field
            following = _start_after_control(structure, field)
            assert following is not None, field
            tag, attributes = following
            assert tag == "p", field
            assert attributes.get("class") == "field-error", field
            assert attributes.get("id") == error_id, field
            assert structure.errors.get(error_id) == error, field


# ---------------------------------------------------------------------------------------------
# D89-08: coded refusals
# ---------------------------------------------------------------------------------------------


def test_every_console_code_renders_a_fixed_explanation() -> None:
    assert set(pages.EXPLANATIONS) == set(records.RESULT_CODES) | set(pages.ADAPTER_CODES)
    assert len(pages.EXPLANATIONS) == len(records.RESULT_CODES) + len(pages.ADAPTER_CODES)
    assert not set(pages.ADAPTER_CODES) & set(records.RESULT_CODES)
    for code, text in pages.EXPLANATIONS.items():
        assert text.strip() != "", code
        for needle in ("\\", "/", "{", "}", "<", ">", "Traceback"):
            assert needle not in text, (code, needle)
    for code, text in pages.EXPLANATIONS.items():
        page = pages.render_refusal(code)
        assert code in page, code
        assert pages.escape(text) in page, code
        assert records.HALF_BUILT_WORKSPACE_DETAIL not in page, code
        assert "error " not in page, code


def test_a_refusal_page_can_carry_fixed_links() -> None:
    # Phase 90 plan 02 (D90-04, CR89G-IN-05): each link is rendered escaped.
    page = pages.render_refusal(
        records.CONSOLE_STAGE_ERROR,
        links=(("/reviews/R/plan", "Review plan"), (pages.RUNS_PATH, PLANT)),
    )
    assert 'href="/reviews/R/plan"' in page
    assert 'href="/runs"' in page
    assert pages.escape(PLANT) in page
    assert "<script>" not in page
    assert 'href="/runs"' not in pages.render_refusal(records.CONSOLE_STAGE_ERROR)


def test_the_malformed_envelope_page_shows_the_exit_code_and_points_to_the_run_listing() -> None:
    for page in (
        pages.render_refusal(records.CONSOLE_ENVELOPE_MALFORMED, exit_code=7),
        pages.render_result(REVIEW_ID, (records.CONSOLE_ENVELOPE_MALFORMED, 7, None)),
    ):
        assert records.CONSOLE_ENVELOPE_MALFORMED in page
        assert ">7<" in page
        assert pages.escape(pages.RUN_LISTING_POINTER) in page


# ---------------------------------------------------------------------------------------------
# D89-07: escaping
# ---------------------------------------------------------------------------------------------


def _planted_pages() -> tuple[str, ...]:
    planted_fields = {
        "target_repository": PLANT,
        "commit_sha": PLANT,
        "corpus": PLANT,
    }
    return (
        pages.render_new_review(
            values=planted_fields,
            errors=pages.field_problems(target_repository=PLANT, commit_sha=PLANT, corpus=PLANT),
        ),
        pages.render_target(PLANTED_REVIEW, PLANT),
        pages.render_plan(PLANTED_REVIEW),
        pages.render_authorize(PLANTED_REVIEW, PLANTED_APPROVAL),
        pages.render_authorize(
            PLANTED_REVIEW,
            None,
            approver_value=PLANT,
            approver_error=pages.APPROVER_FIELD_ERROR,
        ),
        pages.render_result(PLANT, (PLANT, PLANT, PLANT)),
        pages.render_continue("/" + PLANT),
    )


def test_every_renderer_escapes_its_values() -> None:
    for index, page in enumerate(_planted_pages()):
        assert "&lt;script&gt;" in page, index
        assert "<script>" not in page, index
        assert "&quot;" in page or "&#x27;" in page, index


def test_the_escaping_is_load_bearing(monkeypatch, capsys) -> None:
    page = pages.render_authorize(PLANTED_REVIEW, PLANTED_APPROVAL)
    assert "&lt;script&gt;" in page
    monkeypatch.setattr(pages, "escape", str)
    disarmed = pages.render_authorize(PLANTED_REVIEW, PLANTED_APPROVAL)
    with pytest.raises(AssertionError):
        assert "&lt;script&gt;" in disarmed
    with capsys.disabled():
        print("\nRED pages_escape AssertionError")
    monkeypatch.undo()
    page = pages.render_authorize(PLANTED_REVIEW, PLANTED_APPROVAL)
    assert "&lt;script&gt;" in page


# ---------------------------------------------------------------------------------------------
# D89-10 and D89-11: content
# ---------------------------------------------------------------------------------------------


def test_the_preparation_screens_show_the_fixture_label_and_notice() -> None:
    assert pages.FIXTURE_LABEL is demo5_labels.RUN_LABEL_FIXTURE
    for page in (
        pages.render_new_review(),
        pages.render_target(REVIEW, demo3_fixture_run.PACKAGE_KIND),
        pages.render_plan(REVIEW),
        pages.render_authorize(REVIEW, None),
        pages.render_authorize(REVIEW, APPROVAL),
    ):
        assert pages.escape(demo5_labels.RUN_LABEL_FIXTURE) in page
        assert pages.escape(pages.FIXTURE_CORPUS_NOTICE) in page
    assert "Fixture run:" not in PAGES_PATH.read_text(encoding="utf-8")


def test_the_review_plan_lists_the_21_controls_and_the_pin() -> None:
    page = pages.render_plan(REVIEW)
    structure = _structure(page)
    assert structure.li_texts == list(request_contract.APPROVED_CONTROL_IDS)
    assert len(structure.li_texts) == 21
    profile = json.loads(PROFILE_PATH.read_text(encoding="utf-8"))
    assert set(structure.li_texts) == {control["control_id"] for control in profile["controls"]}
    assert request_contract.APPROVED_PROFILE_DIGEST in page
    assert request_contract.CONFIRMED_EMS_COMMIT in page
    for tag in ("form", "input", "select", "textarea"):
        assert tag not in _tags(structure), tag


def test_the_target_screen_shows_the_shape_check_and_the_package_kind() -> None:
    plan_link = f'href="/reviews/{REVIEW_ID}/plan"'
    page = pages.render_target(REVIEW, demo3_fixture_run.PACKAGE_KIND)
    for text in (TARGET, TARGET_COMMIT, demo3_fixture_run.PACKAGE_KIND, SHAPE_MATCH_TEXT):
        assert pages.escape(text) in page, text
    assert pages.escape(demo5_labels.RUN_LABEL_FIXTURE) in page
    assert pages.escape(pages.FIXTURE_CORPUS_NOTICE) in page
    assert plan_link in page
    unknown = pages.render_target(REVIEW, None)
    assert pages.escape(NO_KIND_TEXT) in unknown
    assert plan_link in unknown
    assert pages.escape(KIND_MISMATCH_TEXT) not in unknown
    assert demo3_fixture_run.PACKAGE_KIND not in unknown
    other_kind = demo3_fixture_run.TEST_ONLY_ARTIFACT_KIND
    other = pages.render_target(REVIEW, other_kind)
    assert pages.escape(OTHER_KIND_TEXT) in other
    assert "<code>" + other_kind + "</code>" in other
    assert pages.escape(KIND_MISMATCH_TEXT) not in other
    assert "of the fixture package kind:" not in other


def test_the_field_shape_check_uses_the_request_patterns() -> None:
    good = {"target_repository": TARGET, "commit_sha": TARGET_COMMIT, "corpus": "clean"}
    assert pages.field_problems(**good) == {}
    long_target = "https://github.com/" + "a" * 100 + "/" + "b" * 81
    assert len(long_target) == request_contract.TARGET_REPOSITORY_MAX_LENGTH + 1
    cases = (
        (pages.FIELD_TARGET, "target_repository", TARGET + ".git", pages.TARGET_FIELD_ERROR),
        (pages.FIELD_TARGET, "target_repository", long_target, pages.TARGET_FIELD_ERROR),
        (
            pages.FIELD_TARGET,
            "target_repository",
            "http://github.com/owner/name",
            pages.TARGET_FIELD_ERROR,
        ),
        (pages.FIELD_COMMIT, "commit_sha", TARGET_COMMIT[:39], pages.COMMIT_FIELD_ERROR),
        (pages.FIELD_COMMIT, "commit_sha", TARGET_COMMIT.upper(), pages.COMMIT_FIELD_ERROR),
        (pages.FIELD_CORPUS, "corpus", "Clean", pages.CORPUS_FIELD_ERROR),
        (pages.FIELD_TARGET, "target_repository", 7, pages.TARGET_FIELD_ERROR),
        (pages.FIELD_COMMIT, "commit_sha", None, pages.COMMIT_FIELD_ERROR),
        (pages.FIELD_CORPUS, "corpus", ["clean"], pages.CORPUS_FIELD_ERROR),
    )
    for field, keyword, value, error in cases:
        arguments = dict(good, **{keyword: value})
        assert pages.field_problems(**arguments) == {field: error}, (keyword, value)


def test_the_stylesheet_is_fixed_ascii_bytes() -> None:
    assert type(pages.STYLESHEET) is bytes
    text = pages.STYLESHEET.decode("ascii")
    assert text.endswith("\n")
    assert "url(" not in text
    assert "@import" not in text
