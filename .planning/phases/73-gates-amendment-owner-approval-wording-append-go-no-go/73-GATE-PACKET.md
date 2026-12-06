# Phase 73 -- gate packet (RGATE-01..03, D73-04)

This packet is what the developer reads before the Phase 73 gates. It is agent-prepared and rules nothing; none of
its content is a ruling. The RGATE-01, RGATE-02 and RGATE-03 questions are asked separately, in plan 73-02, through
the orchestrator's own AskUserQuestion; their options are agent-prepared and none is marked Recommended. Prepared at
PLAN_BASE `42edffda3a8aefece84d5b0d56c12934c7f2c180` (plan 73-01; dispatch rule `.planning/v6.7-DISPATCH-RULE.md`).

## 1. What changed since the v6.6 owner approval (bc00f8ef1a)

- **The C8 fixes (Phase 70).** RFIX-01: an exhausted fetch rename refuses and leaves no `<out>.partial` sibling, or
  names the leftover (`407b120522`). RFIX-02: the amendment draft, walkthrough and package tests name the amendment
  base as the committed 8091-byte CLAUDE.md by length and sha256 (`a9492a6785`, `6c649c0d95`). RFIX-03: the two `!`
  commands use distinct placeholders and the pair is refused when the run's `--retained-set` is not the fetch's
  `--out` (`a9492a6785`, `6c649c0d95`).
- **The second-run refusal (RREC-01, Phase 72).** The run service refuses a new start, and the fetch refuses, once
  the v6.7 consumption record or a v6.7 close marker exists (`e9be38e38e`, `14b05b2e26`).
- **The consumption record (RREC-01, Phase 72).** The store publishes it exclusively, and the run service writes it
  at the first run start under the v6.7 authorization id, whatever the outcome (`8694246ab8`, `e9be38e38e`).
- **The RSA-V67-RISKMVP-42AA362C drafts.** A run request draft and a run authorization draft with its window unset,
  proven against HEAD (`3536c06cbf`); the package describes the consumption record and its refusals (`86ee7ba0e5`).

The five files of `docs/v67_run_package/`, measured at PLAN_BASE in Python from `read_bytes()` (each working-tree
copy equals HEAD):

| File | Bytes | sha256 |
|------|-------|--------|
| `docs/v67_run_package/RUN_REQUEST_DRAFT.json` | 959 | `86b47ad948394e498da2102b6bb1739f145e0857f4957ebef9c0a6607b3909db` |
| `docs/v67_run_package/RUN_AUTHORIZATION_DRAFT.json` | 339 | `832b647eed0d639143f432156aeeddeeacc3febb5e3af233467b28a73160e676` |
| `docs/v67_run_package/RUN_PACKAGE.md` | 4893 | `f72dae070a1e88185ec8f06bea4cd161fd9200a5f27238a22695d973d2a9e669` |
| `docs/v67_run_package/CLAUDE_MD_AMENDMENT_DRAFT.md` | 2189 | `abaf5c0e5210192f817aeb35cbda7e5d49af39202682954c4e8f89f1792e5666` |
| `docs/v67_run_package/WALKTHROUGH.md` | 4321 | `c58c6d27d99d1fd2a8338b9b1d8f155c39200e6e4115fe0eb0f50ae81eec2076` |

## 2. Suite result

From `72-COMPARE.md` (`24e1d1722c`, counted total corrected at `7b4fc6b12a`), quoted:

- "**`FINDINGS 3`**. CLASS72 exits `1`. The three findings are exactly the three GONE nodes pre-registered in
  72-WREG-EXPECTED.txt (`# EXPECTED FINDINGS 3`)." Each is a Phase 71 rename.
- "Counted total: 11 failed / 9701 passed / 1 skipped = 9713 nodes, in 13473.34 s."
- The 11 failed are the ten v6.6 ruled reds (R66-C01..C06 and R66-C09..C12, red as in the baseline) and the R71-E1 expected red
  `tests/test_v62_closing_packet.py::test_the_committed_packet_is_the_render_of_the_committed_inputs`.

From `72-VERIFICATION.md` (`4c6fa8de5d`), its verdict lines: "**Status:** passed" and "**Score:** 4/4 SC verified."

The CONTEXT summary "11 known reds, 3 renamed-away tests, 9701 passed" agrees with these figures.

## 3. Carried to the post-demo cleanup milestone

- CR72-CR-01 and CR72-CR-02 (`72-REVIEW.md`), accepted and carried under R-SR-S2 ("Accept, carry (Recommended)"),
  recorded at `5219f1f4b5`.
- CR72-WR-01..04 and CR72-IN-01..08 (`72-REVIEW.md`), carried under R-SR-S3 ("Carry + withdraw (Recommended)"),
  recorded at `5219f1f4b5`.
- The shard-3 reshard, carried under R72-E23 ("Accept run, carry reshard (Recommended)"), recorded at `9600c8805a`.

None of these is fixed in Phase 73.

## 4. The amendment text proposed for RGATE-02

The text below is the proposal, not adopted; the gate-date token in it is bound to the date of the RGATE-01
answer when the RGATE-02 question is built.

    ## v6.7 scope amendment -- one-run acceptance of RiskMVP at 42aa362c

    Appended in Phase 73 of milestone v6.7, in the gate sitting of <gate date>, per the developer's
    RGATE-02 ruling "Adopt as shown" (`73-CHECKPOINT-WORDING.md` in
    `.planning/phases/73-gates-amendment-owner-approval-wording-append-go-no-go/`), after the owner
    approval recorded in `73-CHECKPOINT-OWNER.md` there (RGATE-01, asked again under the v6.6 close
    ruling C8). It is appended after the committed 8091-byte base of this file, sha256
    `0555b210993a59cbdf2af2c248f449beafb569dac78bc742e3285ca30a7d3ee2`; no byte of that base is
    edited. It applies to milestone v6.7 only. § Scope above is not edited; it stands for every other
    milestone, and for v6.7 in everything this amendment does not permit. No run starts under it
    before the developer's go/no-go (RGATE-03) is recorded as Go.

    **Permitted, exactly once.** One run against `https://github.com/oscarmackjr-twg/RiskMVP` at
    `42aa362c76980a934fbaa470e603b48c7ef4b0b7`, owner approval evidenced by the statement "Developer is the sole owner and committer; approval is the RGATE-01 ruling recorded in 73-CHECKPOINT-OWNER.md, dated <gate date>.",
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
