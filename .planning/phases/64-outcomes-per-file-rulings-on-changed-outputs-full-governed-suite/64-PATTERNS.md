# Phase 64: Outcomes -- Per-File Rulings on Changed Outputs & Full Governed Suite - Pattern Map

**Mapped:** 2026-11-24
**Files analyzed:** 22 new/modified paths (12 inline-constant modules counted one by one)
**Analogs found:** 21 / 22 (1 partial: the full-run classifier against a node-level basis only covers 98 of 301 files)

All line numbers are at HEAD `c6aba3fd67`. Every python command starts with `./.venv/Scripts/python.exe`.
Agent-written. It rules on nothing. Bindings: D64-01..14 (64-CONTEXT.md), R64-01..04 (developer rulings) and R64-05
(agent pick) in 64-RULINGS-PLAN.md.

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|---|---|---|---|---|
| `tests/test_ems_v2_<name>.py` (R64-05: generator + D64-03 determinism tests + `main()`) | test + generator | batch / file-I/O | `tests/test_ems_v2_run_records.py:126-142` (fresh derivation + load-bearing flipped byte); `tests/test_run_service_entry.py:279-315` (`_case`/`_run`) | exact (test) / role-match (generator) |
| `docs/ems_v2/ems_v2_run_service_package_golden.json` (new, R64-01) | data golden | file-I/O | `docs/ems_v2/ems_v2_run_records_2_0_3.json` (committed bytes, LF, re-derived by test) | role-match |
| `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (whole-file replace, only on Accept) | data golden | file-I/O | itself; read by `tests/test_run_service_replay.py:145-170` | exact |
| `tests/test_run_service_entry.py` (seam; 4 constants + `PACKAGE_GOLDEN_PATH` :56 re-point) | test constants | transform | itself :54-67, :909-918 | exact |
| `tests/test_run_service_crash_matrix.py` (22 sites) | test constants | transform | itself :1565-1574, :1962-1968 | exact |
| `tests/test_run_service_retained_seal.py` (3), `retained_entry` (2), `retained_gaps` (1), `retained_recovery` (1), `retained_gaps_two` (1), `resume` (2), `replay` (4), `duplicate` (2), `ledger` (1) | test constants | transform | `tests/test_run_service_retained_seal.py:53-59`; `tests/test_run_service_replay.py:61-65` | exact |
| `tests/test_run_service_command.py` (5 sites, R64-04) | test constants | transform | itself :526-531 + R63-03 one-line precedent | exact |
| `.planning/phases/64-*/64-WOUT-PACKET.md` (review packet, D64-04/06) | record (question packet) | n/a | `.planning/phases/50-*/50-CHECKPOINT-XF-PACKET.md` | exact |
| `.planning/phases/64-*/64-WOUT-RULINGS.md` (per-file rulings) | record (rulings, test input) | n/a | `63-PACKET-RULINGS.md`, `63-WREG-RULINGS.md`; rendered form `50-CHECKPOINT-XF.md` | exact |
| `.planning/phases/64-*/64-DISPATCH-CHECK.py.txt` | governance script | batch (git facts -> pure legs) | `63-DISPATCH-CHECK.py.txt` (whole file) | exact |
| `.planning/v6.5-DISPATCH-RULE.md` (append-only section) | record | n/a | its own `## Planning ruling R63-03 (verbatim)` + `## The R63-03 exception (Phases 63-64)` :198-216 | exact |
| `.planning/phases/64-*/64-WREG-CLASSIFY.py.txt` + `64-WREG-EXPECTED.txt` (full-run classifier, D64-14) | governance script | batch | `63-WREG-CLASSIFY.py.txt`, `63-WREG-EXPECTED.txt` | role-match (basis wider, see No Analog) |
| full-run record (`64-RUN-RECORD.md` or similar) | record | n/a | `.planning/phases/55-*/55-RUN-RECORD.md` | exact |
| `tests/suite_shards.json` (R62-01 row for the new module; F2 numbers, both only by D64-09 ruling) | config | n/a | rows :110-118; `insert_row` in `63-DISPATCH-CHECK.py.txt:969-980` | exact (row) / none (numbers: D7 has no exception yet) |
| `tests/test_ems_v2_run_records_purity.py` (RV24 wording :1175-1182 only) | test (docstring/comment) | n/a | itself | exact |
| `.planning/REQUIREMENTS.md` (WREC-01 :61-64 + traceability :121) | record | n/a | ticked rows :42/:119 (WGOV-01) | exact |
| `tests/test_v62_closing_packet.py` (R63-04 node, P1) | n/a -- not edited (R64-03: Keep old / Stop only) | n/a | n/a | n/a |

## Pattern Assignments

### `tests/test_ems_v2_<name>.py` (generator + determinism test, R64-05)

**Analog A (determinism + load-bearing leg):** `tests/test_ems_v2_run_records.py`.

Module docstring shape (:1-17): "What this proves." / "What this does not prove." / "Reproduction (never a bare
interpreter, T-1-28):" followed by the venv command. Imports (:19-37) are `from __future__ import annotations`, stdlib,
`pytest`, then `hayes_verify.*`. Path constants:
```python
REPO_ROOT: Final[Path] = Path(__file__).resolve().parents[1]
STAGED_PATH: Final[Path] = REPO_ROOT / "docs/ems_v2/ems_v2_run_records_2_0_3.json"
STAGED_LENGTH: Final[int] = 15340
STAGED_SHA256: Final[str] = (
    "f1570977fa0001bd24e4b72394d036fb"
    "712967dca34d4e3a71dc0cad7937ccc6"
)
```
Byte-property helper (:101-111) -- one problem per failed property, including CR:
```python
def _staged_problems(data: bytes) -> list[str]:
    problems: list[str] = []
    if len(data) != STAGED_LENGTH:
        problems.append(f"length: {len(data)} is not {STAGED_LENGTH}")
    digest = hashlib.sha256(data).hexdigest()
    if digest != STAGED_SHA256:
        problems.append(f"sha256: {digest} is not {STAGED_SHA256}")
    if b"\r" in data:
        problems.append("cr: a CR")
    return problems
```
The D64-03 model test and its load-bearing leg (:126-142):
```python
def test_the_staged_records_equal_a_fresh_derivation(inputs: reader.ReaderInputs) -> None:
    staged = STAGED_PATH.read_bytes()
    fresh = rr.build_records_bytes(inputs, APPROVED_CONTROL_IDS)
    assert fresh == staged
    assert _staged_problems(staged) == []
    assert chain.record_bytes(json.loads(staged.decode("utf-8"))) == staged

def test_the_staged_digest_check_is_load_bearing() -> None:
    """One flipped byte, in memory only: the helper the test above relies on reports it."""
    staged = STAGED_PATH.read_bytes()
    changed = bytearray(staged)
    changed[len(changed) // 2] ^= 0x01
    problems = _staged_problems(bytes(changed))
    assert len(problems) == 1, problems
    assert problems[0].startswith("sha256:"), problems
    assert _staged_problems(staged) == []
```
Phase 64 adds: a two-regeneration leg (`fresh_1 == fresh_2`, D64-03), and the accepted set read from the committed
`64-WOUT-RULINGS.md` (research § Determinism test shape: "before any ruling it is empty and only the two-run
determinism leg is live").

**Analog B (the real code path, D64-02):** `tests/test_run_service_entry.py:279-315`.
```python
def _case(tmp_path: Path) -> tuple[Path, Path]:
    case = tmp_path / f"case{next(_UNIQUE)}"
    store_root = case / "store"
    repository_root = case / "repo"
    store_root.mkdir(parents=True)
    (repository_root / "docs" / "demo3").mkdir(parents=True)
    for name in (".git", "evidence", "generated", ".planning"):
        (repository_root / name).mkdir()
    for name in BOUND_FILES:
        shutil.copyfile(
            REPO_ROOT / "docs" / "demo3" / name, repository_root / "docs" / "demo3" / name
        )
    return store_root, repository_root

def _run(store_root: Path, repository_root: Path, **overrides) -> dict:
    arguments = {
        "request": copy.deepcopy(VALID_REQUEST),
        "authorization": copy.deepcopy(VALID_AUTHORIZATION),
        "applicability_records": _records(),
        "fixture_directory": CLEAN_DIRECTORY,
        "consumed_ids": frozenset(),
        "now": NOW,
        "hayes_code_commit": HAYES_COMMIT,
        "store_root": store_root,
        "repository_root": repository_root,
        **overrides,
    }
    request = arguments.pop("request")
    authorization = arguments.pop("authorization")
    return entry.run(request, authorization, **arguments)
```
Outputs captured from `store_root / "runs" / envelope["run_id"] / "package.json"` and `"terminal.json"` (research
§ Code Examples: 28818 B `500a8e73...`, 7374 B `06fbadbd...`). Import the helpers the way sibling modules do
(`tests/test_run_service_resume.py:57-69`, `tests/test_run_service_replay.py:35-45`):
```python
from test_run_service_authorization import NOW, VALID_AUTHORIZATION, VALID_REQUEST
from test_run_service_entry import (
    HAYES_COMMIT,
    PACKAGE_GOLDEN_PATH,
    PINNED_RECORDS,
    _case,
    _run,
    _sealed_state,
)
```
Layer-2 producers: do not call asserting helpers such as `observed_verify_boundaries`
(`tests/test_run_service_crash_matrix.py:1647-1669`, which asserts `VERIFY_TERMINAL_SHA256` at :1665). Rebuild the
scenario with the same building blocks and capture the envelope instead:
```python
roots = _crashed_case(*VERIFY_START, tmp_path, monkeypatch)
envelope = _run(roots["store_root"], roots["repository_root"],
                consumed_ids=store.read_consumed_ids(**roots), now=NEXT_NOW)
# capture envelope["terminal_record_sha256"], envelope["package_sha256"]; no assertion on constants
```
`monkeypatch` must stay a parameter, never `with ... as monkeypatch:` (sweep in `tests/test_demo1b_consumption_record.py:925`, 63-PATTERNS.md § Sweep-safe monkeypatch form). Use `pytest.MonkeyPatch.context() as patch` in `main()`, where there is no fixture.

**Reading the committed rulings record at HEAD (accepted set):** copy `_rulings_text`
(`tests/test_ems_v2_run_records_purity.py:1174-1195`) with the RV24-corrected wording:
```python
blob = subprocess.run(
    ["git", f"--git-dir={REPO_ROOT / '.git'}", "--no-replace-objects",
     "cat-file", "blob", f"HEAD:{RULINGS_RECORD}"],
    capture_output=True, check=True,
).stdout
return blob.decode("utf-8")
```
Count accepted files by an exact line prefix (as `_ruled_pin_lines` :1198-1204 does), never a substring.

**Generator edit table (research § Generator shape, Pitfall 2):** each constant site is `(path, line, owning constant,
old literal, expected count 1)`; `--apply` refuses a path not in the table and refuses if the old literal is not
found exactly once at its line. Never a global replace: `89c5f652`, `94826fc0`, `991ca255` must not change at
`tests/test_run_service_retained.py:72`, `tests/test_run_service_terminal.py:82,84`, `tests/test_demo3_run_request.py:43`.

**Forbidden content:** the bytes `ems_v2_decision_reader` (exact five-file list in
`tests/test_ems_v2_decision_reader_purity.py`), `demo1b_run`, and any line over 100 columns
(`tests/test_lint_line_length_regression.py:555`).

---

### `docs/ems_v2/ems_v2_run_service_package_golden.json` (new data golden, R64-01)

**Analog:** `docs/ems_v2/ems_v2_run_records_2_0_3.json` -- a committed `ems_v2_`-prefixed data file whose bytes a test
re-derives byte for byte (`_staged_problems` above: length, sha256, no CR). Write raw bytes from the run directory's
`package.json`; never through text mode (repo `autocrlf=true`; 63-PATTERNS.md § Install of staged bytes). Admitted by
`NEW_GLOBS` `^docs/ems_v2/ems_v2_[a-z0-9_.]+$` (`63-DISPATCH-CHECK.py.txt:126`). `docs/demo3/FIXTURE_RUN_PACKAGE.json`
stays byte-unchanged (R64-01).

### `docs/run_service/TERMINAL_RECORD_GOLDEN.json` (whole-file replace)

**Analog / reader:** `tests/test_run_service_replay.py:145-170`:
```python
def test_the_terminal_golden_is_independently_consistent() -> None:
    data = TERMINAL_GOLDEN_PATH.read_bytes()
    assert len(data) == TERMINAL_LENGTH
    assert hashlib.sha256(data).hexdigest() == TERMINAL_SHA256
    record = json.loads(data)
    assert chain.record_bytes(record) == data
    ...
    package_bytes = PACKAGE_GOLDEN_PATH.read_bytes()
    assert record["package_sha256"] == hashlib.sha256(package_bytes).hexdigest() == PACKAGE_SHA256
```
Coupling: terminal golden + package golden + replay constants (`:61-64`) must be accepted together, or this green test
turns red (research § Coupling, Pitfall 3). The packet section states this at its top.

### Inline-constant modules (D64-01: constant lines only)

**Analog:** the constants themselves; two shapes exist and both must keep line length (same-length hex):
```python
# one-line form (tests/test_run_service_entry.py:66-67, replay :61-64, retained_seal :56)
TERMINAL_SHA256: Final[str] = "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
TERMINAL_LENGTH: Final[int] = 9862
# wrapped form (crash_matrix :1565-1574, retained_seal :53-55/:57-59, entry :916-918): the hex is on its own line
VERIFY_TERMINAL_SHA256: Final[str] = (
    "df48a55de08c2b62b6b033b3658d329d27256b2d2227d5136438df4bd6c5a9fe"
)
# tuple-member form (crash_matrix SEAL_ENVELOPES["finish"] :1962-1968)
        "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb",
        "94826fc054f00e95cf2344d31f67e779ad37dc7b64d56754d53647e1c71fe2a3",
# inline assertion form (command :526-531)
            assert envelope["terminal_record_sha256"] == (
                "991ca255a333bee43932840b9bebc369ead337776813f6b6ccd75ffedb26b2eb"
            )
```
The research table (64-RESEARCH.md § Per-file map, lines 269-286) is the site list: 48 sites in 12 modules, plus the
`PACKAGE_GOLDEN_PATH` re-point at `tests/test_run_service_entry.py:56`:
```python
PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "demo3" / "FIXTURE_RUN_PACKAGE.json"
# R64-01 re-point, ruled with the entry module's file:
PACKAGE_GOLDEN_PATH = REPO_ROOT / "docs" / "ems_v2" / "ems_v2_run_service_package_golden.json"
```
(imported by entry_sources :41, replay :38, resume :60, retained_gaps :53). Leave provenance comments ("Pre-registered
at planning (43-13-PLAN.md)" at entry :909, :914; crash_matrix :1563, :1919, :2729, :3860) untouched; disclose in the
packet (research § Anti-patterns). The 7 R64-02 nodes (entry :577-580, 4 entry_sources params, replay detail_changed
plant :229-233, resume :580-596) are never edited before their own per-node ruling.

### `tests/test_run_service_command.py` (R64-04)

**Analog:** the R63-03 one-line exception, expressed as dispatch-check constants (`63-DISPATCH-CHECK.py.txt:75-86`):
```python
R6303_PATH = "tests/test_run_service_command.py"
R6303_OLD = b"    blob = request_contract.CONFIRMED_AUTHORITY_BLOB\n"
R6303_NEW = b"    blob = request_contract.APPLICABILITY_AUTHORITY_BLOB\n"
R6303_COMPANION = "docs/run_service/PINNED_APPLICABILITY_RECORDS.json"
```
Phase 64 adds the five ruled `(old_line, new_line)` byte pairs (sites :527, :530, :761, :1226, :1229) under the WOUT-01
Accept that names this file; every other byte stays equal to "BASE + R63-03 line". `MEASURED_BOUND_FILES` :736-756
must not change.

---

### `64-WOUT-PACKET.md` (review packet, D64-04/D64-06)

**Analog:** `.planning/phases/50-test-governance-expected-failures-nyquist/50-CHECKPOINT-XF-PACKET.md`.
Status paragraph (:3-11): "prepared by an agent ... This packet rules on nothing and records no answer ... Any option
labelled "(Recommended)" is the agent's recommendation ... selecting it is the developer's act ...
`workflow.auto_advance` does not apply". Then a call plan and one section per item with machine-read lines:
```
### XF cert

- Header: XF cert
- Cluster: DEMO-1A certification
- Question: Fix or keep: ... (50-XF-DIAGNOSIS.md:272, ...) ... Fix these three, or keep them as expected failures?
- Option 1 (keep) label: Keep as expected (Recommended)
- Option 1 (keep) description: ...
- Option 2 (fix) label: Fix in the re-plan
- Option 2 (fix) description: ...
- Recommendation basis (agent, not a ruling): ...
```
Phase 64 sections, one per output file in a fixed order (batches of <= 4): attribution flags first (D64-06), coupling
note (research § Coupling), value table `(site, constant, old, new, cause)`, full diff, then Header/Question/Option
lines with Accept / Keep old / Stop (D64-05). The two packet nodes (R64-03) offer Keep old / Stop only. The 7 R64-02
nodes get their own questions: Rewrite (rewrite shown) / Keep red / Stop.

### `64-WOUT-RULINGS.md` (rulings record)

**Analog (hand-written per question):** `63-PACKET-RULINGS.md` (26 lines) and `63-WREG-RULINGS.md`:
```
## P1 -- tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs

**Asked:** 2026-11-23, by the orchestrator's own AskUserQuestion.

**Question as asked (verbatim):** "..."

**Options offered, in order:**

- `Carry red to Ph 64 (Recommended)` -- "..."
- `Record a supersession` -- "..."

**Option selected (verbatim):** "Carry red to Ph 64 (Recommended)"

**Free-text notes (verbatim):** none
```
The `## <id> -- `, `**Question as asked (verbatim):** `, `- \`<label>\` -- "..."` and `**Option selected (verbatim):** "`
line forms are exactly what the dispatch check's `leg_d1` parses (`63-DISPATCH-CHECK.py.txt:542-575`), so use them
verbatim. **Analog (script-rendered):** `50-CHECKPOINT-XF.md` + `50-CHECKPOINT-XF-CHECK.py.txt --render <answers.json>`
(status `PERFORMED` / `PERFORMED (partial)` / `NOT PERFORMED`; an unanswered item reads `Not ruled.`). Committed alone.
Because the determinism test reads it at HEAD, treat it as a test input once committed (as `63-REVIEW-RULINGS.md`,
T-63-98): never re-encode it, never append a second line with the accepted-line prefix.

---

### `64-DISPATCH-CHECK.py.txt` (revised dispatch check)

**Analog:** `.planning/phases/63-binding-switch-run-service-bound-to-2-0-3-profile-split-not-wired-gate/63-DISPATCH-CHECK.py.txt`
(1575 lines). Copy it; edit only additive parts and record that in a header paragraph like :20-23:
```
# Plan 63-01 (R63-03): copied from 62-DISPATCH-CHECK.py.txt; only the R63-03 constants, the rulings_plan63 source,
# D2.r6303, D4.r6303, the D5/D9 admission of the one R63-03 path, leg D10 and their self-test cases and control
# differ, ... It rules on nothing.
```
Already covers Phase 64 plans: `PLAN_RE = re.compile(r"^\.planning/phases/(62|63|64)-[^/]*/[0-9]{2}-[0-9]{2}-PLAN\.md$")` (:107).

Ruling sources and pins (:46-68, :271-278) -- add `R64-01`, `R64-04` and each WOUT-01 file ruling:
```python
LABELS = {..., "R63-03": "Seam exception, helper only (Recommended)"}
LABEL_SOURCE = {..., "R63-03": "rulings_plan63"}
RULED_SHA256 = {..., "R63-03": "d65363c2..."}   # sha256 of "\n".join(section(text, "## <id> -- "))
...
for key, path in (("rulings", RULINGS), ("rulings_plan", RULINGS_PLAN), ("context", CONTEXT),
                  ("rulings_plan63", RULINGS_PLAN63)):
    raw, spec = show_at(rev, path, lp)
    ...
    rulings_read[path] = {"rev": spec, "blob": blob_id(raw), "blob_at_rev": at_rev}
```
Admission in D5/D9 is a path-set test (:747, :889):
```python
if not (st == "M" and (p in SEAM_EXISTING or p == MANIFEST or p == R6303_PATH)) and _g(off, "D5.mdrt"):
```
Extend with the admitted-outputs set derived from Accept rulings only.

D10 to revise (R64-04) (:919-939):
```python
def leg_d10(t: dict) -> list[str]:
    base_b: bytes = t["r6303_base"]; rev_b: bytes = t["r6303_rev"]
    if rev_b != base_b:
        swapped = base_b.count(R6303_OLD) == 1 and rev_b == base_b.replace(R6303_OLD, R6303_NEW, 1)
        if not swapped and _g(off, "D10.content"): problems.append("... [D10.content]")
    commits = t["r6303_commits"]
    bad = len(commits) > 1 or any(R6303_COMPANION not in names for _c, names in commits)
    if bad and _g(off, "D10.commit"): problems.append("... [D10.commit]")
```
The same exact-replacement shape (`base.count(old) == 1 and rev == base.replace(old, new, 1)`, chained per ruled
site) is the content leg for every admitted constants-only module. D7 (:768-846) refuses any manifest change that is
not a new R62-01 row (`D7.base_diff`, `D7.object`, `D7.lines`); an F2 numbers exception needs its own ruled sub-rule.

Self-test (:1000-1550): every new sid goes into `SUBRULES` (:160-175), is gated as `_g(off, "<sid>")`, and gets a
strict mutant with an armed/disarmed/restored reading, e.g. :1425-1429:
```python
("s92", "D10.content", mut(r6303_case(R6303_SWAP + b"# x\n", [["c1", [R6303_COMPANION, R6303_PATH]]])),
 ["D10.content"]),
("s93", "D10.commit", mut(r6303_case(R6303_SWAP, [["c1", [R6303_PATH]]])), ["D10.commit"]),
```
plus an accepting control like `control-R63` (:1513-1524), and the COVERAGE block (:1526-1546) must print
`COVERAGE OK`. Commands: `--end HEAD` -> `PROBLEMS 0`; `--self-test` -> `SELF-TEST n/n`.

### `.planning/v6.5-DISPATCH-RULE.md` (append-only)

**Analog:** its own sections :198-216:
```
## Planning ruling R63-03 (verbatim)

From `.planning/phases/63-.../63-RULINGS-PLAN.md` § R63-03 -- ...:

**Question as asked (verbatim):** "..."

Option selected (verbatim), with the description it was offered with:

"Seam exception, helper only (Recommended)" -- "..."

Free-text notes: none

## The R63-03 exception (Phases 63-64)

The R63-03 exception: ... any other change to that file is a stop.

The check for Phases 63 and 64 is `.../63-DISPATCH-CHECK.py.txt`, a copy of the 62 check that also enforces this
exception. `62-DISPATCH-CHECK.py.txt` is not edited; once plan 63-04 lists the helper's path it reports that path as
outside the seam, and it is no longer the check of record.

Recorded by an agent (plan 63-01 Task 1) from R63-03. It records that ruling and adds none.
```
`leg_d1` checks that each ruled question, label and description is quoted verbatim in this file (`D1.question`,
`D1.selected`, `D1.desc`, :570-575), so the appended section must quote them byte for byte. The file must hold no CR
(`D6.cr`). Earlier sections are never edited (the `(e)` reading at :188 is what Phase 64 fulfils).

---

### `64-WREG-CLASSIFY.py.txt` + `64-WREG-EXPECTED.txt` (full-run classifier, D64-14)

**Analog:** `63-WREG-CLASSIFY.py.txt` (248 lines) and `63-WREG-EXPECTED.txt`.
Header (:1-6): purpose, "Written by the orchestrator before the phase-end runs. It rules on nothing: every line it
cannot explain is a FINDING for the developer", usage with `-B` and `--self-test`. Pinned expected sets (:14-15):
```python
CARRIED_SHA256 = "69647bf179bd5967c5565e4bd1384379ec8dfd47ee2244f2be4d202700eefdf4"
NAMED_SHA256 = "5c2476dc964642ff28539067b093206f3eca210ee6e309a922933b9f698b5177"
def _sha(names: list[str]) -> str:
    return hashlib.sha256(("\n".join(names) + "\n").encode("utf-8")).hexdigest()
```
Expected file lines (`63-WREG-EXPECTED.txt`): `# comment`, `CARRIED <node>`, `PACKET <node>`, `RULED <node> ## <id> -- ...`,
`NAMED <node>`; anything else is `bad` (:38-54). Classification and sub-rules (:17-20, :57-143), every finding ends
` [CLASS.<sid>]`, the last line is `FINDINGS <n>`. Self-test (:150-229): one synthetic control with `FINDINGS 0`, one
mutant per sid with armed / disarmed / restored, `COVERAGE OK`, `SELF-TEST n/n`. Phase 64 adds classes for Keep-old
reds and accepted-under-WOUT nodes, and the BASELINED / NO_BASELINE-PASS / NO_BASELINE-RED split (research § Comparison
basis). Strip CR from comparison output first (63-06 N1). Pre-register and commit before shard 1. Node-level
comparison for the 98 baselined files uses `62-WREG-COMPARE.py.txt` with `--runs/--uncompared` (its docstring
:13-27).

### Full-run record

**Analog:** `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-RUN-RECORD.md`:
status paragraph (written from saved files by a scratch script; nothing retyped), `**Run commit F:**`, then per shard:
```
## shard-1

- Started: 2026-11-18T22:10:35
- Ended: 2026-11-18T22:18:56
- Summary line: `57 passed in 500.56s (0:08:20)`
- Kernel-Power 506/507 events: 0
```
Pre-registration analog: `55-PREREGISTRATION.md` (§ Collections, § Expected failed set at F, § The freeze). D64-13 adds
a "re-run alone once" sub-entry per affected shard with both results.

---

### `tests/suite_shards.json` (only by the D64-09 ruling)

**Analog (row):** shard-3 rows :110-118 (`"tests/test_ems_v2_decision_reader.py",` ... `"tests/test_ems_v2_verify_record.py",`),
eight-space indent, one row per line, sorted position not list end. Use `insert_row` (`63-DISPATCH-CHECK.py.txt:969-980`)
to build the exact bytes. Manifest shape (:1-13): `manifest_version`, `measured`, `unsharded_collected`, `shards[]` of
`{name, files, collected, seconds}`; keys pinned by `tests/test_suite_shard_partition.py` (`MANIFEST_KEYS`, `SHARD_KEYS`).
**Numbers (F2):** no analog edit in v6.5; the developer is shown the exact bytes (research § F2, options 1/2). Run
`tests/test_suite_shard_partition.py` and `tests/test_suite_shard_completeness.py` after any change.

### `tests/test_ems_v2_run_records_purity.py` (RV24 wording only, D64-08)

**Analog:** itself :1174-1182 (shown above). Change only the docstring "at HEAD of this repository" and the comment
"so neither a foreign repository nor a replace ref supplies the record" to the RV24 recorded correction
(`63-REVIEW-RULINGS.md:337`: "the read returns this repository's committed record only while the test's environment
and `.git` object store are not controlled by an adversary (RV18/RV22/RV24 class)"). No code line changes. Do not
touch `63-REVIEW-RULINGS.md`. Then run the file and `tests/test_lint_line_length_regression.py`.

### `.planning/REQUIREMENTS.md` (WREC-01, D64-12)

**Analog:** ticked WGOV-01 at :42 and its traceability row :119
(`| WGOV-01 | Phase 62 | Complete (0dd8e0c735: ...; 62-VERIFICATION.md SC1 verified, 31d1b00923) |`). The clause to amend
is :63-64 ("The v1 file's bytes stay recoverable$ / from git history only. [Q5]"); the current row is :121. The file is
LF-only (measured: 11177 bytes, 130 LF, 0 CRLF), so compare raw bytes before and after and assert CR count stays 0.
Tick by hand, never `requirements.mark-complete`.

## Shared Patterns

### Interpreter, lint, process discipline
`./.venv/Scripts/python.exe -m pytest -q -p tests.aa4_suite_netblock <files>`; one pytest at a time; never `--basetemp`;
scratch only under the session scratchpad; read summary lines from files, never a piped exit code. Lint only edited
files (`./.venv/Scripts/python.exe -m ruff check <files>`, never `--fix`), then the line-length gate.

### Byte discipline
Read/write bytes; keep LF; verify by sha256 and length (the `_staged_problems` shape). Hand re-write from captured bytes
or `git show <rev>:<path>` via the venv interpreter is the only undo (no `checkout --`/`restore --`/`reset`/`stash`).

### In-memory load-bearing legs
Every new predicate gets an armed / disarmed (in memory) / restored reading: test side via `monkeypatch.setattr(...,
lambda *_arguments: True)` then `monkeypatch.undo()` (63-PATTERNS.md § PINNED_LEGS); script side via the `off` sid set
(`_g(off, sid)`), as both the dispatch check and the classifier do.

### Rulings
Asked by the orchestrator's own AskUserQuestion, recorded verbatim, committed alone; "(Recommended)" marks the agent's
recommendation; an unanswered item is `Not ruled.` and the file stays unchanged (D64-05). Never agent-written.

### Threat rows (CLAUDE.md)
Each `mitigate` row names an existing or same-plan-created check: `64-DISPATCH-CHECK.py.txt --end HEAD` -> `PROBLEMS 0`
plus its `--self-test` mutant; the D64-03 test names in `tests/test_ems_v2_<name>.py`; `tests/test_run_service_pins.py`;
the WREG-01 `git diff --quiet f46c390cc9... HEAD -- <pinned set>` command (research § Validation Architecture);
`64-WREG-CLASSIFY.py.txt --self-test`. The checkpoints are `checkpoint:human-verify`, never auto-approved.

## No Analog Found

| File/Assertion | Role | Data Flow | Reason |
|---|---|---|---|
| Classifier basis for the ~203 test files with no node-level baseline | governance script | batch | `63-WREG-CLASSIFY` and `62-WREG-COMPARE` compare only runs A/B/C (98 files). Phase 55 holds per-shard counts and 9 failed ids only. Use the research's BASELINED / NO_BASELINE split (open question A3) and put it to the developer if contested. |
| D7 exception for changed `collected` numbers in `tests/suite_shards.json` | governance sub-rule | n/a | No v6.5 check admits a numeric manifest change; the Phase 33 "S" commit precedent is prose only. A new sub-rule plus mutant is needed if the developer rules a change. |

## Metadata

**Analog search scope:** `tests/test_ems_v2_run_records.py`, `tests/test_ems_v2_run_records_purity.py`,
`tests/test_run_service_{entry,crash_matrix,retained_seal,command,replay,resume}.py`, `tests/suite_shards.json`,
`tests/test_suite_shard_partition.py`, `.planning/phases/63-*` (DISPATCH-CHECK, WREG-CLASSIFY, WREG-EXPECTED, PACKET-RULINGS,
WREG-RULINGS, PACKET-RESULT, REVIEW-RULINGS § RV24), `.planning/phases/62-*/62-WREG-COMPARE.py.txt`,
`.planning/phases/50-*/50-CHECKPOINT-XF{,-PACKET,-CHECK}.*`, `.planning/phases/55-*/55-RUN-RECORD.md`,
`.planning/v6.5-DISPATCH-RULE.md`, `.planning/REQUIREMENTS.md`.
**Files scanned:** about 20 read, 10 grepped
**Pattern extraction date:** 2026-11-24
