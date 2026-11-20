# Phase 59: Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record - Research

**Researched:** 2026-11-20
**Domain:** Repository governance records, pytest record-checks, git-object byte verification (Hayes side only)
**Confidence:** HIGH for the sweep inventory and the tooling facts (measured in this session); MEDIUM for completeness of the sweep inventory (read by grep and code reading, no pytest run, per instruction)

## Summary

Phase 59 adds four kinds of new file: `.planning/` records, one or two `tests/test_ems_v2_*.py` modules, a vendored byte-copy under `tests/fixtures/ems_v2/`, and a pin record under `docs/ems_v2/`. No new package and no `src/` or `schemas/` file. The technical content is small. The risk is in the existing sweeps that walk the tree. Reading every tree-walking test found **two existing tests that a Phase 59 file will turn red no matter how the file is written**:

1. `tests/test_suite_shard_partition.py::test_every_test_file_is_assigned_to_exactly_one_shard` (:338). It walks `tests/` on disk (:63) and requires every `test_*.py` to appear in exactly one shard of `tests/suite_shards.json`. At HEAD it passes: 292 on disk, 292 listed, measured this session. The first new `tests/test_ems_v2_*.py` makes it fail, and the file needs no commit for that, only to exist on disk. Clearing it means editing `tests/suite_shards.json`, an existing `tests/` file, which Q9 forbids.
2. `tests/test_demo2_fixture_sweep.py::test_no_fixture_carries_an_ems_issued_record` (:190). It sweeps all of `tests/fixtures/` (:19) and pins `EXPECTED_CENSUS = {"json_files": 34, "ems_class_fixture_files": 2}` (:43). Measured this session, the census is 34/2 and the problems list is empty. A vendored `*.json` under `tests/fixtures/ems_v2/` makes the count 35. The content is also checked for "EMS-record-like" keys (`signature`, `attestation`, `findings`, `issued_by`, ...) and for an `issuer` of `EMS`. The real 2.0.3 document may contain these, and nobody on the Hayes side can see it yet.

Neither test is among the ten EREG-01 files, so the targeted runs ruled in Q3 would **never see** either failure. Under Q9 and Q11 both are findings for the developer. They should be put to the developer at plan time, before the first `tests/` write, and not discovered afterwards. The planner should also add a small "sweep watchlist" (about 40-60 s total, listed below) to the baseline and to the phase-end run. Then any further surprise shows up as a measured change instead of a silent one.

The second key finding is about tooling. Under Git Bash, `cmd /c "..."` **silently does nothing and exits 0**: MSYS rewrites `/c` into a path, so cmd opens an interactive shell. `cmd //c "..."` works and was measured byte-exact (blob id equal). Under PowerShell the reverse holds: `/c` works and `//c` silently does nothing. D59-03's copy command must therefore match the shell that `!` actually uses. The orchestrator must always confirm the copy afterwards by its existence and its `git hash-object`. The target directory must also exist first, or cmd fails with "The system cannot find the path specified."

**Primary recommendation:** Use five sequential plans, in this order: dispatch rule and check; EREG baseline (the ten files plus the watchlist); EVER record and its pytest check; then, at a blocking developer checkpoint, fetch, ls-tree and copy, followed by the pin record and the copy test; finally the phase-end rerun. Before plan 59-03 adds the first test file, ask the developer at plan time about the two known red tests.

## User Constraints (from CONTEXT.md)

<user_constraints>

### Locked Decisions (copied verbatim from 59-CONTEXT.md `<decisions>`)

#### The EVER-01 record
- **D59-01:** "The paste counts, disclose it (Recommended)".
  - **What was pasted.** The developer ran the three steps in their own PowerShell in the EMS clone
    `C:\Users\OMack\ems`, not through `!`, and pasted the terminal text into the main session on 2026-11-20.
  - **Where the copy is.** The orchestrator saved that paste at
    `C:\Users\OMack\AppData\Local\Temp\claude\0debfb08ff384206\baf1efc8-30c2-4cbc-beaa-78fab4cb35c8\scratchpad\p59\ever01-developer-paste.txt`
    (13 lines, measured with `wc -l`; the commands are indented by 8 spaces after the prompt).
  - **How it is committed.** The Phase 59 record commits those bytes by script and states two disclosures:
    - the paste came from the developer's own terminal in `C:\Users\OMack\ems`, not through `!`;
    - it reached the file through the conversation, so it was transcribed through model text. Nothing outside the
      paste can confirm the bytes.
  - **What the test asserts:**
    - (a) `--validate --at-pin` printed `"status": "PASS"`, `"mode": "AT_PIN"` and exactly one deferred item, whose
      text starts `PUBLICATION_RECORD_BINDING`. HEAD at that point was `1544dc1`, as the following checkout line
      ("Previous HEAD position was 1544dc1") shows.
    - (b) plain `--validate` at `87a46d147413bd99e931c71a1ab165eb0903f014` printed `PASS`.
    - (c) `build_archive_assessment_demo3_w1_req_001_notice_2_0_3.py --validate` on branch
      `feature/ems-aa3-archive-applicability-authority` printed `PASS`.
  - **What is not cited.** `87a46d1` appears only as the place step (b) ran. The EMS notice says not to cite it, so no
    pin record names it as the pin.

#### Which EMS clone the tests read
- **D59-02:** "../ems, you fetch the pin (Recommended)".
  - Tests read `../ems` (`C:\temp\standars\ems`, `REPO_ROOT.parent / "ems"`), like every existing Hayes test.
  - Before the copy, the developer runs these with `!` and the output is recorded:
    - `git -C ../ems fetch origin feature/ems-aa3-archive-applicability-authority`
    - `git -C ../ems cat-file -t 1544dc19ba235d732c832d1651895550ed5a265d`, which must print `commit`
  - EMS HEAD is never moved: the reader reads objects only.
  - Agents never run a command that names `../ems`; the guard denies it. pytest's own reads of `../ems`, through the
    four-verb reader, are the existing precedent.
  - If `cat-file` does not print `commit`, that is a stop for the developer.

#### How the authority bytes get in
- **D59-03:** "You copy it with cmd redirection (Recommended)".
  - The developer runs with `!`:
    - `git -C ../ems ls-tree -r 1544dc19ba235d732c832d1651895550ed5a265d -- registry/`, to show the authority path
      and blob id. The path is not assumed: v1 used `registry/archive_assessment_applicability_authority.json`, and
      2.0.3 may differ.
    - `cmd /c "git -C ..\ems cat-file blob <blob id> > tests\fixtures\ems_v2\<name>"`, which writes the raw bytes.
  - The orchestrator then checks that `git hash-object tests/fixtures/ems_v2/<name>` equals the blob id the developer
    showed. No byte of the authority passes through model text.
  - This repo has `core.autocrlf false` in `.git/config` (the system gitconfig's `true` is overridden), and no
    `.gitattributes` rule covers `tests/fixtures/ems_v2/` (`git check-attr -a` prints nothing). So the committed blob
    id equals the EMS blob id.
  - If the ls-tree shows more than one candidate authority file, or the hash does not match, that is a stop for the
    developer.

#### The form of the committed check
- **D59-04:** "pytest test, tests/test_ems_v2_* (Recommended)".
  - `tests/test_ems_v2_verify_record.py` reads the committed verify record and asserts the three results and the pin
    sha.
  - Each assertion has an in-memory `test_<rule>_is_load_bearing` mutant leg, armed then disarmed then restored. An
    ImportError is never a RED.
  - EPIN-01's blob-id and against-`../ems` tests sit beside it in `tests/test_ems_v2_*.py`.
  - All of them run in each v6.4 phase's targeted run.

#### Already ruled, carried here (not re-asked)
- E1, E5 and Q10: verify-first. The copy and the pin record are first added in commits later than the verify record
  and its test (ROADMAP 59-SC3, inspectable with `git log --diff-filter=A`).
- Q5: the v1 chain is unedited. `CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN`, the approved profile, the goldens and
  `PINNED_APPLICABILITY_RECORDS.json` keep `62a8955`.
- Q9: new files only. Any existing test that a new file turns red is a finding for the developer.
- Q11: the baseline comes before the first edit. Any outcome change is put to the developer per test, never repaired
  silently.
- Q3: targeted tests only, with no governed suite and no gate packet.

### Claude's Discretion (verbatim)
- File names inside the permitted paths: the verify record's name in this phase's directory, the vendored file's name,
  and the pin record's name and shape under `docs/ems_v2/`. The pin record must say that the v1 chain still resolves at
  `62a8955` (Q5).
- How the baseline run is split. It must follow the project rules: in the background, unpiped, never a basetemp
  option, one pytest at a time, Kernel-Power 506/507 read for the run window.

### Deferred Ideas (OUT OF SCOPE, verbatim)
- Rewiring the v1 run-service chain to 2.0.3. This needs a later ruling (Q5).
- The EMS session's other offers (compare with the branch head; check against the demo script). They feed no v6.4
  requirement.

</user_constraints>

## Project Constraints (from CLAUDE.md)

- **Threat models.** Every `mitigate` row names an executable check: a test function, a schema constraint or a command with its assertion. A check that does not exist yet must be created by a task in the same plan. A human checkpoint is never satisfied by agent text and is never auto-approved. A partial ruling closes only the part it ruled on.
- **Interpreter.** Always `./.venv/Scripts/python.exe`, never bare `python` (T-1-28). The guard (`~/.claude/hooks/guard.py:22`) denies any Bash or PowerShell command containing the word `python` preceded by a space, quote, paren or backtick. That includes **grep patterns inside verify commands**: `grep "python scripts/..."` is denied. Put content checks in pytest or in `.py.txt` scripts, not in inline greps of the paste text.
- **Protected worktree (T-1-11).** No `git clean/reset/stash/checkout --/restore/merge` (the guard's `merge\b` also matches `merge-base`, :24). No `ruff check --fix`. Lint only the edited files: `./.venv/Scripts/python.exe -m ruff check <file>` (ruff 0.16.3 present).
- **§ Scope.** No run, push, merge, dispatch or binding activation. Every SC is checkable by fixture test, inspection or record.
- **Guard (mechanical).** Denies a basetemp option (pyproject `addopts` owns it), any command naming `../ems` or `standars/ems` (:28), a second concurrent `-m pytest` (:90), and gsd-tools state/roadmap/requirements helpers and `phase.complete` (:29). Write and Edit are denied under `standars/ems/` and on `pyproject.toml`.
- **Memory-derived practice** (user auto-memory, applies here): use explicit `--files` on every gsd commit; write scripts with the Write tool, not heredocs; encode first, then temp+replace, and gate the commit on the exit code; background any pytest longer than about 1 min; never judge pass or fail from a piped exit code; pre-register ground truth before dispatch; compare the full porcelain count after every executor; `.gitignore` is never edited; keep load-bearing legs in memory (`test_<rule>_is_load_bearing`), never an on-disk disarm; an executor must not substitute an ImportError for RED.

<phase_requirements>
## Phase Requirements

| ID | Description | Research Support |
|----|-------------|------------------|
| EGOV-01 | `.planning/v6.4-DISPATCH-RULE.md` states Q9 (exact permitted paths) and Q11; a committed check asserts every v6.4 plan carries its permitted-paths section | Adapt `.planning/v6.3-DISPATCH-RULE.md` + `56-DISPATCH-CHECK.py.txt` (§ Pattern 1) |
| EVER-01 | Developer's three verify outputs committed verbatim by script; committed check asserts 3 PASS + pin sha | Paste measured (1264 B, sha256 `8c4f21a6...`); record format + predicate design (§ Pattern 2) |
| EPIN-01 | After EVER-01: byte-copy + blob id under `tests/fixtures/ems_v2/`, test against `../ems` at pin, pin record under `docs/ems_v2/`; v1 chain unedited | Reader API, git blob sha1 in Python, cmd-shell pitfall, sweep impact (§ Pattern 3, Pitfalls 1-4) |
| EREG-01 (baseline) | Ten files measured before the first file outside `.planning/`; rerun at phase end | Timings, known-red status, run split (§ Pattern 4) |
</phase_requirements>

## Architectural Responsibility Map

| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Verify record (paste bytes + disclosures) | `.planning/` record (written by `.py.txt` script) | -- | Record of a developer act; never code |
| Verify check | `tests/test_ems_v2_verify_record.py` (pytest, pure parse of a committed file) | -- | D59-04 |
| Dispatch-rule check | `.planning/phases/59-*/59-DISPATCH-CHECK.py.txt` (stdlib script, `--self-test`) | -- | v6.3 precedent; avoids a second new test file |
| Authority bytes | Developer shell (`!` + cmd redirection) | Orchestrator verification (`git hash-object`) | No authority byte passes through model text |
| Copy-vs-EMS check | `tests/test_ems_v2_pin_copy.py` via `demo1a_git_reader` | -- | Agents may not name `../ems`; pytest reads through the four-verb reader (precedent) |
| Pin declaration | `docs/ems_v2/` record | test assertion | Q5: new files only; v1 constants untouched |

## Standard Stack

No new dependency. Everything is in the tree (verified this session):

| Component | Version | Purpose |
|-----------|---------|---------|
| `./.venv/Scripts/python.exe` | 3.12.10 | interpreter |
| pytest | 8.4.2 | test runner; `addopts` sets basetemp `.pytest-temp` (pyproject:28), so one pytest at a time |
| ruff | 0.16.3 | per-file lint |
| git | 2.54.0.windows.1 | `hash-object`, `rev-parse`, `log --diff-filter=A` (agent, read-only, never naming `../ems`) |
| `hayes_verify.demo1a_git_reader` | in tree | `read_commit`, `read_tree`, `walk_blobs`, `read_blob_bytes`, `resolve_head_commit`, `is_ancestor`, `resolve_ref`; verbs allowlist `{"cat-file","rev-parse","for-each-ref","merge-base"}` (:102-104); full 40-hex names only (:173) |
| `hayes_verify.demo1a_profile_consumption_gate.blob_at_commit` | in tree (:211) | path -> blob id at a commit via `read_commit`/`read_tree` only; returns `None` on any miss. Cheaper than `walk_blobs` over a whole tree |

**Do not import** `tests/demo3_run_request_ruling_builder.py` for its `blob_bytes_at` (:246). It imports `demo3_run_request_draft`, which carries the developer's uncommitted re-pin. Use `blob_at_commit` + `reader.read_blob_bytes` directly.

## Package Legitimacy Audit

No external package is installed in this phase. Slopcheck is not applicable.

| Package | Registry | Disposition |
|---------|----------|-------------|
| (none) | -- | -- |

**Packages removed:** none. **Packages flagged:** none.

## Architecture Patterns

### Flow

```
developer paste (scratchpad, 1264 B)
   -> 59-EVER01-WRITE.py.txt (asserts len+sha256, writes LF bytes, temp+replace)
   -> 59-EVER01-VERIFY-RECORD.md  [commit A: record + script]
   -> tests/test_ems_v2_verify_record.py (pure parse; RULES table; load-bearing legs)  [commit B]
   -> targeted run green  ==> verify-first condition met (E1/E5/Q10)
   -> BLOCKING checkpoint 1 (developer !): fetch ; cat-file -t PIN == commit ; ls-tree -r PIN -- registry/
        stop if != commit, or >1 candidate (developer names the file; agent never picks)
   -> agent: mkdir tests/fixtures/ems_v2 ; prepares the copy command for the probed shell
   -> BLOCKING checkpoint 2 (developer !): cmd redirection copy
   -> orchestrator: file exists ; git hash-object == ls-tree blob id ; Python sha1 agrees  (stop if not)
   -> commit C: copy + blob-id sidecar + 59-EPIN01-COPY-RECORD.md
   -> docs/ems_v2 pin record + tests/test_ems_v2_pin_copy.py  [commit D]
   -> phase-end EREG rerun + watchlist + 59-DISPATCH-CHECK (incl. SC4 diff)
```

### Recommended files (names are Claude's discretion; these are the recommendation)

```
.planning/v6.4-DISPATCH-RULE.md
.planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/
    59-DISPATCH-CHECK.py.txt        # EGOV-01 check, --self-test, --end <rev>
    59-EREG-BASELINE-RUN.txt        # header lines + -rA PASSED/FAILED lines (58-52-ITEM2-RUN.txt format)
    59-EVER01-WRITE.py.txt          # writes the verify record from the scratchpad paste
    59-EVER01-VERIFY-RECORD.md      # paste verbatim + disclosures + figures
    59-EPIN01-COPY-RECORD.md        # developer ! outputs (fetch, cat-file -t, ls-tree, copy) + hash checks
    59-EREG-PHASE-END-RUN.txt
tests/test_ems_v2_verify_record.py
tests/test_ems_v2_pin_copy.py
tests/fixtures/ems_v2/<EMS basename as shown by ls-tree>
tests/fixtures/ems_v2/<EMS basename>.git-blob   # one line: 40-hex blob id + LF ("beside the copy", SC3)
docs/ems_v2/EMS_V2_APPLICABILITY_PIN.md         # Markdown, not JSON (see Pitfall 5)
```

### Pattern 1: EGOV-01 dispatch rule + check (adapt the v6.3 precedent)

Precedent: `.planning/v6.3-DISPATCH-RULE.md` and `.planning/phases/56-*/56-DISPATCH-CHECK.py.txt`. That check is stdlib-only, run as `./.venv/Scripts/python.exe <file> [--end <rev>] [--self-test]`. It reads the rulings at HEAD, the rule file, and every `5[6-8]-*/NN-NN-PLAN.md`, and runs checks D1-D6:
- D1: question line, label and option description quoted verbatim;
- D2: rule text;
- D3: template blob;
- D4: per-plan heading, directory lines, and `.planning/` list equal to `files_modified`;
- D5: the scope diff is empty;
- D6: no CR byte.

The self-test is an in-memory mutant per check (m1-m5, all must be caught).

Adapt for v6.4:
- `RULINGS = .planning/v6.4-MILESTONE-START-RULINGS.md`, `LABELS = {"Q9": "New files only (Recommended)", "Q11": "To you, one by one (Recommended)"}`. The D1 section parser keys on `## Q9 -- ` and `## Q11 -- ` headings; both exist in that form.
- `HEADING = "## Permitted paths (v6.4 dispatch rule)"`. Because tests/docs files are now permitted, the directory lines differ from v6.3. Recommended fixed shape, one line each in this order:
  `- src/: none` (or the single permitted module, Phase 61 only),
  `- schemas/: none` or backticked paths,
  `- tests/: none` or backticked paths,
  `- docs/: none` or backticked paths,
  `- scripts/: none` (always),
  `- .planning/ (only these): ` backticked paths.
  D4 checks:
  - each listed path matches its Q9 glob (`src/hayes_verify/ems_v2_decision_reader.py`, `schemas/ems_v2_*.schema.json`, `tests/test_ems_v2_*.py`, `tests/fixtures/ems_v2/**`, `docs/ems_v2/**`, `.planning/**`);
  - each listed non-`.planning` path does not exist at base `2237ab9d23` (new files only);
  - the union equals frontmatter `files_modified`;
  - the plan cites `.planning/v6.4-DISPATCH-RULE.md`.
- `PLAN_RE = ^\.planning/phases/(59|60|61)-[^/]*/[0-9]{2}-[0-9]{2}-PLAN\.md$`. Set `MIN_PLANS` to the measured Phase 59 plan count when written. Phases 60 and 61 will raise it, so state it as "at least".
- D5 (ROADMAP SC4):
  - `git diff --name-status --diff-filter=MDRT 2237ab9d23 <rev> -- src schemas tests scripts docs .gitignore` must print nothing;
  - `git diff --name-only --diff-filter=A 2237ab9d23 <rev> -- src schemas tests scripts docs` must list only Q9-glob paths.
  Measured now: the scope diff 2237ab9d23..HEAD is empty.
- Keep D6 (no CR in the rule file) and a template-blob check only if the rule records it (v6.3 did).
- `--self-test`: one mutant per check, minimum: Q9 label altered; heading removed in a plan; a `tests/` path outside the glob listed; `files_modified` mismatch; an MDRT diff line injected into the loaded facts; a CR byte appended. Print `SELF-TEST k/k`.

### Pattern 2: EVER-01 record + pytest check (D59-04)

**Measured ground truth of the paste (pre-register in the plan):** 1264 bytes; sha256 `8c4f21a692de629abc1a85b9cd8a9a535e2e96bce407e100f904bd374c6e2bd5`; 13 LF, 0 CR, 0 non-ASCII, 0 tab, 0 backtick; ends with LF; longest line 228 chars (the JSON line).

**The scratchpad is volatile:** a reboot or cleanup can clear it. Commit the record first. If the file is missing or the sha256 differs, stop and ask the developer. Never reconstruct the bytes.

**Record format** (`59-EVER01-VERIFY-RECORD.md`, LF only, UTF-8):
- Title, plus "Written by `59-EVER01-WRITE.py.txt` (plan 59-0x); it rules on nothing."
- `## Disclosures`: the two D59-01 disclosures verbatim (developer's own PowerShell in `C:\Users\OMack\ems`, not `!`; transcribed through model text, nothing outside the paste can confirm the bytes). Add a third, factual one: the clone in the paste (`C:\Users\OMack\ems`) is not the clone the tests read (`../ems` = `C:\temp\standars\ems`).
- `## Pin`: `1544dc19ba235d732c832d1651895550ed5a265d` (E1). State that the paste shows only the abbreviation `1544dc1`.
- `## Figures`: `paste_bytes: 1264`, `paste_sha256: 8c4f...`, `paste_lines: 13`.
- `## The paste (verbatim)`: exactly one fenced block. A three-backtick fence is safe because the paste holds no backtick. The bytes between the opening fence line and the closing fence are the paste bytes exactly.

Script `59-EVER01-WRITE.py.txt`:
1. Read the paste as bytes and assert the length and sha256.
2. Build the record as `bytes`. Never use `read_text`/`write_text` with newline translation; venv 3.12 `read_text` has no `newline=`.
3. Write to a temp file in the same directory, then `os.replace`.
4. Re-read, re-extract the fence and assert it equals the paste.
5. Print the record sha256 and exit 0.

Gate the commit on the exit code. Commit the record and the script alone.

**Test design** (`tests/test_ems_v2_verify_record.py`). Use one pure predicate `verify_record_problems(text) -> list[str]` driven by a module-level `RULES: dict[str, Callable]`. Each problem string starts with its rule tag. Parse the paste into prompt blocks: lines starting `(.venv) PS C:\Users\OMack\ems>` followed by 8 spaces and the command. The rest is output. Suggested rules:

| Tag | Assertion |
|-----|-----------|
| V1 | exactly one fence under `## The paste (verbatim)`; its sha256 equals the `paste_sha256` figure and the pinned constant `8c4f...` |
| V2 | exactly 5 commands, in order: `scripts/publish_archive_assessment_applicability_authority_v2.py --validate --at-pin`; `git checkout 87a46d147413bd99e931c71a1ab165eb0903f014`; `scripts/publish_..._v2.py --validate`; `git checkout feature/ems-aa3-archive-applicability-authority`; `scripts/build_archive_assessment_demo3_w1_req_001_notice_2_0_3.py --validate` |
| V3 (a) | output of command 1 is one line parsing as JSON: `status == "PASS"`, `mode == "AT_PIN"`, `deferred` a list of length 1 whose item `startswith("PUBLICATION_RECORD_BINDING")` |
| V4 (a@pin) | the first output line of command 2 starts `Previous HEAD position was 1544dc1 `, and `PIN.startswith("1544dc1")` |
| V5 (b) | command 2 output contains `HEAD is now at 87a46d1`; command 3 output is exactly `PASS` |
| V6 (c) | command 4 output contains `Switched to a new branch 'feature/ems-aa3-archive-applicability-authority'` (or `Switched to branch`); command 5 output is exactly `PASS` |
| V7 | outside the fence the record names the full pin `1544dc19ba235d732c832d1651895550ed5a265d` |
| V8 | the disclosures are present verbatim |

Read the record from disk, and also assert the disk bytes equal the HEAD blob: `blob_at_commit(reader.resolve_head_commit(...), RECORD_PATH, ...)` then `read_blob_bytes`, as in the `test_demo3_debt_pins.py` disk==HEAD pattern. Precedent for a test reading a `.planning` record: `tests/test_demo1a_applicability_resolution.py:56-62` (`21-DECISION-RECORD.md`), with the pin legs at :545. No sweep objects to tests reading `.planning/`.

**Load-bearing legs ("armed, disarmed, restored")**, one per rule:

```python
# Shape only; house precedents: tests/test_run_service_pins.py:202 (monkeypatch.setitem on
# globals()), tests/test_demo1a_applicability_resolution.py:545 (in-memory perturbed text).
def test_the_validate_at_pin_rule_is_load_bearing(monkeypatch: pytest.MonkeyPatch) -> None:
    text = _record_text()
    assert verify_record_problems(text) == []
    mutant = text.replace('"mode": "AT_PIN"', '"mode": "AT_HEAD"', 1)
    assert mutant != text
    assert _tagged(verify_record_problems(mutant), "V3")  # armed
    with monkeypatch.context() as patch:
        patch.setitem(RULES, "V3", lambda parsed: [])
        assert not _tagged(verify_record_problems(mutant), "V3")  # disarmed
    assert _tagged(verify_record_problems(mutant), "V3")  # restored
```

Mutate the paste inside the fence and keep V1 from masking the result. Either check `_tagged(..., "V3")` specifically, as above, or have the predicate run V2-V8 on the fence text even when V1 fails. Never bind the name `monkeypatch` other than as a parameter: `with ... as patch` is fine, `as monkeypatch` is refused by the consumption sweep. RED evidence for the plan is the armed and restored legs firing. A missing file or an ImportError is not RED.

### Pattern 3: EPIN-01 copy, blob id and pin record

- **Blob id in Python** (hash-object is not a reader verb): `hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()`. The test asserts:
  1. sha1 of the disk bytes equals the sidecar id equals the constant `RECORDED_BLOB`;
  2. `blob_at_commit(head, COPY_PATH, repository_root=REPO_ROOT) == RECORDED_BLOB` (SC3's `git rev-parse HEAD:<copy path>`);
  3. `blob_at_commit(PIN, EMS_AUTHORITY_PATH_V2, repository_root=EMS_ROOT) == RECORDED_BLOB`;
  4. `reader.read_blob_bytes(RECORDED_BLOB, repository_root=EMS_ROOT) == disk bytes`.
  `EMS_AUTHORITY_PATH_V2` is the path the developer's ls-tree shows; never assume it.
- **Cross-check the paste against the full pin** (recommended): `reader.read_commit(PIN, repository_root=EMS_ROOT)["subject"] == "feat(13-02): publish EMS-AA3 archive applicability authority 2.0.3"`, the subject the paste prints on line 4. This ties the paste's `1544dc1` to the full sha. It belongs in the pin-copy module, not the verify-record module, so EVER-01 stays green before the fetch. An optional `is_ancestor(PIN, 87a46d14...)` check needs 87a46d1 in `../ems`. Treat it as optional, and never present 87a46d1 as a pin.
- **On a missing `../ems` object: fail, do not skip.** The EREG files fail hard on `GitReadError` (e.g. `test_demo1a_applicability_resolution.py`). Only `test_demo0_source_classifier.py:206` skips, and a skip would make the SC3 against-`../ems` check vacuous.
- **Verify-first ordering, as a test (SC3).** Walk first parents from HEAD back to `2237ab9d23` with `read_commit`. For each path, find the oldest commit in which `blob_at_commit` is non-None while its parent's is None. Then assert `is_ancestor(verify_record_add, copy_add)`, `is_ancestor(verify_test_add, pin_record_add)`, and that the commits differ. Agent-side cross-check: `git log --diff-filter=A --format=%H -- <path>` (`git log` is not guard-banned).
- **Pin record** (`docs/ems_v2/EMS_V2_APPLICABILITY_PIN.md`). Fixed `key: value` lines that the test parses:
  - `current_hayes_applicability_pin: 1544dc19ba235d732c832d1651895550ed5a265d`
  - `ems_authority_path:`, `vendored_copy:`, `git_blob:`
  - `verify_record:` (the path and its first-add commit)
  - `v1_chain_pin: 62a8955dc28d9458cd1167fad314926e057c31fc` and a sentence that the v1 chain (`CONFIRMED_EMS_PIN` in `demo1a_applicability_resolution.py:97`, `RECORDED_EMS_PIN` in `demo0_git_reader.py:197`, the approved profile, the goldens, `PINNED_APPLICABILITY_RECORDS.json`) still resolves at it, unedited (Q5)
  - the rulings cited (E1, E5, Q5, Q6, Q10)
  Test assertions: `"87a46d1" not in` the pin record (D59-01 "not cited"); `r.CONFIRMED_EMS_PIN == demo0_git_reader.RECORDED_EMS_PIN == "62a8955dc28d..."`.

### Pattern 4: EREG-01 baseline and phase-end run

**Ten files (Q3/Q11):** shards per `tests/suite_shards.json`; recorded single-file timings below.

| File | Shard | Recorded single-file time |
|------|-------|---------------------------|
| test_run_service_pins.py | 6 | 5.2 s (suite_estimates.json) |
| test_demo1a_applicability_resolution.py | 4 | ~234 s ("295 passed in 233.97s", .planning) |
| test_run_service_applicability_pin.py | 6 | 72.5 s (estimates) |
| test_demo3_w1_reach.py | 4 | 64-85 s (.planning) |
| test_demo1a_w1_diagnosis.py | 2 | ~225 s ("71 passed in 224.53s") |
| test_run_service_crash_matrix.py | 6 | 264 s ("687 passed", estimates) |
| test_demo1a_target_allowlist_pins.py | 5 | 0.3 s (Phase 33 durations) |
| test_demo3_debt_pins.py | 2 | ~42 s ("18 passed in 42.44s") |
| test_demo1a_certification.py | 3 | 5-11 s |
| test_v62_closing_packet.py | 3 | 96 s (estimates) |

The sum is about 1,030 s (about 17 min) on a quiet machine. **Known red at HEAD:** none of the ten is among the nine `known_failed_ids` of `.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json` (2026-11-18). Those nine are in `test_demo0_summary`, `test_demo1a_certification_gate_record`, `test_demo1a_certification_replay`, `test_demo1a_readonly_proof` and `test_demo1a_reconciliation`. The `CLAUDE.md` scope-amendment section pin read by `test_demo3_debt_pins.py:112`, which reads the disk copy too, was measured green on the dirty working tree (1830 B, sha256 `dc46a693...`, equal). The ten files read `../ems` only at the pinned `62a8955`. They reach it through the resolver and `walk_blobs`, never HEAD or refs (`test_demo1a_w1_diagnosis.py:303` reads HEAD only in a non-test helper). So the D59-02 fetch should not move them.

**Sweep watchlist** (recommended addition, about 40-60 s total, run as a separate second pytest): `tests/test_suite_shard_partition.py`, `tests/test_demo2_fixture_sweep.py`, `tests/test_aa4_suite_credential_sweep.py`, `tests/test_lint_line_length_regression.py`, `tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_acceptance_gate_record.py`, `tests/test_aa4_suite_lint.py`. This addition is an agent recommendation, not a ruling. It only adds evidence.

**Run procedure** (each run):
1. `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0.
2. Record `git rev-parse HEAD`, the `git diff --name-only` list, and the `git diff` sha256 (D58-01; expected now: 9 names, `d84eeab9...`).
3. Launch with `run_in_background`, unpiped:
   `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock <files> > "<scratchpad>/59-ereg-A.txt" 2>&1; echo "EXIT=$?" >> "<scratchpad>/59-ereg-A.txt"`
4. After the exit, read Kernel-Power 506/507 for the window (`Get-WinEvent` on the System log, Ids 506,507, StartTime = launch).
5. Build `59-EREG-BASELINE-RUN.txt` by script: `# command`, `# run_commit`, `# date`, `# worktree_diff_names`, `# worktree_diff_sha256`, `# pytest_exit`, then the `PASSED`/`FAILED`/`SKIPPED` lines (format of `58-52-ITEM2-RUN.txt`).

Run A is the ten files; run B is the watchlist, started only after A's `EXIT=` line. Commit the baseline **before** the commit that adds the first `tests/` file (SC1). The phase-end run repeats A and B. A per-node-id comparison against the baseline goes into `59-EREG-PHASE-END-RUN.txt`. Each change goes to the developer as a finding.

### Anti-Patterns
- Inline `grep` on the paste text from Bash (the word `python` trips the guard), or `git merge-base` (the guard bans it). Use pytest or `.py.txt`.
- Agents choosing the 2.0.3 authority file from the ls-tree output by name heuristics. More than one candidate is a stop (D59-03).
- Skipping when `../ems` lacks the pin. That makes SC3 vacuous.
- A JSON pin record with a `record_kind` containing `ACCEPTANCE_RECORD` or a key `acceptance_state` (Pitfall 5).

## Existing sweeps a new Phase 59 file could trip (the complete list found)

Every tree-walking test was read. **Two are tripped by construction (RED)**. The rest constrain how a new file is written.

| # | Sweep (file:line) | Surface | New-file effect / constraint |
|---|-------------------|---------|------------------------------|
| S1 | `test_suite_shard_partition.py:338` `test_every_test_file_is_assigned_to_exactly_one_shard` (discovery :63, check :118) | every `tests/**/test_*.py` **on disk** | **RED** as soon as `tests/test_ems_v2_*.py` exists. Fix needs a `tests/suite_shards.json` edit (Q9 forbids); developer ruling required |
| S2 | `test_demo2_fixture_sweep.py:190` (tree :19, census :43 = 34 JSON / 2 EMS-class, content :133) | all of `tests/fixtures/**` | **RED** for any `.json` added (census 35). Content scan of every file: keys `scan_*`, `findings`, `signature`, `attestation`, `issued_by*`, `ems_*_id`, `ems_signature`/`ems_attestation`, `ems_issued`; `issuer` = `EMS`; EMS-class declaration without marker. Unknown for the real 2.0.3 bytes. The `.git-blob` sidecar (40-hex, no `key:`) is clean |
| S3 | `test_aa4_suite_credential_sweep.py:351` | tracked + untracked-not-ignored, whole repo | No GitHub token or PEM private-key pattern. Every file under `tests/`, `.planning/`, `schemas/`... must decode as UTF-8 (:245, :270); a non-UTF-8 vendored copy is a protected skip = RED |
| S4 | `test_lint_line_length_regression.py:555`, `:953` | tracked `src/*.py`, `tests/*.py` (git pathspec, recursive) | No line > 100 code points, **even a single-token line** (that class is pinned by identity, :400); no tab, wide char or form feed. Never embed the 228-char paste line in a test |
| S5 | `test_demo1b_consumption_record.py:1197` (rules :476, :705, :951) | every `tests/**/*.py` | No star import; `monkeypatch` only as a parameter (:925); no string containing `CONSUMPTION.json`, `AUDIT.md`, `demo1b-riskmvp-`, `DEMO1B-CONSUMPTION`, `hayes_verify.demo1b_run`; no binding of `_state_of`/`_tree_state`; `inspect` only via `import inspect`; must parse |
| S6 | `test_demo1b_acceptance_gate_record.py:2900` (HEAD JSON :2747, docs JSON :2760, predicate :2702) | every `*.json` at HEAD + `docs/**/*.json` on disk | A JSON whose `record_kind` contains `ACCEPTANCE_RECORD` or has a top-level `acceptance_state` off the canonical path = RED. Applies to the vendored copy too (content unknown) |
| S7 | `test_aa4_suite_lint.py:233-236` | whole repo walk | No new `conftest.py` anywhere; no `tests/__init__.py`; no `.ruff.toml`/`ruff.toml` (:443) |
| S8 | `test_d8_closure_records.py:1076` `rglob("*one_run*")` | whole repo | Never use `one_run` in a file name |
| S9 | `test_demo0_runtime_gap_matrix.py:870` | prefixes `src/hayes_verify/aa4_`, `schemas/aa4_`, `generated/aa4/`, `tests/test_aa4_` | Avoid `aa4_` names (none planned) |
| S10 | `test_run_service_pins.py:36` | `src/hayes_verify/{aa4_,demo1a_,demo1b_,demo2_,demo3_}*.py` | Unaffected (no src file in Phase 59) |
| S11 | prefix-scoped (safe for `ems_v2` names): `test_aa4_suite_offline.py:538`, `test_aa4_suite_lint.py:135`, `test_demo1b_phase30_governance.py:378`, `test_demo2_layer_confinement.py:172`, `demo3_w1_builder.py:86` (demo2/demo3 paths, `docs/demo3/*`), `test_demo3_fixture_run_file_hygiene.py`, schema globs (`demo1a_*`, `demo1b_*`, `portfolio_*`, `aa4_one_run_authorization*`), `test_demo1a_certification.py:244` (demo1a patterns), `test_demo1a_phase27_governance.py` (`docs/demo`, `generated/demo`; test-function removal only), `test_demo3_debt_pins.py` (phases 33-38, `tests/fixtures/demo1a/golden/`), `test_suite_shard_completeness*` (pre-existing files only, bound commit), `test_stream_phase_governance.py` (phases 07/08), `test_demo3_synthetic_criteria_sweep.py` (src only) | No effect |
| S12 | DEMO-0 discovery roots `src/hayes_verify`, `schemas`, `contracts`, `generated` (`demo0_component_discovery.py:118`) | -- | No effect in Phase 59. **Phase 60** adds `schemas/ems_v2_*`; run `tests/test_demo0_*.py` then (Phase 15 token-collision memory) |

No sweep was found over all of `docs/`, all of `.planning/phases/`, or all schemas that a Markdown pin record or `.planning` record would trip. No test enumerates importers of `demo1a_git_reader` from `tests/`: 78 test files already import it, and the importer sweeps (`test_aa4_live_runtime_purity.py:223`, `test_run_service_retained_gates.py:145`) cover src only. `test_demo3_debt_closure_allowlist.py` covers seven named demo3 builders only. A new test importing `demo1a_git_reader`, `demo1a_profile_consumption_gate`, `demo1a_applicability_resolution` or `demo0_git_reader` trips no import allowlist.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Reading git objects in tests | `subprocess.run(["git", ...])` in the new test | `demo1a_git_reader` + `blob_at_commit` | Hardened env, verb allowlist, precedent; keeps S5 rule (l) irrelevant |
| Blob id | anything but the git object formula | `sha1(b"blob %d\0" + data)` + `git hash-object` cross-check | Exactly git's id |
| Dispatch-rule check | a new pytest file (another S1 hit) | `59-DISPATCH-CHECK.py.txt` adapted from 56's | Precedent; no sweep impact |
| Record writing | heredoc / echo | `.py.txt` script via Write tool, bytes I/O, temp+replace | Memory: heredocs failed to parse; append scripts truncated |

## Common Pitfalls

### Pitfall 1: `cmd /c` silently does nothing (measured)
**What goes wrong:** In Git Bash, `cmd /c "..."` opens an interactive cmd and exits 0 with no command run. In PowerShell, `cmd //c` does the same. **Measured this session:** bash `cmd //c` copied a 22,581-byte blob with its id unchanged; bash `MSYS_NO_PATHCONV=1 cmd /c` works; PowerShell `cmd /c` works.
**Avoid:** Before the copy, have the developer run the probe `! cmd /c "echo CMD-RAN"`. If `CMD-RAN` prints, use `/c`; otherwise use `cmd //c` (or `MSYS_NO_PATHCONV=1 cmd /c`). After the copy, the orchestrator always checks `test -f` + `git hash-object` = ls-tree blob id + Python sha1.
**Warning sign:** a cmd banner ("Microsoft Windows [Version ...]") in the `!` output.

### Pitfall 2: target directory missing
cmd redirection into `tests\fixtures\ems_v2\<name>` fails with "The system cannot find the path specified." (exit 1, measured) if the directory does not exist. The agent creates `tests/fixtures/ems_v2/` before checkpoint 2. An empty directory is not a file and is untracked.

### Pitfall 3: the two by-construction reds (S1, S2)
These are invisible to the ten EREG files. Ask at plan time (a `59-RULINGS-PLAN.md`, precedent `56-RULINGS-PLAN.md`), agent-prepared and developer-ruled. Options to present without recommending any as a decision:
- (a) accept and record each red per test as a carried finding (Q11 form);
- (b) permit the minimal edit of `tests/suite_shards.json` (a Q9 exception). It adds the file rows to a shard and must keep `unsharded_collected` and the counts consistent; `count_problems` (:180) requires the sum to equal `unsharded_collected` and each shard's count to be at least its AST floor;
- (c) for S2 only, a non-`.json` file name. That avoids the census but not the content scan, and it sidesteps a guard whose purpose (D35-08, "no fixture carries an EMS-issued record") a genuine EMS document arguably falls under. An agent must not choose (c) silently.

### Pitfall 4: unknown 2.0.3 content vs S2, S3, S6
After the copy lands and before committing, run a scratch script (not pytest) that calls the pure predicates in memory on the copy: `fixture_sweep_problems`/`fixture_sweep_census` on `tests/fixtures`, `_is_acceptance_kind` on the parsed document, a UTF-8 decode, and the S3 regexes. Report the findings to the developer before commit C.

### Pitfall 5: JSON pin record
A JSON record under `docs/` enters S6's working-tree and HEAD scans. Markdown avoids that entirely. If JSON is preferred, do not use `record_kind` containing `ACCEPTANCE_RECORD` and no `acceptance_state` key.

### Pitfall 6: guard-tripping verify commands
`grep "python ..."`, `git merge-base`, any `../ems` text, a second `-m pytest` while one runs, a basetemp option. Put checks into tests or `.py.txt`.

### Pitfall 7: the paste shows only `1544dc1`
The full sha is not in the paste. V4 can only assert the prefix. The full-sha tie comes from the pin-copy test's EMS commit-subject check.

### Pitfall 8: fetch side effects in `../ems`
The fetch moves `refs/remotes/origin/feature/...` and may fetch tags. DEMO-0 reads `../ems` HEAD, branch and `describe --tags` (`demo0_git_reader.py:365-407`). If a fetched tag is reachable from `../ems` HEAD, `test_demo0_*` may change outcome. Those files are not in EREG. Disclose this; the risk is low. The EREG ten read only `62a8955` objects.

## Code Examples

```python
# Blob id exactly as git computes it (Source: git object format; cross-checked this session
# with `git hash-object` on a cmd-redirected copy).
import hashlib

def git_blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()
```

```python
# Copy vs ../ems at the pin, without naming ../ems in any agent command
# (Source: tests/test_demo1a_applicability_resolution.py:53 EMS_ROOT precedent;
# src/hayes_verify/demo1a_profile_consumption_gate.py:211 blob_at_commit).
from hayes_verify import demo1a_git_reader as reader
from hayes_verify.demo1a_profile_consumption_gate import blob_at_commit

EMS_ROOT = REPO_ROOT.parent / "ems"

def test_the_copy_equals_the_authority_at_the_pin() -> None:
    copy = (REPO_ROOT / COPY_PATH).read_bytes()
    assert git_blob_id(copy) == RECORDED_BLOB
    assert blob_at_commit(PIN, EMS_PATH_V2, repository_root=EMS_ROOT) == RECORDED_BLOB
    assert reader.read_blob_bytes(RECORDED_BLOB, repository_root=EMS_ROOT) == copy
    head = reader.resolve_head_commit(repository_root=REPO_ROOT)
    assert blob_at_commit(head, COPY_PATH, repository_root=REPO_ROOT) == RECORDED_BLOB
```

## Proposed plan and wave order (developer steps as blocking checkpoints)

| Plan | Content | Checkpoints | Gate before next |
|------|---------|-------------|------------------|
| 59-01 | EGOV-01: `v6.4-DISPATCH-RULE.md` + `59-DISPATCH-CHECK.py.txt` (+ self-test) | -- | check prints `PROBLEMS 0`, `SELF-TEST k/k` |
| (plan time) | `59-RULINGS-PLAN.md`: S1/S2 put to the developer | orchestrator `AskUserQuestion` | ruling committed |
| 59-02 | EREG baseline: run A (ten) then run B (watchlist), record committed | -- | committed **before** any `tests/` file |
| 59-03 | EVER-01: write script + record (commit alone), then `test_ems_v2_verify_record.py` (commit), targeted run | -- (paste already given) | test green on the real record; non-PASS = stop, no 59-04 |
| 59-04 | EPIN-01 | **human-action 1:** `!` fetch; `!` `cat-file -t PIN` (must print `commit`); `!` `ls-tree -r PIN -- registry/` (developer names the file if more than one candidate). Agent: mkdir, shell probe, prepare the copy line. **human-action 2:** `!` copy. Orchestrator hash checks, Pitfall 4 pre-measure; commit C; pin record + `test_ems_v2_pin_copy.py`; commit D; targeted run | never auto-approved (CLAUDE.md) |
| 59-05 | phase end: EREG run A + B, comparison, `59-DISPATCH-CHECK --end HEAD` (SC4), findings | per-test findings to the developer | -- |

Plans 59-04 and any plan with checkpoints are `autonomous: false`. Each plan carries the `## Permitted paths (v6.4 dispatch rule)` section.

## Validation Architecture

### Test Framework
| Property | Value |
|----------|-------|
| Framework | pytest 8.4.2 (+ stdlib `.py.txt` checks) |
| Config file | `pyproject.toml` `[tool.pytest.ini_options]` (testpaths `tests`, addopts owns basetemp) |
| Quick run command | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py tests/test_ems_v2_pin_copy.py` |
| Full phase command | runs A (ten EREG) and B (watchlist) as above, background, sequential |

### Phase Requirements -> Test Map
| Req / SC | Behavior | Type | Automated Command | Exists? |
|----------|----------|------|-------------------|---------|
| EGOV-01 / SC1 | rule quotes Q9/Q11; every 59-61 PLAN has its section | script | `./.venv/Scripts/python.exe .planning/phases/59-verify-and-vendor-ems-verify-record-byte-copy-pin-record/59-DISPATCH-CHECK.py.txt` and `... --self-test` | Wave 0 (59-01) |
| SC1 baseline | ten files measured, per-test, before first tests/ file | record + git | `git log --diff-filter=A --format=%H -- <baseline> tests/test_ems_v2_verify_record.py` (baseline commit older) | Wave 0 (59-02) |
| EVER-01 / SC2 | three PASS + pin sha; legs load-bearing | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_verify_record.py` | 59-03 |
| EPIN-01 / SC3 | copy == EMS blob at pin; sidecar == HEAD blob; add-order | unit | `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock tests/test_ems_v2_pin_copy.py`; plus `git rev-parse HEAD:tests/fixtures/ems_v2/<name>` equals the sidecar | 59-04 |
| SC4 | no M/D/R/T since 2237ab9d23; additions only in Q9 globs | script | `59-DISPATCH-CHECK.py.txt --end HEAD` (D5); `git diff --name-status --diff-filter=MDRT 2237ab9d23 HEAD -- src schemas tests scripts docs .gitignore` prints nothing | 59-01 |
| SC5 / EREG-01 | no outcome change vs baseline | integration | runs A + B, node-id comparison by script | 59-05 |

### Sampling Rate
- **Per task commit:** the quick run for any task touching `tests/test_ems_v2_*`; the dispatch check for any plan file change.
- **Per plan:** quick run + dispatch check.
- **Phase gate:** runs A + B compared to baseline, and the dispatch check `--end HEAD`, before `/gsd-verify-work`.

### Wave 0 Gaps
- [ ] `59-DISPATCH-CHECK.py.txt`, covering EGOV-01 and SC4
- [ ] `59-EREG-BASELINE-RUN.txt`, covering SC1 and EREG-01
- [ ] `tests/test_ems_v2_verify_record.py`, covering EVER-01 (created in 59-03)
- [ ] `tests/test_ems_v2_pin_copy.py`, covering EPIN-01 (created in 59-04)

## Security Domain

### Applicable ASVS Categories
| ASVS Category | Applies | Standard Control |
|---------------|---------|-----------------|
| V2/V3/V4 | no | -- (no auth, session or access surface; no credential is handled by agents) |
| V5 Input Validation | yes | strict parse of the record (exact command order, JSON `status`/`mode`/`deferred`); fail closed |
| V6 Cryptography | yes (integrity only) | git blob sha1 + sha256 of the paste; never hand-roll beyond `hashlib` |
| V14 Configuration | yes | `core.autocrlf false` (.git/config) and no attribute on the new paths (measured); guard hook |

### Threat register seeds (each names its enforcing check)
| Threat | STRIDE | Disposition | Mitigation / enforcing check |
|--------|--------|-------------|------------------------------|
| Paste bytes altered between scratchpad and record | Tampering | mitigate | `59-EVER01-WRITE.py.txt` asserts len 1264 + sha256 `8c4f...` before writing; test rule V1 |
| Paste transcribed through model text, unverifiable | Repudiation | accept | Disclosed in the record (D59-01); developer ruled "The paste counts, disclose it" |
| Authority bytes through model text | Tampering | mitigate | orchestrator `git hash-object` = ls-tree id; `test_the_copy_equals_the_authority_at_the_pin` |
| Copy taken from the wrong object/path | Spoofing | mitigate | same test (`blob_at_commit(PIN, path, EMS_ROOT)`); more than one candidate = human checkpoint |
| Copy/pin record before verify (E1/E5) | Elevation | mitigate | add-order test in `tests/test_ems_v2_pin_copy.py` (`is_ancestor` of first-add commits) |
| v1 chain edited (Q5) | Tampering | mitigate | `59-DISPATCH-CHECK.py.txt` D5 (MDRT diff empty) |
| 87a46d1 cited as pin | Spoofing | mitigate | pin-copy test asserts `"87a46d1" not in` the pin record |
| New file turns an existing test red unseen | Tampering | mitigate | runs A + B vs baseline (59-05); S1/S2 ruled at plan time |
| `cmd` copy silently no-ops | Denial | mitigate | orchestrator `test -f` + hash check before commit C |
| Agent touches `../ems` | Elevation | mitigate | guard.py:28 deny; pytest reads only through `demo1a_git_reader` |
| Checkpoint auto-approved | Elevation | mitigate | `checkpoint:human-action` with no auto-approve (CLAUDE.md); ruling recorded verbatim |

## Environment Availability

| Dependency | Required By | Available | Version | Fallback |
|------------|------------|-----------|---------|----------|
| venv Python | everything | yes | 3.12.10 | -- |
| pytest / ruff | tests / lint | yes | 8.4.2 / 0.16.3 | -- |
| git | hash checks | yes | 2.54.0.windows.1 | -- |
| `../ems` with object `1544dc19...` | EPIN test | **unknown** (agents may not probe it) | -- | developer fetch (D59-02); `cat-file -t` != commit = stop |
| scratchpad paste | EVER record | yes (1264 B, measured) | -- | none; re-paste by the developer |

## Assumptions Log

| # | Claim | Section | Risk if Wrong |
|---|-------|---------|---------------|
| A1 | `!` runs in the shell the probe reveals; the guard hook does not intercept user `!` commands | Pitfall 1, plan 59-04 | the developer's `../ems` command is denied or silently no-ops; the probe plus hash check catches it |
| A2 | The 2.0.3 authority is a UTF-8 JSON file under `registry/` at the pin | Pattern 3, Pitfall 4 | ls-tree path differs (D59-03 already does not assume it); a non-UTF-8 file makes S3 red |
| A3 | `87a46d1` is reachable in `../ems` after the fetch | optional ancestry check | keep that check optional |
| A4 | The sweep inventory is complete | Sweeps table | read by grep and code, not by a full-suite run (Q3); runs A + B are the backstop |
| A5 | The fetch adds no tag reachable from `../ems` HEAD | Pitfall 8 | `test_demo0_*` outcome change outside EREG |

## Open Questions (RESOLVED)

1. **S1/S2 rulings.** Accept the reds, permit the manifest edit, or another option. This is the developer's call; ask at plan time. **RESOLVED:** R59-01, R59-02 and R59-03 (`59-RULINGS-PLAN.md`).
2. **Is the sweep watchlist added to the baseline?** It is recommended. It is additive and not covered by an existing ruling, so state it in the plan as an agent choice. **RESOLVED:** stated as an agent choice in 59-02.
3. **Which shell does `!` use?** Resolve it with the probe before checkpoint 2. **RESOLVED:** the probe in 59-04 Task 2 settles it.

## Sources

### Primary (HIGH, read or measured this session)
- `tests/test_suite_shard_partition.py`, `tests/suite_shards.json` (292/292 measured), `tests/test_demo2_fixture_sweep.py` (census 34/2 measured), `tests/test_aa4_suite_credential_sweep.py`, `tests/test_lint_line_length_regression.py`, `tests/test_demo1b_consumption_record.py`, `tests/test_demo1b_acceptance_gate_record.py`, `tests/test_aa4_suite_lint.py`, `tests/test_demo3_debt_pins.py`, `tests/test_run_service_pins.py`, `tests/test_demo1a_applicability_resolution.py`
- `src/hayes_verify/demo1a_git_reader.py`, `src/hayes_verify/demo1a_profile_consumption_gate.py:211`, `src/hayes_verify/demo0_component_discovery.py:118`
- `.planning/v6.3-DISPATCH-RULE.md`, `.planning/phases/56-*/56-DISPATCH-CHECK.py.txt`, `.planning/phases/58-*/58-52-ITEM2-RUN.txt`, `.planning/suite-runtime/SUITE-MEASURE-PHASE-55.json`, `tests/suite_estimates.json`, `.planning/suite-runtime/SUITE-DURATIONS-RECORD.md`
- `~/.claude/hooks/guard.py`
- Shell measurements: `cmd /c` vs `cmd //c` under Git Bash and PowerShell; cmd redirection byte copy (`git hash-object` equal); missing-directory exit 1

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH (measured versions; no new packages)
- Architecture: HIGH (direct precedents in tree)
- Sweep inventory: HIGH for S1/S2 (measured); MEDIUM for completeness
- Pitfalls: HIGH (cmd behaviour measured)

**Research date:** 2026-11-20
**Valid until:** end of Phase 59 (tree-specific)
