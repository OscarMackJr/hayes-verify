# Phase 59: Verify and Vendor -- EMS Verify Record, 2.0.3 Byte-Copy & Pin Record - Context

**Gathered:** 2026-11-20
**Status:** Ready for planning

<domain>
## Phase Boundary

EGOV-01, EVER-01 and EPIN-01 (ROADMAP Phase 59 SC1-SC5), plus the EREG-01 baseline measured before the first edit.
Fixture-only (Q1), new files only (Q9):

- **EGOV-01.** `.planning/v6.4-DISPATCH-RULE.md` states Q9 (the exact permitted paths) and Q11 (the baseline, and
  red tests put to the developer per test). A committed check asserts that every v6.4 plan carries its
  permitted-paths section.
- **EVER-01.** The developer's three EMS verify outputs are committed verbatim, by script, in a Phase 59 record. A
  committed pytest test (D59-04) asserts the three results and the pin sha
  `1544dc19ba235d732c832d1651895550ed5a265d`. A non-PASS stops for the developer.
- **EPIN-01.** This happens only after EVER-01's record and test are committed and green:
  - a byte-copy of the 2.0.3 authority goes under `tests/fixtures/ems_v2/`, with its git blob id;
  - a test checks the copy against `../ems` at the pin when pytest runs;
  - a pin record under `docs/ems_v2/` declares `1544dc19ba235d732c832d1651895550ed5a265d` the current Hayes
    applicability pin;
  - the shipped v1 chain keeps `62a8955` unedited (Q5).
- **EREG-01 baseline.** The ten named regression test files are run before the first `src/`, `schemas/` or `tests/`
  write in v6.4. The counts are recorded as measured.

Permitted new paths (Q9): `src/hayes_verify/ems_v2_decision_reader.py` (not in this phase),
`schemas/ems_v2_*.schema.json`, `tests/test_ems_v2_*.py`, `tests/fixtures/ems_v2/`, `docs/ems_v2/`, plus `.planning/`
records. The new-files-only checks use base `2237ab9d23`.

Not in this phase:
- the target classification facts (Phase 60);
- the decision reader and the decision view (Phase 61);
- any edit to an existing `src/`, `schemas/`, `tests/`, `scripts/` or `docs/` file, or to `.gitignore` or
  `CLAUDE.md`;
- any run, push, merge, dispatch or binding activation (CLAUDE.md § Scope);
- moving HEAD in any EMS clone.
</domain>

<decisions>
## Implementation Decisions

The phase's content is ruled at the milestone start (E1, E4, E5 and Q1-Q15). This discussion asked only four "how"
questions. All four were selected by the developer for discussion, then asked through the orchestrator's own
`AskUserQuestion` in the main session on 2026-11-20, in one call, `multiSelect` false. The selections are recorded
verbatim in `59-DISCUSSION-LOG.md`.

### The EVER-01 record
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

### Which EMS clone the tests read
- **D59-02:** "../ems, you fetch the pin (Recommended)".
  - Tests read `../ems` (`C:\temp\standars\ems`, `REPO_ROOT.parent / "ems"`), like every existing Hayes test.
  - Before the copy, the developer runs these with `!` and the output is recorded:
    - `git -C ../ems fetch origin feature/ems-aa3-archive-applicability-authority`
    - `git -C ../ems cat-file -t 1544dc19ba235d732c832d1651895550ed5a265d`, which must print `commit`
  - EMS HEAD is never moved: the reader reads objects only.
  - Agents never run a command that names `../ems`; the guard denies it. pytest's own reads of `../ems`, through the
    four-verb reader, are the existing precedent.
  - If `cat-file` does not print `commit`, that is a stop for the developer.

### How the authority bytes get in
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

### The form of the committed check
- **D59-04:** "pytest test, tests/test_ems_v2_* (Recommended)".
  - `tests/test_ems_v2_verify_record.py` reads the committed verify record and asserts the three results and the pin
    sha.
  - Each assertion has an in-memory `test_<rule>_is_load_bearing` mutant leg, armed then disarmed then restored. An
    ImportError is never a RED.
  - EPIN-01's blob-id and against-`../ems` tests sit beside it in `tests/test_ems_v2_*.py`.
  - All of them run in each v6.4 phase's targeted run.

### Already ruled, carried here (not re-asked)
- E1, E5 and Q10: verify-first. The copy and the pin record are first added in commits later than the verify record
  and its test (ROADMAP 59-SC3, inspectable with `git log --diff-filter=A`).
- Q5: the v1 chain is unedited. `CONFIRMED_EMS_PIN`, `RECORDED_EMS_PIN`, the approved profile, the goldens and
  `PINNED_APPLICABILITY_RECORDS.json` keep `62a8955`.
- Q9: new files only. Any existing test that a new file turns red is a finding for the developer.
- Q11: the baseline comes before the first edit. Any outcome change is put to the developer per test, never repaired
  silently.
- Q3: targeted tests only, with no governed suite and no gate packet.

### Claude's Discretion
- File names inside the permitted paths: the verify record's name in this phase's directory, the vendored file's name,
  and the pin record's name and shape under `docs/ems_v2/`. The pin record must say that the v1 chain still resolves at
  `62a8955` (Q5).
- How the baseline run is split. It must follow the project rules: in the background, unpiped, never a basetemp
  option, one pytest at a time, Kernel-Power 506/507 read for the run window.
</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Rulings
- `.planning/EMS-2.0.3-REPIN-RULING.md` -- E1-E5 (E4 supersedes E3; E5 keeps verify-first)
- `.planning/v6.4-MILESTONE-START-RULINGS.md` -- Q1-Q15, including the scoping-pass findings summary above Q5
- `.planning/REQUIREMENTS.md` -- EGOV-01, EVER-01, EPIN-01, EREG-01
- `.planning/ROADMAP.md` -- `### Phase 59:` section, SC1-SC5

### Project rules
- `CLAUDE.md` -- threat-model rule (every `mitigate` row names an executable check), interpreter binding, protected
  worktree, § Scope

### Code precedents (read, never edit)
- `tests/test_demo1a_applicability_resolution.py` -- throwaway-repo helpers (`_init_throwaway`, `hash-object -w`,
  `mktree`) and real-`../ems` reads; the D22-08 precedent
- `src/hayes_verify/demo1a_git_reader.py` -- the four-verb git allowlist (`cat-file`, `rev-parse`, `for-each-ref`,
  `merge-base`); `read_blob_bytes`, `walk_blobs`
- `tests/test_run_service_pins.py` -- the 45 byte-pinned files and prefixes a new file must avoid
- `tests/demo3_w1_builder.py` -- the live-path token sweep (`KNOWN_TRUE`/`KNOWN_FALSE`, non-null rules) over
  demo2/demo3 paths and `docs/demo3/*`
- `tests/test_run_service_crash_matrix.py` -- `RUN_SERVICE_MODULE_NAMES`; never add a `run_service_*` module
</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `demo1a_git_reader` reads EMS objects without moving HEAD. A new test can read the pinned blob from `../ems`
  through it.
- The throwaway-repo helpers in `tests/test_demo1a_applicability_resolution.py` show how to build a synthetic EMS
  repo in `tmp_path`.

### Established Patterns
- Tests reach EMS through `REPO_ROOT.parent / "ems"`.
- Load-bearing legs are in-memory (`test_<rule>_is_load_bearing`), never on-disk disarms.

### Integration Points
- None in this phase. Nothing new is imported by existing code (Q8 and Q9).
</code_context>

<specifics>
## Specific Ideas

- The ten EREG-01 files:
  - `tests/test_run_service_pins.py`
  - `tests/test_demo1a_applicability_resolution.py`
  - `tests/test_run_service_applicability_pin.py`
  - `tests/test_demo3_w1_reach.py`
  - `tests/test_demo1a_w1_diagnosis.py`
  - `tests/test_run_service_crash_matrix.py`
  - `tests/test_demo1a_target_allowlist_pins.py`
  - `tests/test_demo3_debt_pins.py`
  - `tests/test_demo1a_certification.py`
  - `tests/test_v62_closing_packet.py`
- The developer's uncommitted `CLAUDE.md` swap and `tests/demo3_run_request_draft.py` re-pin stay uncommitted.
  - The baseline run reads the tree as it is; record the `git diff --name-only` list and the `git diff` sha256 at run
    time (D58-01 precedent).
  - Porcelain baseline: 268 entries; `git diff` sha256 `d84eeab91bacc574086da89d0c26ea5f2bf07af9e7c552eebf88ca1a666b8e62`.
</specifics>

<deferred>
## Deferred Ideas

- Rewiring the v1 run-service chain to 2.0.3. This needs a later ruling (Q5).
- The EMS session's other offers (compare with the branch head; check against the demo script). They feed no v6.4
  requirement.
</deferred>

---

*Phase: 59-verify-and-vendor-ems-verify-record-byte-copy-pin-record*
*Context gathered: 2026-11-20*
