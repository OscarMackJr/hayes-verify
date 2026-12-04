# Phase 70: Governance & C8 Fixes -- Dispatch Rule, Fetch Cleanup, Amendment Base, Retained-Set Check - Context

**Gathered:** 2026-12-04
**Status:** Ready for planning

<domain>
## Phase Boundary

The phase does four things, in this order:
1. Record the v6.7 seam in `.planning/v6.7-DISPATCH-RULE.md`. Commit a check that holds every v6.7 plan to it, before
   the first source edit (RGOV-01).
2. Fix CR69-WR-01 on fixtures. When the fetch's rename retries run out, the command refuses and leaves no
   `<out>.partial`, or the refusal names the leftover (RFIX-01).
3. Fix CR69-WR-03. The amendment draft, the walkthrough and the package tests name the amendment base as the
   committed 8091-B CLAUDE.md, by length and sha256 (RFIX-02).
4. Fix CR69-WR-04. The two `!` commands use distinct placeholders. The pair is refused when the run's
   `--retained-set` is not the fetch's `--out` (RFIX-03).

Everything here is fixture-only. No network access, fetch or run, and no full suite (start ruling Q4: the suite runs
once, in Phase 72). Targeted tests run at phase end.

**RFIX-02 precondition: met.** The developer committed the 8091-B swap, with the
`tests/demo3_run_request_draft.py` re-pin, at `e1d67fed21`. The orchestrator measured it by bytes at discussion on
2026-12-04:
- `git show HEAD:CLAUDE.md` is 8091 bytes, sha256 `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`.
- Its first 8091 bytes have the same digest.
- The swap's parent, `1673c996d8`, is the last commit holding the 9477-B CLAUDE.md
  (sha256 `615e609ad7988ff89000081dc6da6c028e11bd17071fd6fa88b7f0e433da9cb1`).

The plan re-measures these values by bytes and records them. It does not copy them from this file.

Not in this phase:
- Carried debt CR69-WR-02, CR69-IN-01..07 and WR66/IN66/IN67/CR651 (Phase 71).
- The request and `RSA-` authorization amendments (RPKG-01, Phase 72). Their directory is, however, settled here by
  D70-02.
- Any CLAUDE.md edit. No agent edits the first 8091 bytes, and the amendment is appended only in Phase 73.

</domain>

<decisions>
## Implementation Decisions

D70-01..06 are the developer's selections through the orchestrator's own AskUserQuestion on 2026-12-04, in the main
session, with no subagent between question and answer. Every selection was the option marked "(Recommended)". No
free-text notes were given. The verbatim questions and options are in 70-DISCUSSION-LOG.md. Items marked "agent
pick (not a ruling)" are the orchestrator's picks, stated in the "Next area" option text. The developer moved on
without objecting, which is not a ruling on them. A plan may revisit them, but must say so.

### The 8 tests the swap turned red (success criterion 5)
- **D70-01 -- Re-pin to the last 9477-B commit.** [Selected: "Re-pin to last 9477-B commit (Recommended)"]
  - A Phase 70 plan names all 8 tests. They were measured red after the swap on 2026-12-04 (8 failed / 114 passed
    over 5 files). None is in `v6.6-RULED-REDS.json`. They are:
    - `tests/test_v61_closing_gate.py`: `claude_md_is_unchanged`, `claude_md_pin_is_load_bearing`
    - `tests/test_v62_closing_gate.py`: `claude_md_is_unchanged`, `claude_md_pin_is_load_bearing`
    - `tests/test_v61_closing_packet.py`: `review_packet_is_the_renderers_output`,
      `every_figure_traces_to_its_source`, `committed_packet_is_the_render_of_the_committed_inputs`,
      `unfixed_review_ids_are_listed_with_their_rulings`
  - Their CLAUDE.md reads change from `HEAD` to `1673c996d8`, the swap's parent. That fixed commit also survives
    Phase 73's append. **This is a test-code edit only.**
  - **Stop condition:** if any committed v6.1/v6.2 record (a packet `.md` or a ruling record) would have to change
    for these tests to go green, the plan stops and asks the developer. Known risk for research to measure:
    `tests/v61_closing_packet.py:1203,1229` cites the blob of `tests/v61_closing_gate.py` at HEAD. Editing that
    module may move a citation in the committed v6.1 packet.
  - Each re-pinned load-bearing leg must still disarm: the planted-commit legs keep refusing.
  - Agent pick (not a ruling): the re-pin sits in RFIX-02's seam, because the swap is RFIX-02's precondition.

### Where the doc fixes land (RFIX-02/03; settles RPKG-01's directory)
- **D70-02 -- A new `docs/v67_run_package/`.** [Selected: "New docs/v67_run_package/ (Recommended)"]
  - `docs/v66_run_package/` and `tests/test_v66_run_package.py` stay **byte-unchanged**. They are the record of what
    owner approval `bc00f8ef1a` approved. The stale "past byte 8091" wording and its `BYTE_STATEMENT` pin stay
    there as history.
  - Phase 70 creates `docs/v67_run_package/` holding the fixed amendment draft, walkthrough and `RUN_PACKAGE.md`
    (both `!` commands), plus a new `tests/test_v67_run_package.py`.
  - Phase 72 (RPKG-01) adds the amended request and `RSA-` authorization draft to the same directory. This answers
    RPKG-01's "new directory or in-place" question, as the asked question stated.
  - Consequence for RGOV-01: the dispatch rule places `docs/v66_run_package/**` and `tests/test_v66_run_package.py`
    outside every v6.7 seam.
- Agent pick (not a ruling): the v67 draft and walkthrough say the amendment is appended **at the end of
  CLAUDE.md**, whose committed base is 8091 B, sha256 `0555b210…`. They state no bare byte offset. The new test
  fails when the committed first 8091 bytes of CLAUDE.md differ from `0555b210…` (SC4).
- Agent pick (not a ruling): the RFIX-03 pair check lives in the v67 package test helper, as `command_problems` did
  in v66. It is not a new `src/` command.

### Fetch cleanup (RFIX-01)
- **D70-03 -- Retry the cleanup, then name any leftover.** [Selected: "Retry, then name leftover (Recommended)"]
  - After the rename attempts are exhausted, the cleanup of `<out>.partial` is retried over the same
    `RENAME_RETRY_WAITS_SECONDS`, through the `_sleep` seam (about 3.6 s at most).
  - If `<out>.partial` still exists afterwards, the refusal's detail names the leftover path. A residue is never
    silent.
  - This supersedes the R69-14 "cleanup unchanged" pin, for the cleanup only.
  - The module and `fetch_retained_set` docstrings are corrected to match.
- **D70-04 -- The next fetch also names the leftover.** [Selected: "Yes, name it (Recommended)"]
  - When `<out>.partial` already exists, `_output_problem`'s temp-sibling refusal gains a detail ("temp sibling
    exists") with the path. A named test backs it.
  - The change stays inside `src/hayes_verify/riskmvp_fetch.py`.
- Agent pick (not a ruling): the tests inject a failing `shutil.rmtree` next to the rename failure, with
  `raising=True`, and cover two legs:
  - the cleanup succeeds on a retry, so nothing is left;
  - the cleanup stays blocked, so the refusal names the leftover.

  Each leg gets an in-memory load-bearing leg, with no on-disk disarm.

### Store root vs retained set (RFIX-03)
- **D70-05 -- Disjoint directories.** [Selected: "Disjoint directories (Recommended)"]
  - The v67 commands use distinct placeholders: `--out <ABS RETAINED PARENT>/retained-riskmvp-42aa362c` for the
    fetch, `--store-root <ABS STORE ROOT>`, and `--retained-set` equal to the fetch's `--out`. The planner settles
    the exact placeholder spelling, but the names must be distinct.
  - The pair check refuses in two cases:
    - the run's `--retained-set` is not the fetch's `--out`;
    - the store root and the retained set overlap, either way (one is at or under the other).
  - Each refusal clause has a load-bearing leg.
- **D70-06 -- Normalised comparison, filesystem untouched.** [Selected: "Normalised, no filesystem (Recommended)"]
  - Both paths must be absolute.
  - Paths are compared as Windows paths with case and separators normalised (`C:\x` equals `c:/x`).
  - Nothing is resolved on disk, so the check stays fixture-safe.

### Dispatch rule and check (RGOV-01) -- carried precedent, not re-asked
- Pattern carried from v6.6 (D65-05/D65-06):
  - one milestone-level script with its own negative controls, refusing an out-of-seam path;
  - every v6.7 plan carries a permitted-paths section;
  - "existing file" is judged against a pinned base commit, never HEAD.
- Agent pick (not a ruling), from the precedent: the script is committed as `.planning/v6.7-DISPATCH-CHECK.py.txt`.
  A `.planning/*.py` file fails `test_the_gate_surface_and_the_ruff_config_reach_agree`.
- Agent pick (not a ruling): the base commit is `e1d67fed21`, the swap commit and current HEAD at discussion.
- The never-edited set is the one RGOV-01 lists, plus `docs/v66_run_package/**` and `tests/test_v66_run_package.py`
  under D70-02.
- The check must commit before the first v6.7 source edit (SC1, shown by `git log`).

### Claude's Discretion
- Exact placeholder spelling and the refusal detail wording, within D70-03..06.
- How the re-pin is expressed, for example a named constant such as `CLAUDE_PRE_SWAP_COMMIT`, within D70-01.
- Plan split and wave order, provided the dispatch check commits first.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Milestone rulings and requirements
- `.planning/v6.7-MILESTONE-START-RULINGS.md` -- Q1 (the one run), Q3 (the amendment base after the 8091-B swap),
  Q4 (full suite once, not in this phase), Q7/Q8.
- `.planning/REQUIREMENTS.md` § RGOV, § RFIX -- the requirement text. § RPKG-01 is settled in part by D70-02.
- `.planning/ROADMAP.md` § Phase 70 -- the goal, the precondition and success criteria 1-5.
- `CLAUDE.md` -- § Threat models (every `mitigate` row names its check), § Environment invariants, § Scope. Never
  edit the first 8091 bytes.

### Review findings being fixed
- `.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-REVIEW.md` § CR69-WR-01,
  § CR69-WR-03, § CR69-WR-04.
- `.planning/phases/69-run-package-final-suite-gates-owner-approval-and-go-no-go/69-PLAN-RULINGS.md` and
  `69-EXECUTE-RULINGS.md` -- R69-14/R69-15 (the rename retry, the cleanup pin that D70-03 supersedes).
- `.planning/v6.6-CLOSE-RULINGS.md` -- C8 (fix WR-01/03/04, then ask for owner approval again).

### Dispatch-rule precedent
- `.planning/v6.6-DISPATCH-RULE.md` and `.planning/v6.6-DISPATCH-CHECK.py.txt` -- the pattern to copy (D65-05/06).
- `tests/test_lint_line_length_regression.py` -- why the check is `.py.txt`.

### Code and tests touched
- `src/hayes_verify/riskmvp_fetch.py:730-775` -- `_rename_into_place`, `fetch_retained_set` and its `finally`
  cleanup; `_output_problem` around `:669-671`.
- `tests/test_riskmvp_fetch.py` -- the existing retry test (CR69-IN-01 `raising=False` is Phase 71 debt; do not fix
  it here unless a plan names it).
- `docs/v66_run_package/*` and `tests/test_v66_run_package.py` -- the source to copy into v67. Read-only (D70-02).
- `tests/v61_closing_gate.py:1538-1565` (`claude_md_problems`, `OPENING_COMMIT`, the 9477/615e609a pins),
  `tests/test_v61_closing_gate.py:813-870`, `tests/test_v62_closing_gate.py:818-911`,
  `tests/v61_closing_packet.py` (HEAD reads at `:143,:179,:1203,:1229`) -- the D70-01 re-pin.
- `tests/demo3_run_request_draft.py` -- `CLAUDE_PREFIX_LENGTH`/`CLAUDE_PREFIX_SHA256`, already re-pinned by the
  developer at `e1d67fed21`.
- `src/hayes_verify/run_service_store.py` docstring -- the store-root refusals. It does not require an empty root,
  which is why D70-05 makes the directories disjoint.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `command_problems` and `COMMAND_SAMPLES` in `tests/test_v66_run_package.py` are the model for the v67 parser and
  pair check. Copy them; do not import them across the v66/v67 seam.
- `RENAME_RETRY_WAITS_SECONDS` and the `_sleep` seam in `riskmvp_fetch.py` drive the D70-03 cleanup retry without
  real sleeping.
- `packet46.blob_at(REPO_ROOT, commit, path)` already reads a committed blob at any commit, so the D70-01 re-pin is a
  commit-argument change.

### Established Patterns
- Load-bearing legs are in-memory (`test_<rule>_is_load_bearing`). The classifier denies on-disk disarm legs.
- Gate tests read committed blobs, never the working tree.
- CLAUDE.md is verified by prefix length and sha256 by bytes, never by line offset.

### Integration Points
- The v67 package test and the dispatch check are new files. The re-pin and the fetch fix are the only edits to
  existing files.
- RREG-01 in Phase 72 compares the full suite against the v6.6 final suite. The 8 D70-01 tests must be green by then.

</code_context>

<specifics>
## Specific Ideas

- The v67 walkthrough must not be followable against the wrong base. It names the base by length and sha256, and the
  test fails if `HEAD:CLAUDE.md[:8091]` is not `0555b210…`.
- A blocked cleanup must surface the leftover path both in the refusal that leaves it (D70-03) and in the next
  fetch's refusal (D70-04).

</specifics>

<deferred>
## Deferred Ideas

None. The discussion stayed within phase scope. The carried debt (CR69-WR-02, CR69-IN-01..07,
WR66/IN66/IN67/CR651) is already Phase 71's by start ruling Q2.

</deferred>

---

*Phase: 70-governance-c8-fixes-dispatch-rule-fetch-cleanup-amendment-ba*
*Context gathered: 2026-12-04*
