# Phase 77: Markdown Report -- Citations, Limitations, Redaction, Determinism - Pattern Map

**Mapped:** 2026-12-08 (tree at `e9e73ad1c2`; line numbers are current there, re-check after any commit touching
`src/hayes_verify/demo5_*`, `tests/test_demo5_purity.py` or `tests/suite_shards.json`)
**Files analyzed:** 10 (2 new src, 1 edited src, 4 new tests/support, 2 edited tests/config, 1 new planning record)
**Analogs found:** 10 / 10 (one is a partial analog: the cleanup list)

Agent-written, not binding. Nothing here changes a ruled word (D77-05..09, D76-11..13, C7, Q9) or a ruling
(R77-P1, AP77-01..04 are picks).

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `src/hayes_verify/demo5_citations.py` (new) | utility (pure leaf) | transform (text <-> claims; pointer walk over a bytes map) | `src/hayes_verify/demo0_report.py:277-400` (claim section C) | exact (behaviour copied; import forbidden) |
| `src/hayes_verify/demo5_report.py` (new) | service (pure renderer + checker) | transform (bytes in, `str` out) | `src/hayes_verify/demo5_read_model.py` (structure, refusal class, purity) + `demo0_report.py:383-400` (checker) | role-match + exact for checker |
| `src/hayes_verify/demo5_labels.py` (edit: one public per-record-kind fn) | utility | transform | itself, `:252-367` (`_origin_of`, `_supplied_kinds`, `_record_kinds`, `_cited_kind`, `_origins_over`) | exact |
| `tests/demo5_report_support.py` (new, not a test file) | test support | file-I/O (store -> records map) | `tests/demo5_run_fixtures.py` | exact |
| `tests/test_demo5_citations.py` (new) | test | transform | `tests/test_demo0_report.py:134-200`, `:330-346`; `tests/test_demo5_purity.py:333-373` (plants) | exact |
| `tests/test_demo5_report.py` (new) | test | transform | `tests/test_demo5_read_model.py` (fixtures, plants), `tests/test_demo5_labels.py:884-904` (load-bearing) | exact |
| `tests/test_demo5_report_hygiene.py` (new) | test | transform / sweep | `tests/test_demo5_read_model.py:863-883`, `:899-923`; `tests/test_demo5_semantics_table.py:175-207`; `tests/test_demo0_terminal_determinism.py:55-75` | exact |
| `tests/test_demo5_purity.py` (edit) | test (governance) | config constants | itself, `:40-70`, `:103-191` | exact |
| `tests/suite_shards.json` (edit) | config | -- | itself, `:1-22` (shard-1) | exact |
| `.planning/v7.0-CLEANUP-LIST.md` (new) | planning record | -- | `.planning/phases/76-results-contract-schema-read-model-labels/76-REVIEW-GAPS-RULINGS.md` (header form) + 77-RESEARCH.md § Carried Findings table (rows) | partial |

## Pattern Assignments

### `src/hayes_verify/demo5_citations.py` (utility, pure leaf, transform)

**Analog:** `src/hayes_verify/demo0_report.py` section C, lines 277-400. **Copy, never import**: importing
`demo0_report` pulls `subprocess` into the closure through `demo0_summary` (measured in 77-RESEARCH.md § Summary),
and `test_demo5_purity.module_problems` then fails.

**Import block** (shape from `demo5_semantics.py:19-24`; tops must stay inside the pre-registered pin
`{__future__, collections, json, re, typing}`):
```python
from __future__ import annotations

import json
import re
from collections.abc import Mapping
from typing import Final
```
No `pathlib`, no `hayes_verify` import. If `hashlib` is added, the pin gains `hashlib` (pre-registered note in
77-RESEARCH.md Pitfall 3).

**Claim form to copy verbatim** (`demo0_report.py:281-300`):
```python
CLAIM_PATTERN: Final[re.Pattern[str]] = re.compile(r"\*\*(.+?)\*\* \(source: `([^`]+)`\)")


def render_claim_value(value: object) -> str:
    """The one canonical claim-value render: compact, sorted-key JSON."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))


def render_claim(value: object, citation: str) -> str:
    return f"**{render_claim_value(value)}** (source: `{citation}`)"


def extract_claims(text: str) -> tuple[dict, ...]:
    return tuple(
        {"printed": match.group(1), "citation": match.group(2), "offset": match.start()}
        for match in CLAIM_PATTERN.finditer(text)
    )
```

**Pointer walk to adapt** (`demo0_report.py:308-333`): keep the segment decode
`raw_segment.replace("~1", "/").replace("~0", "~")` and the list/dict/scalar branches; replace
`Demo0ReportRefusedError` with the coded refusal below. Decide and test `"/"` (demo0 treats it as the whole
document at `:309`; RFC 6901 says key `""`) and list-index strictness (`int("-1")`, `" 1"`, `"01"` all parse in the
demo0 form).

**Coded refusal class** (copy the shape of `demo5_read_model.py:128-133` / `demo5_labels.py:134-139`):
```python
class ReadModelRefused(ValueError):
    """A refused read. `code` names the rule; the message never carries a filesystem path."""

    def __init__(self, code: str, detail: str) -> None:
        super().__init__(f"{code}: {detail}")
        self.code = code
```
Codes as `Final[str]` constants named after the rule (`demo5_read_model.py:120-125` style), e.g.
`CITATION_NOT_IN_RUN_RECORDS`, `CITATION_POINTER_INVALID`.

**Closed-set resolution (replaces demo0's path confinement `:336-380`):** split on the first `#`
(`demo0_report.py:359-361`), then look the path half up **as a dict key** in the caller's
`Mapping[str, bytes]`; a miss is `CITATION_NOT_IN_RUN_RECORDS`. No `Path`, no `open`, no `read_bytes` in this
module (any of those turns `module_problems` / the closure pin red).

**Docstring convention:** module docstring lists the requirement ids and rulings it serves, marks every agent pick
"(agent pick (not a ruling))", and ends with the "It reads only its arguments: no file, no clock, no environment,
no network, and it writes nothing." line (`demo5_labels.py:64`).

---

### `src/hayes_verify/demo5_report.py` (service, pure renderer + checker, transform)

**Analogs:** `src/hayes_verify/demo5_read_model.py` (whole module shape) and `demo0_report.py:383-400`
(checker).

**Import block** (copy the style of `demo5_read_model.py:83-94`; aliases `labels`, `semantics`):
```python
from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from typing import Final

from hayes_verify import demo5_citations as citations
from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_semantics as semantics
```
No `pathlib` needed; no `run_service_*` import (the closure-pin test treats `run_service_store` as a red-flag
addition, `tests/test_demo5_purity.py:395-397`).

**Entry-point signature** (mirror `build_results`, `demo5_read_model.py:354-366`: keyword-only, bytes, optional
retained pair and consumption; never a store root, never `table`/`schema` overrides (IN-03)):
```python
def build_results(
    *,
    package: bytes | None,
    manifest: bytes,
    terminal: bytes,
    events: Sequence[tuple[str, bytes]],
    fixture_manifest: bytes,
    retained_set: tuple[bytes, bytes] | None = None,
    consumption: bytes | None = None,
    table: dict | None = None,
    schema: dict | None = None,
) -> dict:
```

**Numbered-phase body** (copy the commented-step layout of `demo5_read_model.py:367-454`: `# 1. Parse.`,
`# 2. Binding refusals.`, ... `# 6. Assemble and validate.`). The renderer's steps: 1 `build_results(...)`
(refusals propagate), 2 per-record kinds via the new `demo5_labels` fn, 3 re-verification (D77-03), 4 sections in
order, 5 join with `"\n"`.

**Index by id, never by position** (Pitfall 1; copy `demo5_read_model.py:422-427`):
```python
accounting_by_id = {row["control_id"]: row for row in terminal_dict["control_accounting"]}
controls_by_id = (
    {}
    if package_dict is None
    else {control["control_id"]: control for control in package_dict["controls"]}
)
```
For pointers, build `k` / `j` as `{c["control_id"]: k for k, c in enumerate(package["controls"])}`.

**Data-driven order and words** (never retyped):
- category order: `semantics.load_table()["categories"]` (D77-10/12; 7 entries).
- origin labels: `labels.ORIGIN_TARGET/_SYNTHETIC/_PLACEHOLDER/_MIXED` (`demo5_labels.py:87-90`).
- PASS display: already carried as `row["outcome_display"]` (`demo5_read_model.py:315`, `demo5_semantics.py:83-87`).
- run label: `results["run"]["run_label"]["text"]` (`demo5_read_model.py:408`); never spell the label texts
  (`label_text_problems` will be applied to this module).
- `<reason_code>` placeholders in a table display are filled here (`demo5_read_model.py:43-44`: "filling it is the
  renderer's job (Phase 77)").

**Retained-digest rule for D77-03** (the existing formula; copy, do not invent — `demo5_labels.py:315-318`):
```python
base = hashlib.sha256(record["content_text"].encode("utf-8")).hexdigest()
```
Raise a module-local coded refusal (e.g. `REPORT_RETAINED_DIGEST_DIFFERS`), message names only the record id.
Call the predicate **by its module-global name at call time** so an in-memory disarm reaches it — the comment
convention at `demo5_labels.py:169`, `:329-330`, `:340`:
```python
    # Called by its module-global name at call time, so an in-memory disarm reaches it.
    if _replaced_by_retained_set(record, cited):
```

**Ruled sentences as constants** (D77-05..08; Pitfall 6: each > 100 chars) — implicitly concatenated literals,
each line ≤ 100 chars, `Final[str]`, with a comment naming the ruling source the way `demo5_labels.py:77-80`
does (`# The ruled ... texts, verbatim (77-DISCUSSION-LOG.md, D77-05..08).`). Code never reads `.planning/`.

**Checker** (copy `demo0_report.py:383-400`, widened per 77-RESEARCH.md Pattern 4):
```python
def claim_mismatches(text: str, *, repository_root: Path) -> list[str]:
    mismatches: list[str] = []
    for claim in extract_claims(text):
        try:
            resolved = resolve_citation(claim["citation"], repository_root=repository_root)
        except Demo0ReportRefusedError as exc:
            mismatches.append(f"{claim['offset']}: {claim['citation']}: refused: {exc}")
            continue
        rendered = render_claim_value(resolved)
        if rendered != claim["printed"]:
            mismatches.append(
                f"{claim['offset']}: {claim['citation']}: "
                f"printed {claim['printed']} resolved {rendered}"
            )
    return mismatches
```
Changes for demo5: take `records: Mapping[str, bytes]` + the non-store inputs instead of `repository_root`;
dispatch `derive:` citations to a registry computed once from one `build_results` re-run; catch `Exception`
(GI-01/IN-02 lineage stays non-forced) and report `type(exc).__name__` + `code`, never `str(exc)`.

---

### `src/hayes_verify/demo5_labels.py` (edit: one public per-record-kind function)

**Analog:** the module's own private helpers, composed exactly as `evidence_origins` composes them
(`demo5_labels.py:405-431`):
```python
    if not fixture_manifest_bound(manifest, fixture_manifest):
        raise LabelRefused(
            ORIGIN_FIXTURE_NOT_BOUND, "the fixture manifest is not the one the run binds"
        )
    fetched_allowed = manifest["retained_set_sha256"] is not None
    kinds = _record_kinds(fixture_manifest, fetched_allowed)
    kinds.update(_supplied_kinds(fixture_manifest))
    base_records = {record["evidence_record_id"]: record for record in fixture_manifest["records"]}
    origins = _origins_over(package, manifest, kinds, base_records)
```
The new function walks `controls[control_id]["cited_records"]` the way `_origins_over` (`:346-367`) does, and
returns `_cited_kind(entry, kinds, base_records)` per entry (`:326-343`) instead of folding with `_origin_of`
(`:252-261`). **No new import** (closure pin for `demo5_labels` unchanged). Map kinds to labels only through the
constants at `:87-90`. Add a paragraph to the module docstring (`:1-65`) naming it and its requirement
(D5TRACE-02), marked agent pick.

---

### `tests/demo5_report_support.py` (test support, file-I/O)

**Analog:** `tests/demo5_run_fixtures.py` (whole file).

**Header convention** (`demo5_run_fixtures.py:1-24`): first line "... Not a test file.", what it reads/writes,
"Nothing outside the repository is read", and the reproduction line with `./.venv/Scripts/python.exe -m pytest -q
-p tests.aa4_suite_netblock ...`.

**Imports** (`demo5_run_fixtures.py:26-37`: bare-name test-module imports, then first-party):
```python
import demo5_run_fixtures as runs           # as tests/test_demo5_read_model.py:41
import hayes_verify.run_service_store as store
```

**Store read pattern** (`demo5_run_fixtures.py:61-83`):
```python
    roots = {
        "run_id": envelope["run_id"],
        "store_root": store_root,
        "repository_root": repository_root,
    }
    manifest, events = store.read_run(**roots)
    package, terminal = store.read_sealed_files(**roots)
```
Build the records map keyed `runs/<run_id>/manifest.json`, `.../terminal.json`, `.../package.json` (SEALED
only), `.../events/<name>`. `RunRecords` does not keep the store root; prefer finding
`sorted((base / name).glob("case*/store"))` and asserting exactly one, leaving `demo5_run_fixtures.py`
untouched.

**Write convention** (`demo5_run_fixtures.py:179`, `tests/test_demo5_purity.py:300-303`): always
`path.write_bytes(text.encode("utf-8"))`, never `write_text` (CRLF on Windows).

**Shared sweep helpers live here, importing patterns, never retyping:**
- `_KEY_MATERIAL_PATTERNS` from `tests/test_aa4_launcher_purity.py:320-327` (six substrings).
- Plants built at run time from the tuple, e.g. `_KEY_MATERIAL_PATTERNS[3] + "x" * 36`.

---

### `tests/test_demo5_citations.py` (test, transform)

**Analogs:** `tests/test_demo0_report.py:134-153` (resolve / stale-value), `:330-346` (parametrized refused
citations), `tests/test_demo5_purity.py:333-373` (plants dict).

**Refused-citation parametrize form** (`tests/test_demo0_report.py:330-346`):
```python
        pytest.param(
            "generated/demo/.\\demo_0_summary.json#/DEMO_0_STATUS",
            id="backslash-inside-citable-dir",
        ),
        pytest.param(
            "#/DEMO_0_STATUS",
            id="empty-path-half",
        ),
    ],
)
def test_a_citation_outside_the_citable_directory_is_refused(citation: str) -> None:
    with pytest.raises(
        demo0_report.Demo0ReportRefusedError, match=demo0_report.CITATION_OUTSIDE_CITABLE_DIR
    ):
        demo0_report.resolve_citation(citation, repository_root=REPO_ROOT)
```
Assert on `.code`, not `match=` (demo5 convention: `_code_of`, `tests/test_demo5_labels.py:402-405`):
```python
def _code_of(call, *arguments) -> str:
    with pytest.raises(labels.LabelRefused) as caught:
        call(*arguments)
    return caught.value.code
```

**Parity test:** test files may import `demo0_report` (not purity-constrained). Assert
`citations.CLAIM_PATTERN.pattern == demo0_report.CLAIM_PATTERN.pattern` and equal `render_claim` output over
str/int/None/list/dict/non-ASCII; planted control = a pattern with one character changed differs.

**Stale-value plant form** (`tests/test_demo0_report.py:140-149`): mutate `match.span(1)` of one claim, assert
exactly one mismatch containing `"printed X resolved Y"`.

---

### `tests/test_demo5_report.py` (test, transform)

**Analog:** `tests/test_demo5_read_model.py`.

**Module docstring** (`:1-29`): "What this proves." bullet list per requirement id; "Every fixture comes from
tests/demo5_run_fixtures.py ... built under `tmp_path_factory`. Nothing outside the repository is read, and
nothing under the v6.7 run directory. Every plant is made in memory"; reproduction line.

**Imports** (`:31-53`):
```python
import demo5_run_fixtures as runs
import pytest
from test_demo5_results_schema import extra_key_problems, object_paths, percent_problems
from test_demo5_semantics_table import banned_word_problems

from hayes_verify import demo5_labels as labels
from hayes_verify import demo5_read_model as read_model
from hayes_verify import demo5_semantics as semantics
```

**Module-scoped fixture runs** (`:129-151`; one `mktemp` name per run, distinct from 76's `read_*`):
```python
@pytest.fixture(scope="module")
def plain(tmp_path_factory: pytest.TempPathFactory) -> runs.RunRecords:
    return runs.plain_run(tmp_path_factory.mktemp("read_plain"))
```
Six renders: plain, retained, retained + `runs.write_matching_record` (`demo5_run_fixtures.py:166-180`), partial,
blocked, failed.

**Pre-registered figures as `Final` constants** (`:55-122`, e.g. `ALL_CONTROLS`, `PLACEHOLDERS`,
`RUN_ROWS`): copy or import from `test_demo5_read_model` rather than re-deriving from the render.

**In-memory plant pattern** (`tests/test_demo5_labels.py:870-881`): `copy.deepcopy`, change one field, assert
`planted != original`, then assert the outcome. For byte-level plants (D77-03 reachability, reordered package,
"no category" row), re-serialise and recompute `terminal.package_sha256` with `hashlib.sha256(...).hexdigest()`.

**Load-bearing leg** (`tests/test_demo5_labels.py:884-904`; `monkeypatch` taken **as a parameter only**, Pitfall 7):
```python
def test_the_per_record_origin_rule_is_load_bearing(
    partial_replay: runs.RunRecords, monkeypatch: pytest.MonkeyPatch
) -> None:
    ...
    def stand_in(record: dict, cited_sha256: str) -> bool:
        return True

    monkeypatch.setattr(labels, "_replaced_by_retained_set", stand_in)
    disarmed = labels.evidence_origins(package, manifest, fixture_manifest)
    ...
    monkeypatch.undo()
    restored = labels.evidence_origins(package, manifest, fixture_manifest)
```
Use for `test_the_retained_reverification_is_load_bearing` (disarm the demo5_report predicate; the plant renders;
undo; it refuses again).

---

### `tests/test_demo5_report_hygiene.py` (test, sweep)

**Analogs:**

Banned word over named texts (`tests/test_demo5_read_model.py:863-871`; word built from fragments):
```python
    assert banned_word_problems(texts) == []
    planted = copy.deepcopy(outputs["plain"])
    planted["run"]["fixture_statement"] = "criterion matched, " + "COMPL" + "IANT" + " in caps"
    ...
    assert problems == ["planted: spells the banned word"]
```

Percentage (SC5) (`tests/test_demo5_read_model.py:874-883`; detector `tests/test_demo5_results_schema.py:149-160`,
words = `evaluators.OUTCOME_TOKENS` + table categories, imported):
```python
    for name, text in texts.items():
        assert percent_problems(text) == [], name
    planted["controls"][0]["outcome_display"] = "PASS 50%"
    problems = percent_problems(json.dumps(planted))
    assert any("percent after 'PASS'" in problem for problem in problems), problems
    assert any("number percent '50%'" in problem for problem in problems), problems
```
Note: `"PASS (criterion matched)"` contains `criterion matched`; check the clean renders pass before asserting
plants.

Label text / scope over the new src modules (`tests/test_demo5_read_model.py:899-923`): import
`label_text_problems` and apply to `demo5_report.py` and `demo5_citations.py` source. **Do not reuse
`store_read_problems` (`:926-957`) as is**: it requires exactly one `read_bytes` on `SCHEMA_PATH` and one `Path(...)`,
which is read-model-specific; the renderer has zero. Either write a sibling predicate (planning string,
`run_service_` import, zero reads) or call it and assert the exact expected problem list.

Ruled sentences pinned to the ruling record (`tests/test_demo5_semantics_table.py:175-198`, the
`q9_selected_display` reader):
```python
RULINGS_PATH: Final[Path] = REPO_ROOT / ".planning" / "v7.0-MILESTONE-START-RULINGS.md"
...
def q9_selected_display() -> str:
    text = RULINGS_PATH.read_bytes().decode("utf-8").replace("\r\n", "\n")
    section = text.split(Q9_HEADING, 1)[1].split("\n## ", 1)[0]
    found = Q9_SELECTED_RE.findall(section)
    assert len(found) == 1, found
    return found[0]
```
Target: the `✓` rows of `77-DISCUSSION-LOG.md` (lines 56, 64, 72, 88: `| <Option> (Recommended) | "<sentence>" | ✓ |`).
D77-07's row carries the template with N/a/b/c/d plus trailing prose after the closing quote; extract only the
quoted text.

Determinism (`tests/test_demo0_terminal_determinism.py:55-75`, optional third leg): child via `sys.executable`
with `env = dict(os.environ); env["PYTHONHASHSEED"] = str(seed)`; compare sha256 of outputs. Rendering is fast,
unlike demo0's build. Assert `"\r" not in text`.

---

### `tests/test_demo5_purity.py` (edit)

**Analog:** itself. Edit exactly three constants, with the pins pre-registered in 77-RESEARCH.md Pitfall 3:
- `EXPECTED_MODULES` (`:40-44`): add `"demo5_citations"`, `"demo5_report"`.
- `ALLOWED_FIRST_PARTY` (`:60-70`): add `"hayes_verify.demo5_citations"`, `"hayes_verify.demo5_report"`.
- `CLOSURE_PINS` (`:103-191`): add two entries in the existing form. `demo5_report`'s tops = the
  `demo5_read_model` tops (`:150-167`); first_party = the `demo5_read_model` set (`:168-188`) plus
  `hayes_verify.demo5_report` and `hayes_verify.demo5_citations`; dynamic =
  `frozenset({"hayes_verify.aa4_run_record_sink:open"})`. `demo5_citations`:
```python
    "demo5_citations": {
        "tops": frozenset({"__future__", "collections", "json", "re", "typing"}),
        "first_party": frozenset({"hayes_verify.demo5_citations"}),
        "dynamic": frozenset(),
    },
```
Keep the comment at `:101-102` ("Never edited to fit a measurement; a difference is a STOP"). The parametrized
tests at `:323-330` pick up the new stems automatically; `test_the_demo5_module_set_is_the_expected_one`
(`:317-320`) is red until the module files and constants land together.

---

### `tests/suite_shards.json` (edit)

**Analog:** itself, shard-1 (`:6-22`):
```json
    {
      "name": "shard-1",
      "files": [
        "tests/test_demo0_summary_mutation_kills.py",
        "tests/test_demo5_disclosure_record.py",
        ...
        "tests/test_v67_outcome_record.py"
      ],
      "collected": 216,
      "seconds": 2992.53
    },
```
Insert each new `tests/test_*.py` in sorted position; update that shard's `collected` (from `--collect-only`),
top-level `unsharded_collected` (`:4`, currently 9872), and re-measure `seconds` (< 3600). Shard-1 has the most
headroom. `tests/demo5_report_support.py` is not a test file and is not listed. Gate:
`tests/test_suite_shard_partition.py`.

---

### `.planning/v7.0-CLEANUP-LIST.md` (new planning record)

**Partial analog:** header form of `76-REVIEW-GAPS-RULINGS.md:1-10` (title, then bullets: who/when, source, scope)
and the 17-row verdict table already drafted in `77-RESEARCH.md` § "Carried Findings: verdict per item"
(lines 473-500). Columns required by D77-17: source id, file:line, why it breaks no requirement. GI-03 is
"ruled GR76-03 Keep as ruled", GW-01 is "closed in 76-10 (GR76-01)", GW-02 is "accepted (GR76-02)"; record those
as status, not debt. D77-16 demo0 timeout row with the two tolerated test ids. Do not edit `76-REVIEW.md` (must stay
byte-unchanged; rulings cite its ids). Line numbers in the research table are at `de7a7d34bf`; re-measure at
write time.

## Shared Patterns

### Coded refusals that fail closed, never echoing a path
**Source:** `src/hayes_verify/demo5_read_model.py:120-133`, `src/hayes_verify/demo5_labels.py:121-139`
**Apply to:** `demo5_citations.py`, `demo5_report.py`
`class XRefused(ValueError)` with `self.code`; message `f"{code}: {detail}"`; detail names ids, never paths.
Tests assert `.code` via `_code_of` (`tests/test_demo5_labels.py:402-405`).

### Purity (no clock, env, write, network; no `.planning` read)
**Source:** `tests/test_demo5_purity.py:71-87` (`WRITE_ATTRS`, `CLOCK_ENV_ATTRS`), `:209-250` (`module_problems`)
**Apply to:** both new src modules. No `open`, `read_bytes`, `write_*`, `environ`, `now`. No string containing the
Phase 15 tokens (`applicability` + `_state`, `live_` + `evaluat`, ...; `DISCOVERY_TOKENS` in
`tests/test_demo2_layer_confinement.py`). Also run `tests/test_demo0_component_discovery.py`.

### Imported, never retyped
**Source:** `tests/test_demo5_purity.py:306-314` (`test_the_helpers_are_imported_not_copied`)
**Apply to:** every new test file. Import `_KEY_MATERIAL_PATTERNS`, `percent_problems`, `banned_word_problems`,
`label_text_problems`; optionally add the same `__module__` assertion for them.

### Plants built from fragments, in memory
**Source:** `tests/test_demo5_purity.py:333-373`, `tests/test_demo5_read_model.py:868`
**Apply to:** all negative controls. Banned word, token shapes and discovery tokens built by concatenation so no test
source holds the literal (credential sweep, D5SEM-03 sweep). Disarm legs via the `monkeypatch` **parameter**
(consumption sweep refuses `with ... as monkeypatch`).

### Module docstrings cite rulings and mark agent picks
**Source:** `src/hayes_verify/demo5_read_model.py:1-81`, `src/hayes_verify/demo5_labels.py:1-65`
**Apply to:** both new src modules and the labels edit. Every choice carries either its ruling id and verbatim
selection or "(agent pick (not a ruling))".

### Long ruled strings vs. the line-length gate
**Source:** `tests/test_lint_line_length_regression.py` (pins the E501 carve-out set)
**Apply to:** the D77-05..08 constants and any test asserting them. Implicit concatenation, ≤ 100 chars/line; run
the gate after ruff on the edited files only.

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| (none fully) | -- | -- | `.planning/v7.0-CLEANUP-LIST.md` has no prior milestone-level cleanup list; use the research verdict table as its body and the rulings-record header form |

Pattern-level gaps (use 77-RESEARCH.md instead): the derivation registry / `derive:` grammar (Pattern 1) and
the redaction regexes for absolute paths (Pattern 6) have no codebase precedent.

## Metadata

**Analog search scope:** `src/hayes_verify/demo5_*.py`, `src/hayes_verify/demo0_report.py`,
`tests/*demo5*.py`, `tests/test_demo0_report.py`, `tests/test_demo0_terminal_determinism.py`,
`tests/test_aa4_launcher_purity.py`, `tests/suite_shards.json`, `.planning/phases/76-*/`
**Files scanned:** 16
**Pattern extraction date:** 2026-12-08
