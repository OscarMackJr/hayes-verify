# Phase 73 -- amendment-wording record (RGATE-02)

**Source.** The developer's answer in the orchestrator's own AskUserQuestion during /gsd-execute-phase 73, plan 73-02; the developer answered on 2026-12-06. The question and options are the constants RGATE_QUESTIONS, RGATE_OPTIONS and RGATE_OPTION_DESCRIPTIONS of tests/test_v67_gate_records.py at commit fd372780beb399b82f60e5457486ed29ec57d944. The options are agent-prepared and none was marked Recommended; the selection and the notes are the developer's, verbatim.

## RGATE-02 -- amendment wording

**Question (verbatim):** "Amendment wording (RGATE-02). The text in the block below is appended to CLAUDE.md exactly as shown, after one blank-line separator that follows the committed 8091-byte base (sha256 0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2); no byte of that base changes. It binds the owner-approval slot and the run-authorization slot to the two quoted values in its Permitted paragraph; the date in it is the date of your owner-approval answer. Do you adopt this wording, with both slot values? You may instead answer with edits: the edited full text is then shown again as a new question, and only text adopted by selecting an option is appended. Options are agent-prepared."

**Options offered, in order:** `Adopt as shown`; `Do not adopt`.

**Selected (verbatim):** "Adopt as shown"

**Free-text notes (verbatim):** none

**Answer type:** option

**Owner-approval slot (verbatim):** Developer is the sole owner and committer; approval is the RGATE-01 ruling recorded in 73-CHECKPOINT-OWNER.md, dated 2026-12-06.

**Run-authorization slot (verbatim):** RSA-V67-RISKMVP-42AA362C

**Amendment wording (verbatim):** the text shown in the question's fenced block, below, each non-empty line indented four spaces; 2360 bytes UTF-8, sha256 0f1d50b1e80826297fde3d3864425ce11712834ca4b89af6a5562682276408dc.

    ## v6.7 scope amendment -- one-run acceptance of RiskMVP at 42aa362c

    Appended in Phase 73 of milestone v6.7, in the gate sitting of 2026-12-06, per the developer's
    RGATE-02 ruling "Adopt as shown" (`73-CHECKPOINT-WORDING.md` in
    `.planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/`), after the owner
    approval recorded in `73-CHECKPOINT-OWNER.md` there (RGATE-01, asked again under the v6.6 close
    ruling C8). It is appended after the committed 8091-byte base of this file, sha256
    `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`; no byte of that base is
    edited. It applies to milestone v6.7 only. § Scope above is not edited; it stands for every other
    milestone, and for v6.7 in everything this amendment does not permit. No run starts under it
    before the developer's go/no-go (RGATE-03) is recorded as Go.

    **Permitted, exactly once.** One run against `https://github.com/oscarmackjr-twg/RiskMVP` at
    `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, owner approval evidenced by the statement "Developer is the sole owner and committer; approval is the RGATE-01 ruling recorded in 73-CHECKPOINT-OWNER.md, dated 2026-12-06.",
    under the 2.0.3 approved profile (digest
    `7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`, 21 controls) and the run
    authorization "RSA-V67-RISKMVP-42AA362C". Read-only GitHub API access to that repository only,
    by the fetch command of `docs/v67_run_package/RUN_PACKAGE.md`. One local run store under the
    developer's chosen absolute store root, separate from the retained-set parent.

    **Bounds.** No push, merge, workflow dispatch, binding activation, evidence promotion or target
    mutation. The authorization is consumed by the first run started under it, whatever its outcome, and
    expires at the close of milestone v6.7, used or not. The first run start under this authorization
    writes the consumption record `.planning/v6.7-RISKMVP-CONSUMPTION.json`; once it exists no new run
    starts and the fetch refuses. Everything else § Scope forbids stays forbidden, including any
    second run.

    **Who starts it.** The developer runs the agent-prepared commands with `! <command>`, supplying the
    read-only credential in the developer's own environment. No agent holds the credential or starts
    the run, and no run starts before the blocking go/no-go checkpoint is performed by the developer.
