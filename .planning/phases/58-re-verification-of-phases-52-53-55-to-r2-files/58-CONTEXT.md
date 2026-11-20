# Phase 58: Re-verification of Phases 52, 53 & 55 to -R2 Files - Context

**Gathered:** 2026-11-19
**Status:** Ready for planning

<domain>
## Phase Boundary

LVER-01 (ROADMAP Phase 58 SC1-SC4). Records only, and no new test (Q6):

- Three new goal-backward round-2 re-verification files for phases 52, 53 and 55, each written in this phase's
  directory (Q9, Q12). Each names the last Phase 56 and Phase 57 commits it covers.
- The originals `52-VERIFICATION.md`, `53-VERIFICATION.md` and `55-VERIFICATION.md` stay byte-unchanged:
  `git diff --quiet d37e54d481 HEAD -- .planning/phases/5[235]-*/5?-VERIFICATION.md` exits 0. The v6.2 packet quotes
  slices of them.
- 52's human item 2 is settled by actually re-running `tests/test_v61_closing_packet.py` and
  `tests/test_v61_closing_gate.py` at a named HEAD commit, with the counts as measured and the exit code read from
  pytest itself.
- Each already-ruled HEAD-red check is named with the ruling that settled it: 52-RECORDS PROBLEMS 2 by R52-03, 53-XF
  PROBLEMS 7 by C4, and 55-GATE PROBLEMS 1 by the post-REC ruling. Any other red check is a finding for the
  developer, never ruled by an agent.
- `git diff --quiet d37e54d481 HEAD -- src schemas tests scripts CLAUDE.md` exits 0 at the end of the phase.

Not in this phase:
- Any edit under `src/`, `schemas/`, `tests/` or `scripts/`, or to `pyproject.toml`, `.gitignore` or `CLAUDE.md`
  (Q6). Any need for code is a stop for the developer.
- Any edit under `.planning/phases/52-*`..`55-*` (Q12) or to Phase 57's records.
- Any governed suite, run or gate packet (Q2, Q4, CLAUDE.md § Scope).
- The EMS 2.0.3 re-pin notice (received 2026-11-19, pin 1544dc1). It is outside v6.3 and is not applied here.
</domain>

<decisions>
## Implementation Decisions

The item fork was ruled at the milestone start (Q9 "Re-verify to new files (Recommended)",
`.planning/v6.3-MILESTONE-START-RULINGS.md`). Under Q7 this discussion asked only the two sub-forks the orchestrator
found. They were asked through the orchestrator's own `AskUserQuestion` in the main session on 2026-11-19, in one call,
and the selections are recorded verbatim in `58-DISCUSSION-LOG.md`.

### The 52 item-2 re-run and the dirty worktree
- **D58-01:** "Run as-is, disclose (Recommended)".
  - As Phase 57-03: the two test files run at HEAD in the current tree. The run is in the background and unpiped,
    with `./.venv/Scripts/python.exe -m pytest -q -rA -p tests.aa4_suite_netblock`, never a basetemp option, and never
    two pytest processes at once.
  - The `git diff --name-only` list and the sha256 of `git diff` at run time are recorded with the result. The 52 -R2
    file states plainly that the result may depend on the developer's uncommitted bytes: `CLAUDE.md` and
    `tests/demo3_run_request_draft.py`, which `test_v61_closing_packet.py` names.
  - A failure is reported to the developer as a finding, never repaired and never re-run silently.
  - Nothing is stashed, reset, checked out or staged from the developer's changes.

### -R2 status
- **D58-02:** "passed, rulings cited (Recommended)".
  - An -R2 reads `status: passed` only when every original human item is closed by a named, committed developer ruling
    (quoted with its commit) or by a measured green re-run.
  - Any item without one keeps the file `human_needed`. Any other red check makes it a finding for the developer.
  - The agent rules on nothing; it only cites. A ruling covers only what its question named. Check each human item
    against the ruling's verbatim question before citing it.

### Already ruled, carried here (not re-asked)
- Q6 "Records-only v6.3 (Recommended)". Each plan has a `## Permitted paths (v6.3 dispatch rule)` section citing
  `.planning/v6.3-DISPATCH-RULE.md`, which `56-DISPATCH-CHECK.py.txt` D4 checks. It reads every `5[6-8]-*` PLAN.
- Q7 "Item forks now, sub-forks later (Recommended)".
- Q9 "Re-verify to new files (Recommended)". The re-verification runs last, after C5 (Phase 56) and C8 (Phase 57).
- Q12: v6.3 records live outside `phases/52-*`..`55-*`.
- The Phase 57 rulings stand and are cited, not re-asked:
  - the residual checkpoint, 16 of 16 "Accept as ruled residual" (`57-CHECKPOINT-NYQ.md`, 8bcdc1a6bc);
  - R57E-01 and R57E-02.
- The SC3 gate of Phase 57 is `57-CHECKPOINT-NYQ-CHECK.py.txt --require-performed`, because the default mode exits 0
  on a NOT PERFORMED record. Any Phase 58 citation of that checkpoint uses the flag.

### Claude's Discretion
- File names and layout. For example: `58-52-VERIFICATION-R2.md`, `58-53-VERIFICATION-R2.md` and
  `58-55-VERIFICATION-R2.md`, a run transcript for the 52 item-2 re-run, and a committed check over the three -R2 files
  (the originals unchanged, the named commits, the ruled-red citations).
- Who writes the -R2 files. For example, one read-only gsd-verifier per phase, committed by the orchestrator. The
  orchestrator then diff-checks that no disclosure of the original was dropped.
- The plan split.
</decisions>

<specifics>
## Specific Ideas / Hazards

- **Re-verification drops prior disclosures.** A rewrite can silently lose the original's disclosures. Compare a
  keyword count of each -R2 against the original (`git show HEAD:`) before committing.
- **gsd-verifier probes values, not missing fields.** Never let it settle a refusal-path question. Each cited ruling is
  checked against its verbatim question by the orchestrator or by a committed check.
- **Long runs.** The v6.1 packet tests took about 167 s once and 495.88 s another time. Run them in the background.
  Check `ps -W | grep -i venv | grep -ic "pytho[n]"` prints 0 before launching. Read Kernel-Power 506/507 over the
  run window. Never judge from a piped exit code.
- **The 53 -R2 will meet two things:** the 53-XF HEAD-red (C4) and the Phase 57 map of 53's VALIDATION rows (seven
  residuals ruled at 8bcdc1a6bc).
- **The 55 -R2 will meet three things:** the 56-02 SUMMARYs (LMETA-01), the post-REC repair `7475a20f81` to
  `tests/test_v62_closing_packet.py`, and the nine 55 residuals ruled at 8bcdc1a6bc.
- **The 52 -R2 will meet:** W52-01 / R52-03, and LREC-01's corrected ROADMAP lines (Phase 56).
- **Guard.** The guard denies any command text holding the literal basetemp option. Grep with `--base[t]emp`.
- **Dispatch.** Every executor prompt cites `.planning/v6.3-DISPATCH-RULE.md`, carries the permitted-paths list
  verbatim, and names the hand-revert path (no `git checkout --`). Tracking is written by hand.
</specifics>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

- `.planning/v6.3-MILESTONE-START-RULINGS.md` -- Q6, Q7, Q9 and Q12
- `.planning/v6.3-DISPATCH-RULE.md` -- the v6.3 rule every plan cites
- `.planning/REQUIREMENTS.md` -- LVER-01
- `.planning/ROADMAP.md` -- the Phase 58 section (read by content; CRLF with 2 bare CRs, read only)
- `.planning/phases/52-records-dispatch-rule-metadata-phase-50-round-3-phase-48-line/52-VERIFICATION.md` -- original, human items 1-2
- `.planning/phases/53-code-debt-compare-default-seal-checks-comment-expected-failures/53-VERIFICATION.md` -- original
- `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-VERIFICATION.md` -- original
- `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-CHECKPOINT-CLOSING-GATE.md` -- the
  closing-gate rulings, including R52_03 and the ratified rulings
- `.planning/phases/55-closing-gate-review-packet-governed-suite-blocking-ruling/55-POSTREC-RULING.md` -- the post-REC ruling
- `.planning/phases/56-records-dispatch-rule-55-summaries-roadmap-lines-full-sha/` -- 56-VERIFICATION.md, 56-RECORD.md
- `.planning/phases/57-nyquist-validation-of-phases-52-53-55/` -- 57-VERIFICATION.md, 57-CHECKPOINT-NYQ.md,
  57-NYQUIST-MAP.md, 57-SC3-GATE-RECORD.md, 57-RULINGS-EXECUTE.md
- `CLAUDE.md` -- § Threat models, § Human checkpoints, § Environment invariants and § Scope
</canonical_refs>

<code_context>
## Existing Code Insights

No code is touched. Reusable precedents:
- the v6.1 WR5 round-3 re-verification written to a new file (Q9);
- Phase 57's committed record checks and the run-transcript format with worktree header lines (57-03);
- the orchestrator's disclosure keyword diff against `git show HEAD:`.
</code_context>

<deferred>
## Deferred Ideas

- The EMS 2.0.3 re-pin (`1544dc19ba235d732c832d1651895550ed5a265d`; the demo1a/1b packets and
  `docs/run_service/PINNED_APPLICABILITY_RECORDS.json` still pin `62a8955`). It is outside v6.3 and needs the
  developer's three verify steps and a scoping ruling.
</deferred>
