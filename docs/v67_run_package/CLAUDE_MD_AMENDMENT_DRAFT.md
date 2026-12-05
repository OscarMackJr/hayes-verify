**AGENT DRAFT -- NOT ADOPTED.**

This text was drafted by an agent in Phase 70 (RFIX-02). It is not part of CLAUDE.md, and it authorizes no run. It is appended at the end of CLAUDE.md, whose
committed base is 8091 bytes, sha256
`0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`, only in the wording the
developer adopts (Phase 73, RAMD-01). Until then CLAUDE.md § Scope governs unamended.

The owner approval and the run authorization below are unbound slots. No agent fills them; each is
bound only to the developer's verbatim ruling. The run authorization id is in
`docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json` (RPKG-01); this draft names only its slot. No
window value appears in this draft.

## Scope amendment -- one-run acceptance of RiskMVP at 42aa362c (draft)

**Permitted, exactly once.** One run against `https://github.com/oscarmackjr-twg/RiskMVP` at
`42aa362c76980a934fbaa470e603b48c7ef4b0b7`, owner approval evidenced by "<OWNER APPROVAL as ruled>",
under the 2.0.3 approved profile (digest
`7f1d625ff536af50a376e72013c3907198ceb7179fdebe1b7ac2d1f9152baa9c`, 21 controls) and the run
authorization "<RUN AUTHORIZATION as ruled>". Read-only GitHub API access to that repository only,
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
