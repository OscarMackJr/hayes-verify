# Phase 27: Certification & the Closing Review Gate - Pattern Map

**Mapped:** 2026-09-25
**Files analyzed:** 13 new/modified files (from CONTEXT.md/RESEARCH.md's file list; exact module
names are Claude's Discretion per CONTEXT.md, so this table maps by *role*, not by a name the
planner has not yet chosen)
**Analogs found:** 13 / 13 (every file has at least a role-match; several have an exact match)

Everything below was read directly from the tree at HEAD `860f6aa110` (2026-09-25), the same
commit RESEARCH.md is pinned to. Line numbers are cited per excerpt so re-reads are unnecessary.

## File Classification

| New/Modified File (role, discretionary name) | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `src/hayes_verify/demo1a_certification.py` (digest/record builder) | service (record builder) | transform (digest computation over committed content) | `src/hayes_verify/demo1a_profile_approval_gate.py` | role-match (checkpoint-record shape); digest logic is exact-match to `demo1a_contracts.py` |
| `docs/demo1a/DEMO_1A_CERTIFICATION.json` | config/record (data artifact) | batch (one-shot generated document) | `docs/demo1a/DEMO_1A_APPROVED_SUPPORTED_CONTROL_PROFILE.json` (schema-shaped record) / `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json` (digest-bearing record) | role-match |
| `docs/demo1a/DEMO_1A_CERTIFICATION.md` (generated MD view) | config/record (generated prose) | transform (JSON → MD projection) | `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.md` (generated from its JSON twin by `demo1a_reconciliation.py`) | exact-match |
| `tests/test_demo1a_certification.py` | test | request-response (pure function assertions) | `tests/test_demo1a_profile_checkpoint_record.py` | exact-match (same "fails if any entry dropped or digest drifts" shape) |
| `src/hayes_verify/demo1a_certification_replay.py` (fresh replay driver, Recommended option 2 per RESEARCH.md) | service (thin replay-proof module) | request-response (drives one pure call, writes JSON output) | `src/hayes_verify/demo1a_run_entrypoint.py` (`replay_sealed_package`, `build_fixture_providers`, `main`) | exact-match (imports and drives the same function; does not reimplement it) |
| `tests/test_demo1a_certification_replay.py` | test | request-response | `tests/test_demo1a_run_entrypoint.py` | role-match |
| `src/hayes_verify/demo1a_certification_checkpoint.py` (checkpoint-record module: parser + `OFFERED_OPTIONS`/`APPROVING_OPTIONS` + refusal chain) | service (checkpoint machinery) | event-driven (state machine over a markdown ruling record) | `src/hayes_verify/demo1a_profile_approval_gate.py` | exact-match |
| `tests/test_demo1a_certification_checkpoint.py` | test | request-response | `tests/test_demo1a_profile_checkpoint_record.py` | exact-match |
| `.planning/phases/27-.../27-REVIEW-PACKET.md` (packet, agent-written, rules on nothing) | config/record (prose + pinned option labels) | batch (generated once, read at checkpoint time) | `.planning/phases/23-.../23-REVIEW-PACKET.md` | exact-match |
| `.planning/phases/27-.../27-CHECKPOINT-....md` (skeleton record, then orchestrator-only rulings) | config/record (governance record) | event-driven (NOT YET ASKED → ruled, orchestrator-only writes) | `.planning/phases/23-.../23-CHECKPOINT-PROFILE-REVIEW.md` | exact-match |
| RECON-01/02 supersession record (new file under `docs/demo1a/` or `.planning/phases/27-.../`, D27-11) + its test-side consumption edit to `tests/test_demo1a_reconciliation.py` | config/record + test edit | event-driven (append-only, dated, cited) | `docs/demo1a/DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`/`.md` (Phase 20's own dated reconciliation record) | role-match; the append-only/cited-not-re-pinned convention itself is documented in `demo1a_reconciliation.py:1-17` and `tests/test_demo1a_reconciliation.py:1-17` |
| DI-25-01 gap-closure touch point (test-side re-derivation in `tests/test_demo1a_demo0_byte_unchanged.py`, per D27-12 option 2) | test (modification, not new file) | request-response (assertion re-derivation) | the file itself; docstring at `tests/test_demo1a_demo0_byte_unchanged.py:12-14` names the premise that must be replaced without weakening | exact-match (self) |
| DI-25-03 gap-closure disposition (checkpoint item, not a code fix; `.claude/hooks/` is out of scope to edit) | N/A — routes to checkpoint | N/A | `tests/test_lint_line_length_regression.py:744` (`test_the_gate_surface_and_the_ruff_config_reach_agree`) is the failing test to re-confirm at Wave 0, not to edit | N/A — no analog needed, this is a disclosure, not a build |
| `PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS` widening + module-count pin bump + `.gitattributes` new `-text` pins | config (governance pin edits) | transform (cardinality-checked set literal edits) | `src/hayes_verify/demo1a_profile_ancestry.py:203-237`; `tests/test_demo1a_phase_governance.py:199-245`; `.gitattributes` (tail, Phase 26 block) | exact-match |

## Pattern Assignments

### Checkpoint-record module — `src/hayes_verify/demo1a_certification_checkpoint.py`

**Analog:** `src/hayes_verify/demo1a_profile_approval_gate.py` (full file read; 787 lines)

**Imports pattern** (lines 120-130):
```python
from __future__ import annotations

import re
from pathlib import Path
from typing import Final

from hayes_verify import demo1a_applicability_resolution as resolution
from hayes_verify import demo1a_contracts as contracts
from hayes_verify import demo1a_git_reader as reader
from hayes_verify import demo1a_profile_conditions as conditions
from hayes_verify import demo1a_profile_consumption_gate as phase21_gate
```
Follow the same shape: import the lower-level machinery module (`demo1a_checkpoint_ancestry` /
`demo1a_git_reader`) rather than re-implementing git access; Phase 27's module should import from
this Phase 23 module only for *shape reference*, not composition (Phase 27's own checkpoint is a
new, independent record — it does not extend the Phase 23 gate).

**Pinned option-label constants** (lines 161-183) — copy this shape verbatim for Phase 27's own
items, replacing the seven Phase 23 item ids with Phase 27's item set (certification
accept/reject, target repo/SHA/owner-approval free text, profile/class options, single-use
authorization draft, CLAUDE.md amendment draft, and Phase 23 items 5/6/7 restated as separate
Phase 27 items):
```python
RULING_ITEM_IDS: Final[tuple[str, ...]] = ("O6", "M1", "M2", "V1", "E1", "F1", "B1")
RULING_ITEM_TITLES: Final[dict[str, str]] = {
    "O6": "Condition 6 ownership by the Phase 27 target gate",
    ...
}
OFFERED_OPTIONS: Final[dict[str, tuple[str, ...]]] = {
    "O6": ("Accept: Phase 27 owns it", "Reject: it excludes"),
    ...
}
APPROVING_OPTIONS: Final[dict[str, frozenset[str]]] = {
    "O6": frozenset({"Accept: Phase 27 owns it"}),
    ...
}
```
D27-05 requires the profile/class options carry **no** recommendation label — unlike Phase 23's M2
item, which explicitly marks R2 as "Agent recommendation, not a ruling" (`23-REVIEW-PACKET.md:67`
— do not copy that specific pattern for Phase 27's equivalent item).

**First-match refusal chain, resolved by name at call time** (lines 223-233, with the walking
function at lines 610-632) — this is the load-bearing "declared order is the enforced order"
pattern (IN-01 of `23-REVIEW.md`) and should be reused verbatim in shape for any consumption gate
Phase 27's certification record needs:
```python
_APPROVAL_CHECKS: Final[tuple[tuple[str, str], ...]] = (
    (PROFILE_EMS_PIN_NOT_CONFIRMED, "_pin_confirmed"),
    (PROFILE_RULING_RECORD_NOT_PHASE_TWENTY_THREE, "_record_path_is_phase_twenty_three"),
    ...
)
...
def approved_profile_refusal(profile: dict, *, repository_root: Path, reachable_from: str) -> str | None:
    ...
    namespace = globals()
    for code, predicate in _APPROVAL_CHECKS:
        if not namespace[predicate](profile, text):
            return code
    return None
```

**The record parser (pure, markdown-grammar based)** (lines 377-505): `_lines`, `_item_sections`,
`_ruling_spans`, `_selection`, `ruled_options`, `question_as_asked`. Reuse this exact parsing
approach for the skeleton/ruling record: item sections delimited by `## <Id> — <title>` headings,
ruling body delimited by the `RULING_SECTION_HEADING_PATTERN` import from
`demo1a_profile_consumption_gate` (imported here as `phase21_gate`), selection line matched by
`_SELECTION_PATTERN = r'^\*\*Option selected \(verbatim\):\*\* "(.*)"$'` (line 332). Phase 27's
record should declare its own grammar constants rather than import Phase 23's, since it is an
independent record, but the parsing functions' shape (pure, `text -> dict[str, str | None]`,
`None` meaning unruled) should be copied exactly.

**Free-text item convention** (documented, not code) — `23-CHECKPOINT-PROFILE-REVIEW.md:25`: "A
free-text answer is recorded as the option `Other`, with the text in the notes." D27-06's
target-repo/SHA/owner-approval items and D27-08's "adopt with edits" branch should reuse this
convention verbatim rather than invent a new free-text mechanism (RESEARCH.md § Checkpoint-record
machinery to reuse, "How a free-text item fits").

---

### Skeleton checkpoint record — `.planning/phases/27-.../27-CHECKPOINT-....md`

**Analog:** `.planning/phases/23-supported-control-profile-its-approval-gate/23-CHECKPOINT-PROFILE-REVIEW.md` (full file read; 204 lines)

**Structure to copy verbatim** (lines 1-60): opening statement naming what the record is and which
requirement it answers; "Written by an agent; every unasked or unruled field is unruled on
purpose" paragraph quoting CLAUDE.md § Human checkpoints verbatim; "Only the orchestrator writes a
ruling field, and only verbatim" paragraph; "Committed alone, before any tracking write" paragraph;
"A partial ruling closes only what it covers" paragraph; "Never auto-approvable" paragraph naming
all three `workflow.*` flags plus the standing unattended ruling by name.

**Per-item shape** (lines 62-76, one item shown, repeat per item):
```markdown
## O6 — Condition 6 ownership by the Phase 27 target gate

**Presented in:** 23-REVIEW-PACKET.md § O6

**Question as asked:** <verbatim question text, matching the packet exactly>

**Options offered, in order:** "Accept: Phase 27 owns it"; "Reject: it excludes" (multiSelect false)

### Developer Ruling

**Option selected (verbatim):** "Accept: Phase 27 owns it"

**Free-text notes (verbatim):** none

**Provenance:** asked and answered on 2026-09-19 through the orchestrator's own AskUserQuestion
call in the main session; not relayed through any subagent; recorded verbatim, with no paraphrase,
normalisation or translation.
```
Before the checkpoint is performed, every `### Developer Ruling` body reads `NOT YET ASKED` /
`NOT YET RULED` instead of the filled example above — this file shows the record **after** ruling
only because it is the only committed example in the tree; Phase 27's plan-authored skeleton must
ship in the unruled state (D27-01, D27-02).

**Mechanical disposition-derivation section** (lines 174-205) — copy this shape for Phase 27's own
post-ruling derivation table (option selected vs. pinned approving option vs. disposition), with
the same "this section is a mechanical derivation, not a ruling" framing (line 181-182).

---

### Review packet — `.planning/phases/27-.../27-REVIEW-PACKET.md`

**Analog:** `.planning/phases/23-supported-control-profile-its-approval-gate/23-REVIEW-PACKET.md` (lines 1-120 read directly; remainder is data tables, same shape repeated)

**Opening framing** (lines 1-11) — copy verbatim in spirit:
```markdown
**Prepared by an agent. It rules on nothing.** This packet exists so that the seven checkpoint
items can be ruled on from the committed records rather than from an agent's summary of them.
Every ... below is generated from ..., and `tests/test_demo1a_profile_checkpoint_record.py` fails
if any of it is dropped or altered. Nothing here is a ruling, an approval or a default.
```

**"Already ruled, not asked again" section** (lines 13-26) — Phase 27's equivalent must list: the
v4.0 charter Qs, the Contracts D1/D3/D4/D7, the Phase 23 O6 ruling ("Accept: Phase 27 owns it"),
and R26-01..06 — exactly as CONTEXT.md's canonical_refs section instructs.

**"Not asked at this checkpoint" section** (lines 28-35) — this is the exact section D27-07's items
5/6/7 belong in, restated as **items Phase 27 itself asks** (not "not asked", since D27-07 selects
"Ask as separate items"). Model Phase 27's own packet on this shape but invert the framing: items
5/6/7 move from Phase 23's "not asked" list into Phase 27's own "asked, but explicitly not a
DEMO-1B precondition" list, per D27-07's verbatim text.

**"Questions as they will be asked" section** (lines 37-108) — copy this exact per-item shape:
`### <Id>` heading, `**Header:**` (short AskUserQuestion header string), `**Question:**` (full
text matching the checkpoint record's `Question as asked` line byte-for-byte — enforced by
`tests/test_demo1a_profile_checkpoint_record.py::test_the_review_packet_presents_every_item_with_its_question_and_options_verbatim`,
see below), then a bulleted list of each option with its one-line consequence.

---

### Certification digest builder — `src/hayes_verify/demo1a_certification.py`

**Analog:** `src/hayes_verify/demo1a_contracts.py` (canonical-JSON digest helpers, lines 515-531)

```python
def canonical_json_bytes(document: dict) -> bytes:
    """The canonical-JSON bytes of `document`.

    Delegates to `aa4_run_record_sink.serialize_record` (D21-05) -- this module never restates
    its `json.dumps` call, so the contracts and the sealed run records share one canonicalisation.
    """
    return serialize_record(document).encode("utf-8")


def document_sha256(document: dict) -> str:
    """The sha256 hex digest of `canonical_json_bytes(document)`.

    Insertion-order independent, because it is derived from the sorted-key serialization, never
    from `document`'s own dict iteration order (D21-06 edge: ordering).
    """
    return hashlib.sha256(canonical_json_bytes(document)).hexdigest()
```

**CORRECTION to RESEARCH.md:** the research document's Code Examples section and its "Certification
digest inputs" table both cite a function named `canonical_json_sha256`. That name **does not
exist** in `demo1a_contracts.py` — `grep -rn canonical_json_sha256 src/` returns no matches. The
real function is `document_sha256(document: dict) -> str`, confirmed at lines 524-531 above. Use
`contracts.canonical_json_bytes` and `contracts.document_sha256` (imported as
`from hayes_verify import demo1a_contracts as contracts`), not the non-existent name.

**JSON-Schema validation pattern** to reuse for a `DEMO_1A_CERTIFICATION.json` schema, if the
planner adds one (`jsonschema`, `Draft202012Validator`) — every prior `demo1a_*` schema in
`schemas/demo1a_*.schema.json` follows the same pattern; `demo1a_contracts.py:503-512`
(`assessment_package_problems`) shows the "schema errors if any, else semantic problems, never
both" composition to mirror for a certification-record validator.

---

### Replay-proof module — `src/hayes_verify/demo1a_certification_replay.py`

**Analog:** `src/hayes_verify/demo1a_run_entrypoint.py` (`replay_sealed_package` at lines 809-857;
`build_fixture_providers` at lines 860-895; `main` CLI shape at lines 919-928+)

**The function to import and drive, unchanged** (lines 809-819):
```python
def replay_sealed_package(
    sealed: dict,
    *,
    registry: Mapping[str, target_resolution.TargetRegistration],
    run_root: Path | None = None,
    clock: ClockProvider,
    repository_evidence_provider: acquisition.RepositoryEvidenceProvider,
    platform_evidence_provider: acquisition.PlatformEvidenceProvider,
    ems_repository_root: Path,
) -> dict:
```
D27-15 requires a **fresh run** of this exact function over the three goldens, at the certifying
commit — RESEARCH.md's "Recommended: option 2" is to write a small new dedicated module that
imports `replay_sealed_package`, `build_fixture_providers`, and a clock provider (`default_clock`
at line 329) directly, rather than widening `demo1a_run_entrypoint.py`'s own `main()` CLI (option
1). This keeps the already-verified Phase 26 entry point untouched.

**Fixture-provider construction** (lines 860-895) — reuse `build_fixture_providers` unchanged;
do not reimplement registry/evidence-path loading.

**Output location** — `evidence/` is gitignored at `.gitignore:12`; write the replay's fresh JSON
output under `evidence/demo1a_runs/` (Phase 21 D4's run-root rule), never under `docs/demo1a/`
where it would need a `.gitattributes` pin.

---

### RECON-01/02 supersession record

**Analog:** `src/hayes_verify/demo1a_reconciliation.py` (module docstring, lines 1-17) and
`tests/test_demo1a_reconciliation.py` (module docstring, lines 1-17; failing test at lines 688-696)

**The exact constant and failing assertion this supersedes:**
```python
# src/hayes_verify/demo1a_reconciliation.py:99
BRANCH_MEASUREMENT_COMMIT: Final[str] = "c83f6bbb964e15b1ed2c4342ee23c13bef8158ed"
```
```python
# tests/test_demo1a_reconciliation.py:688-696
def test_no_tracked_population_path_has_moved_since_the_measurement_commit(fresh_record) -> None:
    """The record pins this branch by SHA so a later commit cannot move it silently. If a commit
    after the measurement commit *did* touch a population path, this fails and the record needs a
    dated supersession, not a new pin."""
    head_blobs = _ls_tree_map("HEAD")
    for row in fresh_record["rows"]:
        if not row["presence_class"].startswith("TRACKED"):
            continue
        assert head_blobs.get(row["path"]) == row["branch_blob"], row["path"]
```

**The docstring that names the required response, quoted exactly** (`demo1a_reconciliation.py:7-14`
via `tests/test_demo1a_reconciliation.py:1-17`, both carry the same text):
> "The response is a dated supersession record — a new measurement, written down, with its date and
> cause — and never a silent re-pin of these literals."

**Established append-only convention to follow (never edit `BRANCH_MEASUREMENT_COMMIT`'s literal
value in place):** add a new, separately named constant (e.g. `SUPERSEDING_MEASUREMENT_COMMIT`,
Claude's Discretion on naming) alongside — never replacing — `BRANCH_MEASUREMENT_COMMIT`; write a
new dated record file under `docs/demo1a/` (same directory as
`DEMO_1A_ORIGIN_MAIN_RECONCILIATION.json`/`.md`, which is Phase 20's own dated reconciliation
record and the closest direct analog for JSON+MD shape); edit
`test_no_tracked_population_path_has_moved_since_the_measurement_commit`'s comparison target with
an inline citation of the new record's path and date, never a bare literal edit with no
accompanying record.

**Ordering constraint (D27-17):** this record must be built **after** the phase's last
`.gitattributes` edit, or it is stale the moment it's written.

---

### DI-25-01 gap closure (test-side, not a new file)

**Analog:** the target file itself — `tests/test_demo1a_demo0_byte_unchanged.py`

**The premise that no longer holds** (docstring lines 12-14, per RESEARCH.md's own citation):
> "This repository runs `core.autocrlf=true` with no `.gitattributes`."

Current measured value: `.git/config` reads `[core] autocrlf = false` (an untracked, local
override). RESEARCH.md's § "DI-25-01 root cause" lays out four candidate fixes with consequences;
option 2 (re-deriving the `git hash-object`-equivalent comparison in Python, independent of the
local `core.autocrlf` setting, rather than trusting git's own clean filter) is the strongest
candidate that respects D27-12's hard limits (no DEMO-0 artifact rewrite, no weakening of the
assertion's strength). The planner should treat this file's own existing assertion shape
(`assert computed == _git("hash-object", "--", path), path`) as the analog to preserve in strength
while changing what `computed` is compared against.

---

## Shared Patterns

### Governance pin widening (declared paths, module count, `.gitattributes`)
**Source:** `src/hayes_verify/demo1a_profile_ancestry.py:203-237`; `tests/test_demo1a_phase_governance.py:199,245`; `.gitattributes` (tail)
**Apply to:** every new tracked file this phase adds.

```python
# src/hayes_verify/demo1a_profile_ancestry.py:203-237
PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS: Final[frozenset[str]] = frozenset(
    {
        ...  # one literal path per line; currently 26 entries
    }
)
_require_cardinality(
    "PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS",
    PHASE_TWENTY_FOUR_TO_TWENTY_SEVEN_DECLARED_PATHS,
    26,  # bump this literal in the same commit that adds/removes a path
)
```
```python
# tests/test_demo1a_phase_governance.py:245
assert len(module_paths) == 19, sorted(p.name for p in module_paths)
```
Every new `demo1a_*.py` module bumps 19 → 20 (or higher, one per new module) and needs a one-line
docstring entry in that test's own explanatory listing, matching the existing "plan NN added
`demo1a_....py`" style exactly.

```
# .gitattributes tail, Phase 26 block (comment convention to copy)
# Phase 26 (plan 26-05, PACKAGE-02/T-26-52). Three golden assessment packages this phase seals by
# driving the real entry point (D26-01) and byte-comparing them via ...
# Scoped to exactly these three paths, never a repository-wide `* text=auto` (T-1-11).
tests/fixtures/demo1a/golden/phase26-fixture-repository-run/package.json -text
...
```
Any new Phase 27 artifact a test byte-compares needs its own `-text` line with the same
explanatory-comment convention (WR-02/N1/N2/Phase-26-goldens precedent), and this must be the
phase's **last** `.gitattributes` edit (D27-17), landing before the RECON supersession measurement.

### Credential sweep (no action needed beyond tracking)
**Source:** `tests/test_aa4_suite_credential_sweep.py:351` (`test_no_real_credential_or_key_material_in_the_repository`)
**Apply to:** every new tracked file. The sweep derives its surface from `git ls-files` unioned
with untracked-but-not-ignored files, so it automatically covers any new tracked file — no manual
registration step, only `git add` before the certifying full-suite run.

### Line-length regression gate
**Source:** `tests/test_lint_line_length_regression.py:400` (`_PINNED_SINGLE_TOKEN_CARVE_OUT_COUNT = 16`), `:744` (`test_the_gate_surface_and_the_ruff_config_reach_agree`)
**Apply to:** every new `src/hayes_verify/demo1a_*.py` and `tests/test_demo1a_*.py` file. Falls
automatically under the gate's `gated` surface; avoid needing a 17th carve-out entry by reflowing
long lines instead.

### Checkpoint machinery, never auto-approved
**Source:** CLAUDE.md § Human checkpoints; `23-CHECKPOINT-PROFILE-REVIEW.md:48-52`
**Apply to:** the checkpoint task itself, and both the checkpoint module and the skeleton record.
```markdown
**Never auto-approvable.** This checkpoint carries `gate="blocking"` and is never satisfied by
agent-authored text. It is never auto-approved, whatever `workflow.auto_advance`,
`workflow._auto_chain_active` or `workflow.human_verify_mode` says, and whatever the standing
unattended ruling says -- that ruling stops *at* this gate. An executor that reaches the checkpoint
task halts and returns; it does not call `AskUserQuestion` and it does not write to this file.
```

### Full-suite background invocation, exit-code-honest
**Source:** RESEARCH.md § Code Examples, itself sourced from `19-CLOSE-MEASUREMENTS.md` § H
**Apply to:** Wave 5's certifying full-suite run.
```bash
./.venv/Scripts/python.exe -m pytest -q -rf -p tests.aa4_suite_netblock \
  > "<scratch-output-path>/full-suite.txt" 2>&1; \
  echo "EXIT=$?" >> "<scratch-output-path>/full-suite.txt"
# Read the summary and EXIT= lines FROM THE FILE, never from a piped exit code.
```

## No Analog Found

None. Every file Phase 27 needs has at least a role-match analog already in the `demo1a_*` module
family; this phase is explicitly a "compile and gate" phase over Phases 20-26's own established
machinery (RESEARCH.md § Summary), not new invention.

## Corrections to Upstream Documents

- **RESEARCH.md's `canonical_json_sha256` does not exist.** Every citation of that name (§ Summary,
  § Certification digest inputs, § Code Examples) should read `document_sha256` — confirmed by
  direct grep against `src/` returning zero matches for `canonical_json_sha256` and by reading
  `demo1a_contracts.py:515-531` directly, where the real function is defined and documented.

## Metadata

**Analog search scope:** `src/hayes_verify/demo1a_*.py` (all), `tests/test_demo1a_*.py`
(targeted), `.planning/phases/{20,21,23,26}-*/`, `.gitattributes`, `src/hayes_verify/portfolio_certification_gate.py` (shape-only, per CONTEXT.md's own instruction)
**Files scanned:** `demo1a_profile_approval_gate.py` (787 lines, full), `demo1a_profile_ancestry.py`
(lines 190-239), `demo1a_checkpoint_ancestry.py` (275 lines, full), `demo1a_contracts.py` (lines
495-531), `demo1a_run_entrypoint.py` (targeted: lines 809-928+, grep for definitions),
`demo1a_reconciliation.py` (grep + targeted), `tests/test_demo1a_reconciliation.py` (lines 1-20,
680-699), `tests/test_demo1a_profile_checkpoint_record.py` (def names only, 1000 lines total),
`23-CHECKPOINT-PROFILE-REVIEW.md` (204 lines, full), `23-REVIEW-PACKET.md` (lines 1-120 + grep),
`portfolio_certification_gate.py` (lines 1-60, shape only), `.gitattributes` (tail 40 lines),
`tests/test_demo1a_phase_governance.py` (grep), `tests/test_lint_line_length_regression.py`
(grep), `tests/test_aa4_suite_credential_sweep.py` (grep).
**Pattern extraction date:** 2026-09-25
