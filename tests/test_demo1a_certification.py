"""D27-14, D27-16, D27-10: the DEMO-1A certification record, a test-pinned build record over
`docs/demo1a/DEMO_1A_CERTIFICATION.json`, plus the Markdown view generated from it.

**What this proves.** Every digest group carries exactly its declared paths (D27-14); every digest
matches the committed blob at `measured_at_commit`, so a later edit to a digested file is caught;
every one of the eight Phase 26 close-run failures carries exactly one disposition, transcribed
from and checked against `27-RED-OBSERVATIONS.md`'s own `DISPOSITION` lines (D27-10); every
deferred item in the two `deferred-items.md` files appears once in the debt register, with a
disposition this module derives by rule rather than accepts by assertion; the v3.0 D2 residual is
exactly the pair `19-CLOSE-MEASUREMENTS.md` names; every known limitation cites a check that
resolves (D27-16); no aggregate score, grade, rating or percentage appears anywhere; and the
Markdown view is generated from the JSON record by one renderer, never edited by hand.

**Never a fixture.** The record is loaded fresh with `json.loads(path.read_bytes().decode(...))`
inside each test body -- an absent record is a collection-time-safe failure in every test, never a
fixture setup error masking the whole file.

**Pure helpers, in-memory only.** `render_certification_markdown`, `_digest_problems` and
`_ledger_dispositions` never touch disk. `_git_blob` and `_git_show_bytes` are the module's own
read-only git reads (T-1-11: no verb beyond `rev-parse`/`show`, no write, no lock).

Reproduction (never a bare `python`, T-1-28):
    ./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock \\
        tests/test_demo1a_certification.py
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
from itertools import zip_longest
from pathlib import Path
from typing import Final

from test_demo1a_certification_replay import CERTIFICATION_REPLAY_SCENARIOS

from hayes_verify import demo1a_contracts as contracts

REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]

_PHASE_DIR: Final[Path] = (
    REPO_ROOT / ".planning" / "phases" / "27-certification-the-closing-review-gate"
)
CERTIFICATION_JSON_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_CERTIFICATION.json"
CERTIFICATION_MD_PATH: Final[Path] = REPO_ROOT / "docs" / "demo1a" / "DEMO_1A_CERTIFICATION.md"
LEDGER_PATH: Final[Path] = _PHASE_DIR / "27-RED-OBSERVATIONS.md"

# D27-10: the eight Phase 26 close-run failures, pinned in the order 27-01/27-02/27-03 recorded
# their dispositions, measured by the planner (27-05-PLAN.md's own <measured_ground_truth>).
PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS: Final[tuple[str, ...]] = (
    (
        "tests/test_demo1a_demo0_byte_unchanged.py::"
        "test_every_demo0_artifact_is_byte_unchanged_against_v3_0_and_its_literal_blob"
        "[generated/demo/demo_0_external_target_criteria.json]"
    ),
    (
        "tests/test_demo1a_demo0_byte_unchanged.py::"
        "test_the_python_blob_id_agrees_with_git_hash_object_on_every_demo0_artifact"
        "[generated/demo/demo_0_external_target_criteria.json]"
    ),
    (
        "tests/test_demo1a_reconciliation.py::"
        "test_the_presence_class_rule_agrees_with_git_hash_object_on_every_untracked_row"
    ),
    (
        "tests/test_demo1a_reconciliation.py::"
        "test_no_tracked_population_path_has_moved_since_the_measurement_commit"
    ),
    (
        "tests/test_lint_line_length_regression.py::"
        "test_no_tracked_python_file_carries_an_over_length_line"
    ),
    (
        "tests/test_lint_line_length_regression.py::"
        "test_the_gate_surface_and_the_ruff_config_reach_agree"
    ),
    (
        "tests/test_governance_coverage_phase_fourteen_checkpoint.py::"
        "test_the_repaired_fence_mask_hides_no_real_heading_in_the_committed_summaries"
    ),
    (
        "tests/test_governance_gate_mutation_kills.py::"
        "test_the_mutation_harness_is_not_vacuous_and_restores_every_module"
    ),
)

# Design decision 2 (27-05-PLAN.md): each group's declared path tuple, a literal. The four
# directory-scoped groups (contracts, approved_profile, fixture_scenarios, golden_packages) are
# each independently re-derivable by `_derived_group_paths` from a single `git ls-files` pattern;
# `replay_proof` and `debt_register_sources` are curated, cross-directory lists that a directory
# glob cannot reproduce, and so are not re-derived.
EXPECTED_GROUP_PATHS: Final[dict[str, tuple[str, ...]]] = {
    "contracts": (
        "schemas/demo1a_adoption_manifest.schema.json",
        "schemas/demo1a_assessment_package.schema.json",
        "schemas/demo1a_contract_defs.schema.json",
        "schemas/demo1a_reconciliation_record.schema.json",
        "schemas/demo1a_supported_control_profile.schema.json",
        "schemas/demo1a_target_contract.schema.json",
        "src/hayes_verify/demo1a_contracts.py",
    ),
    "approved_profile": ("docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json",),
    "fixture_scenarios": (
        "tests/fixtures/demo1a/contracts/assessment_package.valid.json",
        "tests/fixtures/demo1a/contracts/supported_control_profile.fixture_approved.json",
        "tests/fixtures/demo1a/contracts/target_contract.valid.json",
        "tests/fixtures/demo1a/platform/platform_response_ems_ctrl_022.json",
        "tests/fixtures/demo1a/platform/platform_response_ems_ctrl_042.json",
        "tests/fixtures/demo1a/target_repositories/fixture_target_repositories.json",
    ),
    "golden_packages": (
        "tests/fixtures/demo1a/golden/phase21-sweep-coverage/package.json",
        "tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json",
        "tests/fixtures/demo1a/golden/phase26-substituted-repository-run/package.json",
        "tests/fixtures/demo1a/golden/phase26-target-not-registered-refusal/package.json",
    ),
    "replay_proof": (
        "src/hayes_verify/demo1a_run_entrypoint.py",
        "tests/test_demo1a_certification_replay.py",
        "tests/test_demo1a_golden_package_sweep_coverage.py",
    ),
    "debt_register_sources": (
        ".planning/phases/25-deterministic-collectors-evaluators/deferred-items.md",
        ".planning/phases/26-assessment-package-orchestration-entry-point/26-CLOSE-RULINGS.md",
        ".planning/phases/26-assessment-package-orchestration-entry-point/deferred-items.md",
        "docs/demo1a/DEMO_1A_RECONCILIATION_SUPERSESSION.json",
    ),
}

# The four groups `_derived_group_paths` can independently re-derive from a `git ls-files`
# pattern, as opposed to the two curated cross-directory lists above.
_DERIVED_GROUPS: Final[tuple[str, ...]] = (
    "contracts",
    "approved_profile",
    "fixture_scenarios",
    "golden_packages",
)

# Design decision 3: the closed disposition vocabulary.
DISPOSITIONS: Final[frozenset[str]] = frozenset(
    {
        "FIXED_IN_PHASE_27",
        "UNFIXED_WITHIN_RULES",
        "V3_0_ACCEPTED_RESIDUAL",
        "DEVELOPER_ACCEPTED",
        "CARRIED_OPEN_BY_RULING",
        "CARRIED_OPEN_DISCLOSED",
    }
)

# Design decision 3: which DI carries which of the eight close-run failures. DI-26-03 carries a
# `DISPOSITION` line (it is a real fix) but names no close-run node id, so it is absent here.
_DEBT_ITEM_FAILURE_IDS: Final[dict[str, tuple[str, ...]]] = {
    "DI-25-01": ("DI-25-01a", "DI-25-01b"),
    "DI-25-02": ("DI-25-02",),
    "DI-25-03": ("DI-25-03a", "DI-25-03b"),
    "DI-26-01": ("DI-26-01",),
    "DI-26-02": ("DI-26-02",),
    "DI-26-04": ("DI-26-04",),
}

# Design decision 3: DIs with no close-run failure, each pinned to its own literal disposition.
_DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES: Final[dict[str, str]] = {
    "DI-25-04": "CARRIED_OPEN_BY_RULING",
    "DI-25-05": "CARRIED_OPEN_DISCLOSED",
    "DI-26-03": "FIXED_IN_PHASE_27",
    "DI-26-05": "CARRIED_OPEN_DISCLOSED",
    "DI-26-06": "CARRIED_OPEN_DISCLOSED",
    "DI-26-07": "DEVELOPER_ACCEPTED",
    "DI-26-08": "CARRIED_OPEN_DISCLOSED",
    "DI-26-09": "CARRIED_OPEN_BY_RULING",
    "DI-26-10": "CARRIED_OPEN_BY_RULING",
}

REQUIRED_LIMITATION_IDS: Final[tuple[str, ...]] = (
    "KL-RESULT-02-UNREACHABLE",
    "KL-DEMO0-ZERO-OF-EIGHTY",
    "KL-FIXTURE-ONLY",
)

# D27-15: the certifying command, run fresh at 27-06, over the real run root.
CERTIFYING_REPLAY_COMMAND: Final[str] = (
    "./.venv/Scripts/python.exe tests/test_demo1a_certification_replay.py"
)

_SCORE_WORD_RE: Final[re.Pattern[str]] = re.compile(r"(?i)score|grade|rating|percent")

_DI_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^## (DI-2[56]-\d\d): (.+)$", re.MULTILINE)

# One column-0 ledger line: `DISPOSITION <failure_id> <node_id> <code> -- <reason>`. DI-26-03's own
# line spells `-` in the node-id slot (it names no close-run node id); the regex still matches it,
# and callers that need only close-run failures filter on node-id membership afterward.
_DISPOSITION_LINE_RE: Final[re.Pattern[str]] = re.compile(
    r"^DISPOSITION (\S+) (\S+) (\S+) -- (.*)$", re.MULTILINE
)

_R2_SUMMARY_RE: Final[re.Pattern[str]] = re.compile(
    r"^R2_FULL_SUITE_SUMMARY: \d+ failed, (\d+) passed", re.MULTILINE
)
_R2_FAILED_RE: Final[re.Pattern[str]] = re.compile(
    r"^R2_FULL_SUITE_FAILED: FAILED (\S.*)$", re.MULTILINE
)


# ---------------------------------------------------------------------------------------------
# Read-only git, and the pure helpers everything else is built on.
# ---------------------------------------------------------------------------------------------


def _git_blob(revision: str, path: str) -> str:
    """Read-only: the blob id of `path` at `revision`, via `git rev-parse`."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "rev-parse", f"{revision}:{path}"],
        capture_output=True,
        text=True,
        check=True,
    )
    return completed.stdout.strip()


def _git_show_bytes(revision: str, path: str) -> bytes:
    """Read-only: the raw bytes of `path`'s blob at `revision`, via `git show`."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "show", f"{revision}:{path}"],
        capture_output=True,
        check=True,
    )
    return completed.stdout


def _ls_files(pattern: str) -> tuple[str, ...]:
    """Read-only: the sorted tracked paths `git ls-files` returns for one pathspec pattern."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "ls-files", "--", pattern],
        capture_output=True,
        text=True,
        check=True,
    )
    return tuple(sorted(line for line in completed.stdout.splitlines() if line))


def _derived_group_paths() -> dict[str, tuple[str, ...]]:
    """Read-only: the four directory-scoped groups' path tuples, each independently re-derived
    from a `git ls-files` pattern -- never from `EXPECTED_GROUP_PATHS` itself."""
    fixture_all = _ls_files("tests/fixtures/demo1a")
    return {
        "contracts": tuple(
            sorted(
                (*_ls_files("schemas/demo1a_*.schema.json"), "src/hayes_verify/demo1a_contracts.py")
            )
        ),
        "approved_profile": _ls_files(
            "docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json"
        ),
        "fixture_scenarios": tuple(path for path in fixture_all if "/golden/" not in path),
        "golden_packages": _ls_files("tests/fixtures/demo1a/golden"),
    }


def _digest_problems(
    record: dict, blob_by_path: dict[str, str], canonical_by_path: dict[str, str]
) -> list[str]:
    """Pure: one problem string per path in `blob_by_path` whose record entry is missing, or whose
    `git_blob`/`canonical_json_sha256` disagrees with `blob_by_path`/`canonical_by_path`.

    Flattens `record["groups"]` into one path -> entry map first, so a caller does not need to know
    which group a path lives in. `canonical_by_path` carries an entry only for a path whose blob
    parses to a JSON object; a path absent from it must carry no `canonical_json_sha256` in the
    record, and vice versa.
    """
    flat: dict[str, dict] = {}
    for entries in record.get("groups", {}).values():
        for entry in entries:
            flat[entry["path"]] = entry

    problems: list[str] = []
    for path, want_blob in blob_by_path.items():
        entry = flat.get(path)
        if entry is None:
            problems.append(f"{path}: missing entry")
            continue
        if entry.get("git_blob") != want_blob:
            problems.append(f"{path}: git_blob {entry.get('git_blob')!r} != {want_blob!r}")
        want_canonical = canonical_by_path.get(path)
        got_canonical = entry.get("canonical_json_sha256")
        if want_canonical is None:
            if got_canonical is not None:
                problems.append(f"{path}: unexpected canonical_json_sha256 {got_canonical!r}")
        elif got_canonical != want_canonical:
            problems.append(
                f"{path}: canonical_json_sha256 {got_canonical!r} != {want_canonical!r}"
            )
    return problems


def _ledger_dispositions(text: str) -> dict[str, tuple[str, str]]:
    """Pure: `failure_id -> (node_id, disposition_code)`, parsed from column-0 `DISPOSITION ` lines.

    DI-26-03's own line is included (node_id `-`, since it names no close-run node id); a caller
    that needs only the eight close-run failures filters on node-id membership in
    `PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS` afterward.
    """
    result: dict[str, tuple[str, str]] = {}
    for match in _DISPOSITION_LINE_RE.finditer(text):
        failure_id, node_id, code, _reason = match.groups()
        result[failure_id] = (node_id, code)
    return result


def _ledger_disposition_reasons(text: str) -> dict[str, str]:
    """Pure: `failure_id -> reason`, the free text after `-- ` on the same column-0 lines
    `_ledger_dispositions` reads."""
    return {match.group(1): match.group(4) for match in _DISPOSITION_LINE_RE.finditer(text)}


def _ledger_evidence_headings(text: str) -> dict[str, str]:
    """Pure: `failure_id -> the nearest preceding '## ' section heading`, the ledger section each
    `DISPOSITION` line was recorded under."""
    lines = text.replace("\r\n", "\n").split("\n")
    headings: dict[str, str] = {}
    current = ""
    for line in lines:
        if line.startswith("## "):
            current = line[3:].strip()
            continue
        match = _DISPOSITION_LINE_RE.match(line)
        if match:
            headings[match.group(1)] = current
    return headings


def _deferred_item_headings(text: str) -> dict[str, str]:
    """Pure: `DI-2[56]-NN -> title`, parsed from `## DI-2[56]-NN: <title>` headings."""
    return dict(_DI_HEADING_RE.findall(text))


def _v3_0_suite_bar(text: str) -> tuple[int, tuple[str, ...]]:
    """Pure: `(v3_0_passed, v3_0_failed_node_ids)`, parsed from `19-CLOSE-MEASUREMENTS.md`'s own
    `R2_FULL_SUITE_SUMMARY`/`R2_FULL_SUITE_FAILED` lines (SS K, run 2)."""
    summary_match = _R2_SUMMARY_RE.search(text)
    assert summary_match is not None, "R2_FULL_SUITE_SUMMARY line not found"
    passed = int(summary_match.group(1))
    failed = tuple(_R2_FAILED_RE.findall(text))
    return passed, failed


def _di_id_from_failure_id(failure_id: str) -> str:
    """Pure: `DI-25-01a` -> `DI-25-01`; `DI-25-02` -> `DI-25-02` (no trailing letter to strip)."""
    if failure_id[-1].isalpha() and failure_id[-1].islower():
        return failure_id[:-1]
    return failure_id


def _render_citation(citation: dict) -> str:
    """Pure: one Markdown-safe rendering of a known-limitation citation."""
    if "test" in citation:
        return f"`{citation['path']}::{citation['test']}`"
    if "section" in citation:
        return f"`{citation['path']}` -- {citation['section']}"
    return f"`{citation['path']}`"


def render_certification_markdown(record: dict) -> str:
    """The one renderer: title, opening statement, a digest-groups table per group, the replay
    proof, the suite bar, the close-run failures, the debt register, the known limitations, and a
    closing line naming the JSON as the source of truth. No `%`, no score wording."""
    lines: list[str] = ["# DEMO-1A Certification", "", record["opening_statement"], ""]
    lines.append(f"Measured at commit `{record['measured_at_commit']}`.")
    lines.append("")

    if "supersedes" in record:
        supersedes = record["supersedes"]
        lines.append("## Supersedes")
        lines.append("")
        lines.append(f"Certifying commit: `{supersedes['certifying_commit']}`")
        lines.append(f"Record blob: `{supersedes['record_blob']}`")
        lines.append(f"Measurement commit: `{supersedes['measurement_commit']}`")
        lines.append(f"Measurement blob: `{supersedes['measurement_blob']}`")
        lines.append("")
        lines.append(supersedes["statement"])
        lines.append("")

    for group in EXPECTED_GROUP_PATHS:
        lines.append(f"## Digest group: {group}")
        lines.append("")
        lines.append("| Path | Blob | Canonical sha256 |")
        lines.append("|---|---|---|")
        for entry in record["groups"].get(group, []):
            canonical = entry.get("canonical_json_sha256") or "n/a"
            lines.append(f"| {entry['path']} | {entry['git_blob']} | {canonical} |")
        lines.append("")

    replay_proof = record["replay_proof"]
    lines.append("## Replay proof")
    lines.append("")
    lines.append(f"Command: `{replay_proof['command']}`")
    lines.append("")
    lines.append(f"Measurement record: `{replay_proof['measurement_record']}`")
    lines.append("")
    lines.append("Scenarios:")
    for scenario in replay_proof["scenarios"]:
        lines.append(f"- {scenario}")
    lines.append("")

    suite_bar = record["suite_bar"]
    lines.append("## Suite bar")
    lines.append("")
    lines.append(f"v3.0 passed: {suite_bar['v3_0_passed']}")
    lines.append("")
    lines.append("v3.0 failed node ids:")
    for node_id in suite_bar["v3_0_failed_node_ids"]:
        lines.append(f"- {node_id}")
    lines.append("")

    lines.append("## Close-run failures")
    lines.append("")
    lines.append("| Failure | DI | Node | Disposition | Reason | Evidence |")
    lines.append("|---|---|---|---|---|---|")
    for failure in record["close_run_failures"]:
        lines.append(
            "| {failure_id} | {di_id} | {node_id} | {disposition} | {reason} | {evidence} |".format(
                **failure
            )
        )
    lines.append("")

    resolved = [failure for failure in record["close_run_failures"] if "resolution" in failure]
    if resolved:
        lines.append("## Resolutions recorded outside Phase 27")
        lines.append("")
        for failure in resolved:
            resolution = failure["resolution"]
            lines.append(f"### {failure['failure_id']}")
            lines.append("")
            lines.append(resolution["statement"])
            lines.append("")

    lines.append("## Debt register")
    lines.append("")
    lines.append("| DI | Title | Disposition | Close-run failures | Citation |")
    lines.append("|---|---|---|---|---|")
    for item in record["debt_register"]:
        failure_ids = ", ".join(item["close_run_failure_ids"]) or "none"
        lines.append(
            f"| {item['di_id']} | {item['title']} | {item['disposition']} | "
            f"{failure_ids} | {item['citation']} |"
        )
    lines.append("")

    lines.append("## Known limitations")
    lines.append("")
    for index, limitation in enumerate(record["known_limitations"], start=1):
        lines.append(f"{index}. **{limitation['limitation_id']}** -- {limitation['statement']}")
        for citation in limitation["citations"]:
            lines.append(f"   - {_render_citation(citation)}")
    lines.append("")

    lines.append(
        "This Markdown view is generated from `docs/demo1a/DEMO_1A_CERTIFICATION.json`, "
        "the source of truth."
    )
    return "\n".join(lines) + "\n"


def _synthetic_record() -> dict:
    """A minimal, in-memory-only record `render_certification_markdown` can render without
    touching disk -- never written anywhere."""
    return {
        "record_type": "DEMO1A_CERTIFICATION",
        "measured_at_commit": "0" * 40,
        "opening_statement": (
            "Synthetic record. It certifies the build, not any target's compliance."
        ),
        "not_a_compliance_claim": True,
        "groups": {group: [] for group in EXPECTED_GROUP_PATHS},
        "close_run_failures": [],
        "debt_register": [],
        "suite_bar": {"v3_0_passed": 0, "v3_0_failed_node_ids": []},
        "known_limitations": [],
        "replay_proof": {
            "command": CERTIFYING_REPLAY_COMMAND,
            "scenarios": [],
            "measurement_record": "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json",
        },
    }


def _load() -> dict:
    return json.loads(CERTIFICATION_JSON_PATH.read_bytes().decode("utf-8"))


def _defined_test_names(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return {
        node.name
        for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    }


def _markdown_problems(view_text: str, record: dict) -> list[str]:
    """WR-02: `[]` when `view_text` is exactly what `render_certification_markdown` renders for
    `record`; otherwise one problem naming the first differing line number. Splitting on `"\\n"`
    (never `splitlines()`) so a trailing appended line is compared against the padding `None`
    `zip_longest` supplies, rather than being silently dropped."""
    expected = render_certification_markdown(record)
    if view_text == expected:
        return []
    expected_lines = expected.split("\n")
    view_lines = view_text.split("\n")
    for number, (want, got) in enumerate(zip_longest(expected_lines, view_lines), start=1):
        if want != got:
            return [f"line {number}: expected {want!r}, got {got!r}"]
    return []


def _debt_register_coverage_problems(register: dict) -> list[str]:
    """WR-03: every register key is covered by exactly one of the two pinned rule maps
    (`_DEBT_ITEM_FAILURE_IDS`, `_DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES`), and every register
    disposition is in the closed `DISPOSITIONS` vocabulary -- not just the entries the two maps
    happen to name."""
    problems: list[str] = []
    covered = set(_DEBT_ITEM_FAILURE_IDS) | set(_DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES)
    register_keys = set(register)
    for di_id in sorted(register_keys - covered):
        problems.append(f"{di_id}: not covered by either rule map")
    for di_id in sorted(covered - register_keys):
        problems.append(f"{di_id}: named by a rule map but absent from the register")
    for di_id, entry in register.items():
        disposition = entry.get("disposition")
        if disposition not in DISPOSITIONS:
            problems.append(f"{di_id}: disposition {disposition!r} not in the closed vocabulary")
    return problems


def _ledger_disposition_problems(text: str) -> list[str]:
    """WR-04: every failure id appearing on more than one column-0 `DISPOSITION` line is reported,
    and every node id other than `-` that does too -- the check `_ledger_dispositions`'s dict build
    cannot make, since a second line for the same failure id silently overwrites the first."""
    problems: list[str] = []
    failure_ids: list[str] = []
    node_ids: list[str] = []
    for match in _DISPOSITION_LINE_RE.finditer(text):
        failure_id, node_id, _code, _reason = match.groups()
        failure_ids.append(failure_id)
        if node_id != "-":
            node_ids.append(node_id)

    failure_counts: dict[str, int] = {}
    for failure_id in failure_ids:
        failure_counts[failure_id] = failure_counts.get(failure_id, 0) + 1
    for failure_id, count in failure_counts.items():
        if count > 1:
            problems.append(f"{failure_id}: {count} DISPOSITION lines, expected exactly one")

    node_counts: dict[str, int] = {}
    for node_id in node_ids:
        node_counts[node_id] = node_counts.get(node_id, 0) + 1
    for node_id, count in node_counts.items():
        if count > 1:
            problems.append(f"{node_id}: {count} DISPOSITION lines, expected exactly one")
    return problems


def _is_tracked(relative_path: str) -> bool:
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "ls-files",
            "--error-unmatch",
            "--",
            relative_path,
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    return completed.returncode == 0


# ---------------------------------------------------------------------------------------------
# The twelve tests.
# ---------------------------------------------------------------------------------------------


def test_the_certification_opens_by_certifying_the_build_not_any_targets_compliance() -> None:
    record = _load()
    assert "certifies the build" in record["opening_statement"]
    assert "not any target's compliance" in record["opening_statement"]
    assert record["not_a_compliance_claim"] is True


def test_every_digest_group_carries_exactly_its_declared_paths() -> None:
    record = _load()
    derived = _derived_group_paths()
    for group, expected in EXPECTED_GROUP_PATHS.items():
        got = tuple(entry["path"] for entry in record["groups"][group])
        assert got == expected, group
    for group in _DERIVED_GROUPS:
        assert derived[group] == EXPECTED_GROUP_PATHS[group], group


def test_every_digest_matches_the_committed_blob_at_head() -> None:
    record = _load()
    measured_at_commit = record["measured_at_commit"]
    blob_by_path: dict[str, str] = {}
    canonical_by_path: dict[str, str] = {}
    for entries in record["groups"].values():
        for entry in entries:
            path = entry["path"]
            head_blob = _git_blob("HEAD", path)
            commit_blob = _git_blob(measured_at_commit, path)
            assert head_blob == commit_blob, path
            blob_by_path[path] = head_blob
            if path.endswith(".json"):
                raw = _git_show_bytes(measured_at_commit, path)
                try:
                    parsed = json.loads(raw.decode("utf-8"))
                except (UnicodeDecodeError, json.JSONDecodeError):
                    parsed = None
                if isinstance(parsed, dict):
                    canonical_by_path[path] = contracts.document_sha256(parsed)
    assert _digest_problems(record, blob_by_path, canonical_by_path) == []


def test_the_digest_check_fires_on_a_drifted_or_dropped_entry() -> None:
    path = EXPECTED_GROUP_PATHS["approved_profile"][0]
    blob_by_path = {path: "b" * 40}
    canonical_by_path = {path: "c" * 64}
    good_record = {
        "groups": {
            "approved_profile": [
                {"path": path, "git_blob": "b" * 40, "canonical_json_sha256": "c" * 64}
            ]
        }
    }
    assert _digest_problems(good_record, blob_by_path, canonical_by_path) == []

    altered = json.loads(json.dumps(good_record))
    altered["groups"]["approved_profile"][0]["canonical_json_sha256"] = "d" + "c" * 63
    problems = _digest_problems(altered, blob_by_path, canonical_by_path)
    assert any("canonical_json_sha256" in problem for problem in problems), problems

    dropped = {"groups": {"approved_profile": []}}
    problems = _digest_problems(dropped, blob_by_path, canonical_by_path)
    assert any("missing entry" in problem for problem in problems), problems


def test_every_close_run_failure_has_exactly_one_disposition() -> None:
    record = _load()
    failures = record["close_run_failures"]
    node_ids = tuple(failure["node_id"] for failure in failures)
    assert node_ids == PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS

    ledger_text = LEDGER_PATH.read_text(encoding="utf-8")
    assert _ledger_disposition_problems(ledger_text) == []
    ledger = _ledger_dispositions(ledger_text)
    by_node = {
        node_id: (failure_id, code)
        for failure_id, (node_id, code) in ledger.items()
        if node_id in PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS
    }
    assert set(by_node) == set(PHASE_TWENTY_SIX_CLOSE_RUN_FAILED_NODE_IDS)

    for failure in failures:
        assert failure["disposition"] in DISPOSITIONS, failure
        expected_failure_id, expected_code = by_node[failure["node_id"]]
        assert failure["failure_id"] == expected_failure_id, failure
        assert failure["disposition"] == expected_code, failure
        if failure["disposition"] == "UNFIXED_WITHIN_RULES":
            assert failure["reason"].strip() != "", failure


def test_every_deferred_item_appears_once_in_the_debt_register() -> None:
    record = _load()
    register = {entry["di_id"]: entry for entry in record["debt_register"]}
    assert len(register) == len(record["debt_register"]), "duplicate di_id in debt_register"
    assert _debt_register_coverage_problems(register) == []

    phase25_text = (
        REPO_ROOT
        / ".planning"
        / "phases"
        / "25-deterministic-collectors-evaluators"
        / "deferred-items.md"
    ).read_text(encoding="utf-8")
    phase26_text = (
        REPO_ROOT
        / ".planning"
        / "phases"
        / "26-assessment-package-orchestration-entry-point"
        / "deferred-items.md"
    ).read_text(encoding="utf-8")
    headings = {**_deferred_item_headings(phase25_text), **_deferred_item_headings(phase26_text)}
    assert set(headings) == set(register)
    assert len(headings) == len(register)

    for di_id, entry in register.items():
        assert entry["title"] == headings[di_id], di_id

    ledger_text = LEDGER_PATH.read_text(encoding="utf-8")
    ledger = _ledger_dispositions(ledger_text)

    for di_id, failure_ids in _DEBT_ITEM_FAILURE_IDS.items():
        entry = register[di_id]
        assert tuple(entry["close_run_failure_ids"]) == failure_ids, di_id
        if di_id in {"DI-26-01", "DI-26-02"}:
            assert entry["disposition"] == "V3_0_ACCEPTED_RESIDUAL", di_id
            continue
        codes = {ledger[failure_id][1] for failure_id in failure_ids}
        expected = "FIXED_IN_PHASE_27" if codes == {"FIXED_IN_PHASE_27"} else "UNFIXED_WITHIN_RULES"
        assert entry["disposition"] == expected, (di_id, codes)

    for di_id, expected_disposition in _DEBT_ITEM_DISPOSITIONS_WITHOUT_FAILURES.items():
        entry = register[di_id]
        assert entry["close_run_failure_ids"] == [], di_id
        assert entry["disposition"] == expected_disposition, di_id

    assert register["DI-25-05"]["disposition"] == "CARRIED_OPEN_DISCLOSED"


def test_the_d2_residual_is_exactly_the_v3_0_pair() -> None:
    record = _load()
    close_measurements_text = (
        REPO_ROOT
        / ".planning"
        / "phases"
        / "19-outputs-tooling-guarantees-the-terminal-gate"
        / "19-CLOSE-MEASUREMENTS.md"
    ).read_text(encoding="utf-8")
    passed, failed_ids = _v3_0_suite_bar(close_measurements_text)

    suite_bar = record["suite_bar"]
    assert tuple(suite_bar["v3_0_failed_node_ids"]) == failed_ids
    assert suite_bar["v3_0_passed"] == 2481
    assert suite_bar["v3_0_passed"] == passed

    di_2601_node = next(
        failure["node_id"]
        for failure in record["close_run_failures"]
        if failure["failure_id"] == "DI-26-01"
    )
    di_2602_node = next(
        failure["node_id"]
        for failure in record["close_run_failures"]
        if failure["failure_id"] == "DI-26-02"
    )
    assert {di_2601_node, di_2602_node} == set(failed_ids)


def test_the_known_limitations_include_the_required_three_and_every_citation_resolves() -> None:
    record = _load()
    limitations = record["known_limitations"]
    ids = [entry["limitation_id"] for entry in limitations]
    assert len(ids) == len(set(ids)), ids
    for required in REQUIRED_LIMITATION_IDS:
        assert required in ids, required

    for entry in limitations:
        for citation in entry["citations"]:
            assert _is_tracked(citation["path"]), citation
            path = REPO_ROOT / citation["path"]
            if "test" in citation:
                assert citation["test"] in _defined_test_names(path), citation
            if "section" in citation:
                assert citation["section"] in path.read_text(encoding="utf-8"), citation

    unfixed_failure_ids = [
        failure["failure_id"]
        for failure in record["close_run_failures"]
        if failure["disposition"] == "UNFIXED_WITHIN_RULES"
    ]
    expected_unfixed_ids = {f"KL-UNFIXED-{failure_id}" for failure_id in unfixed_failure_ids}
    assert expected_unfixed_ids <= set(ids), expected_unfixed_ids - set(ids)


def test_the_certification_carries_no_aggregate_score() -> None:
    record = _load()

    def _walk_keys(node: object) -> list[str]:
        keys: list[str] = []
        if isinstance(node, dict):
            for key, value in node.items():
                keys.append(key)
                keys.extend(_walk_keys(value))
        elif isinstance(node, list):
            for item in node:
                keys.extend(_walk_keys(item))
        return keys

    offending = [key for key in _walk_keys(record) if _SCORE_WORD_RE.search(key)]
    assert offending == [], offending

    assert "%" not in CERTIFICATION_JSON_PATH.read_text(encoding="utf-8")
    assert "%" not in CERTIFICATION_MD_PATH.read_text(encoding="utf-8")


def test_the_markdown_view_is_generated_from_the_record() -> None:
    """Not a byte comparison: both sides are decoded to `str` via `read_text(encoding="utf-8")`
    and `render_certification_markdown`'s own in-memory joins, so the check holds under any
    locally-configured `core.autocrlf` and needs no `.gitattributes` `-text` pin -- this file is
    never byte-compared against a second, independently-stored copy the way a golden package is
    (H12's raw-LF discipline is instead a Task 2 acceptance criterion, checked directly on
    bytes)."""
    record = _load()
    rendered = render_certification_markdown(record)
    assert CERTIFICATION_MD_PATH.read_text(encoding="utf-8") == rendered
    view = CERTIFICATION_MD_PATH.read_text(encoding="utf-8")
    assert _markdown_problems(view, record) == []


def test_the_markdown_check_fires_on_an_edited_view() -> None:
    synthetic = _synthetic_record()
    rendered = render_certification_markdown(synthetic)
    edited = rendered + "EDITED BY HAND\n"
    assert edited != rendered
    assert edited != render_certification_markdown(synthetic)
    assert _markdown_problems(edited, synthetic) != []


def test_the_replay_proof_names_the_fresh_command_and_the_three_goldens() -> None:
    record = _load()
    replay_proof = record["replay_proof"]
    assert replay_proof["command"] == CERTIFYING_REPLAY_COMMAND
    assert tuple(replay_proof["scenarios"]) == tuple(
        path for path, _recipe in CERTIFICATION_REPLAY_SCENARIOS
    )
    assert replay_proof["measurement_record"] == "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json"


def test_the_markdown_problems_helper_fires_on_an_edit_anywhere() -> None:
    """WR-02: the tautology `test_the_markdown_check_fires_on_an_edited_view` never ran the real
    comparison. `_markdown_problems` is that comparison, proven to fire on an edit appended to the
    view and on a one-character edit in the middle of the rendered text."""
    record = _synthetic_record()
    rendered = render_certification_markdown(record)
    assert _markdown_problems(rendered, record) == []

    appended = rendered + "EDITED BY HAND\n"
    assert _markdown_problems(appended, record) != []

    index = len(rendered) // 2
    while not rendered[index].isalpha():
        index += 1
    replacement = "X" if rendered[index] != "X" else "Y"
    edited_middle = rendered[:index] + replacement + rendered[index + 1 :]
    assert edited_middle != rendered
    assert _markdown_problems(edited_middle, record) != []


def test_every_debt_register_entry_is_covered_by_a_rule_and_the_closed_vocabulary() -> None:
    """WR-03: the union of the two pinned rule maps' keys equals `set(register)`, and every
    register disposition is in the closed `DISPOSITIONS` vocabulary -- not just the entries the two
    maps happen to name."""
    record = _load()
    register = {entry["di_id"]: entry for entry in record["debt_register"]}
    assert _debt_register_coverage_problems(register) == []

    planted = dict(register)
    planted["DI-26-11"] = {
        "di_id": "DI-26-11",
        "title": "Planted entry outside both rule maps",
        "disposition": "ANYTHING",
        "close_run_failure_ids": [],
        "citation": "n/a",
    }
    problems = _debt_register_coverage_problems(planted)
    assert any("DI-26-11" in problem for problem in problems), problems
    assert any("ANYTHING" in problem for problem in problems), problems

    changed = json.loads(json.dumps(register))
    some_key = next(iter(sorted(changed)))
    changed[some_key]["disposition"] = "ANYTHING"
    problems = _debt_register_coverage_problems(changed)
    assert any("ANYTHING" in problem for problem in problems), problems


def test_the_ledger_carries_exactly_one_disposition_per_failure() -> None:
    """WR-04: a second column-0 `DISPOSITION` line for a failure id already carrying one is
    reported by name, rather than silently overwriting the first in `_ledger_dispositions`'s dict
    build."""
    ledger_text = LEDGER_PATH.read_text(encoding="utf-8")
    assert _ledger_disposition_problems(ledger_text) == []

    duplicated = ledger_text + (
        "\nDISPOSITION DI-25-03b tests/test_lint_line_length_regression.py::"
        "test_the_gate_surface_and_the_ruff_config_reach_agree FIXED_IN_PHASE_27 -- "
        "planted duplicate\n"
    )
    problems = _ledger_disposition_problems(duplicated)
    assert any("DI-25-03b" in problem for problem in problems), problems


# ---------------------------------------------------------------------------------------------
# 27-14 (R27-01): re-certification by supersession, and DI-25-03b's developer resolution recorded
# beside an unchanged disposition (design decisions 1-3, 27-14-PLAN.md). No re-ruling: every check
# below reads committed records and reports drift; it never authors a ruling.
# ---------------------------------------------------------------------------------------------

# Design decision 1: the superseded package's pinned identity -- the certifying commit the
# developer accepted at CERT (GATE_RULING_COMMIT), that record's own blob, and its certifying
# measurement's commit and blob. Never re-derived: a later edit to any of these four values is
# exactly what T-27-89 (the acceptance read as extending, or the superseded package lost) needs.
SUPERSEDED_CERTIFYING_COMMIT: Final[str] = "f8d913d32d6a4f3cb2cf8e4c30c356adb687e9cc"
SUPERSEDED_CERTIFICATION_BLOB: Final[str] = "c04c2bee21ea13ce853532ffe6af5542fbebf4fd"
SUPERSEDED_MEASUREMENT_COMMIT: Final[str] = "92176e20b251c6accd0abc11fcc3060605eb6c4c"
SUPERSEDED_MEASUREMENT_BLOB: Final[str] = "6fdc060bf55676aa4534a537d9916ee5988e90a6"

# The commit that recorded the developer's CERT and UNFIXED-DI-25-03b rulings (27-09-SUMMARY.md
# SS Task 2 -- Checkpoint Status). Redeclared here as a data constant, following the same
# convention `test_demo1a_certification_gate_record.py`'s own `RULING_RECORD_COMMIT` already uses,
# rather than imported: this module must not import that one (it imports this one instead).
GATE_RULING_COMMIT: Final[str] = "e92a5c7ad69653a36d3b977fa19e79033edbba5c"

# Design decision 2: the one certifying-suite failure the developer resolved outside every Phase
# 27 file set, and the three full commit SHAs the developer's own ruled text names.
DEVELOPER_RESOLVED_FAILURE_IDS: Final[tuple[str, ...]] = ("DI-25-03b",)
DEVELOPER_RESOLUTION_COMMITS: Final[tuple[str, ...]] = (
    "8e99dd42f632e8f157cd7d80417f95b058fbe70a",
    "95e2d99b2fb72d792ea28362fe5b0a3304daa6ee",
    "074858bff62f56de2a72e249abe578b896afa23b",
)

# The checkpoint gate record's own path, relative to the repository root (design decision 2's
# pinned `ruling.path`, and design decision 1's `cert_ruling.path`).
_GATE_RECORD_REL_PATH: Final[str] = (
    ".planning/phases/27-certification-the-closing-review-gate/27-CHECKPOINT-DEMO1B-GATE.md"
)


def _git_rev_list(revision: str) -> tuple[str, ...]:
    """Read-only: every commit id `git rev-list <revision>` prints (T-1-11: no verb beyond
    `rev-list`, no write, no lock; no merge verb is used)."""
    completed = subprocess.run(
        ["git", "--no-optional-locks", "-C", str(REPO_ROOT), "rev-list", revision],
        capture_output=True,
        text=True,
        check=True,
    )
    return tuple(completed.stdout.split())


def _commit_touched_paths(commit: str) -> tuple[str, ...]:
    """Read-only: the sorted paths `commit` touches, via `git diff-tree --no-commit-id --name-only
    -r --no-renames` (design decision 3: a rename yields both paths; no merge verb is used)."""
    completed = subprocess.run(
        [
            "git",
            "--no-optional-locks",
            "-C",
            str(REPO_ROOT),
            "diff-tree",
            "--no-commit-id",
            "--name-only",
            "-r",
            "--no-renames",
            commit,
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    return tuple(sorted(line for line in completed.stdout.splitlines() if line))


def _phase_twenty_seven_file_set() -> frozenset[str]:
    """Pure over the committed tree (design decision 3): the union of every path listed under
    `files_modified:` in every `27-NN-PLAN.md`'s frontmatter, across all Phase 27 plans including
    the gap-closure plans -- the "Phase 27 file set" a developer resolution commit must sit outside
    of."""
    paths: set[str] = set()
    for plan_path in sorted(_PHASE_DIR.glob("27-*-PLAN.md")):
        in_block = False
        for line in plan_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("files_modified:"):
                in_block = True
                continue
            if not in_block:
                continue
            if line.startswith("  - "):
                paths.add(line[len("  - ") :].strip())
                continue
            in_block = False
    return frozenset(paths)


def test_the_certification_supersedes_the_accepted_package_by_record() -> None:
    record = _load()
    supersedes = record["supersedes"]
    assert set(supersedes) == {
        "certifying_commit",
        "record_blob",
        "measurement_commit",
        "measurement_blob",
        "cert_ruling",
        "reason_ruling",
        "statement",
    }
    assert supersedes["certifying_commit"] == SUPERSEDED_CERTIFYING_COMMIT
    assert supersedes["record_blob"] == SUPERSEDED_CERTIFICATION_BLOB
    assert supersedes["measurement_commit"] == SUPERSEDED_MEASUREMENT_COMMIT
    assert supersedes["measurement_blob"] == SUPERSEDED_MEASUREMENT_BLOB

    cert_path = CERTIFICATION_JSON_PATH.relative_to(REPO_ROOT).as_posix()
    measurement_path = "docs/demo1a/DEMO_1A_CERTIFYING_MEASUREMENT.json"
    assert _git_blob(SUPERSEDED_CERTIFYING_COMMIT, cert_path) == SUPERSEDED_CERTIFICATION_BLOB
    assert (
        _git_blob(SUPERSEDED_MEASUREMENT_COMMIT, measurement_path) == SUPERSEDED_MEASUREMENT_BLOB
    )

    assert supersedes["cert_ruling"] == {
        "path": _GATE_RECORD_REL_PATH,
        "item": "CERT",
        "ruling_commit": GATE_RULING_COMMIT,
    }

    close_rulings_text = (_PHASE_DIR / "27-CLOSE-RULINGS.md").read_text(encoding="utf-8")
    assert supersedes["reason_ruling"]["section"] in close_rulings_text
    assert "R27-01" in supersedes["reason_ruling"]["section"]
    assert supersedes["statement"].strip() != ""

    measured_at_commit = record["measured_at_commit"]
    assert SUPERSEDED_CERTIFYING_COMMIT in _git_rev_list(measured_at_commit)
    assert measured_at_commit != SUPERSEDED_CERTIFYING_COMMIT


def test_every_resolution_names_developer_commits_outside_the_phase_27_file_set() -> None:
    """Every path this test reads about a developer commit comes from a read-only `git diff-tree`
    over an already-committed SHA (D27-14's own commits, made outside this milestone's tooling
    entirely); nothing here writes anything."""
    record = _load()
    failures = record["close_run_failures"]
    with_resolution = tuple(
        failure["failure_id"] for failure in failures if "resolution" in failure
    )
    assert with_resolution == DEVELOPER_RESOLVED_FAILURE_IDS

    measured_at_commit = record["measured_at_commit"]
    ancestry = set(_git_rev_list(measured_at_commit))
    file_set = _phase_twenty_seven_file_set()

    superseded = json.loads(
        _git_show_bytes(SUPERSEDED_CERTIFYING_COMMIT, "docs/demo1a/DEMO_1A_CERTIFICATION.json")
    )
    superseded_by_id = {
        failure["failure_id"]: failure for failure in superseded["close_run_failures"]
    }

    for failure_id in with_resolution:
        failure = next(f for f in failures if f["failure_id"] == failure_id)
        assert failure["disposition"] == "UNFIXED_WITHIN_RULES", failure
        resolution = failure["resolution"]
        assert resolution["resolved_by"] == "developer", resolution
        assert resolution["within_phase_27_rules"] is False, resolution
        assert resolution["commits"] == list(DEVELOPER_RESOLUTION_COMMITS), resolution
        for commit in resolution["commits"]:
            assert commit in ancestry, commit
            for path in _commit_touched_paths(commit):
                assert path not in file_set, (commit, path)
        without_resolution = {
            key: value for key, value in failure.items() if key != "resolution"
        }
        assert without_resolution == superseded_by_id[failure_id], failure_id
